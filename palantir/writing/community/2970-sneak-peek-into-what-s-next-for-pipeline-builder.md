---
title: "Sneak peek into what’s next for Pipeline Builder!"
source_url: "https://community.palantir.com/t/2970"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "26127b00c7473cd9b902d8d1d741ae0b4ec40606a1febfa0fd29b508dadedb99"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 8 regular posts); usernames omitted."
---
# Sneak peek into what’s next for Pipeline Builder!

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-24T14:40:05.319Z updated=2025-02-24T14:40:05.319Z -->

The Pipeline Builder team has been hard at work building the next set of features for you. We wanted to share a sneak peek of upcoming ones we’re excited about. **These features will be released in the upcoming months, with opportunities to beta test along the way.** Comment below with any thoughts or ideas of what we should do next!

First up, we are introducing **histogram charts** into your pipeline graph. We’ve seen that many of you hop to Contour to do pipeline debugging or data validation. Now, you’ll be able to start this validation from straight within Pipeline Builder.

[![charts](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/21a4903756ad0bc41243068217c68ef38c987db5_2_690x440.png)charts1488×949 154 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/21a4903756ad0bc41243068217c68ef38c987db5.png)

Next up, we have **reusable** **custom functions.** Right now, you need to manually copy-paste logic across multiple pipelines to reuse it. With this new work, you can now save your custom function and use the same one across all your pipelines! You will be able to version your custom function as well, enabling you to upgrade all your pipelines at once.

[![custom_functions_1](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/ab37d3626551dee76f01f9ea6f97e4fbd8cd6043_2_690x440.jpeg)custom_functions_11328×848 89.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/ab37d3626551dee76f01f9ea6f97e4fbd8cd6043.jpeg)

[![arguments ux](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/7fd2b0eb0b68ccaff5032675b6e723e166b4a166_2_690x440.jpeg)arguments ux1328×848 102 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/7fd2b0eb0b68ccaff5032675b6e723e166b4a166.jpeg)

Finally, we are adding a new **lightweight pipeline type** for faster processing on smaller-scale datasets. In initial testing, we’ve seen **5x speedups** of builds when moving from batch to lightweight. The technology leverages Apache DataFusion in the backend to optimize pipeline processing on in-memory builds.

[![Lightweight pipeline alternative](https://canada1.discourse-cdn.com/palantir/optimized/2X/d/d7927ebde002ef7730e54ae8b6e3f0299e5e9c23_2_690x377.png)Lightweight pipeline alternative2920×1597 120 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/d7927ebde002ef7730e54ae8b6e3f0299e5e9c23.png)

We look forward to hearing your thoughts and suggestions as you test out these new features!

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-03-03T17:36:44.273Z updated=2025-03-03T17:36:44.273Z -->

Hi [user],

Media set outputs are in progress! The team has been working hard to enable them and we’re hoping they will be officially released within the next 2 months (hopefully sooner).

Converting datasets to media sets is also in the plans, but we don’t have concrete timelines yet.

Best,

[user]

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2025-06-04T21:22:22.249Z updated=2025-06-04T21:22:22.249Z -->

Hey @user ! So today, are you just removing the filter, previewing on the entire dataset, and then using the undo button to re-add that filter back in?
