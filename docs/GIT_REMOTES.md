# Git remotes policy

This repository has a **single remote**: **`origin`**.

| Remote | URL | Fetch | Push | PRs |
|--------|-----|-------|------|-----|
| **`origin`** | `https://github.com/cmelhauser/global-unified-cat-model.git` | Yes | **Yes** | **Yes** — base `v0.0.1` for ongoing work; base `main` only when stabilizing a release |

```bash
./scripts/setup_git_remotes.sh
git push -u origin HEAD
# Ongoing development:
gh pr create --repo cmelhauser/global-unified-cat-model --base v0.0.1 --head "$(git branch --show-current)"
# Stable-release work only:
gh pr create --repo cmelhauser/global-unified-cat-model --base main --head "$(git branch --show-current)"
```

Do not add a second remote for day-to-day work. CI runs on `main` and `v*`.
