Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/apollo/; do not edit it by hand.

# Docs map: apollo/managing-environments

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/apollo/managing-environments/best-practices.md · Documentation | Managing Environments > Best practices for deploying software to new Environments · copied 2026-12-05 · 59 lines
  - 17 Apollo Modules · 27 Variables · 41 One-time setup · 52 Promotion pipelines
- palantir/docs/apollo/managing-environments/connect-new-environment.md · Documentation | Managing Environments > Create and connect a new Apollo Environment · copied 2026-12-05 · 92 lines
  - 13 Prerequisites · 17 Create a new Environment · 50 Connect Environment to Apollo · 52 › Deploy Apollo Agent to cluster · 72 › Connect Environment to Kubernetes cluster
- palantir/docs/apollo/managing-environments/create-maintenance-window-overrides.md · Documentation | Managing Environments > Create maintenance window overrides · copied 2026-12-05 · 59 lines
  - 25 Create Environment-level maintenance window overrides · 41 Create Entity-level maintenance window overrides · 49 Remove a maintenance window override
- palantir/docs/apollo/managing-environments/delete-environment.md · Documentation | Managing Environments > Deleting an Environment · copied 2026-12-05 · 17 lines
- palantir/docs/apollo/managing-environments/detached-mode.md · Documentation | Managing Environments > Detached mode · copied 2026-12-05 · 56 lines
  - 15 How detached mode works · 25 Check whether an Environment is detached · 50 What works differently in the Hub
- palantir/docs/apollo/managing-environments/editing-environment-management-settings.md · Documentation | Managing Environments > Editing Environment management settings · copied 2026-12-05 · 35 lines
- palantir/docs/apollo/managing-environments/environment-config.md · Documentation | Managing Environments > Environment Config · copied 2026-12-05 · 65 lines
  - 11 Recommended uses of Environment Config · 15 Updating Environment Config · 33 Using Environment Config
- palantir/docs/apollo/managing-environments/environment-connection-settings.md · Documentation | Managing Environments > Configure Environment connection settings · copied 2026-12-05 · 102 lines
  - 15 Connection setting options · 17 › Unknown · 24 › Connected agents · 37 › Intermittent agents · 50 › No connection expected · 62 › Relayed from another Hub · 75 Manage connection settings · 77 › View current connection settings · 83 › Edit connection settings
- palantir/docs/apollo/managing-environments/environment-edit-source.md · Documentation | Managing Environments > Configure Environment edit source · copied 2026-12-05 · 74 lines
  - 14 Edit source options · 16 › Edit on this Hub · 27 › Edit on another Hub · 41 › Copy of another Hub · 56 Manage edit source · 58 › View current edit source · 64 › Switching edit source
- palantir/docs/apollo/managing-environments/environment-settings.md · Documentation | Managing Environments > Configure Environment settings · copied 2026-12-05 · 253 lines
  - 24 Artifact Registries · 32 Maintenance and suppression windows · 50 Display metadata · 64 Edit settings manually · 70 › Set default Release Channel · 92 › Environment and Entity maintenance windows · 157 › Ignored dependencies · 172 › Dependency groups · 249 › Default behavior
- palantir/docs/apollo/managing-environments/overview.md · Documentation | Managing Environments > Overview · copied 2026-12-05 · 66 lines
- palantir/docs/apollo/managing-environments/spoke-environment-prerequisites.md · Documentation | Managing Environments > Spoke Environment prerequisites · copied 2026-12-05 · 38 lines
  - 11 Overview · 15 › Kubernetes distribution · 21 › Compute requirements · 30 › Networking requirements · 36 › Kubernetes cluster permissions
- palantir/docs/apollo/managing-environments/suppression-windows-and-cancelling-plans.md · Documentation | Managing Environments > Suppression windows and canceling Plans · copied 2026-12-05 · 107 lines
  - 37 Create an Environment-level manual suppression window · 51 › (Optional) Override the required number of auto-suppressed Entities for Environment-level auto-suppression · 59 Create an Entity-level manual suppression window · 71 Remove a suppression window · 83 Cancel active Plans · 95 › Create a short suppression window
