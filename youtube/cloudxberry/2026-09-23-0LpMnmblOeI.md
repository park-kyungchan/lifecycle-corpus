---
title: "Jev Explained: How It Really Works Behind The Scenes?"
channel: "Cloud X Berry"
video_id: "0LpMnmblOeI"
url: "https://www.youtube.com/watch?v=0LpMnmblOeI"
upload_date: "2026-09-23"
duration: "6:59"
captions: "youtube-automatic"
track: "en-orig"
fetched: "2026-12-05 (yt-dlp 2026.11.23)"
text: "original captions, converted from WebVTT; not edited"
---
# Jev Explained: How It Really Works Behind The Scenes?

[00:00] Most AI models today are built around one fundamental idea, generate tokens. You give a model some input, it processes that input, and then it generates a sequence of tokens that eventually becomes text, code, JSON, or some other output. That's how we've become used to thinking about AI. Chat GPT does it, Claude does it, Gemini does it. But here's the interesting question, what if your software doesn't actually need text? What if all it needs is a decision? Should I retry this request?

[00:30] Should I call this tool? Which department should handle this ticket? Is this request risky? Should I escalate this to a human? For those kinds of problems, generating a paragraph of text and then writing more code to extract one small decision from that text is a pretty strange way to build software. And that's where Jev comes in. Jev is a new AI model from Type-Safe AI that returns typed probabilistic decisions instead of generated text. You give it application state and structured questions, and it returns decisions that your software can use directly. So,

[01:02] instead of thinking of Jev as another chatbot, it's probably better to think of it as an AI-powered decision function for software. And the way it approaches AI is quite different. Let's break it down. First, let's look at the problem Jev is trying to solve. Imagine you are building an AI customer support system. A customer sends a message saying their payment isn't working and they need help urgently. A traditional LLM can understand the message, but if your application only needs to know which team should handle it, how urgent it is,

[01:33] and whether it needs escalation, you're asking a language model to generate text and then writing another piece of software to extract those decisions from that text. You end up prompting for JSON, parsing the response, validating it, handling unexpected values, and retrying when the model doesn't return exactly what your application expected. The second article describes this as essentially trying to claw the decision back out of language and that extra layer can become a meaningful source of complexity and flakiness in production systems. Jev is built around the opposite idea.

[02:05] Don't generate language and then extract the decision. Make the decision directly. That's what TypeChat means by a system one model. Traditional LLMs are generally used for open-ended generation and deeper reasoning while system one is aimed at the fast judgments that happen inside software. Should the agent retry? Should it call a tool? Which queue should receive this request? Should this be escalated? These are decision problems rather than generation problems. The API reflects that idea.

[02:36] Jev has three core question types: choice, score, and null. Choice selects one option from a set that you define. Score evaluates something against an ordered scale and null is essentially a yes or no decision returning the probability that the answer is yes. So, instead of asking a model to produce whatever format it thinks is appropriate, you define the answer space first and the model returns a value from that structure. That leads to one of Jev's most important differences. Type safety. With a normal LLM,

[03:08] even when you ask for structured JSON, the model is still generating a sequence of tokens and hoping to conform to your schema. Jev approaches the problem differently because the possible outputs are defined as part of the question. That means the model can still make a wrong decision, but it shouldn't suddenly invent a value that your software has no idea how to handle. So, TypeChat doesn't mean mistake-free. It means the output stays within the structure your application expects. Then, there's the part that explains the latency claims. Parallel sampling.

[03:40] A traditional auto regressive model generates tokens sequentially one after another. Jev is designed to evaluate multiple declared questions from the same application state in a single parallel pass. So, instead making several separate model calls for urgency, routing, escalation, and other decisions, those questions can be evaluated together. Type safe identifies this architecture as a key reason for Jev's low latency design, and Jev doesn't just return the decision, it also returns probability and confidence information.

[04:12] That's important because your application can decide what to do with that confidence. A low confidence decision might go to a human, while a high confidence decision could be automated. The threshold can also depend on the consequence of getting something wrong. Type safe's training approach, called reinforcement learning for calibrated decisions, or RLCD, is specifically focused on making those probabilities useful, rather than simply producing an answer that sounds confident. So, how fast is it? Type safe reports end-to-end response times in the

[04:43] range of roughly 70 to 500 milliseconds, and its workflow evaluations report improvements of up to 193.6 times faster and 444.6 times cheaper. These are Type safe's own results for specific system one workloads, so they shouldn't be treated as a universal claim that Jev is hundreds of times faster than every LLM for every task. The more interesting question is where this model actually fits. One example is AI agents. A frontier model can handle the difficult reasoning, while Jev handles some of the

[05:15] smaller decisions happening around that reasoning loop, such as whether to retry, which tool to call, whether to stop, or which sub-agent should take over. Another use case is verification. A large LLM can generate the answer, and Jev can act as a fast layer that checks whether the answer is supported by the context, follows the required structure, or should be sent to the user at all. And this leads to the architecture. Type safe is really pushing a cascade. Jev sits at the front as a fast, cheap, calibrated decision layer. Ordinary code

[05:47] handles what it can. Specialist models handle more specific problems, and the genuinely difficult cases can go to a frontier model or a human. There are already early experiments using Jeff for browser automation, computer use, research paper classification, drones, trading, and even game control. These are very early projects, not mature production case studies, but they show the kind of narrow decision-making problems the model is designed for. And that's probably the biggest idea behind Jeff.

[06:18] It's not trying to replace GPT, Claude, or Gemini, because it isn't designed to write articles, generate code, or handle open-ended conversations. It's targeting a different layer of the AI stack. Traditional LLMs give software intelligence through language. Jeff is trying to give software intelligence through decisions. For years, we've mostly thought about AI as prompt-to-text. TypeSafe is proposing another interface. State plus question, followed by a decision and its probability.

[06:48] And that could be a useful direction for AI systems, because software doesn't always need another paragraph of generated text. Sometimes it just needs to know what to do next.
