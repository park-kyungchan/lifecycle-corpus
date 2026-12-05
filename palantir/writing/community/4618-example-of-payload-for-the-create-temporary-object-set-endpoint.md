---
title: "Example of payload for the \"create Temporary object set\" endpoint?"
source_url: "https://community.palantir.com/t/4618"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2abeb1725719549c6a5b3ab7d5e28e3a152add8a63e81c111f2461ea1a3d4472"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Example of payload for the "create Temporary object set" endpoint?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-29T10:00:35.989Z updated=2025-07-29T10:00:35.989Z -->

I want to use the “Create Temporary Object Set” endpoint to perform performant filtering, search-arounds to other object sets, etc.

See https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/ontology-object-sets/create-temporary-object-set

Is there an example of payload I can use to this endpoint to get started ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-07-29T10:26:23.617Z updated=2025-07-29T10:26:37.930Z -->

Note: The below is untested, but this should be fairly close to the syntax that works.

From an object type. For “base”, use “objectType” (not “objectTypeId”).

```
{
  "objectSet": {
    "type": "base",
    "objectType": "myObjectTypeApiName"
  }
}

```

From a static list of object uuid.

```
{
  "objectSet": {
    "type": "static",
    "objects": [
      "ri.phonograph2-objects.main.object.5747a88f-1234-4867-6788-0ec76fa7b0eb"
    ]
  }
}

```

From an existing object set rid.

```
{
  "objectSet": {
    "type": "reference",
    "reference": "ri.object-set.main.temporary-object-set.0cb2066e-1234-4014-5678-33e3a60e56bc"
  }
}

```

From a simple search-around:

```
{
  "objectSet": {
    "type": "searchAround",
    "link": "linkTypeAPI",
    "objectSet": {
      "type": "static",
      "objects": [ 
        // here you need to have you starting objects, and/or use another object set definition 
      ]
    }
  }
}

```

Intersection of object sets

```
{
  "objectSet": {
    "type": "intersect",
    "objectSets": [
      {
        "type": "searchAround",
        "objectSet": {
          "type": "filter",
          "objectSet": {
            "type": "base",
            "objectType": "myObjectTypeApiName"
          },
          "where": {
            "type": "not",
            "value": {
              "type": "isNull",
              "field": "myPropertyApiName",
              "value": true
            }
          }
        },
        "link": "myLinkApiName"
      },
      {
        "type": "searchAround",
        "objectSet": {
          "type": "base",
          "objectType": "myObjectTypeApiName"
        },
        "link": "myOtherLinkApiName"
      }
    ]
  }
}

```

And here is an example with filters.

For “filtered”, the structure is more complex and may require “filter” and “objectSet” subfields.

```
{
  "objectSet": {
    "filter": {
      "objectSet": {
        "base": {
          "objectTypeId": "my-object-type"
        },
        "type": "base"
      },
      "where": {
        "eq": {
          "field": "property_identifier",
          "value": "ABC-123456789"
        },
        "type": "eq"
      }
    },
    "type": "filter"
  }
}

```

If you get errors, double-check the field names and types. The API is strict about the schema.
