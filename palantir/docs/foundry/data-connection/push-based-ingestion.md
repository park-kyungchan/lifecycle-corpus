---
title: "Documentation | Data Connection > Push data into a stream"
source_url: "https://www.palantir.com/docs/foundry/data-connection/push-based-ingestion/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Push data into a stream

Most data ingestion in Foundry focuses on pulling data from a source system and syncing it into a dataset or stream.

With streams, Foundry supports **push-based ingestion** to support event-based workflows.

If you already have a Foundry source configured for your data, you may want to connect with that source instead. Learn how to [set up a streaming sync](/docs/foundry/data-connection/set-up-streaming-sync/) with an existing source, or learn how to [set up a Kafka source](/docs/foundry/available-connectors/kafka/).

If you need to receive inbound webhooks from systems that cannot properly authenticate with Foundry or conform to standard stream schemas, consider using [listeners](/docs/foundry/data-connection/listeners-overview/).

Push-based record ingestion in Foundry follows the same principles as typical REST services. Through a series of REST endpoints, we expose a push-based API that can consume records and write them into streams and datasets. The following high-level information is required to push into a stream:

* The dataset resource identifier of the stream.
* The name of the branch.
* A token to authenticate the request.

Below, we will discuss the steps required to push data into a stream:

1. [Set up](#part-1-initial-setup) a new stream.
2. [Push records](#part-2-push-records-into-the-stream) into the stream.
3. [Share](#part-3-share-the-stream) the stream.
4. [Test](#part-4-test-the-stream) the stream.

## Part 1. Initial setup

First, begin the stream creation workflow.

1. Log into Foundry.
2. Navigate to a [Project](/docs/foundry/compass/move-and-share-resources/).
3. Select **+ New** in the top right corner.
4. Scroll down and select **Stream**.

<img alt="Create stream" src="./media/stream-create@2x.png">

The stream setup form opens on the **Configure stream** step. The left rail of the form lists the remaining steps, **How to push data** and **Test manually (optional)**.

This form covers streams that receive records through the Foundry streaming API. To create a stream from a connector such as Kafka, Kinesis, or Azure, use [Data Connection](/docs/foundry/data-connection/set-up-streaming-sync/) instead.

On **Configure stream**, give the stream a name, choose the Project it will be created in, and define the schema, throughput, and keys for the stream.

* **Schema** defines the structure and types of your stream data.
* **Throughput** represents the data processing rate and will impact the number of partitions used in your stream. Learn more in our [throughput](/docs/foundry/building-pipelines/streaming-performance-considerations/#throughput) and [partitions](/docs/foundry/data-integration/streams/#partitions) documentation.
* **Keys** are used to guarantee ordering for unique IDs when using multiple partitions. Learn more in our [streaming keys](/docs/foundry/building-pipelines/streaming-keys/) documentation.

For this tutorial, we will create a simple single partition stream.

* Set the schema to `sensor_id: String`, `temperature: Double`, and `created_at: Timestamp`.
* Set the throughput to `Normal`.

Then, configure your stream.

* Automatically generate schema from an existing JSON blob by selecting the `Generate from JSON sample...` button and pasting in your existing JSON blob.
* Select **Key** next to a column to add it to the stream key, and **Nullable** to allow empty values.
* Set up [change data capture](/docs/foundry/data-integration/change-data-capture/) if you are streaming real-time updates from a relational database. Change data capture requires at least one key column and a Boolean column that is not a key.
* Consider the parallelism requirements of your stream to determine if you need higher throughput settings. Review our [partitions](/docs/foundry/data-integration/streams/#partitions) documentation for more information.
* Consider setting a key for ordering guarantees when using multiple partitions.
* If your enrollment uses [markings](/docs/foundry/security/markings/), select the markings to apply to the stream. You can only select markings allowed by the destination Project.

You must address all validation errors before you can continue. Hover over the **Continue** button at the bottom right of the page for details about any remaining errors.

Select **Continue** to create the stream. The form then advances to the **How to push data** step, where you can specify how to connect to the streaming data.

## Part 2. Push records into the stream

We are now ready to connect our stream. Any language or technology that can make HTTP requests can be used to push records. If you want to ingest data through a Foundry sync instead of pushing the data into Foundry, review how to [set up a streaming sync](/docs/foundry/data-connection/set-up-streaming-sync/).

1. On the **How to push data** step, expand **Stream details** to copy the identifiers that the push API requires: **Dataset RID**, **Latest view RID**, and **Branch ID**.

2. Next, select an authentication mechanism in the **Authenticate with** card. We support two ways to authenticate the request:

   * **Third-party application (recommended):** This method uses an OAuth2 workflow to create a secure token that can be used to push records into your stream.
   * **Personal token:** This method uses a short-lived, user-generated token for testing purposes only. Records are pushed with your user information.

3. For this tutorial, choose the **Third-party application** method. You need an application that authenticates with the client credentials grant, so that Foundry issues it a client ID, a client secret, and a service user. Create that application through whichever route is available on your enrollment:

   * **Developer Console (recommended):** [Set up client credentials](/docs/foundry/consumer-mode/client-credentials-setup/), choosing **Backend service** on the **Application type** page and **Application permissions** on the **Permissions** page. Once you have the client ID and secret, continue with step 10 below. Choosing **Application permissions** enables the client credentials grant.
   * **Control Panel:** If Developer Console is not enabled for you, follow [Registering third-party applications](/docs/foundry/platform-security-third-party/register-3pa/) to register a confidential client with the client credentials grant enabled. Steps 4 through 9 below walk through this route.

   Either route requires the `api:use-streams-write` operation in the application's operation restrictions before it can push records into the stream; see [Operation restrictions](/docs/foundry/developer-console/application-restrictions/#operation-restrictions).

4. **Control Panel route:** Select **Create confidential application in Control Panel** to open the third-party application management page in your Foundry platform settings.

5. Select **Register new application** at the top right of your screen.

    <img alt="Third party new app" src="./media/stream-third-party-register@2x.png">

6. Choose a name, and set the client type to **Server application**.

    <img alt="Third party create app" src="./media/stream-third-party-register-new@2x.png">

7. Select **Create,** and you will be presented with your client ID and secret.

   :::callout{theme="warning"}
   The client secret will not be accessible once you leave this page. Be sure to store it in a secure location.
   :::

8. **Control Panel route:** Return to the **Third-party applications** management page in your Foundry platform settings, then enable the **Client credentials grant** setting.

    <img alt="Configure grant" src="./media/stream-third-party-app-server@2x.png">

9. Select **Save** in the upper right corner.

10. Return to the **Authenticate with** card, select your application by name or client ID, and paste the client secret. If the application cannot be selected, verify that the client credentials grant and stream write operation are enabled.

11. Review the **Push to Foundry** card for examples in **Curl (bash)**, **Node.js**, **Python**, and **Java**. Streams with a single binary column only offer the Curl example.

## Part 3: Share the stream

Now, we need to share the stream with the application we created so that its service user can write records.

1. First, find the client ID of the application you selected in the **Authenticate with** card.

2. Next, select **Share** on the top right to open the **Roles** tab of the stream **Details** sidebar to the right side of your screen.

    <img alt="Share third party app" src="./media/stream-share-third-party-app@2x.png">

3. Copy and paste the client ID into the **Roles** search field to find the application you created. Select the **+** to search for and choose the `Editor` role.

4. Choose **Save** at the bottom of the side panel to share the stream.

5. Return to the stream setup form.

## Part 4: Test the stream

You can test the stream from your own environment with the generated code examples, or from the **Test manually (optional)** step of the setup form.

### Push records with the generated code

The **Push to Foundry** card provides code examples that can be used to push test records into the stream. For this example, we are using Curl.

Before running Curl commands, be sure to install [jq ↗](https://jqlang.org/) for command line JSON parsing.

1. First, copy the Curl example. It contains two commands: the first hits Foundry’s OAuth2 endpoint, providing you with an access token you can use to push records.

2. Execute only the first command in a Bash terminal to obtain an access token.

   Once the command is executed, you will have an available variable called `$ACCESS_TOKEN`. You will use this variable in the next command to push records.

   The second command will use Curl to hit a Foundry endpoint with a post request that contains the records we want to insert into the stream. The command is prepopulated with a dummy record to push into the stream, but you could provide any data in the HTTP request that adheres to the schema of the stream.

3. Copy and paste the second command into the same terminal and execute it.

   If the command is successful, you will see records appear in the stream.

    <img alt="View records" src="./media/stream-view-records@2x.png">

To change the data pushed into the stream, modify the data parameter of the post request.

```
[{ \"value\": {\"sensor_id\":\"sensor4\",\"temperature\":4.132} }]
```

### Submit a record from the setup form

You can also send test records into the stream from the user interface. Select **Test manually** in the bottom right corner of the **How to push data** step to open the **Test manually (optional)** step.

:::callout{theme="danger" title="Clearing a stream permanently deletes all records"}
Use a separate stream for testing. Before clearing test records, verify that the stream contains no production data. **Clear stream records** deletes every record in the stream and cannot be undone.
:::

1. The **Submit a test record (JSON)** card contains a sample record generated from your schema. Edit the JSON as needed, then select **Submit record**. Select **Reset JSON** to restore the generated sample.

   Records must match the stream schema. Timestamp keys must be provided as epoch milliseconds.

2. The **Stream preview** card shows up to the four most recent records pushed to the stream.

To clear a test stream, select **Clear stream records** in **Stream preview**, then type `CLEAR` to confirm.

### Return to the push guidance later

For an existing stream that receives records through the streaming API, open the stream in [Dataset Preview](/docs/foundry/dataset-preview/overview/) with the view set to live rather than **Archive**, then select the **Details** tab. The **How to push data** and **Manual testing** tabs repeat the guidance, code examples, and testing controls from the setup form.

## Next  steps

Now that you have successfully pushed data into a stream, you are ready to start transforming your data. Select **Go to live stream** to open the stream in Dataset Preview. Follow [Part 3: Transform a stream](/docs/foundry/building-pipelines/create-stream-pipeline-pb/#part-3-transform-a-stream) to add it to a streaming pipeline in Pipeline Builder.
