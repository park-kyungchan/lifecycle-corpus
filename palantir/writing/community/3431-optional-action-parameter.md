---
title: "Optional Action Parameter"
source_url: "https://community.palantir.com/t/3431"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2cee7293ff2c538e330f715bd7e7245ff98a5a9180e43f480dee70a75bbecc5b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Optional Action Parameter

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-07T18:10:33.370Z updated=2025-04-07T19:19:58.632Z -->

Hi,

I have a function backed action with an optional parameter for an object reference. OMA labels the parameter as optional. When I submit the action without providing the parameter, I get an error `FunctionExecutionHasInvalidInputs`

How am I supposed to configure the function, action, and form?

Is there a way to default the action to have a undefined value for the parameter?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-07T18:59:37.066Z updated=2025-04-07T18:59:37.066Z -->

In this case the issue was that while the function parameter had undefined as a type it did not explicitly mark the parameter as optional. The parameter must be defined as optional using the ?. Example; `materialParameter?: Material` is required for the action to execute properly. `materialParameter: Material | undefined` is insufficient.

OMA picked up that `materialParameter: Material | undefined` was an optional parameter but the action failed on submission. OMA should not indicate that the parameter is optional if actions will not allow the action to be submitted without a parameter value.
