---
title: "How can I parse JSONs with various schemas in Code Repositories?"
source_url: "https://community.palantir.com/t/123"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c7e2f85c321c49f7ba24aa79008f9585215de8753a8919fe30d4a1c5bce7b335"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I parse JSONs with various schemas in Code Repositories?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-18T15:08:14.161Z updated=2024-04-18T15:08:14.161Z -->

I have a lot of JSONs uploaded in one dataset, with various schemas.

How can I parse those jsons and perform operations on them without knowing their exact schema at time of implementation ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-04-18T15:25:56.666Z updated=2024-04-18T15:25:56.666Z -->

One solution is to put a generic schema on your dataset that contains the raw JSONs files.

Example schema:

```

{
  "fieldSchemaList": [
    {
      "type": "STRING",
      "name": "row",
      "nullable": null,
      "userDefinedTypeClass": null,
      "customMetadata": {},
      "arraySubtype": null,
      "precision": null,
      "scale": null,
      "mapKeyType": null,
      "mapValueType": null,
      "subSchemas": null
    }
  ],
  "primaryKey": null,
  "dataFrameReaderClass": "com.palantir.foundry.spark.input.DataSourceDataFrameReader",
  "customMetadata": {
    "format": "text",
    "options": {}
  }
}

```

You can then parse a given key in pyspark for example :

```
# Extract specific key (e.g., "key1") from the JSON string without schema
df = df.withColumn("key1", F.get_json_object(F.col("row"), "$.key1"))

```

or

```
# Define schema for the JSON string
schema = StructType([
    StructField("key1", StringType(), True),
    StructField("key2", StringType(), True)
])

# Extract specific key (e.g., "key1") from the JSON string
df = df.withColumn("key1", F.from_json(F.col("row"), schema)["key1"])

```

You can as well parse as many column as you can with a code such as

```
@transform_df(
    Output("/path/example_output"),
    source_df=Input("/path/example_input"),
)
def compute(ctx, source_df):
    # Generate Schema
    schema = ctx.spark_session.read.json(source_df.rdd.map(lambda x: x["row"])).schema 
    # You can use "multiLine=True" if you have one json in each file
  
    # Parse the JSON with the discovered schema
    results = source_df.withColumn("json_parsed", F.from_json("row", schema))

    # Parse out all columns
    results = results.select("row", "json_parsed.*")

    return results

```
