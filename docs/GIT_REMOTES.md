# Git remotes policy

This repository has a **single remote**: **`origin`**.

| Remote | URL | Fetch | Push | PRs |
|--------|-----|-------|------|-----|
| **`origin`** | `https://github.com/cmelhauser/global-unified-cat-model.git` | Yes | **Yes** | **Yes** — base `main` |

```bash
./scripts/setup_git_remotes.sh
git push -u origin HEAD
gh pr create --repo cmelhauser/global-unified-cat-model --base main --head "$(git branch --show-current)"
```

Do not add a second remote for day-to-day work. CI runs on `main` and `v*`.
