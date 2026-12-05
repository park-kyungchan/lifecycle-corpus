---
title: "Drilling down on \"Incompatible usage\" for a OSv2 migration?"
source_url: "https://community.palantir.com/t/3299"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b6c7c604e38441bcddcb7b6d36fe0155993e2122818473ffda6ff6c447c20e81"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Drilling down on "Incompatible usage" for a OSv2 migration?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-03-26T12:47:10.767Z updated=2025-03-26T12:47:10.767Z -->

I’ve got an object type that I’ve held off on migrating for a long time, but now finally need to bite the bullet on so that I can do more with Automations live monitoring.

That said, there is a lot of usage of this object type across a whole range of Workshop modules, actions, functions, etc and I’m trying to make sure nothing will break.

The migration wizard is very reassuring with the soak time and rollback support, so my main hesitation is the “incompatible usage” metric - the chart indicates a small number of ongoing incompatible reads, but drilling in just gets me to the level of an individual resouarce (i.e. Workshop module) and doesn’t give any indication about what that usage represents.

The [docs](https://www.palantir.com/docs/foundry/object-backend/osv1-osv2-migration#incompatible-usage) only provide examples for non-breaking usage related to hitting API endpoints directly, but all this activity is primarily driven by Workshop, which I imagine should all be ok?

Are these likely false positives? Is there a way to be more certain or investigate further?

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/9/9e12a8739cf671672d7a562ea46c5e15ddcf4899_2_690x498.png)image1640×1186 49.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/9e12a8739cf671672d7a562ea46c5e15ddcf4899.png)

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-03-31T16:23:37.878Z updated=2025-03-31T16:23:37.878Z -->

Thanks @user - I think we tracked this down to using the legacy Edit History widget in Workshop, which makes calls to Phonograph instead of through OSS.
