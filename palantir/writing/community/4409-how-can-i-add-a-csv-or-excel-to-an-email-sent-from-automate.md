---
title: "How can I add a CSV or excel to an email sent from Automate?"
source_url: "https://community.palantir.com/t/4409"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3b18ce180b759cf76d68a3721cf8bb7a8d98660ca622bb4da03fa99357117d7f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I add a CSV or excel to an email sent from Automate?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-07T15:58:44.511Z updated=2025-07-07T15:58:44.511Z -->

How can I send an email that contains an attachment via Foundry automate?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-07T16:07:25.249Z updated=2025-07-07T16:07:25.249Z -->

Here is a way that this can be done using Functions and Attachments, along with Automate.

# Sending a CSV/Excel an attachment to an email using Foundry Automate

## **Expected Result**

[![end effect](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/c226fb54f2e97f2267f0bcb7db8aecc77f8e9dbb_2_690x444.png)end effect1618×1042 68.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/c226fb54f2e97f2267f0bcb7db8aecc77f8e9dbb.png)

## High Level Steps

1. **Create a CSV/Excel** **as an attachment to an object**

2. **Create an automation which sends an email notification**

3. **In that email notification, use the object’s attachment property to set the email’s attachment**

## Detailed Steps

### 1.1  Create a CSV as an attachment to an object

```
import {Attachments, Attachment, OntologyEditFunction, Edits, } from "@foundry/functions-api";
import { Uuid } from "@foundry/functions-utils";
import { yourObjectType } from "@foundry/ontology-api";

@Edits(yourObjectType)
@OntologyEditFunction()
public async createAndStoreCsv(): Promise<void> {
    const yourObject = Objects.create().yourObjectType(Uuid.random());
    // Create CSV content
    const csvContent = "column1,column2,column3\nvalue1,value2,value3";
    // Convert CSV content to Blob
    const csvBlob = new Blob([csvContent], { type: "text/csv;charset=utf-8" });
    // Upload the CSV as an attachment
    const attachment: Attachment = await Attachments.uploadFile("my_data.csv", csvBlob);
    yourObject.attachment = attachment
}

```

### 1.1 Or Create an Excel attachment

```
import {Attachments, Attachment, OntologyEditFunction, Edits, } from "@foundry/functions-api";
import { Uuid } from "@foundry/functions-utils";
import { Workbook } from "exceljs";
import { yourObjectType } from "@foundry/ontology-api";

@OntologyEditFunction()
public async createAndAttachExcelFile(): Promise<void> {
    const yourObject = Objects.create().yourObjectType(Uuid.random())
    // Create a new workbook and worksheet
    const workbook = new Workbook();
    const worksheet = workbook.addWorksheet('Sample Sheet');

    // Add some data to the worksheet
    worksheet.addRow(['Header1', 'Header2', 'Header3']);
    worksheet.addRow(['Data1', 'Data2', 'Data3']);

    // Create a Blob from the workbook
    const buffer = await workbook.xlsx.writeBuffer();
    const blob = new Blob([buffer], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' });

    // Upload the Blob as an attachment
    const attachment: Attachment = await Attachments.uploadFile("sample.xlsx", blob);

    // Attach the file to the object
    yourObject.attachment = attachment;
}

```

### 2. **Create an automation which sends an email notification**

1. Select the option to Send one notification for each of your object in the set (my object here is called Plat Map)

[![step 2](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/1509712b6e4584c5070ac592f020e4e990be0ba3_2_690x440.png)step 21708×1090 135 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/1509712b6e4584c5070ac592f020e4e990be0ba3.png)

### 3.  In **that email notification, use the object’s attachment property to set the email’s attachment**

[![step 3](https://canada1.discourse-cdn.com/palantir/optimized/2X/d/d09922ec24da88bce53fac46c2d5fdcc8f0b8d46_2_690x309.png)step 31670×748 37.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/d09922ec24da88bce53fac46c2d5fdcc8f0b8d46.png)
