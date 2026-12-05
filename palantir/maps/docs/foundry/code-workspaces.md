Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/code-workspaces

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/code-workspaces/code-viewer.md · Documentation | Code Workspaces > Code viewer · copied 2026-12-05 · 58 lines
  - 15 Browse code · 32 Compare changes · 42 Share code · 52 Continue in an editor
- palantir/docs/foundry/code-workspaces/code-workspaces-faq.md · Documentation | Code Workspaces > FAQ · copied 2026-12-05 · 203 lines
  - 11 › Can I use PySpark in Code Workspaces? · 56 › Can I make API calls in Code Workspaces? · 60 › Which IDEs are supported by Code Workspaces? · 64 › What code appears in the code viewer? · 68 › Does the code viewer require an existing or running workspace? · 72 › Why does the code viewer open when I start a VS Code workspace? · 78 › Which packages are not supported by Code Workspaces?
  - 87 › Why does the code in my repository have JSON formatting? · 91 › Can I use my own packages? · 95 › Why does the Code Repository backing my Code Workspace not have a **Libraries** tab? · 99 › Can I write or edit code in Code Repositories that does not come from my Code Workspace? · 105 › Why do my colleagues see a different view compared to mine?
  - 111 › Can I import extra LaTeX packages to render my R Markdown file? · 137 › Can I use custom fonts in my R Markdown file? · 161 › How can I prevent my Jupyter® workspace from pausing while my code is running? · 188 › How can I download files from my Jupyter or RStudio Code Workspace?
- palantir/docs/foundry/code-workspaces/compute-usage.md · Documentation | Code Workspaces > Compute usage · copied 2026-12-05 · 112 lines
  - 15 Pricing · 71 › VS Code Usage Pricing · 75 View workspace utilization · 81 Measuring Foundry compute · 98 Investigating Foundry compute usage with Code Workspaces · 102 Understanding drivers of Foundry compute usage in Code Workspaces
- palantir/docs/foundry/code-workspaces/data.md · Documentation | Code Workspaces > Interact with data · copied 2026-12-05 · 643 lines
  - 13 › Security · 19 › Resource considerations · 25 › Dataset branching · 31 Read data · 53 › Tabular datasets · 167 › Non-tabular datasets · 243 › Restricted views · 259 › Filter dataset files · 302 › Filter tabular datasets · 544 › Column and row filters together · 585 Write data · 605 › Transaction types · 617 › Example code snippets
- palantir/docs/foundry/code-workspaces/external-systems.md · Documentation | Code Workspaces > Interact with external systems · copied 2026-12-05 · 78 lines
  - 19 Setting up a source · 23 Sources in a Jupyter workspace · 41 Sources in an RStudio® workspace · 62 Sources in published applications · 68 Sources and workspace security
- palantir/docs/foundry/code-workspaces/getting-started.md · Documentation | Code Workspaces > Getting started · copied 2026-12-05 · 213 lines
  - 13 Backing code repository · 22 Launch a code workspace · 42 › Advanced settings · 60 Transforms · 64 Import data · 76 Import packages · 80 › JupyterLab® Packages · 96 › CRAN · 104 Publish your code · 114 Branch your code workspace · 126 Share your code workspace · 138 Restart a code workspace · 150 Code workspace lifecycle · 158 Save work in a code workspace · 166 › Code syncs
  - 172 › Checkpoints · 194 › Manage data files
- palantir/docs/foundry/code-workspaces/jupyterlab.md · Documentation | Code Workspaces > JupyterLab® · copied 2026-12-05 · 557 lines
  - 29 JupyterLab® settings · 33 › Continuous hinting · 37 Applications panel · 41 › Select an application type · 55 Dash applications · 81 Streamlit applications · 104 TensorBoard™ · 114 AIP agent · 120 › Configure the agent · 128 › Common AIP agent use cases · 137 Jupyter® Notebook transforms · 170 Managed conda/PyPI environments in Jupyter® Notebooks · 192 › Usage
- palantir/docs/foundry/code-workspaces/ontology.md · Documentation | Code Workspaces > Interact with the Ontology · copied 2026-12-05 · 178 lines
  - 17 Create a new Ontology SDK · 29 Select data entities · 44 Change the selected Ontology · 50 Publish new Ontology SDK versions · 65 Use Ontology SDK versions in code · 73 Use the Ontology SDK · 88 Basic usage examples · 92 › Python OSDK usage example · 148 › R OSDK usage example
- palantir/docs/foundry/code-workspaces/overview.md · Documentation | Code Workspaces > Overview · copied 2026-12-05 · 63 lines
  - 15 Key features · 37 When to use Code Workspaces · 49 Learn more
- palantir/docs/foundry/code-workspaces/palantir-provided-models.md · Documentation | Code Workspaces > Palantir-provided models · copied 2026-12-05 · 109 lines
  - 13 Prerequisites · 17 Palantir-provided model setup in Code Workspaces · 21 Add a Palantir-provided model to your notebook · 37 › Using the language model to generate completions · 50 Embeddings
- palantir/docs/foundry/code-workspaces/rstudio.md · Documentation | Code Workspaces > RStudio® Workbench · copied 2026-12-05 · 262 lines
  - 27 Shiny® · 48 › Configure Shiny® applications to automatically reconnect · 61 R Transform · 100 Markdown Reports · 108 › Publish reports from an RStudio® workspace · 122 › View previous report versions · 132 Managed conda environments in RStudio® · 156 › Get started
- palantir/docs/foundry/code-workspaces/security.md · Documentation | Code Workspaces > Security · copied 2026-12-05 · 81 lines
  - 13 Identity and platform permissions · 31 Session isolation and data controls · 40 Developer tools and AI-assisted features · 46 Audit and usage visibility · 50 Restricted outputs mode
- palantir/docs/foundry/code-workspaces/training-models.md · Documentation | Code Workspaces > Train and interact with models · copied 2026-12-05 · 211 lines
  - 23 Add models to the workspace · 37 Available snippets · 45 › Publish model version · 64 › Download model · 76 › Deploy model for inference · 88 Develop model adapters · 98 Model output class · 106 Model input class · 115 › Download models · 130 › Initialize model adapters · 150 › Deploy models for inference · 193 Transforms
- palantir/docs/foundry/code-workspaces/troubleshooting.md · Documentation | Code Workspaces > Troubleshooting · copied 2026-12-05 · 150 lines
  - 13 Error messages and suggested resolution · 15 › Error: Unauthorized - Session is no longer valid. It may have timed out. Please refresh the page. · 24 › Error: The content is blocked. Contact the site owner to fix the issue. · 34 › Error: package or namespace load failed · 51 › Error: Failed building wheel when installing a pip package
  - 107 › Error: Attempting to sync data to Code Repository failed · 128 › File download or upload errors · 134 › File load errors
