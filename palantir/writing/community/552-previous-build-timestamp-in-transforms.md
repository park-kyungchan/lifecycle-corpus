---
title: "Previous build timestamp in transforms"
source_url: "https://community.palantir.com/t/552"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "66789641e56f43c623bc0f0dcac103f7b6f3ed45e05671dd233c55a83a7c5a1e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Previous build timestamp in transforms

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-27T20:30:38.626Z updated=2024-06-27T20:32:23.316Z -->

I have a workflow where I need to get rows from the input that were only added after the last build. Input is a snapshot (non-negotiable) so incremental doesn’t help.

Currently, I am making this work by having a column in the output dataset that stores the last build timestamp and at the start of every build, I am getting the max of the last build timestamp column and then filtering the input data based on the max value.

Is there a better way to achieve this? Would it be possible to include the last build timestamp as part of the `TransformOutput` or `IncrementalTransformOutput` object as a metadata?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-17T15:55:12.294Z updated=2024-07-17T15:57:33.276Z -->

You could create an incremental output from the snapshot input.

In incremental builds you can reference the previous build.

This of course would have the disadvantage that you would have to store the input dataset essentially twice.

It would look something like this:

```
@incremental(snapshot_inputs=["source_df"])
@transform(
    output=Output("output_path"),
    new_rows=Output("new_rows_path"),
    source_df=Input("input_path")
):
    source_df = source_df.dataframe()
    previous_df = output.dataframe("previous", source_df_schema)
    new_rows_df = source_df.join(previous_df, "anti")

    output.set_mode("replace")
    output.write_dataframe(source_df)

    new_rows.set_mode("replace")
    new_rows.write_dataframe(new_rows_df)
    

```
