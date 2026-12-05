Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/custom-widgets

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/custom-widgets/additional-widget.md · Documentation | Custom widgets > Add an additional widget to a widget set · copied 2026-12-05 · 104 lines
  - 31 Define an additional widget · 64 Include the additional widget in the widgets manifest · 100 Preview and publish the additional widget
- palantir/docs/foundry/custom-widgets/auto-sizing.md · Documentation | Custom widgets > Auto sizing · copied 2026-12-05 · 18 lines
- palantir/docs/foundry/custom-widgets/core-concepts.md · Documentation | Custom widgets > Core concepts · copied 2026-12-05 · 25 lines
  - 11 Widget set · 15 Widget · 19 Parameters · 23 Events
- palantir/docs/foundry/custom-widgets/create.md · Documentation | Custom widgets > Create a widget set · copied 2026-12-05 · 50 lines
  - 24 Enable Ontology SDK (OSDK) · 32 First release · 42 Preview widgets
- palantir/docs/foundry/custom-widgets/dark-theme.md · Documentation | Custom widgets > Dark theme support · copied 2026-12-05 · 51 lines
- palantir/docs/foundry/custom-widgets/development.md · Documentation | Custom widgets > Develop a widget set · copied 2026-12-05 · 229 lines
  - 15 Before you begin · 30 Start a development session · 32 › Develop on your local machine · 66 › Develop in a VS Code workspace · 86 Confirm that dev mode is active · 97 › Start dev mode · 103 › Understand an inactive session · 111 › Resume or stop a paused session · 117 › Identify the development source · 129 Choose a preview environment · 147 Preview different types of changes
  - 156 › Add or modify parameters and events · 198 Understand runtime limitations · 200 › Browser storage · 209 › Web Workers API · 215 › Widget state in Workshop · 219 › Network requests · 223 Theming · 227 Troubleshooting
- palantir/docs/foundry/custom-widgets/embedding-in-workshop.md · Documentation | Custom widgets > Embedding a widget in Workshop · copied 2026-12-05 · 37 lines
  - 21 Configure parameters and events · 31 Limitations · 35 Troubleshooting
- palantir/docs/foundry/custom-widgets/hotkey-forwarding.md · Documentation | Custom widgets > Hotkey forwarding · copied 2026-12-05 · 13 lines
- palantir/docs/foundry/custom-widgets/iframe-attributes.md · Documentation | Custom widgets > Enable additional iframe attributes · copied 2026-12-05 · 236 lines
  - 17 Available iframe attributes · 34 Declare requested iframe attributes · 50 Allow requested iframe attributes in a host application · 60 Examples · 62 › Camera and microphone · 84 › Autoplay · 94 › Downloads · 210 › Print · 222 › Open links
- palantir/docs/foundry/custom-widgets/manage-node-version-in-foundry-code-repository.md · Documentation | Custom widgets > Manage Node.js version in a Foundry code repository · copied 2026-12-05 · 45 lines · same body as palantir/docs/foundry/developer-console/manage-node-version-in-foundry-code-repository.md: cite that copy
- palantir/docs/foundry/custom-widgets/map-tiles.md · Documentation | Custom widgets > Display map tiles · copied 2026-12-05 · 113 lines
  - 19 Set up a tile source · 23 Set up your widget · 53 Render the map · 63 › MapLibre example · 107 Select a layer
- palantir/docs/foundry/custom-widgets/marketplace.md · Documentation | Custom widgets > Add widget set to a Marketplace product · copied 2026-12-05 · 48 lines
  - 13 Supported features · 23 Adding Custom Widgets widget sets to products · 31 Ontology resource API names · 46 Manually enable Ontology APIs after installation
- palantir/docs/foundry/custom-widgets/open-url-in-workshop.md · Documentation | Custom widgets > Open a URL in Workshop · copied 2026-12-05 · 23 lines
- palantir/docs/foundry/custom-widgets/overview.md · Documentation | Custom widgets > Overview · copied 2026-12-05 · 23 lines
- palantir/docs/foundry/custom-widgets/parameters-and-events.md · Documentation | Custom widgets > Parameters and events · copied 2026-12-05 · 325 lines
  - 19 Parameters · 23 › Parameter types · 46 › Usage in parameter definitions · 74 Events · 78 › Defining events · 95 Parameter and event binding in Workshop · 102 Examples · 106 › Primitive parameters and events · 168 › Object set parameter · 258 › Update an object set parameter
- palantir/docs/foundry/custom-widgets/publish.md · Documentation | Custom widgets > Publish a widget set · copied 2026-12-05 · 108 lines
  - 21 Build a project · 54 Publish with a manual upload of a .zip archive file in the user interface · 69 Publish with a CLI command from `@osdk/cli` · 95 Use Foundry CI/CD to publish
- palantir/docs/foundry/custom-widgets/troubleshooting.md · Documentation | Custom widgets > Troubleshooting · copied 2026-12-05 · 94 lines
  - 13 Page crashes · 19 › Avoid infinite loops and re-renders · 69 › Avoid loading all data into the browser
- palantir/docs/foundry/custom-widgets/use-osdk.md · Documentation | Custom widgets > Use Ontology SDK (OSDK) in a widget set · copied 2026-12-05 · 146 lines
  - 13 Configure an OSDK for your widget set · 21 › Enable Ontology APIs · 25 Install the OSDK in your widget · 50 Configure the OSDK in your widget · 66 Use the OSDK · 72 Refresh host data on action · 113 Supported endpoints · 141 Limitations
