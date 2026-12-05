---
title: "What are the egress IPs of my Foundry instance?"
source_url: "https://community.palantir.com/t/102"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0f7aa55191a6958225019925b68c4fbf9ea1ca87080e58127e584879f87b9a30"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# What are the egress IPs of my Foundry instance?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-16T17:27:00.872Z updated=2024-04-16T17:27:00.872Z -->

My Foundry instance is connecting to a S3 bucket to source some files.

I need to know which IPs my Foundry instance is using to connect to this S3 bucket so that I can whitelist those IPs on the AWS side.

How do I know which IPs Foundry will be using to “reach out” to AWS ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-04-16T17:57:59.399Z updated=2024-04-16T17:59:22.011Z -->

By default, Foundry uses a Load Balancer behind a set of Public IPs to egress to the Internet. You can find the set of egress IPs corresponding to your Foundry instance in Control Panel under Network Egress → Network Policies tab, by expanding the “What IPs do connections from Foundry come from?” pane. Those IPs won’t change without prior notice.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/ced8bc87e399f238f26b3222d3c385b43c061f6f_2_690x494.png)image1568×1124 137 KB](https://canada1.discourse-cdn.com/palantir/original/1X/ced8bc87e399f238f26b3222d3c385b43c061f6f.png)

You can find out more about configuring network egress in the [documentation](https://www.palantir.com/docs/foundry/administration/configure-egress/).
