---
title: "Documentation | Oracle NetSuite > Overview"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/netsuite-overview/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Oracle NetSuite

Foundry supports connecting to Oracle NetSuite with various methods depending on your use case:

* [NetSuite SuiteAnalytics](/docs/foundry/available-connectors/netsuite-suiteanalytics/) is recommended for extraction of larger volumes of data as it provides better performance and scalability on read operations. SuiteAnalytics requires you to provide Oracle NetSuite's JDBC driver and only supports username/password authentication. [Get started with NetSuite SuiteAnalytics.](/docs/foundry/available-connectors/netsuite-suiteanalytics/)
* [NetSuite SuiteTalk (JDBC)](/docs/foundry/available-connectors/netsuite-suitetalk-jdbc/) has broad support for many NetSuite entities. However, SuiteTalk (JDBC) leverages an older [SOAP-based ↗](https://en.wikipedia.org/wiki/SOAP) service and may face performance issues with large tables. SuiteTalk (JDBC) only supports token-based authentication (TBA). [Get started with NetSuite SuiteTalk (JDBC).](/docs/foundry/available-connectors/netsuite-suitetalk-jdbc/)
* [NetSuite SuiteQL (JDBC)](/docs/foundry/available-connectors/netsuite-suiteql-jdbc/) has support for a smaller range of NetSuite entities but provides much better read performance. SuiteQL (JDBC) only supports token-based authentication. [Get started with NetSuite SuiteQL (JDBC).](/docs/foundry/available-connectors/netsuite-suiteql-jdbc/)
