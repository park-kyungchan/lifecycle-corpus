---
title: "Documentation | Bring your own model > Models backed by compute modules"
source_url: "https://www.palantir.com/docs/foundry/aip/compute-module-backed-models/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Models backed by compute modules

Compute-module-backed models allow you to host a large language model server in a [compute module](/docs/foundry/compute-modules/overview/) and register it as a first-class model in AIP. The registered model appears in the model selector across all [supported applications](/docs/foundry/aip/bring-your-own-model/#supported-applications-and-features), just like a Palantir-provided model or a REST API registered model.

This approach is suited for two primary scenarios:

* **[Self-hosting models on your own compute](/docs/foundry/aip/self-host-models/):** You can use models backed by compute modules to run open-source or custom models on your own GPUs for data sovereignty, on-premise or air-gapped deployments, cost control, or early access to newly released models.
* **[Building a custom proxy or federation layer](/docs/foundry/aip/build-a-proxy-or-federation-layer/):** You can use models backed by compute modules to remap API formats, inject prompts, redact data before it reaches an external provider, or federate requests across multiple providers behind a single registered model.

## Prerequisites

Your compute module application must meet the following requirements before you register it as a model source:

* **Serve a supported provider API format:** Your container must expose an API that conforms to one of the [supported provider API formats](/docs/foundry/aip/llm-provider-compatible-apis/). Inference servers such as vLLM and Ollama expose a compatible API by default.
* **Set the application port:** You must add an `application.port` label in your Dockerfile pointing to the port your model server listens on. For example `LABEL application.port='8000'`. For general container guidance, review the [compute modules containers documentation](/docs/foundry/compute-modules/containers/). <br><br>
  ![The application.port label set to 8000 in a Dockerfile.](/docs/resources/foundry/aip/cm-dockerfile-label.png) <br><br>
* **Set minimum replicas to at least one:** Configure your compute module with a minimum of one replica. Review the documentation on [minimum replicas](/docs/foundry/compute-modules/scaling/#minimum-replicas) for details. <br><br>
  ![The replica configuration settings for a compute module.](/docs/resources/foundry/aip/cm-replica-configuration.png) <br><br>

## Register and use the model

:::callout{theme="warning"}
You must be an **Enrollment administrator** to register a model.
:::

After your compute module is running, register it as a model in Control Panel:

1. Navigate to the **AIP settings** extension and select the **Registered models** tab. <br><br>
   ![The Registered models tab in Control Panel showing registered models and the Register a model button.](/docs/resources/foundry/aip/registered-models-homepage.png) <br><br>
2. Select **Register a model**.
3. Choose your compute module as the source. <br><br>
   ![The Register a model page in Control Panel with a compute module selected as the source.](/docs/resources/foundry/aip/cm-registration-source-selection.png) <br><br>
4. Configure the **Model ID**. Set this to the identifier your model server expects, such as the model name used by your inference server.
5. Define the model's capabilities. Enabling **Reasoning**, **Structured outputs**, and **Tool calling** ensures [AI FDE](/docs/foundry/ai-fde/overview/) and [AIP Analyst](/docs/foundry/aip-analyst/overview/) can use the model.
6. Optionally, configure the model's **Data access** policy. If you leave this policy unconfigured, the enrollment policy applies. A model-specific policy completely replaces the enrollment policy. Review how to [control LLM data access with mandatory Markings](/docs/foundry/aip/control-llm-data-access-with-markings/).
7. Define rate limits for the model. Review [Features supported for registered models](/docs/foundry/aip/bring-your-own-model/#features-supported-for-registered-models) for details on enrollment and user rate limits.
8. Enable registered model access for your enrollment or for specific user groups.

Your registered model will now appear in the model selector across all [supported applications](/docs/foundry/aip/bring-your-own-model/#supported-applications-and-features).

![The model selector showing a registered model backed by a compute module with its capabilities.](/docs/resources/foundry/aip/model-selector-with-description.png)

## Next steps

Now that you have a registered model backed by a compute module, you can use the compute module to [self-host a model with AIP](/docs/foundry/aip/self-host-models/), or you can use the compute module to [build a proxy or federation layer](/docs/foundry/aip/build-a-proxy-or-federation-layer/).
