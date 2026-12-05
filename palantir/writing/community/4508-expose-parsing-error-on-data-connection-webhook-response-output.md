---
title: "Expose parsing error on data connection webhook response output"
source_url: "https://community.palantir.com/t/4508"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0c531eaf238c9d413a524914315e80b1ec41f7863109bdbc24a76a4281223bf8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Expose parsing error on data connection webhook response output

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-16T18:04:24.303Z updated=2025-07-16T18:04:24.303Z -->

When customizing the response output params for a webhook, is there a way to expose the specific parsing error when seeing `Error while parsing outputs — Something went wrong while parsing outputs from the response. Check that the outputs are compatible with the raw response and try again.`

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-18T13:21:27.867Z updated=2025-07-18T13:21:27.867Z -->

Unfortunately there is not. To have more control over parameters as well as error  and response handling, you’ll likely want to use [external functions](https://www.palantir.com/docs/foundry/functions/api-calls/)
