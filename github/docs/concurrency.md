---
title: "Concurrency"
url: https://docs.github.com/en/actions/concepts/workflows-and-actions/concurrency
publisher: GitHub
kind: documentation
version: free-pro-team@latest
date_copied: 2026-12-09
source: "https://docs.github.com/api/article/body?pathname=/en/actions/concepts/workflows-and-actions/concurrency"
raw: github/raw/concurrency.md
raw_sha256: 4a53a3a19746803e07f0c9d8db3642c16dda9455d7c5a16415cabb7f3f6baefa
extractor: "curl of the Article Body API (rendered Markdown, served by GitHub), body unchanged"
---
# Concurrency

Learn about running workflows and jobs simultaneously.

By default, GitHub Actions allows multiple jobs within the same workflow, multiple workflow runs within the same repository, and multiple workflow runs across a repository owner's account to run concurrently. This means that multiple instances of the same workflow or job can run at the same time, performing the same steps.

GitHub Actions also allows you to disable concurrent execution. This can be useful for controlling your account’s or organization’s resources in situations where running multiple workflows or jobs at the same time could cause conflicts or consume more runner compute and storage than expected. For example, you might want to prevent multiple deployments from running at the same time, or cancel linters checking outdated commits.

When you limit concurrency, by default only one run can be pending in a concurrency group—any additional pending runs cancel the previous one. If you need runs to execute sequentially without being canceled, you can opt in to queuing, which allows multiple runs to wait in line and execute in order.

To start controlling concurrency in your own workflows with the `concurrency` keyword, see [Control the concurrency of workflows and jobs](/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency).