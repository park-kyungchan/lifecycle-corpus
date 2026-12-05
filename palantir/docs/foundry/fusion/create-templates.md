---
title: "Documentation | Sheets > Create templates"
source_url: "https://www.palantir.com/docs/foundry/fusion/create-templates/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Create templates

Any Fusion spreadsheet can be converted into a template under the document tab in the toolbar.

![template](/docs/resources/foundry/fusion/templates.png)

When a Fusion document is marked as a template, attempting to open the Fusion document (e.g. by clicking on it in Foundry or navigating directly to the document's URL) will not open the underlying spreadsheet; instead, a copy of the spreadsheet will be made (the user will be prompted to select a location).

If you would like to edit the master template (rather than make a copy), right click on the spreadsheet in Foundry and select **Actions** > **Edit template Fusion sheet**.

![edit\_template](/docs/resources/foundry/fusion/edit_template.png)

You can also have custom links to Fusion spreadsheets that make a copy with a specific change to the sheet. An example of a URL that copies with cell value overrides would be */copy?Sheet1!A1=test*.
