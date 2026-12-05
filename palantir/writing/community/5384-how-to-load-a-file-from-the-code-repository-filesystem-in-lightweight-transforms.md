---
title: "How to load a file from the code repository filesystem in Lightweight transforms?"
source_url: "https://community.palantir.com/t/5384"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-11-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f497b138f23ddc7a2104b2be188ccab772b264e15acc712ebb2d8aa61a79217c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to load a file from the code repository filesystem in Lightweight transforms?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-11-05T09:20:14.980Z updated=2025-11-05T09:20:14.980Z -->

I would like to upload a file to my code repository (a picture, some reference data, etc.) and use it in the lightweight transforms defined by my code repository.

There is a documentation page for Spark based transforms already: https://www.palantir.com/docs/foundry/transforms-python-spark/read-files-repository

How can I do this ?

Note: I also understand this is an anti-pattern, as data - even pictures or content - should be uploaded to datasets/mediasets and then be consumed in the transforms via the standard means (reading from the datasets/mediaset, etc.)

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-11-05T09:20:18.871Z updated=2025-11-05T09:20:28.862Z -->

It is possible. Here is an example, where I uploaded a json file next to my transform file:

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/3/31c542ebd51ddb51839e36bca90c2a1e120cecb3.png)image310×222 10.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/31c542ebd51ddb51839e36bca90c2a1e120cecb3.png)

The crux of the solution is really:

```
# ...
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    json_file_path = os.path.join(script_dir, "example_file.json")

    # Read the JSON file
    with open(json_file_path, "r") as f:
        json_data = json.load(f)
# ...

```

And here is the full code of the transform:

```
# import polars as pl
import json
import os
import polars as pl
from transforms.api import Input, Output, transform, LightweightInput, LightweightOutput

@transform.using(
    output_dataset=Output(
        "/path/to/json_output_dataset"
    ),
)
def compute(output_dataset: LightweightOutput) -> None:
    # Read the local "example_file.json"
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    json_file_path = os.path.join(script_dir, "example_file.json")

    # Read the JSON file
    with open(json_file_path, "r") as f:
        json_data = json.load(f)

    print(f"JSON data loaded: {json_data}")

    # Option 1: Create a DataFrame from the JSON data
    # If JSON is a simple key-value object
    if isinstance(json_data, dict):
        # Convert to a DataFrame with key-value pairs
        df = pl.DataFrame(
            {
                "key": list(json_data.keys()),
                "value": [str(v) for v in json_data.values()],
            }
        )
    else:
        # If JSON is a list or other structure, wrap it
        df = pl.DataFrame({"json_content": [json.dumps(json_data)]})

    # Option 2: You could also combine with input data
    # input_df = input_dataset.polars()
    # # Add JSON data as new columns or metadata
    # combined_df = input_df.with_columns([
    #     pl.lit(json_data.get("key", "")).alias("json_key_value")
    # ])

    # Write the DataFrame to output
    output_dataset.write_table(df)

```

which then drops the content of the json as a table in the output dataset:

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/a/adac6a7462337648af5766fa07e0c6e8799bd365.png)image738×136 5.19 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/adac6a7462337648af5766fa07e0c6e8799bd365.png)
