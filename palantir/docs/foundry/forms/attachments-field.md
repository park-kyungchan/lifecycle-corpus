---
title: "Documentation | Configure forms > Attachments field"
source_url: "https://www.palantir.com/docs/foundry/forms/attachments-field/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Attachments field

:::callout{theme="warning" title="Sunset"}
Foundry Forms is no longer the recommended approach for data entry or writeback workflows on Foundry. Instead, build user input workflows with the Foundry Ontology, representing the relevant data structures as object types and configuring the writeback interaction with Actions. Learn more in the [Forms overview](/docs/foundry/forms/overview/) documentation.
:::

The Forms **attachments** field allows respondents to upload attachments with their entries.

![Form attachments field](/docs/resources/foundry/forms/attachments.png)

![Configure attachments field](/docs/resources/foundry/forms/attachments-config.png)

The attachments field supports the following configuration options:

* **Allow multiple uploads:** If enabled, this option allows respondents to upload multiple attachments to the field rather than a single attachment.

* **Destination folder:** This option specifies to which folder the attachments should be uploaded. All attachments to this field from all entries will be stored in this folder.

* **Upload mode:** This field has two options:

  * **Default mode:** All attachments will be standalone files in the destination folder.

  * **Subfolder mode:** Upon successful submission of the form, a new folder will automatically be created inside the specified destination folder. All attachments will be standalone files in this subfolder. Configuring this mode requires two additional fields:

    * **Subfolder name:** The value of this field will be used as the name of the subfolder.

    * **Subfolder RID:** To use subfolder mode, you must create a text field within your form and select that empty field for this option. Its value will then be auto-populated with the subfolder RID. To avoid respondent confusion, make that field read-only or hidden.

    When resubmitting an entry, attachments will be uploaded to this destination subfolder. If the subfolder RID is missing during resubmission, a new subfolder will be created, but the new subfolder name and RID will not be automatically saved to the **Subfolder name** and **Subfolder RID** fields.

**Destination folder** and **Upload mode** cannot be affected by an [update configuration transform](/docs/foundry/forms/transforms/#update-configuration).
