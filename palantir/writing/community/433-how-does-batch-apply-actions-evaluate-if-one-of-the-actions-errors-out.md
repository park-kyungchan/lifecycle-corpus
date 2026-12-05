---
title: "How does Batch Apply Actions Evaluate if one of the actions errors out?"
source_url: "https://community.palantir.com/t/433"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6c243644db179509dc3141f666251002f7d47da73878e1cd0edddddf7825043d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How does Batch Apply Actions Evaluate if one of the actions errors out?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-13T18:31:57.727Z updated=2024-06-13T18:31:57.727Z -->

I’m interested in using batch apply actions through OSDK to create objects:

- 

We have some business logic that will throw a UserFacingError if one of the parameters is incorrect, and not create the object:

- 

If 1 of the 20 objects creations throws an error, will all 20 fail?

- 

Will the error response be returned as an array of responses? The [docs](https://www.palantir.com/docs/foundry/api/ontology-resources/actions/batch-apply-action/) just give `{}` as a sample response

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-13T21:06:16.139Z updated=2024-06-13T21:06:16.139Z -->

I was curious about this too, so I tested it out. Short answer: if any of the actions don’t pass validation, the entire request fails with a `Default: Internal` error name. The valid actions in the request were also aborted.

To test, I set a validation rule that will reject the action if `property_a` is set equal to “bad”

## Test1:

Request

```
curl -X POST \
	-H "Content-type: application/json" \
	-H "Authorization: Bearer $TOKEN" \
	"https://{STACK}/api/v1/ontologies/{ontology-id}/actions/{action-id}/applyBatch" \
	-d '{"requests":[{"parameters":{"id": "1","property_a":"test"}},{"parameters":{"id": "2","property_a":"bad"}}]}'

```

Response

```
{"errorCode":"INTERNAL","errorName":"Default:Internal","errorInstanceId":"8c37a7c9-3cdb-4735-8f80-a5a219ce5b63","parameters":{}}

```

## Test2:

Request

```
curl -X POST \
	-H "Content-type: application/json" \
	-H "Authorization: Bearer $TOKEN" \
	"https://{STACK}/api/v1/ontologies/{ontology-id}/actions/{action-id}/applyBatch" \
	-d '{"requests":[{"parameters":{"id": "1","property_a":"test"}},{"parameters":{"id": "2","property_a":"test"}}]}'

```

Response

```
{}

```

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-13T21:17:51.163Z updated=2024-06-13T21:17:51.163Z -->

I see, thanks for testing that! Is there an alternative solution then, other than completing separate API calls for each object?
