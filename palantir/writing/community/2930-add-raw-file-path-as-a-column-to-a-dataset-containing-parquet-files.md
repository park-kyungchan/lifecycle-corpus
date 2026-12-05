---
title: "Add raw file path as a column to a dataset containing parquet files"
source_url: "https://community.palantir.com/t/2930"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "20aa35b72ec31fc44ccf582c0452d4108df0401d8d90d980f6a2f4cee85d7f6c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Add raw file path as a column to a dataset containing parquet files

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-18T17:56:56.137Z updated=2025-02-18T17:57:42.712Z -->

I have a dataset where I’m uploading raw parquet files. To extract certain pieces of information, it will be useful to have the file path as a column. I’m able to add this file path column using code like this in a pyspark transformation:

```
@transform(
    input_data=Input("/path/to/dataset/with/parquet/files"),
    output=Output("/path/to/dataset/with/parquet/file/names")
)
def add_filename_column(ctx: TransformContext, input_data: TransformInput, output: TransformOutput):
   
    # Read the Parquet files into a DataFrame
    df = input_data.dataframe()
    
    # Add the input_file_name() as a new column
    df_with_filename = df.withColumn("source_file_path", F.input_file_name())
    
    # Extract just the file name from the full path
    df_with_filename = df_with_filename.withColumn(
        "source_filename", 
        F.regexp_extract(F.col("source_file_path"), r"/([^/]+)$", 1)
    )
    
    # Write the result to the output dataset
    output.write_dataframe(df_with_filename)

```

But is there any way to just have this information automatically added to the raw dataset like we support for datasets containing raw CSV files?

[![Screenshot 2025-02-18 at 12.56.30 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/1f22556e8e170a3b655dc5cf69286cd5974d3218_2_208x500.png)Screenshot 2025-02-18 at 12.56.30 PM606×1450 63.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/1f22556e8e170a3b655dc5cf69286cd5974d3218.png)
