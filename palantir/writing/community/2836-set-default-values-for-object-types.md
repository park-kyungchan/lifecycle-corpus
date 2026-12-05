---
title: "Set default values for object types"
source_url: "https://community.palantir.com/t/2836"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b85d7561e67d2c85ccb86ed9b26ca12298958ae4246b0ad2871aaff874785ab5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Set default values for object types

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-10T11:28:39.505Z updated=2025-02-10T11:28:39.505Z -->

Hello,

In our TypeScript code for Functions on Objects, we’re writing a lot of `object.property ?? 0` code, where we handle the case of property being undefined to “force it” to a specific default value.

Is there a way how we can set this default property in the ontology? So that we ensure that it’s never undefined and simplifies our code by just using `object.property`?

Thank you,

Lukas

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-10T11:35:08.928Z updated=2025-02-10T11:35:08.928Z -->

You can set the property as `Required` ([docs](https://www.palantir.com/docs/foundry/object-link-types/required-properties)). Then you can set any defaults in the pipeline/actions. I’m not sure if this actually changes the TS interface that functions generates but it does mean you should just be able to use the non-null assertion operator instead that should be a lot easier (`myobject.name!`).

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-02-10T11:47:38.318Z updated=2025-02-10T11:47:38.318Z -->

Awesome, thanks @user for your quick answer. We’ll try that out.
