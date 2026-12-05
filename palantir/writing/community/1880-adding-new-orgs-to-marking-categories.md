---
title: "Adding new orgs to Marking Categories"
source_url: "https://community.palantir.com/t/1880"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "16ab3f04a72e6cd1f8afcdd4411230c9408eba10ab75ac98d8fad2b0fc516990"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Adding new orgs to Marking Categories

---

<!-- post 1 group=Palantirians admin=True moderator=False created=2024-11-14T18:10:40.543Z updated=2024-11-14T18:10:40.543Z -->

Hi!

I understand that I am able to create Marking Categories with multiple Orgs through an API call:

```
curl 'https://STACK_URL/multipass/api/authz/markings/categories/v2' \
  -H 'authorization: Bearer TOKEN' \
  -H 'content-type: application/json' \
  --data-raw '{"categoryType":"CONJUNCTIVE","description":"","displayName":"super-test-marking-category-multi-org","permissionRequest":{"isPublic":true,"organizationRids":["ORG_RID_1","ORG_RID_2"],"permissions":{"ADMINISTER":["YOUR USER ID"],"VIEW":["YOUR USER ID"]}}}'

```

(This is a private API, but I think it’s coming to public APIs at some point).

Is there a way to add more orgs to a Marking Category in a similar fashion? For this usecase we’re going to keep creating new Orgs for new customers and we want to give them access to certain markings.

---

<!-- post 2 group=Palantirians admin=True moderator=False created=2024-11-14T18:25:50.834Z updated=2024-11-14T18:25:50.834Z -->

Good news,

There is a private API endpoint to modify the Marking Category as well.

The Curl version looks like:

```
curl 'https://STACK_URL/multipass/api/authz/markings/categories/CATEGORY_ID' \
  -X 'PUT' \
  -H 'authorization: Bearer TOKEN' \
  -H 'content-type: application/json' \
  --data-raw '{"organizationRidsToAdd":[],"organizationRidsToRemove":[],"permissionsToAdd":{},"permissionsToRemove":{}}'

```

Use your OrgRIDs in the `organizationsRidsToAdd` or `organizationRidsToRemove` fields.

You can find the `CATEGORY_ID` in the network tab when loading or modifying the category from the UI.
