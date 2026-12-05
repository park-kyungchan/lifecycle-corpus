---
title: "Unzipping Large Files in Foundry(100GB+)"
source_url: "https://community.palantir.com/t/3013"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9326d6fa4b7803cb2a247c2a4a7f2147b4bd263e3ed60e0c0cebe6e55ec8aac3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Unzipping Large Files in Foundry(100GB+)

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-27T18:35:03.976Z updated=2025-02-27T19:00:58.614Z -->

Hi,

I have a large zip file - 100GB. I split it first to upload to Foundry (to 100 different pieces, each 1GB).

I now want to unzip these files in Foundry. Here are the steps required as I understand:

1. Merge the split zip files (as there is no native way to interpret split zip files separately)

2. Unzip them

However, due to the size of the data, I am not sure how to approach the problem.

- In the first step, I would need to collect all the split zip files into driver memory to achieve merge operation. And 100 GB driver memory is not possible as I explored.

- In the second step, I would still have the same issue for the driver memory (before distributing it to executors)

Please let me know if you have any recommendations for unzipping these files.

Kind regards,

Baris

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-27T19:15:21.605Z updated=2025-02-27T19:15:51.392Z -->

A couple of iteration points:

- Later realised that driver memory != driver local storage. So, I would not need 100gb driver memory as the results will be stored in the local storage.

- But also the operations will be network heavy and there would be bottlenecks around this:

1. Downloading 100gb files from Foundry FileSystem to Spark Driver

2. After zip merge, uploading it back to Foundry and doing write operation.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-02-27T19:29:06.935Z updated=2025-02-27T19:30:16.815Z -->

You can unzip a file that does not fit into memory in python. A large driver / lightweight transform should be able to handle this pretty easily.

As you said, downloading/uploading the files might take a little time but I wouldn’t expect it to be prohibitively slow as transforms regularly download/upload terabytes of data

From a cursory google search, some options seem to be

gzip

stream-unzip

…
