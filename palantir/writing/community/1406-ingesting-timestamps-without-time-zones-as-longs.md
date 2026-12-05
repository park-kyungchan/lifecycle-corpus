---
title: "Ingesting timestamps without time zones as longs"
source_url: "https://community.palantir.com/t/1406"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0d0850a220ad0ab6933c98887ff35337e67269d67b30b5cb476416213bf912cd"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Ingesting timestamps without time zones as longs

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-30T21:33:05.875Z updated=2024-09-30T21:33:05.875Z -->

Data Connection’s sync configuration page allows the option to convert timestamps without time zones to long (unix time), and the description of the behavior is as follows:

“As a long: timestamps without time zones will be written into Foundry as a long value representing the number of milliseconds from the epoch of 1970-01-01T00:00:00Z. This conversion into a long value assumes the time zone based on the system that the job is running on, and cannot be assumed to be the same as the source system.”

When a user then use a Cast to Timestamp expression on the converted column in Pipeline Builder, the resulting timestamp is in UTC. The user’s expectation is that Cast to Timestamp should instead result in a timestamp in the timezone where the Foundry instance resides - “the system that the job is running on”.

Is this expected behavior? Can someone please clarify “This conversion into a long value assumes the time zone based on the system that the job is running on”?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-01T12:10:49.710Z updated=2024-10-01T12:10:49.710Z -->

> The user’s expectation is that Cast to Timestamp should instead result in a timestamp in the timezone where the Foundry instance resides - “the system that the job is running on”

I disagree with this. Why should a user be expected to know where the AWS/GCP/Azure hosts are running? How could they even be sure that all hosts are within the same timezone? This maybe makes sense in an on-prem paradigm but I don’t think it tracks in the cloud (especially on an MT stack).

In ISO8601, all times are represented as an offset from UTC. If no timezone information is provided the specification allows you to assume ‘local time’, however Foundry has no way to determine the ‘local time’ as a cloud system.

If the user knows the timezone of the machine which produced the timestamp, they should just hard code this manually. In an ideal world, all timestamps should have timezone information.
