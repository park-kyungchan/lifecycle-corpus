---
title: "Documentation | AI Platform (AIP) > Compute usage with AIP"
source_url: "https://www.palantir.com/docs/foundry/aip/aip-compute-usage/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Compute usage with AIP

AIP compute usage involves large language models (LLMs). Fundamentally, LLMs take text as an input and respond with text as an output. The amount of text input and output is measured in [tokens](#tokens-in-aip). [Compute usage for LLMs](#usage-based-pricing-compute-translation-for-aip) is measured in compute-seconds per some number of tokens. Different models may have different rates for compute usage, as described [below](#usage-based-pricing-compute-translation-for-aip).

## Tokens in AIP

Tokens are the basic units of text that LLMs use to process and understand input. A token can be as short as a single character or as long as a whole word depending on the language and the specific model.

Importantly, tokens do not map one-to-one with words. For example, common words might be a single token, but longer or less common words may be split into multiple tokens. Even punctuation marks and spaces can be considered tokens.

Different model providers have distinct definitions for what constitutes a token; for instance, [OpenAI ↗](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) and [Anthropic ↗](https://docs.anthropic.com/claude/docs/glossary#tokens). On average, tokens are around 4 characters long, with a character being a single letter or punctuation mark.

In AIP, tokens are consumed by applications that send prompts to and receive prompts from LLMs. Each of these prompts and responses consists of a measurable number of tokens. These tokens can be sent to multiple LLM providers; due to differences between providers, these tokens are converted into *compute-seconds* to match the price of the underlying model provider.

All applications that provide LLM-backed capabilities consume tokens when being used. See the following list for the set of applications that may use tokens when you interact with their LLM-backed capabilities.

* AIP Assist
* AIP Logic
* AIP Error Enhancer
* AIP Code Assist
* AIP Analyst
* AI FDE
* Workshop LLM-backed tools
* Quiver LLM-backed tools
* Pipeline Builder LLM-backed tools
* Direct calls to the Language Model Service (including both Python and TypeScript libraries)

AIP routes text directly to backing LLMs which run the tokenization themselves. The size of the text will dictate the amount of compute that is used by the backing model to serve the response.

Take the following example sentence that is sent to the `GPT-4o` model.

`AIP incorporates all of Palantir's advanced security measures for the protection of sensitive data in compliance with industry regulations.`

This sentence contains 140 characters and will tokenize in the following way, with a `|` character separating each token. A token is not always equivalent to a word; some words are broken into multiple tokens, like `AIP` and `Palantir` in the example below.

`A|IP| incorporates| all| of| Pal|ant|ir|'s| advanced| security| measures| for| the| protection| of| sensitive| data| in| compliance| with| industry| regulations|.`

This sentence contains 24 tokens and will use the following number of compute-seconds:

```
compute-seconds = 24 tokens * 43 compute-seconds / 10,000 tokens
compute-seconds = 24 * 43 / 10,000
compute-seconds = 0.1032
```

The number of tokens and characters in the above sentence was verified with [OpenAI's Tokenizer feature ↗](https://platform.openai.com/tokenizer).

## Understanding drivers of compute usage with AIP

Usage of compute-seconds resulting from LLM tokens is attached directly to the individual application resource that requests the usage. For example, if you use AIP to automatically explain a pipeline in Pipeline Builder, the compute-seconds used by the LLM to generate that explanation will be attributed to that specific pipeline. This is true across the platform; keeping this in mind will help you track where you are using tokens.

In some cases, compute usage is not attributable to a single resource in the platform; examples include AIP Assist and Error Explainer, among others. When usage is not attributable to a single resource, the tokens will be attributed to the user folder initiating the use of tokens.

We recommend staying aware of the tokens that are sent to LLMs on your behalf. Generally, the more information that you include when using LLMs, the more compute-seconds will be used. For example, the following scenarios describe different ways of using compute-seconds.

* In Pipeline Builder, you can ask AIP to explain your transformation nodes; the number of selected nodes affects the number of tokens used by the LLM to generate a response, and thus compute-second usage. This is because as the number of nodes increases, so does the amount of text the LLM must process regarding the configuration of those nodes.
* In AIP Assist, asking the LLM to generate large blocks of code requires more output tokens. Shorter responses use fewer tokens and thus less compute.
* In AIP Logic, sending large amounts of text with your prompts requires more tokens and thus more compute-seconds.

### Exporting AIP token usage data

To analyze your enrollment's LLM usage in detail, you can export the **AIP Token Usage** dataset from the **Internal dataset export** section in Control Panel. This dataset provides daily breakdowns of token consumption by model and resource, along with the corresponding usage in compute-seconds and currency. For more information, see [Internal dataset export](/docs/foundry/administration/internal-dataset-export/).

## Usage-based pricing compute translation for AIP

:::callout{theme="neutral"}
The following rates apply to Foundry enrollments hosted on AWS under certain default contract terms. **These rates do not apply to all customers**. If you have an existing contract with Palantir, contact your Palantir representative to confirm the rates that apply to you.
:::

| Model | Foundry region | Compute seconds per 10k input tokens | Compute seconds per 10k output tokens |
| ----- | ----- | ----- | ----- |
| [Grok-2 ↗](https://docs.x.ai/docs/models#models-and-pricing) | North America | 36 | 182 |
| | EU / UK | 31 | 154 |
| | South America / APAC / Middle East | 25 | 125 |
| [Grok-2-Vision ↗](https://docs.x.ai/docs/models#models-and-pricing) | North America | 36 | 182 |
| | EU / UK | 31 | 154 |
| | South America / APAC / Middle East | 25 | 125 |
| [Grok-3 ↗](https://docs.x.ai/docs/models#models-and-pricing) | North America | 55 | 273 |
| | EU / UK | 46 | 231 |
| | South America / APAC / Middle East | 38 | 188 |
| [Grok-3-Mini-Reasoning ↗](https://docs.x.ai/docs/models#models-and-pricing) | North America | 5.5 | 9.1 |
| | EU / UK | 4.6 | 7.7 |
| | South America / APAC / Middle East | 3.8 | 6.3 |
| [Grok-4 <= 128k tokens ↗](https://docs.x.ai/docs/models#models-and-pricing) | North America | 54.5 | 272.7 |
| | EU / UK | 46.2 | 230.8 |
| | South America / APAC / Middle East | 37.5 | 187.5 |
| [Grok-4 > 128k tokens ↗](https://docs.x.ai/docs/models#models-and-pricing) | North America | 109.1 | 545.5 |
| | EU / UK | 92.3 | 461.5 |
| | South America / APAC / Middle East | 75.0 | 375.0 |
| [Grok-4 Fast Reasoning <= 128k tokens ↗](https://docs.x.ai/docs/models/grok-4-fast-reasoning) | North America | 3.6 | 9.1 |
| | EU / UK | 3.1 | 7.7 |
| | South America / APAC / Middle East | 2.5 | 6.3 |
| [Grok-4 Fast Reasoning > 128k tokens ↗](https://docs.x.ai/docs/models/grok-4-fast-reasoning) | North America | 7.3 | 18.2 |
| | EU / UK | 6.2 | 15.4 |
| | South America / APAC / Middle East | 5.0 | 12.5 |
| [Grok-4 Fast Non-Reasoning <= 128k tokens ↗](https://docs.x.ai/docs/models/grok-4-fast-non-reasoning) | North America | 3.6 | 9.1 |
| | EU / UK | 3.1 | 7.7 |
| | South America / APAC / Middle East | 2.5 | 6.3 |
| [Grok-4 Fast Non-Reasoning > 128k tokens ↗](https://docs.x.ai/docs/models/grok-4-fast-non-reasoning) | North America | 7.3 | 18.2 |
| | EU / UK | 6.2 | 15.4 |
| | South America / APAC / Middle East | 5.0 | 12.5 |
| [Grok Code Fast 1 ↗](https://docs.x.ai/docs/models/grok-code-fast-1) | North America | 3.6 | 27.3 |
| | EU / UK | 3.1 | 23.1 |
| | South America / APAC / Middle East | 2.5 | 18.8 |
| [Grok-4.1 Fast Non-Reasoning ↗](https://docs.x.ai/developers/models/grok-4-1-fast-non-reasoning) | North America | 3.6 | 9.1 |
| | EU / UK | 3.1 | 7.7 |
| | South America / APAC / Middle East | 2.5 | 6.3 |
| [Grok-4.1 Fast Reasoning ↗](https://docs.x.ai/developers/models/grok-4-1-fast-reasoning) | North America | 3.6 | 9.1 |
| | EU / UK | 3.1 | 7.7 |
| | South America / APAC / Middle East | 2.5 | 6.3 |
| [Grok-4.20 Reasoning <= 200k tokens ↗](https://docs.x.ai/developers/models) | North America | 36.4 | 109.1 |
| | EU / UK | 30.8 | 92.3 |
| | South America / APAC / Middle East | 25.0 | 75.0 |
| [Grok-4.20 Reasoning > 200k tokens ↗](https://docs.x.ai/developers/models) | North America | 72.7 | 218.2 |
| | EU / UK | 61.5 | 184.6 |
| | South America / APAC / Middle East | 50.0 | 150.0 |
| [Grok-4.20 Non-Reasoning <= 200k tokens ↗](https://docs.x.ai/developers/models) | North America | 36.4 | 109.1 |
| | EU / UK | 30.8 | 92.3 |
| | South America / APAC / Middle East | 25.0 | 75.0 |
| [Grok-4.20 Non-Reasoning > 200k tokens ↗](https://docs.x.ai/developers/models) | North America | 72.7 | 218.2 |
| | EU / UK | 61.5 | 184.6 |
| | South America / APAC / Middle East | 50.0 | 150.0 |
| [Grok-4.3 <= 200k tokens ↗](https://docs.x.ai/developers/pricing) | North America | 22.7 | 45.5 |
| | EU / UK | 19.2 | 38.5 |
| | South America / APAC / Middle East | 15.6 | 31.3 |
| [Grok-4.3 > 200k tokens ↗](https://docs.x.ai/developers/pricing) | North America | 45.5 | 90.9 |
| | EU / UK | 38.5 | 76.9 |
| | South America / APAC / Middle East | 31.3 | 62.5 |
| [Grok-4.5 <= 200k tokens ↗](https://docs.x.ai/developers/pricing) | North America | 36.4 | 109.1 |
| | EU / UK | 30.8 | 92.3 |
| | South America / APAC / Middle East | 25.0 | 75.0 |
| [Grok-4.5 > 200k tokens ↗](https://docs.x.ai/developers/pricing) | North America | 72.7 | 218.2 |
| | EU / UK | 61.5 | 184.6 |
| | South America / APAC / Middle East | 50.0 | 150.0 |
| [Grok-4.6 <= 200k tokens ↗](https://docs.x.ai/developers/pricing) | North America | 36.4 | 109.1 |
| | EU / UK | 30.8 | 92.3 |
| | South America / APAC / Middle East | 25.0 | 75.0 |
| [Grok-4.6 > 200k tokens ↗](https://docs.x.ai/developers/pricing) | North America | 72.7 | 218.2 |
| | EU / UK | 61.5 | 184.6 |
| | South America / APAC / Middle East | 50.0 | 150.0 |
| [Grok-4.7 <= 200k tokens ↗](https://docs.x.ai/developers/pricing) | North America | 36.4 | 109.1 |
| | EU / UK | 30.8 | 92.3 |
| | South America / APAC / Middle East | 25.0 | 75.0 |
| [Grok-4.7 > 200k tokens ↗](https://docs.x.ai/developers/pricing) | North America | 72.7 | 218.2 |
| | EU / UK | 61.5 | 184.6 |
| | South America / APAC / Middle East | 50.0 | 150.0 |
| [Grok Build 0.1 <= 200k tokens ↗](https://docs.x.ai/developers/pricing) | North America | 18.2 | 36.4 |
| | EU / UK | 15.4 | 30.8 |
| | South America / APAC / Middle East | 12.5 | 25.0 |
| [Grok Build 0.1 > 200k tokens ↗](https://docs.x.ai/developers/pricing) | North America | 36.4 | 72.7 |
| | EU / UK | 30.8 | 61.5 |
| | South America / APAC / Middle East | 25.0 | 50.0 |
| [GPT-4.5 ↗](https://developers.openai.com/api/docs/models/gpt-4.5) | North America | 1159.1 | 2318.2 |
| | EU / UK | 980.8 | 1961.5 |
| | South America / APAC / Middle East | 796.9 | 1593.8 |
| [GPT-4o ↗](https://developers.openai.com/api/docs/models/gpt-4o) | North America | 43 | 172 |
| | EU / UK | 36 | 145 |
| | South America / APAC / Middle East | 30 | 118 |
| [GPT-4o mini ↗](https://developers.openai.com/api/docs/models/gpt-4o-mini) | North America | 2.6 | 10.3 |
| | EU / UK | 2.2 | 8.7 |
| | South America / APAC / Middle East | 1.8 | 7.1 |
| [GPT-4.1 ↗](https://developers.openai.com/api/docs/models/gpt-4.1) | North America | 31 | 124 |
| | EU / UK | 26 | 105 |
| | South America / APAC / Middle East | 21 | 85 |
| [GPT-4.1-mini ↗](https://developers.openai.com/api/docs/models/gpt-4.1-mini) | North America | 6.2 | 24.7 |
| | EU / UK | 5.2 | 20.9 |
| | South America / APAC / Middle East | 4.3 | 17 |
| [GPT-4.1-nano ↗](https://developers.openai.com/api/docs/models/gpt-4.1-nano) | North America | 1.5 | 6.2 |
| | EU / UK | 1.3 | 5.2 |
| | South America / APAC / Middle East | 1.1 | 4.3 |
| [GPT-5 ↗](https://developers.openai.com/api/docs/models/gpt-5) | North America | 20.5 | 163.6 |
| | EU / UK | 17.3 | 138.5 |
| | South America / APAC / Middle East | 14.1 | 112.5 |
| [GPT-5-mini ↗](https://developers.openai.com/api/docs/models/gpt-5-mini) | North America | 4.1 | 32.7 |
| | EU / UK | 3.5 | 27.7 |
| | South America / APAC / Middle East | 2.8 | 22.5 |
| [GPT-5-nano ↗](https://developers.openai.com/api/docs/models/gpt-5-nano) | North America | 0.82 | 6.5 |
| | EU / UK | 0.69 | 5.5 |
| | South America / APAC / Middle East | 0.56 | 4.5 |
| [GPT-5-pro ↗](https://developers.openai.com/api/docs/models/gpt-5-pro) | North America | 231.8 | 1854.5 |
| | EU / UK | 196.2 | 1569.2 |
| | South America / APAC / Middle East | 159.4 | 1275.0 |
| [GPT-OSS-20B ↗](https://developers.openai.com/api/docs/models/gpt-oss-20b) | North America | 1.1 | 4.9 |
| | EU / UK | 1.0 | 4.2 |
| | South America / APAC / Middle East | 0.79 | 3.4 |
| [GPT-OSS-120B ↗](https://developers.openai.com/api/docs/models/gpt-oss-120b) | North America | 2.5 | 9.8 |
| | EU / UK | 2.1 | 8.3 |
| | South America / APAC / Middle East | 1.7 | 6.8 |
| [GPT-5 Codex ↗](https://developers.openai.com/api/docs/models/gpt-5-codex) | North America | 20.5 | 163.6 |
| | EU / UK | 17.3 | 138.5 |
| | South America / APAC / Middle East | 14.1 | 112.5 |
| [GPT-5.1 Codex Mini ↗](https://developers.openai.com/api/docs/models/gpt-5.1-codex-mini) | North America | 5.5 | 36.4 |
| | EU / UK | 4.6 | 30.8 |
| | South America / APAC / Middle East | 3.8 | 25 |
| [GPT-5.1 Codex ↗](https://developers.openai.com/api/docs/models/gpt-5.1-codex) | North America | 23.6 | 181.8 |
| | EU / UK | 20 | 153.8 |
| | South America / APAC / Middle East | 16.3 | 125 |
| [GPT-5.1 ↗](https://developers.openai.com/api/docs/models/gpt-5.1) | North America | 23.6 | 181.8 |
| | EU / UK | 20 | 153.8 |
| | South America / APAC / Middle East | 16.3 | 125 |
| [GPT-5.1 Codex Max ↗](https://developers.openai.com/api/docs/models/gpt-5.1-codex-max) | North America | 22.7 | 181.8 |
| | EU / UK | 19.2 | 153.8 |
| | South America / APAC / Middle East | 15.6 | 125.0 |
| [GPT-5.2 ↗](https://developers.openai.com/api/docs/models/gpt-5.2) | North America | 31.8 | 254.5 |
| | EU / UK | 26.9 | 215.4 |
| | South America / APAC / Middle East | 21.9 | 175.0 |
| [GPT-5.2 Codex ↗](https://developers.openai.com/api/docs/models/gpt-5.2-codex) | North America | 32.7 | 254.5 |
| | EU / UK | 27.7 | 215.4 |
| | South America / APAC / Middle East | 22.5 | 175 |
| [GPT-5.2 Pro ↗](https://developers.openai.com/api/docs/models/gpt-5.2-pro) | North America | 381.8 | 3054.5 |
| | EU / UK | 323.1 | 2584.6 |
| | South America / APAC / Middle East | 262.5 | 2100.0 |
| [GPT-5.3 Codex ↗](https://developers.openai.com/api/docs/models/gpt-5.3-codex) | North America | 31.8 | 254.5 |
| | EU / UK | 26.9 | 215.4 |
| | South America / APAC / Middle East | 21.9 | 175.0 |
| [GPT-5.4 <= 272k tokens ↗](https://developers.openai.com/api/docs/models/gpt-5.4) | North America | 45.5 | 272.7 |
| | EU / UK | 38.5 | 230.8 |
| | South America / APAC / Middle East | 31.3 | 187.5 |
| [GPT-5.4 > 272k tokens ↗](https://developers.openai.com/api/docs/models/gpt-5.4) | North America | 90.9 | 409.1 |
| | EU / UK | 76.9 | 346.2 |
| | South America / APAC / Middle East | 62.5 | 281.3 |
| [GPT-5.4 Pro <= 272k tokens ↗](https://developers.openai.com/api/docs/models/gpt-5.4-pro) | North America | 545.5 | 3272.7 |
| | EU / UK | 461.5 | 2769.2 |
| | South America / APAC / Middle East | 375.0 | 2250.0 |
| [GPT-5.4 Pro > 272k tokens ↗](https://developers.openai.com/api/docs/models/gpt-5.4-pro) | North America | 1090.9 | 4909.1 |
| | EU / UK | 923.1 | 4153.8 |
| | South America / APAC / Middle East | 750.0 | 3375.0 |
| [GPT-5.4-mini ↗](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | North America | 13.6 | 81.8 |
| | EU / UK | 11.5 | 69.2 |
| | South America / APAC / Middle East | 9.4 | 56.3 |
| [GPT-5.4-nano ↗](https://developers.openai.com/api/docs/models/gpt-5.4-nano) | North America | 3.6 | 22.7 |
| | EU / UK | 3.1 | 19.2 |
| | South America / APAC / Middle East | 2.5 | 15.6 |
| [GPT-5.5 <= 272k tokens ↗](https://developers.openai.com/api/docs/models/gpt-5.5) | North America | 81.8 | 490.9 |
| | EU / UK | 69.2 | 415.4 |
| | South America / APAC / Middle East | 56.3 | 337.5 |
| [GPT-5.5 > 272k tokens ↗](https://developers.openai.com/api/docs/models/gpt-5.5) | North America | 163.6 | 736.4 |
| | EU / UK | 138.5 | 623.1 |
| | South America / APAC / Middle East | 112.5 | 506.3 |
| [GPT-5.6 Sol <= 272k tokens ↗](https://developers.openai.com/api/docs/pricing) | North America | 81.8 | 490.9 |
| | EU / UK | 69.2 | 415.4 |
| | South America / APAC / Middle East | 56.3 | 337.5 |
| [GPT-5.6 Sol > 272k tokens ↗](https://developers.openai.com/api/docs/pricing) | North America | 163.6 | 736.4 |
| | EU / UK | 138.5 | 623.1 |
| | South America / APAC / Middle East | 112.5 | 506.3 |
| [GPT-5.6 Terra <= 272k tokens ↗](https://developers.openai.com/api/docs/pricing) | North America | 32.7 | 196.4 |
| | EU / UK | 27.7 | 166.2 |
| | South America / APAC / Middle East | 22.5 | 135.0 |
| [GPT-5.6 Terra > 272k tokens ↗](https://developers.openai.com/api/docs/pricing) | North America | 65.5 | 294.5 |
| | EU / UK | 55.4 | 249.2 |
| | South America / APAC / Middle East | 45.0 | 202.5 |
| [GPT-5.6 Luna <= 272k tokens ↗](https://developers.openai.com/api/docs/pricing) | North America | 3.3 | 19.6 |
| | EU / UK | 2.8 | 16.6 |
| | South America / APAC / Middle East | 2.3 | 13.5 |
| [GPT-5.6 Luna > 272k tokens ↗](https://developers.openai.com/api/docs/pricing) | North America | 6.5 | 29.5 |
| | EU / UK | 5.5 | 24.9 |
| | South America / APAC / Middle East | 4.5 | 20.3 |
| [GPT-6 Astra <= 272k tokens ↗](https://developers.openai.com/api/docs/pricing) | North America | 163.6 | 818.2 |
| | EU / UK | 138.5 | 692.3 |
| | South America / APAC / Middle East | 112.5 | 562.5 |
| [GPT-6 Astra > 272k tokens ↗](https://developers.openai.com/api/docs/pricing) | North America | 327.3 | 1227.3 |
| | EU / UK | 276.9 | 1038.5 |
| | South America / APAC / Middle East | 225.0 | 843.75 |
| [GPT-6 Sol <= 272k tokens ↗](https://developers.openai.com/api/docs/pricing) | North America | 32.7 | 163.6 |
| | EU / UK | 27.7 | 138.5 |
| | South America / APAC / Middle East | 22.5 | 112.5 |
| [GPT-6 Sol > 272k tokens ↗](https://developers.openai.com/api/docs/pricing) | North America | 65.5 | 245.5 |
| | EU / UK | 55.4 | 207.7 |
| | South America / APAC / Middle East | 45.0 | 168.8 |
| [GPT-6 Luna <= 272k tokens ↗](https://developers.openai.com/api/docs/pricing) | North America | 1.6 | 8.2 |
| | EU / UK | 1.4 | 6.9 |
| | South America / APAC / Middle East | 1.1 | 5.6 |
| [GPT-6 Luna > 272k tokens ↗](https://developers.openai.com/api/docs/pricing) | North America | 3.3 | 12.3 |
| | EU / UK | 2.8 | 10.4 |
| | South America / APAC / Middle East | 2.3 | 8.4 |
| [GPT-6.1 Sol <= 272k tokens ↗](https://developers.openai.com/api/docs/pricing) | North America | 32.7 | 163.6 |
| | EU / UK | 27.7 | 138.5 |
| | South America / APAC / Middle East | 22.5 | 112.5 |
| [GPT-6.1 Sol > 272k tokens ↗](https://developers.openai.com/api/docs/pricing) | North America | 65.5 | 245.5 |
| | EU / UK | 55.4 | 207.7 |
| | South America / APAC / Middle East | 45.0 | 168.8 |
| [GPT-6.1 Terra <= 272k tokens ↗](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | North America | 16.4 | 81.8 |
| | EU / UK | 13.8 | 69.2 |
| | South America / APAC / Middle East | 11.3 | 56.3 |
| [GPT-6.1 Terra > 272k tokens ↗](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | North America | 32.7 | 122.7 |
| | EU / UK | 27.7 | 103.8 |
| | South America / APAC / Middle East | 22.5 | 84.4 |
| [GPT-6.2 Astra <= 272k tokens ↗](https://developers.openai.com/api/docs/models/gpt-6.2-astra) | North America | 130.9 | 654.5 |
| | EU / UK | 110.8 | 553.8 |
| | South America / APAC / Middle East | 90.0 | 450.0 |
| [GPT-6.2 Astra > 272k tokens ↗](https://developers.openai.com/api/docs/models/gpt-6.2-astra) | North America | 261.8 | 981.8 |
| | EU / UK | 221.5 | 830.8 |
| | South America / APAC / Middle East | 180.0 | 675.0 |
| [GPT-6.2 Sol <= 272k tokens ↗](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | North America | 32.7 | 163.6 |
| | EU / UK | 27.7 | 138.5 |
| | South America / APAC / Middle East | 22.5 | 112.5 |
| [GPT-6.2 Sol > 272k tokens ↗](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | North America | 65.5 | 245.5 |
| | EU / UK | 55.4 | 207.7 |
| | South America / APAC / Middle East | 45.0 | 168.8 |
| [GPT Realtime ↗](https://developers.openai.com/api/docs/models/gpt-realtime) | North America | 72.7 | 290.9 |
| | EU / UK | 61.5 | 246.2 |
| | South America / APAC / Middle East | 50 | 200 |
| [GPT Realtime 1.5 ↗](https://developers.openai.com/api/docs/models/gpt-realtime-1.5) | North America | 72.7 | 290.9 |
| | EU / UK | 61.5 | 246.2 |
| | South America / APAC / Middle East | 50.0 | 200.0 |
| [GPT Realtime 2 ↗](https://developers.openai.com/api/docs/pricing) | North America | 523.6 | 1047.3 |
| | EU / UK | 443.1 | 886.2 |
| | South America / APAC / Middle East | 360.0 | 720.0 |
| [GPT Realtime 2.1 ↗](https://developers.openai.com/api/docs/models/gpt-realtime-2.1) | North America | 523.6 | 1047.3 |
| | EU / UK | 443.1 | 886.2 |
| | South America / APAC / Middle East | 360.0 | 720.0 |
| [GPT Realtime 2.1 Mini ↗](https://developers.openai.com/api/docs/models/gpt-realtime-2.1-mini) | North America | 163.6 | 327.3 |
| | EU / UK | 138.5 | 276.9 |
| | South America / APAC / Middle East | 112.5 | 225.0 |
| [GPT Image 2 (text tokens) ↗](https://developers.openai.com/api/docs/pricing) | North America | 81.8 | N/A |
| | EU / UK | 69.2 | N/A |
| | South America / APAC / Middle East | 56.3 | N/A |
| [GPT Image 2 (image tokens) ↗](https://developers.openai.com/api/docs/pricing) | North America | 130.9 | 490.9 |
| | EU / UK | 110.8 | 415.4 |
| | South America / APAC / Middle East | 90.0 | 337.5 |
| [GPT-4o Transcribe ↗](https://developers.openai.com/api/docs/pricing) | North America | 40.9 | 163.6 |
| | EU / UK | 34.6 | 138.5 |
| | South America / APAC / Middle East | 28.1 | 112.5 |
| [GPT-4o Mini Transcribe ↗](https://developers.openai.com/api/docs/pricing) | North America | 20.5 | 81.8 |
| | EU / UK | 17.3 | 69.2 |
| | South America / APAC / Middle East | 14.1 | 56.3 |
| [GPT-4o Transcribe Diarize ↗](https://developers.openai.com/api/docs/pricing) | North America | 40.9 | 163.6 |
| | EU / UK | 34.6 | 138.5 |
| | South America / APAC / Middle East | 28.1 | 112.5 |
| [o1 ↗](https://developers.openai.com/api/docs/models/o1) | North America | 232 | 927 |
| | EU / UK | 196 | 785 |
| | South America / APAC / Middle East | 159 | 638 |
| [o1-mini ↗](https://developers.openai.com/api/docs/models/o1-mini) | North America | 17 | 68 |
| | EU / UK | 14 | 58 |
| | South America / APAC / Middle East | 12 | 47 |
| [o3 ↗](https://developers.openai.com/api/docs/models/o3) | North America | 31 | 124 |
| | EU / UK | 26 | 105 |
| | South America / APAC / Middle East | 21 | 85 |
| [o3-mini ↗](https://developers.openai.com/api/docs/models/o3-mini) | North America | 17 | 68 |
| | EU / UK | 14 | 58 |
| | South America / APAC / Middle East | 12 | 47 |
| [o3-pro ↗](https://developers.openai.com/api/docs/models/o3-pro) | North America | 345.5 | 1381.8 |
| | EU / UK | 292.3 | 1169.2 |
| | South America / APAC / Middle East | 237.5 | 950.0 |
| [o4-mini ↗](https://developers.openai.com/api/docs/models/o4-mini) | North America | 17 | 68 |
| | EU / UK | 14 | 58 |
| | South America / APAC / Middle East | 12 | 47 |
| [`ada` embedding ↗](https://developers.openai.com/api/docs/guides/embeddings) | North America | 1.68 | N/A |
| | EU / UK | 1.42 | N/A |
| | South America / APAC / Middle East | 1.16 | N/A |
| [text-embedding-3-large ↗](https://developers.openai.com/api/docs/guides/embeddings) | North America | 2.24 | N/A |
| | EU / UK | 1.89 | N/A |
| | South America / APAC / Middle East | 1.54 | N/A |
| [text-embedding-3-small ↗](https://developers.openai.com/api/docs/guides/embeddings) | North America | 0.34 | N/A |
| | EU / UK | 0.29 | N/A |
| | South America / APAC / Middle East | 0.24 | N/A |
| [OpenAI Text Embedding 3 Large ↗](https://developers.openai.com/api/docs/models/text-embedding-3-large) | North America | 2.2 | N/A |
| | EU / UK | 1.9 | N/A |
| | South America / APAC / Middle East | 1.5 | N/A |
| [OpenAI Text Embedding 3 Small ↗](https://developers.openai.com/api/docs/models/text-embedding-3-small) | North America | 0.3 | N/A |
| | EU / UK | 0.3 | N/A |
| | South America / APAC / Middle East | 0.2 | N/A |
| [OpenAI Text Embedding Ada 002 ↗](https://developers.openai.com/api/docs/models/text-embedding-ada-002) | North America | 1.7 | N/A |
| | EU / UK | 1.4 | N/A |
| | South America / APAC / Middle East | 1.2 | N/A |
| [Anthropic Claude 3 ↗](https://www.anthropic.com/news/claude-3-family) | North America | 52 | 258 |
| | EU / UK | 44 | 218 |
| | South America / APAC / Middle East | 35 | 177 |
| [Anthropic Claude 3 Haiku ↗](https://www.anthropic.com/claude/haiku) | North America | 4.3 | 21.5 |
| | EU / UK | 3.6 | 18.2 |
| | South America / APAC / Middle East | 3.0 | 14.8 |
| [Anthropic Claude 3.5 Haiku ↗](https://www.anthropic.com/claude/haiku) | North America | 12 | 62 |
| | EU / UK | 10 | 52 |
| | South America / APAC / Middle East | 9 | 43 |
| [Anthropic Claude 4.5 Haiku ↗](https://www.anthropic.com/claude/haiku) | North America | 17.3 | 86.4 |
| | EU / UK | 14.6 | 73.1 |
| | South America / APAC / Middle East | 11.9 | 59.4 |
| [Anthropic Claude 5.5 Haiku <= 100k tokens ↗](https://platform.claude.com/docs/en/models/haiku-5-5/overview) | North America | 1.8 | 9.1 |
| | EU / UK | 1.5 | 7.7 |
| | South America / APAC / Middle East | 1.3 | 6.3 |
| [Anthropic Claude 5.5 Haiku > 100k tokens ↗](https://platform.claude.com/docs/en/models/haiku-5-5/overview) | North America | 9.1 | 45.5 |
| | EU / UK | 7.7 | 38.5 |
| | South America / APAC / Middle East | 6.3 | 31.3 |
| [Anthropic Claude 3.5 Sonnet ↗](https://www.anthropic.com/claude/sonnet) | North America | 52 | 258 |
| | EU / UK | 44 | 218 |
| | South America / APAC / Middle East | 35 | 177 |
| [Anthropic Claude 3.5 Sonnet v2 ↗](https://www.anthropic.com/claude/sonnet) | North America | 46 | 232 |
| | EU / UK | 39 | 196 |
| | South America / APAC / Middle East | 32 | 159 |
| [Anthropic Claude 4 Sonnet <= 200k tokens ↗](https://www.anthropic.com/claude/sonnet) | North America | 46.4 | 231.8 |
| | EU / UK | 39.2 | 196.2 |
| | South America / APAC / Middle East | 31.9 | 159.4 |
| [Anthropic Claude 4 Sonnet > 200k tokens ↗](https://www.anthropic.com/claude/sonnet) | North America | 103.6 | 388.6 |
| | EU / UK | 87.7 | 328.8 |
| | South America / APAC / Middle East | 71.3 | 267.2 |
| [Anthropic Claude 4.5 Sonnet <= 200k tokens ↗](https://www.anthropic.com/claude/sonnet) | North America | 51.8 | 259.1 |
| | EU / UK | 43.8 | 219.2 |
| | South America / APAC / Middle East | 35.6 | 178.1 |
| [Anthropic Claude 4.5 Sonnet > 200k tokens ↗](https://www.anthropic.com/claude/sonnet) | North America | 103.6 | 388.6 |
| | EU / UK | 87.7 | 328.8 |
| | South America / APAC / Middle East | 71.2 | 267.2 |
| [Anthropic Claude 4.6 Sonnet <= 200k tokens ↗](https://www.anthropic.com/claude/sonnet) | North America | 54.5 | 272.7 |
| | EU / UK | 46.2 | 230.8 |
| | South America / APAC / Middle East | 37.5 | 187.5 |
| [Anthropic Claude 4.6 Sonnet > 200k tokens ↗](https://www.anthropic.com/claude/sonnet) | North America | 109.1 | 409.1 |
| | EU / UK | 92.3 | 346.2 |
| | South America / APAC / Middle East | 75.0 | 281.3 |
| [Anthropic Claude 5 Sonnet ↗](https://platform.claude.com/docs/en/about-claude/pricing) | North America | 36.4 | 181.8 |
| | EU / UK | 30.8 | 153.8 |
| | South America / APAC / Middle East | 25.0 | 125.0 |
| [Anthropic Claude 5.5 Sonnet ↗](https://platform.claude.com/docs/en/about-claude/pricing) | North America | 36.4 | 181.8 |
| | EU / UK | 30.8 | 153.8 |
| | South America / APAC / Middle East | 25.0 | 125.0 |
| [Anthropic Claude 4 Opus ↗](https://www.anthropic.com/claude/opus) | North America | 232 | 1159 |
| | EU / UK | 196 | 981 |
| | South America / APAC / Middle East | 159 | 797 |
| [Anthropic Claude 4.1 Opus ↗](https://www.anthropic.com/claude/opus) | North America | 259 | 1295 |
| | EU / UK | 219 | 1096 |
| | South America / APAC / Middle East | 178 | 891 |
| [Anthropic Claude 4.5 Opus ↗](https://www.anthropic.com/claude/opus) | North America | 90.9 | 454.5 |
| | EU / UK | 76.9 | 384.6 |
| | South America / APAC / Middle East | 62.5 | 312.5 |
| [Anthropic Claude 4.6 Opus <= 200k tokens ↗](https://www.anthropic.com/claude/opus) | North America | 90.9 | 454.5 |
| | EU / UK | 76.9 | 384.6 |
| | South America / APAC / Middle East | 62.5 | 312.5 |
| [Anthropic Claude 4.6 Opus > 200k tokens ↗](https://www.anthropic.com/claude/opus) | North America | 181.8 | 681.8 |
| | EU / UK | 153.8 | 576.9 |
| | South America / APAC / Middle East | 125.0 | 468.8 |
| [Anthropic Claude 4.7 Opus <= 200k tokens ↗](https://www.anthropic.com/claude/opus) | North America | 90.9 | 454.5 |
| | EU / UK | 76.9 | 384.6 |
| | South America / APAC / Middle East | 62.5 | 312.5 |
| [Anthropic Claude 4.7 Opus > 200k tokens ↗](https://www.anthropic.com/claude/opus) | North America | 181.8 | 681.8 |
| | EU / UK | 153.8 | 576.9 |
| | South America / APAC / Middle East | 125.0 | 468.8 |
| [Anthropic Claude 4.8 Opus ↗](https://www.anthropic.com/claude/opus) | North America | 90.9 | 454.5 |
| | EU / UK | 76.9 | 384.6 |
| | South America / APAC / Middle East | 62.5 | 312.5 |
| [Anthropic Claude 5 Opus ↗](https://platform.claude.com/docs/en/about-claude/pricing) | North America | 90.9 | 454.5 |
| | EU / UK | 76.9 | 384.6 |
| | South America / APAC / Middle East | 62.5 | 312.5 |
| [Anthropic Claude 5.5 Opus ↗](https://platform.claude.com/docs/en/about-claude/pricing) | North America | 72.7 | 363.6 |
| | EU / UK | 61.5 | 307.7 |
| | South America / APAC / Middle East | 50.0 | 250.0 |
| [Mistral Small 24B ↗](https://docs.mistral.ai/models/overview) | North America | 158 | 525 |
| | EU / UK | 133 | 444 |
| | South America / APAC / Middle East | 108 | 361 |
| [Mistral Small 24B Instruct ↗](https://docs.mistral.ai/getting-started/models/models_overview/) | North America | 157.5 | 525 |
| | EU / UK | 133.3 | 444.2 |
| | South America / APAC / Middle East | 108.3 | 360.9 |
| [Llama 3.1\_8B ↗](https://www.llama.com/docs/model-cards-and-prompt-formats/llama3_1/) | North America | 158 | 525 |
| | EU / UK | 133 | 444 |
| | South America / APAC / Middle East | 108 | 361 |
| [Llama 3.3\_70B ↗](https://www.llama.com/docs/model-cards-and-prompt-formats/llama3_3/) | North America | 158 | 525 |
| | EU / UK | 133 | 444 |
| | South America / APAC / Middle East | 108 | 361 |
| [Llama 3.3 70B Instruct ↗](https://www.llama.com/docs/model-cards-and-prompt-formats/llama3_3/) | North America | 157.5 | 525 |
| | EU / UK | 133.3 | 444.2 |
| | South America / APAC / Middle East | 108.3 | 360.9 |
| [Llama 4 Scout\_17B 16E Instruct ↗](https://www.llama.com/docs/model-cards-and-prompt-formats/llama4/) | North America | 1.5 | 5.7 |
| | EU / UK | 1.2 | 4.8 |
| | South America / APAC / Middle East | 1.0 | 3.9 |
| [Llama 4 Maverick\_17B 128E Instruct ↗](https://www.llama.com/docs/model-cards-and-prompt-formats/llama4/) | North America | 2.1 | 8.4 |
| | EU / UK | 1.8 | 7.1 |
| | South America / APAC / Middle East | 1.4 | 5.8 |
| [Muse Spark Open ↗](https://dev.meta.ai/docs/muse-spark-open) | North America | 22.7 | 77.3 |
| | EU / UK | 19.2 | 65.4 |
| | South America / APAC / Middle East | 15.6 | 53.1 |
| [Nemotron 3 Nano 30B ↗](https://build.nvidia.com/nvidia/nemotron-3-nano-30b-a3b/modelcard) | North America | 1.1 | 4.4 |
| | EU / UK | 0.9 | 3.7 |
| | South America / APAC / Middle East | 0.8 | 3.0 |
| [Nemotron 3 Super 120B ↗](https://build.nvidia.com/nvidia/nemotron-3-super-120b-a12b/modelcard) | North America | 2.7 | 11.8 |
| | EU / UK | 2.3 | 10.0 |
| | South America / APAC / Middle East | 1.9 | 8.1 |
| [Nemotron 3 Ultra 550B A55B NVFP4 ↗](https://build.nvidia.com/nvidia/nemotron-3-ultra-550b-a55b/modelcard) | North America | 10.9 | 43.6 |
| | EU / UK | 9.2 | 36.9 |
| | South America / APAC / Middle East | 7.5 | 30.0 |
| [DeepSeek V3.2 ↗](https://aws.amazon.com/bedrock/pricing/) | North America | 9.3 | 27.9 |
| | EU / UK | 7.9 | 23.6 |
| | South America / APAC / Middle East | 6.4 | 19.1 |
| [DeepSeek V4 Flash ↗](https://aws.amazon.com/bedrock/pricing/) | North America | 4.0 | 12.0 |
| | EU / UK | 3.4 | 10.2 |
| | South America / APAC / Middle East | 2.8 | 8.3 |
| [DeepSeek V4.1 Flash ↗](https://www.deepseek.com/en/news/deepseek-v4-1-flash/) | North America | 8.2 | 32.7 |
| | EU / UK | 6.9 | 27.7 |
| | South America / APAC / Middle East | 5.6 | 22.5 |
| [DeepSeek V4.1 Flash 1017 ↗](https://api-docs.deepseek.com/updates/) | North America | 5.5 | 21.8 |
| | EU / UK | 4.6 | 18.5 |
| | South America / APAC / Middle East | 3.8 | 15.0 |
| [Kimi K2.5 ↗](https://aws.amazon.com/bedrock/pricing/) | North America | 9.0 | 17.1 |
| | EU / UK | 7.6 | 14.4 |
| | South America / APAC / Middle East | 6.2 | 11.7 |
| [Kimi K3 ↗](https://huggingface.co/moonshotai/Kimi-K3) | North America | 54.5 | 272.7 |
| | EU / UK | 46.2 | 230.8 |
| | South America / APAC / Middle East | 37.5 | 187.5 |
| [Kimi K3.1 Pro - Highspeed ↗](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-moonshot-ai-kimi-k3-1-highspeed.html) | North America | 50.2 | 250.9 |
| | EU / UK | 42.5 | 212.3 |
| | South America / APAC / Middle East | 34.5 | 172.5 |
| [GLM-5 ↗](https://aws.amazon.com/bedrock/pricing/) | North America | 45.2 | 62.2 |
| | EU / UK | 38.2 | 52.7 |
| | South America / APAC / Middle East | 31.1 | 42.8 |
| [GLM 5.3 ↗](https://huggingface.co/zai-org/GLM-5.3) | North America | 25.5 | 80.0 |
| | EU / UK | 21.5 | 67.7 |
| | South America / APAC / Middle East | 17.5 | 55.0 |
| [GLM 5.3 Flash ↗](https://huggingface.co/zai-org/GLM-5.3-Flash) | North America | 2.7 | 9.1 |
| | EU / UK | 2.3 | 7.7 |
| | South America / APAC / Middle East | 1.9 | 6.3 |
| [Qwen3 32B ↗](https://aws.amazon.com/bedrock/pricing/) | North America | 2.3 | 9.2 |
| | EU / UK | 1.9 | 7.7 |
| | South America / APAC / Middle East | 1.6 | 6.3 |
| [Qwen3 235B A22B 2507 ↗](https://aws.amazon.com/bedrock/pricing/) | North America | 3.4 | 13.3 |
| | EU / UK | 2.9 | 11.3 |
| | South America / APAC / Middle East | 2.3 | 9.1 |
| [Qwen3.5 9B ↗](https://huggingface.co/Qwen/Qwen3.5-9B) | North America | 1.8 | 2.7 |
| | EU / UK | 1.5 | 2.3 |
| | South America / APAC / Middle East | 1.3 | 1.9 |
| [MiniMax M2 ↗](https://aws.amazon.com/bedrock/pricing/) | North America | 5.9 | 23.3 |
| | EU / UK | 5.0 | 19.7 |
| | South America / APAC / Middle East | 4.1 | 16.0 |
| [MiniMax M2.5 ↗](https://aws.amazon.com/bedrock/pricing/) | North America | 5.9 | 23.3 |
| | EU / UK | 5.0 | 19.7 |
| | South America / APAC / Middle East | 4.1 | 16.0 |
| [Snowflake Arctic Embed ↗](https://www.snowflake.com/en/data-cloud/arctic/) | North America | 38 | 38 |
| | EU / UK | 32 | 32 |
| | South America / APAC / Middle East | 26 | 26 |
| [Snowflake Arctic Embed M ↗](https://www.snowflake.com/en/data-cloud/arctic/) | North America | 38.2 | 38.2 |
| | EU / UK | 32.3 | 32.3 |
| | South America / APAC / Middle East | 26.2 | 26.2 |
| [Gemma 4 31B ↗](https://ai.google.dev/gemini-api/docs/pricing) | North America | 2.1 | 4.8 |
| | EU / UK | 1.8 | 4.0 |
| | South America / APAC / Middle East | 1.5 | 3.3 |
| [Gemma 4 26B A4B ↗](https://ai.google.dev/gemini-api/docs/pricing) | North America | 2.0 | 6.0 |
| | EU / UK | 1.7 | 5.1 |
| | South America / APAC / Middle East | 1.4 | 4.1 |
| [Gemma 4 E4B ↗](https://huggingface.co/google/gemma-4-E4B-it) | North America | 0.4 | 1.8 |
| | EU / UK | 0.3 | 1.5 |
| | South America / APAC / Middle East | 0.3 | 1.3 |
| [Gemini 1.5 Flash ↗](https://ai.google.dev/pricing#1_5flash) | North America | 1.3 | 5.2 |
| | EU / UK | 1.1 | 4.4 |
| | South America / APAC / Middle East | 0.9 | 3.5 |
| [Gemini 1.5 Pro ↗](https://ai.google.dev/pricing#1_5pro) | North America | 21 | 86 |
| | EU / UK | 18 | 73 |
| | South America / APAC / Middle East | 15 | 59 |
| [Gemini 2.0 Flash ↗](https://ai.google.dev/gemini-api/docs/pricing#gemini-2.0-flash) | North America | 1.5 | 6.2 |
| | EU / UK | 1.3 | 5.2 |
| | South America / APAC / Middle East | 1.1 | 4.3 |
| [Gemini 2.5 Flash Lite ↗](https://ai.google.dev/gemini-api/docs/pricing#gemini-2.5-flash-lite) | North America | 1.7 | 6.9 |
| | EU / UK | 1.5 | 5.8 |
| | South America / APAC / Middle East | 1.2 | 4.8 |
| [Gemini 2.5 Flash ↗](https://ai.google.dev/gemini-api/docs/pricing#gemini-2.5-flash) | North America | 5.2 | 43.2 |
| | EU / UK | 4.4 | 36.5 |
| | South America / APAC / Middle East | 3.6 | 29.7 |
| [Gemini 2.5 Pro <= 200k tokens ↗](https://ai.google.dev/gemini-api/docs/pricing#gemini-2.5-pro) | North America | 21.6 | 172.7 |
| | EU / UK | 18.3 | 146.2 |
| | South America / APAC / Middle East | 14.8 | 118.8 |
| [Gemini 2.5 Pro > 200k tokens ↗](https://ai.google.dev/gemini-api/docs/pricing#gemini-2.5-pro) | North America | 43.2 | 259.1 |
| | EU / UK | 36.5 | 219.1 |
| | South America / APAC / Middle East | 29.7 | 178.1 |
| [Gemini 3 Flash ↗](https://ai.google.dev/gemini-api/docs/pricing#gemini-3-flash-preview) | North America | 9.1 | 54.5 |
| | EU / UK | 7.7 | 46.2 |
| | South America / APAC / Middle East | 6.3 | 37.5 |
| [Gemini 3 Pro <= 200k tokens ↗](https://ai.google.dev/gemini-api/docs/models/gemini-3-pro-preview) | North America | 34.5 | 207.3 |
| | EU / UK | 29.2 | 175.4 |
| | South America / APAC / Middle East | 23.8 | 142.5 |
| [Gemini 3 Pro > 200k tokens ↗](https://ai.google.dev/gemini-api/docs/models/gemini-3-pro-preview) | North America | 69.1 | 310.9 |
| | EU / UK | 58.5 | 263.1 |
| | South America / APAC / Middle East | 47.5 | 213.8 |
| [Gemini 3.1 Pro <= 200k tokens ↗](https://ai.google.dev/gemini-api/docs/pricing#gemini-3.1-pro-preview) | North America | 34.5 | 207.3 |
| | EU / UK | 29.2 | 175.4 |
| | South America / APAC / Middle East | 23.8 | 142.5 |
| [Gemini 3.1 Pro > 200k tokens ↗](https://ai.google.dev/gemini-api/docs/pricing#gemini-3.1-pro-preview) | North America | 69.1 | 310.9 |
| | EU / UK | 58.5 | 263.1 |
| | South America / APAC / Middle East | 47.5 | 213.8 |
| [Gemini 3.1 Flash Lite ↗](https://ai.google.dev/gemini-api/docs/pricing#gemini-3.1-flash-lite-preview) | North America | 4.5 | 27.3 |
| | EU / UK | 3.8 | 23.1 |
| | South America / APAC / Middle East | 3.1 | 18.8 |
| [Gemini 3.5 Flash ↗](https://ai.google.dev/gemini-api/docs/pricing) | North America | 25.9 | 155.5 |
| | EU / UK | 21.9 | 131.5 |
| | South America / APAC / Middle East | 17.8 | 106.9 |
| [Gemini 3.5 Flash Lite ↗](https://ai.google.dev/gemini-api/docs/pricing) | North America | 5.2 | 43.2 |
| | EU / UK | 4.4 | 36.5 |
| | South America / APAC / Middle East | 3.6 | 29.7 |
| [Gemini 3.6 Flash ↗](https://ai.google.dev/gemini-api/docs/pricing) | North America | 13.0 | 64.8 |
| | EU / UK | 11.0 | 54.8 |
| | South America / APAC / Middle East | 8.9 | 44.5 |
| [Gemini 3.7 Flash ↗](https://ai.google.dev/gemini-api/docs/pricing) | North America | 13.0 | 64.8 |
| | EU / UK | 11.0 | 54.8 |
| | South America / APAC / Middle East | 8.9 | 44.5 |
| [Gemini 3.8 Flash ↗](https://ai.google.dev/gemini-api/docs/pricing) | North America | 13.0 | 64.8 |
| | EU / UK | 11.0 | 54.8 |
| | South America / APAC / Middle East | 8.9 | 44.5 |
| [Gemini 4 Argon ↗](https://ai.google.dev/gemini-api/docs/pricing#gemini-4-argon) | North America | 69.1 | 345.5 |
| | EU / UK | 58.5 | 292.3 |
| | South America / APAC / Middle East | 47.5 | 237.5 |
| [Gemini 4 Carbon ↗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon) | North America | 69.1 | 345.5 |
| | EU / UK | 58.5 | 292.3 |
| | South America / APAC / Middle East | 47.5 | 237.5 |
| [Gemini 4 Hydrogen ↗](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) | North America | 25.9 | 129.5 |
| | EU / UK | 21.9 | 109.6 |
| | South America / APAC / Middle East | 17.8 | 89.1 |
| [Gemini 4 Neon ↗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon) | North America | 51.8 | 259.1 |
| | EU / UK | 43.8 | 219.2 |
| | South America / APAC / Middle East | 35.6 | 178.1 |
| [Gemini Live 2.5 Flash Native Audio ↗](https://ai.google.dev/gemini-api/docs/pricing) | North America | 8.6 | 51.8 |
| | EU / UK | 7.3 | 43.8 |
| | South America / APAC / Middle East | 5.9 | 35.6 |
| [Gemini 3.8 Live ↗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live) | North America | 51.8 | 207.3 |
| | EU / UK | 43.8 | 175.4 |
| | South America / APAC / Middle East | 35.6 | 142.5 |
| [Gemini Embedding 2 Text ↗](https://ai.google.dev/gemini-api/docs/pricing#gemini-embedding-2) | North America | 3.6 | N/A |
| | EU / UK | 3.1 | N/A |
| | South America / APAC / Middle East | 2.5 | N/A |
| Document Information Extraction | North America | 182 | N/A |
| | EU / UK | 154 | N/A |
| | South America / APAC / Middle East | 125 | N/A |
