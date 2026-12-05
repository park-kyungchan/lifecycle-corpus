---
title: "How can I archive data in Transforms?"
source_url: "https://community.palantir.com/t/1382"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a1d6a8a9efabbf42c94681de1d9f3ff007a1d7131beffd14d6fea13dc15aa13f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I archive data in Transforms?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-09-26T13:14:30.831Z updated=2024-09-26T13:15:39.146Z -->

I want to record all the different version of the data I’m processing.

For example, every day I have a dataset that updates with new data. I want to keep all the day’s data, as an historical log/archive of what was the data at a given point in time.

How can I archive data day after each other ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-09-26T13:14:43.454Z updated=2026-02-10T08:42:07.555Z -->

You can use this community post’s code to generate fake data, if you want to test the behavior end-to-end: [https://community.palantir.com/t/how-can-i-mock-incremental-behavior-in-code-repository/1381/2](https://community.palantir.com/t/how-can-i-mock-incremental-behavior-in-code-repository/1381/2)

In a very basic scenario, an identity incremental transform covers this need:

```
from transforms.api import transform_df, Input, Output, incremental
from pyspark.sql import DataFrame

@incremental()
@transform_df(
    Output("/path/to/archive_append"),
    new_students=Input("/path/to/input_dataset"),
)
def archival_transform(new_students: DataFrame) -> DataFrame:
    """
    Just pass through the new records!
    
    The @incremental() decorator does the heavy lifting:
    - It automatically tracks what's already been processed
    - Only gives us NEW records since the last run
    - Appends them to the output dataset
    """
    
    # Just return the new records.
    return new_students

```

Note: A similar behavior can be configured in Pipeline Builder.

Multiple mechanisms can be used to make sure this archive dataset is not “overwritten” by mistake:

- `require_incremental=True`: Makes the build fail if it can’t run incrementally (prevents snapshot from happening)

- `strict_append=True`: Forces the Foundry transaction type to be APPEND and blocks any file overwrites

- `output_dataset.set_mode('modify')`: Sets the write mode to append at the dataset write level

Then you can archive the data, by keep appending the data to a given dataset, like in the below code (if the input always snapshots, you need to put it in the “snapshot_inputs”)

```
from pyspark.sql import functions as F
from transforms.api import transform, Input, Output, incremental

@incremental(snapshot_inputs=["source_dataset"], require_incremental=True)
@transform(
    out=Output("/path/example_archival"),
    source_dataset=Input("/path/example_output"),
)
def compute(source_dataset, out):
    # If I want to copy paste the entire input on each run
    # I need to set the input as a "@incremental(snapshot_inputs=["source_dataset"])"
    # The dataset will then be read entirely on each run
    # Otherwise, only the new data will be read
    new_data = source_dataset.dataframe()

    # Note: We can add a timestamp or additional informaton here
    new_data = new_data.withColumn("archival_ts", F.current_timestamp())

    # We "append" to the output
    out.set_mode("modify")
    out.write_dataframe(new_data)

```

Note: If you hit an error on build `Profiles with invalid permissions: "KUBERNETES_NO_EXECUTORS".` please import the `KUBERNETES_NO_EXECUTORS ` spark profiles in the settings of your code repository

And in lightweight,

```
import polars as pl
from transforms.api import Input, Output, transform, incremental, LightweightInput, LightweightOutput

@incremental(require_incremental=True, strict_append=True)
@transform.using(
    output_dataset=Output('/path/to/archived_data'),
    input_dataset=Input('/path/to/input_stream'),
)
def archive_transform(input_dataset: LightweightInput, output_dataset: LightweightOutput) -> None:
    """
    Archive transform that always appends data from input to output.
    This transform is designed to never snapshot:
    - require_incremental=True ensures the build fails if it tries to snapshot
    - set_mode('modify') forces an APPEND transaction instead of SNAPSHOT/UPDATE
    The output will accumulate all historical records from the input dataset.
    """
    # Read the incremental data (only new rows since last run)
    df = input_dataset.polars(lazy=True)
    
    # Force append mode to ensure we never replace existing data
    output_dataset.set_mode("modify")

    # Write the new data as an append
    output_dataset.write_table(df)

```
