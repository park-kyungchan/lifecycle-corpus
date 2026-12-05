---
title: "From an Action Type, how do I call a function that uses a custom type?"
source_url: "https://community.palantir.com/t/818"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0a297cfd10897779613a46a8b2287a2050d73a9be04f78936f57df11497e9e78"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# From an Action Type, how do I call a function that uses a custom type?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-23T22:54:09.593Z updated=2024-07-23T22:54:09.593Z -->

An action type rule can call a function. However, my function has a custom input type and I am getting this error when I try to reference it in my action type rule:

[![image](https://canada1.discourse-cdn.com/palantir/original/1X/0badc9081f70de65f1b70ffc08ee9e5817fe5509.png)image872×118 5.22 KB](https://canada1.discourse-cdn.com/palantir/original/1X/0badc9081f70de65f1b70ffc08ee9e5817fe5509.png)

or, if I remove the inline destructure:

[![image](https://canada1.discourse-cdn.com/palantir/original/1X/4d2b453c7495dcf1b9df9e89f80873add63e8f6e.png)image808×152 4.9 KB](https://canada1.discourse-cdn.com/palantir/original/1X/4d2b453c7495dcf1b9df9e89f80873add63e8f6e.png)

How do I call a function with a custom type in an action type?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-26T19:43:12.559Z updated=2024-07-26T19:45:13.449Z -->

This does not appear to be supported by Actions. I tried to create an Action in Ontology Manager and I get a similar error:

[![Screenshot 2024-07-26 at 3.36.55 PM](https://canada1.discourse-cdn.com/palantir/optimized/1X/748161249382aa77707a6c7c425f8a46d4335178_2_674x500.png)Screenshot 2024-07-26 at 3.36.55 PM875×649 38.8 KB](https://canada1.discourse-cdn.com/palantir/original/1X/748161249382aa77707a6c7c425f8a46d4335178.png)

(In this case, `MyCustomType` is an interface with a single `Integer` field.)
