---
title: "Introducing conflict resolution strategies for Ontology user edits and datasource updates [GA]"
source_url: "https://community.palantir.com/t/346"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "104d21674f62e2deb944951b3d2e2fb9f94c1a4a4bedf385146fa8503b502256"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Introducing conflict resolution strategies for Ontology user edits and datasource updates [GA]

---

<!-- post 1 group=Palantirians admin=True moderator=True created=2024-06-05T07:13:07.219Z updated=2024-06-05T07:13:07.219Z -->

## [Introducing conflict resolution strategies for Ontology user edits and datasource updates [GA]](https://www.palantir.com/docs/foundry/announcements/2024-05/#introducing-conflict-resolution-strategies-for-ontology-user-edits-and-datasource-updates-ga)

Object instances in the Foundry Ontology can be created and modified by both input datasources and user edits. When a single object instance, such as a row or object with a specific primary key value, receives data from both the input datasource and user edits, these received values must be transparently resolved with a *conflict resolution strategy*.

You can [configure](https://www.palantir.com/docs/foundry/object-edits/how-edits-applied/#configuration) conflict resolution strategies at the object type level. Select an object type in Ontology Manager and navigate to the **Datasources** section.

Note that conflict resolution strategies are only supported for [Object Storage V2 object types](https://www.palantir.com/docs/foundry/object-backend/osv1-osv2-migration/).

### Conflict resolution strategies

There are two conflict resolution strategies for Ontology edits:

- 

[**Apply user edits (default)**](https://www.palantir.com/docs/foundry/object-edits/how-edits-applied/#strategy-1-apply-user-edits-default): With this strategy, the final state of an object instance is always determined by the user edits applied to it, regardless of any future datasource updates for the given object instance.

- 

[**Apply most recent value (limited beta)**](https://www.palantir.com/docs/foundry/object-edits/how-edits-applied/#strategy-2-apply-most-recent-value): With this strategy, user edits are only applied if the timestamp value of the user edit is more recent than the timestamp value of the datasource update for the given object instance.

This strategy also requires that the datasource contains a property with the Timestamp type; the Date property type will not work for this option. The **Timestamp** property is used to evaluate whether a user edit or input datasource update should be applied.

[![csro1](https://canada1.discourse-cdn.com/palantir/optimized/1X/d4d6b5c4711dde28aa767d5d8783f7a9821d766d_2_690x368.png)csro1700×374 62.4 KB](https://canada1.discourse-cdn.com/palantir/original/1X/d4d6b5c4711dde28aa767d5d8783f7a9821d766d.png)

*Configure conflict resolution strategies in Ontology Manager*

### Configure different resolution strategies for multiple datasources

You can configure different conflict resolution strategies for each input datasource of the object type. For example, for an object type backed by two datasources, you can configure one datasource to use the **Apply user edits** strategy and the other datasource to use the **Apply most recent value** strategy.

[![csro2](https://canada1.discourse-cdn.com/palantir/optimized/1X/99c857ff18e0dd8df0dbdc723d6cb32559a1b89f_2_406x500.png)csro2858×1056 51.6 KB](https://canada1.discourse-cdn.com/palantir/original/1X/99c857ff18e0dd8df0dbdc723d6cb32559a1b89f.png)

*Configure conflict resolution strategies for multiple datasources in Ontology Manager*

If a user edit updates properties across multiple datasources, Ontology Manager will determine whether to always apply or conditionally apply the edits using the conflict resolution strategy of the datasource that backs the property.

[Learn more about how user edits are applied.](https://www.palantir.com/docs/foundry/object-edits/how-edits-applied/)
