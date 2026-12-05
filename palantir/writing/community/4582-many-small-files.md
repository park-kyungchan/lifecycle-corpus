---
title: "Many small files"
source_url: "https://community.palantir.com/t/4582"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1485e4aa5fae2ecaf93cbc73d04735986e8c2c7b84c8438f747de1182a645fda"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Many small files

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-24T09:38:28.085Z updated=2025-07-24T11:24:51.573Z -->

I have a dataset with 144,000 small files, we get a new file every 5 minutes, is there a way to repartition a dataset in place? does anyone have a first class solution to this problem?

the best idea I’ve had is to read the number of files in the ‘previous’ output dataset using an incremental transform, if is above a certain level change the output type to ‘replace’ in order to repartition it.

My first attempt:

```
from transforms.api import transform, incremental, configure, Input, Output
import logging
log = logging.getLogger(__name__)

@incremental(
    semantic_version=1)
@transform(
    output=Output("output),
    source=Input("input"),
)
def compute(ctx, source, output):
    if not ctx.is_incremental:
        source_df = source.dataframe().repartition("part_col")
        output.write_dataframe(source_df)
        return

    source_df = source.dataframe().repartition(1, "part_col")
    schema = source_df.schema
    previous_output = output.dataframe('previous', schema)
    num_files = len(list(output.filesystem().ls()))
    log.info(f"num_files{num_files}")

    # trigger a repartition snapshot
    if num_files > 500:
        out_df = previous_output.repartition("part_col")
        out_df.union(source_df)
        output.set_mode('replace')
    else:
        out_df = source_df
        output.set_mode('modify')

    output.write_dataframe(out_df)

```

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-24T20:52:28.679Z updated=2025-07-24T20:52:28.679Z -->

Creating a [projection](https://www.palantir.com/docs/foundry/building-pipelines/maintaining-incremental-performance#dataset-projections) is the standard, first-class solution to this problem in Foundry.
