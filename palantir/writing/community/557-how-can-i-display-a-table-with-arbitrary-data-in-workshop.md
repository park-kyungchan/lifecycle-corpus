---
title: "How can I display a table with arbitrary data in Workshop?"
source_url: "https://community.palantir.com/t/557"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e171a7a1008a9bcbb57b0816846798634683295ce954043c7530a0280be31c3f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# How can I display a table with arbitrary data in Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-28T10:57:40.879Z updated=2024-06-28T10:57:40.879Z -->

In Workshop, I can create a [Table with Object instances](https://www.palantir.com/docs/foundry/workshop/widgets-object-table/), their properties, [derived properties](https://www.palantir.com/docs/foundry/learning-application-appdev-08/12/) computed via Functions, …

However, how can I display a table with arbitrary data, not related to Objects instances ? Is there a way to display arbitrary data in a table format ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-06-28T11:04:43.429Z updated=2024-06-28T11:04:43.429Z -->

One solution might to user the Markdown Widget to display a table

```
import { Function, Integer } from "@foundry/functions-api";
import { Objects, ExampleObjects, ObjectSet} from "@foundry/ontology-api";

type TableRow = {
  [key: string]: string | number;
};

export class MyFunctions {

    public generateMarkdownTable(rows: TableRow[]): string {
      if (rows.length === 0) {
          return "";
      }

      const header = Object.keys(rows[0]);
      const headerSeparator = header.map((key) => "-".repeat(key.length));
  
      const tableHeader = "| " + header.join(" | ") + " |";
      const tableSeparator = "| " + headerSeparator.join(" | ") + " |";
  
      const tableRows = rows
          .map((row) =>
          "| " +
          header.map((key) => row[key]).join(" | ") +
          " |"
          )
          .join("\n");
  
      return [tableHeader, tableSeparator, tableRows].join("\n");
    }

    @Function()
    public generateMarkdownTableFromObjects(objs: ObjectSet<ExampleObjects>, shouldBeCompressedNumber: boolean): string {
        // As any function, arbitrary parameters can be passed, like strings, booleans, etc. which can be used to filter objects, control the display, for example, control how numbers are formatted, etc.
        const all_objs = objs.all();

        var rows: TableRow[] = [];
        all_objs.map(curr_obj => 
        rows.push( 
            { 
                Name: curr_obj.title ?? "No title", 
                Age: curr_obj.value ?? -1, 
                Occupation:  curr_obj.someOtherProp
            }
        ))

		/*
		This is the datastructure passed to the generateMarkdownTable function to generate markdown: 
        const rowsStatic: TableRow[] = [
            { Name: "John", Age: 34, Occupation: "Engineer" },
            { Name: "Sarah", Age: 28, Occupation: "Designer" },
            { Name: "Mike", Age: 45, Occupation: "Doctor" },
        ];
		*/

        return this.generateMarkdownTable(rows);

    }
}

```

Here is how it will look.

*Note: The below image only contains notional data for the purpose of this example*

![image](https://canada1.discourse-cdn.com/palantir/original/1X/1d7ff251e8a602609723014bd156bb7f9db88036.png)
