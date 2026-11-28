# Feature Release: Query the Ontology Directly in Ontology SQL | DevCon 6

- **Event**: `devcon6` (#17)
- **URL**: https://www.youtube.com/watch?v=hFbogwIcuEk
- **Duration**: `1:01` (`61`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=1`, `input_tokens=5635`, `output_tokens=222`)

---

- [00:03] Hey, I'm Gaetan from Object Set Service. Have you ever been frustrated that you had to use Object Sets to query your ontology? Me, too. Which is why we're excited to announce Ontology SQL. We have rewritten our ontology query engine to be able to parse, plan, optimize, and run SQL directly against the ontology storage. We support all ontology governance primitives and ontology modeling primitives, such as interfaces, derived properties, branching, scenarios, using the Spark SQL and ANSI dialect. We have released a platform SDK endpoint so that you can leverage this today in your use cases both within Foundry and in third-party apps, such as OSDK. We went even further and developed SQL native functions, a new kind of Foundry functions. Powered by the new declare statement from Spark, you can parameterize your SQL queries, and these parameters will become Foundry parameters. Not only are the SQL functions more expressible than their counterparts, but they're also cheaper and faster. Thank you, and I can't wait for you to try this out.
