---
title: "ColumnTypesNotSupported when using readTable"
source_url: "https://community.palantir.com/t/1200"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f0e86d22d5d4525ddafe3029f34cfafb60971340b11f8a6a4f45e8e5890dce3e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# ColumnTypesNotSupported when using readTable

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-03T10:25:36.413Z updated=2024-09-03T10:25:36.413Z -->

I’m running into `ColumnTypesNotSupported` when trying to call [readTable](https://www.palantir.com/docs/foundry/api/datasets-resources/datasets/read-table/) (format=CSV) on datasets that have Array columns.

How can i read a table that has these data types? And how can i get a CSV out of it?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-03T10:27:53.288Z updated=2024-09-03T10:27:53.288Z -->

To read this datatype you will have to use the arrow format by calling readTable with `?format=ARROW` (as mentioned in the docs).

The arrow format can handle this data type. You can then convert the arrow file into a csv using python, here is an example of code that calls the endpoint, fetcehs an arrow file and turns it into a CSV:

```
import os
import requests
import pyarrow as pa
import pyarrow.csv as csv

def download_arrow_and_save_as_csv(token, hostname, dataset_rid, output_file):
    # Define the endpoint URL
    url = f"https://{hostname}/api/v1/datasets/{dataset_rid}/readTable?format=ARROW"

    # Set up the headers with the authorization token
    headers = {
        "Authorization": f"Bearer {token}"
    }

    # Make the request
    response = requests.get(url, headers=headers)

    # Ensure the response is successful
    if response.status_code != 200:
        raise Exception(f"Failed to download the Arrow stream: {response.status_code} - {response.text}")

    # Load the Arrow stream into a table
    table = pa.ipc.open_stream(response.content).read_all()

    # Save the table as a CSV file
    csv.write_csv(table, output_file)

# Usage:
token = os.environ["TOKEN"]
hostname = os.environ["HOSTNAME"]
dataset_rid = "your_dataset_rid"
output_file = "output.csv"

download_arrow_and_save_as_csv(token, hostname, dataset_rid, output_file)

```
