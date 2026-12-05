Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/custom-docs

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/custom-docs/add-callouts.md · Documentation | Custom documentation > Add callouts to custom docs · copied 2026-12-05 · 65 lines
  - 15 Gray note callout · 28 Green success callout · 41 Yellow warning callout · 54 Red danger callout
- palantir/docs/foundry/custom-docs/add-images.md · Documentation | Custom documentation > Add images or media to custom docs · copied 2026-12-05 · 39 lines
  - 23 › Images stored in the Foundry filesystem · 33 › Images stored as dataset files
- palantir/docs/foundry/custom-docs/add-links.md · Documentation | Custom documentation > Add links to custom docs · copied 2026-12-05 · 55 lines
  - 17 Linking to a section on a page · 31 Linking within the custom docs · 49 Linking outside of the custom docs
- palantir/docs/foundry/custom-docs/add-new-bundle.md · Documentation | Custom documentation > Create custom docs bundle · copied 2026-12-05 · 62 lines
  - 13 Create a new bundle · 33 Example `overview.md`
- palantir/docs/foundry/custom-docs/add-new-pages.md · Documentation | Custom documentation > Add pages to custom docs · copied 2026-12-05 · 52 lines
  - 21 Specify a page title · 35 Add the new page to `ordering.md` · 41 Optional: Use a different label in the table of contents
- palantir/docs/foundry/custom-docs/create-custom-docs-repository.md · Documentation | Custom documentation > Create custom docs repository · copied 2026-12-05 · 30 lines
  - 16 › Create a new custom documentation repository · 26 › Allowlist a custom documentation repository
- palantir/docs/foundry/custom-docs/custom-docs-bundle-structure.md · Documentation | Custom documentation > Custom docs bundle structure · copied 2026-12-05 · 113 lines
  - 13 File structure · 35 Table of contents and `ordering.md` · 39 › Section annotations · 55 › Summary of section annotations · 68 › Example `ordering.md` · 86 Nesting documentation with child pages · 93 › Declare the child on the parent page · 107 › Declare the parent on the child page
- palantir/docs/foundry/custom-docs/custom-docs-permissions.md · Documentation | Custom documentation > Permissions for custom docs · copied 2026-12-05 · 23 lines
  - 13 Permissions to view custom documentation · 21 Permissions to create custom documentation
- palantir/docs/foundry/custom-docs/faq.md · Documentation | Custom documentation > FAQ · copied 2026-12-05 · 29 lines
  - 11 › What are the differences between standard Markdown and the syntax required for custom docs? · 19 › Does in-platform custom documentation support changelogs? · 23 › Does custom documentation support branching? · 27 › Why does Markdown formatting not display in a callout?
- palantir/docs/foundry/custom-docs/overview.md · Documentation | Custom documentation > Overview · copied 2026-12-05 · 31 lines
  - 23 In-platform documentation application title · 27 Code Repositories documentation template
- palantir/docs/foundry/custom-docs/preview-markdown.md · Documentation | Custom documentation > Preview custom docs in Code Repositories · copied 2026-12-05 · 33 lines
  - 15 How to turn on Markdown preview · 25 Differences between rendered Markdown preview and published custom documentation
- palantir/docs/foundry/custom-docs/publish-custom-docs.md · Documentation | Custom documentation > Publish custom docs · copied 2026-12-05 · 37 lines
  - 15 Custom docs publishing workflow · 23 When will published changes be visible in custom docs? · 27 Remove or delete custom documentation · 35 › When will deleted pages disappear in the in-platform custom documentation?
