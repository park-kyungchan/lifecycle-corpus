# Feature Release: SQL Studio, Incremental Job Debugging & Time Travel in the Data Plane | DevCon 6

- **Event**: `devcon6` (#13)
- **URL**: https://www.youtube.com/watch?v=R-JBTgydLy0
- **Duration**: `1:43` (`103`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=1`, `input_tokens=9387`, `output_tokens=321`)

---

- [00:00] Hello, I am Daniel from the Data Plane team, and here are three of the coolest things we've built since the last DevCon. First, SQL Studio app, which is now generally available as a dedicated SQL environment for interactive low-latency data analysis across your data sources and ontology. Execution happens on fully managed warm compute pools and is dynamically routed to the most appropriate compute engine, including non-Spark options like Trino, which can be dramatically faster. Queries can be saved and shared as SQL worksheets. Results can be previewed as tables or charts, with context-aware AIP always ready to help you write the query and style the visualization. Second, debugging incremental jobs is now easier than ever. When an incremental job fails to run incrementally, figuring out why, like what changed, should be easy. That's why we revamped incremental jobs debugging with detailed standardized reports available across every resource and compute type. Last but not least, every data engineer knows the moment a number looks wrong and you need to figure out what changed, when did it change. Well, we're introducing Time Travel for your data. Now, you can inspect a table as it existed at different points in time and see exactly how it changed. There's no need to write custom diffing logic anymore because we line up the comparison between the changes for you, and with Data Bisect, we can even automatically search through the history and find the exact moment a value first appeared. I can't wait for you to try this and count how much time you save.
