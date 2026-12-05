---
title: "Has anyone faced a \"Network transport failure\" while trying to set up a direct connection to snowflake?"
source_url: "https://community.palantir.com/t/268"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "68f1a70899456f9a480b4c804e6e3d3addc6dccfbf12e6e28854848e8a94c6c9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Has anyone faced a "Network transport failure" while trying to set up a direct connection to snowflake?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-24T17:38:27.006Z updated=2024-05-24T17:38:27.006Z -->

I am trying to make a direct connection to snowflake in data connection and get the following error:

```

The explorer command failed to run:
java.lang.Throwable:Network transport failure
com.palantir.conjure.java.dialogue.serde.DefaultClients.block(DefaultClients.java:142)

```

Does anyone have any ideas on how to resolve? Thanks!

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-27T14:47:50.923Z updated=2024-05-27T15:55:46.887Z -->

It is likely that the list of egress policies you have on the source are either not sufficient for your snowflake connection, or are not allowlisted correctly. You should be able to find full stacktrace of the error if you look into the “logs” tab on the source. Please file a support ticket if you continue to run into this issue and the logs are not indicative.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-05-28T17:03:09.996Z updated=2024-05-28T17:03:09.996Z -->

Echoing what @user said.  Errors like this are often the result of egress issues.  Can you verify that you’ve followed these instructions:

[![image](https://canada1.discourse-cdn.com/palantir/original/1X/5f04de00579f83915cd7a50dcc7311e91afda906.png)image697×118 12.4 KB](https://canada1.discourse-cdn.com/palantir/original/1X/5f04de00579f83915cd7a50dcc7311e91afda906.png)

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-07-02T15:52:43.450Z updated=2024-07-02T15:52:43.450Z -->

Yes, using the system allowlist command, we were able to see all egress policies needed and made a successful connection. thanks!
