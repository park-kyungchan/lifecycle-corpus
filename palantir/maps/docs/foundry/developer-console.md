Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/developer-console

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/developer-console/application-metrics.md · Documentation | Core concepts > Application metrics · copied 2026-12-05 · 37 lines
  - 25 Configure time periods · 31 API latency
- palantir/docs/foundry/developer-console/application-restrictions.md · Documentation | Core concepts > Application restrictions · copied 2026-12-05 · 213 lines
  - 21 Configure application restrictions · 40 › Restricted applications · 73 › Unrestricted applications · 87 Create an unrestricted application · 99 Request a scope at authorization time · 126 Migrate to API security · 132 › No access to underlying service endpoints · 148 › No implicit operation grants · 156 › Migration steps · 172 › Scope prefixes · 189 Standalone OAuth clients \[Legacy]
  - 209 See also
- palantir/docs/foundry/developer-console/branching-integration.md · Documentation | Core concepts > Branching Developer Console applications · copied 2026-12-05 · 308 lines
  - 13 Capabilities · 32 Limitations · 38 Prerequisites · 53 Application restrictions across branches · 59 › Review unused resource restrictions · 71 Develop on a global branch · 75 › Open the application on a branch · 86 › Update resources and generate an SDK · 100 › Run a development server · 125 › Preview a pull request · 140 Use an embedded application in Workshop
  - 179 Migrate an existing repository · 192 › Upgrade the repository template · 213 › Update dependencies and scripts · 246 › Register the branch plugin · 263 › Install dependencies and verify the migration · 284 Review and merge changes · 294 › Resolve conflicts when rebasing
- palantir/docs/foundry/developer-console/create-application.md · Documentation | How-to guides > Create a new application · copied 2026-12-05 · 93 lines
  - 18 Create an application using Developer Console · 41 › Resources · 70 Set application restrictions after creation · 81 Ontology-specific documentation · 89 Next steps
- palantir/docs/foundry/developer-console/create-embedded-ontology-application.md · Documentation | How-to guides > Create an offline-capable application with the embedded ontology · copied 2026-12-05 · 195 lines
  - 13 Prerequisites · 22 1. Enable WebAssembly execution in the content security policy · 36 2. Bootstrap a repository with the embedded Ontology React template · 52 3. Configure your application · 54 › Verify environment configuration · 77 › Configure objects to be synced · 105 4. Develop your application · 121 5. Deploy your application · 136 6. Install as a progressive web app
  - 140 › Install the application · 153 › Use the application offline · 161 Enable peering (optional) · 175 Common issues · 177 › CORS errors · 186 › Build failures with dev-dist · 190 Next steps
- palantir/docs/foundry/developer-console/deploy-custom-application-on-foundry.md · Documentation | Core concepts > Hosting an application on Foundry · copied 2026-12-05 · 326 lines
  - 33 Prepare your application · 37 › Single-page application rendering · 41 › Updating the redirect URL · 50 › Prepare the asset · 56 › Limits · 67 › Check subdomain support availability · 73 Set up the domain · 77 Host your website on a subdomain · 94 Host your website on a custom domain · 102 › Prerequisites · 106 › Request a custom domain · 126 › Register subdomains under a custom domain
  - 132 Website hosting on externally managed domains · 146 Upload your assets and deploy · 154 › Upload assets using the Developer Console · 171 › Upload-only mode for asynchronous scanning · 191 Grant website access · 198 Advanced configuration · 202 › Content security policy · 212 › Cross-origin resource sharing (CORS) · 226 Route matching rules · 258 Custom 404 page
  - 262 Website hosting questions · 266 › How do I upload without deploying to production? · 270 › Should I upload pre-compressed assets? · 274 › How are assets cached? · 280 › Why does a progressive web application break website previews? · 284 › Does Marketplace rewrite my production environment file? · 288 › Which ingress rules apply to my website? · 292 › How do I change my website domain?
  - 305 Troubleshooting · 307 › Website hosting is unsupported for your environment · 317 › `SiteAssetScanning:ScanningInProgress` error
- palantir/docs/foundry/developer-console/how-to-add-to-existing-typescript.md · Documentation | How-to guides > Add OSDK to an existing application · copied 2026-12-05 · 128 lines
  - 15 1: Prerequisites · 17 › Create a Developer Console application · 21 › Set up your token · 29 › Check Node version · 37 2: Add the OSDK to an existing Project · 39 › Set up the NPM registry · 57 › Optional: Set up certificate · 65 › Install the latest version of the SDK · 75 › Initialize the Foundry client to start developing · 106 › Use OSDK React packages (optional)
- palantir/docs/foundry/developer-console/how-to-bootstrapping-java.md · Documentation | How-to guides > Bootstrap a Java application · copied 2026-12-05 · 130 lines
  - 13 Create a Developer Console application · 17 › Set up a personal access token · 29 Confirm Java version · 37 Install the latest version of OSDK · 65 Develop your Java application · 69 › Initialize a Foundry Client with a user token · 88 › Initialize a Foundry Client with OAuth · 110 › Override the ontology API name
- palantir/docs/foundry/developer-console/how-to-bootstrapping-python.md · Documentation | How-to guides > Bootstrap a Python application · copied 2026-12-05 · 78 lines
  - 13 1: Prerequisites · 15 › Create a Developer Console application · 19 › Set up your token · 27 › Check Python version · 35 › Optional: Set up certificate · 55 2: Install the latest version of your SDK · 63 › Develop your frontend application
- palantir/docs/foundry/developer-console/how-to-bootstrapping-server-side-typescript.md · Documentation | How-to guides > Bootstrap a back-end TypeScript application · copied 2026-12-05 · 137 lines
  - 15 1. Create an OSDK package using Developer Console · 53 2. Install the generated SDK package · 57 3. Use the OSDK in your code project · 61 › Client and OAuth creation · 92 › Access the Ontology
- palantir/docs/foundry/developer-console/how-to-bootstrapping-typescript.md · Documentation | How-to guides > Bootstrap a TypeScript application · copied 2026-12-05 · 108 lines
  - 15 1: Prerequisites · 17 › Create a Developer Console application · 21 › Set up your token · 29 › Check Node version · 37 2. Quick start with `@osdk/create-app` · 39 › Create your frontend application · 58 › Develop your frontend application · 92 Troubleshooting · 94 › Generated code uses the legacy `FoundryClient` and `PublicClientAuth` imports
- palantir/docs/foundry/developer-console/how-to-create-backend-service-app-different-org.md · Documentation | How-to guides > Create an application in a different organization · copied 2026-12-05 · 59 lines
  - 34 Share the application with your organization · 44 Enable the application on your organization
- palantir/docs/foundry/developer-console/manage-node-version-in-foundry-code-repository.md · Documentation | How-to guides > Manage Node.js version in a Foundry code repository · copied 2026-12-05 · 45 lines
  - 17 Add an `.nvmrc` file · 27 Use the specified version · 35 Configure CI to use the `.nvmrc` version
- palantir/docs/foundry/developer-console/marketplace-installation.md · Documentation | Core concepts > Install an application with Marketplace · copied 2026-12-05 · 239 lines
  - 22 Packaging and installing a Developer Console application · 31 › Packaging an application in DevOps · 40 › Installing an application · 52 › Compass-managed permissions · 66 › Upgrading an application · 74 › Application parameters remapping · 144 › Custom workshop widget integration · 148 › Limitations · 154 Packaging and templating Developer Console associated source code
  - 158 › Templatization (Beta) · 205 Handling API name changes · 219 › Fully qualified names · 225 › Use separate spaces · 229 › Interfaces · 237 › Modify API names manually
- palantir/docs/foundry/developer-console/oauth-clients.md · Documentation | Core concepts > Standalone OAuth clients (legacy) · copied 2026-12-05 · 49 lines
  - 19 Migrate standalone OAuth clients · 39 Manage a standalone OAuth client in Developer Console
- palantir/docs/foundry/developer-console/ontology-mcp.md · Documentation | Core concepts > Ontology MCP · copied 2026-12-05 · 13 lines
- palantir/docs/foundry/developer-console/overview.md · Developer Console · copied 2026-11-20 · 120 lines
  - 55 › Application overview · 67 › OAuth and restrictions · 75 › SDK documentation · 89 › Sharing and tokens · 95 › Web hosting · 103 › Metrics · 111 › MCP
- palantir/docs/foundry/developer-console/permissions.md · Documentation | Core concepts > Permissions · copied 2026-12-05 · 188 lines
  - 13 User permissions · 34 › Linked OAuth client · 48 › Delegating application management · 55 › Create applications · 62 › Website hosting · 72 Application permissions · 81 › Permission types · 92 › Example · 100 Resource access restrictions · 108 › When dependencies change · 120 › When removing resources · 134 Migrate to Compass-managed user permissions · 140 › User permissions \[Legacy]
  - 152 › Migration steps · 170 › Website viewer permissions · 178 › Marketplace applications
