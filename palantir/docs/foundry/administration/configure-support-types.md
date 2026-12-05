---
title: "Documentation | Enrollment settings > Configure support types"
source_url: "https://www.palantir.com/docs/foundry/administration/configure-support-types/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Configure support types

Use support types to tailor the [Issues application](/docs/foundry/getting-help/issues/) to your workflows and operating model, making it easier for users to file tickets and reducing the risk of tickets going to the incorrect assignee.

To configure custom support types, open Control Panel and navigate to **Enrollment settings > Support > Support types** and select **Add**.

<img src="./media/support-type-creation.png" alt="Support type creation form" width="600"/>

If you have not configured support types, users will be unable to file issues even if they have access to the Issues application.

<img src="./media/no-support-types.png" alt="Issue filing flow without support types." width="600"/>

## Create a link to the Submit Issue modal with the support type pre-populated

You can create and share a link that opens the **Submit Issue** modal with a support type pre-populated. Append the `supportTypeRid` query parameter to the Issues application's `create` route:

`https://<FOUNDRY_URL>/workspace/issues-app/create?supportTypeRid=<supportTypeRid>`

As an example, you can embed a **Report an issue** button in a [Workshop](/docs/foundry/workshop/overview/) application that passes the `create` route with the relevant `supportTypeRid` appended, enabling users to bypass manual support type selection when filing an issue. To find a support type's RID, navigate to **Enrollment settings > Support > Support types** in Control Panel.
