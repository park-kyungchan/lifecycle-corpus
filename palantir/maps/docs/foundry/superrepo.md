Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/superrepo

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/superrepo/advanced-workflows.md · Documentation | SuperRepo > Advanced workflows · copied 2026-12-05 · 191 lines
  - 17 Add multiple products · 54 › Bundle a multi-product SuperRepo · 65 Restructure a SuperRepo · 83 Choose preview data · 94 › Read Foundry data · 111 › Define seed data · 152 Change the orchestration framework · 160 Content security policy · 174 Platform API proxy
- palantir/docs/foundry/superrepo/core-concepts.md · Core concepts · copy date not recorded · 138 lines
  - 21 Development · 25 › Preview · 31 › Ontology-as-code · 37 › OSDK · 43 › Importing · 47 Build · 51 › Foundry CLI · 80 › Continuous integration · 87 Deploy · 91 › Marketplace · 120 › Internal deployment · 124 › External deployment · 128 Table of Contents · 135 Page Navigation
- palantir/docs/foundry/superrepo/create-a-superrepo.md · Documentation | Development > Create a SuperRepo · copied 2026-11-28 · 43 lines
  - 17 Option 1: Create in the Palantir platform · 27 Option 2: Create from the Foundry CLI · 39 Next steps
- palantir/docs/foundry/superrepo/faq.md · Documentation | SuperRepo > FAQ · copied 2026-11-28 · 57 lines
  - 17 Can I migrate existing resources to a SuperRepo? · 21 Can I edit an object type in Ontology Manager if I created it in a SuperRepo? · 25 Can I define PySpark transforms in a SuperRepo? · 29 Can I publish my SuperRepo from GitHub Actions or CircleCI? · 33 How does SuperRepo use Marketplace? · 37 Can I define compute modules in a SuperRepo? · 41 How do I back my object type with a stream?
  - 45 Can I use media sets with my Ontology and application? · 49 Do SuperRepo repositories receive managed upgrades?
- palantir/docs/foundry/superrepo/foundry-cli.md · Documentation | Development > Foundry CLI · copied 2026-11-28 · 98 lines
  - 17 Installation · 25 › Step 1: Set your Foundry URL · 37 › Step 2: Provide a token to the installer · 51 › Step 3: Install the CLI · 66 Authenticate with Foundry · 82 Update the CLI · 90 Learn more
- palantir/docs/foundry/superrepo/in-development.md · Documentation | SuperRepo > Coming in the future · copied 2026-11-28 · 31 lines
  - 19 Functions · 25 Platform coverage
- palantir/docs/foundry/superrepo/migrations.md · Documentation | Development > Migrations · copied 2026-12-19 · 74 lines
  - 19 Understand migration versions · 34 Preview an upgrade · 44 Apply an upgrade · 56 Continue after manual changes · 66 Upgrade pull requests in Foundry
- palantir/docs/foundry/superrepo/overview.md · Documentation | SuperRepo > Overview · copied 2026-11-28 · 34 lines
  - 30 Next steps
- palantir/docs/foundry/superrepo/prepare-first-deploy.md · Documentation | Deployment > Prepare for your first deployment · copied 2026-12-05 · 111 lines
  - 19 Step 1: Configure your deployment · 33 Step 2: Deploy · 41 › Deploy from the Palantir platform · 55 › Deploy from outside the Palantir platform · 71 Step 3: Verify your installation · 84 Publish without installing · 88 › Publish from the Palantir platform · 105 › Publish from outside the Palantir platform
- palantir/docs/foundry/superrepo/tutorial-develop-with-a-superrepo.md · Documentation | SuperRepo > Tutorial: Develop with a SuperRepo · copied 2026-11-28 · 180 lines
  - 41 Import an existing object type · 55 Expand the Ontology · 84 Add a function · 140 Expose the action through the frontend · 171 Conclusion · 177 Next steps
