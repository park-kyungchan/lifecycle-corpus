---
title: "Action in AIP Logic - Does triggering a function can trigger an Action?"
source_url: "https://community.palantir.com/t/2442"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "61e3d9d72a6f45479debb55b5cca8468508a01c557511cfc1a3020e6e625534e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Action in AIP Logic - Does triggering a function can trigger an Action?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-01-06T16:19:37.886Z updated=2025-01-06T16:19:37.886Z -->

In an AIP Logic, I want to trigger an Action.

On the right side, I see that “Your Logic function can modify the ontology. To apply these changes, the Logic function needs to be called from an action.” however, given I call an Action in my AIP Logic, maybe that’s not needed ?

Which ones of those below are **actually** recording changes in the Ontology (one or both ?):

- AIP Logic > Calls an Action > Do the edits

- Action > Calls an AIP Logic > Calls an Action > Do the edits

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-06T16:31:26.705Z updated=2025-01-06T16:31:38.496Z -->

> Which ones of those below are **actually** recording changes in the Ontology (one or both ?):

- AIP Logic > Calls an Action > Do the edits

- Action > Calls an AIP Logic > Calls an Action > Do the edits

The second.

Maybe a useful way of thinking about it is the [Logic] function describes the edits that it wants to happen and the action is the thing that actually applies them
