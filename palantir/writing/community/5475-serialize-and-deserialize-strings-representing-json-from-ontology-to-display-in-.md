---
title: "Serialize and deserialize strings representing json from Ontology to display in Workshop"
source_url: "https://community.palantir.com/t/5475"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-11-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "18feea54c5cfa06d55049c9f37f838dc4c7960d85560ed1afb11e985104bf9ab"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Serialize and deserialize strings representing json from Ontology to display in Workshop

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-11-18T11:14:34.274Z updated=2025-11-18T11:14:34.274Z -->

I store a key-value, json-like data structure in one property of my Object type in my Ontology.

I want a Workshop application to read one value of this json and display it in a given widget (e.g. markdown widget) for editing.

What is my property is of type string.

How can I extract this value ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-11-18T11:14:37.078Z updated=2025-11-18T11:19:52.855Z -->

Here is an example in Typescript v1

```
import { Function, OntologyEditFunction, Integer } from "@foundry/functions-api";

interface MyCustomType {
  a: string;
  b: Integer;
}

export class MyFunctions {

    @Function()
    public myFunctionReturnStruct(): MyCustomType {
        // TODO: read from the ontology Object you need
        // TODO: Read the string property containing the json
        // TODO: Parse json into datastructure of your choice

         return {"a": "test", "b": 42};
    }

```

You can then in Workshop create a variable of type “struct” which is populated via the function

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/ae0d495cffa77cfcaff6003c7c410c7ad7441a5c_2_690x330.png)image842×403 41.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/ae0d495cffa77cfcaff6003c7c410c7ad7441a5c.png)

You can then create a variable from the struct

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/608f7aa85f152188f9fccebd96c4ef434f6d5bff_2_668x500.png)image977×731 73.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/608f7aa85f152188f9fccebd96c4ef434f6d5bff.png)

You can then re-serialize the other way by passing the different variables as input of a function, that will serialize it in a json-string. You can then use Action to edit an Ontology object with this string.
