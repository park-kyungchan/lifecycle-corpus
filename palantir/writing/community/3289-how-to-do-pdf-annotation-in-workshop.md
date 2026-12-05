---
title: "How to do PDF Annotation in Workshop?"
source_url: "https://community.palantir.com/t/3289"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b1974db681db096e8919b11dbaeebb0f7be35ab0b7a7d0858e91f0cb8bdbe0ea"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to do PDF Annotation in Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-03-25T11:25:23.554Z updated=2025-03-25T11:25:23.554Z -->

I want to, at the same time:

- let my users annotate PDFs

- display annotation computed from a pipeline

- let my users edit/mark computed annotations

I would take the example of PDFs but I might want to do this on pictures too. How can I create annotations and let my users annotate documents ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-03-25T11:42:51.089Z updated=2025-03-25T12:09:42.313Z -->

***Disclaimer: Approaches can be mixed and matched, and other approaches exists. This is not an intent to give an exhaustive list of tutorials of what is possible but rather to give a first view of “how to do things” to start building. Each workflow is different and might required tailored approaches.***

Let’s split the initial ask in two different workflows:

- Workflow 1 - How to compute annotations in a pipeline and display them in Workshop (potentially for edition)

- Workflow 2 - How to let users create new annotations (or edit existing one)

At a high level, the solution looks like the following picture:

1. We store the raw files in a mediaset

2. We process them in a pipeline

3. We create a small ontology (Document and Annotations)

4. We display the Documents and Annotations in Workshop

5. We create/edit annotations via Action on the Ontology

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/9/9d487c220ea07e6da03bbb265876d439f5c828ed_2_690x239.png)image1638×568 86.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/9d487c220ea07e6da03bbb265876d439f5c828ed.png)

## Workflow 1 - How to compute annotations in a pipeline and display them in Workshop (potentially for edition)

For an exhaustive description of this workflow, see here: [https://community.palantir.com/t/how-to-compute-chunks-of-documents-for-workshop-display-e-g-for-annotation-workflows/3291/2](https://community.palantir.com/t/how-to-compute-chunks-of-documents-for-workshop-display-e-g-for-annotation-workflows/3291/2)

## Workflow 2 - How to let users create new annotations (or edit existing one)

Now we want to let our users annotate text or draw bounding boxes on our PDF documents. The workflow could be to capture annotation on PDFs for further pipeline processing, commenting, collaboration, correcting auto-detected layouts, etc.

*Note: This would pretty much be the same on images, except you would use a different Workshop Widget, but which concepts are very similar.*

You can create an additional Object Type called “Annotation” if you want your users to be able to create new annotation (text, areas, or both) on the documents you uploaded.

This annotation Object Type will have different properties, depending on the kind of annotation you want.

All are optional, e.g. if you don’t want the page, you can.

Text annotation

- a bounding box - or of type **Array of string** if it will be used for string/text selection as it will store the bounding box of each line as a stringified json

- text content (type string, which will collect the actual text on the page if any)

- the page number (Integer)

Area annotation

- a bounding box - type **Array of string** but will be filled with only one item, a json stringified

- the page number (Integer)

Hence, creating an object with a “bounding box”, “text content” and “page” should cover all options.

Let’s setup the annotation workflow:

1. Create the Annotation object with “bounding box”, “text content” and “page” properties and a Link to the original Document.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/9/9c498528b8e09f7562095e741902d1a1774ca498_2_690x248.png)image1718×618 73 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/9c498528b8e09f7562095e741902d1a1774ca498.png)

2. On this object, you will need to create an Action, which “Create an Annotation” by creating one instance of this object.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/6f518e2557fa024f44ae934e91f8503709a09b07_2_690x302.png)image2736×1198 173 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6f518e2557fa024f44ae934e91f8503709a09b07.png)

*Note: You can include easily the current timestamp and the user creating the annotation, which are useful for most workflows.*

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/6c573dfd9cdc1677354fb74188f7b41aa3206d60_2_690x164.png)image1966×470 43.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6c573dfd9cdc1677354fb74188f7b41aa3206d60.png)

3. In the PDF Viewer widget, you will now be able to configure the Actions to “create annotations”. You can prefill the parameters of the Action by selecting specific values exposed by the Widget (like Page number, Selection coordinates, Highlighted Text, etc.)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/890211aff94cfd0d4ab5ad408bffa2e105c1e2c7_2_525x500.png)image1972×1878 451 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/890211aff94cfd0d4ab5ad408bffa2e105c1e2c7.png)

Now on text selection, a tooltip will be shown and will trigger the action with the values prefilled.

Note: you can as well disable (non-editable) or hide those prefilled values and only keep what is relevant for the user to fulfill (e.g. “the name” of the annotation, a comment, etc.)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/300f6ea5245329077802885c32680592a29c35aa_2_690x301.png)image2082×910 189 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/300f6ea5245329077802885c32680592a29c35aa.png)

Now, on area selection (once the mode selected top right), the same tooltip will be shown and will allow the user to trigger the action of their choice, for example to annotate an area.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/72c0781dd3077b2c770bc953fd318731d20302e9_2_690x258.png)image2180×816 223 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/72c0781dd3077b2c770bc953fd318731d20302e9.png)

Those annotations are stored as object, and you can display them by following the same instructions as if they would be produced by the pipeline, specifically “**If you have the coordinates of the box of the chunk”.** of [this post](https://community.palantir.com/t/how-to-compute-chunks-of-documents-for-workshop-display-e-g-for-annotation-workflows/3291/2)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/28aaa3cc33d7438eaacddd29ce33aec609946855_2_690x423.jpeg)image1920×1179 208 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/28aaa3cc33d7438eaacddd29ce33aec609946855.jpeg)

Let’s display the annotations produced by our end users. We are in the subcase of “have the coordinates of the box of the chunk” of [this post](https://community.palantir.com/t/how-to-compute-chunks-of-documents-for-workshop-display-e-g-for-annotation-workflows/3291/2).

We configure the PDF Viewer widget by passing the variable containing all the chunks manaually created by our end users, to the widget, and specifying which property of the Object Type contains the bounding box.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/6ab29e600e3fd9c02b6f66ee955cca2ebcc8e09b_2_690x448.png)image2764×1796 579 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6ab29e600e3fd9c02b6f66ee955cca2ebcc8e09b.png)

Alternative: You can also display only the selected bounding box of your choice by passing a “select” variable containing the chunks you want to display (e.g. active or multi-selected chunks).

*Note: You will also obtain a variable containing the “currently selected bounding box”, see arrow in purple on the below picture.*

*Note: You can use this “selected annotation” variable **both way** - to get the selection of the user in the PDF Viewer, but as well to **select a particular bounding box**. Hence you can pass all the chunks to the PDF Viewers, and highlight the one that is currently actively selected in the object list.*

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/9/9cb0377ee6ae85d52ea859cd9d608a12c68bd269_2_690x394.jpeg)image1920×1099 212 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/9cb0377ee6ae85d52ea859cd9d608a12c68bd269.jpeg)

On click on a chunk in the list of chunks, the exact bounding box be drawn on the PDF !

Note: If you want as well the PDF to scroll to the right page, you need to pass the page number in the ”active page“ configuration of the PDF Viewer widget.

1. Create a variable to extract the page of the selected chunk

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/bb10f8c9d43b6b4fdf67a2ee1142f95355e9aeae_2_690x327.png)image1232×584 46.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/bb10f8c9d43b6b4fdf67a2ee1142f95355e9aeae.png)

2. Use this variable to back the “active page number” of the PDF Viewer widget

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/70e40b49d471fff06a8df978fefb3c1bf7456ccf_2_690x365.png)image2818×1492 459 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/70e40b49d471fff06a8df978fefb3c1bf7456ccf.png)

On click on a chunk in the list of chunks, the PDF will be scrolled to the relevant page !

You can now annotate PDF, store the annotation and reuse them elsewhere, as well as leverage show existing ones !
