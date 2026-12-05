---
title: "Action to create Many to many link - Not enough permissions?"
source_url: "https://community.palantir.com/t/1263"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "59d3b21251fb0566d525e9485855db896a2f089bf8e955bc965f07befbf25802"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Action to create Many to many link - Not enough permissions?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-09-11T16:18:22.462Z updated=2024-09-11T16:18:40.149Z -->

I created an Object Type (A) in my Foundry instance, and I created a Many to Many link to another Object Type (B).

I created an Action to create a new link between an instance of A and an instance of B. I was able to create the Action.

I created another Action backed by a function, to create a link between both instances.

When trying to save the Function’s backed Action, I got:

```
An error (OntologyMetadata:PermissionDenied) occurred with this request (error id: REDACTED). Please ensure you have edit permissions on the resources listed below in order to save changes to your ontology.
operations: {ri.ontology.main.object-type.REDACTED_OBJECT_TYPE_B =[ontology:edit-object-type-for-action-type]} `

```

Questions:

- What’s the permission story ?

- Do I need to be editor to create many to many link with an Object I don’t have permissions to edit (B) ?

- Are Actions different from Function’s backed Actions ?

- Are there different syntaxes for functions which require edits on objects ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-09-12T12:49:53.416Z updated=2024-09-12T12:49:53.416Z -->

To what I see, to create a Many to Many link between Object Types in Foundry, you need:

- `Ontology viewer` permissions on the object types referenced on both sides of the link type

- `Ontology editor` permissions on the link type itself.

If the link type uses a join table (that’s the case for a N-N link), `Viewer` permissions to the join table datasource are also required.

Function-backed Actions require stricter permissions, including `Ontology Editor` on all object types that the function edits.

The syntax for functions remains the same, but the permissions required to execute them are stricter.
