Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/apollo/; do not edit it by hand.

# Docs map: apollo/managing-vulnerabilities

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/apollo/managing-vulnerabilities/base-image-vulnerability-management.md · Documentation | Managing Vulnerabilities > Base image vulnerability management · copied 2026-12-05 · 93 lines
  - 15 Key concepts · 27 Prerequisites · 33 Step 1: Declare your base images · 49 Step 2: Review and suppress findings · 63 Category reference · 75 Scope reference · 86 Governance and review
- palantir/docs/apollo/managing-vulnerabilities/cve-recalled-releases-upgrades.md · Documentation | Managing Vulnerabilities > Upgrade Entities to CVE-recalled Releases · copied 2026-12-05 · 51 lines
  - 15 Enable upgrades to CVE-recalled Releases · 21 Eligibility · 32 Risk score · 43 Inspect risk scores on a Plan · 49 Export
- palantir/docs/apollo/managing-vulnerabilities/overview.md · Documentation | Managing Vulnerabilities > Overview · copied 2026-12-05 · 57 lines
  - 39 Risk scores · 47 Getting started
- palantir/docs/apollo/managing-vulnerabilities/package-based-suppressions.md · Documentation | Managing Vulnerabilities > Package-based suppressions · copied 2026-12-05 · 236 lines
  - 15 Overview · 26 Key concepts · 37 Common patterns · 46 PURL packages · 64 Before you begin · 70 Create a package-based suppression · 74 › Open the Risk Management application · 80 › Open the suppression form · 90 › Choose the suppression scope · 105 › Choose the vulnerabilities to suppress · 125 › Choose the package to target · 150 › Choose a suppression category
  - 163 › Answer the justification questionnaire · 178 › Verify the predicted impact · 186 › Review the suppression placement · 198 › Open the change requests · 206 Suppression scopes · 220 Suppression categories · 231 Governance and review
- palantir/docs/apollo/managing-vulnerabilities/promotion-evaluation-security.md · Documentation | Managing Vulnerabilities > Add security information to promotion evaluation · copied 2026-12-05 · 45 lines
  - 18 Gate promotion on scans being run · 31 Gate promotion on the results of scans
- palantir/docs/apollo/managing-vulnerabilities/remediating-vulnerabilities.md · Documentation | Managing Vulnerabilities > Remediating vulnerabilities · copied 2026-12-05 · 65 lines
  - 21 Minimal dependency footprint · 35 Decoupled software components · 43 Automated releases and dependency upgrades · 49 Rapid promotion and deployment · 59 Visibility into deployed and impacted software
- palantir/docs/apollo/managing-vulnerabilities/security-profiles.md · Documentation | Managing Vulnerabilities > Security profiles · copied 2026-12-19 · 59 lines
  - 15 Prerequisites · 24 Configure security profiles · 39 Share security profiles through templates · 45 Configure security profiles for Mission Manager Environments · 49 › Mission Manager toolbox · 55 › Fleet Management
- palantir/docs/apollo/managing-vulnerabilities/vulnerability-scanning.md · Documentation | Managing Vulnerabilities > Vulnerability scanning · copied 2026-12-05 · 81 lines
  - 13 Viewing vulnerabilities · 61 Resolve image scan failures · 69 Automatic recalls based on vulnerabilities · 75 Manually run vulnerability scans
- palantir/docs/apollo/managing-vulnerabilities/vulnerability-suppressions.md · Documentation | Managing Vulnerabilities > Vulnerability suppressions · copied 2026-12-05 · 68 lines
  - 26 Creating vulnerability suppressions · 64 Removing vulnerability suppressions
