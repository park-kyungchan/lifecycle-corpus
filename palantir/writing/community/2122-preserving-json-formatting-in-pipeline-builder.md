---
title: "Preserving JSON formatting in Pipeline Builder"
source_url: "https://community.palantir.com/t/2122"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3aac03b1145eb839c450bdeb1ddb6ffd26476379ad42feb62d3999d03b596ad9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Preserving JSON formatting in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-07T01:21:51.416Z updated=2024-12-07T01:21:51.416Z -->

Hello! Any advice on maintaining JSON formatting (whitespaces, indents, etc) as the JSON moves through various transforms? I care about the visual representation as well as the technical ability of the JSON to parse after it is written to the ontology as an attachment property.

**Context**: In Pipeline Builder, I flattened/tabularized a large JSON as I needed to update/insert into one of the very nested structs. I then wrote this tabular data to a data set which is backing an object type in my ontology. I then access the ontology in code repository to create instances of a new object type, which contains an attachment property that I designated as JSON.

Upon generating and viewing the resulting attached JSON, I noticed that it lost all of the visual formatting that I expected the JSON to have, although it could be parsed. In code repository, I am using `JSON.stringify(combinedjson, null, 2);`. Noting that I tried to custom format the JSON in the code repository and in AIP Logic with no success (failed and not supported, respectively).

Appreciate any prior art or advice on implementing this properly. Thank you!!!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-10T03:55:03.105Z updated=2024-12-10T03:55:03.105Z -->

Hey @user, is your JSON field a struct type in Pipeline Builder? Or a string
