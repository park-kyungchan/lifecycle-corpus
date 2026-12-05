Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/apollo/; do not edit it by hand.

# Docs map: apollo/debugging

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/apollo/debugging/jit-access.md · Documentation | Debugging > Just-in-time access · copied 2026-12-05 · 43 lines
  - 17 Request JIT access · 37 Revoke JIT access
- palantir/docs/apollo/debugging/terminal-profiles.md · Documentation | Debugging > Terminal profiles · copied 2026-12-05 · 90 lines
  - 16 Create a profile · 30 Use a profile · 38 Image requirements · 47 › Example `Dockerfile` · 63 › Push to an external registry · 71 › Push to your Hub's Artifact Registry
- palantir/docs/apollo/debugging/terminal.md · Documentation | Debugging > Terminal · copied 2026-12-05 · 49 lines
  - 16 Open a Terminal session · 32 Kubernetes RBAC
