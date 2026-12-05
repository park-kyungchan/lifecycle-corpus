---
title: "Export the output of a function as Excel?"
source_url: "https://community.palantir.com/t/1293"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "83fec1f21435a4f7711e99f0ca5b991bce5e4b888fc14db198ce468c4e4d3ba5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Export the output of a function as Excel?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-09-17T13:35:35.652Z updated=2024-09-17T13:35:35.652Z -->

In Workshop, I’m backing a chart XY by a function (which itself is calling a live model). I want to export the output of the model, which is backing the chart, as an Excel.

Is it possible to do so ?

What’s the easiest way to do so ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-17T18:40:30.287Z updated=2024-09-17T18:40:30.287Z -->

Hey Vincent, unfortunately we do not currently support exporting directly from the Chart widget.

We do allow exporting files as Excel or CSV via the Object Table widget, and so if your function can be repurposed to fit that, then you can export it that way.

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2024-09-18T06:35:32.820Z updated=2024-09-18T06:35:32.820Z -->

Unfortunately, the function returns a timeseries, which is not a derived column. Hence we can’t use it in a Table without changing the shape of the Ontology for this purpose.

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2024-09-19T10:25:15.509Z updated=2024-09-19T10:25:15.509Z -->

A few options:

- Use [Function Backed Export in Workshop](https://www.palantir.com/docs/foundry/workshop/widgets-button-group#function-backed-export) - you can write a function that returns a string, that will be downloaded as a CSV by end users in Workshop

- Use a Function On Object to write an attachment that is an Excel file, and let the user download this attachment in Workshop or elsewhere

- Use a Function On Object to return an Excel file and use [Slate downloadBlob](https://www.palantir.com/docs/foundry/slate/concepts-events-and-actions-index/#slatedownloadblob) event to download it as a file - Embed the Slate in the Workshop application

## Function Backed Export in Workshop

This solution is particularly useful, if a CSV would fulfill the need.

You can call a Function that returns a string containing the content of a CSV.

Here the content of the CSV is hardcoded, but you could use queries to the Ontology, to Model, calls to web-hooks, … to actually fetch the data required to populate the CSV string.

```
    @Function()
    public exampleFunctionThatOutputsCSV(): string {
        // See /docs/foundry/workshop/widgets-button-group#function-backed-export
         return "col1,col2,col3\nval1,val2,val3";
    }

```

You can then call it from Workshop, on click of a button:

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/e/e8c2a3819b05643f241469b8a6dd2c5f21df29c7.png)image677×452 25.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/e8c2a3819b05643f241469b8a6dd2c5f21df29c7.png)

Which will get you a CSV, that you can open in Excel:

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/c/cb83b719015151246c7212e6ad24a9894c247f0d.png)image506×234 5.46 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/cb83b719015151246c7212e6ad24a9894c247f0d.png)

## Function to write an Attachment

This solution is particularly useful if you want to persist the Excel generated as an attachment on an Object. For example, if you want one user to generate an Excel - report like - and others can access the Excel instead of re-generating it

In a Typescript Function Code repository, we can write a Function that will create an attachment which contains an Excel file blob .

Here the content of the Excel is hardcoded, but you could use queries to the Ontology, to Model, calls to web-hooks, … to actually fetch the data required to populate the Excel file.

You will need to import those libraries:

- `exceljs`

- `text-encoding`

```
import { Function, Integer, Attachment, Attachments } from "@foundry/functions-api"; // 
import { Buffer } from 'buffer';
// Import ""es2017", "dom"" in the tsconfig.json to have the Blob made available

import { Objects, exampleReportFileObject } from "@foundry/ontology-api";
import * as ExcelJS from 'exceljs';

declare var require:any
const te = require("text-encoding");

interface Blob {
    readonly size: number;
    readonly type: string;
    slice(start?: number, end?: number, contentType?: string): Blob;
}

export class GenerateAttachment {

    private _generate_xls(): ExcelJS.Workbook {

        const workbook = new ExcelJS.Workbook()
        const worksheet = workbook.addWorksheet('People')
        worksheet.columns = [
            { header: 'Id', key: 'id', width: 10 },
            { header: 'Name', key: 'name', width: 10 },
            { header: 'D.O.B.', key: 'DOB', width: 30 }
        ]
        worksheet.addRow([10086, 'Ken1', 'YYYY-MM-DD'])
        worksheet.addRow([10087, 'Ken2', 'YYYY-MM-DD'])
        worksheet.addRow([10088, 'Ken3', 'YYYY-MM-DD'])

        return workbook
    }
    @Function()
    public async create_and_upload_attachment(obj: exampleReportFileObject): Promise<void> {
        var workbook = this._generate_xls()
        // We get a Buffer
        var xls64 = await workbook.xlsx.writeBuffer()
        var uarray = new Uint8Array(xls64);
        var curr_excel = new Blob([uarray], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' })

        // create attachment
        const createdAttachment = await Attachment.uploadFile("my-excel.xls", curr_excel);

        // attach it to one object (can do more)
        obj.attachmentRid = createdAttachment;
    }
    

```

My tsconfig content looks like:

```
{
// <...>
    "lib": [
      "esnext",
      "es2017", "dom"
    ],
//  <...>
}

```

## Function to return an Excel Blob to Slate

This solution is particularly useful if you want to not persist the file and require an actual Excel file (not CSV). Overall this solution gives the most flexibility.

In a Typescript Function Code repository, we can write a Function that will return an Excel blob serialized.

You will need to import those libraries:

- `exceljs`

- `textencoding`

Here the content of the Excel is hardcoded, but you could use queries to the Ontology, to Model, calls to webhooks, … to actually fetch the data required to populate the Excel file.

```
import { Function, Integer } from "@foundry/functions-api";
import { Buffer } from 'buffer';
import * as ExcelJS from 'exceljs';

declare var require:any
const te = require("text-encoding");

export class MyFunctions {

    private _generate_xls(): ExcelJS.Workbook {

        const workbook = new ExcelJS.Workbook()
        const worksheet = workbook.addWorksheet('People')
        worksheet.columns = [
            { header: 'Id', key: 'id', width: 10 },
            { header: 'Name', key: 'name', width: 10 },
            { header: 'D.O.B.', key: 'DOB', width: 30 }
        ]
        worksheet.addRow([10086, 'Ken1', 'YYYY-MM-DD'])
        worksheet.addRow([10087, 'Ken2', 'YYYY-MM-DD'])
        worksheet.addRow([10088, 'Ken3', 'YYYY-MM-DD'])

        return workbook
    }

    @Function()
    public async generate_excel_text_data_custom(): Promise<string> {
        var workbook = this._generate_xls()

        // We get a Buffer
        var xls64 = await workbook.xlsx.writeBuffer()

        // Get the data out of the buffer
        const json = JSON.stringify(xls64)

        return json;
    }

```

In Slate, we will call the Foundry Function (potentially with some input, the below example doesn’t have input, as that’s just an example)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f97813ca85cd783980e50f7587f7b00d5a417a15_2_633x500.png)image767×605 34.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f97813ca85cd783980e50f7587f7b00d5a417a15.png)

```
const newValue = {{ff_generate_excel_text_data_custom}}
var parsed_json = JSON.parse(newValue)
var uarray = new Uint8Array(parsed_json["data"]);
var curr_excel = new Blob([uarray], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' })
console.log(curr_excel)
return curr_excel

```

In Slate, an event will define that on click of a button, the “downloadBlob” action will be executed:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/2dfa80e1dea249dbfb57b1e30331062f5b351af4_2_690x123.png)image897×160 24.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/2dfa80e1dea249dbfb57b1e30331062f5b351af4.png)

The file will be downloaded.
