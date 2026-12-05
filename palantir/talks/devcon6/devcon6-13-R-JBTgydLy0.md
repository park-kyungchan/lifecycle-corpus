---
event: devcon6
index: 13
video_id: R-JBTgydLy0
title: "Feature Release: SQL Studio, Incremental Job Debugging & Time Travel in the Data Plane"
url: https://www.youtube.com/watch?v=R-JBTgydLy0
duration: 1:43
session_type: feature-release
speakers:
  - name: Daniel
    role: Data Plane team, Palantir
products: [Foundry, SQL Studio, AIP, Ontology]
organizations: []
summary: Daniel from the Data Plane team presents three launches since the last DevCon. SQL Studio is generally available as a dedicated SQL environment running on managed warm compute pools with routing to engines such as Trino. Incremental job debugging now has standardized reports across resource and compute types. Time Travel lets users inspect a table at different points in time, and Data Bisect searches history for the moment a value first appeared.
keywords: [sql studio, incremental jobs, debugging, time travel, data bisect, trino, warm compute pools, sql worksheets, data plane, ontology]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-13-R-JBTgydLy0.md
corrections: 0
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Feature Release: SQL Studio, Incremental Job Debugging & Time Travel in the Data Plane

## TL;DR
- SQL Studio is now generally available as a dedicated SQL environment for interactive, low-latency analysis across data sources and the ontology.
- Queries run on fully managed warm compute pools and are dynamically routed to the most appropriate engine, including non-Spark options like Trino.
- Incremental job debugging was revamped with detailed standardized reports across every resource and compute type.
- Time Travel lets users inspect a table as it existed at different points in time and compares the changes automatically.
- Data Bisect can search history automatically to find the exact moment a value first appeared.

## Outline
1. [00:00-00:50] SQL Studio
2. [00:50-01:07] Incremental job debugging
3. [01:07-01:43] Time Travel and Data Bisect

## Transcript
### [00:00-00:50] SQL Studio

[00:00] **Daniel:** Hello, I am Daniel from the Data Plane team, and here are three of the coolest things we've built since the last DevCon. First, the SQL Studio app, which is now generally available as a dedicated SQL environment for interactive, low-latency data analysis across your data sources and ontology. Execution happens on fully managed warm compute pools and is dynamically routed to the most appropriate compute engine, including non-Spark options like Trino, which can be dramatically faster. Queries can be saved and shared as SQL worksheets. Results can be previewed as tables or charts, with context-aware AIP always ready to help you write the query and style the visualization.

### [00:50-01:07] Incremental job debugging

[00:50] **Daniel:** Second, debugging incremental jobs is now easier than ever. When an incremental job fails to run incrementally, figuring out why, like what changed, should be easy. That's why we revamped incremental job debugging with detailed, standardized reports available across every resource and compute type.

### [01:07-01:43] Time Travel and Data Bisect

[01:07] **Daniel:** Last but not least, every data engineer knows the moment a number looks wrong and you need to figure out what changed, when did it change. Well, we're introducing Time Travel for your data. Now, you can inspect a table as it existed at different points in time and see exactly how it changed. There's no need to write custom diffing logic anymore because we line up the comparison between the changes for you, and with Data Bisect, we can even automatically search through the history and find the exact moment a value first appeared. I can't wait for you to try this and count how much time you save.

## Key facts
| Fact | Value | Time |
|---|---|---|
| SQL Studio status | Generally available | 00:00 |
| SQL Studio compute | Fully managed warm compute pools, routed dynamically incl. Trino | 00:00 |
| Saved query format | SQL worksheets | 00:00 |
| Incremental job debugging | Standardized reports across every resource and compute type | 00:50 |
| Time Travel | Inspect a table at different points in time; automatic comparison | 01:07 |
| Data Bisect | Automatically finds the exact moment a value first appeared | 01:07 |

## Corrections log
None stated.
