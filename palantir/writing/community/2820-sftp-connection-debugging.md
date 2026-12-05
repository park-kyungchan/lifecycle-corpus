---
title: "SFTP Connection Debugging"
source_url: "https://community.palantir.com/t/2820"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f64a3675a1ac6c1ffb951b39a9a82e58a3a01d30f45e8b5ed73f856774a1f5a2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# SFTP Connection Debugging

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-02-07T15:47:06.495Z updated=2025-02-07T15:47:06.495Z -->

I am trying to connect to an SFTP source via an agent. I initially was getting an authentication error, but now I have confirmed my auth set up (username, private key) and am getting this error: `com.palantir.magritte.plugin.sftp.SftpClientException:Borrowing connection for ls failed: {exception message=java.io.IOException: inputstream is closed, path=/<my_path>` I turned on logs and turned off the host key. However, I can’t seem to see the logs in the data connection app for my agent.

I am wondering what are the best steps for debugging this further or to finding the logs?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-02-07T16:31:54.954Z updated=2025-02-07T16:31:54.954Z -->

It ended up being an issue with the username. I still never figured out how to get logs, but would be nice if we could more clearly pass back the sftp error.
