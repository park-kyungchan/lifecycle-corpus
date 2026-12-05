---
title: "Excel Parsing with Function(TypeScript)"
source_url: "https://community.palantir.com/t/411"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3b4627c8796d1f7724d960b62df5e48fb8d5976492660f94dcb3aadeb579fd04"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Excel Parsing with Function(TypeScript)

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-11T10:10:12.508Z updated=2024-06-11T10:10:12.508Z -->

Is it possible to parse an Excel file using a function? I want to upload an Excel file as an attachment using Workshop(using Action button),and trigger action to parse the attachment(excel file)'s contents, and then store the data as objects. Is this possible?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-11T13:55:52.196Z updated=2024-06-11T13:55:52.196Z -->

You can take an `Attachment` as an input to a Function and then read the binary data as a `Blob` using the provided [APIs](https://www.palantir.com/docs/foundry/functions/api-attachments/#api-attachments).

You’d need to find a library to parse the Excel file into readable contents. Note some caveats on reading file data when libraries assume the existence of the `fs` library in this section of the [documentation](https://www.palantir.com/docs/foundry/functions/api-attachments/#read-attachment-data). The `xlsx` library is fairly widely used and should work in the environment Functions are executed in.

Your code will probably want to look something like this (depending on which library you opt for):

```
@OntologyEditFunction()
@Edtis(...)
public async myFunction(attachment: Attachment): Promise<void> {
   const blob = await attachment.readAsync();
   const buffer = await blob.arrayBuffer();
   const workbook = XLSX.read(buffer, ...);

   // use the data from workbook to edit Ontology objects
}

```

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-11T23:59:09.381Z updated=2024-06-11T23:59:09.381Z -->

Amazing. Thank you so much!
