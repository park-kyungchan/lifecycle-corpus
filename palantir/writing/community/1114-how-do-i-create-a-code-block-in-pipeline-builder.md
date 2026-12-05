---
title: "How do I create a code block in pipeline builder?"
source_url: "https://community.palantir.com/t/1114"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4357cee5fae32e841eaa6ae342af71b2fb88bc5734defd53c6d7ede7cf64d037"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How do I create a code block in pipeline builder?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-22T09:18:47.103Z updated=2024-08-22T09:18:47.103Z -->

How do I create a code block in pipeline builder? I can’t seem to find it in the transform options

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-22T09:32:27.772Z updated=2024-08-22T09:32:27.772Z -->

Hi,

Pipeline Builder doesn’t support code blocks directly in the UI.

We support user defined functions (UDFs), but these are authored in code repositories, then published and imported into a pipeline.

See [documentation](https://www.palantir.com/docs/foundry/transforms-java/user-defined-functions/) for more info.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-08-22T09:53:17.495Z updated=2024-08-22T09:54:46.599Z -->

Expanding on this for the end to end solution:

1. Create a new code repository

2. Select “Functions” in the the repo creation UI

3. Select “Python Functions” in the next UI page

4. Create a python file in `python-functions/python/python_functions`

5. Write your function which takes as inputs individual values, not containers such as pyspark columns. Make sure that you add type annotations to all your function parameters and the return type.

6. Commit your code

7. Tag your code and release it

8. Wait for the release to complete

9. Switch to your pipeline builder

10. In the top left click the drop-down that says “reusables”

11. Click “user-defined functions”

12. Click “import UDF”

13. Add the UDF you have created

14. Create a transform path in pipeline builder

15. You can now find your function amongst the available transformations.
