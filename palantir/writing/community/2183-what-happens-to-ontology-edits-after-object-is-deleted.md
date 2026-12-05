---
title: "What happens to ontology edits after object is deleted?"
source_url: "https://community.palantir.com/t/2183"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "96e57d82a9c6cef9fb0be57ef55aca3da900b277438f4d8dd7c63a019315a97a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# What happens to ontology edits after object is deleted?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-11T20:47:11.121Z updated=2024-12-11T20:47:11.121Z -->

Assume you have a pipeline producing a backing dataset for an ontology object. What happens to ontology level changes when an object/row disappears from the backing dataset? Say you have some object with id 123

- hour 0: 123 appears in the dataset, is indexed in the ontology, shows up in the UI

- hour 1: user makes some ontology level edits

- hour 2: 123 disappears from the backing dataset, ontology re-indexes, 123 is gone from the UI

- hour 3: 123 re-appears in the backing dataset, ontology re-indexes, 123 is back

Are the changes that occurred in hour 1 back as well, or are they purged as soon as a re-index results in an object no longer existing?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-18T22:53:16.255Z updated=2024-12-18T22:53:16.255Z -->

Found the answer in Foundry docs: https://www.palantir.com/docs/foundry/object-edits/how-edits-applied#resolve-conflicting-user-edits-and-datasource-updates

TL;DR user edits are stored persistently independent of the object, so yes the user edits would still be present when the object reappears.

The table just below ^that anchor link walks through an extensive example that should cover most edge cases.
