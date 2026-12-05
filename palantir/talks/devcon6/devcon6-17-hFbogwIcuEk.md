---
event: devcon6
index: 17
video_id: hFbogwIcuEk
title: "Feature Release: Query the Ontology Directly in Ontology SQL"
url: https://www.youtube.com/watch?v=hFbogwIcuEk
duration: 1:01
session_type: feature-release
speakers:
  - name: Gaetan
    role: Object Set Service, Palantir
products: [Ontology SQL, Ontology, Foundry, OSDK]
organizations: []
summary: Gaetan of Object Set Service announces Ontology SQL, a rewritten ontology query engine that parses, plans, optimizes and runs SQL directly against ontology storage. It supports ontology governance and modeling primitives such as interfaces, derived properties, branching and scenarios, using the Spark SQL and ANSI dialect. A platform SDK endpoint is released, and SQL native functions are a new kind of Foundry function with parameters from the DECLARE statement.
keywords: [ontology sql, object sets, query engine, spark sql, ansi, interfaces, derived properties, branching, scenarios, sql native functions, osdk]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-17-hFbogwIcuEk.md
corrections: 2
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Feature Release: Query the Ontology Directly in Ontology SQL

## TL;DR
- Ontology SQL runs SQL directly against ontology storage through a rewritten ontology query engine that parses, plans, optimizes and executes queries.
- It supports governance primitives and modeling primitives including interfaces, derived properties, branching and scenarios.
- It uses the Spark SQL and ANSI dialect.
- A platform SDK endpoint is released for use within Foundry and in third-party apps such as OSDK.
- SQL native functions are a new kind of Foundry function; the Spark DECLARE statement turns query parameters into Foundry parameters, and they are described as more expressive, cheaper and faster.

## Outline
1. [00:03-00:25] Announcing Ontology SQL
2. [00:25-00:42] Supported primitives and access
3. [00:42-01:01] SQL native functions

## Transcript
### [00:03-00:25] Announcing Ontology SQL

[00:03] **Gaetan:** Hey, I'm Gaetan from Object Set Service. Have you ever been frustrated that you had to use Object Sets to query your ontology? Me, too. Which is why we're excited to announce Ontology SQL. We have rewritten our ontology query engine to be able to parse, plan, optimize, and run SQL directly against the ontology storage.

### [00:25-00:42] Supported primitives and access

[00:25] **Gaetan:** We support all ontology governance primitives and ontology modeling primitives, such as interfaces, derived properties, branching, scenarios, using the Spark SQL and ANSI dialect. We have released a platform SDK endpoint so that you can leverage this today in your use cases both within Foundry and in third-party apps, such as OSDK.

### [00:42-01:01] SQL native functions

[00:42] **Gaetan:** We went even further and developed SQL native functions, a new kind of Foundry function. Powered by the new DECLARE statement from Spark, you can parameterize your SQL queries, and these parameters will become Foundry parameters. Not only are the SQL functions more expressive than their counterparts, but they're also cheaper and faster. Thank you, and I can't wait for you to try this out.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Engine | Rewritten ontology query engine: parse, plan, optimize, run SQL on ontology storage | 00:03 |
| Dialect | Spark SQL and ANSI | 00:25 |
| Primitives supported | Interfaces, derived properties, branching, scenarios; governance and modeling primitives | 00:25 |
| Access | Platform SDK endpoint, usable in Foundry and third-party apps | 00:25 |
| SQL native functions | New kind of Foundry function; DECLARE parameters become Foundry parameters | 00:42 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:50 | declare statement | DECLARE statement | high | SQL keyword |
| 00:55 | expressible | expressive | medium | Likely intended word |
