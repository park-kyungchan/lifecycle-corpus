Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/apollo/; do not edit it by hand.

# Docs map: apollo/apollo-getting-started

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/apollo/apollo-getting-started/apollo-cli-getting-started.md · Documentation | Getting started > Getting started with the Apollo CLI · copied 2026-12-05 · 252 lines
  - 20 Initial setup · 22 › Download the CLI · 42 › (Optional) Set up CLI command completion · 48 › Authentication · 71 › Set Apollo Hub configuration · 115 › Run a command to verify that the configuration is correct · 145 Example 1: Publishing the Traefik Helm Chart to Apollo using the CLI · 155 › Option 1: Publish a Helm Chart from a Helm Repository
  - 169 › Option 2: Publish a Helm Chart from a local Helm Chart file · 197 › Installing the Published Traefik Product · 207 Example 2: Publishing an Asset to Apollo using the CLI
- palantir/docs/apollo/apollo-getting-started/getting-started-with-apollo.md · Documentation | Getting started > Getting started with Apollo · copied 2026-12-05 · 71 lines
  - 15 1. Connect an Environment · 25 2. Create a Product · 35 3. Install a Product in your Environment · 41 4. (Optional) Change how Apollo manages your deployed software · 59 5. Recall and roll-off · 67 6. SecOps: Vulnerability scanning and SBOMs
- palantir/docs/apollo/apollo-getting-started/glossary.md · Documentation | Getting started > Glossary · copied 2026-12-05 · 233 lines
  - 13 Apollo Agent · 19 Artifact Registry · 25 Change Request · 31 Config override · 37 Constraint · 43 Command · 49 Entity · 55 Environment settings · 59 › Managed Entity · 63 › Unmanaged Entity · 69 Environment · 75 Environment Config · 81 Hub · 87 Ignored dependency · 93 Label · 99 Maintenance window · 105 Module · 111 Operational responsibility · 115 Optional dependency
  - 121 Orchestration Engine · 127 Plan · 133 Product · 139 Product catalog · 145 Product dependency · 151 Product Release · 157 Product Release manifest · 163 Promotion criteria · 169 Recall · 175 Release Channel · 181 Release promotion · 187 Release promotion pipeline · 193 Reported State · 199 Spoke Control Plane · 205 Spoke Environment · 211 Suppression window · 217 Team · 223 Vulnerability
  - 229 Vulnerability Suppression
- palantir/docs/apollo/apollo-getting-started/introduction-environments.md · Documentation | Getting started > Connect an Environment · copied 2026-12-05 · 17 lines
- palantir/docs/apollo/apollo-getting-started/introduction-install.md · Documentation | Getting started > Install a Release · copied 2026-12-05 · 28 lines
- palantir/docs/apollo/apollo-getting-started/introduction-maintenance.md · Documentation | Getting started > Set maintenance windows · copied 2026-12-05 · 115 lines
  - 15 Environment maintenance windows · 97 Product maintenance windows
- palantir/docs/apollo/apollo-getting-started/introduction-manifest.md · Documentation | Getting started > Advanced Release creation · copied 2026-12-05 · 105 lines
  - 13 Configure the Apollo CLI · 17 › Create a Bearer Token · 27 › Store your Apollo URL · 36 Create a new Release with dependencies
- palantir/docs/apollo/apollo-getting-started/introduction-next-steps.md · Documentation | Getting started > Next steps · copied 2026-12-05 · 18 lines
- palantir/docs/apollo/apollo-getting-started/introduction-products.md · Documentation | Getting started > Create a new Product and Product Release · copied 2026-12-05 · 57 lines
  - 13 Create a new Product · 34 Create a new Product Release · 53 › Create Product Releases with additional details and constraints
- palantir/docs/apollo/apollo-getting-started/introduction-promotion.md · Documentation | Getting started > Promote Releases · copied 2026-12-05 · 84 lines
  - 22 Create a new STABLE Release Channel · 30 Set up your pipeline · 42 Test your promotion pipeline
- palantir/docs/apollo/apollo-getting-started/introduction-recall.md · Documentation | Getting started > Recall a Release · copied 2026-12-05 · 36 lines
- palantir/docs/apollo/apollo-getting-started/introduction-welcome.md · Documentation | Getting started > Welcome · copied 2026-12-05 · 47 lines
  - 17 Objectives · 28 Prerequisites
- palantir/docs/apollo/apollo-getting-started/set-up-your-apollo-hub.md · Documentation | Getting started > Set up your Apollo Hub · copied 2026-12-05 · 41 lines
  - 13 Domain name · 22 Kubernetes cluster egress · 28 SSO provider integration
