---
title: "Deployment environments"
url: https://docs.github.com/en/actions/concepts/workflows-and-actions/deployment-environments
publisher: GitHub
kind: documentation
version: free-pro-team@latest
date_copied: 2026-12-09
source: "https://docs.github.com/api/article/body?pathname=/en/actions/concepts/workflows-and-actions/deployment-environments"
raw: github/raw/deployment-environments.md
raw_sha256: 5d5423f4e70c06f84973f1f8fa3542f1ee024529c537348b7e1d558be1ac4bb7
extractor: "curl of the Article Body API (rendered Markdown, served by GitHub), body unchanged"
---
# Deployment environments

You can create and deploy to different environments.

Environments are used to describe a general deployment target like `production`, `staging`, or `development`. When a GitHub Actions workflow deploys to an environment, the environment is displayed on the main page of the repository. You can use environments to require approval for a job to proceed, restrict which branches can trigger a workflow, gate deployments with custom deployment protection rules, or limit access to secrets. For more information about creating environments, see [Managing environments for deployment](/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments).

Each job in a workflow can reference a single environment. Any protection rules configured for the environment must pass before a job referencing the environment is sent to a runner. The job can access the environment's secrets only after the job is sent to a runner.

When a workflow references an environment, the environment will appear in the repository's deployments. For more information about viewing current and previous deployments, see [Viewing deployment history](/en/actions/how-tos/deploy/configure-and-manage-deployments/view-deployment-history).