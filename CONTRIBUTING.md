## Contributing to GUCM-H

Active development branch: **`v0.0.1`**. Project owner and scientific
accountability: **Christopher Melhauser**. AI collaborator:
**theonlymuffinbot**. Sole remote: `origin` →
`cmelhauser/global-unified-cat-model`.

Contributions and AI-assisted work are attributed to the identity that
performed them: Christopher Melhauser for owner/scientific work and
theonlymuffinbot for AI collaboration. The repository's original code and
documentation are public-domain-style material under The Unlicense. Courtesy
credit is requested but is not a legal condition of reuse. See [`AUTHORS.md`](AUTHORS.md).

Contact: Christopher Melhauser (`christopher.melhauser@gmail.com`) or
theonlymuffinbot (`theonlymuffinbot@outlook.com`).

### Branch workflow

| Branch | Purpose |
|--------|---------|
| `v0.0.1` | Active development |
| `main` | Stable mirror |
| `feature/*` / `fix/*` / `docs/*` / `codex/*` | Topic branches off `v0.0.1` |

### Mandatory before every commit

```bash
./scripts/quality_gate.sh
```

That script mirrors GitHub Actions CI: policy/docs consistency, syntax check,
ruff lint/format, mypy static type check, 100% statement and branch coverage on
the substrate + AWS stub, and dry-runs.
Do not use `--no-verify` unless the maintainer explicitly orders it.

For an additional local guard after installing the development dependencies, run
`pre-commit install`. This is optional and does not replace manually running
the full quality gate before a commit.

### PR checklist

- Target `v0.0.1` for ongoing work (or `main` when stabilizing a release)
- Sync `AGENTS.md` / `docs/ai_instructions.md` / touched docs
- Keep the 100% statement and branch coverage gates
- No paywalled data, vulnerability/loss modules, or seismic perils

See `docs/PLAN.md` for scientific sequencing (research corpus before stages).
