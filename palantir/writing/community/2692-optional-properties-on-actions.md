---
title: "Optional Properties on Actions"
source_url: "https://community.palantir.com/t/2692"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e9026f46e147059f631db97a614b9afeb91f728256f120c5cdf4cde0b9564e15"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# Optional Properties on Actions

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-29T16:46:53.667Z updated=2025-01-29T17:29:58.073Z -->

I have an object type that 100 properties. I have an action that only requires 10/100 of those properties in order for the action to be executed - do I make the other properties optional by excluding them from the action?

And is there a way to by default make all properties on an action optional besides toggling them in the form?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-01-29T17:29:52.360Z updated=2025-01-29T17:29:52.360Z -->

Hey @user - thanks for the response! I am specifically interested in optional properties for actions in OSDK. Would the form make these properties optional for OSDK or would I need to make them optional elsewhere?

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-01-29T20:03:35.199Z updated=2025-01-29T20:03:35.199Z -->

> AFAIK: Once the parameters are configured as optional in the Ontology Manager, the OSDK will automatically treat them as such. You do not need to make additional changes in the OSDK code to handle optional parameters.

Can you expand on where we are supposed to configure them as optional in Ontology Manager? On the action or the object type? Because they were already marked as optional on the object type, but the API call to the action error’d stating it expected all of them. So I believe the next place to mark as optional is in the “Rules” tab? It’s unclear the source of truth for property optionality for OSDK Actions.
