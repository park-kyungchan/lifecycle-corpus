---
title: "Dataset basics"
source_url: "https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/datasets/dataset-basics/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is pageProps.page.content.markdown of the API reference page as the publisher serves it, nothing rewritten."
---
A Foundry stream is a combination of a streaming dataset (for "cold storage") and a buffer of data (for "hot
storage"). Streams are particularly useful for workflows that require second-level latency and constant
compute, such as real-time operational data analysis and processing.

Each branch of the streaming dataset can have one active stream.

For more information on streaming datasets,
[review Streams documentation.](/docs/foundry/data-integration/streams/)
