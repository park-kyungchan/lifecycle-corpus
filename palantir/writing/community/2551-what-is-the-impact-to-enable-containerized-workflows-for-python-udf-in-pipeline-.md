---
title: "What is the impact to enable containerized workflows for python udf in pipeline builder"
source_url: "https://community.palantir.com/t/2551"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fae898f625912c47ecfc37a24d025a3a823bf8bc2d11f65b74a6d42c30804ad5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# What is the impact to enable containerized workflows for python udf in pipeline builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-15T15:41:39.547Z updated=2025-01-15T15:52:05.555Z -->

Continuing the discussion from [Pipeline deployment error ‘logic out of date’ with UDFs involved](https://community.palantir.com/t/pipeline-deployment-error-logic-out-of-date-with-udfs-involved/2013):

I faced the issue stated in this previous discussion.

I understood the solution to enable the feature in control panel to make python udf working in pipeline builder however I have few questions:

- what are the potential risk to enable this feature on the enrollment?

- Is there any upside cost associated to this feature enablement ?

- what if I just want to allow python udf but no other docker images, how can I restrict foundry for that only?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-15T15:57:25.420Z updated=2025-01-15T16:00:44.413Z -->

Hi there! Containerized workflows have some software / hardware requirements for your enrollment’s underlying stack. Additionally, there are some security considerations when allowing containerized workflows. For more information, please refer to [our documentation on container governance](https://www.palantir.com/docs/foundry/administration/container-governance).

^ I hope that helps to answer you question for the first two points. On the third, I don’t believe there is a way to restrict Foundry to only allowing python UDFs but no other containerized workflows. As mentioned in the documentation, there are some controls for user-uploaded containers if you wanted to monitor and prevent this sort of workflow.
