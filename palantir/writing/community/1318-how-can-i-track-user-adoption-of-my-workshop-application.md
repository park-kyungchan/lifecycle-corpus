---
title: "How can I track user adoption of my Workshop application?"
source_url: "https://community.palantir.com/t/1318"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b755d55e7ae31d76cb043e456964443ecabf679369d4928c46d4167c700660aa"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (6 of 25 regular posts); usernames omitted."
---
# How can I track user adoption of my Workshop application?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-09-19T10:36:47.993Z updated=2024-10-16T13:59:19.507Z -->

I’m having a Workshop application I’m releasing to a set of end users.

I want to check if the app is actually used, to make sure the features I’m developing are actually relevant for the end users.

How can I know if my Workshop application is used a lot ? Can I track or get a sense of the metrics around the usage of my application ? Can I know if my application is used more ? Less ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-19T13:25:08.320Z updated=2024-09-19T13:25:34.490Z -->

hi Vincent, exposing user adoption of a particular Workshop application is on our roadmap.

Right now the best option to understand the usage is to use the “Usage” reporting in Ontology Manager. If you navigate to an object type that’s specific to a particular dashboard in the Ontology Manager, in the Usage tab you will see:

- number of unique users over time

- number of reads

- number of writes corresponding to how many edits were performed

If there is no object type that’s specific for a given Workshop application, we recommend creating an new Object Type that would act as a “tracking pixel” for a given dashboard, while we work on a first class solution for usage tracking for Workshop applications.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-09-24T11:11:58.052Z updated=2024-09-24T11:11:58.052Z -->

Yes, relying on Action Logs or creating custom objects that correspond to an action submission is the best way to track those.

Like you mentioned those logs/objects can be analyzed in Palantir or exported to an external system.

In terms of timelines, our road-map is to start working on the solution this quarter.

---

<!-- post 7 group=Palantirians admin=False moderator=True created=2024-10-16T13:55:44.505Z updated=2024-10-16T13:55:44.505Z -->

Following up on the different posts above, for instance, one can do:

- Setup an Object to store information

- Setup an Action to create an object instance (with timestamp + some information)

- Create a slate app where the action form is prefilled and the Slate configured to trigger the action on load

- Embed the Slate app like a “tracking pixel” as highlighted above.

In Slate, in order to configure this, you can create an Event like the below:

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/3/3c3b129c8475c557a54b65d311958c49ad85c2b7.png)image733×46 5.08 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3c3b129c8475c557a54b65d311958c49ad85c2b7.png)

The Action form needs to be ready to submit, in order to be submitted, hence triggering only “when the form is ready” is better than when “slate is ready” (which might not mean the Action form is).

As an alternative:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/7073e3b91f0bbe8b5e1807eb1b31df00a1f84ab9_2_690x169.png)image734×180 19.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/7073e3b91f0bbe8b5e1807eb1b31df00a1f84ab9.png)

```
console.log("Slate ready, will wait 5 seconds")
await new Promise(resolve => {
    setTimeout(() => {
      resolve('5 seconds have passed');
    }, 5000);
  });
console.log("waited 5 sec and submitted, triggering the action !")

```

The wait will be necessary as the Action form might validate some things (the user is authorized to submit the action, etc.) and is just an alternative way to make sure Slate doesn’t try to trigger the Action too early.

---

<!-- post 11 group=Palantirians admin=False moderator=True created=2024-10-21T11:02:53.328Z updated=2024-10-21T11:02:53.328Z -->

Slate is supported by marketplace:

https://www.palantir.com/docs/foundry/foundry-devops/supported-resources/

---

<!-- post 24 group=Palantirians admin=False moderator=False created=2026-03-09T16:52:34.370Z updated=2026-03-09T16:52:34.370Z -->

We recently added a new feature within the Workshop edit-mode left sidebar: [Usage Metrics](https://www.palantir.com/docs/foundry/workshop/usage-metrics)

In the current version, editors will be able to see total Action usage and page/layout Views over time. Note that every Module gets Action metrics right out-of-the-box but View metrics require explicit opt in on a per module basis. This should hopefully provide some insight into your module’s adoption over time in aggregate, but, in the current version, you will not be able to see usage for a specific user.
