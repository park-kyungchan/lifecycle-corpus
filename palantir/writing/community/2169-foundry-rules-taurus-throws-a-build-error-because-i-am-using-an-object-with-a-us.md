---
title: "Foundry Rules (Taurus) throws a build error because I am using an object with a user-edit property. How do I get past this?"
source_url: "https://community.palantir.com/t/2169"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "80b6c312b15d9c6ede97921e68cb1b103e9173c96b3914c9ec42bcdea5be5bd3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Foundry Rules (Taurus) throws a build error because I am using an object with a user-edit property. How do I get past this?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-10T23:29:33.764Z updated=2024-12-10T23:29:33.764Z -->

Hi! I’ve updated my Foundry Rule (Taurus) by adding in a new object. This new object has a property that is user-edited, via a logged action. I have generated materializations for both the object and the action log.

However when i retrigger the build of the Taurus rule, I get an error. The AIP-generated explanation of the error is below. How can I configure a writeback dataset for this object type to get past this Taurus error?

> The build failed due to an unsupported configuration in Foundry Rules. Specifically, the error message indicates that “Object Storage V2 object types with ‘edit only’ properties and no writeback dataset are not yet supported in Foundry Rules.” This means that the object type `rtnmrhgi.<objectid>` has ‘edit only’ properties but lacks a writeback dataset, which is currently not supported.

> To fix this issue, you can either:

1. Configure a writeback dataset for the object type.

2. Remove the ‘edit only’ properties from the object type.
