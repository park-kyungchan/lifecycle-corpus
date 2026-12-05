---
title: "Can I package resources from a Foundry Branch in a marketplace product via Devops?"
source_url: "https://community.palantir.com/t/4621"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a62f4c1c83e9852d69cf08730ab3dae396be01af290bb09f67ef33a579eaaf5f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Can I package resources from a Foundry Branch in a marketplace product via Devops?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-29T15:28:17.186Z updated=2025-07-29T15:28:17.186Z -->

I want to have a way to publish “hotfixes” to my production projects.

Let’s assume I have 2 projects:

- Dev project

- Prod project

In a git-like environment, I would keep the main branch in the dev project to what is currently in production, while I work on feature on a branch.

Once the features/next “release” is ready, then I would merge it to master to be picked up for the next release on production project.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/65504ebd0c88d705deb3944bb113055e11d21a4c_2_690x367.png)image1067×569 46 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/65504ebd0c88d705deb3944bb113055e11d21a4c.png)

If an issue in production arises by then, I can directly fix the main branch in the dev project, repackage and deploy in production.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/55772aa87b6c45cca49b5d6a034e559edadf9273_2_690x377.png)image1127×617 55.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/55772aa87b6c45cca49b5d6a034e559edadf9273.png)

This works today in Foundry. I can develop in the “dev project” on a branch, once ready, merge to the main branch, package and push to production.

---

Now let’s assume I have 3 projects:

- Dev project

- Test project

- Prod project

**Idea 1**

In that case, I need to:

1. Keep on the main branch of the dev project the version pushed to production

2. Work on new feature on another branch in the dev project

3. Package the branch in a marketplace product and install it in the “test project” for testing

4. If this works well, merge the change from the feature branch of the dev project to the main branch

5. Package from this main and install in both Test and Prod

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/764d44f574df5f300e48477e09d7cb14eb91ea26_2_690x353.png)image1222×626 46.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/764d44f574df5f300e48477e09d7cb14eb91ea26.png)

If a hotfix needs to be applied, I can (most of the time) directly change the main branch of dev, repackage and redeploy to production.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/4396a7800816c36df44b4cd87a45dbaa3efd72b5_2_690x433.png)image1083×681 70.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/4396a7800816c36df44b4cd87a45dbaa3efd72b5.png)

Problem: Marketplace doesn’t seem to support today packaging from branches.

**Idea 2**

In that case, I need to:

1. Work on new feature on a branch in the dev project

2. Once happy with the changes, merge to the main branch of the dev project

3. Package the main branch and install it to Test project

4. Once happy with the changes, re-package from Test project and install to production.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/0cbdd3efa6571ae8fc7e021e988e5649f737a8f3_2_690x247.png)image1351×484 53.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/0cbdd3efa6571ae8fc7e021e988e5649f737a8f3.png)

If a hotfix needs to be applied, I can (at all time) directly redeploy the production version in the “Test project”, do the change, repackage from Test project and install with the hotfix in production.

1. Package the branch in a marketplace product and install it in the “test project” for testing

2. If this works well, merge the change from the feature branch of the dev project to the main branch

3. Package from this main and install in both Test and Prod

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/303061b346f60e9ad8351eb5b81f776eba663988_2_690x380.png)image1145×631 65.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/303061b346f60e9ad8351eb5b81f776eba663988.png)

Two issues there: 1/ I need to repackage from Test, which can be error prone and add friction 2/ I need to keep track of the mapping of versions between the first and the second marketplace product, so that I can reinstall the “latest production-equivalent product” in Test project

---

Are there better approaches available today to support those workflows ?
