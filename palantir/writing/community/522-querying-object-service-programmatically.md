---
title: "Querying Object Service Programmatically"
source_url: "https://community.palantir.com/t/522"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "aa194174609cfe712f6f21353ee92e989f9149a2b8868b7de74c5b817f946787"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Querying Object Service Programmatically

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-25T18:05:27.454Z updated=2024-06-25T18:05:27.454Z -->

I’m currently writing a typescript function to execute a particular ontology search based on the input paramter.  I want to write a function that behaves like the following, but having a bit of trouble getting the objectSetFilter object to accept a particular attribute programmatically.

The code snippet below describes what I’m trying to tackle!

```
function getAttribute(
desiredAttr: string,
desiredValue: string,
): Promise<DesiredObjectType> {
const desiredObjects = Objects.search().DesiredObjects().filter(obj => obj.desiredAttr.exactMatch(desiredValue))
return desiredObjects
}```
```

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-26T08:06:33.221Z updated=2024-06-26T08:10:17.568Z -->

You should be able to dynamically query an object type property using a variable as follow:

```
Objects.search().DesiredObjects().filter(obj => (obj as any)[desiredAttr].exactMatch(desiredValue));

```

Additionally, I find the function bellow can be useful to check that desiredAttr is valid:

```
import { UserFacingError } from "@foundry/functions-api";
import { ObjectType } from "@foundry/ontology-api";

export class Utils { 

    public static checkPropertyApiNameIsValid(propertyApiName: string, objectType: ObjectType): void {
        const allPropertyApiNames = Object.values(objectType.properties).map(property => property.apiName);
        if (!allPropertyApiNames.includes(propertyApiName)) {
            throw new UserFacingError(`"${propertyApiName}" is not a valid property API name for object type ${objectType.apiName}. Valid names are: ${allPropertyApiNames.toString()}`);
        }
    }

}

```

And then you could call it just before doing the filtering:

```
function getAttribute(
  desiredAttr: string,
  desiredValue: string,
): Promise<DesiredObjectType> {
  Utils.checkPropertyApiNameIsValid(desiredAttr, DesiredObjectType);
  const desiredObjects = Objects.search().DesiredObjects().filter(obj => (obj as any)[desiredAttr].exactMatch(desiredValue));
  return desiredObjects;
}

```
