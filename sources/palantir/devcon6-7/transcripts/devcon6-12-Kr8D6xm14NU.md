# Feature Release: Bring Your Own Model to AIP with Registered Models | DevCon 6

- **Event**: `devcon6` (#12)
- **URL**: https://www.youtube.com/watch?v=Kr8D6xm14NU
- **Duration**: `1:55` (`115`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=1`, `input_tokens=10477`, `output_tokens=647`)

---

- [00:01] Hey, I'm Saakshaat and I work on the AIP Infra team at Palantir.
- [00:05] We're going to be talking about a brand new offering at AIP called Registered Models.
- [00:11] Registered Models in AIP are a way to bring your own models to Foundry and use them as first-class citizens across every AIP app.
- [00:18] Any provider, any account.
- [00:20] Register them once and use them everywhere.
- [00:24] Models can come from anywhere:
- [00:26] a hosted provider via REST API Data Connection
- [00:29] or your own model running in a compute module in Foundry.
- [00:33] Take this registered model, for example.
- [00:36] This is our own custom proxy to GPT-5.2 hosted outside Foundry and we're able to connect to it across AIP and configure it with AIP-native features like rate limits and new capabilities like tool calling.
- [00:49] We're also launching compute modules backed by registered models, which let you handle complex cases
- [00:54] like LLM Federation and self-hosting your own models in Foundry,
- [00:58] unlocking sovereign AI:
- [01:00] your own hardware, your own GPUs, and your own models.
- [01:05] Let's take a look at this example where we're running a Gemma 4 model inside a compute module.
- [01:10] We're going to register this in Control Panel.
- [01:13] So, we're going to select the source.
- [01:16] We're going to configure the provider, the endpoints, and the capabilities.
- [01:20] And we're going to register it with AIP.
- [01:23] This is now available across all supported AIP apps.
- [01:27] So, let's use this in AIPDE.
- [01:30] I can now see this model in the native model selector,
- [01:33] and as a Foundry user, I'm able to select this.
- [01:36] So, let's ask it a question.
- [01:39] We see that AIPDE was able to use the Gemma 4 model that's running in a compute module that we just registered, and it was able to answer with Foundry-specific context.
- [01:48] That is Registered Models.
- [01:50] Bring your own models to Foundry however you need to.
- [01:53] Check it out.
