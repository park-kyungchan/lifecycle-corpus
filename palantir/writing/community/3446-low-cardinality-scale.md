---
title: "Low Cardinality Scale"
source_url: "https://community.palantir.com/t/3446"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0409f7af2cd4c9a3a26e57535f31efb13f4078b5ee4d2a4274a99e365f8733b1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Low Cardinality Scale

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-04-08T17:18:18.345Z updated=2025-04-08T17:18:18.345Z -->

The “Low Cardinality” ontology property index hint. Is there a recommendation for how many unique values until it’s no longer “low” cardinality?

A property with [Yes, No, Maybe] seems pretty obvious that it would benefit. What about a US State column with 50 values? Is 50 unique values still low cardinality?

The docs just say what it does, but doesn’t give an indication of scale.

https://www.palantir.com/docs/foundry/object-link-types/metadata-render-hints#render-hints

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-04-10T08:59:17.941Z updated=2025-04-10T08:59:17.941Z -->

I’m speculating here, but I think this hint might only be used to determine what kind of filter visualization to use in some Object Explorer interactions? I also think it might be superseded by newer filter elements that automatically calculate a histogram and rank terms from *any* string property.

Would be curious to have some confirmation from someone with more details.
