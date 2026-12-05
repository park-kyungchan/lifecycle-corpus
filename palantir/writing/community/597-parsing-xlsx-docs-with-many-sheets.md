---
title: "Parsing XLSX docs with many sheets"
source_url: "https://community.palantir.com/t/597"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "96d948e3915a451bd107edffae1c096ba9d47a227480e3112189cdbd0a8c5739"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Parsing XLSX docs with many sheets

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-02T03:49:35.511Z updated=2024-07-02T03:49:58.589Z -->

Hi community! I am using Pipeline Builder to parse a raw dataset of XLSX docs with 30+ sheets each. All the sheets have the same schema but the PB native function “EXTRACT ROWS FROM AN EXCEL FILE” only handles one sheet, meaning we have to use 30 transform blocks and then Union the results which is non-performant. Please let me know if there is a better approach anyone is aware of ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=12)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-03T22:41:09.272Z updated=2024-07-03T22:41:09.272Z -->

If you just specify the empty string (which is the default value) for the “sheet” parameter, the parser should do exactly what you want (extract data from all sheets, applying the same schema).

The actual behavior of the sheet parameter is to consider all sheets whose names match a regular expression of the form `.*{sheet_parameter_value}.*`, which is why the empty string works. We should definitely update the parameter’s display name to be more clear!
