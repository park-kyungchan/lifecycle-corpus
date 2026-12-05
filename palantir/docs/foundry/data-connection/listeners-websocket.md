---
title: "Documentation | WebSocket listeners > Overview"
source_url: "https://www.palantir.com/docs/foundry/data-connection/listeners-websocket/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# WebSocket listeners

:::callout{theme="neutral" title="Beta"}
WebSocket listeners are in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development. Contact Palantir Support to request access to WebSocket listeners.
:::

WebSocket listeners are primarily designed for real-time audio and telephony workflows, enabling bidirectional communication between external services and Foundry. Unlike [HTTPS listeners](/docs/foundry/data-connection/listeners-https/) that receive webhook requests and write to streams, WebSocket listeners maintain persistent connections for continuous data streaming into a custom WebSocket server hosted in a [compute module](/docs/foundry/compute-modules/overview/). For security considerations specific to HTTPS listeners, see [HTTPS listener security](/docs/foundry/data-connection/listeners-https-security/).

Because WebSocket connections are bidirectional, your compute module can also send responses back to the source system during an active connection. For example, in a telephony workflow, you can process incoming audio and send generated audio back to the caller in real time.

## When to use WebSocket listeners

You can use WebSocket listeners in the following situations:

* The external system uses the WebSocket protocol for data delivery.
* The integration requires bidirectional communication, for example, sending responses back during a call.
* You are processing continuous audio streams from telephony systems.

Where possible, use a provider that automatically reconnects when a WebSocket connection closes. Foundry cannot guarantee high availability for WebSocket listener connections.

## Set up a WebSocket listener

### 1. Create a WebSocket listener

1. Navigate to **Data Connection > Listeners**.
2. Select **Create new listener** and choose the WebSocket connector you need.

![The listener selection page showing available WebSocket connectors.](/docs/resources/foundry/data-connection/websocket-select-listener-page.png)

:::callout{theme="neutral" title="Connector availability"}
If the connector you require is not present, contact Palantir Support to enable it for your enrollment.
:::

### 2. Configure an endpoint

WebSocket listeners that use Foundry authentication use your enrollment's primary domain and do not require a dedicated subdomain. Follow the [Foundry authentication setup guide](/docs/foundry/data-connection/listeners-websocket-foundry-auth/) for this listener type.

For the external-system connectors listed below, configure a dedicated subdomain and allow inbound connections from the external system's IP ranges:

1. Create a listener subdomain in **Control Panel > Domains & certificates**. [Learn more about listener subdomains](/docs/foundry/data-connection/listeners-subdomains/).
2. Configure ingress to allow connections from your external system. Refer to the [Configure ingress documentation](/docs/foundry/administration/configure-ingress/).
3. Mount the subdomain to your listener. This requires approval before you can start receiving requests.

![The endpoint configuration section of the WebSocket listener setup page.](/docs/resources/foundry/data-connection/websocket-listener-configure-endpoint.png)

### 3. Configure security

Each WebSocket listener type has specific authentication requirements. Configure the appropriate credentials in the **Configure security** section of your listener's **Configure connection** page.

Next, navigate to the **Configure server** page and specify which exportable markings your listener should allow. [Learn more about WebSocket listener security](/docs/foundry/data-connection/listeners-websocket-security/).

![The exportable markings configuration section of the WebSocket listener.](/docs/resources/foundry/data-connection/websocket-listener-configure-markings.png)

### 4. Configure a compute module

WebSocket listeners route incoming data to a compute module for processing. When you create a listener, a compute module is automatically created for you—this is currently the only supported way to handle WebSocket connections in listeners.

To configure the compute module, follow the steps below:

1. From the listener's **Configuration** page, navigate to the linked compute module.
2. Add the Foundry resources your compute module needs as inputs and outputs. By default, the compute module has no permissions—you must explicitly grant access to each resource. [Learn more about configuring compute modules.](/docs/foundry/compute-modules/overview/)
3. Start your compute module and check the **Logs** tab to confirm everything is running as expected.

![The compute module configuration page linked to a WebSocket listener.](/docs/resources/foundry/data-connection/websocket-compute-module-ui.png)

## Supported WebSocket listeners

The following WebSocket listener types are available:

* [Twilio Media Streams ↗](https://www.twilio.com/docs/voice/tutorials/consume-real-time-media-stream-using-websockets-python-and-flask): Streams real-time audio from Twilio voice calls over WebSocket connections.
* [Azure Communication Services ↗](https://learn.microsoft.com/azure/communication-services/how-tos/call-automation/audio-streaming-quickstart): Streams audio from Azure Communication Services call automation workflows.
* [Genesys AudioHook ↗](https://developer.genesys.cloud/devapps/audiohook): Streams real-time audio from Genesys Cloud voice interactions using the AudioHook protocol.
* [Foundry authentication](/docs/foundry/data-connection/listeners-websocket-foundry-auth/): Connects clients using Foundry tokens to a custom WebSocket server in a compute module.

***

*All product names, logos, and brands mentioned are trademarks of their respective owners. All company, product, and service names used in this document are for identification purposes only.*
