Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/logic

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/logic/aip-logic-integration-automate.md · AIP Logic integration with Automate · copied 2026-11-20 · 101 lines
  - 79 › Why can I not see any proposals? · 83 › Why is the **Create Automation** button unavailable? · 87 › What happens when staged writes are enabled on a Logic function used in an existing automation? · 99 › Why is there no condition block in the Automation summary page?
- palantir/docs/foundry/logic/blocks.md · Documentation | AIP Logic > Blocks · copied 2026-11-28 · 147 lines
  - 22 Use LLM · 30 › Prompts · 42 › Tools · 87 Apply action · 97 Execute function · 104 Conditionals · 127 Loops · 143 Create variable
- palantir/docs/foundry/logic/branching-logic.md · Documentation | AIP Logic > Branching AIP Logic · copied 2026-11-28 · 105 lines
  - 15 Adding, removing, and modifying resources · 17 › Add Logic functions to a branch · 24 › Remove Logic functions · 30 › Modify Logic functions · 34 › Publish on a branch · 38 Cross-application compatibility · 40 › Using branched Logic functions · 47 Merge requirements · 49 › Deployability checks · 58 › Approvals and reviewer flow · 82 Rebasing and conflict resolution · 88 › How to rebase
  - 100 Known limitations
- palantir/docs/foundry/logic/compute-usage.md · Documentation | AIP Logic > Compute usage · copied 2026-11-28 · 86 lines
  - 15 Core concepts: Resource, blocks, and tools · 19 Measuring Foundry compute with AIP Logic · 21 › AIP LLM tokens · 25 › LLM block execution · 42 › Additional Foundry compute usage · 46 Managing AIP Logic usage of Foundry compute · 50 › Token usage · 55 › Total number of logic block executions · 60 › Foundry compute · 69 Example of AIP Logic compute usage
- palantir/docs/foundry/logic/core-concepts.md · AIP Logic core concepts · copied 2026-11-20 · 50 lines
- palantir/docs/foundry/logic/execution-mode-settings.md · Documentation | AIP Logic > Execution mode settings · copied 2026-11-28 · 31 lines
  - 13 User-scoped execution · 19 Project-scoped execution · 29 › Run history dataset
- palantir/docs/foundry/logic/faq.md · Documentation | AIP Logic > FAQ · copied 2026-11-28 · 117 lines
  - 23 How can I use AIP Logic with the rest of the platform? · 27 How do I reduce my token count? · 39 When should I keep my Logic function in one block versus splitting into multiple blocks? · 53 How do I improve the performance of an AIP Logic block? · 64 Is there a way to modify the temperature of the LLM or other model parameters?
  - 76 Is it possible to support semantic search workflows using Logic? · 80 How can an LLM “learn” from feedback? · 87 How can I ensure the output of my Logic is correct? · 91 How can you create test cases from previous executions? · 95 Can I see previous versions of my Logic? · 103 Can one LLM block return multiple values? · 109 Can I configure how many objects my tools give to the LLM blocks?
  - 115 Why does my function execute successfully in AIP Logic Debugger but fail in Workshop or when called via an API?
- palantir/docs/foundry/logic/getting-started.md · Documentation | AIP Logic > Getting started · copied 2026-11-28 · 145 lines
  - 13 Access AIP Logic · 21 Application interface · 31 Workflow overview · 35 Inputs, blocks, and outputs configuration · 43 Inputs · 47 Blocks · 51 Outputs · 59 Debugger · 67 Run panel · 89 › Evaluate your Logic with AIP Evals · 93 Use a Logic function · 107 › Running a Logic function via the command line · 113 Make Ontology edits using Logic functions · 133 Branching · 137 Comparison view
  - 143 Next steps
- palantir/docs/foundry/logic/logic-metrics.md · Documentation | AIP Logic > AIP Logic metrics · copied 2026-11-28 · 29 lines
  - 27 Permissions
- palantir/docs/foundry/logic/overview.md · AIP Logic overview · copied 2026-11-20 · 33 lines
- palantir/docs/foundry/logic/staged-writes.md · Staged writes in AIP Logic · copied 2026-11-20 · 116 lines
  - 33 › Ontology edits in nested function and action calls · 41 › Support for all object set filter boards · 51 › Function output is no longer a list of Ontology edits · 68 › Versioning when switching modes · 80 › Create an action type from your Logic function · 96 › Create an automation
