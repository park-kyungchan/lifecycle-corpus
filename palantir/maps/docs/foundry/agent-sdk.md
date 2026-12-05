Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/agent-sdk

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/agent-sdk/advanced-customization.md · Documentation | Agent SDK > Advanced customization · copied 2026-11-28 · 401 lines
  - 27 System prompt · 29 › Dynamic system prompt · 43 Model · 45 › Write a custom `LanguageModel` · 70 › Select a model from agent state · 83 › Configure provider-specific model settings · 104 Custom context items · 129 Tools · 131 › Dynamic tools · 143 › Tools that update session state · 181 › Custom tool loading UI · 240 › Human-in-the-loop tools · 276 State machine · 284 › Custom events
  - 299 › Custom effects · 303 › Example: Schedule a meeting · 361 › Example: Load patient data at session start
- palantir/docs/foundry/agent-sdk/customize-agent.md · Documentation | Agent SDK > Customize agents · copied 2026-11-28 · 226 lines
  - 19 System prompt · 35 Model · 58 Tools · 101 Ontology interaction · 109 › Apply an action · 145 › Call a function · 175 › Load object data into context · 206 Agent state and creation arguments
- palantir/docs/foundry/agent-sdk/getting-started.md · Documentation | Agent SDK > Getting started · copied 2026-11-28 · 69 lines
  - 13 Create an agent repository · 23 Write an agent · 50 Commit and publish · 62 Run a session · 66 Next steps
- palantir/docs/foundry/agent-sdk/overview.md · Agent SDK · copied 2026-11-20 · 32 lines
