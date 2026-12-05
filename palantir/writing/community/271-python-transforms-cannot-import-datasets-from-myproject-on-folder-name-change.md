---
title: "Python transforms - \"cannot import 'datasets' from 'myproject'\" on folder name change"
source_url: "https://community.palantir.com/t/271"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f5739eeccd7233507c820adf66bf4344d5d066d45368de2da35d83cfd3ea6b73"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Python transforms - "cannot import 'datasets' from 'myproject'" on folder name change

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-05-28T06:42:30.941Z updated=2024-05-28T06:42:58.691Z -->

I’m getting the error `cannot import 'datasets' from 'myproject'` after having changing the name of the project folder structure from `datasets` to something else.

I’m writing python transforms in a code repository.

How can I fix this error ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-05-28T06:51:12.031Z updated=2024-05-28T06:51:12.031Z -->

Let’s assume you had `transforms-python/src/myproject/datasets` and you changed it to `transforms-python/src/new_project/my_folder`.

2 files in a python code repository need to change once and if you change the folder structure:

- `pipeline.py` ==> This files auto-detect the transforms in the tree of files, starting from a particular folder. You will nee to change the import statement, so that it crawl the directories and files from the new folder you created.

e.g. instead of

```
from myproject import datasets
# [...]
my_pipeline.discover_transforms(datasets)

```

you will need

```
from new_project import my_folder
# [...]
my_pipeline.discover_transforms(my_folder)

```

- `setup.py` ==> this references the `pipeline.py` as an entry point.

e.g. instead of

```
root = myproject.pipeline:my_pipeline

```

you will need

```
root = new_project.pipeline:my_pipeline

```
