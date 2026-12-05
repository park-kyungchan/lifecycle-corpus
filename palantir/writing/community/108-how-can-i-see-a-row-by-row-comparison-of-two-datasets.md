---
title: "How can I see a row by row comparison of two datasets?"
source_url: "https://community.palantir.com/t/108"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b9a953144bf58e7cc9fd5a58463ca608572a842ad0ae3b938955a63ce8a0500d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# How can I see a row by row comparison of two datasets?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-17T09:02:36.825Z updated=2024-04-17T09:02:36.825Z -->

Essentially, I have two versions of my dataset: the transaction before my code change, and the transaction after my code change. I want to be sure that my code change hasn’t affected any of the rows, because in theory the logic is exactly the same.

Is there a way to get a row by row diff or comparison of these two dataset?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-18T14:52:15.019Z updated=2024-04-18T14:52:15.019Z -->

Solved! Contour to the rescue! It let’s us do Set maths on the two transactions. We can use the ‘remove rows’ functionality to figure out a difference. Here’s the step by step instructions. *Note**: All the below pictures are on notional and fake data only.*

**1. Create two paths in contour, one with the dataset transaction before, and another with the transaction after.**

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/156915c94364ab065f0382faed5f9e225b83253c_2_690x303.png)image2614×1151 209 KB](https://canada1.discourse-cdn.com/palantir/original/1X/156915c94364ab065f0382faed5f9e225b83253c.png)

**2. Use the multi-column editor on each path to make sure you have the same columns. If there are columns you expect to be different, then deselect these. The remaining columns will be used for the diff comparison.**

**3. Create a new path from your ‘Before’ path.**

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/ad7e08db58fd73343e2aa4acc54b09766d235a54_2_690x213.png)image1220×378 44.7 KB](https://canada1.discourse-cdn.com/palantir/original/1X/ad7e08db58fd73343e2aa4acc54b09766d235a54.png)

**4. Use the union board to subtract the rows in the ‘After’ dataset from the ‘Before’ dataset.**

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/d6da4c5ce7bafbf588f42b20f81e1dbb35b63a71_2_690x226.png)image2706×890 212 KB](https://canada1.discourse-cdn.com/palantir/original/1X/d6da4c5ce7bafbf588f42b20f81e1dbb35b63a71.png)

Also you might want to rename this third path to ‘Before minus after’.

**5. Do the same thing to get After minus Before.**

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/53078ce13eb0c3a7b8b1641a1ff6d93a93f81629_2_690x312.png)image1964×890 57.7 KB](https://canada1.discourse-cdn.com/palantir/original/1X/53078ce13eb0c3a7b8b1641a1ff6d93a93f81629.png)

**6. Create a new path with the union of these two diffs.**

First, create a new path from ‘Before minus After’.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/0848e3c7c1d897870504e3b2f1e5a5af775f8bf3_2_690x312.png)image1964×890 96.9 KB](https://canada1.discourse-cdn.com/palantir/original/1X/0848e3c7c1d897870504e3b2f1e5a5af775f8bf3.png)

Then, use the union board to add the rows from the ‘After minus Before’ path.

This final path should look something like this

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/b6560bdaad17793f19dd8dc35922eb48b1d92766_2_690x342.png)image2612×1296 216 KB](https://canada1.discourse-cdn.com/palantir/original/1X/b6560bdaad17793f19dd8dc35922eb48b1d92766.png)

Make sure you add a final board at the end of the final path to sort by the primary key of your dataset, so that you can see related rows right next to each other.

As you can see, clicking ‘show data’ on the final board reveals an empty dataset. That’s because my ‘text messages - Before’ board and ‘text messages - After’ board are identical and nothing has changes between the two!

Best of luck!

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-05-06T20:06:06.249Z updated=2024-05-06T20:06:58.235Z -->

You could also: create a unique PK for your dataset such that the PK for a row is the same for A and B, and then union anti joins to get your result: (A anti B) U (B anti A). That should give you : all rows that are in A that aren’t in B, and all rows in B that aren’t in A.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-05-08T20:24:51.453Z updated=2024-05-08T20:24:51.453Z -->

The underlying Spark mechanism (that you can utilize in, for example, Transforms) is DataFrame.subtract. For those familiar with SQL, this is effectively EXCEPT DISTINCT on dataframes.
