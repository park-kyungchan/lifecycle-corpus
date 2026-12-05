---
title: "How can I load attachment >20Mb in a Foundry Function?"
source_url: "https://community.palantir.com/t/3840"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "96f58aea4d1d3128c544a05e3e841af95154617ed03bcd88f3fcee5e3098d10d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I load attachment >20Mb in a Foundry Function?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-05-12T12:02:22.937Z updated=2025-05-12T12:02:22.937Z -->

I want to load an attachment in memory that is fairly large (e.g. a PDF of >20 Mb) in memory of a foundry functions that operates on objects.

When trying to load in Typescript v1 functions, I sometimes get timeouts. How can I load those attachments in memory still ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-05-12T12:04:35.633Z updated=2025-05-12T12:05:41.220Z -->

Typescript v1 might have issues with files above 20Mb.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/29e8abb09341d687b00ce98719b849d43a87263e_2_690x214.png)image1398×434 38.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/29e8abb09341d687b00ce98719b849d43a87263e.png)

See https://www.palantir.com/docs/foundry/functions/api-attachments

One trivial solution is to use Typescript v2 functions (currently experimental at time of writing, which means that you might have compile-time breaks to handle whenever you upgrade the repository, for example).

To do so, create a new code repositoy and select “Functions” > “Typescript v2”

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/e484e1765f1904103aa2a6547b6527816eb746b7_2_690x173.png)image1055×266 28.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/e484e1765f1904103aa2a6547b6527816eb746b7.png)

Here is an example code snippets that loads the attachment in memory and print the number of pages of the document.

```
import { Osdk} from "@osdk/client";
import { PdfMediaObjectExample } from "@osdk/generated";
import { PDFDocument, rgb } from 'pdf-lib';

async function getAttachmentContent(oneObject: Osdk.Instance<PdfMediaObjectExample>): Promise<string> {
    const metadata = await oneObject.attachment?.fetchMetadata();
    // metadata?.filename
    // metadata?.mediaType
    // metadata?.rid
    // metadata?.sizeBytes

    const response = await oneObject.attachment?.fetchContents();
    // response?.ok
    // response?.text
    // response?.arrayBuffer
    // response?.body
    // response?.bodyUsed
    // ...
    const blob = await response?.blob()

    // Convert the Blob to an ArrayBuffer
    const arrayBuffer = await blob!.arrayBuffer();

    // Convert the ArrayBuffer to a Uint8Array
    const pdfBytes = new Uint8Array(arrayBuffer);

    // Load the existing PDF document
    const pdfDoc = await PDFDocument.load(pdfBytes);

    // Get the first page of the document
    const pages = pdfDoc.getPages();
    const firstPage = pages[0];

    // Extract some information or perform operations on the first page
    // For instance, you could return the number of pages or some text
    const numberOfPages = pages.length;
    return `PDF loaded in memory with ${numberOfPages} pages.`;

}

export default getAttachmentContent;

```

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/43867d4c2d5bfb18a7382231cf0c8519913c71bc_2_690x187.png)image1002×273 19.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/43867d4c2d5bfb18a7382231cf0c8519913c71bc.png)
