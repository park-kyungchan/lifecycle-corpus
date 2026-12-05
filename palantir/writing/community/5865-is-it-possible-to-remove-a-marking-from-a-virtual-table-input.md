---
title: "Is it possible to remove a marking from a virtual table input?"
source_url: "https://community.palantir.com/t/5865"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-01-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "21045a7cf7ce6089d2d144ae293d3f26e47b143f37a88a45c4229f21ca3aeb31"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Is it possible to remove a marking from a virtual table input?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-01-16T20:42:16.666Z updated=2026-01-16T20:42:16.666Z -->

- For example, in Pipeline Builder I produce the `Resultant` dataset after a series of transformations on 3 inputs: `DatasetInput`, `MediaSetInput,` and `VirtualTableInput`.

- VirtualTableInput is associated with `MarkedSource`. `VirtualTableInput` and `MarkedSource` both have `Marking A`.

- Even if I remove `Marking A` in the Pipeline Builder edit view on the `Resultant` output (and redeploy), `Marking A` is still present on the dataset.

Is this because MarkedSource is technically an input to the Resultant dataset (as can be seen in the inputs section of the Dataset App view)? Is there any way to remove Marking A?
