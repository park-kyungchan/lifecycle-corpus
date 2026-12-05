Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/consumer-mode

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/consumer-mode/client-credentials-setup.md · Documentation | Solution setup guides > Client credentials applications · copied 2026-12-05 · 102 lines
  - 21 Architecture · 29 Prerequisites · 36 Setup · 38 › Step 1: Set up a Developer Console application for client credentials · 47 › Step 2: Understand service user implications · 56 › Step 3: Configure service user permissions · 65 › Step 4: OSDK application implementation · 79 › Step 5: Verify application access · 89 Troubleshooting · 91 › Authentication issues · 97 › Permission errors
- palantir/docs/foundry/consumer-mode/foundry-consumer-setup.md · Documentation | Consumer mode > Configure Foundry for consumer mode · copied 2026-12-05 · 288 lines
  - 15 Prerequisites · 23 Step 1: Create a consumer organization · 39 Step 2: Disable member discovery · 55 Step 3: Configure the authentication provider and triaging rules · 61 › Create or update the authentication provider · 71 › Set up organization triaging rules · 80 Step 4: Create rule-based consumer group · 95 › Consumer Builder and Administrator groups
  - 99 Step 5: Configure a consumer role set · 143 Step 6: Create a consumer space · 159 Step 7: Create a consumer project template · 180 Step 8: (Optional) Configure a consumer domain · 184 › Create a custom domain · 188 › Configure a default authentication provider · 201 Step 9: Configure platform access restrictions · 217 Step 10: Configure a default consumer application
  - 237 Verify consumer mode configuration · 263 Troubleshooting · 265 › The organization assignment is not working · 271 › Authentication redirects are not working · 277 › Role permissions are too restrictive/permissive · 282 Next steps
- palantir/docs/foundry/consumer-mode/oauth-application-setup.md · Documentation | Solution setup guides > Foundry-hosted OAuth applications · copied 2026-12-05 · 68 lines
  - 19 Architecture · 27 Prerequisites · 35 Setup · 37 › Step 1: Create an OSDK application · 45 › Step 2: Develop your OSDK application · 49 › Step 3: Deploy the application to Foundry · 53 › Step 4: Verify consumer access · 59 Troubleshooting · 64 › User experience issues
- palantir/docs/foundry/consumer-mode/overview.md · Documentation | Consumer mode > Overview · copied 2026-12-05 · 111 lines
  - 21 Consumer application solutions · 25 › In-platform consumer applications · 32 › OAuth applications · 40 › Client credentials applications · 48 › Public Applications · 57 Consumer mode considerations · 59 › Scale: Ensure your solution meets your needs · 71 › Seamless login: Prevent unnecessary authentication · 79 › Security: Configure access and prevent platform exposure · 98 Getting started
  - 100 › Step 1: Set up Foundry for consumer usage · 106 › Step 2: Configure your consumer application
- palantir/docs/foundry/consumer-mode/public-application-overview.md · Documentation | Public Applications > What are Public Applications? · copied 2026-12-05 · 92 lines
  - 15 When to use a Public Application · 24 Public Application structure · 36 Security and protection model · 40 › Strict allow-list of ontology operations · 44 › Per-application rate limits · 48 › Inherited ingress and Web Application Firewall (WAF) protection · 52 › Service user identity only · 56 Resource governance · 64 How to mitigate risks when creating and exposing Public Applications
  - 68 › Ensure URL identifiers are unguessable · 72 › Eliminate compute exposure · 76 › Ensure all resources exposed can be made public · 80 Approval requirements · 90 Next steps
- palantir/docs/foundry/consumer-mode/public-application-setup.md · Documentation | Public Applications > Set up a Public Application · copied 2026-12-05 · 89 lines
  - 17 Prerequisites · 26 Step 1: Create the application in Developer Console · 38 Step 2: Request the unauthenticated subdomain and unauthenticated endpoints · 49 Step 3: Request approval for the Public Application in Control Panel · 61 Step 4: Wait for the domain to become ready · 69 Step 5: Add unauthenticated ontology resources · 77 Step 6: Create the linked code repository
  - 87 Step 7: Verify unauthenticated access
- palantir/docs/foundry/consumer-mode/public-application-supported-features.md · Documentation | Public Applications > Currently supported features · copied 2026-12-05 · 51 lines
  - 13 Supported operations · 24 Not currently supported · 38 Why these limits exist · 44 Exceptions and future development
- palantir/docs/foundry/consumer-mode/workspace-application-setup.md · Documentation | Solution setup guides > In-platform consumer applications · copied 2026-12-05 · 99 lines
  - 22 Prerequisites · 26 Setup · 35 › Step 1: Build a consumer application · 44 › Step 2: Configure a consumer home page · 51 › Step 3: Configure permissions · 60 Validate consumer user experience · 70 › Verify project access · 78 Security best practices · 87 Troubleshooting · 89 › A user cannot access the application · 93 › Application features are not working
  - 97 › Platform access is not restricted
