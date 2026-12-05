---
title: "IBM DB2 Connector with CDC (Debezium)"
source_url: "https://community.palantir.com/t/4197"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1f984797757d8ee9e88651edb969dc01098bea9e0394265d8d63d46df82b505d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# IBM DB2 Connector with CDC (Debezium)

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-12T11:46:26.921Z updated=2025-06-12T11:46:26.921Z -->

We are looking to setup CDC with the DB2 connector via Data Connection Agents and have a few questions regarding the architecture:

1. Once the relevant tables in DB2 are configured for change data capture, a CDC sync can be created in Foundry. This includes setting up the Debezium connector with a Kafka topic, etc. Do all of the Debezium resources get deployed in Foundry, and then the Debezium connector queries the CDC tables in DB2? I.e., nothing needs to be managed/configured on the DB2 side apart from the CDC tables?

2. If the DB2 source is agent-based, do the Debezium resources get deployed on the agent? Are there any configurations available to ensure agent performance isn’t affected for other sources/syncs?

Thanks in advance!
