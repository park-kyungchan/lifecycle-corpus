---
title: "SOAP webhook integration"
source_url: "https://community.palantir.com/t/773"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "73ee6f6459f6e250b8bb7ee30fb5d1c024b394ee802fdf536fffd5ee600ea823"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# SOAP webhook integration

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-19T12:16:47.244Z updated=2024-07-19T12:16:47.244Z -->

What’s the best way to integrate with a SOAP protocol HTTP service?

Hitting the endpoint must happen ad-hoc and invoking the service during data transformations is not an option.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-30T10:50:38.733Z updated=2024-10-30T10:50:38.733Z -->

You can use the [REST API source](https://www.palantir.com/docs/foundry/available-connectors/rest-apis/#rest-api-source) type with [webhooks](https://www.palantir.com/docs/foundry/data-connection/webhooks-overview/) to make SOAP requests over HTTP. Perhaps the REST API source should actually be called the “HTTPS source” since that’s what it actually offers ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=12)

We recently added support for XML body types (as well as a few others - plain text, HTML, and binary attachments) which should make it much easier to construct the SOAP request body that you wish to send as part of the request.

[![Screenshot 2024-10-30 at 10.48.45](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/58713b1d525ed06ba81e98c98aedbc23b88e5bbb_2_690x425.png)Screenshot 2024-10-30 at 10.48.451426×880 69.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/58713b1d525ed06ba81e98c98aedbc23b88e5bbb.png)
