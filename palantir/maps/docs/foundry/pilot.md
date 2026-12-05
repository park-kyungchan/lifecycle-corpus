Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/pilot

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/pilot/branches-and-proposals.md · Documentation | The Pilot workspace > Branches, changes, and proposals · copied 2026-12-05 · 112 lines
  - 15 Create and switch code branches · 33 Save changes and inspect versions · 58 Create a proposal · 72 Review a proposal · 86 Update and merge a proposal · 98 Protected branches · 106 Deployment and branch types
- palantir/docs/foundry/pilot/build-a-widget.md · Documentation | How-to guides > Build a custom widget · copied 2026-12-05 · 56 lines
  - 13 Start building a widget · 19 What Pilot generates · 34 Preview your widget · 44 Work with the ontology · 52 Next steps
- palantir/docs/foundry/pilot/build-an-application.md · Documentation | How-to guides > Build an application · copied 2026-12-05 · 69 lines
  - 13 Ontology generation · 27 Design specification · 38 Frontend generation · 50 Seed data · 56 Iterate on your application
- palantir/docs/foundry/pilot/deploy-a-widget.md · Documentation | How-to guides > Deploy a custom widget · copied 2026-12-05 · 60 lines
  - 15 Implement ontology entities · 21 Generate and install the SDK · 34 Pass CI checks · 42 Tag and release · 50 Embed the widget in Workshop · 58 Release updates
- palantir/docs/foundry/pilot/deploy-an-application.md · Documentation | How-to guides > Deploy an application · copied 2026-12-05 · 168 lines
  - 19 Editor and deploy views · 35 Check deployability · 45 Start deployment · 55 1. Implement ontology entities · 61 › Create a deployment branch · 76 › Review and merge through Global Branching · 91 2. Configure application and subdomain · 95 › Create the Developer Console application · 105 › Approve the subdomain request · 116 3. Run CI checks and release · 120 › Generate deployment files
  - 133 › Failing CI checks · 141 › Tag and release · 153 Open your production application · 161 After deployment
- palantir/docs/foundry/pilot/getting-started.md · Documentation | Pilot > Getting started · copied 2026-12-05 · 68 lines
  - 13 Open Pilot · 23 Create your first application · 34 Wait for your container · 38 Explore the workspace · 53 Refine with follow-up prompts · 63 Next steps
- palantir/docs/foundry/pilot/import-a-project.md · Documentation | How-to guides > Import an existing project from outside Foundry · copied 2026-12-05 · 87 lines
  - 15 Prepare the ZIP file · 23 Import the project · 66 Review the plan · 74 Move your data to the Ontology
- palantir/docs/foundry/pilot/models-and-modes.md · Documentation | The Pilot workspace > Models and agent modes · copied 2026-12-05 · 77 lines
  - 13 Available models · 25 Agent modes · 31 › Act mode · 37 › Plan mode · 51 Subagents · 63 Agent tools · 75 Available skills
- palantir/docs/foundry/pilot/ontology-tab.md · Documentation | The Pilot workspace > Ontology tab · copied 2026-12-05 · 102 lines
  - 13 Ontology graph · 25 › Entity status legend · 34 Data preview · 48 Control what Pilot can modify · 59 › Default permissions · 70 › Per-entity permissions · 85 Modify the ontology through chat · 96 Resolve validation errors
- palantir/docs/foundry/pilot/overview.md · Documentation | Pilot > Overview · copied 2026-12-05 · 57 lines
  - 16 Key capabilities · 27 How Pilot works · 41 Prerequisites · 49 Next steps
- palantir/docs/foundry/pilot/provide-context.md · Documentation | How-to guides > Provide context and attachments · copied 2026-12-05 · 88 lines
  - 13 Ontology context · 32 Document uploads · 45 Image uploads · 55 Notepad documents · 61 Select an element from the preview · 75 Dictate a prompt · 81 Effective prompting tips
- palantir/docs/foundry/pilot/troubleshooting.md · Documentation | Pilot > Troubleshooting · copied 2026-12-05 · 131 lines
  - 13 Seed data and live data · 20 Permission errors during deployment · 31 Access Pilot logs · 41 Build errors in the Preview tab · 51 Container startup issues · 59 Unintended edits in deploy view · 67 Action references break across environments · 76 Divider element console errors · 80 Dependency installation failures · 88 Application does not deploy · 99 Custom widget preview does not load
  - 103 Custom widget is invisible in Workshop · 109 Custom widget changes not reflected in the preview · 115 A control is missing or disabled · 127 Production-data analysis is unavailable
- palantir/docs/foundry/pilot/tutorial-todo-application.md · Documentation | Pilot > Build a to-do application · copied 2026-12-05 · 312 lines
  - 19 Create the application · 57 Inspect the proposed data model · 72 Test with seed data · 90 Implement the Ontology on a branch · 115 Review and merge the Ontology proposal · 137 Configure the application and run checks · 157 Release and verify the hosted application · 171 Reuse an existing task model · 195 Build the checklist as a widget · 238 Embed and test the released widget
  - 266 Create a new task model for a widget · 297 › Configure a heading in Workshop
- palantir/docs/foundry/pilot/work-with-data.md · Documentation | The Pilot workspace > Work with data · copied 2026-12-05 · 92 lines
  - 13 Preview data sources · 31 › Seed data · 39 › Production data · 45 › Production data on a Foundry branch · 53 Code branches and Ontology branches · 61 Ontology permissions · 67 Production-data analysis · 84 Validate before release
- palantir/docs/foundry/pilot/workspace-overview.md · Documentation | The Pilot workspace > Overview · copied 2026-12-05 · 106 lines
  - 13 Workspace layout · 22 Chat panel · 33 Preview tab · 51 Ontology tab · 55 Code tab · 59 More tab (**...**) · 71 Content header · 81 Editor and deploy views · 94 Status monitoring
