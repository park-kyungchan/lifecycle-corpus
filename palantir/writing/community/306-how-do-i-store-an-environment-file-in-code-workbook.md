---
title: "How do I store an environment file in Code Workbook?"
source_url: "https://community.palantir.com/t/306"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "13936e9ec2fc483d85a3ab93f60bfe381539585db44f9ed0351b34e5f2c3045d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How do I store an environment file in Code Workbook?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-03T00:25:18.248Z updated=2024-06-03T00:25:18.248Z -->

I want to store an environment.yml file within Code Workbook so I don’t have to call common libraries every time I write a new code.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-04T08:53:24.604Z updated=2024-06-04T08:53:24.604Z -->

It is not possible to use an environment.yml file - instead, Code Workbooks manages the conda environment ([Docs](https://www.palantir.com/docs/foundry/code-workbook/environment-overview/)). The initial conda environment is defined in profiles which can be configured by administrators. End users can customize the profile to add or remove specific conda packages, by navigating to `Environment` > `Configure Environment` > `Customize profile`. Note that custom profiles may take longer to start up. [More details on the environment optimizations](https://www.palantir.com/docs/foundry/code-workbook/environment-creation-overview/#environment-optimizations)

If the question is about *importing* common libraries (like `import pandas as pd`), we recommend using the [Global Code](https://www.palantir.com/docs/foundry/code-workbook/workbooks-global-code/). The code authored there will be executed before any cell is ran.
