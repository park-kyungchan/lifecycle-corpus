---
title: "How can I call SQL on Ontology from Functions?"
source_url: "https://community.palantir.com/t/6789"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-06-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "46a6db067d19291bfa15fd0a200799646b7b742a481a7b3077c0e65910df54ca"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# How can I call SQL on Ontology from Functions?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-06-18T13:07:57.193Z updated=2026-06-18T13:07:57.193Z -->

I’m writing a function that queries the Ontology. I would like to use a SQL syntax to query the Ontology.

It seems that functions don’t have enough permissions to perform this query (`missingScope": "api:usage:sql-queries-execute`). What is the workaround to perform such queries ?

Context: Some users prefer the syntax in SQL to perform particular operations (joins and aggregation)

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2026-06-22T19:01:19.016Z updated=2026-06-22T19:02:21.829Z -->

Here is the code in Typescript and Python for minimal SQL calls from Functions.

Typescript v2 - SQL calling the Ontology

```
import { Client } from "@osdk/client";
import { SqlQueries } from "@osdk/foundry";

export default async function doSQLOntologyQuery(
  client: Client, // This parameter gets populated by Foundry at runtime
  prompt: string
): Promise<string> {
  const sqlQuery: SqlQueries.ExecuteOntologySqlQueryRequest = {
    query: "SELECT * FROM `ri.ontology.main.object-type.052d5f87-6ea0-49fe-8bca-bb2fd19e21b1`",
    // parameters: Parameters;
    rowLimit: 100,
    dryRun: false,
  };

  const result: SqlQueries.QueryStatus = await SqlQueries.SqlQueries.execute(
    client,
    sqlQuery
  );
  console.log(result);
  return "success";
}

```

Typescript v2 - SQL calling datasets

```
import { Client } from "@osdk/client";
import { SqlQueries } from "@osdk/foundry";

export default async function doSQLOntologyQuery(
  client: Client, // This parameter gets populated by Foundry at runtime
  prompt: string
): Promise<string> {
  const sqlQuery: SqlQueries.ExecuteOntologySqlQueryRequest = {
    query: "SELECT * FROM `ri.dataset....`",
    // parameters: Parameters;
    rowLimit: 100,
    dryRun: false,
  };

  const result: SqlQueries.QueryStatus = await SqlQueries.SqlQueries.execute(
    client,
    sqlQuery
  );
  console.log(result);
  return "success";
}

```

Python - SQL calling datasets or Ontology (in same snippet)

```
from foundry_sdk.v2.sql_queries.models import Parameters
from foundry_sdk.v2.sql_queries.sql_query import core
from foundry_sdk.v2.sql_queries.sql_query import SqlQueryClient

from functions.api import function
from foundry_sdk import FoundryClient
import base64
import typing

@function
def test_platform_api() -> str:
    client: FoundryClient = FoundryClient()
    result = client.admin.User.get("e1e95c4a-b6fd-448c-88b5-a3fd40acfaec")
    return result

@function
def sqlQuery() -> str:
    foundry_client: FoundryClient = FoundryClient()

    sqlQueryClient: SqlQueryClient = foundry_client.sql_queries.SqlQuery

    sqlQueryClient.execute(
        query= "SELECT * FROM `ri.dataset.main.object-type...`",
        fallback_branch_ids= ["master"],
        serialization_format= "CSV",
        request_timeout= core.Timeout(100),
    )
    sqlQueryClient.execute_ontology(
        query= "SELECT * FROM `ri.ontology.main.object-type.052d5f87-6ea0-49fe-8bca-bb2fd19e21b1`",
        dry_run= False,
        parameters= Parameters(),
        preview= True,
        row_limit= 100,
        request_timeout= core.Timeout(100),
    )

    return "test"

```

See https://www.palantir.com/docs/foundry/functions/platform-sdk#use-platform-apis

**Unfortunately, those queries currently fail with `"missingScope": "api:usage:sql-queries-execute"` as this particular endpoints are not enabled to be hit from the function code repository environement.**

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2026-07-16T12:11:14.571Z updated=2026-07-16T12:11:14.571Z -->

While this scope is getting added to osdk tokens, you can try using sql native functions: https://www.palantir.com/docs/foundry/sql-warehousing/sql-functions/.

These can be called by other functions too.
