---
title: "Where to find and add SSL certificates to the agent?"
source_url: "https://community.palantir.com/t/1047"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "df854131fc4275ec2023bf20195d12564a591b4cd03088b2f6b73cc35403a747"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Where to find and add SSL certificates to the agent?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-16T05:31:17.924Z updated=2024-08-16T05:31:17.924Z -->

Hi,

I’m trying to sync a file from Sharepoint using the Sharepoint connector and encountering an “Invalid SSL Certificate” issue. I’ve gone through the [public documentation](https://www.palantir.com/docs/foundry/available-connectors/sharepoint-online/), however, there are no mentions on where or how to find and add the certificate.

Hence, my question has two parts:

1. Where do I go in Sharepoint to grab the SSL certificate?

2. How do I add these certificates to the agent?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-10T06:18:51.263Z updated=2024-10-10T06:18:51.263Z -->

> I’m trying to sync a file from Sharepoint using the Sharepoint connector and encountering an “Invalid SSL Certificate” issue. I’ve gone through the [public documentation ](https://www.palantir.com/docs/foundry/available-connectors/sharepoint-online/), however, there are no mentions on where or how to find and add the certificate.

1. Open sharepoint in a browser

2. Click the lock icon, or the little settings icon to the left of the URL.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/148c85009bc46bb6c12ab6384c84ff73772c4a0a_2_497x500.png)image760×764 65.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/148c85009bc46bb6c12ab6384c84ff73772c4a0a.png)

1. Click “connection is secure”

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/b/bd3d22af6309ced0f982e45d44e7713586684e7b.png)image732×548 57.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/bd3d22af6309ced0f982e45d44e7713586684e7b.png)

1. 

Click “Certificate is Valid”

2. 

In the Certificate Viewer, click on “details” then “Export”.

3. 

Open the certificate in a text editor, and copy its contents.

4. 

Open the agent your sharepoint source is attached to

5. 

Click “Manage agent certificates”

6. 

Click “add a new certificate”

7. 

Give the cert an alias, and paste the contents of the certificate you retrieved from your browser - then save

8. 

Restart the agent

9. 

Retry your connection
