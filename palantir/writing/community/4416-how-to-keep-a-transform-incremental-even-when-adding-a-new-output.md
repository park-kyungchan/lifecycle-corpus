---
title: "How to keep a transform incremental even when adding a new output?"
source_url: "https://community.palantir.com/t/4416"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f2b9bfb4f6f8917e41e2e93c5f61c1e57b601f947a0391473a01b1d7987f5f02"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to keep a transform incremental even when adding a new output?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-08T08:42:14.375Z updated=2025-07-08T08:42:14.375Z -->

I have an incremental pipeline (A → B). Now I want to add a new output to this pipeline (A → B,C).

I don’t want to loose the state of B. I don’t want B to snapshot because the new output will break incrementallity.

How can I add an output without loosing my current incremental state ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-07-08T08:56:28.344Z updated=2025-07-08T08:56:28.344Z -->

It “just works”, as long as this is a brand new dataset.

See [https://www.palantir.com/docs/foundry/transforms-python/incremental-reference#outputs-last-built-by-same-transform](https://www.palantir.com/docs/foundry/transforms-python/incremental-reference#outputs-last-built-by-same-transform)

Let’s do a quick test to validate it !

Let’s generate a dataset that will, each time it builds, add one new row.

```
from pyspark.sql import functions as F
from pyspark.sql import types as T
from transforms.api import transform_df, Input, Output, transform, incremental

# Generation of empty dataframe, that just appends the current timestamp. Virtually you could think of any arbitrary processing
def get_empty_df(ctx):
    schema = T.StructType([T.StructField("key", T.StringType(), True)])
    df = ctx.spark_session.createDataFrame([("dummy_key",)], schema)
    df = df.withColumn('when', F.current_timestamp())
    return df

@incremental()
@transform(
    out=Output("/CHANGE/ME/FOR/PATH/TO/python_generated_data_1")
)
def out_1(ctx, out):
    df = get_empty_df(ctx)

    # build all the time and append the timestamp
    out.set_mode("modify")
    out.write_dataframe(df)

```

Then we write a transform to process incrementally this dataset. This will generate an output dataset, which copy paste its own content in itself + the new rows from the upstream.

```
from typing import Any
from pyspark.sql import DataFrame
import logging
from pyspark.sql import functions as F
from transforms.api import Input, Output, transform, incremental

from myproject.datasets import utils

@incremental()
@transform(
    output_dataset=Output("/CHANGE/ME/FOR/PATH/TO/output_a"),
    source_dataset=Input("/CHANGE/ME/FOR/PATH/TO/python_generated_data_1"),
)
def compute(ctx, source_dataset, output_dataset):
    # Reads what is new
    source_df = source_dataset.dataframe()
    source_df = source_df.withColumn("type", F.lit("new_rows"))
    source_df = source_df.withColumn("when", F.current_timestamp())

    # Reads what is already on the output
    if ctx.is_incremental:
        logging.warning("[MANUAL LOGGING] Running as incremental")

        output_df = output_dataset.dataframe("current")
        output_df = output_df.withColumn("type", F.lit("old_rows"))
        output_df = output_df.withColumn("when", F.current_timestamp())

        final_df: Any = output_df.unionByName(source_df)
    else :
        logging.warning("[MANUAL LOGGING] Running as snapshot")
        final_df: Any = source_df

    # Write the final result on the output
    output_dataset.write_dataframe(final_df)

```

We run multiple time this pipeline, and see that the transform is incremental, as expected:

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/7/7229d96992c7d52692029ba73387b53c8d8572a4.png)image657×375 24.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/7229d96992c7d52692029ba73387b53c8d8572a4.png)

Now, let’s modify our code to add a new output dataset.

We added “require_incremental=True” so that in case we are wrong,

```
from typing import Any
from pyspark.sql import DataFrame
import logging
from pyspark.sql import functions as F
from transforms.api import Input, Output, transform, incremental

from myproject.datasets import utils

@incremental(
    require_incremental=True,
)
@transform(
    output_dataset=Output("/CHANGE/ME/FOR/PATH/TO/output_a"),
    output_b_dataset=Output("/CHANGE/ME/FOR/PATH/TO/output_b_dataset"),
    source_dataset=Input("/CHANGE/ME/FOR/PATH/TO/python_generated_data_1"),
)
def compute(ctx, source_dataset, output_dataset, output_b_dataset):
    # Reads what is new
    source_df = source_dataset.dataframe()
    source_df = source_df.withColumn("type", F.lit("new_rows"))
    source_df = source_df.withColumn("when", F.current_timestamp())

    # Reads what is already on the output
    if ctx.is_incremental:
        logging.warning("[MANUAL LOGGING] Running as incremental")

        output_df = output_dataset.dataframe("current")
        output_df = output_df.withColumn("type", F.lit("old_rows"))
        output_df = output_df.withColumn("when", F.current_timestamp())

        final_df: Any = output_df.unionByName(source_df)
    else :
        logging.warning("[MANUAL LOGGING] Running as snapshot")
        final_df: Any = source_df

    # Write the final result on the output
    output_dataset.write_dataframe(final_df)

    output_b_dataset.write_dataframe(source_df)

```

We now run the pipeline once more, and we see the transform is still incremental and didn’t snapshot.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/74400722ce1f68c9ed748a5094f8b8c48f5478b5_2_690x487.png)image863×610 54.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/74400722ce1f68c9ed748a5094f8b8c48f5478b5.png)

We confirm this in the build details

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/20a0f1a1c4aa661039e0b83ea90a8d7a73e49cdf_2_690x186.png)image1097×297 28.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/20a0f1a1c4aa661039e0b83ea90a8d7a73e49cdf.png)

And we see in the incremental computation checks that even if no previous end-transaction was found for this output dataset, this does not impact the incrementality of the build.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/9/95224245294a808d5ec877e1c9decfef9949be76_2_436x500.png)image686×786 41.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/95224245294a808d5ec877e1c9decfef9949be76.png)
