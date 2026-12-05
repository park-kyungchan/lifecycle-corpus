---
title: "Conflict Resolution - Object User Edited No Longer Exists in Latest Backing Dataset"
source_url: "https://community.palantir.com/t/445"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "cd58570e4d5ab58ec7e28a69fe58211e9a311408736ef6290f13e9597f34c02a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Conflict Resolution - Object User Edited No Longer Exists in Latest Backing Dataset

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-17T15:48:54.952Z updated=2024-06-17T15:48:54.952Z -->

Hi all I have a snapshot backing dataset for an object, and I’ve enabled user edits. If the user edits an object, and then afterwards the backing dataset is built and no longer includes that object (i.e., there is no object with the UID that was on the object the user edited), what happens in the ontology layer / in the materialized dataset that includes user edits? I want to assume that the object will disappear along with the user’s edits in both the object and in the materialized dataset. Is that correct? Thanks

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-17T16:33:30.254Z updated=2024-06-17T16:33:30.254Z -->

You are correct that when an object with a particular primary key is removed from the backing dataset, it is also removed from the final object state. However, the edits themselves aren’t lost. So if the object with that primary key re-appears in the backing dataset, the final object state will include any previously applied edits. [The example in the documentation](https://www.palantir.com/docs/foundry/object-edits/how-edits-applied/#strategy-1-apply-user-edits-default) outlines in more detail how the “user edit wins” strategy works in conjunction with changes to the backing dataset, assuming that’s the strategy you’ve enabled for your object type.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-18T13:47:23.753Z updated=2024-06-18T13:47:23.753Z -->

Thanks @user. If you have “apply latest version” strategy, then the the previously applied user edits will disappear forever – even if the object with that primary key reappears in the backing dataset, right?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-18T14:12:47.896Z updated=2024-06-18T14:12:47.896Z -->

Hi @user  - if “apply latest version” is enabled, the user edits are conditionally applied depending on:

- The [timestamp property](https://www.palantir.com/docs/foundry/object-edits/how-edits-applied/#configuration) that you’ve configured for conflict resolution - user edits are applied only if the timestamp associated with the edits is more recent than the value of the timestamp property.

- Whether you’ve configured any properties to be [edit only](https://www.palantir.com/docs/foundry/object-edits/how-edits-applied/#edit-only-properties) - user edits are applied to these properties regardless of the value of the timestamp property
