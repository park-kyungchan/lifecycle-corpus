---
title: "How to compute chunks of documents for Workshop display (e.g. for Annotation workflows)?"
source_url: "https://community.palantir.com/t/3291"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f46dab5b2c4ed7c7cd3b09e17a09c6e9bc3a875e7d9999c4c150515c2e147b5f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# How to compute chunks of documents for Workshop display (e.g. for Annotation workflows)?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-03-25T12:02:06.636Z updated=2025-03-25T12:02:06.636Z -->

I want to extract “chunks” of documents, which is useful for many workflows.

For example:

- to display areas of interest over my document, in Workshop.

- To split my documents into pieces, so that I can build a RAG (document retrieival) pipeline on top.

- To extract entities, etc.

How can I do this ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-03-25T12:04:30.928Z updated=2025-11-04T20:23:30.553Z -->

This post makes some references to https://community.palantir.com/t/how-to-do-pdf-annotation-in-workshop/3289/2

# How to compute annotations in a pipeline and display them in Workshop (potentially for edition)

There are many ways to compute “chunks” from PDFs:

- should those be pages ?

- Rectangles of “interest” on pages ?

- Text itself ?

For pictures, this would only be rectangles of “interest” on the images.

## Data Sourcing - Documents upload

There are multiple solutions to source documents:

- Documents can directly be uploaded to a mediaset. See https://www.palantir.com/docs/foundry/data-integration/media-sets

- Documents can be sourced from a source system like Sharepoint and written to a mediaset. See https://www.palantir.com/docs/foundry/available-connectors/sharepoint-online

- A user can as well upload new documents directly from an application like Workshop, by using Action to upload new documents. See https://community.palantir.com/t/how-to-use-an-action-to-upload-images-to-an-object/2864

Here, we will take the easiest example by manually uploading documents in a mediaset

1. Go in a folder or project of your choice

2. Create a mediaset

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a837807580e11190c7e00e8f9ab6223229b805b3_2_690x285.png)image1033×428 31 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a837807580e11190c7e00e8f9ab6223229b805b3.png)

3. Configure the mediaset: Transactional, PDF document type.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/7bd03301d4c1e0f76338a9ee9134df182a2f0dc9_2_667x500.png)image1151×862 63.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/7bd03301d4c1e0f76338a9ee9134df182a2f0dc9.png)

4. Drag and drop your PDF files in the mediaset UI

## Pipeline - Processing

We will want to process those documents, to extract some element of interest.

We need to:

- extract the information we need *e.g. some particular information, like a date or a name; or a particular thing on a picture*

- keep a reference to the original content of the document so that we can show the reference to the end user *e.g. the sentence it came from, the paragraph, the page, a rectangle around the “section” of the document, etc.*

The processing can be divided in multiple stages: preprocessing, text extraction, chunking, entity or information extraction and post-processing. This can happen at multiple granularity: at a whole document level, per page, or per “element” (e.g. extracted by a layout model).

There is a whole diversity of strategies and options to perform this processing. See below picture to have a high level view of it.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/ee8b3d5c564b17b692610b8b9d9e07f428564dc0_2_690x155.jpeg)image1920×434 41.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/ee8b3d5c564b17b692610b8b9d9e07f428564dc0.jpeg)

Zoomed-in:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/6335d9112253a239e11c3c85500d6ed475dc4dd2_2_690x404.png)image2610×1530 455 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6335d9112253a239e11c3c85500d6ed475dc4dd2.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/e3da52bf3895c8580cc3e0e2b8800ffe1c063a81_2_690x444.png)image1690×1088 143 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/e3da52bf3895c8580cc3e0e2b8800ffe1c063a81.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f77fd46125f2d1a169d9600912b889d99558775d_2_689x379.png)image2598×1430 412 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f77fd46125f2d1a169d9600912b889d99558775d.png)

Here we will take a simple example where we have PDF from which we want to extract specific pieces of information statically (e.g. date of the document, who signed the document, presence or absence of an element, etc.) and have a reference of where this is in the document.

We will see two options:

- Option A - the PDFs are digital documents, with a text layer readily available

- Option B - the PDFs are scanned documents, where OCR-ing is required

## Solution A - Digital Documents PDFs - Text based

If the documents are produced digitally, the text can be extract “exactly” (aka, not via OCR). This allows for an exact match during searches in the document. This is the simplest setup.

*Note: this approach might still work even on scanned documents PDFs, as you can still rely on the page number to locate the source of the extracted information. The user will have to locate the extract within the defined page which is sometimes good enough for some workflows.*

The annotation are based on text extracts of the document.

Let’s setup the processing:

1. Create a Pipeline Builder and import the mediaset as input

2. Extract media references as the first step of the pipeline

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/863ea797ce7c5e7cccf28c46bd85d3102133179c_2_690x139.png)image1045×211 28.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/863ea797ce7c5e7cccf28c46bd85d3102133179c.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/6407441f3946d53adf9147ae800a49a9cc6ec0a0_2_690x124.png)image994×179 14.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6407441f3946d53adf9147ae800a49a9cc6ec0a0.png)

3. Output as a dataset to eventually back a “Document” Object Type. The mediaReference column will serve as a pointer from the Object instance to the document it relates to.

4. Add a transform to extract the text of the PDF. The output will be an array, where each cell contains the text of one page. Also add a transform to explode the array into rows, each one representing one page. The page number will be extracted from the index from the array.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/82722c76e67ada375c441b8ac08ae303d90f42c9_2_513x500.png)image1724×1678 206 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/82722c76e67ada375c441b8ac08ae303d90f42c9.png)

5. Add a semantic chunking step - the goal here is to ask an LLM to split each page into N chunks that are semantically consistent. We do so by using the below prompt.

*Note: Try multiple models !*

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/0ed0dc71b50b46d1413b9f670ac67e374d26f2a3_2_647x500.png)image1876×1448 255 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/0ed0dc71b50b46d1413b9f670ac67e374d26f2a3.png)

```
Split the text in semantically coherent sections, these sections semantically have a start and end, and speak about one topic.  
These chunks MUST contain all of the text from the topic and can span multiple lines. Section headers are useful references for chunking.
When the topic changes, the chunk changes as well.
A corresponding question/answer pair should be included in the same chunk.
Different Question/answers pairs should be chunked in different chunks, as its semantically different. 

Create these "chunks" by adding "<CHUNK_BREAK>" (no spaces) into the text as a chunk delimiter.  Do not change anything else in the provided text. Do not remove the <page_number> delimiter.
If you see a new line in text, keep the \n character. Do not change a single character of the provided text.

```

1. 

We now split each pages into its different chunks, by splitting on the character we introduced, exploding the array and extracting both the content and the position of each chunk within the page. We as well filter out empty chunks as those would not be useful.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/71488df7f2cf871a1945a6185eb759503a3f6e21_2_457x500.png)image1562×1706 197 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/71488df7f2cf871a1945a6185eb759503a3f6e21.png)

2. 

We can now process each chunk, for example to extract entities or information that is relevant for our use-case to generate annotations we can display.

*Note: We can do much more with those chunks, like validating the LLM didn’t alter the text, generate titles, extract information and aggregate back at document level, first validate which chunks contain this information, etc.*

*Note: Those chunks are very useful and can be used for other workflows, like RAG pipelines, by creating embedding vectors etc. which can easily be done in Pipeline Builder but out of scope for this tutorial.*

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/3bf62ca43f2c18904d37802b1862fd30dca62eee_2_591x500.png)image1370×1158 111 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3bf62ca43f2c18904d37802b1862fd30dca62eee.png)

```
You are a tool for <industry> which extract information from <type of documents> 
        You are looking for <type of information>, these are <description>
        
        Your goal is to parse the following page text into an array of JSON structs where every entry contains the following fields:
        - <key>: <description of what to extract, format, type>
        - <key>: <description of what to extract, format, type>
        - <key>: <description of what to extract, format, type>
        
        If the text doesn't contain an a <type of information> return null
        The output should be a valid JSON (without \n or or other escaping)

```

1. We will need to post-process the output, to extract it in a easily readable format. We filter out chunks that did not have this information, we explode the found information (e.g. if one chunk contains a table, you might have multiple hits, hence the array), you parse out the json keys and flatten it in columns, and we finally generate a primary key.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/c5ce58c632c7d4c97df6d4e80b84f451808c2873_2_441x500.png)image1476×1672 177 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/c5ce58c632c7d4c97df6d4e80b84f451808c2873.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f0529ff411a91641910832eaef33aa5756bd6f83_2_479x500.png)image1472×1534 137 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f0529ff411a91641910832eaef33aa5756bd6f83.png)

At this stage, we obtained

- a dataset containing “the document references”

- a dataset containing chunks (aka “pieces of the document”), with the page they belong to, their content, and with a reference to the document they belong to

- a dataset containing elements we wanted to extract, with a reference to the chunk it was extracted from

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/15691e1d0a62923fb8d211324c965e71a17992dd_2_690x72.png)image2568×268 42.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/15691e1d0a62923fb8d211324c965e71a17992dd.png)

### Solution B - Scanned Documents PDFs

If the document are not digital (aka, no text layer exists in the PDF), it is possible to use OCR or Layout models to extract the information.

*Note: for documents containing parts that should be processed differently (e.g. charts, schematics, tables, …), it is possible to use a mix of Vision models and Layout extracted to extract granularly each piece of information (e.g. all data points of a chart, etc.). This won’t be covered here as it is more advanced but it is possible.*

#### B1 - Page level

The first option is to do the same as for **Solution A**, but to use the “OCR” option in step 4. The processing will be the same, but you won’t be able to highlight the *exact* text segment once in Workshop, but only jump to the page from which it was extracted (and this is often enough !).

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/05886ba743671deea134399d683d591abe1a5b36_2_690x300.png)image1450×632 61.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/05886ba743671deea134399d683d591abe1a5b36.png)

#### B2 - Rectangle extraction via Layout model or other model

The second option is to use a Layout Model. As this model is **experimental**, it might not be available or enabled on your Foundry enrollment.

If available you will see the “Document Information Extraction” model in [Model Catalog](https://www.palantir.com/docs/foundry/model-catalog/overview) (navigate to `workspace/model-catalog`).

If you don’t see it, you might want to reach out to the administrator of your Foundry enrollment, who might be able to enable this model in Control Panel.

The chunks will have exact coordinates of “rectangles” on the page. where the structure of the page is used to extract blocks of information.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/055f5b3bdac6fe597116ece43efb542a86509690_2_392x500.png)image932×1188 112 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/055f5b3bdac6fe597116ece43efb542a86509690.png)

As of today, you can call it from Code Repository but this might be soon available in Pipeline Builder.

Let’s do the layout extraction in Code repository (see this other post):

https://community.palantir.com/t/how-to-use-a-layout-model-on-pdfs/3290/2

With this approach you will have

- a dataset containing “the document references”

- a dataset containing chunks (aka “pieces of the document”), with the page they belong to, their content, and with a reference to the document they belong to, **and the exact coordinates (rectangle) of the “chunk”**

You might want to create a dataset containing elements we wanted to extract, with a reference to the chunk it was extracted from, but this step is similar Solution A - steps 7 and 8 in particular.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/8843c6e8da8ff493adb63bf5547bfa9f701b10b9_2_690x96.png)image3168×444 46.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/8843c6e8da8ff493adb63bf5547bfa9f701b10b9.png)

## Ontology - Ontology setup

At this stage, we have a few datasets produced by our pipeline (via code repository or pipeline builder):

- a dataset containing “the document references” which will back the “Document” Object Type

- a dataset containing chunks, with their page, content, and potentially coordinates which will back the “Chunks” Object Type

- [optional] a dataset of “elements” (e.g. entities or relevant information) extracted) which will back the “Piece of information” object. You can make the name more specific to your use-case (e.g. like a contract clause)

Objects types will be linked together like on the below picture.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/9/99cf3cf4faabb784ec0e34113cea74326139adec_2_690x284.png)image2236×922 244 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/99cf3cf4faabb784ec0e34113cea74326139adec.png)

You can create the Object Types like from any dataset, by clicking the top right “Actions > Create Object Type”

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a3b471fa6a17a122c3ed99ef306b27d563d16879_2_690x191.png)image2588×718 255 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a3b471fa6a17a122c3ed99ef306b27d563d16879.png)

You can use the MediaItemRid (not stable between pipelines snapshot) or the “path” (stable between pipelines snapshots) of the document as a primary key.

You can then create links between the Object Types, using the foreign/primary keys:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/c460b1a94ea162d68eb89a74039a42935c556eb0_2_690x405.png)image1598×940 40.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/c460b1a94ea162d68eb89a74039a42935c556eb0.png)

Make sure that the media reference property is of type “Media reference” in Ontology manager

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/9/989b5b64e8c29931434ac813cc910b89694547fc_2_689x291.png)image2598×1096 182 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/989b5b64e8c29931434ac813cc910b89694547fc.png)

You will need to specify the mediaset where those files are stored.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/3fdb2fd88315bf0c21152611c1163bf3388ccea8_2_690x336.png)image1336×652 50.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3fdb2fd88315bf0c21152611c1163bf3388ccea8.png)

## Application - Workshop with PDF Viewer Widget

We now have an Ontology of 3 Object Types. We can create our application to show the document, the chunks and the pieces of information we want.

Let’s build our application

1. Create a Workshop application (from your folder, right click, New > Workshop)

2. Add an Object list or table displaying all Documents Objects instances, to be able to select one, which will be stored in the “Active object” variable

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/24408d94e91422d5a4ee77fc212fd2d8cec87fb0_2_690x317.png)image1876×864 123 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/24408d94e91422d5a4ee77fc212fd2d8cec87fb0.png)

3. Add the “PDF Viewer” widget

See Documentation for the PDF Viewer in Workshop - https://www.palantir.com/docs/foundry/workshop/widgets-pdf-viewer/

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/8e32c349a97b2cd6357e4d8abe9d830eccd9f54d_2_690x434.png)image1144×720 59.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/8e32c349a97b2cd6357e4d8abe9d830eccd9f54d.png)

4. Configure the PDF viewer widget. Pass the “active document” as an input and select the property of the object which stores the media reference, which will be displayed in the Viewer.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/03c52e65eb5d3ef3465e67391048b2de133e7bbe_2_690x297.png)image1880×810 158 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/03c52e65eb5d3ef3465e67391048b2de133e7bbe.png)

5. Given you established links in the Ontology, you can pivot from the currently selected document to the chunks belonging to the document. Create a variable to “traverse to” the Chunks.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/4e58eb1c36d2b70e234411f78250d3cbafdbd0ba_2_617x500.png)image1238×1002 105 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/4e58eb1c36d2b70e234411f78250d3cbafdbd0ba.png)

6. You can show a list of your chunks to the user, so that you get one chunk selected in a variable “Selected Chunk”

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/ef3580f1c028416fa56321baf7583c6bc2b0370c_2_690x401.png)image1332×776 115 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/ef3580f1c028416fa56321baf7583c6bc2b0370c.png)

Display the chunk on the document will depends on the information stored in your chunk, and so on your choices you made earlier in the tutorial.

**If you have only the “page number” in your chunks**

1. Create a variable to extract the page of the selected chunk

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/bb10f8c9d43b6b4fdf67a2ee1142f95355e9aeae_2_690x327.png)image1232×584 46.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/bb10f8c9d43b6b4fdf67a2ee1142f95355e9aeae.png)

2. Use this variable to back the “active page number” of the PDF Viewer widget

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/70e40b49d471fff06a8df978fefb3c1bf7456ccf_2_690x365.png)image2818×1492 459 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/70e40b49d471fff06a8df978fefb3c1bf7456ccf.png)

On click on a chunk in the list of chunks, the PDF will be scrolled to the relevant page !

**If you have only text in your chunks**

Very similar to the page scroll, you can pass some text to highlight in the document.

1. Create a variable to extract the content detected in the chunk and pass it to the PDF Viewer widget to “highlight” this text.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/763cd41cc67a243831cf73f68f923608f6576ccf_2_690x350.png)image2694×1370 447 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/763cd41cc67a243831cf73f68f923608f6576ccf.png)

On click on a chunk in the list of chunks, the PDF will be scrolled to the page containing this text !

*Note: This is an actual “search” of text in the document. Some PDFs have special characters (bullets lists, etc.) which are not extracted during the Pipeline processing, and hence cannot be matched back on their original PDF as the actual text in the chunk and text in the PDF will not exactly match. In this case, you might need to pivot to the other approaches (page or chunk).*

**If you have the coordinates of the box of the chunk**

We will this time configure the PDF Viewer widget by passing the variable containing all the chunks, to the widget, and specifying which property of the Object Type contains the bounding box.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/6ab29e600e3fd9c02b6f66ee955cca2ebcc8e09b_2_690x448.png)image2764×1796 579 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6ab29e600e3fd9c02b6f66ee955cca2ebcc8e09b.png)

Alternative: You can also display only the selected bounding box of your choice by passing a “select” variable containing the chunks you want to display (e.g. active or multi-selected chunks).

*Note: You will also obtain a variable containing the “currently selected bounding box”, see arrow in purple on the below picture.*

*Note: You can use this “selected annotation” variable **both way** - to get the selection of the user in the PDF Viewer, but as well to **select a particular bounding box**. Hence you can pass all the chunks to the PDF Viewers, and highlight the one that is currently actively selected in the object list.*

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/9/9cb0377ee6ae85d52ea859cd9d608a12c68bd269_2_690x394.jpeg)image1920×1099 212 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/9cb0377ee6ae85d52ea859cd9d608a12c68bd269.jpeg)

On click on a chunk in the list of chunks, the exact bounding box be drawn on the PDF !

*Note: If you want as well the PDF to scroll to the right page, refer to the previous “**If you have only the “page number” in your chunks“** section: you need to pass the page number in the ”active page“ configuration of the PDF Viewer widget.*
