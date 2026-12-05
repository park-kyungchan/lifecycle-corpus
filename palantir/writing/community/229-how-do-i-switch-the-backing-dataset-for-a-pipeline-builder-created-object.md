---
title: "How do I switch the backing dataset for a pipeline-builder-created object?"
source_url: "https://community.palantir.com/t/229"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "905cbc92fb41a328464e513dc105ba1edc57dbd3f174ec498f79b00048d43697"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How do I switch the backing dataset for a pipeline-builder-created object?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-14T18:46:49.590Z updated=2024-05-14T20:00:39.923Z -->

I have an object backed by a pipeline. I now need to swap out the backing dataset for this object to another dataset with the same schema - how can I do this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-14T18:53:54.400Z updated=2024-05-14T19:08:55.352Z -->

Hi, if you want to replace the data in the backing datasource, you can bring in the new dataset you want to use as an input dataset into your Builder pipeline and directly connect it to the object target that is being outputted by the pipeline. On your next deploy, this will overwrite all the data in the backing datasource with the data in your new dataset.

If you want to completely replace your backing datasource (i.e., not just overwrite the data but actually update the Foundry dataset that it points to), you’ll have to go into Ontology Manager App and switch the backing datasource for the object type in there. Click on your object type → “Datasources” in the side panel → click the “Replace” button under “Backing datasource” and choose the dataset you want to use. Note that in this case, however, redeploying your pipeline without deleting the object target will cause the datasource to get overwritten.
