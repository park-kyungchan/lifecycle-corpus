Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/ontology

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/ontology/aip-multimodal-and-embedding-models.md · Documentation | Semantic search > Choose multimodal and embedding models · copied 2026-11-28 · 35 lines
  - 13 Multimodal models · 24 Embedding models
- palantir/docs/foundry/ontology/applications.md · Ontology-aware applications · copied 2026-11-20 · 133 lines
  - 27 › Object Views · 40 › Object Explorer · 48 › Quiver · 54 › Workshop · 68 › Slate · 80 › Carbon · 86 › Map · 110 › Use cases · 119 › Workflow style · 128 › Configuration model
- palantir/docs/foundry/ontology/core-concepts.md · Core concepts · copy date not recorded · 110 lines
  - 16 Ontology · 39 Object type · 45 Property · 51 Shared property · 57 Link type · 63 Action type · 69 Roles · 75 Functions · 81 Interfaces · 87 Object Views · 93 Table of Contents · 107 Page Navigation
- palantir/docs/foundry/ontology/derived-properties-reference.md · Documentation | Ontology building > Derived properties reference · copied 2026-11-28 · 148 lines
  - 13 Aggregations · 38 › Result type widening · 50 › Collection behavior · 63 › Type limitations for aggregations · 67 Expressions · 75 › Numeric expressions · 88 › Date and timestamp expressions · 98 Choose to select or aggregate · 109 Compare derived properties to native properties · 125 Scale and performance by aggregation
- palantir/docs/foundry/ontology/derived-properties.md · Derived properties · copied 2026-11-20 · 123 lines
  - 104 › All derived properties · 114 › Ontology-defined derived properties · 121 › Runtime-defined derived properties
- palantir/docs/foundry/ontology/document-processing.md · Documentation | Semantic search > Document processing · copied 2026-11-28 · 121 lines
  - 13 Data extraction · 31 Chunking · 46 Chunking example
- palantir/docs/foundry/ontology/merge-scenario.md · Documentation | Ontology building > Merge scenarios · copied 2026-11-28 · 26 lines
  - 13 Apply edits on a scenario · 17 Configure the merge action
- palantir/docs/foundry/ontology/models.md · Models in the Ontology · copied 2026-11-20 · 38 lines
- palantir/docs/foundry/ontology/ontology-anti-patterns.md · Ontology design: Anti-patterns · copied 2026-11-20 · 581 lines
  - 35 › Common causes · 41 › Example · 49 › Problems · 58 › Solution · 84 › Common causes · 91 › Example · 106 › Problems · 114 › Solution · 141 › Common causes · 148 › Example · 159 › Problems · 168 › Solution · 201 › Common causes · 208 › Indicators · 215 › Example · 227 › Problems · 237 › Solution · 273 › Common causes · 280 › Examples · 294 › Problems · 304 › Solution · 365 › Common causes
  - 372 › Indicators · 379 › Example · 391 › Problems · 400 › Solution · 440 › Common causes · 447 › Indicators · 454 › Example · 463 › Problems · 472 › Solution · 505 › Common causes · 513 › Indicators · 520 › Example · 532 › Problems · 541 › Solution
- palantir/docs/foundry/ontology/ontology-augmented-generation.md · Documentation | Semantic search > Ontology augmented generation · copied 2026-12-05 · 285 lines
  - 15 Basic semantic search · 24 Embeddings · 28 Retrieval · 32 Advanced retrieval · 43 › Technique consideration · 47 › HyDE (Hypothetical document embeddings) · 107 › Ranked keyword-based search · 131 › Query augmentation
- palantir/docs/foundry/ontology/ontology-best-practices.md · Ontology design: Best practices · copied 2026-11-20 · 295 lines
  - 50 › 1. Domain-driven design · 107 › 2. Do not repeat yourself (rule of three) · 164 › 3. Open for extension, closed for modification · 223 › 4. Composition over deep hierarchies
- palantir/docs/foundry/ontology/ontology-design-validation.md · Ontology design: Validation · copied 2026-11-20 · 220 lines
  - 125 › Quiz-style game · 137 › Timed drill-down
- palantir/docs/foundry/ontology/ontology-structural-guidance.md · Ontology design: Structural guidance · copied 2026-11-20 · 360 lines
  - 26 › Pre-computed vs. dynamically derived values · 35 › Anti-patterns · 42 › Example · 62 › Performance considerations · 71 › Best practices · 85 › When to use structs · 93 › Example · 118 › Key benefits · 129 › Best practices · 144 › When to use interfaces · 153 › Example · 182 › Platform considerations · 193 › Best practices · 212 › When to use link types · 221 › Example
  - 242 › Impact of incorrect link design · 250 › Best practices · 264 › Naming rules · 274 › Example · 290 › Best practices · 305 › Security model · 315 › Example · 343 › Impact of incorrect security design · 352 › Best practices
- palantir/docs/foundry/ontology/osdk-scenario.md · Documentation | Ontology building > Use scenarios with OSDK · copied 2026-11-28 · 344 lines
  - 25 TypeScript OSDK · 31 › Create or attach to a scenario · 58 › Query objects within a scenario · 78 › Apply actions within a scenario · 96 › Merge a scenario · 110 › List edited entities within a scenario · 176 Python OSDK · 180 › Create or attach to a scenario · 214 › Query objects within a scenario · 227 › Apply actions within a scenario · 243 › Merge a scenario
  - 262 › List edited entities within a scenario
- palantir/docs/foundry/ontology/overview-ontology-scenario.md · Ontology scenarios · copied 2026-11-20 · 63 lines
- palantir/docs/foundry/ontology/overview-semantic-search.md · Documentation | Semantic search > Overview · copied 2026-11-28 · 25 lines
- palantir/docs/foundry/ontology/overview.md · Ontology building > Overview · copy date not recorded · 47 lines
  - 17 Object and link types · 23 Action types and functions · 29 Interfaces · 35 Powering decision-making · 41 Table of Contents · 45 Page Navigation
- palantir/docs/foundry/ontology/persisted-scenario.md · Documentation | Ontology building > Store scenario metadata as objects · copied 2026-11-28 · 107 lines
  - 19 Configure scenario object type · 34 Configure create/save action · 44 Persist an existing temporary scenario · 55 Create new scenario object · 69 Control access to and govern persisted scenarios
- palantir/docs/foundry/ontology/search-syntax.md · Documentation | Ontology building > Search syntax · copied 2026-12-05 · 45 lines
  - 13 Regular expression · 21 › Supported operators
- palantir/docs/foundry/ontology/temporary-scenario.md · Documentation | Ontology building > Temporary scenarios · copied 2026-12-05 · 96 lines
  - 13 Workshop tutorial · 17 › Part I: Add the Scenario Manager widget · 26 › Part II: Add an Object Table widget · 41 › Part III: Add the Scenario Summary widget · 49 › Part IV: Configure an action · 69 › Part V: Add a chart widget · 81 › Part VI: Add a Metric Card widget · 90 Next steps · 94 Persist temporary scenario metadata
- palantir/docs/foundry/ontology/using-custom-models-to-create-a-semantic-search-workflow.md · Documentation | Semantic search > Use custom models to create a semantic search workflow · copied 2026-12-05 · 414 lines
  - 36 1. Create embeddings using models in Foundry · 114 2. Create object type · 129 3. Create a Live Modeling Deployment · 135 4. Create an embedding with Functions on Models · 153 › File structure · 176 › functions-typescript/src/types.ts · 216 › functions-typescript/src/service.ts · 258 › functions-typescript/src/semanticSearch.ts · 392 › functions-typescript/src/index.ts
  - 400 5. Publish the function and use in an example
- palantir/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow.md · Documentation | Semantic search > Use Palantir-provided models to create a semantic search workflow · copied 2026-12-05 · 190 lines
  - 17 Instructions · 31 Generate embeddings and create object type · 43 Create a simple semantic search workflow within Workshop using a KNN object set (no-code) · 69 Use AIP Chatbot (no-code) · 75 Create a function to semantically search across objects for use in Workshop and/or AIP Logic · 84 › Example semantic search function · 176 › Use semantic search functions in Workshop
  - 186 › Use semantic search functions in AIP Logic
- palantir/docs/foundry/ontology/why-ontology.md · Why create an Ontology? · copied 2026-11-20 · 141 lines
  - 33 › Data · 43 › Logic · 55 › Action · 65 › Security · 90 › Background · 98 › Gaining visibility into the problem · 108 › Building simulations and designing solutions · 120 › Executing decisions and taking action · 128 › Learning from decisions
