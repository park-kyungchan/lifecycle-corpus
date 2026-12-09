---
title: "Troubleshooting required status checks"
url: https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks
publisher: GitHub
kind: documentation
version: free-pro-team@latest
date_copied: 2026-12-09
source: "https://docs.github.com/api/article/body?pathname=/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks"
raw: github/raw/troubleshooting-required-status-checks.md
raw_sha256: fa798e768129f34b91329035339648fa4cc4b5d90fad2fa58ea920840ea64458
extractor: "curl of the Article Body API (rendered Markdown, served by GitHub), body unchanged"
---
# Troubleshooting required status checks

Resolve common errors and unblock merging or pushing to protected branches by troubleshooting required status checks.

Use these checks when a required status check blocks merging or pushing to a protected branch. See [Status checks](/en/pull-requests/reference/status-checks).

* A required status check must have completed successfully in the chosen repository during the past seven days.
* If a check and a commit status have the same name, both must pass when that name is required. See [REST API endpoints for checks](/en/rest/checks).
* If branch protection requires your branch to be up-to-date, merge or rebase the base branch into your branch. See [About protected branches](/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-status-checks-before-merging) and [About Git rebase](/en/get-started/using-git/about-git-rebase).

If required status checks have not passed, pushing to a protected branch returns an error similar to this.

```shell
remote: error: GH006: Protected branch update failed for refs/heads/main.
remote: error: Required status check "ci-build" is failing
```

> [!NOTE]
> Pull requests that are up-to-date and pass required status checks can be merged locally and pushed to the protected branch. You can do this without running status checks on the merge commit itself.

## Required check needs to succeed against the latest commit SHA

Check the following if a required check is still blocking a pull request.

* Required checks must pass on the latest commit SHA. Checks from earlier commits don't satisfy the requirement.
* Successful check statuses are `success`, `skipped`, and `neutral`. See [Status checks](/en/pull-requests/reference/status-checks).

## Conflicts between head commit and test merge commit

Use the pull request status checks box to identify which commit must pass.

| Status check source             | What must pass        | What you may see                      |
| ------------------------------- | --------------------- | ------------------------------------- |
| Test merge commit has a status  | The test merge commit | `Showing checks for the merge commit` |
| Test merge commit has no status | The head commit       | Checks for the latest head commit     |

See [REST API endpoints for pull requests](/en/rest/pulls/pulls#get-a-pull-request).

## Checks from some workflow jobs are not evaluated

A GitHub Actions workflow run can report checks that do not appear in a pull request's checks section or satisfy required status checks in a branch ruleset. For checks created by workflow jobs to be evaluated for a pull request, the workflow run must be triggered by one of these events:

* `push`
* `pull_request`
* `pull_request_review`
* `pull_request_target`
* `deployment`
* `deployment_status`

For example, if a workflow is triggered by `workflow_dispatch` on a pull request's head branch, checks reported by its jobs do not appear in the pull request's checks section. Even if the checks pass for the head commit, they do not satisfy a required status check in a branch ruleset.

Check the event that triggered the workflow run. If the workflow uses another event, update its `on` configuration to use an eligible event appropriate for your workflow, such as `pull_request`. See [Events that trigger workflows](/en/actions/reference/workflows-and-actions/events-that-trigger-workflows).

This restriction applies only to checks created by workflow jobs, not to checks created by an external GitHub App.

Merge queues require the separate `merge_group` event. See [Status checks with GitHub Actions and a Merge queue](#status-checks-with-github-actions-and-a-merge-queue).

## Check runs created with `GITHUB_TOKEN` stay "Expected"

A required check can show as "Expected" and "Waiting for status to be reported" in the merge box, even though the check run completed successfully on the head commit. This can happen when the `GITHUB_TOKEN` is used in a workflow to make an explicit call to the REST API to create a check run. See [REST API endpoints for check runs](/en/rest/checks/runs).

GitHub Actions creates a separate check suite for each workflow run, and you can't choose a check suite when you create a check run. A check run created this way can be added to any existing GitHub Actions check suite on the commit, not necessarily the one for the workflow run that created it.

This matters because required status checks only evaluate the latest check suite for each workflow. If the check run is attached to an older workflow run, and the same workflow has a newer run on the commit, the check run doesn't count toward the requirement. It can still appear as successful when you list check runs for the commit with the REST API.

We recommend that you don't use the `GITHUB_TOKEN` to create check runs manually with the API. Instead, use one of these approaches:

* Report the result as a commit status. Commit statuses aren't part of a check suite, and you can create them with the `GITHUB_TOKEN` when the workflow has the `statuses: write` permission. See [REST API endpoints for commit statuses](/en/rest/commits/statuses).
* Create the check run with a GitHub App token instead of the `GITHUB_TOKEN`. See [Making authenticated API requests with a GitHub App in a GitHub Actions workflow](/en/apps/creating-github-apps/authenticating-with-a-github-app/making-authenticated-api-requests-with-a-github-app-in-a-github-actions-workflow).
* Create the check run through a job. Every job in a workflow run creates its own check run automatically, in the correct check suite. Put the logic for your check in a dedicated job, and require that job's check.

If you change the source of a required check, make sure your ruleset or branch protection rule expects the new source. See [Required status checks from unexpected sources](#required-status-checks-from-unexpected-sources).

## Handling skipped but required checks

| Cause                                                                                                                                                                                                                                                                                                                                                                                       | Result                                                        | How to fix or check                                                                                                                                                                                          |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| A workflow is skipped by [path filtering](/en/actions/reference/workflows-and-actions/workflow-syntax#onpushpull_requestpull_request_targetpathspaths-ignore), [branch filtering](/en/actions/reference/workflows-and-actions/workflow-syntax#onpull_requestpull_request_targetbranchesbranches-ignore), or a [commit message](/en/actions/how-tos/manage-workflow-runs/skip-workflow-runs) | Associated checks stay in a "Pending" state and block merging | Avoid requiring workflows that can be skipped.                                                                                                                                                               |
| A job is skipped by a conditional                                                                                                                                                                                                                                                                                                                                                           | The job reports "Success"                                     | See [Using conditions to control job execution](/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-jobs-with-conditions).                                                                 |
| A job depends on a failed job                                                                                                                                                                                                                                                                                                                                                               | The dependent job is skipped and may not block merging        | Use `always()` with `needs` for required checks that depend on other jobs. See [Using jobs in a workflow](/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-jobs#defining-prerequisite-jobs). |

### Example

This workflow requires a successful `build` job, but runs only when a pull request changes files in `scripts`.

```yaml
name: ci
on:
  pull_request:
    paths:
      - 'scripts/**'
jobs:
  build:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        node-version: [12.x, 14.x, 16.x]
    steps:
    - uses: actions/checkout@v6
    - name: Use Node.js ${{ matrix.node-version }}
      uses: actions/setup-node@v7
      with:
        node-version: ${{ matrix.node-version }}
        cache: 'npm'
    - run: npm ci
    - run: npm run build --if-present
    - run: npm test
```

A pull request that only changes a file in the repository root will not trigger this workflow. If `build` is required, the pull request is blocked with "Waiting for status to be reported."

### Status checks with GitHub Actions and a Merge queue

If a merge queue requires a GitHub Actions check, trigger the workflow with the `merge_group` event.

> [!NOTE]
> If your repository uses GitHub Actions to perform required checks on pull requests in your repository, you need to update the workflows to include the `merge_group` event as an additional trigger. Otherwise, status checks will not be triggered when you add a pull request to a merge queue. The merge will fail as the required status check will not be reported. The `merge_group` event is separate from the `pull_request` and `push` events.

Example trigger configuration:

```yaml
on:
  pull_request:
  merge_group:
```

See [Events that trigger workflows](/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#merge_group).

## Required status checks from unexpected sources

A protected branch can also require a status check from a specific GitHub App. If you see a message similar to the following, verify that the check listed in the merge box was set by the expected app.

```text
Required status check "build" was not set by the expected GitHub App.
```