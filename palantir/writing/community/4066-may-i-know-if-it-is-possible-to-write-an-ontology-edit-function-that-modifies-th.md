---
title: "May I know if it is possible to write an ontology edit function that modifies the path of an uploaded file"
source_url: "https://community.palantir.com/t/4066"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a491dde0d48c9f6d2fb070458eb546802f9235f0b427c4d46bb30e4908412d25"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# May I know if it is possible to write an ontology edit function that modifies the path of an uploaded file

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-02T22:19:04.296Z updated=2025-06-02T22:19:04.296Z -->

Hi, I would like to write an ontology edit function that modifies the path of an uploaded file.

```
export class File_upload { 
    @OntologyEditFunction()
    @Edits(QcTransaction)
    public async uploadFile(uploadedFile: MediaItem): Promise<void>  {
        const data = await uploadedFile.getMetadataAsync();
        const originalPath = (data as IMediaItemInfo).path;
        const path = `DOCUMENT/${originalPath}`;
        // TODO: Change the path of the uploaded file
        console.log(path);
    }
}

```

Is this possible? Alternatively, is there any way to change a document’s path after it has already been added to a media set?
