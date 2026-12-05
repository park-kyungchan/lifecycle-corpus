---
title: "Parsing a BCP file stored in a dataset"
source_url: "https://community.palantir.com/t/628"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d3e2ea997e44806ad5107bd157e2c374c0d1d948f1def1897cb7c738c03533a9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (8 of 9 regular posts); usernames omitted."
---
# Parsing a BCP file stored in a dataset

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-03T21:21:45.640Z updated=2024-07-03T21:21:45.640Z -->

What would be the best way to parse a BCP file from a dataset that contains just the file (no schema)? The file format is pretty much just a CSV with a different delimiter (##~## instead of commas).

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-08T14:34:57.240Z updated=2024-07-08T14:34:57.240Z -->

It seems like the TextDataFrameReader can only handle single character delimiters, because I’m getting `java.lang.IllegalArgumentException: Value for fieldDelimiter must be a single character` when I try to edit the delimiter.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-07-08T18:19:57.646Z updated=2024-07-08T18:19:57.646Z -->

If TextDataFrameReader failed and using Code Repositories is an option, I would lean on reading the file via a Python Transform

- [Reading Files (Python)](https://www.palantir.com/docs/foundry/transforms-python/unstructured-files/#reading-files)

- [Whole example, with distribution (Python)](https://www.palantir.com/docs/foundry/transforms-python/unstructured-files/#distributed-processing)

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-07-08T19:03:09.036Z updated=2024-07-08T19:03:34.576Z -->

Thanks for the tip, I think we’d prefer to use a UDF over Code Repos, however, so if there’s no way to do so in Builder I can look into how to read and parse a file in a UDF.

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-07-09T20:58:49.264Z updated=2024-07-09T20:58:49.264Z -->

> It seems like the TextDataFrameReader can only handle single character delimiters, because I’m getting `java.lang.IllegalArgumentException: Value for fieldDelimiter must be a single character` when I try to edit the delimiter.

The `fieldDelimiter` option must be a single character, but the built-in spark CSV parser `sep` option allows multiple-character delimiters, and it is prioritized over the `fieldDelimiter` option. Therefore, a schema like the following should work.

```
{
  "fieldSchemaList": [],
  "primaryKey": null,
  "dataFrameReaderClass": "com.palantir.foundry.spark.input.TextDataFrameReader",
  "customMetadata": {
    "options": {
      "addRowNumber": "false",
      "sep": "###"
    },
    "textParserParams": {
      "parser": "CSV_PARSER",
      "charsetName": "UTF-8",
      "recordDelimiter": "\n",
      "fieldDelimiter": "#",
      "quoteCharacter": "\"",
      "dateFormat": {},
      "skipLines": 1,
      "jaggedRowBehavior": "THROW_EXCEPTION",
      "parseErrorBehavior": "THROW_EXCEPTION",
      "addFilePath": false,
      "addFilePathInsteadOfUri": false,
      "addByteOffset": false,
      "addImportedAt": false,
      "initialReadTimeout": "1 hour"
    }
  }

```

You can even leave out the `fieldDelimiter` entirely in this case (which is what I actually recommend, since it is confusing when it’s there).

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2024-07-10T14:32:29.417Z updated=2024-07-10T14:32:29.417Z -->

Hmm, when I add that config and save schema, it parses my file into a dataset with 0 rows and 0 columns. It seems like having `"fieldSchemaList": []` in the config prevents it from actually parsing the file, even if the parser is configured correctly. If I take `"fieldSchemaList": []` out of the config then it just autopopulates once I save – it seems to me like there isn’t really any way to have Foundry autogenerate the correct schema.

---

<!-- post 8 group=Palantirians admin=False moderator=False created=2024-07-11T16:43:52.483Z updated=2024-07-11T16:44:26.616Z -->

> Hmm, when I add that config and save schema, it parses my file into a dataset with 0 rows and 0 columns. It seems like having `"fieldSchemaList": []` in the config prevents it from actually parsing the file, even if the parser is configured correctly. If I take `"fieldSchemaList": []` out of the config then it just autopopulates once I save – it seems to me like there isn’t really any way to have Foundry autogenerate the correct schema.

Sorry, `fieldSchemaList` being empty in the example was just because I don’t know what fields are in your dataset. You’ll have to actually specify the fields there - and yes, I don’t believe that at the present time, automatic schema inference will work, so you’ll have to specify the fields manually.

If automatic inference is important, you can use the pattern at [https://www.palantir.com/docs/foundry/building-pipelines/infer-schema/#csv](https://www.palantir.com/docs/foundry/building-pipelines/infer-schema/#csv), explicitly specifying `###` for the `sep` option. You will have to use a code repo, but the code is trivial in this case, so the maintenance burden should not be high.

---

<!-- post 9 group=Palantirians admin=False moderator=False created=2024-07-11T17:18:53.582Z updated=2024-07-11T17:18:53.582Z -->

Ah, got it. Thanks for the help!
