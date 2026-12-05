---
title: "How can I reuse my Conda environment in Code Workspaces?"
source_url: "https://community.palantir.com/t/146"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e3ff135f5667ab63c2cd60b3cf53252338cd25cda9a9f19a48fa65986964cab0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 5 regular posts); usernames omitted."
---
# How can I reuse my Conda environment in Code Workspaces?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-23T15:28:56.417Z updated=2024-04-23T15:28:56.417Z -->

My Code Workspace setup (jupyter) depends on a large number of external libraries. At the moment, these libraries have to be installed into my environment every time I start it up. Is there a way to freeze the conda environment so I can reuse it?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-23T22:20:43.096Z updated=2024-04-23T22:20:43.096Z -->

Today, your Conda environment will be persisted across sessions so long as it is saved to a checkpoint (see [https://www.palantir.com/docs/foundry/code-workspaces/getting-started/#checkpoints](https://www.palantir.com/docs/foundry/code-workspaces/getting-started/#checkpoints) for more on checkpoints). In particular, conda environments are typically stored in `/home/user/envs` by default - this folder is restored with your checkpoint.

It’s worth noting some caveats with checkpoints:

- They are deleted after 30 days

- If a checkpoint is not selected when “restarting” your workspace, then a checkpoint will not be loaded, and your Conda environment not restored. So restoring the checkpoint with your environment is key.

- Historical checkpoints can be restored:

![image](https://canada1.discourse-cdn.com/palantir/original/1X/b025733dfb2d9e32a1b7a4c4e4a7655f58fa7a64.png)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-26T10:21:43.363Z updated=2024-04-26T10:21:43.363Z -->

Hello,

By restoring historical checkpoints, do you mean “un-deleting” checkpoints that are older than 30 days?

Best,

Aron

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-05-03T11:52:39.030Z updated=2024-05-03T11:52:39.030Z -->

Hello,

When I install packages (with the script put in my clipboard by the code workspaces package selector), I don’t end up with a /home/user/envs directory… at least not one I could find. As a result, the environment isn’t actually restored.

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-05-07T00:21:58.795Z updated=2024-05-07T00:21:58.795Z -->

By “restoring historical checkpoints” I mean selecting a checkpoint that is still available to you within the 30 day time limit. The 30 day retention window is not bypassable at the moment.

To persist an environment in `/home/user/envs`, you’d have to create a new mamba environment, e.g. by executing `mamba create -n my_env <list of packages>` in a terminal. Environments created this way will be stored in `/home/user/envs`. The default conda environment that is shipped with your Jupyter workspace is not persisted in a checkpoint directory, so any modifications made to this environment will not be persisted across sessions.
