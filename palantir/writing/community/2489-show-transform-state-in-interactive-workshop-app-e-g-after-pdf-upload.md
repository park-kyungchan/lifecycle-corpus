---
title: "Show transform state in interactive workshop app (e.g. after PDF upload)"
source_url: "https://community.palantir.com/t/2489"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8932589b4e50c7ad8d82d609742160422dbb5ee7fd39636f62bb4fddbfa951d5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Show transform state in interactive workshop app (e.g. after PDF upload)

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-10T09:43:06.091Z updated=2025-01-10T09:43:06.091Z -->

I want to implement an interactive workflow and therefore created a workshop application. The user can upload PDF files to a media set. This media set triggers a pipeline and finally results in the backing dataset of an Ontology Object Type, which is displayed in the workshop app. All of this works pretty well, but I would like to give the user some feedback once they uploaded the PDF until the processed new Object becomes visible in the workshop app (could take a couple of minutes for the pipelines to process the new PDF). Also, I would like to display the current state (e.g. PDF text extraction, information processing, aggregation, syncing to Ontology, …).

What is the best recommended way to do so?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-01-13T10:37:46.431Z updated=2025-01-13T10:37:46.431Z -->

Thanks!

I was looking for more general status updates e.g.

1. I upload a PDF via the workshop action to a media set (status: “PDF uploaded to media set”)

2. The first pipeline which does the PDF processing is triggered (status: “PDF processing running”)

3. The first pipeline is finished and the second pipeline is triggered (status: “Entity extraction running”)

4. The second pipeline is done and the resulting dataset is the backing dataset of an Ontology object type (status: “Ontology syncing”)

5. Once this is done I see my object in the workshop app with all the information from the PDF, meta data etc

I am curious about the set up to get the status information, to make the workflow more transparent to the user (as opposed to user uploads PDF and has to wait 5 minutes) and to improve the workshop app.
