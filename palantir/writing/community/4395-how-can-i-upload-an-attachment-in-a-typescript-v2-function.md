---
title: "How can I upload an attachment in a Typescript v2 function?"
source_url: "https://community.palantir.com/t/4395"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "53a5490b6a1b5da031940366d8077bc22e256983e1c31e8c785d6daf6ceb0a8c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I upload an attachment in a Typescript v2 function?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-04T15:33:14.038Z updated=2025-07-04T15:33:14.038Z -->

I want to upload an attachment from a Typescript v2 function. How can I upload an attachment and then store its RID on an Object Type ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-07-04T15:34:33.328Z updated=2025-07-04T15:36:33.855Z -->

Here is an example of code snippet to write a Typescript v2 function that generate a file, upload it as an attachment, and store the RID of the attachment a property of an Object (typed as “attachment”)

```
import { Client, Osdk, PalantirApiError, Attachment } from "@osdk/client";
import { ObjectTypeA } from "@osdk/generated";
import { Edits, EditBatch, createEditBatch } from "@osdk/functions";
import { hydrateAttachmentFromRid } from "@osdk/client/internal"
import { Attachments, AttachmentV2 } from "@osdk/foundry.ontologies";

type TestEditScope =
    | Edits.Object<ObjectTypeA>
//   | Edits.Object<ObjectTypeB>

function generateFile(): Blob {
    // Example data
    const data = [
        { name: "Alice", age: 30 },
        { name: "Bob", age: 25 }
    ];

    // Convert to JSON string
    const jsonString = JSON.stringify(data, null, 2);

    // Create a Blob (in-memory file)
    const jsonBlob = new Blob([jsonString], { type: 'application/json' });

    return jsonBlob;
}

// Edits.Object<ObjectTypeA>[] or TestEditScope[] work !
async function uploadAttachmentObjectTypeA(client: Client): Promise<TestEditScope[]> {
    // Step 1. We create our attachment
    // Function that generates a file (could be a PDF, XLS, CSV, JSON, image, video, audio, ...)
    const fileBlob = generateFile();

    // Upload attachment
    const result: AttachmentV2 = await Attachments.upload(
        client,
        fileBlob,
        { type: "*/*" }),
        { "filename": "myfile.json"}
    );

    // We create an "Attachment" datastructure
    const attachmentPropertyValue: Attachment = hydrateAttachmentFromRid(client, result.rid) as Attachment;

    // Step 2. We create an object to store the attachment RID. You can use an existing object too.

    // Create the Edits holder
    let editBatch: EditBatch<TestEditScope> = createEditBatch<TestEditScope>(client);;
    // Create an Object Instance
    editBatch.create(ObjectTypeA, { pkA: "456", string: "Object with an attachment", attachment: attachmentPropertyValue});

    // returns the edits
    return editBatch.getEdits();
}

export default uploadAttachmentObjectTypeA;

```

See [https://community.palantir.com/t/how-to-perform-edits-via-typescript-v2-functions/4379/2](https://community.palantir.com/t/how-to-perform-edits-via-typescript-v2-functions/4379/2) for more information about the Object edition part of the code.

Note: import Attachment from “@osdk/client” !

This approach uses a method of “@osdk/client/internal” which might be replaced or change as it is internal.
