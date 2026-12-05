---
title: "Spark 3.5.1 Upgrade"
source_url: "https://community.palantir.com/t/342"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "af032790e57ae4a32d74d5d2b32020dc053e2fed6f5b8993bcb3b39f8f8c3c39"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Spark 3.5.1 Upgrade

---

<!-- post 1 group=Palantirians admin=True moderator=True created=2024-06-05T06:12:21.686Z updated=2024-06-05T06:13:09.942Z -->

## [Spark 3.5.1 Upgrade](https://www.palantir.com/docs/foundry/announcements/2024-05/#spark-351-upgrade)

The version of Spark used in Foundry transforms is being upgraded from 3.4.1 to 3.5.1. This brings a plethora of bug fixes, performance improvements, and new features that can be viewed on the [release page](https://spark.apache.org/releases/spark-release-3-5-1.html). No action is required to enable this upgrade. The transforms runtime versions are managed automatically in the background through adjudication, as per the [transforms versions](https://www.palantir.com/docs/foundry/transforms-common/transforms-versions/) docs.

The [Spark versioning policy](https://spark.apache.org/versioning-policy.html) disallows the introduction of API and behavior changes between minor versions. Any changes are documented in the [migration guide](https://spark.apache.org/docs/latest/migration-guide.html), which has been tested by Palantir to ensure the user experience remains constant.

It is possible for upgrades to affect the performance of pipelines and introduce new bugs. For high-risk jobs, use a [temporary pin](https://www.palantir.com/docs/foundry/code-repositories/module-pinning/) to control the upgrade rollout until you have confirmed the upgrade to be issue-free for your workflows.
