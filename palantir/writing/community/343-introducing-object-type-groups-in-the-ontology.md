---
title: "Introducing object type groups in the Ontology"
source_url: "https://community.palantir.com/t/343"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a207ac1fec3d459fa6eaa1ce7a3d111fda68bba5bcd2e53d0d29875e233ce100"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Introducing object type groups in the Ontology

---

<!-- post 1 group=Palantirians admin=True moderator=True created=2024-06-05T06:18:27.291Z updated=2024-06-05T06:18:27.291Z -->

## [Introducing object type groups in the Ontology](https://www.palantir.com/docs/foundry/announcements/2024-05/#introducing-object-type-groups-in-the-ontology)

Rather than tagging objects directly, builders can now utilize a fully-featured Ontology primitive called [groups](https://www.palantir.com/docs/foundry/object-link-types/type-groups/#object-type-groups-beta) to classify object types. Groups make it easier to search for objects and improve the legibility of complex ontologies.

### New group features

Group metadata can now be modified from the new Groups menu, accessible from the left-hand navigation bar in Ontology Manager. In addition, all groups [will now be discoverable to any user that can view the Ontology](https://www.palantir.com/docs/foundry/object-link-types/type-groups/#group-permissions). This change aligns group visibility with other [Ontology primitives](https://www.palantir.com/docs/foundry/ontologies/ontology-permissions/#ontology-roles) to increase clarity and transparency in governance.

[![otg1](https://canada1.discourse-cdn.com/palantir/optimized/1X/be757e87ad3b973071c65611eeff7700ac6b8844_2_690x418.png)otg12550×1545 257 KB](https://canada1.discourse-cdn.com/palantir/original/1X/be757e87ad3b973071c65611eeff7700ac6b8844.png)

*View and modify object type groups from the Ontology Manager*

Groups can be added or removed as part of object type configuration in Ontology Manager. Groups are also searchable and filterable in Ontology Manager, and are used in the Object Explorer Overview page to categorize object types.

[![otg2](https://canada1.discourse-cdn.com/palantir/optimized/1X/ea180b8444fc45dd9edc74a11617473c1adb1e90_2_690x366.png)otg22550×1355 342 KB](https://canada1.discourse-cdn.com/palantir/original/1X/ea180b8444fc45dd9edc74a11617473c1adb1e90.png)

*Add groups as part of object type configuration*

### Legacy groups

Some legacy groups were not eligible for automatic migration. In these cases, Ontology owners were notified via an Upgrade Assistant intervention that manual action was necessary.

As of May 22 2024, legacy groups that could not be safely migrated were hidden from operational users across all applications such as Workshop and Object Explorer. To provide backward compatibility, the names of legacy groups remain stored as [type class metadata](https://www.palantir.com/docs/foundry/object-link-types/metadata-typeclasses/) on object types.

Ontology owners may continue to manually migrate these hidden, legacy groups using Ontology Manager. To do this, navigate to the **Ontology Configuration** menu in the bottom left corner and select **Approve all Groups for migration**.

[![otg3](https://canada1.discourse-cdn.com/palantir/optimized/1X/a703311c7cf0d1d682ac0e84c0d08b64a70dee31_2_674x500.png)otg31632×1210 160 KB](https://canada1.discourse-cdn.com/palantir/original/1X/a703311c7cf0d1d682ac0e84c0d08b64a70dee31.png)

*Some legacy groups require manual migration to unlock new features*
