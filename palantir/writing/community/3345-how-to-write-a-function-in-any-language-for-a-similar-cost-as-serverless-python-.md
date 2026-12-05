---
title: "How to write a function in any language for a similar cost as serverless python or typescript?"
source_url: "https://community.palantir.com/t/3345"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9ad9a5836910470f467914d19f53fa38a4e31de72d0cf486d9540a07c5efa6b7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 6 regular posts); usernames omitted."
---
# How to write a function in any language for a similar cost as serverless python or typescript?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-03-31T11:32:04.796Z updated=2025-04-02T06:54:42.720Z -->

I want to write a function in Java or another language, that is not supported in a code repository that defines Foundry Functions, to run on the ontology and to be called from Workshop.

How can I write a function in any language and call it like any other function in Foundry ?

I want as well the cost of the function to be similar to when I call a function in Typescript or Python in Foundry.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-03-31T11:32:07.753Z updated=2025-04-02T07:11:58.777Z -->

TLDR: compute module with zero replica

You can use compute module, and yes this won’t acquire resources “all the time” and hence have a comparable cost as a python or typescript function.

In short, you can create a compute module with zero replicas. The first run of a function will be slowed down by the module waking up (10 sec+) but subsequent calls will be doable without much added latency.

Let’s see how to set it up:

1. Create a compute module in functions mode, with or without Ontology API depending on the use-case.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/cc491af65cb56d0f9af8bfe8096829af94f42b9b_2_690x337.png)image1088×532 33.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/cc491af65cb56d0f9af8bfe8096829af94f42b9b.png)

2. Create a code repo > Compute module > Python or Java.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/28e974f2e10adf15435f4e00ca42574ac7df7ddd_2_690x251.png)image791×288 21.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/28e974f2e10adf15435f4e00ca42574ac7df7ddd.png)

*Note: You can as well define the content of the container from your local machine and upload it’s image to then run it in the compute module. This is only a quicker example here with Java, given you can create and edit it all in Foundry. If you want to do something else than Python or Java, you will need to follow the tutorial embedded in Compute module to create and upload a container from your local machine*

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/bb43b086a89720342006649f6a77058cdc681491_2_690x269.png)image789×308 28.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/bb43b086a89720342006649f6a77058cdc681491.png)

3. Tag a version

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/c7eb858bf89867fe92e0b85b96b25187fc91e4e8_2_690x365.png)image850×450 48.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/c7eb858bf89867fe92e0b85b96b25187fc91e4e8.png)

4. Reference the repository in the compute module

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/b65d0127f855a32d3ec18fe972b6ed5ebe5ed163_2_690x381.png)image1168×645 63.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/b65d0127f855a32d3ec18fe972b6ed5ebe5ed163.png)

5. Setup the compute module so that:

a. It is “persistent” without any timeout for “stopping”

b. the minimum number of replica is set to be 0 (zero)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/22f799b319b4324e7076493c65f57e405a235506_2_690x324.png)image920×432 17.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/22f799b319b4324e7076493c65f57e405a235506.png)

6. Start the compute module, top right

7. Add the function that were auto-detected. In the “Functions” tab you will see the `Automatic function detection` being filled with functions your compute module exposes. Click “add” on the functions you want to actually expose.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f1127f6ff6154360d0fb1b176bca1dac5264c19b_2_690x157.png)image1045×238 13.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f1127f6ff6154360d0fb1b176bca1dac5264c19b.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/d/d4138b0019e36995141d74bc393d47927f47b748_2_690x243.png)image1256×444 15.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/d4138b0019e36995141d74bc393d47927f47b748.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/598bea9857b9e43a5a3e5c9e0d9753d5496dc8e8_2_690x295.png)image1078×461 22 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/598bea9857b9e43a5a3e5c9e0d9753d5496dc8e8.png)

8. [Optional - for testing] Create a Workshop application where you call the function you created

From there, the behavior will be:

- The compute module will be “always on”

- The replica will start within the compute module (as you just started the compute module) but the replica will be decommissioned after 10m of inactivity (this is not something you can currently configure in the UI).

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/8bc10854e14dae8bda02cbdd1321c651d39fa3ce_2_690x216.png)image827×259 6.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/8bc10854e14dae8bda02cbdd1321c651d39fa3ce.png)

- Whenever you call the exposed function in Workshop, the compute module will start a new replica (which will take about 10 seconds), execute the function and return the result. The replica will stay available for 10 minutes and will be decommissioned after that if there hasn’t been new calls.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a963ba94ad1658913aa9c66c535fef52fbba0008_2_690x366.png)image877×466 42.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a963ba94ad1658913aa9c66c535fef52fbba0008.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/aca6f96a66a5e1b169ab987aa128aa0e677138fc_2_690x216.png)image724×227 5.81 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/aca6f96a66a5e1b169ab987aa128aa0e677138fc.png)

The cost is based on the time the replica is running (given this is the replica that pre-empt the resources to execute the function) and hence a compute module without a replica running should not incur a cost by itself.

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/f/f890d66de979fc0b4f2cccf2374e348042eb4c6d.png)image324×255 7.46 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f890d66de979fc0b4f2cccf2374e348042eb4c6d.png)

To recapitulate:

- `I want to write a function in python` => You can directly do this in platform with a code repository (function > python), and have your function in a serverless mode or deployed mode.

- `I want to write a function in typescript` => You can directly do this in platform with a code repository (function > typescript V1 or V2), have a “serverless” function or a deployed function.

- `I want to write a function in java` => You can directly do this in platform with a code repository (Function > Compute Module > Java) have a compute module backed function.

- `I want to write a function in <any other language>` => You can locally create a container, following the docs directly in the compute module application, upload the container to foundry and launch it with compute module.

---

<!-- post 5 group=Palantirians admin=False moderator=True created=2025-04-02T07:01:51.724Z updated=2025-04-02T07:06:16.799Z -->

@user - My most straightforward answer would be to call one of the function. This will as a consequence start the replica. You can call the function from Compute module directly as there is a way to query it from there. Would this be an acceptable answer or do you intend to have a specific endpoint or so to “trigger a start of a replica” ?

@user Yes, you can add Sources to your compute module, and from your code, access the SOURCE_CREDENTIALS environement variable.

Hence you could make a source to Foundry itself, and use a third party app credentials (a service user, with a client id/client secret) to perform API calls towards foundry itself.

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/3/39b91e4058d927e0220ded5a50b1a6a54d72de8e.png)image665×236 21.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/39b91e4058d927e0220ded5a50b1a6a54d72de8e.png)

There might be a most straightforward solution (e.g. Platform APIs from Python function directly) but I don’t have a better answer top of mind without investigating.
