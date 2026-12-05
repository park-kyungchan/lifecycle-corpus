---
title: "Can I list markings in a code repository transform?"
source_url: "https://community.palantir.com/t/587"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0e871caccecc5f1043341a0c756f7910aab1b9e2e10b8d969e7fa919238d9fbe"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can I list markings in a code repository transform?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-07-01T11:03:11.863Z updated=2024-07-01T11:03:11.863Z -->

I’m processing data that multiple other teams are collaborating on upstream.

I have no visibility over what the other teams are doing and it happened that new markings were put in the input data and propagated through the pipeline, hence making my output inaccessible.

Is it possible to access the list of Markings applied on my input dataset in code repository, so that I will fail the build if new (unexpected) Markings are applied ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-07-04T10:31:08.943Z updated=2024-07-04T10:31:08.943Z -->

Hi Vincent,

If the requirement is to define a list of allowed markings such that you prevent markings not included in that list coming in from upstream Projects, there is functionality that allows you to do that. I should also note that the inverse is also possible; that being defining a specific list of prohibited markings that are not allowed in a Project. This functionality will work for the use case you are describing assuming the upstream dependencies are coming from another project.

You can find out more about this functionality [here](https://www.palantir.com/docs/foundry/security/project-constraints/).
