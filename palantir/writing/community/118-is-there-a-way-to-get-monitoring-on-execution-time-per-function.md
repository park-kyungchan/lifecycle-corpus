---
title: "Is there a way to get monitoring on execution time per function?"
source_url: "https://community.palantir.com/t/118"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b6d0cbc3bd4b86f7d0b0c1f4b94a72475f471042ce93975c410285799735d029"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Is there a way to get monitoring on execution time per function?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-17T15:45:14.220Z updated=2024-04-17T15:45:14.220Z -->

How long a function takes to execute in preview doesn’t always match up to production usage in a Workshop application on real queries, is there a way (even a manual report) that allows a user to monitor the execution time per function?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-17T16:06:49.898Z updated=2024-04-17T16:29:28.474Z -->

I don’t believe there is currently (April 2024) a utility for viewing function execution times in-platform, however, depending on which aspect of Function execution duration you are interested in there may be an approach that works:

If your function is an `OntologyEditFunction` possible approach is to measure the real-world time between the start of your Function’s usercode, and the end of your code. You can do this like so:

```
@OntologyEditFunction()
public myFunction(): void {
    const startTime = Timestamp.now();

    // existing function logic

    const functionDurationInMillis = Timestamp.now() - startTime();
    const runLog = Objects.create().functionRunLog(Uuid.random()); // A brand-new object type to store run duration.
    runLog.durationMillis = functionDurationInMillis; // add any other metadata that is useful, i.e. objects loaded, size of LLM prompt
}

```

This approach could be useful for tracking the amount of time a computation-heavy function takes to execute on a range of real-world inputs, or when calling out to an LLM with AIP.

As noted, this only works for existing `OntologyEditFunctions` and can allow you to build up a history of the time it takes to execute the code within your function. This does not include the time spent preparing the Function’s execution, or the time it takes to apply the Action edits performed by the Function. By using [restricted views](https://www.palantir.com/docs/foundry/security/restricted-views/), you may also be able to limit access to these “logs” to the user that executed the function and an admin user for a global view.

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2024-04-17T16:50:27.174Z updated=2024-04-17T16:51:24.273Z -->

As a side note: the time functions take to execute in preview is actually often larger than in production.
