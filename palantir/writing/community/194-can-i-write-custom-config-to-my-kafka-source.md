---
title: "Can I write custom config to my Kafka source?"
source_url: "https://community.palantir.com/t/194"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4ab3c919d2d9bfd2d39323c36560686d375daada5bfb87eb992fd36392e14447"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Can I write custom config to my Kafka source?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-03T09:06:43.150Z updated=2024-05-03T09:06:43.150Z -->

I have a Kafka source and I want to write some custom configuration beyond what standard Kafka streaming UI offers. Specifically I would like to override some of the “standard” SSL configurations to allow for custom certificate and truststore setups that our team uses. Is there a way to edit these settings, beyond what the UI offers?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-03T14:42:30.003Z updated=2024-05-03T14:42:30.003Z -->

Nope the options in the UI are pretty much the only options that the connector supports. That being said the keystore and trustore should be configurable. The docs for the connector show how to configure mutual ssl. Did you go through that?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-05-03T14:55:36.449Z updated=2024-05-03T14:55:36.449Z -->

Yup! We just had some issues with trying to set custom certificates with an unmanaged agent. Switching to a managed agent and then using importing certificates via the standard method in the UI worked. thanks!
