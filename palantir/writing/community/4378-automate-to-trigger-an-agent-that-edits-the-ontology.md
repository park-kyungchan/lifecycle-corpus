---
title: "Automate to trigger an Agent that edits the Ontology"
source_url: "https://community.palantir.com/t/4378"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6d9aa490fc1c1c933a7545f2e1ab82775a0dddd4cac057d1200db6ca1a362ae5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Automate to trigger an Agent that edits the Ontology

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-03T11:19:13.262Z updated=2025-07-03T11:19:13.262Z -->

I have an Agent, that edits the ontology (it calls Actions, etc.).

I want to run this agent regularly, to perform some operation. So, I use Automate to trigger this agent regularly.

Will the agent’s Ontology edits actually be applied ? Do I need to wrap this agent call in an action ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-03T14:07:40.568Z updated=2025-07-03T14:07:40.568Z -->

Hey,

Yes you currently need to trigger the agent via the Action effect in automate, which requires:

- Creating a function-backed action type

- Creating a wrapper `OntologyEditFunction` to back the action type, which calls the agent (there’s an example of this setup in the DevCon demo [here](https://youtu.be/TySnDdKz-DY?si=f_u_YIAHTOdABb_M&t=1218) as a reference)
