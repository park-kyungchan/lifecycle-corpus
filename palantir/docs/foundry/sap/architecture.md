---
title: "Documentation | SAP > Architecture"
source_url: "https://www.palantir.com/docs/foundry/sap/architecture/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Architecture

For the SAP-endorsed architecture for integrating SAP data with Foundry, see [SAP Data Accelerator](/docs/foundry/sap/data-accelerator/). SAP Data Accelerator routes traffic through SAP Cloud Connector to the ABAP add-on installed in your SAP landscape.

The following three patterns describe where the add-on is installed and how it accesses source SAP systems. When using SAP Data Accelerator, configure a [Foundry worker](/docs/foundry/data-connection/core-concepts/#foundry-worker) and follow the [SAP Data Accelerator setup guide](/docs/foundry/sap/data-accelerator/).

## Connecting directly to an SAP ERP or BW system

In this scenario, the Palantir Foundry Connector 2.0 for SAP Applications ("Connector") is installed directly on the SAP ERP or Business Warehouse (BW) system containing the data to be read or hosting the functions / queries to be executed.

![Direct connection](/docs/resources/foundry/sap/sap-architecture-direct-connection.png)

## Connecting to an SAP ERP system via an SAP SLT Replication Server

In this scenario, the Connector is installed on the SAP SLT Replication Server, and a Remote Function Call (RFC) connection is established between that server and the source ERP systems. Data is replicated from each source ERP table to a corresponding Operational Delta Queue (ODQ) in the SLT system based on database triggers.

![SLT connection](/docs/resources/foundry/sap/sap-architecture-slt-connection.png)

## Connecting to a remote SAP ERP system via a gateway

This scenario is applicable when the source ERP system does not fulfill the minimum requirements for installing the Connector (SAP\_BASIS, the technical component version applicable to both SAP NetWeaver and SAP S/4HANA systems, version 7.4 SP5 or above). Here, the main component of the Connector is installed on a "gateway" application server that meets the minimum requirements, and an RFC connection is established between that server and the source ERP system(s). A remote agent component of the Connector is installed on the source ERP system(s), which facilitates the reading of data or the execution of functions / queries.

![Remote connection](/docs/resources/foundry/sap/sap-architecture-remote-connection.png)
