---
title: "How can I convert a dataset of files to a mediaset easily?"
source_url: "https://community.palantir.com/t/1667"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "182df16a326ca25d5c0be70e316fb3a78aa971641b0125834db0e855a53eee6e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# How can I convert a dataset of files to a mediaset easily?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-28T18:50:17.580Z updated=2024-10-28T18:50:17.580Z -->

I’m ingesting files from a sharepoint, which are PDFs.

I see sharepoint is not supported [there](https://www.palantir.com/docs/foundry/data-connection/media-set-sync/), hence what’s the best way to convert a dataset to a mediaset, preferably in a no-code way.

How can I convert this dataset of files to a mediaset ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-28T20:08:45.052Z updated=2024-10-28T20:08:45.052Z -->

Hey currently this isn’t supported (there isn’t a way to do this in a no-code way in Pipeline Builder)

Can let the media set folks comment beyond that if there are any workarounds they can think of

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-28T20:41:20.046Z updated=2024-10-28T20:41:54.193Z -->

Hi, there isn’t a no-code way to do this at the moment.

The workaround would be to use this method in the python sdk that takes files in a dataset and uploads them to a media set [here](https://www.palantir.com/docs/foundry/transforms-python/media-sets/#upload-from-a-filesystem-catalog-dataset).

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-10-28T21:16:31.413Z updated=2024-10-28T21:16:31.413Z -->

I ran into this earlier on today. My dataset had a few xlsx files I had to exclude to prevent exceptions.

```
> from transforms.api import transform, Input
> from transforms.mediasets import MediaSetOutput
> 
> 
> @transform(
>     pdfs=Input('\input_dataset_path'),
>     output_pdfs=MediaSetOutput('\output_mediaset_path')
> )
> def convert_dataset_to_mediaset(ctx, pdfs, output_pdfs):
> 
>     def process_file(fs):
>         with pdfs.filesystem().open(fs.path, 'rb') as f:
>             if 'xlsx' not in fs.path:
>                 output_pdfs.put_media_item(f, fs.path)
> 
>     pdfs.filesystem().files().foreach(lambda fs: process_file(fs))

```
