---
title: "Understanding scheduled data updates in Ontology Manager"
source_url: "https://community.palantir.com/t/226"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7611c225e1a131224b35abd2bf420da97955fb9f26daa31b821e0bcea5e4fecd"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Understanding scheduled data updates in Ontology Manager

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-14T07:14:35.989Z updated=2024-05-14T07:14:35.989Z -->

I am using Foundry’s platform application [Ontology Manager](https://www.palantir.com/docs/foundry/ontology-manager/overview/) and I am inspecting an existing object type.

I am trying to find out if and when (time and/or conditions) the present object type is scheduled to be updated to fetch for new data. Is this information available in Ontology Manager ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-14T07:30:36.691Z updated=2024-05-14T07:57:07.630Z -->

An object type refreshes its data in response to updates from the underlying data source. This triggers a reindexing process for the targeted object storage databases, which incurs some delay following the update of the underlying data source. ([Documentation](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines/#live-pipelines)). It is not feasible to set time-based schedules for the updates of an object type; however, it will consistently reindex in the presence of new data.

In the datasources tab you can go open the backing datasource and see under the history tab how often this has updated and view schedules for how often it is set to update. If the backing datasource is a Restricted View, you will have to view the backing dataset of the Restricted View for any schedule configuration.
