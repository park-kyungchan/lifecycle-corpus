---
title: "What version of the documentation does AIP Assist access?"
source_url: "https://community.palantir.com/t/1922"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "781ea598f75e415089197eed5bc27500545fd87e726570a1265db48a191f6725"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# What version of the documentation does AIP Assist access?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-19T03:36:17.044Z updated=2024-11-19T03:36:17.044Z -->

When I query AIP Assist, does it search documentation (public documentation? in-platform mirror?) in real-time, or does it use a corpus of documentation that it was trained on which may not be up-to-date? If the latter, how do I know when was the latest time that AIP Assist’s corpus was refreshed?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-10T04:32:13.894Z updated=2024-12-10T04:32:13.894Z -->

The answer varies slightly based on the documentation in question as well as the AIP Assist mode selected. For preconfigured AIP Assist modes (AIP Assist, Documentation Assist, or Developer Assist) the standard documentation content (which is managed by Palantir) is re-indexed regularly so is a near real-time mirror.

And then any updates in Custom Documentation ([published / registered with AIP Assist via a Documentation Code Repository or Notepad documents](https://www.palantir.com/docs/foundry/assist/adding-documentation-to-aip-assist)) are automatically propagated and updated in AIP Assist’s index for each of the preconfigured Modes (for instances where the custom content has been added to the search context of AIP Assist via Control Panel) as well as AIP Assist Agents.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-12-10T10:31:26.693Z updated=2024-12-10T10:32:00.541Z -->

> For preconfigured AIP Assist modes (AIP Assist, Documentation Assist, or Developer Assist) the standard documentation content (which is managed by Palantir) is re-indexed regularly so is a near real-time mirror.

Gotcha! As a follow-up clarification - does this re-indexing coincide with the propagation of the latest docs to Foundry environment documentation mirrors (which per [https://community.palantir.com/t/which-are-more-up-to-date-www-palantir-com-docs-foundry-or-my-enrollment-domain-docs-foundry/1921/2](https://community.palantir.com/t/which-are-more-up-to-date-www-palantir-com-docs-foundry-or-my-enrollment-domain-docs-foundry/1921/2) typically takes a few days relative to palantir.com), or is it a totally independent thing that happens on its own schedule? If the latter, does “near real-time” mean “on the order of days” or “on the order of hours/minutes” relative to the pushing of an update to palantir.com?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-12-12T16:43:40.946Z updated=2024-12-12T16:43:40.946Z -->

Great followup question. The reindexing (for AIP Assist) is independent of the propagation of new content to the the documentation mirrors but it is on a very similar timeline as it takes for updates to hit the in-platform documentation mirrors (per your linked question). So it is on the order of days after the public website and loosely coincides with (on the order of hours to, at most, days) the in-platform documentation mirrors (which is what AIP Assist provides as citations).
