---
title: "Create an embedding for the string property of an Object"
source_url: "https://community.palantir.com/t/2881"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "09350825396f0f2f41fb1cc6466a22f79d6a5cdedd3642aac02d6d8c0dc4e2b2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Create an embedding for the string property of an Object

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-02-13T16:19:59.083Z updated=2025-02-13T16:19:59.083Z -->

I have an object instance with a string property. I want to create an embedding from this property and store it in another property of the same object.

What is the simplest way to achieve this ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-02-13T20:03:54.566Z updated=2025-02-13T20:07:03.742Z -->

Does the relevant string property come from an input dataset or is it created/edited by the user via an Action?

For the former, I think the [Text To Embedding](https://www.palantir.com/docs/foundry/pb-functions-expression/textToEmbeddingsV2) transform in Pipeline Builder is the way to go.

For the latter, you can [generate an embedding dynamically](https://www.palantir.com/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow#create-a-function-to-use-elsewhere-in-workshop-or-aip-logic) for the string using a Typescript Function and either back a Workshop variable that gets passed into the create/edit action form as a parameter  - this would be synchronous - or runs asynchronous via a AIP Logic with an [Execute](https://www.palantir.com/docs/foundry/logic/getting-started#execute-block) block calling the function and an [Apply Action](https://www.palantir.com/docs/foundry/logic/getting-started#apply-action-block) block writing back the results, orchestrated by an [Automation](https://www.palantir.com/docs/foundry/automate/overview/).
