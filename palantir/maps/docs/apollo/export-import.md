Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/apollo/; do not edit it by hand.

# Docs map: apollo/export-import

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/apollo/export-import/apollo-cli-for-bundle.md · Documentation | Export and Import > Apollo CLI commands for Bundles · copied 2026-12-05 · 97 lines
  - 17 Download Bundle · 52 Upload Bundle · 63 Assemble chunks into Bundle
- palantir/docs/apollo/export-import/bundle-chunking.md · Documentation | Export Pipelines > Bundle chunking · copied 2026-12-05 · 38 lines
  - 15 Prerequisites · 19 Set up Bundle chunking · 30 Import chunks into a Target Hub
- palantir/docs/apollo/export-import/bundle-layer-deduplication.md · Documentation | Export Pipelines > Bundle layer deduplication · copied 2026-12-05 · 76 lines
  - 17 Prerequisites · 21 How to use Bundle layer deduplication · 35 Apollo CLI commands for downloading layer deduplicated Bundles · 58 FAQ · 60 › Why do I need to confirm a manual transfer? · 64 › What happens when I confirm my Bundle has been transferred to its destination? · 70 › What if my Bundle was not sent to the destination hub?
- palantir/docs/apollo/export-import/bundle-preview.md · Documentation | Export Pipelines > Bundle preview · copied 2026-12-05 · 27 lines
  - 13 Prerequisites · 17 Preview a Bundle
- palantir/docs/apollo/export-import/bundle-security.md · Documentation | Export and Import > Bundle security · copied 2026-12-05 · 102 lines
  - 13 Configure your Pipeline to avoid viruses, vulnerabilities, and unscanned artifacts · 23 Set up Bundle security reports · 36 Access security reports · 67 Remediate security issues · 84 › Remediation strategies
- palantir/docs/apollo/export-import/change-requests-on-environment-import.md · Documentation | Export and Import > Change requests on Environment import · copied 2026-12-05 · 60 lines
  - 19 › Auto-approval · 28 View pending approvals · 46 Approve imported changes · 56 Managing multiple Bundle imports
- palantir/docs/apollo/export-import/checkpoint-bundle.md · Documentation | Export Pipelines > Checkpoint Bundles · copied 2026-12-05 · 58 lines
  - 15 Terminology · 36 Configure checkpoint Bundles · 48 Export and import
- palantir/docs/apollo/export-import/create-export-bundle.md · Documentation | Export and Import > Create and export a Bundle · copied 2026-12-05 · 43 lines
  - 17 Prerequisites · 19 › Create an export pipeline · 25 Create a bundle
- palantir/docs/apollo/export-import/create-pipeline.md · Documentation | Export Pipelines > Create and modify an export pipeline · copied 2026-12-05 · 103 lines
  - 13 Create an export pipeline · 30 › Build settings · 57 › Data selection rules · 65 › Resource selection · 71 › Required resource labels · 77 › Risk Management · 83 › Submission · 89 Modify an Export Pipeline · 97 › Remove an Export Pipeline
- palantir/docs/apollo/export-import/data-selection-rules.md · Documentation | Export Pipelines > Data selection rules · copied 2026-12-05 · 92 lines
  - 13 Data selection rule types · 15 › Select Environments · 23 › Select Modules · 40 › Select Products · 50 › Select Releases · 58 › Select Teams · 64 Product Release selection strategies · 68 › No Product Releases strategy · 72 › All Product Releases strategy · 82 › Minimal Product Releases strategy
- palantir/docs/apollo/export-import/export-label-requirements.md · Documentation | Export Pipelines > Label requirements · copied 2026-12-05 · 35 lines
- palantir/docs/apollo/export-import/exporting-environments.md · Documentation | Export and Import > Exporting Environments · copied 2026-12-05 · 99 lines
  - 15 Export an Environment · 17 › Create an Environment · 29 › Create an Export Pipeline · 33 Managing the imported Environment · 35 › Change requests on Environment import · 41 › Configuring permissions · 46 › Editing config for the Environment in the Target Hub · 50 › Connecting and operating the Environment · 54 Advanced: Managing config for an imported Environment · 59 › Initial state
  - 63 › Change config editability from Source to Target Hub · 70 › Build and transfer a Bundle for config editability · 74 › Editing config in the Target Hub · 80 › Changing config editability from Target to Source Hub · 95 Advanced: Linking multiple Hubs
- palantir/docs/apollo/export-import/guidelines-for-export-and-import.md · Documentation | Export and Import > Guidelines for exporting and importing data · copied 2026-12-05 · 53 lines
  - 13 Resources you cannot export or import · 15 › Hub settings and configuration · 21 › Permissions · 25 Resources you can export or import · 31 › Apollo resources · 35 › Kubernetes namespaces · 39 › Release Channels
- palantir/docs/apollo/export-import/import-bundle.md · Documentation | Export and Import > Import a Bundle · copied 2026-12-05 · 43 lines
  - 15 Import the bundle · 39 Change requests on Environment import
- palantir/docs/apollo/export-import/overview.md · Documentation | Export and Import > Export and Import · copied 2026-12-05 · 63 lines
  - 11 Core concepts · 18 Overview · 26 Export Pipelines · 36 Bundle contents · 45 Architecture
- palantir/docs/apollo/export-import/resource-selection.md · Documentation | Export Pipelines > Resource selection · copied 2026-12-05 · 64 lines
  - 17 Resource selection presets · 19 › Product Releases and metadata · 23 › Metadata only · 36 › Custom · 40 Advanced settings · 46 Supported resources
- palantir/docs/apollo/export-import/target-hub-versions.md · Documentation | Export Pipelines > Target Hub versions · copied 2026-12-05 · 35 lines
  - 13 Prerequisites · 19 Edit Target Hub versions · 23 › Sync Target Hub and Source Hub pipeline state
