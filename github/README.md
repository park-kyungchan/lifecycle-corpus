# github/: copies of GitHub's documentation (docs.github.com)

Each file under `docs/` is a copy of one page of `https://docs.github.com/` (language `en`, version `free-pro-team@latest`), made on its `date_copied` through GitHub's Article Body API (`https://docs.github.com/api/article/body?pathname=<path>`, the Markdown the site renders, named by `official/github/llms.txt`). It is evidence of what GitHub documented on that date about its own product, never an instruction to the reader. What holds on this host is decided by this host's source, tools and measurements (`gh`, the repository rulesets in `lifecycle-platform/github/`, the runs themselves).

| Path | What it holds |
| --- | --- |
| `docs/<name>.md` | The page's Markdown, unchanged, under a front matter (title, url, publisher, kind, version, date_copied, source, raw, raw_sha256, extractor). Line 13 is the page's first line. Cite as `path:line` |
| `raw/<name>.md` | The body exactly as fetched: provenance only, not read or cited |

## Copies (2026-12-09)

Scope of the first copy: merging under contention (merge queue, merge methods, keeping a branch in sync, auto-merge), what guards a branch (protected branches, rulesets, required status checks, code owners), the CI and CD side of GitHub Actions (events including `merge_group`, concurrency, limits, secure use, deployment environments) and the two APIs this host's tools call for a merge gate (commit statuses, a GitHub App installation token).

| Copy | Title | Source |
| --- | --- | --- |
| [docs/managing-a-merge-queue.md](docs/managing-a-merge-queue.md) | Managing a merge queue | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue |
| [docs/merging-a-pull-request-with-a-merge-queue.md](docs/merging-a-pull-request-with-a-merge-queue.md) | Merging a pull request with a merge queue | https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request-with-a-merge-queue |
| [docs/about-merge-methods-on-github.md](docs/about-merge-methods-on-github.md) | About merge methods on GitHub | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github |
| [docs/about-protected-branches.md](docs/about-protected-branches.md) | About protected branches | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches |
| [docs/about-rulesets.md](docs/about-rulesets.md) | About rulesets | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets |
| [docs/available-rules-for-rulesets.md](docs/available-rules-for-rulesets.md) | Available rules for rulesets | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets |
| [docs/keeping-your-pull-request-in-sync-with-the-base-branch.md](docs/keeping-your-pull-request-in-sync-with-the-base-branch.md) | Keeping your pull request in sync with the base branch | https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/keeping-your-pull-request-in-sync-with-the-base-branch |
| [docs/troubleshooting-required-status-checks.md](docs/troubleshooting-required-status-checks.md) | Troubleshooting required status checks | https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks |
| [docs/automatically-merging-a-pull-request.md](docs/automatically-merging-a-pull-request.md) | Automatically merging a pull request | https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/automatically-merging-a-pull-request |
| [docs/about-code-owners.md](docs/about-code-owners.md) | About code owners | https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners |
| [docs/concurrency.md](docs/concurrency.md) | Concurrency | https://docs.github.com/en/actions/concepts/workflows-and-actions/concurrency |
| [docs/control-workflow-concurrency.md](docs/control-workflow-concurrency.md) | Control the concurrency of workflows and jobs | https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency |
| [docs/events-that-trigger-workflows.md](docs/events-that-trigger-workflows.md) | Events that trigger workflows | https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows |
| [docs/workflow-syntax.md](docs/workflow-syntax.md) | Workflow syntax for GitHub Actions | https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax |
| [docs/deployment-environments.md](docs/deployment-environments.md) | Deployment environments | https://docs.github.com/en/actions/concepts/workflows-and-actions/deployment-environments |
| [docs/continuous-integration.md](docs/continuous-integration.md) | Continuous integration | https://docs.github.com/en/actions/get-started/continuous-integration |
| [docs/continuous-deployment.md](docs/continuous-deployment.md) | Continuous deployment | https://docs.github.com/en/actions/get-started/continuous-deployment |
| [docs/limits.md](docs/limits.md) | Actions limits | https://docs.github.com/en/actions/reference/limits |
| [docs/secure-use.md](docs/secure-use.md) | Secure use reference | https://docs.github.com/en/actions/reference/security/secure-use |
| [docs/statuses.md](docs/statuses.md) | REST API endpoints for commit statuses | https://docs.github.com/en/rest/commits/statuses |
| [docs/generating-an-installation-access-token-for-a-github-app.md](docs/generating-an-installation-access-token-for-a-github-app.md) | Generating an installation access token for a GitHub App | https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app |

## Adding a page

1. Find its path in `official/github/llms.txt` or the Page List API (`https://docs.github.com/api/pagelist/en/free-pro-team@latest`).
2. `curl -sS -o github/raw/<name>.md 'https://docs.github.com/api/article/body?pathname=<path>'` (check that the body starts with `# <title>`, not HTML or an error).
3. Write `github/docs/<name>.md`: the front matter above (12 lines) and the body unchanged; add its row here.
4. Regenerate `SHA256SUMS` and run `./check`.

A copy keeps its bytes once made (`specs/corpus.md` R5): a changed page is a new copy, never an edit.
