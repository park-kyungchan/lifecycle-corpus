---
title: "Introducing Hawk for Python package management in Code Repositories"
source_url: "https://community.palantir.com/t/500"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8ae711c6898b270d324b1dbb8fa563fe9534788124b6181c51d6181a83d6d107"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Introducing Hawk for Python package management in Code Repositories

---

<!-- post 1 group=Palantirians admin=True moderator=True created=2024-06-25T06:20:48.124Z updated=2024-06-25T06:20:48.124Z -->

## [Introducing Hawk for Python package management in Code Repositories](https://www.palantir.com/docs/foundry/announcements/#introducing-hawk-for-python-package-management-in-code-repositories)

We are excited to announce Hawk, a new package manager for Python environments. Hawk will be available in Code Repositories on Foundry enrollments in mid-June 2024. It replaces Mamba, which underwent major breaking changes in September 2023, as the default Python package manager in Code Repositories.

Hawk offers enhanced performance and maintainability, ensuring a more efficient and reliable Python environment management experience. Initial tests of Hawk have shown performance improvements of ~25% in checks execution time relative to Mamba when resolving and installing new packages. Additionally, Hawk is built on top of actively maintained libraries, ensuring that the core infrastructure remains up-to-date and secure.

New Python code repositories will begin using Hawk automatically. For existing repositories, you can upgrade the repository by selecting **…** and then selecting **Upgrade**.

[![ihe1](https://canada1.discourse-cdn.com/palantir/optimized/1X/b8a545f0ec0a0b2ec3946b15767e8c1a94e32b9d_2_690x220.png)ihe11112×356 35.4 KB](https://canada1.discourse-cdn.com/palantir/original/1X/b8a545f0ec0a0b2ec3946b15767e8c1a94e32b9d.png)

*Upgrade your Python repositories to the new Hawk environment management system.*

In Python repositories using Hawk, you can view log lines in the **Checks** tab that indicate certain tasks are being executed by Hawk instead of Mamba. For example, you can view the log line `Executing task 'runVersions' with 'HAWK'`.

Hawk is built on top of the open-source library Rattler.
