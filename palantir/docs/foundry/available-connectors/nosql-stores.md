---
title: "Documentation | Available connectors > NoSQL stores"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/nosql-stores/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# NoSQL Stores

Data Connection can be configured to sync data from a wide variety of NoSQL databases. Some examples of NoSQL stores that have previously been integrated include:

* **Amazon DynamoDB**
* **Apache HBase**
* **Azure Cosmos DB**
* **Cassandra**
* **Cockroach DB**
* **CouchDB**
* **Elasticsearch**
* **InfluxDB**
* **MarkLogic**
* **MongoDB**
* **Neo4j**
* **OrientDB**
* **Redis**

The recommended configuration approach may differ depending on the NoSQL database:

* Some systems have dedicated connectors that may be selected directly on the new source page. When there is a dedicated connector, we recommend selecting it directly.
* Some systems have a REST API that can be used using the [REST API source](/docs/foundry/available-connectors/rest-apis/).
* Some systems provide a JDBC driver that can be used with the generic [JDBC connector](/docs/foundry/available-connectors/custom-jdbc-sources/).
* For systems that do not fall into one of the above categories, contact Palantir support.
