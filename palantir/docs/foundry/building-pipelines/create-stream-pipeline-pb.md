---
title: "Documentation | Getting started > Create a streaming pipeline with Pipeline Builder"
source_url: "https://www.palantir.com/docs/foundry/building-pipelines/create-stream-pipeline-pb/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Create a streaming pipeline with Pipeline Builder

In this tutorial, we will use Foundry Streaming and Pipeline Builder to create a simple pipeline with an output of a single dataset with information on sensor temperatures. You will learn how to create a stream in Foundry, push records into that stream, and transform them in Pipeline Builder.

## Part 1. Initial setup

First, we need to create a new stream.

1. When logged into Foundry, navigate to a [Project](/docs/foundry/compass/move-and-share-resources/) in Foundry, select **+ New** in the top right corner, then select **Stream**. <br><br>
   ![Screenshot of stream create dropdown](/docs/resources/foundry/building-pipelines/stream-create-dropdown.png) <br><br>
2. Next, you will need to define your stream. For this guide, we will create a simple one partition stream and manually push records to it.

On the **Configure stream** step, enter a name and destination Project. Select **Normal** for the throughput and define a basic schema as: **sensor\_id:** `String`, **temperature:** `Double`.

3. Select **Continue** to create the stream and open the **How to push data** step.

## Part 2. Push records into the stream

We are now ready to connect our stream. At this point, we could set up a streaming data ingestion task with a [source](/docs/foundry/data-integration/source-type-overview/). For this tutorial, we will instead manually push records to the stream with **Curl.**

1. On **How to push data**, select **Personal token** in the **Authenticate with** card.

2. Follow the prompts to generate a short-lived personal token and enter it in the card.

   Personal tokens should not be used for production pipelines. Production pipelines should use an [OAuth token workflow](/docs/foundry/platform-security-third-party/writing-oauth2-clients/#oauth2-api-reference).

3. Select **Curl (bash)** in the **Push to Foundry** card and copy the generated command.

4. Run the command in a Bash terminal. Select **Test manually** to view the record in **Stream preview**.

You have now ingested streaming data in real time. Next, transform that data.

## Part 3. Transform a stream

1. Select **Go to live stream** to open your stream in Dataset Preview. Open Pipeline Builder and select **New pipeline**.

2. In the **Create new pipeline** modal, select the **Streaming pipeline** type, and select **Create Pipeline**.

![Screenshot of create builder stream pipeline](/docs/resources/foundry/building-pipelines/create-new-stream-pipeline.png)

Select **Add datasets**, choose the stream you created, then select **Add datasets** to add it to the graph.

Selecting the input stream node will display a preview of the data. The preview runs on a cold storage view of the stream; records from the stream will be delayed before they appear.

![Screenshot of builder graph with input stream](/docs/resources/foundry/building-pipelines/stream-input-pb.png)

3. Click on the input stream node on the graph and select the **Transform** action (the blue **T** icon next to the input node).

   This will open a list of all transforms currently supported for streams based on the input types of the columns in the stream. For this tutorial, we will convert all `sensor_ids` to uppercase, remove any whitespace on them, and filter by temperatures exceeding three degrees. <br><br>
   ![Screenshot of builder stream transform dropdown](/docs/resources/foundry/building-pipelines/stream-transform-dropdown.png) <br><br>
4. Select the **Uppercase** transform, choose the `sensor_id` column, and click **Apply**. <br><br>
   ![Screenshot of builder stream uppercase transform](/docs/resources/foundry/building-pipelines/stream-uppercase-transform-pb.png) <br><br>
5. Then, search for the **Trim whitespace** transform and select it. Choose the `sensor_id` column again, and click **Apply**. <br><br>
   ![Screenshot of builder trim whitespace transform](/docs/resources/foundry/building-pipelines/stream-trim-whitespace-transform-pb.png) <br><br>
6. For the final transform, first search for the **Filter** transform and choose **Keep rows**. Then, select the `temperature` column, set the filter to **greater than** `3`, and select **Apply**. <br><br>
   ![Screenshot of builder filter transform](/docs/resources/foundry/building-pipelines/stream-filter-transform-pb.png) <br><br>
7. Click **Apply all changes** to the top right of your screen. Then, select **Back to graph** to return to your pipeline. <br><br>
   ![Screenshot of builder graph with transform](/docs/resources/foundry/building-pipelines/stream-transform-graph.png) <br><br>
8. Select the **Transform path** node we just created, then click **New dataset**. <br><br>
   ![Screenshot of builder graph creating new output](/docs/resources/foundry/building-pipelines/stream-transform-new-dataset-pb.png) <br><br>
9. In the top right corner of the application, first click **Save** to apply all new changes to your pipeline. Then, click **Deploy** and **Deploy pipeline**.

:::callout{theme="neutral" title="Deployment validation"}
Before deployment begins, Foundry validates that the pipeline is deployable. This validation checks whether the pipeline configuration and required resources are ready for deployment. If validation fails, review the messages in the deployment dialog, resolve each issue, save your changes, and deploy again. <br> <br>
If you save your changes without deploying them, your pipeline logic will **not** update to the latest changes. You must deploy the pipeline to capture changes to transform logic.
:::

![Screenshot of builder graph deploy dropdown](/docs/resources/foundry/building-pipelines/stream-builder-graph.png)

10. Select the output stream node you just created, then click on the stream name above the **Data preview** section at the bottom of your graph.

![Screenshot of builder graph with deployed output](/docs/resources/foundry/building-pipelines/stream-deployed-builder-graph.png)

This will take you to the stream preview page with the output stream from your transform.

The streaming cluster takes about one minute to start, so you may not see records immediately. Once running, however, the cluster will process all new records in real time.

![Screenshot of output stream](/docs/resources/foundry/building-pipelines/stream-view-output.png)

## Next steps

Now that you know how to create a simple streaming pipeline, learn more about managing streams by exploring how to [debug a failing stream](/docs/foundry/optimizing-pipelines/debug-stream/). For more advanced transform functionality, learn more about [Pipeline Builder](/docs/foundry/pipeline-builder/overview/).
