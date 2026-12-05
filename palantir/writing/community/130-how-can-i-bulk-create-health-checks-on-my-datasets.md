---
title: "How can I bulk create Health-checks on my datasets?"
source_url: "https://community.palantir.com/t/130"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "95c411690c1b9dc66ed97c2759aae9eefa0a5fd1cb8726dc1f9727cb636f9e09"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I bulk create Health-checks on my datasets?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-19T11:05:54.725Z updated=2024-04-19T11:05:54.725Z -->

I have hundreds of datasets in my pipelines and the developers didn’t create health-checks as they built it. Now I need to create health-checks to monitor the pipeline that is backing our production workflow.

How can I create those health-checks in bulk ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-04-19T11:23:50.429Z updated=2024-04-19T11:25:33.926Z -->

There are multiple means to create [Health-checks](https://www.palantir.com/docs/foundry/data-integration/health-checks/):

- Create them [from the dataset itself](https://www.palantir.com/docs/foundry/data-integration/dataset-preview/#health-tab) in the “health” tab

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/13fcc505153781f7ff140201f4542bb6f845e02b_2_690x296.png)image910×391 95.7 KB](https://canada1.discourse-cdn.com/palantir/original/1X/13fcc505153781f7ff140201f4542bb6f845e02b.png)

- Create them in bulk from Data Lineage : Select all the datasets you want to create health-checks for, right click, “add Health Checks” and configure the health-check there. This will be created on all the selected datasets.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/ef536049828ac85e8497522be65d30567f46a71a_2_690x226.png)image1199×393 28.4 KB](https://canada1.discourse-cdn.com/palantir/original/1X/ef536049828ac85e8497522be65d30567f46a71a.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/0f3d624d59be2bbbe6db0588b425b6bfd54428f1_2_690x304.png)image991×437 26.7 KB](https://canada1.discourse-cdn.com/palantir/original/1X/0f3d624d59be2bbbe6db0588b425b6bfd54428f1.png)

*Tip: You should create a Health-check group or a Monitoring View beforehand, so that you can directly attribute those health-checks to a “central place” you will be able to monitor and get regular digests for.*

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/eb3c2d821ad86a7b475e375ec043a17a1f4edbc2_2_690x447.png)image700×454 28.6 KB](https://canada1.discourse-cdn.com/palantir/original/1X/eb3c2d821ad86a7b475e375ec043a17a1f4edbc2.png)

- Create them from [Monitoring Views](https://www.palantir.com/docs/foundry/maintaining-pipelines/monitoring-views-intro/#monitoring-at-scale): You can create a monitor for a given scope (all those schedules in those projects) and new resources within the scope will be automatic monitored. This ensure that all resources are covered, but as well that future resources will be covered automatically.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/bbc75b37b06a5a116321c5843e6a88aaf70a5400_2_690x363.png)image1492×786 64 KB](https://canada1.discourse-cdn.com/palantir/original/1X/bbc75b37b06a5a116321c5843e6a88aaf70a5400.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/d17fe13c43c5dd62d6699c32de5aee15fc267f90_2_690x111.png)image1482×240 32.8 KB](https://canada1.discourse-cdn.com/palantir/original/1X/d17fe13c43c5dd62d6699c32de5aee15fc267f90.png)

As an alternative to Monitoring Views, you can created [Health-check groups](https://www.palantir.com/docs/foundry/data-health/create-watch-check-group/). Monitoring Views are more recent and might cover more use-cases (namely, automatic coverage of new resources).

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/ba28ad4569ec2b332ffceb6f1f22a50e716bd80b_2_690x234.png)image2068×702 120 KB](https://canada1.discourse-cdn.com/palantir/original/1X/ba28ad4569ec2b332ffceb6f1f22a50e716bd80b.png)

Note: you can as well create health-checks like [Data Expectations](https://www.palantir.com/docs/foundry/pipeline-builder/dataexpectations-overview/) from [Pipeline Builder](https://www.palantir.com/docs/foundry/pipeline-builder/dataexpectations-configure-health-check/), which can then be added to Health-check groups and Monitoring Views.

Most of those methods are [documented here](https://www.palantir.com/docs/foundry/data-health/overview/#health-across-a-pipeline).

*Note: All pictures contain only notional data e.g. pulled from official documentation*
