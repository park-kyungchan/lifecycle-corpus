---
title: "How to group by on a Relation?"
source_url: "https://community.palantir.com/t/1539"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c76f195e2e3cbddd5bfbbee7b5ac1f54990ec8ce60ae106b8c3878c12dcc7262"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# How to group by on a Relation?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-15T07:00:00.880Z updated=2024-10-15T07:00:18.254Z -->

I have 2 objects: Object A and Object B.

An Ontology relation exists between those 2 object types.

I want to count the number of Object Bs per Object A.

How can I get the number of Object B related to each Object A via function (as I assume I will need a function) ?

*I would like a statement like:*

*allObjectAs.groupBy(a → a.linkToObjectB).count()*

*One incomplete approach:*

*Have the object set of As. Searcharound for the object set of Bs. And then do a statement where we use both sets to filter the sides of the groupBy ?*

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-15T10:05:38.167Z updated=2024-10-15T10:05:38.167Z -->

Do you have a one-to-many or many-to-many link?

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2024-10-15T11:35:15.959Z updated=2024-10-15T11:35:26.756Z -->

In my case, that’s NN.

But we can breakdown with the 3 cases:

- 1<>N

- N<>N

- N<>1

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-10-16T11:54:07.834Z updated=2024-10-16T11:54:34.096Z -->

For 1-to-many (with objectB on the many side), considering that aggregations have a [limit of 10,000 buckets](https://www.palantir.com/docs/foundry/functions/api-object-sets/#computing-aggregations), I would assume you have (or pass as input) fewer than 10,000 objects A. In which case it’s probably fine to just load them all and use their primary keys for filtering Objects B, before doing the aggregation on Object B.

```
  public getCountOfObjectBsPerObjectA(objectSetA: ObjectSet<ObjectTypeA >): Promise<TwoDimensionalAggregation<string, Double>> {
      const objectAIds = objectSetA.all().map(objectA => objectA.primaryKey);
      const countOfObjectBsPerObjectA = Objects.search().objectTypeB().filter(
          objectB => objectB.foreignKey.exactMatch(...objectAIds)
      ).groupBy(
          objectB => objectB.foreignKey.exactValues({maxBuckets: 10_000})
      ).count();
      return countOfObjectBsPerObjectA;
  }

```

For many-to-many links, the objects API has a [`.isPresent()` method for filtering](https://www.palantir.com/docs/foundry/functions/api-object-sets/#filtering) that could eventually help, but I’m not sure that one can currently do any aggregation or filtering based on linked properties, so I don’t see how it could be done without loading everything in memory, like this for instance:

```
  public async getCountOfObjectBsPerObjectA(objectSetA: ObjectSet<ObjectTypeA>): Promise<TwoDimensionalAggregation<string, Double>> {
      const objectAs = objectSetA.all();

      const linkedObjectBs = await Promise.all(objectAs.map(
          objectA => objectA.objectTypeB.allAsync()
      ));

      const bucketsList: {key: string, value: number}[] = [];

      objectAs.forEach(
          (objectA, index) => {
              bucketsList.push({key: objectA.primaryKey, value: linkedObjectBs[index].length});
          }
      );

      return {
          buckets: bucketsList
      };
  }

```
