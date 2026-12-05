---
title: "Strategy for Ingesting and Unifying thousands of Excel Files with Varied Schemas"
source_url: "https://community.palantir.com/t/42"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-03-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e4257da283af3a6d6978d1e668bc4199d2682430ac9da4a0906bd4afb40cec53"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Strategy for Ingesting and Unifying thousands of Excel Files with Varied Schemas

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-03-08T14:27:18.360Z updated=2024-03-08T15:11:15.561Z -->

We are currently facing a challenge with processing and integrating a large volume of Excel files, each exhibiting a unique schema and representing a pivoted format of the underlying data. The goal is to ingest, infer schemas, clean, melt (unpivot), and ultimately perform a UNION operation on all files.

For a singular dataset, our approach typically involves:

1. Extracting data from the file.

2. Ingesting the data into a dataset with an identical name to the original file.

3. Assigning a STRING data type to all columns to ensure schema compatibility.

4. Executing transformations to correct data types and column names.

5. Unpivoting the dataset.

Could you provide guidance or best practices on scaling this process to handle numerous distinct files, each requiring individual ingestion and schema inference, before combining them into a unified dataset?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-03-08T15:10:59.697Z updated=2024-03-08T15:10:59.697Z -->

The process of ingesting and processing a large volume of distinct files should be already streamlined.

**1. File Ingestion:**

Ingest all the files in one dataset (not the main topic here)

**2. Schema Inference:**

We opted for direct raw file access and manually setting the columns types to STRING.

```
from transforms.api import Pipeline, transform, Input, Output
from myproject import datasets
from pyspark.sql import Row
from openpyxl import load_workbook
import tempfile
import shutil
import re
import logging

log = logging.getLogger(__name__)
my_pipeline = Pipeline()

    @transform(
        the_output=Output(output_path),
        the_input=Input(input_path),
    )
    def my_compute_function(the_input, the_output):
        def process_file(file_status):
            with tempfile.NamedTemporaryFile() as tmp:
                with the_input.filesystem().open(file_status.path, 'rb') as f:
                    shutil.copyfileobj(f, tmp)
                    tmp.flush()  # shutil.copyfileobj does not flush

                with open(tmp.name) as t:
                    log.info("Processing:" + str(file_status.path))
                    ws = load_workbook(t)['Sheet1']

                    # Workbook rows are indexed at 1
                    column_list = [cell.value for cell in ws[1] 
                    column_list = [re.sub(r'[ ,;{}()\n\t=]', '_', x) for x in column_list]
                    log.info("Column list : {0}".format(column_list))

                    MyRow = Row(*column_list)

                    # Fix string encoding issues
                    for row_values in [[cell.value.encode("utf-8", "replace") if cell.data_type == 's' else str(cell.value) for cell in row] for row in ws.rows][2:]:
                        yield MyRow(*row_values) 

        files_df = the_input.filesystem().files('**/*.xlsx') 

        processed_df = files_df.rdd.flatMap(process_file).toDF()

        the_output.write_dataframe(processed_df)

    return my_compute_function

```

Further cleaning and parsing can happen downstream
