---
title: "Can I write multiple times in Lightweight transforms via write_table?"
source_url: "https://community.palantir.com/t/6084"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-02-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c078fb776f362f83b49e41d7a9bebba4df5d875702e87d25e71163fdafe425e1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Can I write multiple times in Lightweight transforms via write_table?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-02-23T23:52:35.777Z updated=2026-02-23T23:52:35.777Z -->

I would like to load some data in memory (e.g. while doing an API call) then process this data, then dump it to disk on the output dataset, and then repeat the operation - to keep the burden on the memory low.

Is it possible ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2026-02-23T23:52:39.044Z updated=2026-02-23T23:52:39.044Z -->

A quick test with

```
import polars as pl
from transforms.api import (
    LightweightOutput,
    Output,
    lightweight,
    transform,
)

@lightweight(cpu_cores=1, memory_gb=2)
@transform(
    output=Output("/path/to/test_multi_write"),
)
def test_multi_write(
    output: LightweightOutput,
) -> None:
    schema = {"id": pl.Int64, "chunk": pl.Int64, "value": pl.Utf8}

    for chunk_num in range(1, 4):
        df = pl.DataFrame(
            {
                "id": list(range((chunk_num - 1) * 10 + 1, chunk_num * 10 + 1)),
                "chunk": [chunk_num] * 10,
                "value": [f"chunk_{chunk_num}_row_{i}" for i in range(10)],
            },
            schema=schema,
        )
        output.write_table(df)

```

shows than indeed, the output is overwritten on each `write_table`.

However,

```
import polars as pl
from transforms.api import (
    LightweightOutput,
    Output,
    lightweight,
    transform,
)

@lightweight(cpu_cores=1, memory_gb=2)
@transform(
    output=Output("/path/to/test_multi_write_files"),
)
def test_multi_write(
    output: LightweightOutput,
) -> None:
    schema = {"id": pl.Int64, "chunk": pl.Int64, "value": pl.Utf8}

    for chunk_num in range(1, 4):
        df = pl.DataFrame(
            {
                "id": list(range((chunk_num - 1) * 10 + 1, chunk_num * 10 + 1)),
                "chunk": [chunk_num] * 10,
                "value": [f"chunk_{chunk_num}_row_{i}" for i in range(10)],
            },
            schema=schema,
        )
        with output.filesystem().open(f"chunk_{chunk_num}.parquet", "wb") as f:
            df.write_parquet(f)

```

Will indeed write multiple different files that don’t overwrite each other.
