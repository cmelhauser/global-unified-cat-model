# Git remotes policy

This repository has a **single remote**: **`origin`**.

| Remote | URL | Fetch | Push | PRs |
|--------|-----|-------|------|-----|
| **`origin`** | `https://github.com/cmelhauser/global-unified-cat-model.git` | Yes | **Yes** | **Yes** — base `develop` for ongoing work; base `main` only when stabilizing a release |

```bash
./scripts/setup_git_remotes.sh
git push -u origin HEAD
# Ongoing development:
gh pr create --repo cmelhauser/global-unified-cat-model --base develop --head "$(git branch --show-current)"
# Stable-release work only:
gh pr create --repo cmelhauser/global-unified-cat-model --base main --head "$(git branch --show-current)"
```

Do not add a second remote for day-to-day work. CI runs on pull requests to
`main` and `develop`, on pushes to those branches, and on `v*` tags.

Branch and tag structure, including the release procedure, is defined in
[`RELEASE_PROCESS.md`](RELEASE_PROCESS.md). Branch names never encode a
version; versions exist only as tags.
