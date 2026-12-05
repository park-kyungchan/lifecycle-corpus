---
title: "How to pass additional parameter to LowLevelManualFunction in Java transforms?"
source_url: "https://community.palantir.com/t/674"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "95038348dceabe4a5e0d4ca1cb6980055e64a1a527b6a9d3b9b8e157862f45bc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to pass additional parameter to LowLevelManualFunction in Java transforms?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-09T16:35:27.003Z updated=2024-07-09T16:35:27.003Z -->

I have a LowLevelManualFunction that I am using to process files using Java transforms.

I want to parametrize my function. I attempted doing it by using a private property, set during construction:

```
LowLevelTransform lowLevelManualTransform = LowLevelTransform.builder()
                .computeFunctionInstance(new XlsxToDataframe(my_parameter_here))

```

The code compiles, the checks run successfully, but the build errors with `java.io.NotSerializableException`

How could I pass a parameter to my LowLevelManualFunction?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-09T20:25:49.063Z updated=2024-07-09T20:25:49.063Z -->

The class that holds the compute function needs to implement `java.io.Serializable`.

In my case, updating `XlsxToDataframe` definition to just contain `implements java.io.Serializable` solved the issue.
