---
title: "Can I auto-apply schema on file based sync?"
source_url: "https://community.palantir.com/t/1868"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "738a1f48f3efe9cd256f081111d680fc26924d860b5934f81e32bdd4e2416c91"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Can I auto-apply schema on file based sync?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-13T16:27:37.267Z updated=2024-11-13T16:27:37.267Z -->

I’m ingesting parquet files into Foundry, and I’d like Foundry to automatically infer schema when these files land in the platform.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-11-14T10:29:13.373Z updated=2024-11-14T10:29:13.373Z -->

When ingesting a Parquet file through a sync in Foundry, schema inference is automated. It’s also possible for CSV files to try to infer a schema from the dataset view.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-14T11:26:14.203Z updated=2024-11-14T11:27:19.989Z -->

Is there a setting I need to toggle on? I’ve ended up with a dataset full of parquet files which should all have the same schema.

```
sourceId: {{SOURCE_RID}}
datasetId: {{DATASET_RID}}
branchName: master
extractName: enrollment
extractConfig:
  sourceAdapter:
    type: file-based-source-adapter
    processors:
      - type: fileChangedSinceLastUpload
        filterCriteria:
          fileProperties:
            - NAME
            - LAST_MODIFIED
            - SIZE
      - type: inLastNFiles
        numFilesToKeep: 10000
        from: START
    subfolder: {{REDACTED}}
  transforms: []
  completionStrategies: []
  outputOptions:
    transactionType: UPDATE
maxAllowedDuration: null
sparkProfiles: []

```

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2024-11-14T17:44:28.021Z updated=2024-11-14T17:44:28.021Z -->

There isn’t in the sync itself - the main options are either to infer the schema as a one time click in the UI if it’s static, and if it’s dynamic writing a transform downstream that parses the files and adjust the schema in a snapshot fashion.
