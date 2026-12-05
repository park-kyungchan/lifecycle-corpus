---
title: "Unable to build because this build would produce a cycle (outputs would serve as inputs)"
source_url: "https://community.palantir.com/t/3712"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a30c9798a71d9b88a333596ac4aac7890f16fad9c1eff685c541ed5cb3e00f55"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Unable to build because this build would produce a cycle (outputs would serve as inputs)

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-29T11:46:23.994Z updated=2025-04-29T11:46:23.994Z -->

Hi Pipeline Builder team,

I receiving this error when trying to deploy my pipeline:

> Unable to build because this build would produce a cycle (outputs would serve as inputs)

I was able to deploy it yesterday and previous days.

Pipeline builder suggests that it’s wrong that I:

0. Have an initial data set

1. Produce an intermediate data set

2. Join that intermediate set onto the data set the intermediate data set was created from, i.e. I left join with 0. = left and 1. = right

Can you help me understand what’s off here?

Seems strange that I was able to do this for the past months.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-29T12:02:43.399Z updated=2025-04-29T12:02:43.399Z -->

Issue resolved: Turns out the intermediate data set had been put in the same build group as the final output data set.
