---
title: "How can I mock incremental behavior in Code Repository?"
source_url: "https://community.palantir.com/t/1381"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "785202fe7e02bcb754f5252d28ba08b714ffd96ee0a362d487edf15377849fe1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I mock incremental behavior in Code Repository?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-09-26T13:03:49.025Z updated=2024-09-26T13:03:49.025Z -->

I want to test incremental behavior in Foundry for testing and learning purposes. How can I mock the behavior of an incremental transforms generating data on each run ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-09-26T13:05:08.060Z updated=2024-09-26T13:05:08.060Z -->

Here’s a good snippet to mock an incremental behavior:

Building this transform will keep “appending” fake data, which let you test schedules, downstream transforms, etc.

```
# from pyspark.sql import functions as F
from transforms.api import transform, Input, Output, configure, incremental
from pyspark.sql import Row
from pyspark.sql import functions as F
from pyspark.sql import types as T
import logging
import time
import json
log = logging.getLogger(__name__)

@incremental(semantic_version=1)
@configure(profile=["KUBERNETES_NO_EXECUTORS"])
@transform(
    out=Output("<rid>"),
)
def compute(ctx, out):
    # HERE TODO : API Calls, custom processing, generate a dataframe and save it or save files directly to the output dataset
    out.write_dataframe(get_dataframe(ctx))

def get_dataframe(ctx):
    # Define the schema of the dataframe
    schema = T.StructType([
        T.StructField("name", T.StringType(), True),
        T.StructField("age", T.IntegerType(), True),
        T.StructField("city", T.StringType(), True)
    ])

    # Create a list of rows
    data = [("Alice", 25, "New York"),
            ("Bob", 30, "San Francisco"),
            ("Charlie", 35, "London")]

    # Create a PySpark dataframe
    df = ctx.spark_session.createDataFrame(data, schema=schema)

    return df

```
