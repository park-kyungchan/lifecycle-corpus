---
title: "Ontology object view - configure pdf download button"
source_url: "https://community.palantir.com/t/751"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "bf33bd0929de8cde0ad3017c5e30bdcb1bc38ded7a4d54b708dfb063fcefeb2d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (7 of 7 regular posts); usernames omitted."
---
# Ontology object view - configure pdf download button

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-17T15:49:14.717Z updated=2024-07-17T15:49:14.717Z -->

Hello!

I received a requet to remove the Download button for a PDF contained in an object.  The object view containing in the PDF is shown as a widget in the user’s workshop.  Since the PDF could contain sensitive information, the user wants to remove the PDF Download button.

I did raise to the user that there are other ways a user could get the data (printing or screenshotting), and they acknowledged that.  The user wants to remove the button to make downloading less obvious.

Do we have the ability to configure the object view in this way?

Thanks!

Alden

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-18T22:17:30.970Z updated=2024-07-18T22:17:30.970Z -->

Foundry platform has different PDF viewers, if you are using legacy Object Views we recommend switching to new Workshop based Object Views. In the new Workshop based Object Views you can configure if the PDF viewer has a download option.

Please see the docs for the PDF viewer widget in Workshop:

[Workshop • PDF Viewer](https://www.palantir.com/docs/foundry/workshop/widgets-pdf-viewer/)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-19T18:46:54.310Z updated=2024-07-19T20:31:07.078Z -->

Hello!

I am using the Workshop based Object Views widget, but I am not seeing an option to prevent download.  Is there any way to adjust the metadata to accomplish this?

{

“type”: “objectView”,

“objectView”: {

“type”: “configV4”,

“configV4”: {

“objectSet”: {

“type”: “variableId”,

“variableId”: “<VARIABLE_ID>”

},

“scenarioLoad”: {

“type”: “none”,

“none”: {}

},

“initialTab”: “”,

“hideHeader”: false,

“hideTabs”: false,

“goToInitialTabOnObjectSwitch”: false

}

}

}

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2024-07-19T20:41:41.958Z updated=2024-07-19T20:41:41.958Z -->

You’ll need to go to the PDF Viewer widget within your Workshop module and update it there.

There’s a toggle for “Enable PDF downloads” per the notional screenshot below.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/7262925d20f0fe3409a9a30332a65ce69dd526d7_2_309x500.png)image352×569 25.4 KB](https://canada1.discourse-cdn.com/palantir/original/1X/7262925d20f0fe3409a9a30332a65ce69dd526d7.png)

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-07-23T15:44:45.537Z updated=2024-07-23T15:44:45.537Z -->

The way the Workshop was made, the widget is actually an Object Viewer, not a PDF Viewer.  The PDF is then part of the Object.

Are there options for the Object Viewer to remove the download button?

Thanks!

Alden

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-07-24T19:16:10.458Z updated=2024-07-24T19:16:10.458Z -->

@user For a little more context, the object with the embedded PDF is being presented via the Object View widget.  See attached screenshot.

![image](https://canada1.discourse-cdn.com/palantir/original/1X/93aa849a390dc3cb6461b53cf4973003bb4c6074.png)

Thanks for the help!

Alden

---

<!-- post 7 group=Palantirians admin=False moderator=True created=2024-08-02T21:54:26.121Z updated=2024-08-02T21:54:26.121Z -->

Hi @user ,

If your object view is backed by a workshop module, you should be able to see something like the following when you edit the object view for the object:

![image](https://canada1.discourse-cdn.com/palantir/original/2X/6/6e91b2310995af55115db1dd8d1178e07b99d0d9.png)

If you go into “Edit module”, you’ll be able to edit the underlying Workshop module and find the PDF Viewer widget, then you’ll be able to update the download settings there.

Thanks,

Yi
