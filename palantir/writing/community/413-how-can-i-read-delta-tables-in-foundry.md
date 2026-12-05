---
title: "How can I read delta tables in foundry?"
source_url: "https://community.palantir.com/t/413"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2a9d2c38c14a36d347473e796ea6cb79d746080a32d216db2995b82be603f3b8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I read delta tables in foundry?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-11T13:00:04.502Z updated=2024-06-11T13:00:04.502Z -->

Hey,

I’ve been trying to ingest delta tables from an Azure Data Lake Storage source. This works fine when I use [Virtual Tables](https://www.palantir.com/docs/foundry/data-integration/virtual-tables/#supported-sources). However, Virtual Tables requires that I have a direct connection and I’ve now been asked to ingest from a source that requires the use of a Data Connection Agent.

What is the best way to ingest the data and convert it to a dataset in Foundry?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-11T13:06:30.899Z updated=2024-06-11T13:07:56.130Z -->

Spark has a default reader for delta format that you can use to convert the delta files to a spark dataframe, and subsequently write as a foundry dataset. The basic code for this is:

```
@transform(
    out=Output("/path/to/foundry/dataset"),
    raw=Input("/path/to/raw/delta/files"),
)
def process_delta_table(ctx, raw, out):
    hadoop_path = raw.filesystem().hadoop_path
    df = ctx.spark_session.read.format('delta').load(hadoop_path)
    out.write_dataframe(df)

```

Thus, you can ingest your raw delta tables as .crc/.json.parquet files into foundry using any of the supported source (for example: [ABFS](https://www.palantir.com/docs/foundry/filesystems-and-blob-stores/azure-blob-filesystem/#azure-blob-filesystem-abfs). Once the files land as raw files in Foundry, you can use the snippet above to convert them to a spark dataframe.
