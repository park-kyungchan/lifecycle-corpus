---
title: "Rename files of my output in place in Transforms"
source_url: "https://community.palantir.com/t/1319"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "bca90b9afe5f215acac4e61483ca9184dbdc101ced72b8ec17a8edc00d4a5086"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Rename files of my output in place in Transforms

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-09-19T11:09:35.855Z updated=2024-09-19T11:11:31.741Z -->

I have a transforms that output parquet files.

I would like to rename those parquet files because I will export them via Data Connection Exports.

I don’t want to duplicate my data and the complexity of my pipeline, by creating yet another transforms to only “rename” the files as I want.

How can I save my dataframe to my output dataset, and then rename the parquet files written in place ?

I surely want to do something along the lines of:

```
@transform(
    output_dataset=Output("/PATH/example_output_dataset"),
    input_dataset=Input("/PATH/example_input_dataset"),
)
def compute(input_dataset, output_dataset):
    # Repartition the input dataset and write it on the output
    repartitioned_df = input_dataset.dataframe().repartition(1)
    output_dataset.write_dataframe(repartitioned_df)

    # Rename the files once written
    # Get the filesystems handles
    fs_out = output_dataset.filesystem()
    logging.warning(list(fs_out.ls()))

    # Save the DataFrame as a CSV file
    for curr_file in fs_out.ls():
        # Assuming we have some logic to generate file names, in folders, etc. Hardcoding only one file name here.
        target_file_path = "1.parquet"
        logging.warning(f"curr_file {curr_file}, target_file_path {target_file_path}")

        with fs_out.open(curr_file.path, "rb") as f_in:
            # Rename here ?
            # Move and delete old files ?

```
