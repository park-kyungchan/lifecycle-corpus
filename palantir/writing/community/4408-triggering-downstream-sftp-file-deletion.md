---
title: "Triggering downstream SFTP file deletion"
source_url: "https://community.palantir.com/t/4408"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "446d833ba8f2e48befdedac20373b4741f626d0f2c352c1f7b352a710935fb46"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Triggering downstream SFTP file deletion

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-07T09:27:30.621Z updated=2025-07-07T09:27:30.621Z -->

I have an agent worker SFTP data source, and would like to run a transform downstream of the ingest that triggers some deletion on SFTP server. However, as I currently understand, we are unable to use the SFTP source in code repos since agent workers do not support code usage + we are also unable to use agent proxy since only supported with REST sources. What is the recommended approach to solve this?
