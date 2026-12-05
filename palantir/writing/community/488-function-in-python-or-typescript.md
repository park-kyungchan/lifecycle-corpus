---
title: "Function in Python or Typescript?"
source_url: "https://community.palantir.com/t/488"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c19e5d35bfa573f076fe2f8fcfaae07e0e18e8c717b841328fdb6e92c2530da0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# Function in Python or Typescript?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-21T17:57:35.532Z updated=2024-06-21T17:57:35.532Z -->

With the recent announcement that you can now write functions in Foundry with Python, I am wondering whether I should continue using TypeScript or switch to Python for future functions. Can someone advise me on this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-21T17:59:29.298Z updated=2024-06-21T17:59:29.298Z -->

We want you to build in your preferred language so we’ll continue to support both. We’re burning down the gaps b/w Python & Typescript so I’d check our [docs](https://www.palantir.com/docs/foundry/functions/overview/#function-feature-support-by-language) & see what suits your use case.

If you want to re-use the same code in pipelines and frontends I’d lean on Python - useful where you want to pre-compute some of your data but also be able to interact with user inputs on the fly.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-24T12:10:54.640Z updated=2024-06-24T12:10:54.640Z -->

Hey @user - we’ve got a serverless implementation in the works so you will get true serverless in some months time!

Short term, our recommendation is generally to have one repository for all your python functions so the cost of the deployment is amortized. We create one deployment per repo so doing this will help keep costs down overall.
