---
title: "Import an Ontology Edit function into my Typescript functions repo"
source_url: "https://community.palantir.com/t/3795"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ae837be3a7f6cc8c1255e4c8985d357bca5874cd80f996d8cc65f2e79c713d85"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (6 of 6 regular posts); usernames omitted."
---
# Import an Ontology Edit function into my Typescript functions repo

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-06T18:57:36.595Z updated=2025-05-06T18:57:36.595Z -->

Is there a way to import an Ontology Edit function into my Typescript functions repo? I have some useful Ontology Edit functions (e.g. addComment, changeStatus) that are very useful and installed via Marketplace into our ontology. I would like to use these function in my own Ontology Edit function, since I want to have a function that can execute both these actions in 1 ontology edit (e.g. Comment and close). I can’t find a way to do this?

The only workaround I can think of, is calling a Webhook to the actions that are backed by these functions. Then in my typescript ontology edit function, I call these webhooks, one after the other. The problem is 1) this is slow, since it has to wait for 2 separate ontology edits and 2) it feels weird to have to build a webhook to call an action when the function is sitting in my ontology. I just want to import it and use it.

Thoughts?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-06T20:40:09.259Z updated=2025-05-06T20:40:09.259Z -->

This is not possible at the moment. You can only import read-only (i.e. Query) functions.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-05-06T20:51:09.083Z updated=2025-05-06T20:51:09.083Z -->

Is that going to be a future thing? And if so, roughly how long? Else we’ll invest in making actions and webhooks to unblock ourselves.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-05-06T20:54:26.994Z updated=2025-05-06T20:54:26.994Z -->

We don’t have any current plans to allow this.

The workaround you suggested should work. Alternatively you may be able to try using our new TypeScript Ontology SDK Functions template which is better setup to allow you to publish your code as a library. You could then consume the common helper functions as libraries in other TypeScript Ontology SDK Functions repositories.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-05-06T21:21:28.559Z updated=2025-05-06T21:21:28.559Z -->

Ok thanks. Are there docs on this new template? I can’t find anything yet. Also, would actions still be able to use the core functions as they do now? e.g. Add Comment action still calls and uses the addComment function. But I outside of this workflow, I can use addComment function in my code repo. Does the former still work? Or is it like a library thing that can’t back an action.

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2025-05-06T22:22:19.620Z updated=2025-05-06T22:22:19.620Z -->

Currently the only documentation is in the readme of the template itself, given that its still experimental. There is also a new [package](https://github.com/palantir/osdk-ts/tree/main/packages/functions/src/edits) in the TypeScript OSDK for creating edits which allow you to register functions as ontology edit functions.
