---
title: "Function execution security criteria"
source_url: "https://community.palantir.com/t/716"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "52bf8636ba3faf484e949b6dc6adce503e42d998ca4065e5f7b3f3ffd204baf6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Function execution security criteria

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-15T09:15:52.075Z updated=2024-07-15T09:15:52.075Z -->

I know that for functions that are executed as an action, I can control who can execute it through security and submission criteria. I am wondering what security measures apply to general functions or functions on objects that are not setup as an action. In particular:

1. 

For a pure utility function that does not interact with any ontology/objects (e.g. calculate tomorrow’s date), can anyone execute it? Is there any access requirement, for example the user executing the function needs to have read access to the code repo defining the function or alike?

2. 

For function on objects, does the function execution check if the user executing the function has read access to object instances used in the function?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-15T10:35:21.788Z updated=2024-07-15T10:35:21.788Z -->

Documentation around the permissions required during execution can be found [here](https://www.palantir.com/docs/foundry/functions/permissions/#published-function-execution).

Specifically to your first question (addressing specifically published Functions):

> In order to execute a Function, a user must have **Viewer** role on the repository from which the Function was published.

And to your second question (addressing specifically published Functions again):

> When a Function loads object data, either as a parameter or via an [Object search](https://www.palantir.com/docs/foundry/functions/api-object-sets/), the permissions of the end user running the Function determine which objects are loaded. In the case of object types secured using row-level permissions, this means that different users executing the same Function may receive different results. This behavior is intended—users should only see the objects they have access to, and this behavior enables a single Function to work for users with differing access to individual objects.
