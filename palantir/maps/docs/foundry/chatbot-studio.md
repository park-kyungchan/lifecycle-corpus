Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/chatbot-studio

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/chatbot-studio/application-state.md · Documentation | AIP Chatbot Studio > Application state (formerly AIP Agent Studio, Agent Studio, parameters) · copied 2026-12-05 · 66 lines
  - 13 Configure application state in AIP Chatbot Studio · 32 Update application variables with chatbots · 36 › Automatic variable updates · 42 › Deterministic tool inputs · 50 › Update variables with an LLM · 56 › Variables as citations · 62 Configuration in Workshop
- palantir/docs/foundry/chatbot-studio/chatbots-as-functions.md · Documentation | AIP Chatbot Studio > Chatbots as Functions (formerly AIP Agent Studio, Agent Studio) · copied 2026-12-05 · 79 lines
  - 13 Function inputs · 31 Function outputs · 47 Publish a chatbot as a Function · 57 › Disable chatbot Function publishing · 61 Evaluate chatbots with AIP Evals
- palantir/docs/foundry/chatbot-studio/citations.md · Documentation | Retrieval context > Citations · copied 2026-12-05 · 170 lines
  - 17 Citation formats · 57 Citation settings · 69 › Citation variable updates · 81 › Integrate with Workshop overlays · 95 Custom prompts for citations
- palantir/docs/foundry/chatbot-studio/commands-as-tools.md · Documentation | Tools > Use commands as tools in AIP Chatbot Studio (formerly AIP Agent Studio, Agent Studio) · copied 2026-12-05 · 103 lines
  - 17 Add command tools to an AIP Chatbot · 29 Configure command tools \[Beta] · 41 › Additional descriptions · 45 › Input parameters · 58 › Asks for user approval before execution · 66 Test an AIP Chatbot's ability to use commands as tools · 81 Pair your chatbot with multiple applications · 89 Embed your chatbot in AIP Assist or Workshop · 93 › Publish your chatbot to AIP Assist
  - 101 › Add your chatbot to Workshop
- palantir/docs/foundry/chatbot-studio/core-concepts.md · Documentation | AIP Chatbot Studio > Core concepts (formerly AIP Agent Studio, Agent Studio) · copied 2026-12-05 · 59 lines
  - 13 AIP Chatbots · 17 Application state · 21 Instructions and descriptions · 29 Retrieval-augmented generation (RAG) · 33 Retrieval context · 43 Tools · 49 Vector embeddings · 53 Context window · 57 Chatbots as Functions
- palantir/docs/foundry/chatbot-studio/foundry-apis.md · Documentation | AIP Chatbot Studio > Use AIP Chatbots through Foundry APIs (formerly AIP Agent Studio, Agent Studio, AIP Agents) · copied 2026-12-05 · 77 lines
  - 13 What can I do with the APIs? · 23 Deploy an AIP Chatbot to a Developer Console application · 47 › Update an AIP Chatbot used in Developer Console applications · 53 › Create conversations with AIP Chatbots in custom applications
- palantir/docs/foundry/chatbot-studio/getting-started.md · Documentation | AIP Chatbot Studio > Getting started (formerly AIP Agent Studio, Agent Studio) · copied 2026-12-05 · 139 lines
  - 13 Prerequisites · 21 Access AIP Chatbot Studio · 36 Create an AIP Chatbot · 54 Set up an AIP Chatbot · 65 › Choose a large language model (LLM) · 71 › Modify the system prompt · 83 › Set the temperature · 89 › Add information and tools · 97 › Add conversation starters · 103 Test your AIP Chatbot · 107 Save, view, and publish an AIP Chatbot · 121 Track AIP Chatbot feedback and usage
  - 130 Use your AIP Chatbot
- palantir/docs/foundry/chatbot-studio/marketplace.md · Documentation | AIP Chatbot Studio > Distribute AIP Chatbots using Marketplace (formerly AIP Agent Studio, Agent Studio, AIP Agents) · copied 2026-12-05 · 31 lines
  - 13 Supported features · 19 Adding AIP Chatbots to Marketplace products · 25 AIP Chatbots with document context
- palantir/docs/foundry/chatbot-studio/overview.md · Documentation | AIP Chatbot Studio > Overview (formerly AIP Agent Studio, Agent Studio) · copied 2026-12-05 · 23 lines
- palantir/docs/foundry/chatbot-studio/retrieval-context.md · Documentation | Retrieval context > Context types · copied 2026-12-05 · 106 lines
  - 21 Ontology context · 35 Document context · 50 Function-backed context · 79 › Application variables in retrieval functions · 96 › Write retrieval functions in AIP Logic · 100 › Custom citations
- palantir/docs/foundry/chatbot-studio/session-logging.md · Documentation | AIP Chatbot Studio > Session logging (formerly AIP Agent Studio, Agent Studio) · copied 2026-12-05 · 191 lines
  - 17 Prerequisites · 27 Understanding chatbot execution logs · 31 › Common log fields · 41 › Chatbot event data · 45 › Sample log structure · 72 Event types · 88 › Session metadata · 99 › User request · 113 › Chat messages · 123 › Tool calls · 133 › Tool call results · 150 › Final response · 164 › Execution errors · 173 Examples · 175 › Reconstruct a conversation
  - 184 › Evaluate tool performance
- palantir/docs/foundry/chatbot-studio/tools.md · Tools · copied 2026-11-20 · 47 lines
