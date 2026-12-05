---
title: "Performance best practices and anti-patterns for Pipline Builder"
source_url: "https://community.palantir.com/t/5045"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-09-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a0793e89ba7c474d8313fe21f74e153e204ad42a4487afc81b6df2eaa6206466"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Performance best practices and anti-patterns for Pipline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-09-15T14:56:56.542Z updated=2025-09-15T14:56:56.542Z -->

What are the most important performance guidelines and anti-patterns to avoid when building PB pipelines for datasets large datasets (between 100M-200M rows)?

Are there specific operations or patterns that are particularly problematic at scale?

Are there any rules of thumb for how much a pipeline might cost based on a few different inputs?

Any concrete examples of “never do this” scenarios would be especially helpful.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-09-15T15:52:30.153Z updated=2025-09-15T15:54:46.328Z -->

Hey @user

Assuming you’re talking about batch pipelines (not streaming), underneath the hood pipeline builder’s backend is running spark, so I would say many of the best practices and common pitfalls from the broader Spark and data engineering world are directly relevant and will help you avoid performance issues. That being said, Pipeline Builder also does a lot of these automatically so you don’t need to worry about everything you would consider if you were coding up spark pipelines from scratch.

Some top of mind tips include:

**Transformations**

- 

**Push Down Filters**: Apply **`filters`** as early as possible to minimize data processed downstream.

- 

**Select Only Needed Columns**: Use **`select`** to limit columns early.

- 

**Beware of Exploding Data**: Operations like **`explode`** or cross joins can increase data size dramatically—use with caution and only when necessary.

- 

**Leverage Window Functions Carefully:** Window operations can be expensive; partition your data appropriately and avoid unnecessary use.

- 

**Avoid Using distinct and dropDuplicates Unnecessarily:** These operations trigger expensive shuffles. Use them only when truly required.

- 

**Repartition Wisely**: You can use **`repartition`** to increase/decrease partitions for parallelism before wide transformations (like joins), and **`.coalesce partitions`** to decrease partitions before writing to disk to avoid too many small output files.

**LLM Best Practices**

- 

**Use caching for LLMs**: Use the skip recompute rows when using use LLM nodes so rows aren’t re computed each time a build runs

- 

**Use Small or Medium profiles** (rather than XLarge) for LLM builds to avoid rate limits

- 

**Test with a small subset of data:** Start off with a small subset of your data if you’re worried about scale. The cache will not keep track of anything from a failing build.

- 

Tip: If you’re running into **OOMs** with use LLM builds, when possible, avoid large reshuffles after use LLM (eg. aggregations, joins) and just output the LLM outputs. Then in a separate pipeline you can do the aggregations/joins.

Happy to give more tips if there are things in particular you want to know or operations you think your users will definitely be doing.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-09-15T15:53:35.769Z updated=2025-09-15T15:53:35.769Z -->

Hi there!

Helen likely covered everything above, but a few more points…

- For expensive transformations or expressions we usually provide a warning. So, I would keep an eye out for any warnings like these.

- [![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/8d59a2e168afb52f8b41c47a080172fcd07f218c_2_690x85.png)image1986×246 31.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/8d59a2e168afb52f8b41c47a080172fcd07f218c.png)

- For expensive operations, we sometimes provide an option to skip recomputing rows. So, if you expect some rows of data to remain largely the same, you can skip re-running the expensive operation on these rows, and instead read from a cache. This is particularly useful for Llm-based workflows.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-09-15T15:55:02.008Z updated=2025-09-15T15:55:02.008Z -->

Previews also use some amount of compute cost. You can turn off automatic previews on pipelines with expensive operations. This, however, will have no effect on the build time.
