---
title: "Documentation | Resource guides > Reset stream"
source_url: "https://www.palantir.com/docs/foundry/data-integration/reset-stream/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Reset stream

Resetting an ingest stream clears the existing records from a stream and provides an opportunity to change the stream's schema, throughput, and configuration values. This can be helpful during stream pipeline development since you can clear and update an ingest stream without replacing existing references of the stream within your Pipeline Builder pipelines.

Resets are only available for ingest streams. A reset can interrupt downstream consuming pipelines of the ingest stream, which may require a replay depending on their settings.

* [Push-based ingestion](/docs/foundry/data-connection/push-based-ingestion/) requires updating the POST URL to reference the new stream `viewRid` value.
* [Magritte-based ingestion](/docs/foundry/data-connection/set-up-streaming-sync/) requires an agent rebuild.

:::callout{theme="danger"}
Resetting streams can have irreversible effects on data. We do not recommend resetting production ingest streams because existing records will be lost.
:::

To reset a stream, follow the instructions below:

1. Open an ingest stream.
2. Select the **Details** tab.
3. In the **Stream Settings** section, select **Reset stream**.

<img alt="Stream connection details." src="./media/reset-stream-open.png">

4. You will be redirected to the stream reset page, which loads the stream's saved schema, key columns, [change data capture](/docs/foundry/data-integration/change-data-capture/) settings, and throughput. On this page, you can optionally update the schema, throughput, or configuration values. If you only want to clear data from the stream, leave those sections unchanged.

<img alt="Stream connection reset view." src="./media/reset-stream-page.png">

5. Select **Reset stream**, then select **Reset stream** again in the confirmation dialog to initiate the stream reset.

A reset preserves the stream's existing [markings](/docs/foundry/security/markings/), which cannot be edited on the reset page. To change the markings of a stream, open **View details** in the page header and select **Access**.
