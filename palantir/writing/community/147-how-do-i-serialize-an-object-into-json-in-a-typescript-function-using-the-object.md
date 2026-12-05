---
title: "How do I serialize an object into JSON in a Typescript function using the Object APIs?"
source_url: "https://community.palantir.com/t/147"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d47c4cee804ac8b5ed9e566398c16c4ffc25aa07025b8f09cb6eee6d0b6f173d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How do I serialize an object into JSON in a Typescript function using the Object APIs?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-23T15:42:54.731Z updated=2024-04-23T15:42:54.731Z -->

l’ve got an object that I need to use in a Webhook and am curious if anyone has a code snippet or something clever they’ve done with regards to generating a JSON representation of the object? There are enough properties, etc. that it will be a bit tedious to go through and map each one individually.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-23T16:31:37.225Z updated=2024-04-23T16:36:48.461Z -->

Assuming you just want to get a JSON representation of the properties of an object (ignoring links, etc.), you can do something like the following:

```
    @Function()
    public getAircraftObjectJson(aircraft: Aircraft): string {
        const keys = this.getKeys(Aircraft.properties); // ["manufacturer", "model", "capacity", "registration"]
        
       // you could do this more cleanly, for example with lodash
       const obj: { [key: string]: any } = {}
       keys.forEach(key => {
          obj[key] = aircraft[key];
       });

       return JSON.stringify(obj);
    }

    private getKeys<ObjectType extends object>(obj: ObjectType): Array<keyof ObjectType> {
        return Object.keys(obj) as Array<keyof ObjectType>
    }

```

Note that this will only capture the properties on the Aircraft object when the Function was published. So any properties added after the fact would be omitted from the JSON and you would need to republish the Function to fix that.
