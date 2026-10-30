# Git remotes policy

This repository has a **single remote**: **`origin`**.

| Remote | URL | Fetch | Push | PRs |
|--------|-----|-------|------|-----|
| **`origin`** | `https://github.com/cmelhauser/global-unified-cat-model.git` | Yes | **Yes** | **Yes** — base `develop`; `main` changes only through the promote merge in [RELEASE_PROCESS.md](RELEASE_PROCESS.md) |

```bash
./scripts/setup_git_remotes.sh
git push -u origin HEAD
# Topic branch -> develop (main is updated only by the release promote merge):
gh pr create --repo cmelhauser/global-unified-cat-model --base develop --head "$(git branch --show-current)"
```

Do not add a second remote for day-to-day work. CI runs on pull requests to
`main` and `develop`, on pushes to those branches, and on `v*` tags (a push to `develop` runs only the Python 3.12 job and a Markdown/docs-only change runs only the policy check; see the header of `.github/workflows/tests.yml`).

Branch and tag structure, including the release procedure, is defined in
[`RELEASE_PROCESS.md`](RELEASE_PROCESS.md). Branch names never encode a
version; versions exist only as tags.
