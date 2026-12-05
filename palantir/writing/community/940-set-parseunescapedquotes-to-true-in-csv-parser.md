---
title: "Set parseUnescapedQuotes to true in CSV parser"
source_url: "https://community.palantir.com/t/940"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ea3e8cd93dbb26ffa748bde9edd2f098d8117c7b84b9f9488bff2c3ba50ad729"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Set parseUnescapedQuotes to true in CSV parser

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-05T23:40:45.094Z updated=2024-08-05T23:40:45.094Z -->

I’ve got the following error when trying to do a basic identity transform using pipeline builder

```
Unescaped quote character '"' inside quoted value of CSV field. To allow unescaped quotes, set 'parseUnescapedQuotes' to 'true' in the CSV parser settings. Cannot parse CSV input

```

How do I actually set this setting?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-06T10:42:58.156Z updated=2024-08-06T10:42:58.156Z -->

I think you have to fix this on the dataset itself under Details > Schema > and then manually edit the schema to include parseUnescapedQuotes: true in the schema json

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-08-07T07:23:25.409Z updated=2024-08-07T07:23:25.409Z -->

I believe that `parseUnescapedQuotes` is an option of the underlying Univocity library used in `TextDataFrameReader`, but it’s not actually exposed by `TextDataFrameReader` [per the docs](https://www.palantir.com/docs/foundry/dataset-preview/csv-parsing/#textdataframereader-options).

You should be able to define the behavior you want by using [DataSourceDataFrameReader](https://www.palantir.com/docs/foundry/dataset-preview/csv-parsing/#spark-csv-options) instead, which allows you to specify any of the options supported by the Spark CSV reader for the `unescapedQuoteHandling` parameter (see the relevant [Spark CSV docs](https://spark.apache.org/docs/latest/sql-data-sources-csv.html)).
