---
title: "Documentation | AI Platform (AIP) > LLM-provider compatible APIs"
source_url: "https://www.palantir.com/docs/foundry/aip/llm-provider-compatible-apis/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# LLM-provider compatible APIs

Foundry provides proxy endpoints for popular LLM providers, accepting requests in the same format as the providers' native APIs. This enables use of open-source SDKs and tooling while benefiting from Foundry capabilities such as rate limiting, data governance, and usage tracking.

The currently supported provider APIs and corresponding Foundry endpoints are as follows:

* **[Anthropic Messages ↗](/docs/foundry/api/v2/llm-apis/models/anthropic-messages-proxy):** `/api/v2/llm/proxy/anthropic/v1/messages`
* **[OpenAI Chat Completions ↗](/docs/foundry/api/v2/llm-apis/models/openai-chat-completions-proxy):** `/api/v2/llm/proxy/openai/v1/chat/completions`
* **[OpenAI Responses ↗](/docs/foundry/api/v2/llm-apis/models/openai-responses-proxy):** `/api/v2/llm/proxy/openai/v1/responses`
* **[OpenAI Embeddings ↗](/docs/foundry/api/v2/llm-apis/models/openai-embeddings-proxy):** `/api/v2/llm/proxy/openai/v1/embeddings`
* `[Beta]` **[xAI Chat Completions ↗](https://docs.x.ai/developers/rest-api-reference/inference/chat#chat-completions):** `/api/v2/llm/proxy/xai/v1/chat/completions`
* `[Beta]` **[xAI Responses ↗](https://docs.x.ai/developers/rest-api-reference/inference/chat#create-new-response):** `/api/v2/llm/proxy/xai/v1/responses`
* `[Beta]` **[Google generateContent ↗](https://ai.google.dev/api/generate-content#method:-models.generatecontent):** `/api/v2/llm/proxy/google/v1/models/{model}:generateContent`
* `[Beta]` **[Google streamGenerateContent ↗](https://ai.google.dev/api/generate-content#method:-models.streamgeneratecontent):** `/api/v2/llm/proxy/google/v1/models/{model}:streamGenerateContent?alt=sse`

:::callout{theme="warning" title="Beta endpoints"}
The xAI and Google (Gemini) endpoints are currently in beta and actively being developed. Not all features or fields may be supported yet.
:::

## Prerequisites

To use Palantir-provided language models, ensure that:

* [AIP is enabled on your enrollment](/docs/foundry/aip/enable-aip-features/).
* You have permissions to use [AIP builder capabilities](/docs/foundry/aip/aip-features/#aip-applications-and-builder-capabilities).

## Request shapes

Authentication is sent using the following bearer token header:

```
Authorization: Bearer {FOUNDRY_TOKEN}
```

Requests to these endpoints should have the same shape as the corresponding provider endpoint. Refer to the provider’s documentation for the expected request format.

The Google `streamGenerateContent` proxy endpoint currently only supports the SSE response format, so you must provide the `alt=sse` query parameter.

:::callout{theme="warning"}
Some providers, for example, Anthropic, use a non-standard authentication header. When using their SDKs, you may need to configure the authentication method to use a bearer token instead. Providers that already use bearer token authentication, such as OpenAI, require no special configuration.
:::

## Web search

To use web search with the OpenAI Responses endpoint, choose a [model available in your region](/docs/foundry/aip/supported-llms/#llm-availability-prerequisites) that supports web search. Check that [web search is enabled](/docs/foundry/aip/enable-aip-features/#enable-web-search) for the provider serving that model in your region.

* **[Direct OpenAI ↗](https://developers.openai.com/api/docs/guides/tools-web-search):** Available on eligible commercial enrollments. Set `external_web_access` to `false` to use only indexed and cached content for that request.
* **[Amazon Bedrock ↗](https://docs.aws.amazon.com/bedrock/latest/userguide/web-search.html):** Available on eligible commercial and US government enrollments. Through Foundry's proxy, Bedrock uses only indexed and cached content. Omit `external_web_access` or set it to `false`; the endpoint rejects `true`.

To request a search using cached content with either provider, add the following tool to the request's `tools` array:

```json
{
  "type": "web_search",
  "external_web_access": false
}
```

When the model searches, the response includes a `web_search_call` item. Display any `url_citation` annotations in the answer as clickable source links.

## Session affinity and prompt caching

For Anthropic Messages, OpenAI Chat Completions, and OpenAI Responses, you can set the optional `X-Palantir-session-id` header to group related requests into a session. Foundry uses this identifier to route requests to the same model provider backend where possible, which can improve prompt cache hit rates.

For Anthropic requests, set `X-Palantir-session-id` alongside any session identifier your Anthropic or Claude Code client already uses. The Palantir header controls Foundry's routing affinity; provider or client session identifiers do not replace it on these public endpoints.

Reuse a session identifier only for related requests that share a common prompt prefix, such as turns in the same conversation. Use different identifiers for unrelated conversations. Sharing one identifier across unrelated traffic can concentrate requests on one backend without a caching benefit.

Use an opaque identifier shorter than 256 characters. Routing affinity is best-effort: requests might move to another backend to stay available, and affinity expires after a period of inactivity. The header does not guarantee a cache hit or replace the provider's prompt caching requirements.

For example, set `FOUNDRY_HOSTNAME` to your Foundry hostname, `FOUNDRY_TOKEN` to your token, and `SESSION_ID` to your conversation's identifier. Save a valid [Anthropic Messages request ↗](/docs/foundry/api/v2/llm-apis/models/anthropic-messages-proxy) in `request.json`, using the model's resource identifier for the `model` field:

```bash
curl --request POST \
    "https://$FOUNDRY_HOSTNAME/api/v2/llm/proxy/anthropic/v1/messages" \
    --header "Authorization: Bearer $FOUNDRY_TOKEN" \
    --header "Content-Type: application/json" \
    --header "X-Palantir-session-id: $SESSION_ID" \
    --data @request.json
```

Keep the same `SESSION_ID` when sending subsequent requests in that conversation.

## Preserve conversation history

When you manage conversation history through the OpenAI Responses endpoint, keep earlier input and output items in their original order and append new messages and tool results. Preserve returned reasoning items without editing them.

On GPT-6.2 and later, OpenAI may discard a replayed reasoning item with the reason `prefix_mismatch` if you edit or insert anything before it. For example, shortening a tool result after the model has used it can force the model to repeat work. Removing whole items, without editing the rest, or appending items after the reasoning item will not trigger `prefix_mismatch` on its own.

To avoid unintended changes to earlier history:

* Shorten large tool results before sending them to the model for the first time.
* Append corrections or updated instructions as new messages instead of rewriting earlier messages.
* If you summarize older content, remove complete items and append the summary after the retained history. Keep tool calls and their results paired.

To investigate a suspected mismatch, compare the items your client sent before the reasoning item across consecutive requests. OpenAI's native Responses API can also list discarded items in the `input_transformations` field, which appears on the response object, including in streaming lifecycle events. Each transformation's `id` matches a reasoning item from an earlier response. The Foundry endpoint may omit this field, so if it is missing, you cannot conclude that reasoning was retained.

See [OpenAI's reasoning item removal guidance ↗](https://developers.openai.com/api/docs/guides/reasoning#reasoning-item-removal-across-requests) for other removal reasons and [OpenAI's guidance on preserving the prompt prefix ↗](https://developers.openai.com/api/docs/guides/keep-prefix-unchanged) for compaction examples.

## AIP integration and data governance

For model inference, these endpoints enforce the same data governance as other AIP usage, such as zero data retention (ZDR) and georestriction requirements. Web search is subject to the serving provider's data-handling and retention terms.

Only models and providers that have been enabled on your enrollment will be available through these endpoints. For models served by multiple providers, requests will only be routed to enabled providers. Endpoint usage is visible in the Resource Management application, and is subject to rate limiting.
