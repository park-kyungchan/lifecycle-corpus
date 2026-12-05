---
title: "Can access to a notepad be tied to access to an Object?"
source_url: "https://community.palantir.com/t/3943"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0036697b64ff8689cd92a8ef81cd53665b267e561ce88e45599f91876e140f36"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Can access to a notepad be tied to access to an Object?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-05-20T17:05:36.555Z updated=2025-05-20T17:05:36.555Z -->

I generate notepads via some AIP functions, as part of a Workshop application.

Those notepad contain information pulled from the Ontology. Specifically about one object for each notepad.

Given those information are sensitive, can I tie the notepad access to the original object access ?

In some way, like restricted views .. but for notepads ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-20T20:58:59.614Z updated=2025-05-20T20:58:59.614Z -->

Directly permissioning Notepads based on access to objects is not currently supported. Notepads are [Compass resources](https://www.palantir.com/docs/foundry/compass/move-and-share-resources/#share-and-manage-resources), so if there is a set of [markings](https://www.palantir.com/docs/foundry/security/protecting-sensitive-data/) that gates access to the objects, you could apply those same markings to the generated Notepads, or to the Compass folder where you output the generated Notepads.
