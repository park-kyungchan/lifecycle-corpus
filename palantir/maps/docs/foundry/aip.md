Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/aip

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/aip/agent-stack.md · The Agent Stack · copied 2026-11-20 · 107 lines
  - 32 › Sessions · 42 › Context items · 52 › Events and state transitions
- palantir/docs/foundry/aip/aip-compute-usage.md · Documentation | AI Platform (AIP) > Compute usage with AIP · copied 2026-12-05 · 622 lines
  - 13 Tokens in AIP · 56 Understanding drivers of compute usage with AIP · 68 › Exporting AIP token usage data · 72 Usage-based pricing compute translation for AIP
- palantir/docs/foundry/aip/aip-features.md · Documentation | AI Platform (AIP) > AIP features · copied 2026-12-05 · 93 lines
  - 13 AIP applications and builder capabilities · 23 › AIP application reference · 37 AIP and the developer toolchain · 41 AIP features in platform applications · 45 › AIP Assist sidebar · 51 › Pipeline Builder · 75 › Automate · 81 › Notepad · 87 › Scheduler
- palantir/docs/foundry/aip/aip-observability.md · Documentation | AI Platform (AIP) > Ontology and AIP observability · copied 2026-12-05 · 13 lines
- palantir/docs/foundry/aip/aip-security.md · Documentation | AI Platform (AIP) > AIP security and privacy · copied 2026-12-05 · 63 lines
  - 17 Is AIP protected by the same security measures as data in Foundry? · 21 Where are AIP third-party-hosted models provided from? · 25 Does the service result in storage of any customer data by third-party-hosted model service providers? · 31 Is customer data being used to retrain models? · 37 Do third-party-hosted model service providers have access to the data in AIP’s prompts?
  - 43 How secure is AIP's leveraging of third-party-hosted model services? · 47 What contractual commitments has Palantir made around the processing of customer data through AI models and beyond? · 51 How does Palantir enable responsible use of AI?
- palantir/docs/foundry/aip/best-practices-prompt-engineering.md · Documentation | AI Platform (AIP) > Best practices for LLM prompt engineering · copied 2026-12-05 · 68 lines
  - 15 Key strategies for effective prompting · 61 Additional prompt engineering resources
- palantir/docs/foundry/aip/bring-your-own-model.md · Documentation | Bring your own model > Bring your own model to AIP · copied 2026-12-05 · 94 lines
  - 15 When to use · 26 Supported applications and features · 43 Unsupported applications and features · 50 Model sources · 57 Features supported for registered models · 59 › LLM rate limits · 69 › Permissions and enablement · 78 Frequently asked questions · 80 › Is it possible to use a self-hosted model? · 84 › Do registered models support Markings?
  - 88 › How are costs handled for registered models? · 92 › Why are AIP Assist and Pipeline Builder's Generate and Explain features not supported?
- palantir/docs/foundry/aip/build-a-proxy-or-federation-layer.md · Documentation | Bring your own model > Build a proxy or federation layer with AIP · copied 2026-12-05 · 34 lines
  - 13 Use cases · 20 Additional prerequisites · 27 How to build a proxy or federation layer with AIP
- palantir/docs/foundry/aip/chat-completion-function-interface-quickstart.md · Documentation | Bring your own model > Register an LLM using function interfaces [Legacy] · copied 2026-12-05 · 263 lines
  - 28 Prerequisites · 33 Tutorial overview · 47 Set up REST source and webhook · 53 › Set up source · 88 › Add webhooks to source · 110 Implement the ChatCompletion interface with a TypeScript function · 123 › Import webhook and interface into a TypeScript repository · 149 › Write a TypeScript function · 248 › Testing
- palantir/docs/foundry/aip/compute-module-backed-models.md · Documentation | Bring your own model > Models backed by compute modules · copied 2026-12-05 · 53 lines
  - 18 Prerequisites · 28 Register and use the model · 51 Next steps
- palantir/docs/foundry/aip/control-llm-data-access-with-markings.md · Documentation | Administration > Control LLM data access with Markings · copied 2026-12-05 · 75 lines
  - 13 How allowed Markings work · 40 Configure the enrollment policy · 56 Configure a registered-model override
- palantir/docs/foundry/aip/enable-aip-features.md · Documentation | Administration > Enable AIP features · copied 2026-12-05 · 137 lines
  - 19 AIP and capabilities for custom workflows · 27 AIP permissions · 49 Restrict AIP usage · 53 › User groups · 61 › Organizations · 71 Enable LLMs · 79 › Understanding model states · 105 › Experimental models · 111 Enable web search · 122 Learn more
- palantir/docs/foundry/aip/ethics-governance.md · Documentation | AI Platform (AIP) > AI ethics and governance · copied 2026-12-05 · 177 lines
  - 17 Equitable: Fair, unbiased, non-discriminatory · 21 › Platform capabilities · 30 › Implementation workflow · 36 Explainable: Interpretable, understandable, transparent · 40 › Platform capabilities · 50 › Implementation workflow · 56 Reliable: Safe, secure, resilient, robust · 60 › Platform capabilities · 73 › Implementation workflow · 79 Traceable: Auditable, governable
  - 83 › Platform capabilities · 94 › Implementation workflow · 100 Collaborative: Multi-stakeholder, interdisciplinary · 104 › Platform capabilities · 114 › Implementation workflow · 120 Accountable: Liable, responsible · 124 › Platform capabilities · 134 › Implementation workflow · 140 Human-centered: Participatory, socially beneficial · 144 › Platform capabilities
  - 155 › Implementation workflow · 161 Getting started with responsible AI · 173 Conclusion
- palantir/docs/foundry/aip/getting-started-with-aip.md · Documentation | AI Platform (AIP) > Get started with AIP · copied 2026-12-05 · 17 lines
- palantir/docs/foundry/aip/llm-capacity-management.md · Documentation | Administration > LLM capacity management · copied 2026-12-05 · 238 lines
  - 13 Enrollment capacity and rate limits · 31 AIP usage and limits · 41 › View usage · 60 › Taking action based on AIP usage · 70 Manage rate limits · 79 › Manage project rate limits · 103 › User rate limits · 155 › AIP reserved capacity · 187 Visibility into LLM cost on AIP enrollments · 195 Prioritizing interactive queries · 201 FAQ
  - 203 › What is an example of how project-level and user-level rate limits are expected to be used? · 214 › Why is the percent enforced on each project in a limit category rather than shared across projects and users? · 219 › Why are there AIP usage limits? · 234 › What are the biggest obstacles to solving the capacity problem?
- palantir/docs/foundry/aip/llm-enrollment-rate-limits.md · Documentation | Administration > LLM enrollment rate limits · copied 2026-12-05 · 224 lines
- palantir/docs/foundry/aip/llm-provider-compatible-apis.md · Documentation | AI Platform (AIP) > LLM-provider compatible APIs · copied 2026-12-05 · 112 lines
  - 28 Prerequisites · 35 Request shapes · 51 Web search · 69 Session affinity and prompt caching · 92 Preserve conversation history · 108 AIP integration and data governance
- palantir/docs/foundry/aip/model-studio-backed-models.md · Documentation | Bring your own model > Models fine-tuned in Model Studio · copied 2026-12-19 · 89 lines
  - 15 Start the model deployment · 21 › Adjust inference settings · 73 Register the model in Control Panel
- palantir/docs/foundry/aip/overview.md · AI Platform (AIP) > Overview · copy date not recorded · 57 lines
  - 23 Seamless integration · 27 Security and governance · 33 Model management · 37 Scalability and performance · 43 Explainability and transparency · 51 Table of Contents · 55 Page Navigation
- palantir/docs/foundry/aip/rest-api-backed-models.md · Documentation | Bring your own model > Models backed by external sources (REST API) · copied 2026-12-05 · 50 lines
  - 13 How to register and use your own model · 19 › Create REST API source in Data Connection · 31 › Register the model in Control Panel · 46 › Next steps
- palantir/docs/foundry/aip/self-host-models.md · Documentation | Bring your own model > Self-host models with AIP · copied 2026-12-05 · 28 lines
  - 18 Prerequisites · 22 How to self-host a model with AIP
- palantir/docs/foundry/aip/supported-llms.md · Documentation | AI Platform (AIP) > Supported LLMs · copied 2026-12-05 · 380 lines
  - 15 Available LLMs · 106 Available text embedding models · 116 Available audio models · 129 › Realtime speech-to-speech · 143 › Transcription · 159 LLM availability prerequisites · 175 LLM rate limits · 179 › LLM availability by geography · 368 Bring your own model (LLM)
- palantir/docs/foundry/aip/use-registered-llm.md · Documentation | Bring your own model > Use registered LLM [Legacy] · copied 2026-12-05 · 240 lines
  - 17 AIP Logic · 23 Pipeline Builder \[Beta] · 33 › Use without configuring webhooks · 115 Propagate rate limit errors · 124 › Declare the `ChatCompletionError` type on your function · 147 › Return a `RateLimitExceeded` error
