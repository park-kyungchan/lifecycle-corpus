---
title: "Can I display ordered results in Workshop from a Semantic Search function?"
source_url: "https://community.palantir.com/t/235"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8112e183aadcd56df35f5f26367cc8f7ce91cc8babcc0e834d0b91f93a606305"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can I display ordered results in Workshop from a Semantic Search function?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-05-16T06:35:57.379Z updated=2024-05-16T06:35:57.379Z -->

I’m having a workflow where I perform a semantic search across my objects. My user inputs a query, this query is converted to an embedding, which then serves as basis for the “closest matches” of Object instances.

In workshop, I display the list of “N best matches” but … the list is not ordered.

Can I display ordered result ? Can I show how much each result is matching (the distance value) ?

I would like my users to focus on the best matches first.

See [https://www.palantir.com/docs/foundry/functions/using-palantir-provided-models-to-create-a-semantic-search-workflow/](https://www.palantir.com/docs/foundry/functions/using-palantir-provided-models-to-create-a-semantic-search-workflow/)

See [https://www.palantir.com/docs/foundry/functions/using-custom-models-to-create-a-semantic-search-workflow/](https://www.palantir.com/docs/foundry/functions/using-custom-models-to-create-a-semantic-search-workflow/)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-16T17:41:54.160Z updated=2024-05-16T17:42:21.377Z -->

Hey!,

You can display ordered results in workshop by calculating a “similarity” score using functions similar to the one created for the semantic search workflow and then using that to sort the results

Here’s an example

```
@Function()
    public async queryRelevance(
        yourObjects: ObjectSet<YOUR OBJECT TYPE>, 
        query: string
        ): Promise<FunctionsMap<YOUR OBJECT TYPE, Double>> {
            const map = new FunctionsMap<YOUR OBJECT TYPE, Double>();
            // Return empty map if no query
            if (query.length < 1 || yourObjects === null) {
                return map;
            }
            // Embed the current query
            const embedding = await TextEmbeddingAda_002.createEmbeddings({inputs: [query]}).then(q => q.embeddings[0]);;
            
            yourObjects.all().forEach(o => {
                const relevanceScore = MyFunctions.dotProduct(embedding, o.objectEmbeddings! as number[])
                map.set(o, relevanceScore)
            }

            );
        return map;
    }```
```
