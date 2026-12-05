Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/sql-warehousing

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/sql-warehousing/arrow-flight-sql.md · Documentation | SQL in Foundry > Arrow Flight SQL · copied 2026-12-05 · 102 lines
  - 19 Browse Foundry resources · 30 Read and write queries · 34 JDBC Driver · 42 › Part 1: Install the JDBC driver · 46 › Part 2: Configure the JDBC connection · 88 › (Optional) Part 3: Execute a SQL query · 100 Roles and permissions
- palantir/docs/foundry/sql-warehousing/compute-usage.md · Documentation | SQL in Foundry > Compute usage · copied 2026-12-05 · 36 lines
  - 13 Foundry compute by query type · 26 Direct reads
- palantir/docs/foundry/sql-warehousing/furnace.md · Documentation | SQL in Foundry > Furnace · copied 2026-12-05 · 43 lines
  - 13 Furnace architecture · 26 Supported compute engines · 35 Unified SQL experience
- palantir/docs/foundry/sql-warehousing/iceberg-metadata.md · Documentation | SQL in Foundry > Ad hoc Iceberg metadata updates · copied 2026-12-05 · 81 lines
  - 15 Run a metadata update · 36 Supported statements · 70 Unsupported operations
- palantir/docs/foundry/sql-warehousing/marketplace-sql-worksheets.md · Documentation | SQL in Foundry > Add SQL worksheets to a Marketplace product · copied 2026-12-05 · 36 lines
  - 15 Supported features · 28 Add SQL worksheets to products · 32 Install and upgrade
- palantir/docs/foundry/sql-warehousing/ontology-sql.md · Documentation | SQL in Foundry > Ontology SQL · copied 2026-12-05 · 254 lines
  - 13 Ontology SQL architecture · 24 Getting started with Ontology SQL · 26 › Access Ontology SQL · 30 › Write your first query · 50 › Understanding column names · 61 › Working with link types · 132 › Using variables · 166 › Reserved keywords · 174 › Best practices for performance · 214 Limitations and constraints · 216 › Query structure limitations · 222 › Data type constraints
  - 227 › Scale and performance constraints · 231 › Resource constraints · 237 › Platform constraints · 244 › Supported ontology features
- palantir/docs/foundry/sql-warehousing/overview.md · Documentation | SQL in Foundry > Overview · copied 2026-12-05 · 33 lines
  - 13 Capabilities · 24 Getting started
- palantir/docs/foundry/sql-warehousing/sql-console.md · Documentation | SQL in Foundry > SQL console · copied 2026-12-05 · 56 lines
  - 13 Accessing SQL console · 27 Using SQL console · 33 › Modes · 46 › Expanding to SQL Studio · 54 Roles and permissions
- palantir/docs/foundry/sql-warehousing/sql-definitions.md · Documentation | SQL in Foundry > Manage SQL definitions for an output · copied 2026-12-05 · 86 lines
  - 15 View SQL definitions · 34 Create additional definitions · 40 › Backfill historical data · 62 › Change an Iceberg table property · 84 Data Lineage
- palantir/docs/foundry/sql-warehousing/sql-dialect.md · Documentation | SQL in Foundry > SQL dialect · copied 2026-12-05 · 1075 lines
  - 13 Quick reference · 15 › Common operations · 52 › Commonly used functions · 64 › Table references · 77 › Key syntax notes · 83 Table creation · 128 Table alteration · 132 › Insert · 145 › Update · 163 › Delete · 173 › Merge · 187 › Alter metadata · 309 Transaction blocks · 342 Query composition · 353 › WITH clause (common table expressions) · 371 › SELECT statement · 439 › FROM clause
  - 529 › Complete query examples · 571 SQL hints · 596 Query Iceberg branches · 616 Iceberg references · 631 Introspection · 640 Functions · 644 › Array functions · 674 › Map functions · 685 › Struct functions · 691 › Date and timestamp functions · 734 › Mathematical functions · 774 › String functions · 816 › Conditional functions · 836 › Hashing functions · 847 › Conversion functions
  - 854 › Aggregate functions · 896 › Window functions · 936 › JSON functions · 945 › Misc functions · 951 › Geospatial functions · 966 Arithmetic operators · 975 Boolean operators · 993 Other expressions · 1004 › Case-when statements · 1013 › Date/time intervals · 1037 Data types
- palantir/docs/foundry/sql-warehousing/sql-examples.md · Documentation | SQL in Foundry > SQL examples · copied 2026-12-05 · 86 lines
  - 13 Tabular data · 17 › Create and read a dataset · 31 › Create and modify an Iceberg table · 59 Ontology object types · 63 › Query an object type · 71 › Query a many-to-many link · 84 Troubleshooting
- palantir/docs/foundry/sql-warehousing/sql-functions.md · Documentation | SQL in Foundry > Ontology SQL functions · copied 2026-12-05 · 49 lines
  - 15 Define your function with SQL · 33 Publish your function · 43 Use your function
- palantir/docs/foundry/sql-warehousing/sql-permissions.md · Documentation | SQL in Foundry > SQL permissions · copied 2026-12-05 · 44 lines
  - 15 Relevant operations · 33 Custom role configurations · 40 AI-assisted query generation
- palantir/docs/foundry/sql-warehousing/sql-studio.md · Documentation | SQL in Foundry > SQL Studio · copied 2026-12-05 · 113 lines
  - 17 Accessing SQL Studio · 27 Modes · 33 › Data mode · 46 › Object mode · 50 Worksheets · 54 Writing and running queries · 74 AI-assisted query generation · 88 Previewing and visualizing results · 98 Ontology SQL functions · 102 Connecting external tools · 111 Roles and permissions
- palantir/docs/foundry/sql-warehousing/worksheets.md · Documentation | SQL in Foundry > SQL worksheets · copied 2026-12-05 · 51 lines
  - 13 Scratchpad · 19 Save a worksheet · 30 Save and restore versions · 36 Share and edit worksheets · 45 Publish an Ontology SQL function · 49 Add worksheets to Marketplace products
