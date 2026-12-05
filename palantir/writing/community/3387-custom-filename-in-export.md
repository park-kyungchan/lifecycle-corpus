---
title: "Custom filename in export"
source_url: "https://community.palantir.com/t/3387"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2dc771fc0328d26d3dcc95c12b04952e5050a5f92423dd1181927fb6a4776da4"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Custom filename in export

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-03T13:59:27.858Z updated=2025-04-03T14:01:11.382Z -->

Is there a way to write a custom filename for a dataset export? We’re pushing CSVs to a data lake but they all have unreadable names like `spark/part-00000-e4f4c451-14af-4ca1-b6ec-6f46badd8b51-c000.csv`

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-04-08T19:08:19.151Z updated=2025-04-08T19:09:40.844Z -->

There’s no way to change the filename in an export-- you need to change the actual names in Foundry. What worked for me was:

1. In my pipeline builder transform, set it to write outputs as CSV. Beneath the hood this may create multiple CSVs, even for a single dataset.

2. Use the transform below to concatenate those CSVs and output to a new dataset, which contains a single CSV with the filename I wanted. Note that the code below applies to multiple datasets, each of which has a different resulting filename.

```
from transforms.api import Input, Output, lightweight, transform

def create_transforms(dataset_to_filename):
    results = []

    for dataset_rid, filename in dataset_to_filename.items():
        def create_transform(dataset_rid, filename):
            @lightweight
            @transform(
                dataset_input=Input(dataset_rid),
                output=Output(f"/path/to/output/dataset"),
            )
            def rename_files(dataset_input, output):
                with output.filesystem().open(filename, "w") as f_out:
                    first_file = True
                    for file in dataset_input.filesystem().ls():
                        with dataset_input.filesystem().open(file.path) as f_in:
                            if first_file:
                                f_out.write(f_in.read())
                                first_file = False
                            else:
                                lines = f_in.readlines()
                                if lines:
                                    f_out.write("".join(lines[1:]))

            return rename_files

        results.append(create_transform(dataset_rid, filename))

    return results

dataset_to_filename = {
    "dataset_rid_1": "file1.csv",
    "dataset_rid_2": "file2.csv",
    "dataset_rid_3": "file3.csv",
    "dataset_rid_4": "file4.csv",
}

TRANSFORMS = create_transforms(dataset_to_filename)

```

@nickornk’s answer is correct to change the filename “in-place” (meaning without a separate transform) but because my datasets were small this was easier.
