---
title: "Calling registered model from TypeScript function"
source_url: "https://community.palantir.com/t/4196"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6a2f1242e82ff82ac62c1bc9f407699099da4997abfdc37d2624b254addb4f4f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Calling registered model from TypeScript function

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-12T11:26:29.653Z updated=2025-06-12T12:40:40.462Z -->

Hello,

I am creating a TypeScript function where I’d like to invoke a registered model. I’ve imported the model in question (`chatQwen72b`) as a resource:

[![Screenshot 2025-06-12 at 13.19.05](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/0fe57254f238ba6e30e2dbc8f182a32b4034732d_2_321x250.png)Screenshot 2025-06-12 at 13.19.05878×682 29.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/0fe57254f238ba6e30e2dbc8f182a32b4034732d.png)

I can invoke the Palantir-provided Llama model using `LanguageModels.Llama_3_3_70b_Instruct.createGenericChatCompletion()`, but I’m not able to figure out the equivalent for the registered model. It’s possible this is because it is missing an API name:

[![Screenshot 2025-06-12 at 13.20.41](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/0aaead609cba25ddb5637abc9bc6c997338ba40f_2_290x250.png)Screenshot 2025-06-12 at 13.20.41842×724 36.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/0aaead609cba25ddb5637abc9bc6c997338ba40f.png)

The model registration looks like this:

```
@ExternalSystems({ sources: [MySource] })
@ChatCompletion()
public async chatQwen72b(messages: FunctionsGenericChatCompletionRequestMessages, params: GenericCompletionParams): Promise<FunctionsGenericChatCompletionResponse> {
    // ...
}

```

`@ChatCompletion()` does not appear to accept an API name parameter.

What is the correct way to set this up?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-02T12:32:54.588Z updated=2025-07-02T12:32:54.588Z -->

Hi @user,

You are correct that you can’t call a registered model from a TypeScript function because it does not have an API name. Its not possible to give functions which implement interfaces API names at the moment.

The cleanest workaround would be to have an inner function which `chatQwen72b` calls, an annotate that inner function with the `@Query` decorator (with an API name). Then you do not need to duplicate source code – but you’ll use `chatQwen72b` in places that expect a functional interface to be implemented and the inner function in other functions repositories.
