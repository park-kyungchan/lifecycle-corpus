---
title: "Struggling to connect to Salesforce"
source_url: "https://community.palantir.com/t/4786"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b2cbb81f48a604022518f9d814598152d0e84855ab9f7fd6faa321870e8555b7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Struggling to connect to Salesforce

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-15T20:35:09.449Z updated=2025-08-15T20:35:09.449Z -->

When trying to connect via Username/Password, we can successfully connect but only see these options in Explore Source:

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/1/1c240998ebb773211e6ddd67c20ee7c6b1f05bc2.jpeg)image523×500 44.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/1c240998ebb773211e6ddd67c20ee7c6b1f05bc2.jpeg)

None of the SF objects show up. We have tried a lot of debugging options and tried what was done here in a similar case, with no success: https://community.palantir.com/t/connecting-palantir-to-salesforce-how-do-you-access-the-data-tables-the-sobjects/2117

We have also tried to establish a connection with JWT token but ran into trouble trying to Perform a one-time authorization. Using this URL: `https://<salesforce-url>/services/oauth2/authorize?client_id=`**`<CONSUMER_KEY>`**`&redirect_uri=`**`<CALLBACK_URL>`**`&scope=api%20offline_access%20refresh_token&response_type=code&response_mode=query&nonce=bebmwgu22zh`and getting “site can’t be reached”.

Guidance on how to actually see SF objects would be great, we followed the username/password instructions closely, and weird that we can connect but only see debug and information datasets.

Thanks

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-12-01T18:52:08.039Z updated=2025-12-01T18:52:08.039Z -->

Hi there!

In the end we continued with Username-Password to connect.

I recommend setting setting this property at the bottom of the “Connection details” screen:

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/1/183e015e8b0bf01999123a01ea6ad0c7bceb24da.png)image727×121 2.86 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/183e015e8b0bf01999123a01ea6ad0c7bceb24da.png)

**It lets you see hidden error messages.**

In the end this part of the [Palantir Salesforce documentation](https://www.palantir.com/docs/foundry/available-connectors/salesforce) was important for us:

”If you experience authorization problems when trying to connect from Foundry and see `Failed: API security token required` in the **Salesforce Login History** of the user, you must add the user’s security token to the end of the password.”

Good luck!
