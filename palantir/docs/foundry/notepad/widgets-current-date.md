---
title: "Documentation | Widgets > Current date"
source_url: "https://www.palantir.com/docs/foundry/notepad/widgets-current-date/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Current date

The **Current date** widget lets you insert the current date into a Notepad document. Use the [insertion menu](/docs/foundry/notepad/embed-widgets/) to add it to your document.

The widget can also be configured to auto-update the displayed date on page reload. In addition, in document templates the current date widget can be configured to freeze the displayed date during template generation.

![date\_section](/docs/resources/foundry/notepad/date_section.png)

## Widget properties

* **Auto-update date:** If enabled, the date displayed will automatically update to the current date on document load. This option is disabled by default.
* **Select date format and timezone:** Allows selection of the format and the timezone that the date should be displayed in.
  * The available options for date format are:
    * Date,
    * Date and Time,
    * Date and Time (short),
    * ISO instant, and
    * Time.
  * By default, the timezone is set to the user's timezone. This means that the time is displayed in the timezone of the user viewing the document. Alternatively, you can pick a static time zone (e.g. `Europe/London` or `America/New_York`).

## Template configuration

* **Freeze date on template generation:** If enabled, the date widget will display the date as of generation time after going through the template generation process. For more information, refer to the docs on [generating and exporting documents from templates](/docs/foundry/notepad/workshop-templates/).
