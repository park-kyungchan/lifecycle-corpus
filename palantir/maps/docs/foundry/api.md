Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/api

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names. API endpoint pages are listed by title and path only: each
  holds its description lines and ends with a line naming the raw file of its JSON body (palantir/raw/api-json/, never cited).

Over 40960 bytes, so in 2 parts, in order:

- palantir/maps/docs/foundry/api-01.md: v2/admin-v2-resources/authentication-providers/authentication-provider-basics to v2/models-v2-resources/live-deployments/live-deployment-basics
- palantir/maps/docs/foundry/api-02.md: v2/models-v2-resources/live-deployments/replace-live-deployment to v2/workbench-v2-resources/board-objects/move-board-objects
