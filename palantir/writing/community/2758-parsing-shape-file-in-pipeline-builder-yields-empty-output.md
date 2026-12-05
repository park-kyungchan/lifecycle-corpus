---
title: "Parsing Shape File in Pipeline Builder yields empty output"
source_url: "https://community.palantir.com/t/2758"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ec57e1e58c8ecb5287bfd3a53ff6811b0b029ea1b2c5c12271f5d0e6f1103e81"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 8 regular posts); usernames omitted."
---
# Parsing Shape File in Pipeline Builder yields empty output

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-03T15:09:40.827Z updated=2025-02-03T15:09:40.827Z -->

I am trying to parse some shape files with the “Extract Rows from Shapefile” in pipeline builder and I have confirmed the correct EPSG number for source coordinates. Since I don’t have an error message and just see 0 rows, is there any other way to troubleshoot this? Some logs that indicate malformed shape files or other errors?

I am not aware of any row/size limits (and these aren’t particularly big shapefiles). The data was resent after some back and forth, exported from a users GIS data. Could builder be missing start and end markers for this geo data? Otherwise, are there are other tools to troubleshoot?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-02-03T22:49:03.127Z updated=2025-02-03T22:49:03.127Z -->

Thanks - I didn’t receive cpg files, and didn’t ask for them since the prompt states all files will be ignored except .shf, .shx, and .dbf. In total, I have shx/shp/dbf/prj files. Do I need to request other file types?

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-02-03T23:17:01.282Z updated=2025-02-03T23:18:14.435Z -->

Yes, they are all named the same, and they are in an unstructured dataset (and they appear as you show in your screenshot above). I am extracting as a string, the shx/shp/dbf files are hexadecimal rows.

I am comparing this to another instance where I successfully used “Extract Nodes from Shapefile” from a collection of files (hexadecimal) in an unstructured dataset. The largest difference I can see is file size of the shp/shx files. The current files I want to parse are much larger. Is it possible this pipeline builder node would overlook the start/end placeholders and not be able to properly output the geo data as rows?

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2025-02-07T17:38:59.043Z updated=2025-02-07T17:38:59.043Z -->

Thanks - using this code was a success, and it showed that there was also some metadata along with these geo shapes that was causing pipeline builder to show zero rows.

We are able to progress, thanks for sharing those docs.
