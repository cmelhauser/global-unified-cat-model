from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from scipy.stats import norm, uniform

from gucm.config import GLOBAL_SEED
from gucm.impact.functions import tc_impact_funcset, tc_sigmoid_params


@dataclass(frozen=True)
class UnsequaDeps:
    """Injectable CLIMADA UNSEQUA hooks (used by tests without installing climada)."""

    calc_impact_cls: type
    input_var_cls: type


def default_unsequa_deps() -> UnsequaDeps:
    try:
        from climada.engine.unsequa import CalcImpact, InputVar
    except ImportError as e:
        raise RuntimeError(
            "CLIMADA extras are not installed. Install with: pip install -e '.[climada]'"
        ) from e
    return UnsequaDeps(CalcImpact, InputVar)


def sampling_and_sensitivity_methods(n_samples: int) -> tuple[str, str]:
    """Return paired SALib sampling / sensitivity methods suitable for ``n_samples``."""
    if n_samples >= 200:
        return "saltelli", "sobol"
    return "morris", "morris"


def _portfolio_scale_input_var(exposures: Any, bounds: tuple[float, float], InputVar: type) -> Any:
    low, high = float(bounds[0]), float(bounds[1])
    if high <= low:
        raise ValueError("portfolio_scale_bounds require max > min.")
    base = exposures.copy()

    def exp_func(portfolio_value_scale: float, exp_base: Any = base) -> Any:
        exp = exp_base.copy()
        exp.gdf["value"] = exp.gdf["value"] * float(portfolio_value_scale)
        return exp

    distr = {"portfolio_value_scale": uniform(loc=low, scale=high - low)}
    return InputVar(exp_func, distr)


def _v_half_input_var(region: str, v_half_relative_std: float, InputVar: type) -> Any:
    v0, scale = tc_sigmoid_params(region)
    std = float(v_half_relative_std) * float(v0)
    if std <= 0:
        raise ValueError("v_half_relative_std must be positive.")

    def impf_func(v_half: float) -> Any:
        return tc_impact_funcset(region=region, impf_id=1, v_half=float(v_half), scale=scale)

    distr = {"v_half": norm(loc=float(v0), scale=std)}
    return InputVar(impf_func, distr)


def build_uncertainty_samples_table(unc_out: Any) -> pd.DataFrame:
    """Merge UNSEQUA parameter samples with uncertainty metric draws (shared row index)."""
    samples = unc_out.get_samples_df()
    metrics = unc_out.get_uncertainty()
    if len(samples) != len(metrics):
        raise ValueError(
            "Sample count mismatch between parameter draws and uncertainty metrics: "
            f"{len(samples)} vs {len(metrics)}."
        )
    out = samples.copy()
    for col in metrics.columns:
        out[col] = np.asarray(metrics[col]).ravel()
    return out


def summarize_uncertainty_table(df: pd.DataFrame, *, return_periods: tuple[float, ...]) -> dict[str, float | None]:
    """Scalar summaries for AAL (``aai_agg``) and mean OEP-like losses at ``return_periods``."""
    out: dict[str, float | None] = {}
    if "aai_agg" in df.columns:
        s = df["aai_agg"].astype(float)
        out["aal_mean"] = float(s.mean())
        out["aal_std"] = float(s.std(ddof=1)) if len(s) > 1 else 0.0
        out["aal_p05"] = float(s.quantile(0.05))
        out["aal_p95"] = float(s.quantile(0.95))
    for rp in return_periods:
        col = f"rp{int(rp)}"
        if col in df.columns:
            out[f"oep_loss_{col}_mean"] = float(df[col].astype(float).mean())
    return out


def top_uncertainty_drivers(sensitivity_ranking: pd.DataFrame | None, *, metric: str = "aai_agg") -> list[dict]:
    """Return up to three ranked drivers from ``get_largest_si``-style frames."""
    if sensitivity_ranking is None or sensitivity_ranking.empty:
        return []
    sub = sensitivity_ranking
    if "metric" in sub.columns:
        sub = sub[sub["metric"] == metric]
    if sub.empty:
        sub = sensitivity_ranking
    if "si" not in sub.columns:
        return []
    sub = sub.sort_values("si", ascending=False, na_position="last").head(3)
    return sub.to_dict(orient="records")


def extract_sensitivity_ranking(unc_out: Any) -> tuple[pd.DataFrame | None, str | None]:
    if not hasattr(unc_out, "get_largest_si"):
        return None, None
    try:
        df = unc_out.get_largest_si()
        if df is None or df.empty:
            return None, None
        return df, None
    except Exception as e:
        return None, str(e)


@dataclass
class UncertaintyAnalysisResult:
    samples_table: pd.DataFrame
    summary: dict[str, float | None]
    sensitivity_ranking: pd.DataFrame | None
    sampling_method: str
    sensitivity_method: str
    sensitivity_error: str | None = None


def run_tc_uncertainty_unsequa(
    exposures: Any,
    hazard: Any,
    *,
    region: str,
    n_samples: int,
    seed: int = GLOBAL_SEED,
    portfolio_scale_bounds: tuple[float, float] = (0.9, 1.1),
    v_half_relative_std: float = 0.1,
    return_periods: tuple[float, ...] = (100.0,),
    deps: UnsequaDeps | None = None,
) -> UncertaintyAnalysisResult:
    """
    Run CLIMADA UNSEQUA ``CalcImpact`` for TC: portfolio value scale × vulnerability ``v_half``.

    Uncertain inputs:

    - Total insured values scaled by ``portfolio_value_scale`` ∈ bounds (uniform).
    - TC sigmoid half-wind ``v_half`` (Gaussian around regional calibration; width ``v_half_relative_std`` × nominal).

    Fixed hazard object (no hazard InputVar) keeps runtime predictable for a first pass.
    """
    if n_samples < 2:
        raise ValueError("n_samples must be at least 2.")

    deps = deps or default_unsequa_deps()
    InputVar = deps.input_var_cls
    CalcImpact = deps.calc_impact_cls

    exp_iv = _portfolio_scale_input_var(exposures, portfolio_scale_bounds, InputVar)
    impf_iv = _v_half_input_var(region, v_half_relative_std, InputVar)
    calc = CalcImpact(exp_iv, impf_iv, hazard)

    sampling_method, sensitivity_method = sampling_and_sensitivity_methods(n_samples)
    sampling_kwargs: dict[str, Any] = {"seed": int(seed)}
    try:
        unc_intermediate = calc.make_sample(
            N=n_samples,
            sampling_method=sampling_method,
            sampling_kwargs=sampling_kwargs,
        )
    except TypeError:
        unc_intermediate = calc.make_sample(N=n_samples, sampling_method=sampling_method)

    rp_int = [int(rp) for rp in return_periods]
    unc_done = calc.uncertainty(unc_intermediate, rp=rp_int)

    samples_table = build_uncertainty_samples_table(unc_done)
    summary = summarize_uncertainty_table(samples_table, return_periods=return_periods)

    sensitivity_error: str | None = None
    sens_rank: pd.DataFrame | None = None
    try:
        unc_sens = calc.sensitivity(unc_done, sensitivity_method=sensitivity_method)
        sens_rank, sens_msg = extract_sensitivity_ranking(unc_sens)
        sensitivity_error = sens_msg
    except Exception as e:
        sensitivity_error = str(e)

    return UncertaintyAnalysisResult(
        samples_table=samples_table,
        summary=summary,
        sensitivity_ranking=sens_rank,
        sampling_method=sampling_method,
        sensitivity_method=sensitivity_method,
        sensitivity_error=sensitivity_error,
    )


def write_uncertainty_report_md(
    path: Path,
    *,
    summary: dict[str, float | None],
    drivers: list[dict],
    sampling_method: str,
    sensitivity_method: str,
    sensitivity_error: str | None,
) -> None:
    lines = [
        "# Uncertainty analysis summary",
        "",
        f"- Sampling method: `{sampling_method}`",
        f"- Sensitivity method: `{sensitivity_method}`",
        "",
        "## AAL distribution (aai_agg)",
        "",
    ]
    for key in ("aal_mean", "aal_std", "aal_p05", "aal_p95"):
        if key in summary and summary[key] is not None:
            lines.append(f"- **{key}**: {summary[key]:.6g}")
    lines.append("")
    lines.append("## Frequency curve / OEP draws")
    lines.append("")
    for k, v in summary.items():
        if k.startswith("oep_loss_rp") and v is not None:
            lines.append(f"- **{k}**: {v:.6g}")
    lines.append("")
    lines.append("## Top uncertainty drivers (UNSEQUA get_largest_si)")
    lines.append("")
    if sensitivity_error:
        lines.append(f"*Sensitivity step note:* {sensitivity_error}")
        lines.append("")
    if not drivers:
        lines.append("_No sensitivity ranking available._")
    else:
        for row in drivers:
            lines.append(f"- {row}")
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def sensitivity_payload(
    ranking: pd.DataFrame | None,
    *,
    sampling_method: str,
    sensitivity_method: str,
    sensitivity_error: str | None,
) -> dict[str, Any]:
    out: dict[str, Any] = {
        "sampling_method": sampling_method,
        "sensitivity_method": sensitivity_method,
        "error": sensitivity_error,
        "largest_si_records": None,
    }
    if ranking is not None and not ranking.empty:
        out["largest_si_records"] = ranking.to_dict(orient="records")
    return out


def write_uncertainty_bundle(result: UncertaintyAnalysisResult, output_dir: Path) -> None:
    """Persist parquet / JSON / markdown artifacts described in ``docs/Scripts_Plan.md``."""
    output_dir.mkdir(parents=True, exist_ok=True)
    samples_path = output_dir / "uncertainty_samples.parquet"
    result.samples_table.to_parquet(samples_path, index=False)

    drivers = top_uncertainty_drivers(result.sensitivity_ranking)
    summary_path = output_dir / "sensitivity_indices.json"
    payload = sensitivity_payload(
        result.sensitivity_ranking,
        sampling_method=result.sampling_method,
        sensitivity_method=result.sensitivity_method,
        sensitivity_error=result.sensitivity_error,
    )
    payload["top_drivers_aai_agg"] = drivers
    summary_path.write_text(json.dumps(payload, indent=2, default=str), encoding="utf-8")

    write_uncertainty_report_md(
        output_dir / "uncertainty_report.md",
        summary=result.summary,
        drivers=drivers,
        sampling_method=result.sampling_method,
        sensitivity_method=result.sensitivity_method,
        sensitivity_error=result.sensitivity_error,
    )
