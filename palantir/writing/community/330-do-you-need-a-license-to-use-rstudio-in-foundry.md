---
title: "Do you need a license to use RStudio in Foundry?"
source_url: "https://community.palantir.com/t/330"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "baf677306225b490188237b44435f67b3cbbe7d1b0ec840b7ff7b5e58aa0f968"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (6 of 6 regular posts); usernames omitted."
---
# Do you need a license to use RStudio in Foundry?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-04T10:47:51.445Z updated=2024-06-04T10:47:51.445Z -->

Do you need a license to use RStudio in Foundry or is it readily available?

---

<!-- post 2 group=Palantirians admin=True moderator=True created=2024-06-04T12:13:17.011Z updated=2024-06-04T12:13:46.847Z -->

Hi @user . You’re correct in that you will need a licence from Posit. Full details in the [Admin docs](https://www.palantir.com/docs/foundry/administration/configure-rstudio-license/).

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-04T13:43:44.203Z updated=2024-06-04T13:43:44.203Z -->

Can users use a vanilla R from the terminal interface within Code Workspace?

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2024-06-04T14:02:29.341Z updated=2024-06-04T16:08:35.187Z -->

In order to [use RStudio in Foundry](https://www.palantir.com/docs/foundry/code-workspaces/rstudio/), you need to have a valid license and to [provide this license in Control Panel](https://www.palantir.com/docs/foundry/administration/configure-rstudio-license/).

During the license setup, you will be asked (as of today) to send an email to a specific email adress, which is intended for Palantir and Posit to validate your license.

Once provided and if the license if valid, you will be able to use RStudio in Code Workspace.

You can still [use R - as a language - in Code Workbook](https://www.palantir.com/docs/foundry/code-workbook/r-filesystem/) without license, as the license is about RStudio and not R.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-06-04T14:07:41.896Z updated=2024-06-04T14:07:41.896Z -->

Oh, I meant the plain R and not the paid RStudio.

---

<!-- post 6 group=Palantirians admin=False moderator=True created=2024-06-04T16:07:46.551Z updated=2024-06-04T16:08:48.908Z -->

Corrected my answer !

You are right, you can [use R in Code workbook](https://www.palantir.com/docs/foundry/code-workbook/r-filesystem/) without the RStudio license.
