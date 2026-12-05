---
title: "Protobuf parsing in spark transform"
source_url: "https://community.palantir.com/t/4163"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e9111bfd11b8d0c2f05ac719c04a892c3e95c879e7ee29c4b42b269ac910dcd3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Protobuf parsing in spark transform

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-09T18:39:04.950Z updated=2025-06-09T18:39:04.950Z -->

Has anyone used spark’s [from_protobuf](https://spark.apache.org/docs/3.5.0/api/python/reference/pyspark.sql/api/pyspark.sql.protobuf.functions.from_protobuf.html) in the past? Curious to see how one could efficiently parse a dataset with protobuf files

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-06-09T20:33:49.540Z updated=2025-06-09T20:33:49.540Z -->

Figured it out:

To parse protobuf files with Spark, follow these steps:

### 1. Add the dependency

Add this to `transforms-python/build.gradle` (note: NOT the root `build.gradle`). You might have to toggle “show hidden files” to see the `transforms-python/build.gradle`:

```
dependencies {
    condaJars "org.apache.spark:spark-protobuf_2.12:3.5.5"
}

```

### 2. Generate the descriptor file

Generate the `.desc` file using `protoc` (can run this in Vscode in foundry directly if you have `protobuf` conda/pip installed):

```
protoc -o protoschema.desc your_schema.proto

```

### 3. Import the descriptor in your code

```
from pkg_resources import resource_stream
stream = resource_stream(__name__, "protoschema.desc")
protobuf_descriptor_binary: bytes = stream.read()

```

### 4. Deserialize protobuf data

If your protobuf data is already in a dataframe column named `binary`:

```
from pyspark.sql.protobuf import functions as PBF
import pyspark.sql.functions as F

output_df = df.withColumn(
    "deser", 
    PBF.from_protobuf(
        F.col("binary"),
        "NameOfMessageObject",
        binaryDescriptorSet=protobuf_descriptor_binary
    )
)

```

### 5. If working with protobuf files instead of columns

```
import pyspark.sql.types as T
import pyspark.sql.functions as F

fs = pb_files_input.filesystem()

@F.udf(T.BinaryType())
def read_pb_file(file_path: str) -> bytes:
    with fs.open(file_path, "rb") as f:
        return f.read()

df = fs.files().select(read_pb_file(F.col("path")).alias("binary"))

```
