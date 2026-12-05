---
title: "Objects.search().all() returns undefined in tests"
source_url: "https://community.palantir.com/t/834"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "622a16995ca401ec399c84c089da296b0a2ba73501c3b8f2d993ce14de783b59"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Objects.search().all() returns undefined in tests

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-25T10:59:43.623Z updated=2024-07-25T10:59:43.623Z -->

We are running into unexpected behaviour with a user while trying to author a simple TypeScript function.

A minimal repro looks something like this:

```
@Function()
public testFunction(): Long {
    const existingObjects = Objects.search()
        .myTestObject()
        .all();
    return existingObjects.length;
}

```

The return type of `.all()` should be `MyTestObject[]`, so we expect this function to always return a number, either 0 or whatever number of objects we have access to.

In live preview, this function works and returns e.g. “6”. However, in the unit tests in this same repo, we are for some reason getting “undefined” back from the search, and tests fail with this error:

```
     TypeError: Cannot read properties of undefined (reading 'length')

       9 |             .all();
      10 |
    > 11 |         return existingObjects.length;
         |                                ^
      12 |     }
      13 | }
      14 |

```

Why is this happening? Shouldn’t the result be “0”, or some other number?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-25T11:02:42.082Z updated=2024-07-25T11:02:42.082Z -->

In the unit testing environment, you need to stub object search operations because the test environment is sandboxed from the network. These docs explain how to do it: https://www.palantir.com/docs/foundry/functions/unit-test-object-searches/

For example, to make the above code return “0”, add this setup to your tests:

```
whenObjectSet(
        Objects.search()
        .myTestObject()
        .all()
    ).thenReturn([]);

```
