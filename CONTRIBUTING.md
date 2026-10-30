## Contributing to GUCM-H

Active development branch: **`develop`**. Project owner and scientific
accountability: **Christopher Melhauser**. AI collaborator:
**theonlymuffinbot**. Sole remote: `origin` →
`cmelhauser/global-unified-cat-model`.

Contributions and AI-assisted work are attributed to the identity that
performed them: Christopher Melhauser for owner/scientific work and
theonlymuffinbot for AI collaboration. The repository's original code and
documentation are released under the MIT License. Reuse must keep the
copyright and permission notice; crediting the identities in publications is
requested, not a legal condition. See [`AUTHORS.md`](AUTHORS.md).

Contact: Christopher Melhauser (`christopher.melhauser@gmail.com`) or
theonlymuffinbot (`theonlymuffinbot@outlook.com`).

### Branch workflow

| Branch | Purpose |
|--------|---------|
| `main` | Stable trunk and default branch; release tags are cut here |
| `develop` | Active development |
| `feature/*` / `fix/*` / `docs/*` / `chore/*` / `ci/*` / `codex/*` | Topic branches off `develop` |

GitHub Actions CI runs on pull requests to `main` and `develop`, on pushes to
those branches, and on `v*` tags. Topic-branch pushes do not trigger a separate
workflow; open or update a pull request to get CI feedback.

Branch names never encode a version. Versions exist only as annotated
`vMAJOR.MINOR.PATCH` tags on `main`. See
[`docs/RELEASE_PROCESS.md`](docs/RELEASE_PROCESS.md) for the tag and release
procedure, the five version sources that must move together, and the other
files that carry the version.

### Mandatory before every commit

```bash
./scripts/quality_gate.sh
```

That script mirrors the GitHub Actions CI validation surface: policy/docs
consistency, syntax check, ruff lint/format, Pylint at 10.00/10, mypy static type check, 100%
statement and branch coverage on `scripts/` + `run_pipeline.py` and on `gucm_aws` + `run_pipeline_aws.py`, and dry-runs. CI runs
static checks and the coverage gates once, on Python 3.12, and runs the same
tests without coverage on Python 3.10, the oldest supported version. A change
that touches only Markdown or `docs/` runs just the policy check.
Do not use `--no-verify` unless the maintainer explicitly orders it.

For an additional local guard after installing the development dependencies, run
`pre-commit install`; the installed hook set runs the full quality gate on every
commit. Installing it is optional; without it, run the gate manually before
every commit.

### PR checklist

- Target `develop`; `main` changes only through the promote merge in
  [`docs/RELEASE_PROCESS.md`](docs/RELEASE_PROCESS.md)
- Sync `AGENTS.md` / `docs/ai_instructions.md` / touched docs
- Keep the 100% statement and branch coverage gates
- No paywalled data, vulnerability/loss modules, or seismic perils

See `docs/PLAN.md` for scientific sequencing (research corpus before stages).
