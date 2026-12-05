---
title: "How can I execute SQL in Pyspark in Code repository?"
source_url: "https://community.palantir.com/t/1387"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1d35c5287395d3a54ac269ba56e00b1e1bc148ccc39e226ed0cf1376dd2164f6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I execute SQL in Pyspark in Code repository?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-09-27T07:35:23.521Z updated=2024-09-27T07:35:23.521Z -->

I have some existing SQL statements living in Jupyter code notebook and I want to migrate this to Foundry.

I want to use Code Repository to host this code.

I want to use SQL in my pyspark transforms in Code repository. How can I do this ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-09-27T07:39:02.350Z updated=2024-09-27T07:39:02.350Z -->

You need to use create a Temp view of your dataset `createOrReplaceTempView `, fetch the spark context `ctx.spark_session`, and execute SQL statement as a result `.sql(...)`.

Note: You should use `createOrReplaceTempView ` and not  `createTempView` as the Preview will otherwise fails with something along the lines of `[TEMP_TABLE_OR_VIEW_ALREADY_EXISTS] Cannot create the temporary view ... because it already exists`

This is an example code:

```
from pyspark.sql.types import StructField, StructType, StringType
from transforms.api import transform, Input, Output, incremental

SCHEMA = StructType([
    StructField('id', StringType(), True),
    StructField('hair_color', StringType(), True),
    StructField('eye_color', StringType(), True),
    StructField('gender', StringType(), True),
    ])

@incremental()
@transform(
    incremental_input=Input(),
    processed=Output()
)
def process_new_transforms(ctx, incremental_input, processed):
    new_students_df = incremental_input.dataframe()
    new_students_df. createOrReplaceTempView("new_students_df")

    # Apply SQL Transform on Spark dataframe
    sql_query = "SELECT * FROM new_students_df WHERE hair_color=='BLACK'"
    processed_transform = ctx.spark_session.sql(sql_query)

    processed.write_dataframe(
        processed_transform
    )

```

One advantage amongst otherwise: You will benefit from the whole incremental syntax and flexibility, while still being able to use SQL statements.
