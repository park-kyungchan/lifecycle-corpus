Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/cross-app-interactivity

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/cross-app-interactivity/app-pairing.md · Documentation | App Pairing > App Pairing widget · copied 2026-12-05 · 123 lines
  - 17 Set up the App Pairing widget · 19 › Add the App Pairing widget to a Workshop module · 29 › Create variables with shared state from other applications · 48 › Create discovered data variables · 55 Pair the widget · 75 Configure the App Pairing widget's appearance · 92 Trigger commands when variables update · 96 Apply advanced configurations
- palantir/docs/foundry/cross-app-interactivity/commands-overview.md · Documentation | Commands > Overview · copied 2026-12-05 · 108 lines
  - 32 Use the Button Group widget to configure a command · 69 › Create a command chain · 88 Use the Metric Card widget to configure a command · 98 Use the App Pairing widget to configure a command
- palantir/docs/foundry/cross-app-interactivity/design-guidelines.md · Documentation | Drag and drop > Design guidelines · copied 2026-12-05 · 226 lines
  - 23 Drop zones · 27 › Drop zone states · 45 › Small drop zones · 91 › Medium drop zones · 137 › Large drop zones · 200 Toasts · 204 › Loading after drop · 208 › Valid drop after data enrichment · 212 › Invalid drop after data enrichment · 216 › Too many dropped IDs · 222 Dialogs
- palantir/docs/foundry/cross-app-interactivity/drag-and-drop-overview.md · Documentation | Drag and drop > Overview · copied 2026-12-05 · 62 lines
  - 17 Core concepts · 26 › The DataTransfer object · 32 › Media types · 46 › Drag zones · 52 › Drop zones · 58 How drag and drop works
- palantir/docs/foundry/cross-app-interactivity/enrichment-reference.md · Documentation | Drag and drop > Drag and drop between Foundry and Gotham · copied 2026-12-05 · 59 lines
  - 23 Increase cross-application interactivity with data enrichment · 39 Context and guidelines · 43 › Where to add data enrichment · 51 › Requesting enriched data
- palantir/docs/foundry/cross-app-interactivity/enrichment-tutorial.md · Documentation | Drag and drop > Implement drag and drop between Foundry and Gotham · copied 2026-12-05 · 304 lines
  - 17 Drag and drop enrichment tutorial · 29 Verify that Data Bank Service returns synonymous data · 33 › Supported media types · 42 › Required data structure · 111 Create enrichment utility functions · 194 Add enrichment to a drag zone · 249 Add enrichment to a drop zone · 302 › Conclusion
- palantir/docs/foundry/cross-app-interactivity/object-sets.md · Documentation | Media types reference > Object sets (formerly MIME types) · copied 2026-12-05 · 47 lines
  - 13 Foundry · 17 › Foundry object set
- palantir/docs/foundry/cross-app-interactivity/objects.md · Documentation | Media types reference > Objects (formerly MIME types) · copied 2026-12-05 · 83 lines
  - 13 Foundry · 17 › Foundry object resource identifiers · 49 Gotham · 53 › Gotham object identifiers
- palantir/docs/foundry/cross-app-interactivity/osdk-drag-and-drop.md · Documentation | Drag and drop > Drag and drop between Ontology SDK applications · copied 2026-12-05 · 209 lines
  - 15 Core library features and key concepts · 26 Add the library to Code Workspaces · 38 › Example: Create a drag zone · 71 › Example: Create a drop zone
- palantir/docs/foundry/cross-app-interactivity/overview.md · Documentation | Cross-application interactivity > Overview · copied 2026-12-05 · 65 lines
  - 19 Support · 23 Common interactions · 35 › Transition workflows and data between applications · 45 › Sync selection state across applications · 53 › Provide context to AIP · 63 › Connect to the broader ecosystem
- palantir/docs/foundry/cross-app-interactivity/tutorial.md · Documentation | Drag and drop > Create a drag-and-drop integration point · copied 2026-12-05 · 355 lines
  - 36 Create a drag zone · 42 › Make the HTML element draggable · 52 › Add data to the DataTransfer · 93 Create a drop zone · 109 › Enable items to be dropped on your drop zone · 142 › Handle the drop · 199 › Style your drop zone
