---
title: "Security Marking application to Ontology RID"
source_url: "https://community.palantir.com/t/3696"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5a3f178bbc168813642f76342b284e2cb3eac76a8dcd5d3098f3ce7c06eb10e0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Security Marking application to Ontology RID

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-28T13:01:00.468Z updated=2025-04-28T13:01:00.468Z -->

can i apply a security marking to an entire ontology? (i.e. `ri.ontology.main.ontology.___` ) I am exploring the idea of segregating ontology usage via Scoped Sessions. If i have two Spaces each with an associated Ontology, can I apply two different markings to each Ontology (and a scoped session for each) to force users to only view one Ontology at a time? What would be the implications?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-01T01:31:15.313Z updated=2025-05-01T01:31:15.313Z -->

Hi @user,

What is the workflow you are trying to achieve? There are some drawbacks to scoped sessions and we might be able to offer you a better solution with some upcoming work.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-05-01T07:54:39.044Z updated=2025-05-01T07:55:26.475Z -->

hey @user thanks for the reply!

I was actually able to achieve this by hitting the following API to apply the marking to the entire Space:

```
POST https://{stack}.palantirfoundry.com/compass/api/markings/{spaceRid}
{
    "markingPatches": [
        {
            "markingId": {{markingId}},
            "patchOperation": "ADD"
        }
    ]
}

```

This seems to have also applied the marking to the Ontology too (i guess an ontology is a child of a space in the gk/permission tree?)

Switching between scoped sessions now shows/hides our Ontologies from the OMA ontology dropdown in the top left as i expected.

The reasoning for this is wanting to achieve segregation between a “Training” space (where users are granted permissions to create projects and object types freely & install marketplace products/examples), and a “Production” space (where governance controls are much stricter)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-05-02T13:30:03.735Z updated=2025-05-02T13:30:13.020Z -->

Makes sense. Glad you were able to achieve the desired outcome.

Yes, in most setups, ontologies are in a hidden project under the namespace.
