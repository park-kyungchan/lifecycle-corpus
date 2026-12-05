---
title: "Bulk extraction of information in chunks of documents in Pipeline Builder"
source_url: "https://community.palantir.com/t/2977"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d05f3361f6c42eccc13812f029f5d36057baa9d0e043f7b1a50ea5f11d4402c8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Bulk extraction of information in chunks of documents in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-02-25T12:45:53.734Z updated=2025-02-25T12:46:26.468Z -->

In Pipeline builder, I have a mediaset and a dataset that represents chunks of the documents stored in the mediaset.

I want to find the relevant chunks to answer a specific question (e.g. “Is there a chunk about ABC”) and then summarize/extract the particular information I’m interested in.

The extract is trivial once the chunks have been identified.

Question: How can I find the “relevant chunks” in each document to answer this particular question ?

I see there is a KNN join, but I would need to join on the document_id (as I want to find this information in each document), so I believe it doesn’t really fulfill this need. Maybe I’m missing something ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-25T13:29:51.185Z updated=2025-02-25T13:29:51.185Z -->

Hey Vincent,

I have used this flow in the past for retrieval:

1. Use the Document Layout Extraction model (its Experimental so you may need to enable it) on the document which returns you chunks (bounding boxes of the content piece in the PDF).

2. Then run a GPT-4o query on each of the chunks of content to summarise or transcribe words/ tables in the chunks.

3. Now embed the GPT-4o result using an embedding model

4. Now upon inference - run a KNN search on the query’s embedding and the chunk embedding and you can get the top k chunks. Note: you might have to change this logic slightly based on your usecase.

5. Pass the top k chunks’ content to a GPT model to summarise and generate an answer to the initial query.
