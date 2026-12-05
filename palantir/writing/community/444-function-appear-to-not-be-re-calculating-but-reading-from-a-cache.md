---
title: "Function appear to not be re-calculating but reading from a cache"
source_url: "https://community.palantir.com/t/444"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8336c789981287392240c292ec87091f104239dcfb8a2a88c61cf40bab1db857"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Function appear to not be re-calculating but reading from a cache

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-17T14:32:01.306Z updated=2024-06-17T14:32:01.306Z -->

When using a button to trigger a recalculate variable event, nothing seems to happen. I tried setting the recompute value to “when triggered by an event”, but the function seems to be displaying an outdated value.

How can I get my function to re-compute?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-17T14:41:05.156Z updated=2024-06-17T14:41:05.156Z -->

Typescript functions are cached. Sometimes it is desirable to execute a function with the same inputs multiple times.

There is currently no setting to not use that cache.

The way you can force a re-computation is by using an input that has no material outcome on the function output, but does change as an input.

An example would be a counter. i.e. moving your function from:

```
@Function()
public generateAnswer1(name: string): String {
    return "name: " + name + Timestamp.now().toISOString()
}

```

using:

@Function()

public generateAnswer2(name: string,  _dummerCounter: Integer): String {

return "name: " + name + Timestamp.now().toISOString()

}

If you call `generateAnswer1("palantir")` you will always get the timestamp of the first run.

Calling  `generateAnswer2("palantir", 0)`  will get the timestamp of the first run with an input of 0.

Calling `generateAnswer2("palantir", 0)`  will return that first timestamp again, but calling `generateAnswer2("palantir", 1)`  will return a new timestamp.

So if you have a timestamp or a counter or something similar in your application, use that as an input to your function to avoid hitting a cache when you don’t want to.

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2024-09-09T08:36:00.958Z updated=2024-09-09T08:37:43.944Z -->

Indeed, currently, some “entropy” needs to be passed to the function, so that it forces a cache-miss and so a recalculation.

As an example, here’s some function’s code:

```
import { Function, Integer, Timestamp } from "@foundry/functions-api";
import { Objects } from "@foundry/ontology-api";
import { Uuid } from "@foundry/functions-utils";

export class MyFunctions {

    /**
     * Gets the current time as a timezone object in UTC time.
     * @returns Current time as a timezone object in UTC time.
     */
    @Function()
    public getCurrentTimeStamp() : Timestamp {
        return Timestamp.now()
    }

    @Function()
    public generateUUID(): string {
        return Uuid.random()
    }

    @Function()
    public getCurrentTimeStampWithEntropy(entropy: Integer) : Timestamp {
        return Timestamp.now()
    }

    @Function()
    public generateUUIDWithEntropy(entropy: Integer): string {
        return Uuid.random()
    }
}

```

In Workshop I need to have 2 helper variables:

- 

`Increment` - Just a static numerical variable, default value = 1

![image](https://canada1.discourse-cdn.com/palantir/original/2X/6/69d8c876d8cedc9b8e06a9969ec7f8f720dbcce4.png)

- 

`IncrementFuture` - defined as a Variable Transformation, which is equivalent to `Increment + 1 `

![image](https://canada1.discourse-cdn.com/palantir/original/2X/7/799a454cb902f5a70a123609d3cb24ecee84cd35.png)

Now, when we back a variable by a function (that would return something useful, e.g. the current timestamp or the output of some calculation), it is possible to pass the `increment` variable to act as some entropy, that will force a recalculation.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/4a1f1c99235f16fc837ed2dbb341eefca1a851a4_2_690x363.png)image958×504 50.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/4a1f1c99235f16fc837ed2dbb341eefca1a851a4.png)

*Note: the variable needs to be set on `recompute variable value automatically` as, otherwise, the entropy value updating won’t be enough to trigger a recomputation, and you will also need to explicitly trigger a “variable recalculation” event.*

Now you can set an event - where you see fit, for example on click of a button - to bump the `Increment` value, and hence trigger recomputations.

![image](https://canada1.discourse-cdn.com/palantir/original/2X/7/7254b965280cfcbd613fb43635d73aeaa283eede.png)

Final result: Functions taking “some entropy” as input are recomputing.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f504a725f5a9f177aeb9e23893194759215e6fa7_2_690x203.png)image1127×333 77.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f504a725f5a9f177aeb9e23893194759215e6fa7.png)
