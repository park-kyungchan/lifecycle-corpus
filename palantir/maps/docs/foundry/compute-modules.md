Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/compute-modules

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/compute-modules/advanced-custom-client.md · Documentation | Compute modules > Create a custom compute module client (Advanced) · copied 2026-12-05 · 330 lines
  - 11 Why do I need a client? · 17 Custom client responsibilities · 21 › Post the function schema of your compute module (optional) · 27 › Poll for new jobs · 31 › Post the result (output) of the compute module · 39 API reference · 45 `GET` job · 47 › Variables · 110 `POST` result · 112 › Variables · 151 `POST` function schema · 153 › Variables · 171 › Expected status codes
  - 175 › Response parameters · 188 Python example
- palantir/docs/foundry/compute-modules/containers.md · Documentation | Configuration > Containers · copied 2026-12-05 · 550 lines
  - 13 Get started with Docker · 19 › What is Docker? · 26 › Create images · 58 › Build an image: Example · 131 Logs · 137 › Log formats · 250 › Container log sources · 276 Environment variables · 286 › Example · 300 › Reserved environment variables reference
- palantir/docs/foundry/compute-modules/debugging.md · Documentation | Compute modules > Debugging · copied 2026-12-05 · 64 lines
  - 13 Replica status · 27 Replica diagnostics · 47 Upgrade process · 58 › My upgrade is unresponsive
- palantir/docs/foundry/compute-modules/execution-modes.md · Documentation | Configuration > Execution modes · copied 2026-12-05 · 221 lines
  - 11 Function execution mode vs. pipeline execution mode · 19 Function mode permissions · 24 Pipeline mode permissions · 28 Functions execution mode · 37 › Use application permissions · 116 Pipeline execution mode · 129 › Add inputs and outputs · 139 › Interact with inputs and outputs within the compute module · 183 › Access dataset files using the API · 212 › Data provenance and observability
  - 218 › Other considerations
- palantir/docs/foundry/compute-modules/functions.md · Documentation | Configuration > Functions · copied 2026-12-05 · 781 lines
  - 11 Register functions · 17 › Register a function from the Compute Modules application · 57 › Register a function using JSON · 63 › Function type reference · 83 Automatic function schema inference · 99 › Example: Add function schema · 181 › Automatic function discovery with the compute module SDK · 350 › Register the function · 363 Integrate a server · 371 › OpenAPI Specification
  - 522 › Using your server · 551 Functions CLI · 560 › Access the Functions CLI · 573 › Inference · 593 › File plugin · 645 › Build · 685 › Engine options · 711 › Logging · 720 Use compute module functions in TypeScript functions · 728 › Enable resource generation · 737 › Import your compute module function · 750 › Rebuild your code workspace · 754 › Import and use the function
  - 773 › Important considerations
- palantir/docs/foundry/compute-modules/get-started.md · Documentation | Compute modules > Getting started · copied 2026-12-05 · 455 lines
  - 15 Build a compute module-backed function · 33 › Write the compute module locally · 237 › Understand your function code · 247 › Create your first container · 257 Build using Code Repositories · 261 › Prerequisites · 266 › Create a Python compute module code repository · 274 › Write functions in your code repository · 292 › Add Python libraries · 303 › Tag a version
  - 315 › Link the image to your compute module · 322 › Import functions · 332 Build a compute module-backed pipeline · 336 › Prerequisites · 343 › Write the compute module to your local machine · 429 › Deploy your compute module · 436 › Understand your pipeline code · 447 › Create your first container
- palantir/docs/foundry/compute-modules/history.md · Documentation | Compute modules > Compute module history · copied 2026-12-05 · 53 lines
  - 26 Replica history
- palantir/docs/foundry/compute-modules/java-sdk.md · Documentation | SDKs > Java SDK · copied 2026-12-05 · 221 lines
  - 22 Defining functions · 24 › ComputeModule builder · 64 › Defining input/output types · 101 Authentication · 103 › Pipeline mode token · 113 › Application permissions (3PA) · 135 Working with Foundry resources · 137 › Using the Ontology SDK (OSDK) · 172 Logging · 176 › Using SafeLogger (recommended) · 213 Important configuration · 217 GitHub repository
- palantir/docs/foundry/compute-modules/osdk-integration.md · Documentation | Compute modules > OSDK integration · copied 2026-12-05 · 223 lines
  - 13 Prerequisites · 17 › Grant access to the application service user · 25 › Configure your compute module · 49 Use OSDK with local Docker builds (Python) · 53 › Set up your OSDK · 58 › Write your compute module code · 92 › Create your Dockerfile · 112 › Build and push the image · 124 Use OSDK with Code Repositories · 128 › Python · 164 › Java · 202 Marketplace-installed compute modules
- palantir/docs/foundry/compute-modules/overview.md · Documentation | Compute modules > Overview · copied 2026-12-05 · 64 lines
  - 18 Get started with compute modules · 26 Use cases for compute modules · 34 Why use compute modules? · 48 Architecture · 58 Next steps
- palantir/docs/foundry/compute-modules/probes.md · Documentation | Configuration > Probes · copied 2026-12-05 · 92 lines
  - 13 Readiness probe vs. liveness probe · 21 Set up a probe · 30 Exec probe · 43 › Example: Python exec probe · 81 HTTP probe
- palantir/docs/foundry/compute-modules/python-sdk.md · Documentation | SDKs > Python SDK · copied 2026-12-05 · 312 lines
  - 22 Defining functions · 24 › Basic function · 47 › Typed functions (recommended) · 98 › Streaming output · 116 Authentication · 118 › Application permissions (3PA) · 142 Working with Foundry resources · 144 › Using the Ontology SDK · 176 › Reading and writing datasets · 253 Logging · 290 Using sources · 308 GitHub repository
- palantir/docs/foundry/compute-modules/scaling.md · Documentation | Configuration > Scaling · copied 2026-12-05 · 84 lines
  - 15 Minimum replicas · 20 Maximum replicas · 25 Concurrency limit · 31 Autoscaling · 35 › Load thresholds · 55 › Delays · 67 Predictive scaling · 71 Scheduled overrides
- palantir/docs/foundry/compute-modules/sources.md · Documentation | Configuration > Sources · copied 2026-12-05 · 121 lines
  - 15 Add a source to your compute module · 17 › Create a source in Data Connection · 27 › Add the source to the compute module configuration · 33 Access source credentials within a compute module · 85 Python Compute Module SDK · 119 Manage sources
- palantir/docs/foundry/compute-modules/typescript-sdk.md · Documentation | SDKs > TypeScript SDK · copied 2026-12-05 · 287 lines
  - 22 Installation · 34 Defining functions · 36 › Basic usage · 49 › Schema registration · 79 › Streaming output · 136 Logging · 138 › SLS logger (recommended) · 177 Pipeline mode · 179 › Retrieving resource aliases · 190 › Environment detection · 212 Using sources · 214 › Retrieving source credentials · 222 › Validating sources at startup · 252 Retrieving Foundry services
  - 264 Docker configuration · 266 › Dockerfile example · 283 GitHub repository
- palantir/docs/foundry/compute-modules/usage.md · Documentation | Compute modules > Usage and pricing · copied 2026-12-05 · 77 lines
  - 18 Pricing · 59 Scaling configuration for compute modules · 71 Resource configuration for compute modules
- palantir/docs/foundry/compute-modules/volumes.md · Documentation | Configuration > Volumes · copied 2026-12-05 · 116 lines
  - 19 Supported volume types · 23 › Empty directory · 29 › Content directory · 39 Create a volume · 47 Change to a content directory type · 60 Mount a volume to a container · 74 Example use case · 109 Limitations
