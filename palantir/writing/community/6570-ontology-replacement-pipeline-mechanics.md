---
title: "Ontology Replacement Pipeline Mechanics"
source_url: "https://community.palantir.com/t/6570"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-05-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fe6e8b057a881df12ce905056957b3d7553165caf14c99890048c29516760cc2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Ontology Replacement Pipeline Mechanics

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-05-11T14:31:50.520Z updated=2026-05-11T14:31:50.520Z -->

I am trying to iron out my understanding of how replacement pipelines for ontology objects work. Recently, I made changes to the schema (deleted properties) and backing dataset of of a streaming object. Once I saved my changes, I saw that a replacement pipeline kicked off and my live pipeline was running as usual. The schema status of the object was changed to updating as well. My understanding is that the live pipeline should still be able to serve all active workflows as usual until the replacement pipeline completes. However, we saw a number of OSDK based apps failing since they couldn’t load the objects (the root cause error was that it was unable to find the deleted properties). This doesn’t make sense to me and I’m wondering what the best practice is here when pushing schema changes to objects.

In this particular case, it was a streaming backed object and the replacement pipeline takes around 10-12 hours to run fully so its not really easy to find a downtime window where we can push this change.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2026-05-11T15:37:39.094Z updated=2026-05-11T15:37:39.094Z -->

Hi! The data of the active pipeline is still available to query, but the deleted property won’t be queryable because it’s been removed from the object type metadata. You should update your OSDK apps to stop relying on this property.
