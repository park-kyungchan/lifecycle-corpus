---
title: "Faster previews in Pipeline Builder"
source_url: "https://community.palantir.com/t/506"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5b1784614ff14a0be3ce287fc6e913208b49d671872767990a9fdfab48fe2e03"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Faster previews in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=True moderator=True created=2024-06-25T06:52:46.039Z updated=2024-06-25T06:52:46.039Z -->

## [Faster previews in Pipeline Builder](https://www.palantir.com/docs/foundry/announcements/#faster-previews-in-pipeline-builder)

Pipeline Builder previews are now significantly faster due to caching enhancements. Internal tests show a reduction in computation times from 40 seconds to 1 second, speeding up resource intensive previews by 40x. This feature is now generally available on all enrollments.

### Faster previews powered by caching improvements

Caching improvements now allow nodes in Pipeline Builder to use cached, or “stored” results from upstream nodes that have already been previewed. This allows downstream nodes to skip recomputes and swiftly display your data previews.

Pipeline Builder’s improved caching features include:

- **Decreased redundant computations**: Previews in Pipeline Builder now only compute additional nodes when previewing downstream of cached nodes.

- **Efficient caching**: Computationally expensive nodes such as joins and `use LLM` are now proactively cached, allowing downstream nodes to avoid repetitive and time-consuming computations.

Users will benefit from snappy previews and decreased processing costs, saving time and resources when working downstream of expensive nodes. A lightning bolt icon will appear on previews that use cached upstream preview results, as shown below:

[![fpp1-1](https://canada1.discourse-cdn.com/palantir/optimized/1X/030fc9b18637ae57ae03c4af5cdb1f9b356f9db5_2_690x134.png)fpp1-1849×166 25.4 KB](https://canada1.discourse-cdn.com/palantir/original/1X/030fc9b18637ae57ae03c4af5cdb1f9b356f9db5.png)

### Improved node caching

Before this change, if you previewed a node twice without any logic changes, it would cache the results from the first preview and reuse them for the second preview. If you then previewed a downstream node, it would not have access to other cached node results. Upstream nodes needed to be recomputed from scratch.

Now, all node previews in Pipeline Builder can make use of cached results, so only additional downstream nodes need to be computed.

Take the following example dataset:

[![fpp2](https://canada1.discourse-cdn.com/palantir/optimized/1X/8cf5a5808481b1d94490526cba4b548dceec8bee_2_690x75.png)fpp21054×115 7.43 KB](https://canada1.discourse-cdn.com/palantir/original/1X/8cf5a5808481b1d94490526cba4b548dceec8bee.png)

If you preview `C`, nodes `Dataset → A → B → C` are computed. Before this change, if you then preview `D`:

- Nodes `Dataset → A → B → C` are recomputed, in addition to `D`.

After this change, if you preview `D` after `C`:

- Only nodes `C → D` are computed, because node `D` can now use cached results from node `C`.

Note that all node previews compute up to 500 rows. Operations that will not benefit from this feature include operations that change row counts, joins, aggregations, or changes in logic.

[Learn more about Pipeline Builder previews.](https://www.palantir.com/docs/foundry/pipeline-builder/outputs-preview-pipeline/)
