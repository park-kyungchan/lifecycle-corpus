---
title: "Using the Action Apply api but can't get VALID object references"
source_url: "https://community.palantir.com/t/3169"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e214a2b7c43b44fe3f8e64336ad67b167969770cafdd3d0a1654408955c74793"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Using the Action Apply api but can't get VALID object references

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-14T20:17:35.113Z updated=2025-03-14T20:18:21.269Z -->

I’m trying to call the [Action Apply endpoint](https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/actions/apply-action/) from a webhook (or curl) and getting INVALID for some of my parameters. For example, when I pass the primary key of an object reference parameter just as a string:

I pass in: “createdBy”: “123456”

I get:

```
"createdBy": {
        "result": "VALID",
          "evaluatedConstraints": [
            {
              "type": "objectQueryResult"
            }
          ],
        "required": true
 }

```

Here is the action in OMA.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/c931658025d652efeb70e57ebcb2f64f82d9fde4_2_408x375.png)image1646×1512 186 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/c931658025d652efeb70e57ebcb2f64f82d9fde4.png)

So that works fine. Above is getting the Employee object and I assume searching by that primary key I provided. But for some other objects, I get invalid and I’m not sure why. Example:

I pass: “issueType”: “770d9c5e-f346-47cb-bb8b-4e07668361f2”

I get back:

```
"issueType": {
        "result": "INVALID",
        "evaluatedConstraints": [
          {
            "type": "objectQueryResult"
          }
        ],
        "required": true
      }

```

I’m not sure how to solve this. I tried using the Function syntax, like:

```
 "issueType": {
            "typeId": "ikqkt5nk.eolas-issue-type",
            "primaryKey": {
                "issueTypeId": "770d9c5e-f346-47cb-bb8b-4e07668361f2"
            }
        }

```

But that didn’t work either.

[![Screenshot 2025-03-14 at 4.13.12 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/703fda68510b2adeacc082cd3f7aaf11e6d4fb37_2_512x375.png)Screenshot 2025-03-14 at 4.13.12 PM1632×1194 58.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/703fda68510b2adeacc082cd3f7aaf11e6d4fb37.png)

My guess, is that since the constraints include a search around, Foundry can’t search by the primary key alone. Maybe this is a bug? Or there is some other syntax I can try?
