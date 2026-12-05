---
title: "How can I identify the impacts to downstream dependencies if I make a change to an object type on a branch?"
source_url: "https://community.palantir.com/t/2674"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "333107a1f08813f1574603d6f8f851d1d5f4561aea340d6a01c993126c56a276"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I identify the impacts to downstream dependencies if I make a change to an object type on a branch?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-28T17:19:25.761Z updated=2025-01-28T17:19:25.761Z -->

When I make and save changes to an object type on a Foundry branch, is there a way to see how the changes would impact the object type’s downstream dependencies?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-01-29T11:51:54.185Z updated=2025-01-29T11:51:54.185Z -->

What we recommend right now is to use Foundry’s dependency tools like Data Lineage, Workflow Builder, or the available widgets in Ontology Manager (Action Types, Link Types, Dependents).

For your particular case: if you modify an Object Type on a branch, make sure to check the Action Types and Link Types widgets on the Overview page of this Object Type in Ontology Manager to know what other changes you might have to make to the Ontology. You can make those changes on the same branch. After checking your Ontology dependencies, look at the Dependents widget in the Overview of the Ontology Manager application to check any dependencies in applications that consume the Ontology. If some of those dependencies are Workshop modules, you can test and make changes to those modules on the same branch as your Ontology changes.

If you have Workflow Builder, you could also open this Object Type in Workflow Builder to check all dependencies.

We are looking into integrating Foundry Branching with Data Lineage and Workflow Builder so you can see what was modified on a branch in those applications, and identify what you would need to test/modify as a result of those changes.
