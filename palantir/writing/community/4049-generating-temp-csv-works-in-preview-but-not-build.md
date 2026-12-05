---
title: "Generating temp CSV works in Preview but not Build"
source_url: "https://community.palantir.com/t/4049"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "52a2a6e71eb0ef5a09fcfd60b0b7753e99b40023d64c4e6598178d2d83e7e102"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Generating temp CSV works in Preview but not Build

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-30T10:49:57.237Z updated=2025-05-30T10:49:57.237Z -->

Facing a weird issue - I can generate a temp csv file within a preview but when I try doing this in a build it doesn’t seem to allow it.

The code looks like this:

```
    # Create a temporary directory for CSV processing
    temp_dir = tempfile.mkdtemp()
    temp_csv_path = os.path.join(temp_dir, "temp_csv")    

    df.write.csv(temp_csv_path, header=True, sep="|", emptyValue="")

    # Read the CSV file back into a string
    csv_files = glob.glob(f"{temp_csv_path}/part-*.csv")
    if csv_files:
        with open(csv_files[0], 'r') as file:
            csv_string = file.read()
        # Clean up temporary directory
        shutil.rmtree(temp_dir)
    else:
        csv_string = ""
        message = "No CSV file was generated."
        print(message)
        logger.info(message)
        shutil.rmtree(temp_dir)

```

Then in my logs I get `"No CSV file was generated"` does anyone know the cause of this? Thanks!

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-05-30T15:38:11.579Z updated=2025-05-30T15:38:11.579Z -->

Thank you, I believe you are correct! The workflow was a little convoluted but in summary it was to submit a binary CSV file via FTPS to an external server.

Thanks again for your help!
