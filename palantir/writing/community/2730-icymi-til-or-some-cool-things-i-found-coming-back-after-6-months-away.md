---
title: "ICYMI / TIL - Or some cool things I found coming back after 6 months away"
source_url: "https://community.palantir.com/t/2730"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b79d70c1b97e7f7cb0979c56b9cb2bf465fbf00f82fa18f878299dd492edfbab"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 6 regular posts); usernames omitted."
---
# ICYMI / TIL - Or some cool things I found coming back after 6 months away

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-01-31T19:36:21.533Z updated=2025-04-15T19:55:15.724Z -->

I’m back building in Foundry after parental leave and thought I’d share 4 small quality of life improvements (well 3 that I think are fairly new and one old favorite) in the spirit of things I noticed that people might have missed too. I’d love to hear about any similar “discoveries” folks have made in the last 6 months (or again, old oft-overlooked favorites)!?

The first three things I noticed were while helping refactor a colleague’s Workshop app. In no particular order:

**Easy Workshop Headers**

You can now easily add a Header to any widget from the layout bar - soooo so nice for easily and quickly adding affordances or creating a little menu bar above an already-in-place widget. Bonus tip: Try using the **Leading Text** configuration on the `Header` type…header (as opposed to the default `Subheader`) for an additional text layer with less visual weight. You can even completely delete the primary title. I find it really useful in making clean section layouts or mini-labels for specific widget clusters.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/d/dc62d545f8c4b88dc6c6a5d055b68881d8177556_2_690x339.png)image1402×690 34.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/dc62d545f8c4b88dc6c6a5d055b68881d8177556.png)

**Compact Filter List Pills layout**

There’s a new compact “pills” layout option for the filter list. I think it’s even cleaner than the existing Exploration Filter Pills for simple inline filtering; pairs really nicely with the Filter List for lightweight filtering. Bonus that it has a really nice configuration for setting up a default filter *on linked object properties* that let’s you present it to the user without making it obvious it’s on a linked object type; when setting it up change from **Grouped** to **Inline** for the linked object filter `Display Properties` config.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/b3ce0e1172f54eb64a0c7fa3ce5ed3ad260bd891_2_449x500.png)image788×876 48 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/b3ce0e1172f54eb64a0c7fa3ce5ed3ad260bd891.png)

**Inline Object List Sorting Affordance**

There’s now a way for users to specify sorting in an object list without enabling the weird built-in list header!! This always caused awkward layouts for me and now, if you turn on `Enable user sorting` and leave off `Show header`, there’s a nice little hover affordance in the lower right of the list that pops up a dedicated modal for the user to manage their sort preferences.

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/3/3fc804acf9aed252349d3bbffea640fd5a6971d0.png)image586×588 30.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3fc804acf9aed252349d3bbffea640fd5a6971d0.png)

**Secret Data Lineage Presentation Mode**

And finally, one that I was reminded of from a another post on the community: Data Lineage has an undocumented “Presentation” mode that you can flip on under the small ![:gear:](https://emoji.discourse-cdn.com/apple/gear.png?v=14) `User settings` in the upper right corner. With this you can create snapshots of your lineage view in various configurations and save them as an ordered presentation.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/d/d8c968c021563dfa18eb375ab4fa25e770f88af5_2_690x254.png)image760×280 20.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/d8c968c021563dfa18eb375ab4fa25e770f88af5.png)

Maybe you already knew about all of these, but maybe you missed them too? If this is useful I’ll share more as I come across them and would love to learn from everyone else’s hidden gem / overlooked favorite features across the platform.

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-02-02T21:06:54.046Z updated=2025-02-02T21:07:02.920Z -->

Thanks - glad it’s a helpful format. I would love to make little videos here - I actually made one while taking the screenshots and then realized we can’t post GIFs or video files. Chatting with the moderators to see if we can change that or if I can find an easy place to post them and link/embed.

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2025-02-03T13:24:01.570Z updated=2025-02-03T13:24:01.570Z -->

[TIL]

**Pipeline file tree** organization in pipeline builder.

You can group nodes into a Folder (and have nested sub-folders) to organize large data pipelines. Under the ![:eye:](https://emoji.discourse-cdn.com/apple/eye.png?v=12) icon, you can then toggle a few visibility modes to quickly pare down the complexity on the graph view to something manageable.

As a bonus, this frees up using the node colors to represent another dimension (i.e. maybe some code for the type of transforms in that node, or maybe some sense of pipeline “stage”) rather than being shoehorned into providing the organizing structure (because you can collapse-nodes-by-color), which is how I’d always previously used it.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/d/dfa6276309e97c0fd737fe7c68dc112cc6120d40_2_690x340.png)image858×424 64.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/dfa6276309e97c0fd737fe7c68dc112cc6120d40.png)

---

<!-- post 5 group=Palantirians admin=False moderator=True created=2025-02-10T09:55:17.099Z updated=2025-02-10T09:55:17.099Z -->

**Resizable Sections in Workshop**

When I saw this on the recap of Workshop 2024 features I immediately went and refactored a few apps that have conditional side panels to make them flexible for the user to drag them wider or smaller.

This seems especially helpful for the super common “inbox” view where the user transitions from scanning the context in a list or table in one panel to looking at the details of a single selection in an adjacent panel. Giving the user more control than just expanding or collapsing the list, so that they can, for instance, drag it wider to more easily review, seems like a great bit of polish.

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/b/b3998412b1e3364895cad4bc108808ac69a6e1ef.png)image658×410 18.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/b3998412b1e3364895cad4bc108808ac69a6e1ef.png)

---

<!-- post 6 group=Palantirians admin=False moderator=True created=2025-03-11T19:43:20.233Z updated=2025-03-11T19:43:20.233Z -->

**[Object References](https://www.palantir.com/docs/foundry/workshop/widgets-markdown#object-references-in-the-markdown-widget) in Markdown Widget**

Had a chance to reach for this feature on a recent build and was reminded of one of my favorite patterns: building a “metadata string” to put in an section header using object references.

Say I’ve, hypothetically, got an ontology product announcements and in the object view I have info about the author, the product, the date etc. I could pull all these out into separate variables and then use a metric card to show each, or I could write a little function that takes in the core announcement object, grabs the linked user and product object, and builds a little string using the object reference syntax. Then I can wire up an event to, for instance, open a sidebar list showing the embedded communications overview module for the given product or show a sidebar with all the users other authored content.

Another place I find this super useful is making very compact interactive lists. So imagine I have a string array of “tags” (foreign keys to a Tag object type) for each announcement and I want an interaction to click a tag and view all the other content with that tag:

```
@Function()
    public enrichedTagMetadataString(tags: Tag[]): string {
        const tagsList = tags.map(t => `:objectreference[${t.tag}]{objectType="tag" primaryKey="${t.tag}"}`)

         return tagsList.join(" | ");
    }

```
