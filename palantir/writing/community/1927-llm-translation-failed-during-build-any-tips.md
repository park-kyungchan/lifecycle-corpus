---
title: "LLM translation failed during build - any tips?"
source_url: "https://community.palantir.com/t/1927"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "44e9deb0a452f0e1c06df227a1706fbc111e99f89663c289b6364b1b5260acba"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# LLM translation failed during build - any tips?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-19T14:46:37.768Z updated=2024-11-19T14:46:37.768Z -->

I ran a PB build and one of transforms included using an LLM to translate title and description strings, which were not more than 1000 characters max. After the build was finished, I noticed that about 70 to 90% of the rows were not translated, and returned null. Even after doing a few re-runs, the number does go down but not to zero. Is there any way I can resolve this issue? I also heard that there is a way to rerun the build only on the null rows.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-19T14:51:51.053Z updated=2024-11-19T14:51:51.053Z -->

Cross posting answer from @user: You could be rate limited. Try checking the show errors box on the use llm board and it should show you why the rows failed! You can read more here: https://www.palantir.com/docs/foundry/pipeline-builder/pipeline-builder-llm/#include-errors

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-19T16:10:34.287Z updated=2024-11-19T16:10:45.120Z -->

Just to quickly add on, you can also mark the skip recomputing rows in the UseLlm board.
