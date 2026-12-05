---
title: "Is Foundry capable of receiving and processing messages from the Surescripts HISP? Specifically, does it support the Direct Trust protocol?"
source_url: "https://community.palantir.com/t/497"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a5a93ae45483f5167db26337c77b5a7e3013e51dfa55cb159acea05189eec34f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 4 regular posts); usernames omitted."
---
# Is Foundry capable of receiving and processing messages from the Surescripts HISP? Specifically, does it support the Direct Trust protocol?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-24T09:28:11.544Z updated=2024-06-24T12:23:01.742Z -->

Surescripts HISP utilizes the direct trust framework/protocol to exchange information. It leverages SMTP servers to send and receive information. But the SMTP server would have to be HISP approved in order to be able to receive data.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-24T13:50:35.193Z updated=2024-06-24T13:50:35.193Z -->

I am not familiar with HISP but Foundry does not provide tooling to receive emails via SMTP.  Generally speaking in most cases connections are made from Foundry to read data from external systems instead of external systems pushing data into Foundry. Does Surescript support a pull model? Could you use transforms with python to query the data that you are interested in?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-27T23:04:29.879Z updated=2024-06-27T23:04:29.879Z -->

There are two parts to this:

1. Foundry having the technical capability to receive messages over SMTP. Today, this is not something we offer out of the box but is very much something we can consider as a feature request to add to the suite of connectivity options we offer.

2. Palantir/Foundry getting accreditation from direct trust specifically to receive HISP messages. I’ve started a thread internally to understand if this is something we want to pursue and if it makes sense at the platform level versus something that individual customers should be applying for with Foundry as the backing technology. You’re the first customer I’ve seen ask for this and it will likely take some time to work through what would be required to make this happen.

Given those points, I think there are technical solutions that you could consider such as an intermediate hop using an external email service, for example receiving the HISP messages via Amazon SES, and then writing the data to Foundry. I am not sure of the compliance implications of this and how you’d go about getting certification for a custom SES setup since Amazon doesn’t appear in the list of HISP-certified organizations on the direct trust website.
