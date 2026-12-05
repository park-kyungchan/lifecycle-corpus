---
title: "Is Speculative Decoding Worth It? Profiling vLLM on NVIDIA Blackwell — Akamai"
channel: "AI Engineer"
video_id: "XTpyNrEgJQ4"
url: "https://www.youtube.com/watch?v=XTpyNrEgJQ4"
upload_date: "2026-10-06"
duration: "15:17"
captions: "youtube-automatic"
track: "en-orig"
fetched: "2026-12-05 (yt-dlp 2026.11.23)"
text: "original captions, converted from WebVTT; not edited"
---
# Is Speculative Decoding Worth It? Profiling vLLM on NVIDIA Blackwell — Akamai

[00:12] My name is Sheila. I'm a DA at Akamai and we're here today to discuss um the topic speculative decoding and how you can um figure out whether it's worth enabling for your workloads. Okay, I'm a little anxious. Okay, um So, typically when you ask LLM a question, there are usually two phases

[00:42] that happen under the hood. The first is the model would read your prompt, process all the input tokens, and then build what is known as a KB cache, um which is essentially the model's working um memory um for the rest of the request and this happens only once. Um and then you have the decoding phase, which is uh when the model starts to actually write the answer. Um so, because every token depends on the previous tokens, um this process usually happens one at a time. Um and so, imagine you're deploying an application that uses a big model like

[01:13] Llama 70 billion model. Um typically like this would require like even up to hundreds like forward passes on the model and this is a very expensive process, right? Um and it can cause a lot of latency for your user applications. Which um brings the question of like what if you didn't have to use your bigger model to handle the token generation? What if you use a smaller model to um do some of that guesswork to speculate on a couple

[01:45] tokens, um which is still an auto regressive process, but the whole point is because it's smaller, there's it's a faster process. So, it would be a cheaper process. Um the output is still the same because um the target model, the main model that has the accuracy still has to verify the tokens and it does this in one forward pass. So, that's the idea behind speculative decoding. I'll just leave this here for a second. So, as I said, you have a small model which generates

[02:16] token typically you can set it between three to five for each cycle. The target model would handle the predictions like be able to scale like basically approve or reject it. Um and then for all the for the tokens that are rejected the target model would recompute the the token for that. Okay. So, this process it's great. It can save you a lot in terms of inference generation, but it's not free because you're

[02:46] hosting now two models. You have to account for the memory required to host that second model. Not that much since it's a smaller model, but you also have to allocate extra space for the KV cache for both models. Yeah, so typically you would consider running speculative decoding when you have extra space in GPU. For example, if your workload is high concurrency your your GPUs are probably already busy trying to run all the requests. So, it wouldn't make sense to implement speculative

[03:16] decoding, but if you have extra GPU space it's worth considering, but I will talk about how to evaluate whether it's worth. And the first question is choosing the draft model. Yeah, so typically when you're deciding whether it's worth enabling can the draft model predict as accurate as the target model? And then the other question is whether um it's as fast. So, you would typically

[03:46] choose a model that's definitely like a fraction of the cost. Like yeah, so these are the two main um decisions that you have to balance, right? Um I'm just going to leave this here. Um so, for my situation, um I will explain why I chose these two models. For my demo setup, when I was running this, I have access to one GPU. I was running on a Blackwell GPU, and I wanted to run both the baseline and the speculative decoding setup in one.

[04:17] Um so, to be able to do this, I had to choose a model that was small enough to be able to fit because I have to split the GPU utilization between the both servers. Um so, this is what that looked like. For instance, you can the baseline alone um takes about 16 GB of weight, and then the draft model is 2.5, so that leaves a huge amount and space for KV caching. Um and then, when you're thinking about choosing the model, some of the things that you would

[04:48] usually consider is um first of all, like I said, it has to be smaller, typically 10 to 50 times smaller than your target model. Um it has to have the same tokenizer. Um ideally from the same model family, otherwise, you know, you would have to like manually translate between the different tokenizers. Um what's the other Yeah, those are the main things. I think I'm forgetting one. Um Oh yeah, and like I said, the cost and

[05:19] accuracy. Uh Okay, so Oops. So, when I was running this the three questions, um speculative decoding, there's some workloads that would benefit from it versus others that wouldn't. Um typically because the goal here is to get a smaller model that can predict

[05:51] almost as accurately as the target model would, it helps with some use cases when you have a workload that is more like highly structured, like coding but use cases. Um, what's another one? Like writing JSON or SQL prompts. Um, it would probably like benefit more versus if you were using it for a highly creative use case, like writing poetry or brainstorming or anything like that. Yeah, so.

[06:21] I think I have This is a quick application. I'm not even sure if it's going to work, but um, so here I do have for the first demo, I just have um, two tabs here. Um, like I said, this is just to focus on looking at how the acceptance rate performs depending on the type of task that you have. Um, so the first step here is a structured output. Um, when I click this, it will run both at the same time.

[06:53] Woah. Oh god. I'm just waiting.

[07:24] Technical difficulties. I'm not sure why my demo is not running. Um, let's see. Oh, do I have to reconnect? Um, just give me 1 second. I think I might have to restart the

[08:03] >> Looks like I need to restart the VLM servers and my setup. Give me just a few minutes. Is this on?

[08:53] Oh, um Should I Yeah, I think I need Oh, it's showing up. Okay, there we go. Um so, yeah, I was saying this is the demo. So, when I run this, I'll re-do it. So, you can see um as expected with the speculative on the right side, um it was able to generate much, much faster, um

[09:25] 1.6 times faster. Um the key thing to note here is how high the acceptance rate is, which is the rate of the tokens that were accepted by the the number of tokens that were accepted over the total generated by the draft model. Um another metric here uh you can see with a speculative enabled um you we are able to generate a lot more tokens per second um which improves the throughput. And then if I run it for the other

[09:58] case. So here it's another use case. Um as expected same thing but in this case I guess the main metric to see here is the low acceptance rate. And like I said this is because this is a more um there's more variety in how the next tokens that would be generated

[10:29] because first of all the temperature is set high it's a creative use case um yeah um what else? I think that's pretty much for this um case. And then the other situation where oops! Oh yeah, this is what I was...I should have put this up here, um, just to explain when it would benefit. And then the other use case would be context

[10:59] length. Um, so as I mentioned earlier, there's two parts of generating tokens um. With speculative decoding, it's supposed to accelerate the generating part, not the part where the model reads the prompt. So typically, if you have a use case where you need to provide the model with a lot of context, like for RAG applications or, um, analyzing lots of documents, um, with those situations, um, the model will spend a lot more time with the portion of like building the KB caching,

[11:30] um, especially if you're using it to do like a quick where the the generated tokens are much less than the context, like the input. Um, yeah, so I think the main point here is just how to think through like what is your application doing? Um, is it highly structured? Do you have enough VRAM space to even consider it? Are you doing more creative scenarios? Are you running a lot of concurrency? Um, or not? Like smaller batch sizes would benefit from

[12:02] this. Um, yeah. Yeah, I'm going to leave this slide here. This is basically summarizes uh what I just went through. And if anyone has questions, I'll take one or two questions now. Whoa, I can't hear you.

[12:37] Oh, yeah. Um, the question was are there particular tools that I recommend for speculative decoding? So, I implemented this with vllm, um, the serving engine. Um, they have really good documentation on how to get started with it. This is the simpler one of the simple versions of speculative decoding. There's a couple others like the n-gram method, Eagle that's more like the architecture beneath is like more advanced. Um, but for getting started, yeah, I would say you can't go wrong with just reading up.

[13:10] I when I was doing this this there's not much content out there on this, but I did find a few like blogs when you when you type in speculative decoding, um, one of the first blogs that will come up by General Compute talks about more in detail. Um, there's also like two research papers that were published um, by Google and What's the other company? Yeah. It But that's more like goes like more in-depth. Yeah, um But I'm also trying to maybe like make more content around this. Like

[13:42] maybe like videos I It was kind of hard to go through this. I was I'm a little all over the place, but I would definitely love to maybe like publish a blog or make snippet videos. Um, yeah, on like YouTube or somewhere. But you can definitely find the resources. Okay, yeah. All right, I should have covered that. Um But I don't have the I should have put a QR for that. Okay.

[14:13] Oh, um as I said I I'm from Akamai and if you're interested in like learning how to replicate this, you can find it on our website, our GitHub, GitHub um Akamai developers. Yeah. Um, yeah, so we have a a lot of like different resources on here. Um, I'm focusing on inference optimizations. Uh, we have other people that are focusing on building AI agents. Um, and

[14:43] how to leverage our like managed Kubernetes service, how to use Akamai functions. So, if you have time, please go check out our GitHub pages and also we have a Discord channel that we're trying to build up now. So, it would be great to chat with some of you on the side. Thank you. [music]
