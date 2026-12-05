---
title: "Published TS fn to color nodes in Vertex but seeing \"no option\" when trying to select it"
source_url: "https://community.palantir.com/t/301"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9927e107d9a2f1dc52aad49a31ec17b44b3ff4fba583e1e6a5d28b34ba75a4ff"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Published TS fn to color nodes in Vertex but seeing "no option" when trying to select it

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-31T20:04:10.820Z updated=2024-05-31T20:05:39.426Z -->

I’m trying to create a function to back a node coloring style in Vertex. The function works when testing in the Typescript repo, I published it, but I’m not seeing it as an option for the Node’s Layer “Fill Option”.

Btw I’ve created an identical node-coloring function for a different object that works. This one’s almost identical but the input object type is different. In the Vertex Template I’m making, I made sure the input type matches my new one. Any ideas to go about debugging?

Here’s the fn that works:

```
@Function()
    public async NodeColorBasedOnStatus(nodes: Node[]): Promise<FunctionsMap<Node, string>> {
        const map = new FunctionsMap<Node, string>()

        const getStatus = ...;

        nodes.forEach(async (node) => {
            const statuses = await getStatus.status(node)
            const mostRecentStatus: string = statuses[0].statusCategory;

            switch (mostRecentStatus){
                case "Active": {
                    map.set(node, 'active')
                    break;
                }
                case "pending": {
                    map.set(node, 'pending')
                    break;
                }
                case "Category Unknown": {
                    map.set(node, 'unknown')
                    break;
                }
                default: {
                    map.set(node, 'other')
                    break;
                }
            }
        })
        return map
    }

```

Here’s the new one that doesnt appear in Vertex Templates:

```
@Function()
    public async NodeColorBasedOnStatus_2(nodes: Node2[]): Promise<FunctionsMap<Node2, string>> {
        const map = new FunctionsMap<Node2, string>()

        const getStatus = ...;

        nodes.forEach(async (node) => {
            const statuses = await getStatus.status(node)
            const mostRecentStatus = statuses[0].statusCategory;

            switch (mostRecentStatus){
                case "Active": {
                    map.set(node, 'active')
                    break;
                }
                case "pending": {
                    map.set(node, 'pending')
                    break;
                }
                case "Category Unknown": {
                    map.set(node, 'unknown')
                    break;
                }
                case "Pending change": {
                    map.set(node, 'pending change')
                    break;
                }
                case "Pending add": {
                    map.set(node, 'pending add')
                    break;
                }
                case "Pending 2": {
                    map.set(node, 'pending')
                    break;
                }
                default: {
                    map.set(node, 'other')
                    break;
                }
            }
        })
        return map
    }

```

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-31T20:25:57.341Z updated=2024-05-31T20:26:17.107Z -->

I was weirdly able to select the node color function when using the Vertex template in workshop, but not in the template even after refreshing several times. Recreating a new template from scratch worked as well
