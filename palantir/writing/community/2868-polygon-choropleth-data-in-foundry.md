---
title: "Polygon/Choropleth Data in Foundry"
source_url: "https://community.palantir.com/t/2868"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "54b4da12e7a6ab09f443c59bc31db9d691ba5a519130e73dba7f25ae6e72fe16"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Polygon/Choropleth Data in Foundry

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-02-12T19:26:37.222Z updated=2025-02-12T19:29:04.939Z -->

I’m working on a project that requires integrating data to create polygons/choropleths for each county/state/zip code in the United States. Are there specific data sets or tools available that facilitate this process?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-02-12T19:28:44.644Z updated=2025-02-12T19:28:44.644Z -->

Check out the Foundry Store within Marketplace on your Foundry instance.

For example, the Choropleth Boundary Datasets product provides geometries and metadata for Choropleth Value Types. Using these datasets, you can attach region identifiers to your data that will enable you to generate choropleths in the Map application.

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-02-13T09:58:35.276Z updated=2025-02-13T09:58:35.276Z -->

Also worth broadly checking out the broad guidance on working with [geospatial data in Foundry](https://www.palantir.com/docs/foundry/geospatial/types_of_geospatial_data) to understand how different common geospatial file types and workflows are implemented in Foundry.
