---
title: "Documentation | Notepad > Envelope security"
source_url: "https://www.palantir.com/docs/foundry/notepad/envelope-security/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Envelope security \[Beta]

:::callout{theme="neutral" title="Beta"}
Envelope security in Notepad is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and is only available on enrollments that use [Classification-based Access Controls](/docs/foundry/security/classification-based-access-controls/) (CBAC). The set of supported widgets and document features will expand in future releases. Contact Palantir Support to request access to envelope security if it is not available on your CBAC-enabled enrollment.
:::

**Envelope security** restricts the data Foundry can load inside a Notepad document to a security boundary defined by the document's own CBAC classification and [markings](/docs/foundry/security/markings/). When you enable envelope security on a document, the document's [file markings](/docs/foundry/security/classification-based-access-controls/#file-and-data-classification) restrict the data that can be added and viewed in the file instead of using each individual user's marking membership to determine what they can view. A Notepad document with envelope security can be safely exported with a banner that accurately reflects the classification of its contents.

## When to use envelope security

Apply envelope security to a document when the security of its content must be enforced and communicated independently of the [scoped session](/docs/foundry/administration/configure-scoped-sessions/) a user is working in. Additionally, you can use envelope security in Notepad when you need to:

* Author a document whose content must remain at or below a specific classification, regardless of the access level of the user editing the document.
* Export a document with a banner that reflects the document's own classification, rather than the user's session-high banner.
* Share a document where the contents must be the same for every authorized viewer.

If you do not need these guarantees, use a regular Notepad document which supports the full set of [widgets](/docs/foundry/notepad/embed-widgets/) while filtering dynamically loaded content for each viewer based on their marking membership.

## Create an envelope-secured document

When you enable envelope security, the Notepad creation dialog displays [file access presets](/docs/foundry/administration/configure-security-presets/) under **File markings** if presets are configured for your Organization. If no presets are configured, the dialog displays **Custom security**.

Follow the instructions below to create a document with envelope security from the standard Notepad creation dialog.

1. Select **+ New** > **Notepad document** to create a new Notepad document from a [project](/docs/foundry/security/projects-and-roles/).
2. Choose the project and, if applicable, the folder where you want to save the document.
3. Under **Security**, toggle on **Enable envelope security**. The document inherits [container markings](/docs/foundry/security/markings/#file-hierarchy) from the selected project and parent folder.
4. Under **File markings**, choose an [available file access preset](/docs/foundry/administration/configure-security-presets/#apply-a-file-preset) or [configure custom security](/docs/foundry/administration/configure-security-presets/#configure-file-security-without-a-preset).
5. Select **Save** to create the document.

![The Notepad creation dialog displays a file access preset under File markings and has Enable envelope security toggled on.](/docs/resources/foundry/notepad/notepad_envelope_security_creation_dialog.png)

You cannot enable or disable envelope security after you create a document. If you need a different envelope security setting, create a new document with the desired setting.

The security selected for an envelope-secured document must satisfy the containing project's and parent folder's classification and mandatory marking constraints. The [project classification](/docs/foundry/security/classification-based-access-controls/#project-classification) and parent folder's classification set the minimum classification requirements. If set, the [project maximum classification](/docs/foundry/security/classification-based-access-controls/#project-maximum-classification) limits the highest classification you can select. File markings must also satisfy the mandatory marking constraints of both the project and parent folder. If you change the save location, review the available presets and file markings again, as each project and folder can have different constraints.

You can view the [outline](/docs/foundry/notepad/document-outline/), [version history](/docs/foundry/notepad/version-history/), referenced data panel, and [page settings](/docs/foundry/notepad/export/#specific-page-settings) for an envelope-secured Notepad, just like a regular document.

## Banner display

Envelope-secured documents display a banner derived from the document's file markings.

![An envelope-secured Notepad document displaying the file markings banner around the document.](/docs/resources/foundry/notepad/notepad_envelope_security_banner.png)

* **When viewing the document in Notepad:** Notepad renders a banner at the top of the document that is visible whenever the document is open.
* **After exporting the document to PDF or Word:** The exported document uses the file markings banner. The custom export banner picker is disabled for envelope-secured documents.
* **When viewing the embedded document in Workshop:** Workshop renders the file markings banner around the embedded document in addition to the Workshop session banner.

## Supported widgets

Envelope-secured documents support the following widgets:

* [Anchor link](/docs/foundry/notepad/widgets-anchor-link/)
* [Current date](/docs/foundry/notepad/widgets-current-date/)
* [Horizontal rule](/docs/foundry/notepad/widgets-horizontal-rule/)
* [Image](/docs/foundry/notepad/widgets-image/)
* [LaTeX](/docs/foundry/notepad/widgets-latex/)
* [Object card](/docs/foundry/notepad/widgets-object-card/)
* [Object media preview](/docs/foundry/notepad/widgets-object-image/)
* [Object property](/docs/foundry/notepad/widgets-object-property/)
* [Object property Markdown editor](/docs/foundry/notepad/widgets-object-property-markdown-editor/)
* [Page break](/docs/foundry/notepad/widgets-page-break/)
* [Table](/docs/foundry/notepad/widgets-table/)
* [User mention](/docs/foundry/notepad/widgets-user-mention/)

Notepad filters the **+ Widget** menu in envelope-secured documents to display only the supported widgets listed above, including the menu used in [headers and footers](/docs/foundry/notepad/embed-widgets/).

## Unsupported functionality

The following Notepad features are not available in envelope-secured documents:

* **Templates:** You cannot create envelope-secured documents from a [template](/docs/foundry/notepad/templates-overview/), and you cannot save an envelope-secured document as a template.
* **Marketplace packaging:** You cannot package envelope-secured documents into a [Marketplace product](/docs/foundry/notepad/marketplace-notepad/).
* **Edit with AIP and Edit with functions:** AIP-based editing is disabled, as marked content cannot be passed to arbitrary functions.
* **App Pairing:** [App Pairing](/docs/foundry/cross-app-interactivity/app-pairing/) is not supported, since it is used in conjunction with the unsupported [Command widget](/docs/foundry/notepad/widgets-command/).
* **Add to AIP Assist:** Adding envelope-secured documents to AIP Assist is not supported.
* **Add automation:** You cannot configure an [Automate integration](/docs/foundry/automate/integrations/#notepad) on envelope-secured documents.

## Edit an envelope-secured document

Edit an envelope-secured document following the same workflow you use to edit a regular Notepad document, with the following differences:

* Pasting content that contains unsupported widgets, such as copying content from a regular Notepad document, removes those widgets from the pasted content.
* Notepad rejects updates that would insert unsupported widgets into the document. If a paste or other edit fails validation, the change will not be applied and the page will automatically refresh.

![The +Widget menu in an envelope-secured Notepad document, filtered to show only supported widgets.](/docs/resources/foundry/notepad/notepad_envelope_security_widget_menu.png)

## Duplicate and move envelope-secured documents

When you duplicate an envelope-secured Notepad document, the duplicate retains the same classification and markings as the original document, regardless of the destination project's classification.

When you move an envelope-secured document into a different project, the document's classification and markings remain unchanged. The document's classification must fall within the destination project's allowed classification range, between its [project classification](/docs/foundry/security/classification-based-access-controls/#project-classification) and [project maximum classification](/docs/foundry/security/classification-based-access-controls/#project-maximum-classification), to ensure it remains accessible.
