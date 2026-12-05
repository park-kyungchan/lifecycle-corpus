---
title: "Is there any difference between .map or .foreach when iterating in simple functions?"
source_url: "https://community.palantir.com/t/240"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d3b369ac264576f7ee586807627087628c32a1b009f5bce3fc3837b62c78268d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Is there any difference between .map or .foreach when iterating in simple functions?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-16T18:04:29.321Z updated=2024-05-16T18:04:29.321Z -->

When accomplishing simple object iteration, should I write my code like this:

```
  @OntologyEditFunction()
    @Edits(sampleObject)
    @Function()
    public async marksampleObject(
       ObjSet: ObjectSet<sampleObject>
    ): Promise<void>{
        const objects = await sampleObject.allAsync();
        objects.forEach( (obj) => {
            obj.prop = true;
        })
    }

```

or

```
  @OntologyEditFunction()
    @Edits(sampleObject)
    @Function()
    public async marksampleObject(
       ObjSet: ObjectSet<sampleObject>
    ): Promise<void>{
        const objects = sampleObject.all();
        objects.map( (obj) => {
            obj.prop = true;
        })
    }

```

Which is cleaner/faster?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-16T19:15:48.488Z updated=2024-05-16T19:15:48.488Z -->

using .map will create return a new array based on the inputs and logic specified, .forEach will modify the array in place.

For example, if you wanted to perform async functions on a list of objects here, you should use .map to return a list of promises, and await them all at once.
