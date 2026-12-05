Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/apollo/; do not edit it by hand.

# Docs map: apollo/managing-release-channels

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/apollo/managing-release-channels/configure-promotion-pipeline.md · Documentation | Managing Release Channels > Configure a Release promotion pipeline · copied 2026-12-05 · 170 lines
  - 13 Prerequisites · 17 Define rollout criteria · 27 › Health requirements for Release promotion · 50 Configure a promotion pipeline · 80 › Timed promotion stage · 90 › Canary promotion stage · 129 Default promotion pipelines · 144 › Configure a default promotion pipeline · 150 › Apply the default to existing Products · 158 Explore the Release promotion pipeline
- palantir/docs/apollo/managing-release-channels/create-custom-release-channel.md · Documentation | Managing Release Channels > Create a custom Release Channel · copied 2026-12-05 · 39 lines
  - 19 Label requirements · 35 Release Channel permissions
- palantir/docs/apollo/managing-release-channels/manual-promotion.md · Documentation | Managing Release Channels > Manual promotion · copied 2026-12-05 · 111 lines
  - 15 Prerequisites · 17 › Publish a Release to Apollo · 23 › Ensure label requirements are satisfied · 29 › Configure a Release promotion pipeline (Optional) · 33 Enter the manual promotion workflow · 47 Define the manual promotion strategy · 53 › Copy an existing release · 61 › Fast track to channel · 69 › All release channels · 77 › Custom channels · 85 Review manual promotion
  - 105 Resume promotion evaluation
- palantir/docs/apollo/managing-release-channels/overview.md · Documentation | Managing Release Channels > Overview · copied 2026-12-05 · 11 lines
