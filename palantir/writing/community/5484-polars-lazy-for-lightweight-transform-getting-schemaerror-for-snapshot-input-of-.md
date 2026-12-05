---
title: "Polars Lazy for lightweight transform getting SchemaError for snapshot input of incrementally updated dataset that received a new column"
source_url: "https://community.palantir.com/t/5484"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-11-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3dd7a13700ea34299714f0eb9d894d4e74ac6e0621a4243e984a0b21404956c2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Polars Lazy for lightweight transform getting SchemaError for snapshot input of incrementally updated dataset that received a new column

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-11-19T13:48:29.669Z updated=2025-11-19T13:48:29.669Z -->

I have an incremental transform that we recently added a new column. There is an incremental lightweight transform that consumes it as a snapshot input and using polars reading it in lazy mode. Until we added the new column it worked fine but then it started to break with the error:

```
polars.exceptions.SchemaError: extra column in file outside of expected schema: {col name}, hint: specify this column in the schema, or pass extra_columns='ignore' in scan options.

```

extra_columns is not exposed in the api so I am not sure how to fix it.

We cannot reprocess things and run it as a snapshot

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-12-04T07:25:02.275Z updated=2025-12-04T07:25:02.275Z -->

Hey, we managed to solve it by adding the following code:

`import polars as pl`

`from functools import wraps`

`_original_scan_parquet = pl.scan_parquet`

`@wraps(_original_scan_parquet)`

`def _patched_scan_parquet(*args, **kwargs):`

`    # Set default for extra_columns if not explicitly provided`

`    if "extra_columns" not in kwargs:`

`        kwargs["extra_columns"] = "ignore"`

`        kwargs["missing_columns"] = "insert"`

`    return _original_scan_parquet(*args, **kwargs)`

`pl.scan_parquet = _patched_scan_parquet`
