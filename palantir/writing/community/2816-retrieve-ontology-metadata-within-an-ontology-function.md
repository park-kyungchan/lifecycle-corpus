---
title: "Retrieve ontology metadata within an ontology function"
source_url: "https://community.palantir.com/t/2816"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "910361a7a266d861f3b3150db79442c1415ae1151033f24bb610802ac538e4f2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# Retrieve ontology metadata within an ontology function

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-07T13:58:26.873Z updated=2025-02-07T14:00:39.804Z -->

Within a typescript function, is there any way to retrieve information about the parent ontology e.g. ontology rid, display name or api name?

For background, we have a typescript ontology function that will be deployed to multiple ontologies using Marketplace. Within that function, we will be generating certain string IDs that need to include prefixes based on the ontology in which the function runs. We could have a configuration file in each ontology that contains the prefix, but being able to read in the ontology details would avoid that dependency.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-02-07T20:46:22.619Z updated=2025-02-07T20:46:22.619Z -->

Just a thought - I wonder if you use the new TS ontology function if this is possible to access via the OSDK

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2025-02-25T19:47:10.319Z updated=2025-02-25T19:47:10.319Z -->

[![Screenshot 2025-02-25 at 2.41.06 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/80aa08b6c985c72b8c93ab85fc4c9087f6b2e046_2_690x341.png)Screenshot 2025-02-25 at 2.41.06 PM1756×868 66.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/80aa08b6c985c72b8c93ab85fc4c9087f6b2e046.png)

I can’t seem to find documentation but when I bootstrap a new repository I see the typescript v2 option that allows for me to leverage the OSDK direction in typescript functions.

Python functions by default use the OSDK as well.
