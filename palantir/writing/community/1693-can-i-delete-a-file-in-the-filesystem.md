---
title: "Can I delete a file in the FileSystem?"
source_url: "https://community.palantir.com/t/1693"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f0b05ed2677eefe19b9330e1f8d2613b81c2fff534c201abf35dcd6d6584a9c6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 5 regular posts); usernames omitted."
---
# Can I delete a file in the FileSystem?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-30T15:38:28.916Z updated=2024-10-30T15:38:28.916Z -->

I can write a file in the FileSystem like so:

with output.filesystem().open(“example.txt”, “wb”) as new_file:

new_file.write(“example”)

Is it possible to DELETE a file in the output filesystem within an incremental transform?

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2025-07-15T11:32:42.765Z updated=2025-07-15T11:34:18.751Z -->

So, there are a few levels to discuss here:

**“Can I remove the content of a file as part of an incremental transform ?”**

==> Yes. You can just update the file with zero bytes, with the same name (you “overwrite” this file). Except if you are doing specific things (Java Incremental e.g.) then you will have an “UPDATE” transaction added to your output, with this file being overwritten.

*![:warning:](https://emoji.discourse-cdn.com/apple/warning.png?v=14)  This is not preventing access to the old file ! Given you overwritten a file by another, the old file is still accessible in the old transaction. You can access it via the “History” tab or by reverting transactions (on a branch or on master) etc.*

*The goal is rather for this particular file to not “participate” in the current view of the dataset.*

**“Can I have a DELETE transaction as part of an incremental build ?”**

==> This, the answer is no. An incremental transaction will generate an APPEND or UPDATE or SNAPSHOT transaction.

To my knowledge, it is only possible to create a delete transaction programmatically (via API). See https://www.palantir.com/docs/foundry/api/v1/datasets-resources/transactions/create-transaction/

A DELETE transaction will only delete files. You can’t update/append other files.

*Note: Same thing, the old files will still be accessible given they are simply marked as “should not participate in the current view” by the new DELETE transaction.*

**“How can I delete my old files ?”**

==> Retention allows to delete and cleanup old transactions/files/etc. The exact behavior depends on the configuration.

See https://www.palantir.com/docs/foundry/retention/overview

Assuming your use-case is to delete files programmatically per some event: One idea would be to have another transform or function that hits platform APIs to create this “DELETE” transaction programmatically.

However, be aware, that a DELETE transaction will likely trigger a downstream snapshot (an UPDATE transactions, given the current view of the dataset changed and some data “disappeared”)
