---
title: "How can I pass a base64 encoded image as part of AIP Orchestrator to call a Vision model?"
source_url: "https://community.palantir.com/t/478"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3985b453a929c51127f67335a53d69d222834c1a9925a91a9ac7dbfa41b841ac"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# How can I pass a base64 encoded image as part of AIP Orchestrator to call a Vision model?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-20T16:53:38.931Z updated=2024-07-04T10:38:55.642Z -->

[In this example of the documentation](https://www.palantir.com/docs/foundry/transforms-python/aip-orchestrators/#vision-completions-example), I can use an AIP orchestrator to call at high pace a GPT Vision model, for instance to query pictures that are stored in a mediaset.

However, I don’t have a mediaset in my case, but I have a b64 string which represented encoded pictures, as a column of my input dataset.

Is it possible to tweak this

```
    answered = completions.withColumn(
        ctx,
        df,
        [
            MultimediaPromptComponent(["system_prompt"], ChatMessageRole.SYSTEM),
            MultimediaPromptComponent([ImagePromptComponent(pngs, "mediaItemRid")]),
        ],
        "llm_answer",
    )

```

To something like

```
# ...
MultimediaPromptComponent([ImagePromptComponent(myb64col, "base64encoded")]),
# ...

```

What is the valid code to pass my b64 encoded images to the orchestrator ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-19T14:22:52.344Z updated=2024-07-19T14:22:52.344Z -->

Hey Vincent,

Unfortunately passing in the b64 string isn’t available at the moment. Was there a reason you don’t have the image in a MediaSet? Would be curious to understand your usecase a bit better.

Adrian

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2024-07-29T11:40:49.678Z updated=2024-07-29T11:40:49.678Z -->

Those pictures are ingested as a b64 - and I could see other usecases: pictures edited live in the code, pictures extracted from PDFs, …

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-07-30T14:05:58.183Z updated=2024-07-30T14:05:58.183Z -->

They are ingested into a dataset? I think in most cases, it makes most sense to store any images in foundry in a MediaSet primitive. Which is what is supported by the orchestrator. In the case of base64 images that are ingested (presumably png/jpg- the vision models usually support only a limited number of file types from what I have seen) it it pretty simple to ingest those directly as MediaSets or to convert the ingested files into a MediaSet.

In the case of live interactions, transforms tend not to be the location where those occur, that would be more a functions context
