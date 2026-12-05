---
title: "Documentation | Pipeline Builder Transforms > Date distribution"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/dateDistributionV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Date distribution

> Supported in: Batch

Computes the distribution of dates/timestamps in a specified column.

**Transform categories**: Datetime

## Declared arguments

* **Column:** Column to compute distribution for.<br>*Column\<Date | Timestamp>*
* **Dataset:** Dataset to apply distribution to.<br>*Table*
* **End time:** End time for distribution. Any time after will be ignored.<br>*Literal\<Date | Timestamp>*
* **Start time:** Start time for distribution. Any time before will be ignored.<br>*Literal\<Date | Timestamp>*
* **Time bucket:** The time unit to use for buckets.<br>*Enum\<Day, Hour, Minute, Month, Second, Week, Year>*
