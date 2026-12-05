---
title: "Modify Foundry Schema in Code"
source_url: "https://community.palantir.com/t/1335"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8529879e976c3a60d00956c31bdfb98e245312fe7a6afba6e75a043d2c41d634"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Modify Foundry Schema in Code

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-20T15:01:40.258Z updated=2024-09-20T15:02:09.666Z -->

Heyo ![:wave:](https://emoji.discourse-cdn.com/apple/wave.png?v=12). Question!

Is there a way to modify the JSON Foundry Schema of a dataset from the pyspark code? Specifically looking to change the `primaryKey` field from `null` to

```
"primaryKey": {
    "columns": [
      "id"
    ],
    "resolution": {
      "type": "duplicate",
      "duplicate": {
        "resolutionStrategy": {
          "type": "latestWins",
          "latestWins": {
            "orderingColumn": "ingest_timestamp"
          }
        },
        "deletionColumn": null
      }
    }
  }

```

in the code instead of manually pasting into the schema ui
