---
title: "Dataset too big to manually upload"
source_url: "https://community.palantir.com/t/1576"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "08b09e60f947096624434848c75df41d1faf7d55ce6dcb19dcd2e752a6a33e67"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 6 regular posts); usernames omitted."
---
# Dataset too big to manually upload

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-18T14:42:33.801Z updated=2024-10-18T14:42:33.801Z -->

I tried uploading a .csv file (22 GB) directly to Foundry through a manual drop and got an error saying that the file is too big.

What is the size limit? How can I upload this dataset to Foundry?

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2024-10-22T08:12:03.049Z updated=2024-10-22T08:12:03.049Z -->

If it’s easier without a python environment, you can also use the `split` command along with `awk` to split a large CSV file into smaller files while retaining the header row. Here’s a one-liner command to do that:

```
awk '(NR == 1) {header = $0; next} {print $0 > ("part_" int((NR-2)/100000) ".csv")} END {for (i = 0; i <= int((NR-2)/100000); i++) {system("sed -i \"1i " header "\" part_" i ".csv")}}' large_file.csv

```

Explanation:

1. `awk '(NR == 1) {header = $0; next}`: This stores the first line (header) in the variable `header` and skips to the next line.

2. `{print $0 > ("part_" int((NR-2)/100000) ".csv")}`: This writes each subsequent line to a new file named `part_X.csv`. The `int((NR-2)/100000)` part ensures that each file gets approximately 100000 lines (tweak this number based on your CSV to get files around 900MB).

3. `END {for (i = 0; i <= int((NR-2)/100000); i++) {system("sed -i \"1i " header "\" part_" i ".csv")}}`: After processing all lines, this loop inserts the header line at the beginning of each split file using `sed`.

Adjust the number `100000` to better fit your specific file size requirements. This number is a rough estimate and might need to be changed depending on the average size of your rows.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-10-24T01:23:18.841Z updated=2024-10-24T01:25:22.752Z -->

If you are already considering splitting the CSV, it may be beneficial to split into parquet files, which generally have better compression, which will save you a ton of time instead of just splitting out to separate CSVs.

First run this command:

```
pip install dask pyarrow

```

We’ll want to use dask to handle the CSV efficiently (if you have less than 22GB of RAM you will most likely run into issues, this will load it in chunks), and you may need to install pyarrow given we’re writing to parquet.

```
import dask.dataframe as dd

def split_csv_to_parquet(input_csv, output_dir, chunk_size):
    # Read large CSV file
    dask_df = dd.read_csv(input_csv, blocksize=chunk_size)
    
    # Save Dask DF to output dir
    dask_df.to_parquet(output_dir, engine='pyarrow', compression='snappy')
    print(f"CSV file has been split and saved to Parquet files in {output_dir}")

if __name__ == "__main__":
    input_csv = 'path/to/your/large_file.csv'  # Path to CSV file
    output_dir = 'path/to/output/dir'    # Where parquet files will be saved
    chunk_size = 100e6  # Size of chunk in MB i.e. 100MB

    split_csv_to_parquet(input_csv, output_dir, chunk_size)

```
