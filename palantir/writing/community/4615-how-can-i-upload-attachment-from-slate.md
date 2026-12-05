---
title: "How can I upload attachment from slate?"
source_url: "https://community.palantir.com/t/4615"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7931a0365fb0e8f61d86c83f684ad567fb38897461599017ca27655276749d6a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I upload attachment from slate?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-29T06:33:43.568Z updated=2025-07-29T06:33:56.237Z -->

In Slate, I want to upload an attachment.

I see an api in the API Gateway that allows for attachment uploads, however this fails with errors like

```
"Cannot convert body of response to Json: com.fasterxml.jackson.core.JsonParseException: Unexpected character ('<' (code 60)): expected a valid value (JSON String, Number, Array, Object or token 'null', 'true' or 'false')
at [Source: REDACTED (' StreamReadFeature.INCLUDE_SOURCE_IN_LOCATION = disabled); line: 1, column: 1]"

```

How can I upload attachments from Slate ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-07-29T06:33:59.880Z updated=2025-07-29T06:33:59.880Z -->

Slate has trouble processing binary data through its query endpoint when interacting with the /v2/ontologies/attachments API. This can lead to malformed uploads or failures, which may manifest as JSON parsing errors like the one you encountered (“Unexpected character (‘<’)…”).

One workaround is to use a Foundry Function to handle the upload or download.

See https://community.palantir.com/t/how-can-i-upload-an-attachment-in-a-typescript-v2-function/4395

You can call this function directly from Slate:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f6e3a46f544277ea0384cbfeecd32786940d78b0_2_690x417.png)image1115×674 42.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f6e3a46f544277ea0384cbfeecd32786940d78b0.png)
