---
title: "How to perform edits via Typescript v2 functions?"
source_url: "https://community.palantir.com/t/4379"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "707119f136dcf921aab3cbdfc07617889376a2927c1234044e7bf4169cf63bad"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to perform edits via Typescript v2 functions?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-03T12:17:41.407Z updated=2025-07-03T12:17:41.407Z -->

I would like to create an OntologyEdits function, to edit the Ontology, with typescript v2 functions (not v1).

What is the syntax to create OntologyEdits functions ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-03T12:30:50.200Z updated=2025-07-03T12:34:17.518Z -->

Hi @user, we are currently working on public documentation for ontology edits with TypeScript V2. In the meantime, the best resource is the `readme.md` file that is provided by default when you create a TypeScript V2 repository. I’ll paste the relevant section below:

You can use the Ontology SDK to produce edits to the Ontology that can be applied by Function-backed Actions.

First, define a new type that declares the object types and link types that can be modified by the function using the `Edits` type from the `@osdk/functions package`. If the function modifies multiple object or link types, you can join multiple `Edits` types with the `|` operator:

```
import { Edits } from "@osdk/functions";

type EmployeeEdit = 
    | Edits.Object<Employee>
    | Edits.Object<LaptopRequest>
    | Edits.Link<Employee, "lead">;

```

Then, define a function that returns an array of the `EmployeeEdit` type, and use `createEditBatch` from `@osdk/functions` to instantiate and fill a batch with edits to apply to the Ontology.

The following example creates a new `LaptopRequest` and assigns `leadEmployee` to be the lead of `newEmployee`. Finally, the full list of edits is returned by the function:

```
// typescript-functions/src/functions/assignEmployee.ts

import { Client } from "@osdk/client";
import { createEditBatch, Edits } from "@osdk/functions";
import { Employee, LaptopRequest } from "@osdk/generated";

type EmployeeEdit = 
    | Edits.Object<Employee>
    | Edits.Object<LaptopRequest>
    | Edits.Link<Employee, "lead">;

function assignEmployee(
    client: Client,
    newEmployee: Osdk.Instance<Employee>,
    leadEmployee: Osdk.Instance<Employee>
): EmployeeEdit[] {
    
    const batch = createEditBatch<EmployeeEdit>(client);

    batch.create(LaptopRequest, {
        id: Date.now().toString(),
        employeeId: newEmployee.$primaryKey
    });
    batch.link(newEmployee, "lead", leadEmployee);
    
    return batch.getEdits();
}

export default assignEmployee;

```

The source code for the `@osdk/functions` package, along with tests and examples can also be helpful. You can find that [here](https://github.com/palantir/osdk-ts/tree/main/packages/functions/src/edits).
