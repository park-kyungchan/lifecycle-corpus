---
title: "Documentation | SAP Add-on > Uninstall the Connector or Remote Agent"
source_url: "https://www.palantir.com/docs/foundry/sap/uninstall-sap/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Uninstall the Palantir Foundry Connector 2.0 for SAP Applications or Remote Agent

:::callout{theme="warning"}
Before uninstallation, run `SA38` and then the `/PALANTIR/UNINSTALL_CORR` program to correct the directory entries of the Palantir Foundry Connector 2.0 for SAP Applications ("Connector") components (**PALANTIR**, **PALCONN**, **PALAGENT**, **PALODATA**).
:::

Use `SAINT` (SAP Add-On Installation Tool) to uninstall the Connector. Depending on your circumstances, **PALAGENT** may not be available for the Connector installation.

Uninstall **PALCONN**, **PALAGENT**, and **PALODATA** first or uninstall all components together. If you try to uninstall the **PALANTIR** (Palantir Foundry Foundation) component alone, `SAINT` will raise an error since **PALCONN**, **PALAGENT** and **PALODATA** depend on **PALANTIR**.
