---
title: "Ingest files from many subfolders from sFTP / Azure Blob Storage / etc"
source_url: "https://community.palantir.com/t/663"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a95f2b83c027748789048a5fe32237e01a349c9536506061dd047a2ef9b906a1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Ingest files from many subfolders from sFTP / Azure Blob Storage / etc

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-07-09T12:41:35.106Z updated=2024-07-09T12:41:35.106Z -->

I have a structure of files that is highly nested in folders in my source system:

```
- Root
  - Folder1
    - Subfolder1
      - SubSubfolder1
        - File1.txt
        - File2.md
      - SubSubfolder2
        - File3.txt
    - Subfolder2
      - SubSubfolder3
        - SubSubSubfolder1
          - File4.md
  - Folder2
    - Subfolder3
      - SubSubfolder4
        - File5.txt
      - SubSubfolder5
        - SubSubSubfolder2
          - File6.md
          - File7.txt

```

How can I configure my Data Connection Sync so that I can ingest all files from all subfolders ?

Note: I see the path matches option, but I want to know if I can specify something like `*/file*` as a pattern, or something like it, to match all files regardless of their path.

![image](https://canada1.discourse-cdn.com/palantir/original/1X/d7ff529f599474b885ae973ca0d4eaac2334d896.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-11T17:02:14.289Z updated=2024-07-11T17:02:14.289Z -->

The “Path matches” option takes a regular expression, not a UNIX-style glob. So if you wanted to match all text in a folder you would want `folder/.*.txt`
