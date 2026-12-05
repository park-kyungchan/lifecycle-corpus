---
title: "How can I call LLM from unit test in Typescript function?"
source_url: "https://community.palantir.com/t/1603"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0b020042a8e07d3b2272f7d0e913122be7fecd8b601acdbbf39708b2d59c351e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# How can I call LLM from unit test in Typescript function?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-22T07:01:00.228Z updated=2024-10-22T07:01:00.228Z -->

I’m having a Typescript function (FoO) that calls an LLM as part of its logic.

I need and want to test this function like the others, via unit test of the typescript function.

However, it seems I can’t call LLM when the unit tests are running.

How can I call an LLM as part of my unit tests in Typescript ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-22T08:27:19.704Z updated=2024-10-22T08:27:19.704Z -->

Hi @user,

[Foundry Evals](https://www.palantir.com/docs/foundry/logic/evaluations-overview/) is not available yet for Typescript functions. However, you could call the typescript function from AIP Logic and set up the evaluation suite on this Logic file, which would then enable you to test your LLM function with different evaluators.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-01-27T09:42:37.929Z updated=2025-01-27T09:42:37.929Z -->

Hi @user, @user,

Evals is now available for TypeScript functions!

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/2fdaf42e8d46dfe87544658894df2d61dee7c86d_2_690x291.png)image1241×524 40.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/2fdaf42e8d46dfe87544658894df2d61dee7c86d.png)
