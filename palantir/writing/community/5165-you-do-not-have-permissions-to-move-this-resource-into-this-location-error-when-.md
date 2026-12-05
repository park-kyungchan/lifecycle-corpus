---
title: "\"You do not have permissions to move this resource into this location\" error when moving a workshop module I own across projects"
source_url: "https://community.palantir.com/t/5165"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "31dca51f58c2bb93f9575a51afbe22facf35a093d980e4119ccbbe4f58b14e1f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# "You do not have permissions to move this resource into this location" error when moving a workshop module I own across projects

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-10-03T01:04:06.051Z updated=2025-10-03T01:04:06.051Z -->

Per the title,  I am trying to move a workshop module (that I’m the owner of) into another project.

Specifically, I duplicated a module created by another person in their project which I have edit access to, then I encounter this error when attempting to move the module into my personal project, which has equivalent permissions to the source project.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2026-04-17T16:29:11.976Z updated=2026-04-17T16:29:11.976Z -->

Moving a module to your project requires two things: Editor or Owner on the destination (Viewer isn’t enough), and your destination project needs to reference the upstream resources the module depends on.

**What’s blocking you:**

When you move a Workshop module between projects, Foundry checks:

1. 

**Your role on the destination project** — must be Editor or Owner. Viewer can’t import resources.

2. 

**Reference chain** — the module references Ontology types, datasets, Functions, etc. from the source project. Your destination project needs visibility into those upstream resources.

Since you duplicated the module, it carries all the source project’s dependencies. Moving it means your project needs to be able to see those upstream resources.

**To fix:**

1. 

Confirm you have **Editor or Owner** on the destination project (not Viewer).

2. 

**Add references** in your destination project to the upstream resources — datasets, Ontology types, Functions from the source. You need at least Viewer on the source project to create these references.

3. 

Retry the move.

**Two caveats:**

- 

**“Your files” doesn’t support references.** If you’re moving to personal space instead of a Project, Foundry blocks upstream references by design. Move it into an actual Project instead.

- 

**Markings and Organization restrictions** — if the source project has these mandatory controls on its resources, you need to satisfy them regardless of your role. If you’re stuck here, a platform admin should be able to help.

**Docs:** [Projects & roles](https://www.palantir.com/docs/foundry/administration/projects-roles) — permissions model, references, and resource movement
