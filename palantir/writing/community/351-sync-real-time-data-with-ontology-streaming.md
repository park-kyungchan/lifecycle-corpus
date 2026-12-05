---
title: "Sync real-time data with Ontology streaming"
source_url: "https://community.palantir.com/t/351"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "61b3a6acce9b2a233a7a26c0f8284643ed0bb845f38062176fa2a481c8396324"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Sync real-time data with Ontology streaming

---

<!-- post 1 group=Palantirians admin=True moderator=True created=2024-06-05T08:05:32.695Z updated=2024-06-05T08:05:32.695Z -->

## [Sync real-time data with Ontology streaming](https://www.palantir.com/docs/foundry/announcements/2024-05/#sync-real-time-data-with-ontology-streaming)

Put operational data in front of users in seconds with Foundry’s new Ontology streaming capabilities, now generally available.

Object Storage V2 now supports creating objects backed by [streams](https://www.palantir.com/docs/foundry/data-integration/streams/) as [input datasources](https://www.palantir.com/docs/foundry/object-permissioning/managing-object-security/#object-input-datasources). By departing from the [batch infrastructure](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines/) used for non-streaming datasets, streams enable indexing of data into your Foundry Ontology in seconds to support latency-sensitive operational workflows.

You can now configure object types with stream input datasources directly in [Pipeline Builder](https://www.palantir.com/docs/foundry/pipeline-builder/outputs-add-ontology-output/) or [Ontology Manager](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines/#configuring-streaming-object-types), similar to other Ontology object types.

[![Ontology_streaming](https://canada1.discourse-cdn.com/palantir/optimized/1X/8fa352e5d355bb42c1f931de1e4e90dc0a66c12c_2_690x292.png)Ontology_streaming2550×1081 167 KB](https://canada1.discourse-cdn.com/palantir/original/1X/8fa352e5d355bb42c1f931de1e4e90dc0a66c12c.png)

*Configuring a streaming object type in Pipeline Builder*

[![stream_datasource_configuration](https://canada1.discourse-cdn.com/palantir/optimized/1X/b6bf81ed967cb2c15680594d99e6fd1a6c679473_2_690x478.png)stream_datasource_configuration1552×1076 82.3 KB](https://canada1.discourse-cdn.com/palantir/original/1X/b6bf81ed967cb2c15680594d99e6fd1a6c679473.png)

*Configuring a streaming object type in Ontology Manager*

If you do not yet have a stream configured, you can create one by [integrating with an existing stream in Data Connection](https://www.palantir.com/docs/foundry/data-connection/set-up-streaming-sync/) or by [building a streaming pipeline in Pipeline Builder](https://www.palantir.com/docs/foundry/building-pipelines/create-stream-pipeline-pb/). See the [indexing FAQ](https://www.palantir.com/docs/foundry/object-indexing/faq/) to learn more about how streams are indexed.

Learn more about [setting up a streaming sync](https://www.palantir.com/docs/foundry/data-connection/set-up-streaming-sync/#set-up-a-streaming-sync) and the [architecture of a streaming pipeline](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines/#funnel-streaming-pipelines).
