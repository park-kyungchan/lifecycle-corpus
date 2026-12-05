---
title: "Dynamically Defining a Pipeline from an external JSON File"
source_url: "https://community.palantir.com/t/3698"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "51dcc8cc4a4afe4686707f3110cbc5f1bb19e481137e311617973ba8d6fc218c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Dynamically Defining a Pipeline from an external JSON File

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-28T14:51:11.545Z updated=2025-04-28T14:53:22.630Z -->

Hello,

I am aware that we can define a Python Transforms pipeline from a JSON file by using a transform generator and ensuring that any inputs to the pipeline already exist before we commit the JSON file.

To do this we would have a pre-defined path prefix for all pipeline input and output types. E.g. if we had 3 sequential stages “X”, “Y” and “Z”, we could put our inputs for X in `namespace/project/X/inputs/{input_name}`, and the outputs in `namespace/project/X/outputs/{ouput_name}`, with the next stage of the pipeline using the previous stage’s outputs as inputs.

The transforms generator can then iterate through each stage of the JSON and dynamically define the inputs when the code is committed.

Our problem is, if this JSON file is coming from e.g. an external library, or something external to the repository, we want to be able to have the jobspecs of these transforms updated automatically when the library updates, without having to manually bump the version in the repo. We would also be ok with this just being done via API calls that we can automate. Is this possible? How can this be done?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-29T10:19:51.406Z updated=2025-04-29T10:20:26.509Z -->

If I understand your usecase properly you want to have some arbitrary file (which in your case seems to be JSON, but doesn’t really need to be) which you read in a transforms generator and then create transforms from?

I assume the JSON will be something like:

```
{
    "transforms": [
        {
            "input": "x",
            "filter": "mycol > 10"
        }
    ]
}

```

Which you then parse in the transform generator code in your code repository.

Where are you intending to get this file from? Are you trying to ingest it as a dataset and read it? That won’t be easy to make work with the timing of running checks etc. You mention reading it from an external library - in that case it might be slightly easier to work with.

I’d be interested to have some more information about the problem you’re trying to solve. You’re going against quite a few significant design decisions in the platform and this will end up being a fragile setup of scripts and external transforms which will be a nightmare to maintain. Of course, it might still be worth it but there is likely a much better way to accomplish whatever you’re trying to achieve.
