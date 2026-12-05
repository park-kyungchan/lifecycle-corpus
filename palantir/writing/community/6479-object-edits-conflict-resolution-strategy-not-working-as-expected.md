---
title: "Object edits conflict resolution strategy not working as expected"
source_url: "https://community.palantir.com/t/6479"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-04-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fffb64249f0b733d77e1814d04dc3b21b5ab0130acb2e2cc22febd637fed04f4"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Object edits conflict resolution strategy not working as expected

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-04-24T11:31:14.660Z updated=2026-04-24T11:31:14.660Z -->

Hello,

I am trying to understand why a property value is not propagating from my backing dataset to my object type for newly created objects.

I have created a minimal test object with the following backing dataset and properties:

[![Screenshot 2026-04-24 at 13.19.19](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/aa23ad5f952f73d667a7d68dfa04faf0f8cf013c_2_690x78.png)Screenshot 2026-04-24 at 13.19.191886×214 10.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/aa23ad5f952f73d667a7d68dfa04faf0f8cf013c.png)

[![Screenshot 2026-04-24 at 13.19.09](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/7589d11676095e0bfc083332bf0974770fdaf858_2_690x338.png)Screenshot 2026-04-24 at 13.19.091592×780 35.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/7589d11676095e0bfc083332bf0974770fdaf858.png)

Next, I have an action to create new objects of this type — which sets Key and Value 1, but not Value 2:

[![Screenshot 2026-04-24 at 13.20.40](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/460855bbf151e7fb4f9bbe1bbf7712902eb31173_2_690x199.png)Screenshot 2026-04-24 at 13.20.402106×608 30.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/460855bbf151e7fb4f9bbe1bbf7712902eb31173.png)

I executed the action to create a new object:

[![Screenshot 2026-04-24 at 13.25.47](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/e44e5fcb4b49dc647e74c93623779ff5d13ab8e2_2_690x90.png)Screenshot 2026-04-24 at 13.25.472760×362 59.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/e44e5fcb4b49dc647e74c93623779ff5d13ab8e2.png)

Next, I added this row to the backing dataset, with the goal being to populate `Value 2` in my edits-created object:

[![Screenshot 2026-04-24 at 13.23.34](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/1578a07c4a14cb33d3c17adaadf8c1884e05128a_2_690x93.png)Screenshot 2026-04-24 at 13.23.341890×256 15.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/1578a07c4a14cb33d3c17adaadf8c1884e05128a.png)

At this point, what I expect to happen and what actually happens diverges:

- **Expectation:** my object `72ac8812`should have Value 1 of `new object from actions` (because Conflict resolution strategy is set to “Apply user edits”) and Value 2 of `bar` (because this property was never edited)

- **Reality:** the object still has Value 2 of `null` after the dataset synced

My expectation is that the conflict resolution happens by property, so “Value 2” which has never been edited should populate from the dataset.

[![Screenshot 2026-04-24 at 13.28.10](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/e384474b8c749904b6674121431683e0913bf885_2_690x222.png)Screenshot 2026-04-24 at 13.28.102036×656 61.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/e384474b8c749904b6674121431683e0913bf885.png)

Am I missing something, or is this actually expected behaviour? How can I accomplish what I am trying to do, i.e. being able to create objects first and potentially later having them appear in the backing datasets?
