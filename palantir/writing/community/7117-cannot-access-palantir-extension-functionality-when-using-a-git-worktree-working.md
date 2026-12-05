---
title: "Cannot access Palantir Extension functionality when using a git worktree working locally in VS Code"
source_url: "https://community.palantir.com/t/7117"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-08-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "33e4b4a88ae076b5f12f8e3bfa1caea26757376e2a4a694e2903ef3a62eee053"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Cannot access Palantir Extension functionality when using a git worktree working locally in VS Code

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-08-17T17:32:45.630Z updated=2026-08-17T17:32:45.630Z -->

I’m working locally in VS code and needed to create a git worktree. While I’m able to access the remote repo to push/pull from my branch, the Palantir extension for VS code can’t access the repository, which means I’m unable to utilize any of the functionality (building, context for ClaudeCode, etc). When I try to open the repository via the Palantir extension, the extension spins. I could attempt to clone the repo again, but that feels further sub-optimal as it will create yet another repo.

Does the Palantir extension support worktrees? If so, what’s the correct workaround?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2026-08-18T11:41:58.150Z updated=2026-08-18T11:41:58.150Z -->

Hello ![:waving_hand:](https://emoji.discourse-cdn.com/apple/waving_hand.png?v=15) As you noticed, the VS Code extension does not currently support git worktrees. The indefinite spinning is of course not ideal, I’ll track a fix for that. I’ll also record this as a feature request for the extension.

Thanks
