Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/app-building

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/app-building/analytics-operations.md · Documentation | Use case development > Connecting analytics to operations · copied 2026-12-05 · 30 lines
  - 13 Dashboards · 24 Models
- palantir/docs/foundry/app-building/curating-apps.md · Documentation | Use case development > Curating apps in Applications Portal · copied 2026-12-05 · 85 lines
  - 15 › Navigate to Applications Portal · 27 Applications Portal modes · 34 Promoted apps in Applications Portal · 49 › Permissions for promoting apps to Applications Portal · 55 › How to promote apps to Applications Portal · 65 Categorization in Applications Portal · 71 › Collections · 77 › Tags · 83 › Managing platform apps in Applications Portal
- palantir/docs/foundry/app-building/operational-apps.md · Documentation | Use case development > What is an operational application? · copied 2026-12-05 · 105 lines
  - 17 Beyond the dashboard: Elevating an idea into an operational application · 21 › 1. Start with the decision, not the screen · 25 › 2. Surface the right information at the right time · 29 › 3. Test the impact of a decision before committing · 33 › 4. Turn information into action · 37 › 5. Close the loop · 52 A real-world example · 56 › With a traditional dashboard
  - 63 › With an operational application · 71 Extending the loop with agents · 84 Signs you have built a dashboard, not an operational application · 94 Building operational applications in Foundry
- palantir/docs/foundry/app-building/overview.md · Documentation | Use case development > Overview · copied 2026-12-05 · 95 lines
  - 15 Application building · 25 › Workshop · 31 › OSDK React applications · 37 › Custom widgets · 43 › Slate · 49 › Code Workspaces applications · 55 Workflow building and management · 59 › Workflow Lineage · 63 › Automate · 69 › Carbon · 75 › Solution Designer · 81 › Use Cases · 87 Developer toolchain
- palantir/docs/foundry/app-building/sentiment-analysis.md · Documentation | Use case development > Conduct sentiment analysis with AIP · copied 2026-12-05 · 120 lines
  - 15 Why sentiment analysis matters · 23 Traditional approach to sentiment analysis · 27 › Preprocess the data · 35 › Rule-based systems · 39 › Traditional machine learning systems · 48 › Popular tools and libraries · 57 Traditional sentiment analysis: Inherent technical challenges · 68 Leverage LLMs for superior sentiment analysis · 76 › Implement LLMs for sentiment analysis
  - 84 › Types of LLM-prompted sentiment analysis · 90 Palantir's approach to sentiment analysis using Pipeline Builder · 102 › Build with AIP initiative to enhance your sentiment analysis
