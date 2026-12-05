---
title: "How can i remove and delete files from a dataset by filename?"
source_url: "https://community.palantir.com/t/3119"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9a931a9014873fc448ffdad6164d080d7859f4a001aad49bc796eef0cdf5b668"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How can i remove and delete files from a dataset by filename?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-11T00:16:47.914Z updated=2025-03-11T00:16:47.914Z -->

I have a dataset with files in it. I want to remove *some* of the files within that dataset, and keep the remaining files in that dataset. Is there a way to remove the data from within a dataset by filename?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-03-11T04:56:21.991Z updated=2025-03-18T04:41:15.209Z -->

You can achieve this with a DELETE transaction, which you can perform either by API call ([https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/files/delete-file/](https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/files/delete-file/)) or from the UI (there is a trash can icon next to each file in the “Files” section of the dataset “Details” tab).

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a530d6ecb31ad4368b1ce0cb3606eeb1b4753ea7_2_690x176.png)image1850×474 42.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a530d6ecb31ad4368b1ce0cb3606eeb1b4753ea7.png)

Note that performing a DELETE transaction in this way will cause issues for downstream incremental transforms (e.g., for the effect on downstream Python incremental transforms, see [https://www.palantir.com/docs/foundry/transforms-python/incremental-reference#append-only-input-changes](https://www.palantir.com/docs/foundry/transforms-python/incremental-reference#append-only-input-changes)). It will likewise cause issues if the dataset itself is updated incrementally via transforms.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-03-11T09:32:50.095Z updated=2025-03-11T09:32:50.095Z -->

```
import requests

def delete_file(stack_url, dataset_rid, file_path, headers, branch_name='master'):
    url = f"https://{stack_url}/api/v2/datasets/{dataset_rid}/files/{file_path}"
    params = {"branchName": branch_name}
    response = requests.delete(url, headers=headers, params=params)
    response.raise_for_status()

def process_files(stack_url, dataset_rid, headers, logical_paths):
    total_success = 0
    failed_files = []

    for file_path in logical_paths:
        try:
            delete_file(stack_url, dataset_rid, file_path, headers)
            print(f"✅ Successfully deleted file: {file_path}")
            total_success += 1
        except requests.HTTPError as e:
            print(f"❌ Error deleting file {file_path}: {e}")
            failed_files.append(file_path)

    print_summary(total_success, failed_files)

def print_summary(total_success, failed_files):
    print("\n📊 Summary:")
    print(f"✅ Total files successfully deleted: {total_success}")
    print(f"❌ Total errors encountered: {len(failed_files)}")
    if failed_files:
        print("❌ Failed files:")
        for file in failed_files:
            print(f"   - {file}")

STACK_URL = <INSERT_STACK_URL>
DATASET_RID = <INSERT_DATASET_RID>
HEADERS = {
    'authorization': 'Bearer <INSERT_TOKEN>',
    'content-type': 'application/json',
}
logical_paths = [
    "file_logical_path.txt",
]

process_files(STACK_URL, DATASET_RID, HEADERS, logical_paths)

```
