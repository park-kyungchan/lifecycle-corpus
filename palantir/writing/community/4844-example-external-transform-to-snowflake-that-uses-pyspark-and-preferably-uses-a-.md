---
title: "Example external transform to snowflake that uses PySpark and preferably uses a private key for authentication? I got it to work in pandas"
source_url: "https://community.palantir.com/t/4844"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1c4ca1d6f1cb3d0ee7e48a8d151de6412f7a9b3bcb10e42355c985383e7bba22"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (8 of 13 regular posts); usernames omitted."
---
# Example external transform to snowflake that uses PySpark and preferably uses a private key for authentication? I got it to work in pandas

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-22T02:04:21.582Z updated=2025-08-22T02:06:00.967Z -->

I’m having some trouble getting the connection to work in PySpark but I was successful using Pandas:

```
import pandas as pd

from transforms.external.systems import ResolvedSource

from transforms.api import transform, Output, lightweight

import snowflake.connector

from transforms.external.systems import external_systems, Source

import base64

@lightweightlightweight(memo@external_systemsy_gb=64)

@external_systems(

source=Source("source")

)

@transform(

tables=Output("output"),

)

def compute(tables, source: ResolvedSource) → pd.DataFrame:

private_key_raw = source.get_secret("secret")

if private_key_raw.startswith(“-----BEGIN PRIVATE KEY-----”):

    private_key_pem = private_key_raw.encode("utf-8")

    private_key_stripped = "".join(

        \[line.strip() for line in private_key_pem.decode("utf-8").splitlines() if "BEGIN" not in line and "END" not in line\]

    )

    private_key = base64.b64decode(private_key_stripped)  # Decode base64 to get DER format

else:

    private_key = private_key_raw.encode("utf-8")

# Establish database connection

conn = snowflake.connector.connect(

    user="user”

    private_key=private_key,

    account="",

    warehouse="",

    database="",

    role="",

)

try:

    cursor = conn.cursor()

    query = """

        SELECT \*

        FROM Table

        WHERE "type" = 'type'

     

    """

    cursor.execute(query)

    results = cursor.fetchall()

    column_names = \[col\[0\] for col in cursor.description\]

    query_df = pd.DataFrame(results, columns=column_names)

# Write the DataFrame to the output table

    tables.write_pandas(query_df)

finally:

# Close cursor and connection

    cursor.close()

    conn.close()

```

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-08-22T09:08:25.086Z updated=2025-08-22T09:08:25.086Z -->

It would be helpful to see what kind of errors you are getting when trying to run this in PySpark - it would give a starting point for investigation of what’s going on here ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=14)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-08-22T13:25:53.435Z updated=2025-08-22T13:25:53.435Z -->

It cannot come close to handling the scale I need unfortunately, it seems my only option is to make a transform generator of external transforms to break it up into many parts. For example the sync current fails with 1/200th of the data but succeeds with 1/300th and I don’t want to manually make 300 syncs.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-08-22T13:40:05.103Z updated=2025-08-22T13:40:05.103Z -->

All the errors have been around the private key being in the wrong format, I’m passing it the same way I passed it in the Pandas version

```
  if private_key_raw.startswith("-----BEGIN PRIVATE KEY-----"):
        private_key_pem = private_key_raw.encode("utf-8")
        private_key_stripped = "".join(
            [line.strip() for line in private_key_pem.decode("utf-8").splitlines() if "BEGIN" not in line and "END" not in line]
        )
        private_key = base64.b64decode(private_key_stripped)  # Decode base64 for DER format

```

The error is

The `Py4JJavaError` suggests that the Spark connector failed when executing the `.load()` operation, likely due to incorrect Snowflake connection options or misconfiguration. Specifically, the private key used for `pem_private_key` might not be properly parsed or encoded for Snowflake’s authentication method.

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2025-08-22T14:52:29.010Z updated=2025-08-22T14:52:29.010Z -->

I tried virtual syncs and was consistently getting timeouts with very small portions of the data, can you explain the other suggestion a bit more, I’m not sure I understand what you are suggesting

---

<!-- post 9 group=Palantirians admin=False moderator=False created=2025-08-22T18:37:14.666Z updated=2025-08-22T18:37:14.666Z -->

Yes those are all present in the egress policy

---

<!-- post 11 group=Palantirians admin=False moderator=False created=2025-08-22T21:17:14.719Z updated=2025-08-25T07:04:47.149Z -->

```
net.snowflake.client.jdbc.SnowflakeSQLLoggedException: JDBC driver internal error: Max retry reached for the download of chunk#0 (Total chunks: 4) retry: 7, error: net.snowflake.client.jdbc.SnowflakeSQLException: JDBC driver encountered communication error. Message: Exception encountered for HTTP request: REDACTED.blob.core.REDACTED.net. at net.snowflake.client.jdbc.RestRequest.executeWithRetries(RestRequest.java:743) at net.snowflake.client.jdbc.RestRequest.executeWithRetries(RestRequest.java:568) at net.snowflake.client.jdbc.DefaultResultStreamProvider.getResultChunk(DefaultResultStreamProvider.java:135) at net.snowflake.client.jdbc.DefaultResultStreamProvider.getInputStream(DefaultResultStreamProvider.java:48) at net.snowflake.client.jdbc.SnowflakeChunkDownloader$2.call(SnowflakeChunkDownloader.java:1021) at net.snowflake.client.jdbc.SnowflakeChunkDownloader$2.call(SnowflakeChunkDownloader.java:935) at java.base/java.util.concurrent.FutureTask.run(FutureTask.java:317) at java.base/java.util.concurrent.ThreadPoolExecutor.runWorker(ThreadPoolExecutor.java:1144) at java.base/java.util.concurrent.ThreadPoolExecutor$Worker.run(ThreadPoolExecutor.java:642) at java.base/java.lang.Thread.run(Thread.java:1583) Caused by: java.net.UnknownHostException: REDACTED.blob.core.REDACTED.net at java.base/java.net.InetAddress$CachedLookup.get(InetAddress.java:988) at java.base/java.net.InetAddress.getAllByName0(InetAddress.java:1818) at java.base/java.net.InetAddress.getAllByName(InetAddress.java:1688) at n..

```

will fail regardless of spark profile, I don’t know warehouse size, table size might 30 TBs

---

<!-- post 13 group=Palantirians admin=False moderator=False created=2025-08-22T23:04:17.282Z updated=2025-08-22T23:04:17.282Z -->

I do not control the warehouse, it belongs to our customer so I don’t think I can just get it raised
