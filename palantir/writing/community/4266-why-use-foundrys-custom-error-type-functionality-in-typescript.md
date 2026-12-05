---
title: "Why use Foundry's custom error type functionality in TypeScript?"
source_url: "https://community.palantir.com/t/4266"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "49cff640e8acdda707500dd9513fdc52bfb902cf4f742678922d6bfd2cf6fcd0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Why use Foundry's custom error type functionality in TypeScript?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-20T10:22:14.920Z updated=2025-06-20T10:22:14.920Z -->

Hi all,

I was looking at the documentation on TypeScript, and I noted that Foundry has a custom way of defining and catching custom errors (https://www.palantir.com/docs/foundry/functions/typescript-error-types/)

May I ask how this differs from doing it in native Typescript (i.e. extending an Error class and using try-catch statements), and the benefit of using Foundry’s version of it?

Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2026-04-17T15:43:24.361Z updated=2026-04-17T15:43:24.361Z -->

`FunctionsResult<Output, Error>` exists because Functions are a platform API surface, not just internal code. Native `try/catch` can’t express typed errors to consumers.

**The problem:**

Native `throw` gives you either a crashed function (opaque error to the caller) or internal exception handling. Callers — Workshop, Actions, OSDK client code, other Functions — get no structured information about what went wrong.

**What FunctionsResult solves:**

- 

**Typed error variants** as part of the function signature — consumers know at compile time what errors are possible.

- 

**Structured payloads** on each error, not just a message string. You can attach objects, IDs, whatever the caller needs.

- 

**Consistent handling** across all consumers — Workshop branches on `result.error.name`, OSDK clients get typed `Result` objects with `isOk()` / `isErr()` guards, Actions react to specific failures.

- 

**Platform errors included** (timeouts, OOM, execution failures) alongside your custom errors — unified error model.

**Analogy:** REST API returning `500 Internal Server Error` vs. `422 { "code": "EMPLOYEE_NOT_FOUND", "employeeId": "..." }`. Both are errors but only the second lets the caller do something useful.

**In practice:**

Use native `try/catch` inside your function for internal control flow. Use `FunctionsResult.ok()` / `FunctionsResult.err()` at the function boundary to communicate structured outcomes to callers.

**Docs:** [TypeScript error types](https://www.palantir.com/docs/foundry/functions/typescript-functions#error-handling)
