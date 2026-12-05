---
title: "Can I create an Object Type in an Ontology, with a backing dataset in the non-corresponding namespace?"
source_url: "https://community.palantir.com/t/591"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "02bee5843ba62358639a5b3037252b8d69f7d1cab3e280c370efc26eb7096885"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can I create an Object Type in an Ontology, with a backing dataset in the non-corresponding namespace?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-07-01T11:21:21.634Z updated=2024-07-01T11:21:21.634Z -->

I have multiple organizations, each with their own Ontology. (e.g. `A_namespace`, `A_Ontology`, `B_namespace`, `B_Ontology` …)

I also have a shared namespace and its Ontology, where multiple orgs can collaborate. (e.g. `shared_namespace`, `shared_ontology`)

Can I have a backing dataset stored in a project belonging to `A_namespace` that backs an Object belonging to `shared_ontology` ?

The opposite ?

More generally: Do backing dataset namespace location influences in which Ontology I can create my Objects ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-03T12:47:57.004Z updated=2024-07-03T12:47:57.004Z -->

Hi @user ,

Yes, as of July 2024 you can have a setup with backing dataset stored in a project belonging to `A_namespace` that backs an Object belonging to `shared_ontology`.

In general, no backing dataset namespace location does not restrict your choice of Ontology within which you would create your Object Type.
