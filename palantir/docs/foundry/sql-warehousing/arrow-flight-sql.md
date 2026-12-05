---
title: "Documentation | SQL in Foundry > Arrow Flight SQL"
source_url: "https://www.palantir.com/docs/foundry/sql-warehousing/arrow-flight-sql/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Arrow Flight SQL

:::callout{theme="neutral" title="Beta"}
Arrow Flight SQL support is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development. Contact Palantir Support to request enabling Arrow Flight SQL.
:::

[Arrow Flight SQL ↗](https://arrow.apache.org/docs/format/FlightSql.html) is a protocol for interacting with SQL servers. Arrow Flight SQL uses the Apache Arrow in-memory format and Flight RPC protocol for efficient and portable data transfer.

Foundry implements the Arrow Flight SQL protocol, meaning that any Flight SQL client can connect to Foundry, enabling many third-party connections without the need for custom configuration.

## Browse Foundry resources

Arrow Flight SQL maps Foundry resources to standard relational database concepts. SQL clients display resources using the following hierarchy:

| Foundry concept | SQL concept |
|---|---|
| No separate catalog hierarchy | One null catalog, which clients may display as an empty string |
| Project | Schema, identified by its complete Foundry project path |
| Tabular resource | Table, identified by its complete Foundry resource path |
| Field | Column |

## Read and write queries

Flight SQL can read tabular resources and write to Furnace-managed outputs using the [Foundry SQL dialect](/docs/foundry/sql-warehousing/sql-dialect/). This differs from the public [Execute SQL Query REST API](/docs/foundry/api/v2/sql-queries-v2-resources/sql-queries/execute-sql-query/), which is read-only.

## JDBC Driver

Arrow Flight SQL offers a [JDBC driver ↗](https://arrow.apache.org/java/main/flight_sql_jdbc_driver.html) that can be used with any JDBC-based client application, such as [DBeaver ↗](https://dbeaver.io/), [DataGrip ↗](https://www.jetbrains.com/datagrip/), or others. Follow the instructions below to set up and use the JDBC driver in Foundry.

:::callout{theme="warning" title="Timestamp display"}
As of version 19.0.0, the Flight SQL JDBC driver can display incorrect timestamp values when the client application's local timezone is not UTC. Depending on how the application reads timestamps, the timezone offset may be applied in the wrong direction. The displayed time can be wrong by twice the local UTC offset — for example, a client in UTC+1 may show timestamps two hours behind the correct value. If your client application supports configuring its timezone, we recommend setting it to UTC.
:::

### Part 1: Install the JDBC driver

Download the [JDBC driver (.jar file) ↗](https://mvnrepository.com/artifact/org.apache.arrow/flight-sql-jdbc-driver). Once downloaded, place the file into the appropriate location as specified in the client application's documentation for configuring JDBC connections.

### Part 2: Configure the JDBC connection

The JDBC connection string format is:

```
jdbc:arrow-flight-sql://<FOUNDRY_HOSTNAME>:443
```

* `FOUNDRY_HOSTNAME` is the hostname of your Foundry environment (such as `subdomain.palantirfoundry.com`).

If the JDBC client requires the driver class to be specified explicitly, specify `org.apache.arrow.driver.jdbc.ArrowFlightJdbcDriver`.

#### Authenticate with a token

Authenticate using a security token generated from the **Settings** page in Foundry. See the [user-generated tokens](/docs/foundry/platform-security-third-party/user-generated-tokens/) documentation for instructions on how to obtain a token.

If the client application provides username and password fields, set the username to `token` and the password to your user-generated token. This is the recommended way to provide the token.

If the client application does not provide separate credential fields, include the token directly in the connection string instead:

```
jdbc:arrow-flight-sql://<FOUNDRY_HOSTNAME>:443/?token=<TOKEN>
```

#### Authenticate with OAuth 2.0 client credentials

For service-to-service connections, you can authenticate using the OAuth 2.0 client credentials flow with a registered third-party application instead of a user-generated token. The third-party application must be registered as a [confidential client](/docs/foundry/platform-security-third-party/register-3pa/) configured with a client secret. Public clients are not supported.

Set the following connection properties on the JDBC driver:

| Property | Value |
|---|---|
| `oauth.flow` | `client_credentials` |
| `oauth.tokenUri` | `https://<FOUNDRY_HOSTNAME>/multipass/api/oauth2/token` |
| `oauth.clientId` | The client ID of your registered third-party application. |
| `oauth.clientSecret` | The client secret of your registered third-party application. |
| `oauth.scope` | `foundry-sql-server:query` |

The client application must be granted the relevant SQL operations on the resources it queries. See [SQL permissions](/docs/foundry/sql-warehousing/sql-permissions/) for details.

For the full set of OAuth options supported by the driver, see the [Flight SQL JDBC driver OAuth documentation ↗](https://arrow.apache.org/java/main/flight_sql_jdbc_driver.html#oauth-2-0-authentication).

### (Optional) Part 3: Execute a SQL query

If supported by the client application, test a SQL query that returns rows from a Foundry dataset:

```sql
SELECT * FROM `/Path/To/Dataset` LIMIT 10
```

The client application may instead allow you to browse projects and select datasets to access data.

For the full set of JDBC connection parameters, see [the Flight SQL documentation ↗](https://arrow.apache.org/java/main/flight_sql_jdbc_driver.html).

## Roles and permissions

Access to SQL queries via Arrow Flight SQL is governed by SQL permissions. See [SQL permissions](/docs/foundry/sql-warehousing/sql-permissions/) for more details.
