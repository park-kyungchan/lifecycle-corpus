---
title: "Importing npm libraries without type definitions"
source_url: "https://community.palantir.com/t/296"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b97aa1067eae22351777016c07af70e8d91c1cf5fb8654a1e1d57cc3df9cbebe"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Importing npm libraries without type definitions

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-31T15:35:05.327Z updated=2024-05-31T15:35:05.327Z -->

I’m trying to use the library ‘timezoner’ in my Typescript function and I have imported the library via the sidebar, but I’m unable to use it due to the following error:

`Cannot find module 'timezoner";' or its corresponding type declarations.typescript(2307)`

Are there any additional steps required to make this work? Do I have to define my own d.types file?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-31T15:47:41.916Z updated=2024-06-03T09:59:43.476Z -->

For all NPM libraries that you want to use within a TypeScript context, you’ll need type definitions.

Given that `timezoner` doesn’t publish its own type definitions, nor is there a `DefinitelyTyped` (https://github.com/DefinitelyTyped/DefinitelyTyped) package with definitions for `timezoner`, you will need to declare your own types.

The `External Definitions` section of the TypeScript documentation (https://www.typescriptlang.org/docs/handbook/2/type-declarations.html#external-definitions) should contain all the information you need. There’s a section on both declaring your own types or just declaring the module without any types, and using it in a slightly unsafe, untyped manner.
