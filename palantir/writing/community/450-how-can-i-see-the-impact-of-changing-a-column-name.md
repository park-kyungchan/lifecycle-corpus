---
title: "How can I see the impact of changing a column name?"
source_url: "https://community.palantir.com/t/450"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0eb86de8e38082047ca189f8c99d7a73c399e1ce10bd25b5e6c07a9e64d30739"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How can I see the impact of changing a column name?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-17T20:50:15.972Z updated=2024-06-17T20:50:15.972Z -->

I want to rename a column in my pipeline. I am afraid of the effects of doing this downstream of where i make the change.

How can I learn about how my rename will impact my pipeline?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-17T20:52:18.250Z updated=2024-06-17T20:53:52.546Z -->

The data lineage application is useful for this.

If you select multiple nodes in the data lineage app then the second item in this menu turns to a histogram item.

[![Screenshot 2024-06-17 at 21.30.13](https://canada1.discourse-cdn.com/palantir/optimized/1X/d6383106396b6811e14ad282095f05bb373bd406_2_690x263.png)Screenshot 2024-06-17 at 21.30.131316×502 39.6 KB](https://canada1.discourse-cdn.com/palantir/original/1X/d6383106396b6811e14ad282095f05bb373bd406.png)

You can then look at the “frequent columns” section and click on each row, it will show you which nodes have that column in the main graph. This makes seeing the impact of changing a column name very easy *if* the column doesn’t get renamed (otherwise you have to repeat that process with the new names).

[![Screenshot 2024-06-17 at 21.30.59](https://canada1.discourse-cdn.com/palantir/original/1X/c837211199af99657b5140709fc8c55a0631ef52.png)Screenshot 2024-06-17 at 21.30.59718×270 7.72 KB](https://canada1.discourse-cdn.com/palantir/original/1X/c837211199af99657b5140709fc8c55a0631ef52.png)

Here’s an example of how the graph changes when you select a column:

[![pipeline](https://canada1.discourse-cdn.com/palantir/optimized/1X/d9cde077e86d23d518f38cf34209acaf2498931a_2_690x222.png)pipeline3356×1082 245 KB](https://canada1.discourse-cdn.com/palantir/original/1X/d9cde077e86d23d518f38cf34209acaf2498931a.png)

It’s not fool proof though, some columns might reference that old column name. The only foolproof way to check is to build a pipeline on a branch and see where there are errors.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-18T13:37:25.071Z updated=2024-06-18T13:37:25.071Z -->

Another feature I find useful when making major schema changes like column renames or even just logic changes to existing columns is to use the [Compare](https://www.palantir.com/docs/foundry/data-integration/dataset-preview/#compare) tab under the [Dataset Preview](https://www.palantir.com/docs/foundry/data-integration/dataset-preview/#dataset-preview) UI. This makes it much easier to do a side-by-side comparison of different branches and catch significant changes not just to the schema but also to the column statistics once those are calculated.

Like you said, building your changes on a branch is the recommended way to test them before merging back into the main branch and effecting changes to your production pipelines. You’ll also want to add more in-depth checks like those using the `Compare` tab to catch unforeseen changes downstream that do not produce errors when you run the pipeline on your branch. As an example, an error will not be thrown if you try to [rename a column](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.withColumnRenamed.html) that doesn’t exist in your input. So if you change the name of a column that is itself renamed somewhere in the downstream pipeline, the datasets in the downstream pipeline will now have that column removed.
