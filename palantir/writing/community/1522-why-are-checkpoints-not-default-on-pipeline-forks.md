---
title: "Why are checkpoints not default on pipeline forks?"
source_url: "https://community.palantir.com/t/1522"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7bf64055b06c03fa49f0682544973b3f0fdbc648798b9a63fe1e0e7a9283bfb5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Why are checkpoints not default on pipeline forks?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-11T11:34:36.305Z updated=2024-10-11T11:34:36.305Z -->

Curious if there is a particular reason why checkpoints are not set by default at forks and why are currently parallel execution paths created by default? Intuitively one assumes that the computation before the fork is not computed twice, but maybe I’m missing some context why this would still be more optimal?

It is especially concerning with large pipelines. Concretely, I have a large dataset (433b rows • 112,551 files • 13.8TB) that I first aggressively filter and inner join to ~65M rows before my fork. Intuitively, I wouldn’t want to duplicate that work.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-11T14:08:54.479Z updated=2024-10-11T14:15:01.872Z -->

Hi,

This is something we’ve been a bit on the fence about as there’s some scenarios where you probably don’t want to checkpoint.

Say for example you have

```
                                    => filter(a == "someKey")
                                  /
datasetA => use LLM / expensive query 
                                   \
                                    => filter(a == "someOtherKey")

```

In this case if you were to checkpoint `useLlm` spark would be forced to run that on the full datasetA. However, if you don’t checkpoint, you can get the filters pushed down into the datasetA read which will likely be a lot faster.

That’s not to say we haven’t thought about it. And I do think we should be warning users & suggesting checkpoints for forks. That’s something we’re tracking.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-11T15:55:42.206Z updated=2024-10-11T15:55:42.206Z -->

Thanks @user that’s a valid point! Having said that, best practice kinda would be to push the filters as left-most as possible. In that case, wouldn’t it be valid to assume best practice development, set checkpoints as defaults, and then if such best practices aren’t followed warn users of the potential performance / cost overruns?

Given the PB UI/UX, it feels a lot more intuitive to assume that when a fork is happening everything before the fork will be computed once. It would be on the user to understand and develop the pipeline with that in mind.

It would be also interesting to see how much more compute cost was incurred by people assuming the checkpoint behavior is default compared to the current default.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-10-11T19:46:04.222Z updated=2024-10-11T19:46:04.222Z -->

I don’t think it’s always natural for users to push filters down. In this case they would have to apply the filters twice. Instead they do get this for free from Spark.

We will start with a warning & make it clear that a checkpoint should be applied and then see what the status is after that.
