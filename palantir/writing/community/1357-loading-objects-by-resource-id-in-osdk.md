---
title: "Loading objects by resource ID in OSDK"
source_url: "https://community.palantir.com/t/1357"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8468a95b17514f9a6506c6dce6a589247dd4f94e932d0a0b3a58a388dc83123d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Loading objects by resource ID in OSDK

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-24T12:49:41.537Z updated=2024-09-24T12:49:41.537Z -->

Hello,

We are building an OSDK app using the TypeScript SDK, and are working with an API that returns object rids like `ri.phonograph2-objects.main.object.48971f8a-fdff-4157-9cf4-aa3e98163be4`.

We can’t find a way in the OSDK API nor in the general [Foundry API](https://www.palantir.com/docs/foundry/api/ontologies-v2-resources/ontology-objects/search-objects/) to fetch objects by their rid. How can we fetch properties for our objects by their rids?

Something like this doesn’t work:

```
curl -X POST \
        -H "Content-type: application/json" \
        -H "Authorization: Bearer $TOKEN" \
        "https://$HOST/api/v2/ontologies/palantir/objects/person/search" \
        -d '{"where":{"type":"eq","field":"__rid","value":"ri.phonograph2-objects.main.object.48971f8a-fdff-4157-9cf4-aa3e98163be4"}}'
{"errorCode":"NOT_FOUND","errorName":"PropertiesNotFound","errorInstanceId":"ff60750c-8b34-42b4-b19f-b0982befa4fb","parameters":{"objectType":"person","properties":["__rid"]}}

```

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-24T14:19:00.263Z updated=2024-09-24T14:19:00.263Z -->

Have you tried using Dev console and the TypeScript package we generate? this might help you both get the objects and properties as well keep a type safe code?

As for your question, Are you sure you have permission to the object and data? you might get not found due to permission issues,

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-09-25T07:50:22.983Z updated=2024-09-25T07:50:22.983Z -->

The [Load Object Set](https://www.palantir.com/docs/foundry/api/ontologies-v2-resources/ontology-object-sets/load-object-set/) API call can be used to load objects by their rid. Example:

```
curl "https://$HOST/api/v2/ontologies/palantir/objectSets/loadObjects" \
    -H "Authorization: Bearer $TOKEN" \
    --json '{"objectSet":{"type":"static","objects":["ri.phonograph2-objects.main.object.48971f8a-fdff-4157-9cf4-aa3e98163be4"]}}'

```

This is not currently possible to do directly using the TypeScript SDK.
