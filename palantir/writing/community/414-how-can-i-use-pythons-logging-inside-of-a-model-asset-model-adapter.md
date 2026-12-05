---
title: "How can I use python's logging inside of a model asset/model adapter"
source_url: "https://community.palantir.com/t/414"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8b1dc58421ae242645925f44c089f6d150fa87362bde242acecbe3be732d7751"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 5 regular posts); usernames omitted."
---
# How can I use python's logging inside of a model asset/model adapter

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-11T14:44:54.278Z updated=2024-06-13T15:26:03.267Z -->

Hello,

I’m trying logging inside of a model adapter’s model code, logging example code:

```
import logging

logger = logging.getLogger(__name__)
logger.info("Hello World")

```

Executing the model code in a transform adds my logs to the Build’s logs. But when I use the published model asset the logs are not inside the Build where the model asset is used. I consume the Model Asset in a transform via a ModelInput.

How can I add/enable the logging inside of the model asset in the Build logs that use the model asset?

Thanks in advance for your help!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-13T13:40:12.561Z updated=2024-06-13T13:40:12.561Z -->

> Executing the model code in a transform adds my logs to the Build’s logs. But when I use the published model asset the logs are not inside the Build where the model asset is used. I consume the Model Asset in a transform via a ModelInput.

This should just work by default, but you might want to tag the transforms product since they would have more context on logging in transforms

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-17T10:58:44.471Z updated=2024-06-17T11:00:09.688Z -->

After testing it again this works now.

Using the following code in the model adapter:

```
import logging

logger = logging.getLogger(__name__)
logger.info("Hello World")

```

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-11-06T15:17:24.831Z updated=2024-11-06T15:17:24.831Z -->

Yes, various log levels work as well
