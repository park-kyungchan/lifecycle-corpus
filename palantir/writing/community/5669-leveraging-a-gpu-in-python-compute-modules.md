---
title: "Leveraging a GPU in Python Compute Modules"
source_url: "https://community.palantir.com/t/5669"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-12-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f769effb22065dbc23c09ef9272c27f777c27e94089e056ef54db627531cd6cd"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Leveraging a GPU in Python Compute Modules

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-12-12T18:02:05.818Z updated=2025-12-12T18:02:05.818Z -->

We are trying to use GPU libraries for pytorch and cuda on a python compute module. We are trying to detect GPU access in the compute module, but the function to detect ability to use GPU via pytorch is returning false. When I check the lockfile of the repo, it seems like we are running [into this error where the CPU-only packages are installed](https://www.palantir.com/docs/foundry/model-integration/gpu-training/#cpu-only-packages-are-installed-instead-of-gpu-packages). However, the suggested fix in a code workspace is to set the job to run with a GPU directly in the repo, which makes sense for something like a Jupyter notebook. However, with a compute module, you set up the GPU after the container has already been built. Is there a way to force my compute module python repo to compile with the GPU-relevant libraries so that I can leverage the GPU inside my compute module? Any examples for how to use the GPU from within a python compute module?
