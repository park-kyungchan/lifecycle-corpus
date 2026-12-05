---
title: "How can I upload a media item and run a function on it?"
source_url: "https://community.palantir.com/t/3466"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "904e881a652ef1d00eb7882e93b47dae1a1501f34038b6df41989944b520bde0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I upload a media item and run a function on it?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-09T20:52:51.463Z updated=2025-04-09T21:10:09.127Z -->

I’m creating a Workshop and want to allow users to upload a media item (it’s a document for my use case). I want to create an object with this document and also save the extracted text from the document on the object too.

How do I achieve this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-09T21:05:44.598Z updated=2025-04-09T21:05:44.598Z -->

Currently, it isn’t possible to create a function-backed action with the option to upload media (ie. with the file picker interface). This is being worked on by the media team, but there are 2 workarounds in the meantime:

1. Use Actions & Automate

2. Use Media Uploader Widget & Actions

Each approach has it’s own pros and cons, and the functions you write will need to be slightly different depending on the approach you take.

In both workarounds, it is assumed that you have already set up the Object type for your documents, and that the object type has a media reference property that will reference the document file.

**1. Use Actions & Automate**

In this workaround, we will be using an Action to create the object, and then using Automate to run our function to populate the extracted text.

First, create an Action (object-based) that creates an object on your Document object type.

[![Screenshot 2025-04-08 at 11.49.01](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/eb901b3aee076d02febcf8b990e6b02ee49d663a_2_504x375.png)Screenshot 2025-04-08 at 11.49.011624×1206 97.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/eb901b3aee076d02febcf8b990e6b02ee49d663a.png)

Make sure you add your media reference property as one of the action parameters. Finish setting up the action as you wish by giving it the relevant name/description and security settings. Your action form should look something like this, where users can select the file they wish to upload.

[![Screenshot 2025-04-08 at 11.49.38](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/efb4343b48c96ea3035f845938bd8272500f437d_2_690x228.png)Screenshot 2025-04-08 at 11.49.382988×990 265 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/efb4343b48c96ea3035f845938bd8272500f437d.png)

Go ahead and save your new action. You can now invoke this action in a workshop by using the button group widget. When configuring the button group widget, you should select ‘Action’ for ‘On click’ and then choose the action you’ve just created.

[![Screenshot 2025-04-08 at 11.58.21](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f2c433cc457f369f17cffdc0fd8ebe95a47efc66_2_197x500.png)Screenshot 2025-04-08 at 11.58.21696×1766 74.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f2c433cc457f369f17cffdc0fd8ebe95a47efc66.png)

Next, we need to write the function to extract the text from the uploaded document. You can create a new functions code repository, or use an existing one for this.

As the document object will be created (by the action) before the function is run, we should provide this object as the argument to the function. In the function, we can then extract text from the document and write this back to our extracted text property.

Here is a function that achieves this:

```
@OntologyEditFunction()
@Edits(TestDocument)
public async extractTextAndSaveToObject(document: TestDocument): Promise<void> {
    if (MediaItem.isDocument(document.mediaReference!)) {
        const extracted_text = await document.mediaReference.extractTextAsync({});
        document.textContent = extracted_text[0];
    }
}

```

Note that we need the OntologyEditFunction and Edits annotations as we are editing the object that was created in our action.

Publish your function as usual.

Head back to Ontology Manager to create a function-backed action using the function you’ve just written and published. Follow the prompts to finish setting up the action and save it.

[![Screenshot 2025-04-08 at 12.19.16](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/6627588d490baecef9ec159869242d0c179943b4_2_503x375.png)Screenshot 2025-04-08 at 12.19.161620×1206 91.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6627588d490baecef9ec159869242d0c179943b4.png)

Finally, we will use Automate to ensure this function-backed action is run whenever a new document object is created.

In Automate, click ‘New Automation’ in the top right corner. Select ‘Objects added to set’ as the condition for running the automation.

[![Screenshot 2025-04-08 at 12.13.06](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/34d3c59c5c9be5a210b135f4d4ef57211ecde47b_2_690x431.png)Screenshot 2025-04-08 at 12.13.062990×1870 396 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/34d3c59c5c9be5a210b135f4d4ef57211ecde47b.png)

Select your object type.

[![Screenshot 2025-04-08 at 12.13.56](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a876953734bf3a0b04a2851d234afd1204edfa14_2_690x431.png)Screenshot 2025-04-08 at 12.13.562990×1870 347 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a876953734bf3a0b04a2851d234afd1204edfa14.png)

Next, add ‘Action’ as an effect. You can then select the function-backed action you just created.

[![Screenshot 2025-04-08 at 12.20.38](https://canada1.discourse-cdn.com/palantir/optimized/2X/d/d719c85b725a318cdd76e67a75cb8b554fb7d1cc_2_690x430.png)Screenshot 2025-04-08 at 12.20.382992×1868 396 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/d719c85b725a318cdd76e67a75cb8b554fb7d1cc.png)

Follow the remaining steps to finish setting up your automation. Now, whenever a new Document object is created, your function will run to extract the text from the document and save it to the object.

**Pros:**

- You can use the action table to bulk upload media when uploading files using this method

- This method uses actions, so the UI looks consistent to other media upload workflows using actions

- This method can be leveraged in OSDK workflows

**Cons:**

- The object containing the document gets created before the text is extracted, so users can see the object in the intermediary state before the extracted text property gets populated

**2. Use Media Uploader Widget & Actions**

In this workaround, we will use the Media Uploader widget in Workshop to allow users to upload the document, and then pass this uploaded document to a function-backed action.

Let’s start by defining our function. You can either create a new functions code repository, or use an existing one for this. Unlike the function we defined in the previous workaround, we will be taking an existing media reference as the function argument.

The ‘MediaItem’ type in TypeScript represents a media reference. Below is a function that takes in a media reference and creates a new document object. It populates the text content property with the extracted text and the media reference property too.

```
@OntologyEditFunction()
@Edits(TestDocument)
public async createNewDocumentWithContents(mediaItem: MediaItem): Promise<void> {
    if (MediaItem.isDocument(mediaItem)) {
        const newDocument = Objects.create().testDocument(Date.now().toString());
        const extracted_text = await mediaItem.extractTextAsync({});
        newDocument.textContent = extracted_text[0];
        newDocument.mediaReference = mediaItem;
    }
}

```

Make sure you publish your function and tag it as usual.

Next, we want to create a function-backed action in Ontology Manager. Select the function you’ve just written and published, and follow the prompts to set up the action.

[![Screenshot 2025-04-08 at 13.39.31](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/fefdc1284b6ba73cf882ac9769226bc3db49d459_2_504x375.png)Screenshot 2025-04-08 at 13.39.311620×1204 94.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/fefdc1284b6ba73cf882ac9769226bc3db49d459.png)

You will notice that the form has a text input field for the media reference, rather than the file picker which appears for non function-backed actions. The text input field allows you to pass in an existing media reference, which we’ll do next. Save the action you’ve just configured.

[![Screenshot 2025-04-08 at 13.40.18](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/cf3f81ca512c02b8aa3ae44b6dcc135c62457fe3_2_690x230.png)Screenshot 2025-04-08 at 13.40.182990×998 242 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/cf3f81ca512c02b8aa3ae44b6dcc135c62457fe3.png)

In Workshop, you can now use the Media Uploader widget. In the Upload section of the configuration, select the media set that backs your media reference property on your document object. This defines where the media will be uploaded to.

[![Screenshot 2025-04-08 at 13.48.52](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/3a03b941df82c59fde8b4edf0be05b1ac09b4050_2_198x500.png)Screenshot 2025-04-08 at 13.48.52694×1744 64.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3a03b941df82c59fde8b4edf0be05b1ac09b4050.png)

In the Output section, select the function-backed action that you just created. Then click ‘Select parameter to configure’, choose ‘Media Item’ and then select ‘Uploaded file’. It is then recommended to set the visibility to ‘Hidden’ so users don’t see the media reference being passed to the action.

[![Screenshot 2025-04-08 at 13.56.19](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/adf7450d7ed901565728ee244ce96999b2cd6948_2_198x500.png)Screenshot 2025-04-08 at 13.56.19694×1744 82.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/adf7450d7ed901565728ee244ce96999b2cd6948.png)

This means that whenever a file is uploaded using the widget, the media reference to that file is passed to the action and the function will be run.

**Pros:**

- The object only gets created at the point of running the function, so a user will only ever see the object with the properties populated

- This method works for bulk uploading media

**Cons:**

- The media uploader widget only works in Workshop so this can’t be leveraged via OSDK or anywhere else in Foundry

- If your action takes other parameters and you wish to bulk upload media, you cannot configure the other action parameters on a per file basis (unlike with action tables)
