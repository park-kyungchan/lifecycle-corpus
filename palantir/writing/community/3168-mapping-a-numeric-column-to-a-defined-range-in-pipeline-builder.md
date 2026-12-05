---
title: "Mapping a numeric column to a defined range in Pipeline Builder"
source_url: "https://community.palantir.com/t/3168"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "02856ed04e5266d334169009b0f391919b86247bfcb1fc94bf45baeb63a10f78"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Mapping a numeric column to a defined range in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-03-14T20:00:18.357Z updated=2025-03-14T20:00:18.357Z -->

A situation I often encounter when trying to build a metric and alerting pipeline is creating some calculated column, that is semantically “meaningless” but captures some combined measure of “badness”, and then map the results into a 0 → 1 range. I find this makes it easier to understand as a pure distribution and allows reusable logic for then bucketing the range and assigning ratings etc.

As a trivial example, consider a case I’m working on where I have one row per page of documentation, and a column for “page_views_prev_30_days” and “days_since_last_update”. To get a metric of the docs to prioritize updating, a naive approach is simply to multiply these columns together. The result has no semantic meaning, but the distribution tells us about docs that have both a lot of views and a gap from when they’ve been updated.

Ideally there would be a one-shot board in pipeline builder where I could give it a numeric column, specify the max and min for the new range, and then have it automatically do the min-max scaling for this normalization.

It’s not *too* annoying to do with a reusable custom expression, but I was wondering if theres something I’m missing for doing this? Or maybe some smarter way to treat this class of transformation?

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f8db8939c683ee8f0dcc8db21a4ded648fd1ba74_2_278x500.png)image1004×1800 94.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f8db8939c683ee8f0dcc8db21a4ded648fd1ba74.png)
