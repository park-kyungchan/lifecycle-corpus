---
title: "Documentation | SAP Add-on > Create an RFC connection"
source_url: "https://www.palantir.com/docs/foundry/sap/create-sap-rfc-connection/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Create an RFC connection

In this section, an RFC Destination connection is created that will be used to extract data from a remote SAP system.

1. To create an RFC connection, enter the `SM59` transaction code.
2. Create a new ABAP connection and select `3` as connection type.
3. In the **Technical Settings** tab, fill in the **Target Host** and **System Number** according to the values for the SAP Source System such as the ECC instance.
4. In the **Logon & Security** tab, fill in the login credentials and Client number (3-digit number). SAP stores test and production data in the same table and uses a **client (MANDT)** column to enable different clients (for example, test and production) to retrieve only the relevant client data. For the production environment, enter the Client number for the production client.
5. Save the connection configuration.
6. Authorize the test from the application toolbar and test the connection.
