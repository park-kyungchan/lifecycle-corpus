---
title: "Documentation | Core concepts > Validators"
source_url: "https://www.palantir.com/docs/foundry/forms/validators/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Validators

:::callout{theme="warning" title="Sunset"}
Foundry Forms is no longer the recommended approach for data entry or writeback workflows on Foundry. Instead, build user input workflows with the Foundry Ontology, representing the relevant data structures as object types and configuring the writeback interaction with Actions. Learn more in the [Forms overview](/docs/foundry/forms/overview/) documentation.
:::

In Foundry Forms, each form field can have one or more validators to guard against malformed input. A respondent cannot submit the form until all validator criteria are met.

Some examples of validators are:

* **Regex:** Value must match some [regular expression ↗](https://regexr.com/).
* **Required:** Value must be filled.
* **Range:** Value must be between `min` and `max` values.

## Add validators

To add validators to a form field, follow the steps below:

1. First, double-click the field to open the Visual Editor in the right sidebar.
2. Next, from the **Validators** tab, toggle on the desired validators. <br><br>
   ![Configure validator criteria](/docs/resources/foundry/forms/add-validators-to-form.png) <br><br>
3. Configure the validators as necessary.
4. Select the green **Save** button in the bottom right.
