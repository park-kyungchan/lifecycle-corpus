---
title: "Preview a PDF to a specific page in Workshop"
source_url: "https://community.palantir.com/t/262"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "cbf9db19e3fb8346e2214a6bdee9820823cbb19d6630bfb8deaa419d36ce265b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Preview a PDF to a specific page in Workshop

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-23T02:06:23.579Z updated=2024-06-01T02:28:10.128Z -->

I have a Media Set containing technical maintenance manuals as PDFs. I’ve configured a semantic search workflow based on the Build with AIP semantic search template. In my workshop frontend, I’d like to use the Media Preview widget to show the user the specific page that semantic search matched on (Document Chunk).

I have an Object-set in workshop with properties for the MediaSet rid and the page number. Can I preview the PDF to that specific page?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-23T02:25:25.238Z updated=2024-05-23T02:26:47.634Z -->

To solve this, you should instead use the [PDF Viewer](https://www.palantir.com/docs/foundry/workshop/widgets-pdf-viewer/) widget. The Media Preview widget is designed for *any* valid media type in a MediaSet (jpegs, etc), so it’s configuration is more general. PDF Viewer is specific to PDF type MediaSets, so it provides more PDF specific functionality.

In this case, use your page number property in the “Page Number” dropdown.

[![Screenshot 2024-05-23 at 11.25.03](https://canada1.discourse-cdn.com/palantir/optimized/1X/fab2494078717a62dc943f5d444452550b925d6f_2_329x500.png)Screenshot 2024-05-23 at 11.25.03442×670 81.2 KB](https://canada1.discourse-cdn.com/palantir/original/1X/fab2494078717a62dc943f5d444452550b925d6f.png)
