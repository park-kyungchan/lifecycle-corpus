---
title: "Unit Testing with Current Timestamps"
source_url: "https://community.palantir.com/t/3843"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "914468ff0901c054df4b1cd9f9259f41810bea5cd333186268475efcb6bc734a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Unit Testing with Current Timestamps

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-12T14:14:41.234Z updated=2025-05-12T14:14:41.234Z -->

I’m trying to set unit tests up on my pipeline for transforms that generate a current timestamp using the Current Timestamp built-in expression.

Manually adding expected outputs in this case seems somewhat impossible because of the current timestamps being so accurate.

Am I missing something?

Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-12T14:18:51.270Z updated=2025-05-12T14:20:47.125Z -->

Are you able to separate out the step where you generate current timestamps into another node? Unfortunately, there’s no current way to override the current timestamp just for unit tests.

For example, if the transform generating current timestamps is in the middle of the transforms you want to unit test, can you split up your unit tests into two? One for before and one for after?

Alternatively, if the date is irrelevant to the logic you’re trying to unit test, you can create a transform (just for unit testing) which drops the current date.
