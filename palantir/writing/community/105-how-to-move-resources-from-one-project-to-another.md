---
title: "How to move resources from one project to another?"
source_url: "https://community.palantir.com/t/105"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "56b6a4781fd75168ccd66e8cdbe854f96680aecabe4f9e57a8e2c93193d4ee4a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How to move resources from one project to another?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-17T06:56:02.277Z updated=2024-04-17T06:56:02.277Z -->

I have a contour analysis, and I want to move it from my “Project A” to my “Project B”.

Usually, this works if I am Owner of both projects, however I sometimes hit `You cannot save to this location because it is stored on a different file system`.

How and what should I do to move my resources between projects ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-17T07:45:54.903Z updated=2024-04-17T07:45:54.903Z -->

This does happen if you have multiple namespaces inside your Foundry instance.

Namespaces are parents of Projects see the docs here for namespaces: [https://www.palantir.com/docs/foundry/security/orgs-and-namespaces/#namespaces](https://www.palantir.com/docs/foundry/security/orgs-and-namespaces/#namespaces)

Namespaces are supposed to act as a harsher delineation than projects to prevent accidentally moving data/resources. Most enrollments will only have one namespace. This is why simple moving of resources is not possible using the UI is not possible.

You can still move datasets by pulling it via an identity transform from one namespace to another, but it’s an involved operation so it’s ensured that you do want to share it between different namespaces.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-17T17:44:12.300Z updated=2024-04-18T14:39:58.892Z -->

This error is specific to moving between namespaces that are configured with different file systems in their Namespace Settings, which usually occurs for namespaces that are owned by different Enrollments (or, for some older Enrollments, also different Organizations within the Enrollment). It is possible to move resources between projects in different namespaces if they have the same file system.

If an identity transform is not feasible here, you can also copy the Builder Pipeline or Code Repositories Transform that created the original dataset, and put that copy in the destination project so it outputs the dataset there. You can then replace all usages of the old dataset with the new one.
