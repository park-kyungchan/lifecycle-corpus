---
title: "Documentation | Organization settings > Configure RStudio® license"
source_url: "https://www.palantir.com/docs/foundry/administration/configure-rstudio-license/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Configure RStudio® license

Code Workspaces uses RStudio® Workbench, which requires a corresponding operational license. To enable RStudio® Workbench, Organization administrators should first reach out to Posit™ to either obtain a Posit™ Workbench license for Foundry or to confirm that an existing license is sufficient. The license must then be added to Foundry so that the application can be whitelisted.

:::callout{theme="warning"}
If you renewed or upgraded an existing RStudio® license, ensure uninterrupted access to your existing workspaces by updating the corresponding license in Foundry instead of creating a new one. The last validated license remains in effect until your update has been validated by Posit™.
:::

## Add RStudio® license

To add an RStudio® license to Foundry, follow the instructions below:

1. Navigate to the **License management** section in Control Panel. <br><br>
   ![License management section](/docs/resources/foundry/administration/license-mgt-1.png) <br><br>
2. Provide information about the license (license key, number of named users, expiry date). <br><br>
   ![License information](/docs/resources/foundry/administration/license-mgt-2.png) <br><br>
3. Follow the prompt to contact both Posit™ and Palantir to have the license whitelisted. <br><br>
   ![Contact for whitelisting license](/docs/resources/foundry/administration/license-mgt-3.png) <br><br>
4. Once Posit™ confirms the specified license information is accurate and operational, Palantir will whitelist the license and enable RStudio® Code Workspaces in Foundry.

Foundry does not validate the license information but requires confirmation from Posit™ that it can be used. Foundry manages the license internally; if all the license seats have been used, the next new user will not be allowed to launch RStudio® in Foundry. To release the license seat assigned to a user who has offboarded from your organization, contact Palantir Support.

Access to a given license can be restricted to a subset of user groups from **License management**.

![License approval pop-up displaying "currently pending approval from RStudio®" message](/docs/resources/foundry/administration/license-mgt-group.png)

***

RStudio® and Shiny® are trademarks of Posit™.

All third-party trademarks (including logos and icons) referenced remain the property of their respective owners. No affiliation or endorsement is implied.
