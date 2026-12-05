---
title: "Can i copy a file within a transforms FileSystem?"
source_url: "https://community.palantir.com/t/1691"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f89309450a78cc0dff7dffe5113fc75d5e1243c924050cca8b5bd6b8ce2ebe8d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Can i copy a file within a transforms FileSystem?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-30T15:31:38.988Z updated=2024-10-30T15:33:25.368Z -->

Can i use filesystem operations to duplicate data within my dataset, but change values in columns that are encoded into the file path?

For example, copy the data in file “example.csv” but change the column `a` from `1` to `0`.

[![Screenshot 2024-10-30 at 16.31.16](https://canada1.discourse-cdn.com/palantir/optimized/2X/d/d4a3bb1c1e67e677c3b9251c08844ef5773ed5f1_2_690x59.png)Screenshot 2024-10-30 at 16.31.161610×138 16.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/d4a3bb1c1e67e677c3b9251c08844ef5773ed5f1.png)

`spark/a=1/part-00000-7d755da9-bc41-4bad-8faf-7813d3b19454.c000.csv`

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-30T15:33:02.296Z updated=2024-10-30T15:33:02.296Z -->

You can do this using incremental transforms and shutil:

```

@incremental()
@transform(
    output=Output("ri.foundry.main.dataset.f98d00a9-0720-4a58-9722-ea04f40cb11f"),
)
def write_dataset(output):

    def rename_file(file_status, var_name, var_val_before, var_val_after):
        old_path = file_status.path
        with output.filesystem().open(old_path, "rb") as in_parq:
            new_path = old_path.replace(
                'spark/' + var_name + '=' + var_val_before,
                'spark/' + var_name + '=' + var_val_after
            )
            with output.filesystem().open(new_path, "wb") as out_parq:
                log.info(f"renaming {old_path} to {new_path}")
                shutil.copyfileobj(in_parq, out_parq)

    files_df = output.filesystem().files()
    log.info(f"Number of files: {files_df.count()}")
    for file_status in files_df.collect():
        log.info(f"processing path: {file_status.path}")
        rename_file(file_status, 'a', '1', '0')

```
