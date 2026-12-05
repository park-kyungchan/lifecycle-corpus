---
title: "Function Backed Column Update Frequency"
source_url: "https://community.palantir.com/t/391"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "192a43fa20b70865b2f9177100d631aea60ff43a8a585d74577b2e7c4a6f9265"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Function Backed Column Update Frequency

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-07T16:12:30.012Z updated=2024-06-07T16:12:30.012Z -->

Hi Team,

I have an object table that involves a function backed column. The object table consists of objects of type A which do not update very often. The function returns a number based on computations using Object type B’s properties where Object type B is some other object which has some connections (conceptually; not ontology links) to Object type A. Object type B updates very often. Will my function backed column update whenever object type B updates?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-14T14:20:20.974Z updated=2024-06-14T14:20:20.974Z -->

Somebody please correct me if I’m wrong, but I think it depends on how object B is being updated.

I don’t think workshop is able to listen for changes to the ontology from other apps, object syncs, etc. It will, however, update if you submit an action that updates the ontology from the workshop app itself.

This only applies to a single instance of the workshop app e.g. if someone else submits an action on the app, your view of the app will not update simultaneously.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-14T19:47:12.789Z updated=2024-06-14T19:47:12.789Z -->

Workshop does support [auto-refresh](https://www.palantir.com/docs/foundry/workshop/auto-refresh/) based on outside updates. Thus, things such as new data ingestion, other users executing actions, etc, will refresh your workshop module based on which objectsets you listen for.

One thing that might not support your use case @user is that your ObjectTypeB is not visible in the module since it is derived in the function. Are you using B anywhere else in the module and can thus add the objectset as an auto-refreshing objectset? If you can, any change to B will refresh the entire workshop module and thus your function backed columns.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-18T14:03:34.019Z updated=2024-06-18T14:03:34.019Z -->

Like @user mentioned the object types that are watched in a Workshop module are explicitly defined in the Module settings, once we detect an update to one of the watched object sets the whole module will refresh and not just the watched object sets.
