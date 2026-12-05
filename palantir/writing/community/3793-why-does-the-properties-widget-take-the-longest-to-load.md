---
title: "Why does the Properties widget take the longest to load?"
source_url: "https://community.palantir.com/t/3793"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f52590dd8353ef3611e60d5b067d7da765330951cfbc0123972899178dfb407e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Why does the Properties widget take the longest to load?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-06T14:21:20.795Z updated=2025-05-06T14:21:20.795Z -->

I would like my workshop app to load much faster. Using the Workshop Profiler, I see that my Properties widget takes the longest to populate. Screenshot attached. My properties widget does traverse linked objects for some of the property values to show, so I assume that’s what is slow.

[![Screenshot 2025-05-06 at 10.20.56 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a097cfbeb1bde9d9e0fbe742fd5f294d94fa2625_2_299x500.png)Screenshot 2025-05-06 at 10.20.56 AM784×1308 83.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a097cfbeb1bde9d9e0fbe742fd5f294d94fa2625.png)

[![Screenshot 2025-05-06 at 10.21.04 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/9/906ce1fb197ed4b464984e2575080eca7f01e989_2_206x500.png)Screenshot 2025-05-06 at 10.21.04 AM696×1688 67.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/906ce1fb197ed4b464984e2575080eca7f01e989.png)

Any suggestions?

My thinking:

1. Make a copy of the linked properties in my core object (Ticket), so that the property widget only loads properties on my core object vs. having to traverse objects and get their properites. The downside is that I will have to update all my functions to make sure the “Status Name” on my Ticket object is always correct, while the linked Status object is the real source of truth.

2. Is there anyway to load the page and have those trickle in later? So like load all the properties that aren’t linked and then load the linked ones?

In addition, we have some functions that run calculations on our ticket, for SLAs. That function seems to take a while. Could we have that load after the page loads too? It would be on-screen, but like have that load last or something. Alternatively, I could have an automate that run every minute to update the SLA values for all tickets, but that seems expensive.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-05-06T18:48:32.072Z updated=2025-05-06T19:03:47.745Z -->

Below are some more tests. I think the issue that any linked object property is slow. Also, I agree, saving the property on the core Ticket would defeat the whole point of the ontology, but we deal with so many tickets I would rather this load faster. That is more important for this use case.

It wasn’t loading the same property list 1 twice, there are just 2 widgets in the workshop app with the same name. So ignore that.

To fix this loading speed, is there something Foundry product could do? Like index common linked search arounds? Every ticket view load, its the same search around. There aren’t many objects either.

Reloaded it 3 times with all 4 linked object properties

2.73 seconds

3.56 seconds

3.17 seconds

I removed only the Component linked object property

2.47 seconds

2.82 seconds

I removed only the Issue Type linked object property

3.37 seconds

3.17 seconds

I removed only the Priority linked object property

2.49 seconds

2.71 seconds

I removed only the Project linked object property

2.75 seconds

3.74 seconds

I removed all the linked object properties. This is why I’m really considering exploring this option. Its so much faster for the properties directly on the object.

0.44 seconds

0.23 seconds

0.27 seconds
