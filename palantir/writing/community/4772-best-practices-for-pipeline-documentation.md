---
title: "Best Practices for Pipeline Documentation"
source_url: "https://community.palantir.com/t/4772"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "da5077cb04f30d83acb281f80eb5a93ff4d3fb05a1fa3ab1cd15591c3794c451"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 5 regular posts); usernames omitted."
---
# Best Practices for Pipeline Documentation

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-13T19:26:36.512Z updated=2025-08-13T19:26:36.512Z -->

Hi all, any advice on approaches to make and locate documentation for pipelines?

What approaches / tools seem best to document pipelines where documentation will then be available to key clients and Palantir staff?

Asking especially since pipelines are split over multiple projects, so it doesn’t seem fitting to just keep a collection of Notepads just in one particular project.

Documentation on pipelines needs to be mostly for those clients and Palantir members maintaining the pipelines. Correct me if I’m wrong but Foundry Custom Documentation wouldn’t be a good fit since it’s aimed at all users?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-08-14T16:46:32.439Z updated=2025-08-14T16:49:47.880Z -->

Good question. Our public docs share some useful points to keep in mind when writing pipeline docs, which I’ll link to below:

- [Principles for production pipelines](https://www.palantir.com/docs/foundry/building-pipelines/building-production-pipeline/#principles-for-production-pipelines)

- [Recommended support processes](https://www.palantir.com/docs/foundry/maintaining-pipelines/support-processes#recommended-support-processes)

A key point that these docs share is the importance of keeping pipeline docs close to the pipeline it describes, meaning that the custom docs repo likely isn’t the best place to store these since that would place them away from the pipeline project. From the docs:

`An example of a good location is to keep the documentation close to the pipeline in Foundry, such as in a top-level "documentation" folder of the Project where the key outputs of the pipeline live.`

An additional docs callout in our docs on [recommended pipeline project and team structure](https://www.palantir.com/docs/foundry/building-pipelines/recommended-project-structure/) adds these tips:

[![Screenshot 2025-08-14 at 17.41.10](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/b5249727598a6a166e05896af94eff13869bda4b_2_690x423.png)Screenshot 2025-08-14 at 17.41.10808×496 81.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/b5249727598a6a166e05896af94eff13869bda4b.png)

If you want to avoid using Notepad, though it is the recommend tool for thorough process instructions/escalation plans, I’d suggest adding a documentation folder to your code repository to record these things in Markdown and linking out to additional resources if needed.

Let me know if I’m missing some context here, but hopefully this helps.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-08-19T14:22:39.234Z updated=2025-08-19T14:22:39.234Z -->

Many thanks, the challenge is that we have 50-60 pipeline projects and many SOP docs and pipeline diagrams / descriptions that need to span many projects. If the documentation is kept close to the pipeline it’ll be very fragmented and potentially duplicative.

The resources linked are very useful as references though, thank you.

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2025-08-20T14:21:46.629Z updated=2025-08-20T14:22:03.124Z -->

It won’t answer the question of “where to store it”, but if you can group the pipelines that belongs together, you can maybe check out Solution Designer, as a way to build an abstracted version of your pipeline.

You can link nodes on the graph to existing resources on your Foundry enrollment (Notepad, code repo, pipeline builder, datasets, …) so that you have an overview of your pipeline and the documentation available.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/005dd85e336343040568e8e056847a631befb72a_2_690x469.png)image1421×966 88.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/005dd85e336343040568e8e056847a631befb72a.png)

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-08-20T15:16:04.631Z updated=2025-08-20T15:16:04.631Z -->

Many thanks, this looks really nice, if we can make the diagram fragmented and modular enough for the hundreds of pipeline steps this should be doable. Likely we’ll need to consolidate steps a bit to be easier on the eye.
