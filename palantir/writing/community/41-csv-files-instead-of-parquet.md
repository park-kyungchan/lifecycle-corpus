---
title: "CSV Files instead of parquet?"
source_url: "https://community.palantir.com/t/41"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-03-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0f1b7503d4effff5c385d4bccde0cc14ba12c43d9d43bc501fb6110b51286648"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (7 of 7 regular posts); usernames omitted."
---
# CSV Files instead of parquet?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-03-08T14:15:52.437Z updated=2024-04-22T11:08:25.121Z -->

Is there a way to store my data as CSV files in a Dataset instead of saving them in Parquet format?

For context, I would like to be able to make those CSVs available to another system, which would pull them from [Foundry via the S3 API](https://www.palantir.com/docs/foundry/data-integration/foundry-s3-api/#path-style-url-access) or export them via other means (including local download).

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-03-08T14:20:05.763Z updated=2024-03-08T14:20:05.763Z -->

You can specify the output format in the write_dataframe() method

```
@transform(
  output=Output("path/dataset"),
  my_input=Input("path/dataset")
)
def my_compute_function(output, my_input):
    output.write_dataframe(my_input.dataframe(), output_format="csv")

```

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-22T09:04:26.665Z updated=2024-04-22T09:04:26.665Z -->

Once a schema has been applied to the dataset, you should be able to read these in Pipeline Builder the same way you can in Code Repositories.

To output to csv you can select the output format as shown in the screenshot below.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/4bdf4886aa284efa812b9e93ff45662d078b340e_2_690x285.png)image2842×1174 325 KB](https://canada1.discourse-cdn.com/palantir/original/1X/4bdf4886aa284efa812b9e93ff45662d078b340e.png)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-04-22T10:25:46.015Z updated=2024-04-22T10:25:46.015Z -->

follow up question - How can you make the column headers come through in the resulting CSV?

---

<!-- post 5 group=Palantirians admin=False moderator=True created=2024-04-22T10:45:07.499Z updated=2024-04-22T10:45:07.499Z -->

In Pipeline Builder, when you select **CSV** for the write format configuration, there is a toggle option to include the header row.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/fdc35dad99b4e0da53c64232f5b22f3f1be757f6_2_690x301.png)image1720×752 106 KB](https://canada1.discourse-cdn.com/palantir/original/1X/fdc35dad99b4e0da53c64232f5b22f3f1be757f6.png)

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-04-26T12:08:12.562Z updated=2024-04-26T12:08:12.562Z -->

Is there a way to define the titles of the CSV files?

---

<!-- post 7 group=Palantirians admin=False moderator=True created=2024-08-20T16:31:19.219Z updated=2024-08-20T16:31:26.583Z -->

You can rename the CSV files in a transform, by using something like:

```
@transform(
    out=Output("..."),
    source_df=Input("..."),
)
def compute(source_df, out):
    # Get the filesystems handles
    fs_in = source_df.filesystem()
    fs_out = out.filesystem()
    # List files
    logging.warning(list(fs_in.ls()))

    # Get the current date
    # today_date = datetime.datetime.now().strftime("%Y-%m-%d")
    # Generate the file name with the current date
    # logging.warning(target_file_name)

    # Save the DataFrame as a CSV file
    for curr_file in fs_in.ls():
        # Figure out the date at which the file has been written
        write_ts = curr_file.modified
        logging.warning(curr_file.path)
        logging.warning(curr_file.modified)
        timestamp = write_ts / 1000  # Convert from milliseconds to seconds
        date = datetime.datetime.utcfromtimestamp(timestamp).date()
        logging.warning(date)
        target_file_name = f"my_report_{date}.csv"

        # List output files
        existing_output_files = [
            curr_file.path for curr_file in list(out.filesystem().ls())
        ]
        logging.warning(existing_output_files)

        counter = 0
        while target_file_name in existing_output_files:
            counter += 1
            target_file_name = f"my_report_{date}_{counter}.csv"

        with fs_in.open(curr_file.path, "rb") as f_in:
            with fs_out.open(target_file_name, "wb") as f_out:
                shutil.copyfileobj(f_in, f_out)
                f_out.flush()  # shutil.copyfileobj does not flush

```
