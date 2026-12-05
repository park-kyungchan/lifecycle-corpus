---
title: "How can I rollback a transaction?"
source_url: "https://community.palantir.com/t/195"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "984ab847991621c2066825c6cf840d1931cc79271a192a204281eed93a55a1c5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How can I rollback a transaction?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-03T12:46:42.836Z updated=2024-05-03T14:05:32.959Z -->

Hi,

I have a Foundry Transform that is incremental, and reads the previous output to create a new output.

Unfortunately there was an error in my code and I would like to reset my output dataset to a previous transaction so that I can run it again. How can I do this in the platform?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-03T13:17:36.376Z updated=2024-05-03T13:17:36.376Z -->

You could create a `master-backup` branch pointing to the latest transaction on master with [this endpoint](https://www.palantir.com/docs/foundry/api/datasets-resources/branches/create-branch/).

```
curl -X POST \
	-H "Content-type: application/json" \
	-H "Authorization: Bearer $TOKEN" \
	"https://$HOSTNAME/api/v1/datasets/ri.foundry.main.dataset.XXX/branches" \
	-d '{"branchId":"master-backup","transactionRid":"LATEST_TRANSACTION_RID"}'

```

Then you could [delete the master branch](https://www.palantir.com/docs/foundry/api/datasets-resources/branches/delete-branch/) with:

```
curl -X DELETE \
	-H "Authorization: Bearer $TOKEN" \
	"https://$HOSTNAME/api/v1/datasets/ri.foundry.main.dataset.XXX/branches/master"

```

And finally recreate master, pointing to a previous transaction:

```
curl -X POST \
	-H "Content-type: application/json" \
	-H "Authorization: Bearer $TOKEN" \
	"https://$HOSTNAME/api/v1/datasets/ri.foundry.main.dataset.XXX/branches" \
	-d '{"branchId":"master","transactionRid":"PREVIOUS_TRANSACTION_RID"}'

```

The first step may be unneeded, as I don’t think deleting branches deletes the underlying transaction anyway, but then it’s probably better to try with a non-production dataset first.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-07-02T14:24:47.720Z updated=2025-07-02T14:24:47.720Z -->

You should now be able to leverage Data Lineage’s new Pipeline Rollback feature for this:

[https://www.palantir.com/docs/foundry/data-lineage/pipeline-rollback](https://www.palantir.com/docs/foundry/data-lineage/pipeline-rollback)
