---
title: "Can I avoiding mapping an input dataset column during Marketplace deployment?"
source_url: "https://community.palantir.com/t/3968"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3dcb8b95470e077dbc270bdd625543d156ac50e72b8ef2de3a8ca9c947bad3e3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Can I avoiding mapping an input dataset column during Marketplace deployment?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-05-22T12:54:45.632Z updated=2025-05-22T12:54:45.632Z -->

I have a marketplace product. This product has an input that is a Dataset with column “A, B,C”.

On installation of the marketplace product, I provide an input dataset that has only column “A,B”.

Marketplace is throwing an error, as column “C” is not found. However I know that column C is not important for this product. Hence I would like to override this default behavior and force the installation even if this column is not present in the input dataset I provide.

Is it possible to force marketplace to install on an input dataset that is missing a column ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-22T13:42:59.325Z updated=2025-05-22T13:42:59.325Z -->

Hi @user,

There is no way to force Marketplace to install the product without column C. You have two options today:

1. Add column C to your input dataset so that you get a complete input mapping

2. If you’re using Pipeline Builder, you can mark column C as optional in the source pipeline by right clicking on the graph → packaging settings → select input dataset → uncheck column C. You will then need to repackage your DevOps product.

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-05-22T13:44:36.147Z updated=2025-05-22T13:44:36.147Z -->

Thanks for this response !

Is there a way to tag a column as optional if generated from code repository ?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-05-22T13:59:53.056Z updated=2025-05-22T13:59:53.056Z -->

Unfortunately not, this is currently only supported in Pipeline Builder. What you can do as a workaround is put a pipeline that does an identity transform in front of your code repository transform, and mark the column as optional in the pipeline.
