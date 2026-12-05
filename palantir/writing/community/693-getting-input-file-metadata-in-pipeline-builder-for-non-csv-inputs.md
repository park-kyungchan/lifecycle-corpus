---
title: "Getting Input File Metadata in Pipeline Builder for non-CSV Inputs"
source_url: "https://community.palantir.com/t/693"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "302057f640d0d5d56fbf134fe652385b5ae71addf2172327d36adde5afd0ebc7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 7 regular posts); usernames omitted."
---
# Getting Input File Metadata in Pipeline Builder for non-CSV Inputs

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-11T02:42:31.008Z updated=2024-07-11T02:42:31.008Z -->

Context: As explained at [https://www.palantir.com/docs/foundry/data-integration/csv-parsing/#textdataframereader-options](https://www.palantir.com/docs/foundry/data-integration/csv-parsing/#textdataframereader-options), for CSV datasets, it is possible to get input file metadata such as file path and imported timestamp via schema options. Additionally, in a Code Repository, it is possible to use the combination of [pyspark.sql.functions.input_file_name()](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.input_file_name.html) and a join with the dataframe returned from the `files()` method of a [Filesystem](https://www.palantir.com/docs/foundry/transforms-python/transforms-python-api-classes/#filesystem) object to retrieve this information for an input dataset of any file type.

Question: Is there any way to get file metadata such as file name and imported timestamp for a *parquet* input dataset in Pipeline Builder, or is it necessary to use the abovementioned Code Repository-based method?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-16T15:41:09.117Z updated=2024-07-16T15:46:22.337Z -->

Hey @user in Pipeline Builder we actually just added the functionality to get the file path (should see it on your environment in a few days) and we’re currently working on adding in the timestamp

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-12-08T19:30:46.726Z updated=2025-12-08T19:31:08.465Z -->

It’s called “**Extract file metadata from dataset as rows”**

[![Screenshot 2025-12-08 at 2.31.00 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/6583c5348da9bfffcf255c2c8a0be51f8c13d855_2_690x222.png)Screenshot 2025-12-08 at 2.31.00 PM1072×346 27.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6583c5348da9bfffcf255c2c8a0be51f8c13d855.png)

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2025-12-08T23:00:29.641Z updated=2025-12-08T23:00:29.641Z -->

**Extract file metadata from dataset as rows** should also be supported for CSV files. If you aren’t able to see it (make sure your input is still the list raw csv files) then let us know and we can help debug[![Screenshot 2025-12-08 at 5.58.23 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/c323576dd9328798fd0bc318db810c23c977d104_2_690x227.png)Screenshot 2025-12-08 at 5.58.23 PM1021×336 26.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/c323576dd9328798fd0bc318db810c23c977d104.png)
