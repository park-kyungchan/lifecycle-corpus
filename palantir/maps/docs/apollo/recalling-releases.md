Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/apollo/; do not edit it by hand.

# Docs map: apollo/recalling-releases

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/apollo/recalling-releases/overview.md · Documentation | Recalling Releases > Overview · copied 2026-12-05 · 33 lines
- palantir/docs/apollo/recalling-releases/recall-ranges.md · Documentation | Recalling Releases > Recall ranges · copied 2026-12-05 · 41 lines
  - 17 Open ended recall · 23 Closed recall · 29 Exclude Releases from recall range · 37 Single recall
- palantir/docs/apollo/recalling-releases/recall-release.md · Documentation | Recalling Releases > Issue, edit, and revert a recall · copied 2026-12-05 · 86 lines
  - 11 Issue a recall · 21 › Select Releases to recall · 39 › Add a description · 43 › Specify the roll-off strategy · 47 › (Optional) Add recall links · 51 › Issue recall · 57 Edit a recall · 73 Revert a recall
- palantir/docs/apollo/recalling-releases/roll-off-strategies.md · Documentation | Recalling Releases > Roll-off strategies · copied 2026-12-05 · 64 lines
  - 18 Roll forward · 28 Allow Apollo to downgrade · 40 › When to allow Apollo to downgrade · 48 Freeze all version changes · 56 › Test roll-off on specific Environments
