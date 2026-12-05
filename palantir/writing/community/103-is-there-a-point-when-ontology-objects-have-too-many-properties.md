---
title: "Is there a point when Ontology Objects have too many properties?"
source_url: "https://community.palantir.com/t/103"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e4282f3b059377fa04b5459418d0c03efd7cded1c9f09dee6b517fda22811577"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Is there a point when Ontology Objects have too many properties?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-16T18:21:45.353Z updated=2024-04-16T18:21:45.353Z -->

We have many large objects, and want to confirm if there is a point where we should split out ontology objects into parts versus adding more properties into one

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-04-16T18:35:52.326Z updated=2024-04-16T18:35:52.326Z -->

Hey Raj! the limit is 2,000 properties for OSV2

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-16T22:35:55.935Z updated=2024-04-16T22:35:55.935Z -->

One more aspect to think about, in addition to the OSv2 limit, is usability and legibility of your ontology, and when does it become hard to manage an object that has too many properties to scroll through.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-04-17T14:06:07.065Z updated=2024-04-17T14:07:24.306Z -->

hey @user @user ! Thanks for your responses ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=12)

I’m also curious to know how the number of properties in an ObjectSet would affect things like rendering visualizations (/aggregations) in Workshop, such as with an embedded Quiver dashboard…

e.g. If i have a Quiver Vega plot embedded in a Workshop module → when I pass in an objectSet of 100k Objects to the widget, do all 2k properties get loaded into memory for each object (i.e. 200m in total)? Or do only the “relevant properties” for the aggregation/visualization get loaded? (This could be as few as 2-3 properties per object → or 2-300k in total)

“memory” here being either the browser, or any back-end service memory

Depending on which approach the platform takes, I guess the performance implications of Workshop modules could be significant
