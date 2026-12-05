---
title: "Aborting incremental media set transform"
source_url: "https://community.palantir.com/t/4645"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b379c9093fb4a6db2521f86ffa3a20ab7a9ebdb7fb3b3fb96c64633302d27ed9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Aborting incremental media set transform

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-31T11:48:45.002Z updated=2025-07-31T11:48:45.002Z -->

If I’m writing a regular dataset incremental transform in Python, I can abort the output when relevant to prevent triggering downstream updates:

```
from transforms.api import transform, incremental, Input, Output

@incremental()
@transform(
    my_input=Input("ri.foundry.main.dataset.12345"),
    my_output=Output("ri.foundry.main.dataset.67890")
)
def compute(my_input, my_output):
    # [...]

    if no_new_output:
        my_output.abort()
        return

    # [...]

```

However, when writing media set transforms, this causes an error: `AttributeError: 'MediaSetOutputParam' object has no attribute 'abort'`.

```
from transforms.api import transform, incremental
from transforms.mediasets import MediaSetInput, MediaSetOutput

@incremental(v2_semantics=True)
@transform(
    media_in=MediaSetInput("ri.mio.main.media-set.12345"),
    media_out=MediaSetOutput("ri.mio.main.media-set.67890"),
)
def translate_images(media_in, media_out):
    # [...]

    if no_new_output:
        media_out.abort()
        return

    # [...]

```

How can we write incremental media pipelines that can abort transactions?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-31T11:50:16.150Z updated=2025-07-31T11:50:16.150Z -->

Call `abort_job()` on the `TransformContext` object:

```
from transforms.api import transform, incremental
from transforms.mediasets import MediaSetInput, MediaSetOutput

@incremental(v2_semantics=True)
@transform(
    media_in=MediaSetInput("ri.mio.main.media-set.12345"),
    media_out=MediaSetOutput("ri.mio.main.media-set.67890"),
)
def translate_images(ctx, media_in, media_out):
    # [...]

    if no_new_output:
        ctx.abort_job()
        return

    # [...]

```

Docs:

- https://www.palantir.com/docs/foundry/transforms-python/incremental-media-sets#abort-incremental-transforms

- https://www.palantir.com/docs/foundry/transforms-python/abort-transactions#how-do-aborted-transactions-relate-to-incremental-transactions
