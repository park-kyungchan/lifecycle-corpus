---
title: "LangSmith in 5 Minutes (Clearly Explained)"
channel: "Cloud X Berry"
video_id: "dNYavjXb1Gk"
url: "https://www.youtube.com/watch?v=dNYavjXb1Gk"
upload_date: "2026-08-29"
duration: "5:34"
captions: "youtube-automatic"
track: "en-orig"
fetched: "2026-12-05 (yt-dlp 2026.11.23)"
text: "original captions, converted from WebVTT; not edited"
---
# LangSmith in 5 Minutes (Clearly Explained)

[00:00] You've built an AI application. A user asks a question, your application sends it to an LLM, and the model generates an answer. Simple enough, but then your application starts growing. Maybe it needs to search through documents. Maybe it needs to call an API. Maybe the AI needs to use different tools depending on what the user asks. So now, one simple question can trigger a whole chain of operations before the user gets a response. And here's where a problem starts to appear. Suppose your AI gives the wrong answer. What do you do? You

[00:31] can see the user's question. You can see the final response. But what happened in between? Did the model misunderstand the question? Did your rag system retrieve the wrong documents? Did the agent call the wrong tool? Or maybe the answer was correct, but the application suddenly took 15 seconds to respond. At this point, looking only at the final answer is not enough. You need visibility into how your AI application handled that request. And that's where LangSmith comes in. Let's take a simple example. Suppose you're building an AI assistant

[01:01] for an online store. A user asks, "Where is my order?" Your application might first send that request to an LLM to understand what the user wants. Then it calls an order tracking service. The service finds the order and returns its current status. That information then goes back to the model, which generates the final response. For the user, this is just one question and one answer. But internally, the model was called, a tool was used, data was retrieved, and a response was generated. Now, let's make the request more complicated. The user

[01:32] says, "Cancel my order and recommend something similar." Now, the application might need to understand the request, cancel the order, search for alternative products, and finally generate a response based on everything it found. But what happens if something goes wrong? Maybe the cancellation worked, but the recommendations were completely unrelated. Maybe the AI called the same tool multiple times. Or maybe one particular LLM call is making the entire application slow. In traditional software, developers use logs and monitoring to understand what their applications are doing. If something

[02:02] fails or becomes slow, they want to find out where the problem happened. AI applications need the same thing, but now we also care about the prompt sent to the model, which model was used, how many tokens were consumed, how long each step took, how much the request cost, and what decisions an AI agent made. This idea of understanding and monitoring what is happening inside an application is called observability. And LangSmith gives you observability for your AI applications. One of the main ways it does this is through tracing. Think about one request sent to your AI

[02:33] application. That request might trigger multiple operations. Maybe your application calls an LLM, retrieves some documents, calls a tool, and then sends the results back to the model. In LangSmith, each individual operation is represented as a run. When you put those runs together, you get a trace, which represents the overall execution of that request. So, a user asks a question. The application calls the model. The model decides to use a tool. The tool returns some information. The model then generates the final response. All of that together becomes the trace, and the

[03:03] individual steps within that execution are the runs. This allows you to inspect how a request moved through your application, which steps took the most time, what information was passed between different components, and where something might have gone wrong. But understanding what happened is only one part of building a good AI application. Suppose you've built a rag application, and you decide to make some changes. Maybe you change the prompt. Maybe you switch to a different model, or maybe you change the way your documents are retrieved. The application still works,

[03:34] but did it actually get better? That's where evaluation comes in. You can create a set of questions or test cases and run your application against them. Then, when you make changes, you can run the same tests again and compare the results. Maybe the new prompt produces better answers. Maybe another model is faster, but less accurate. Maybe a different retrieval strategy improves the answers, but increases the cost. Instead of changing things and simply hoping for the best, you can actually measure how those changes affect your application. And this becomes especially useful because building AI applications is often an iterative process. You

[04:06] change a prompt, switch a model, add a tool, or modify your workflow. Every one of those changes can affect the final result. So, tracing helps you understand what happened during an execution, while evaluation helps you understand how well your application is performing. Now, this also helps us understand where LangSmith fits alongside LangChain and LangGraph. With LangChain, you can connect different parts of an AI application, such as models, prompts, documents, and tools. With LangGraph, you can build more complex workflows, where the AI can move through multiple

[04:36] steps, make decisions, use tools, and maintain state. But after building those applications and workflows, you still need to know what happens when they actually run. Which path did the agent take? Which tools were called? Where did the application become slow? Why did it produce a particular answer? That's where LangSmith fits in. LangChain helps you build the application, LangGraph helps you build complex workflows, and LangSmith helps you trace and evaluate what happens inside those applications. Of course, if you're writing a simple script that sends one prompt to an LLM

[05:08] and prints the answer, you probably don't need this level of visibility. But once you start building applications with multiple LLM calls, rag pipelines, external tools, agents, and complex workflows, simply looking at the final response is no longer enough. And that's really the simplest way to think about LangSmith. It helps you see what happened, understand how your AI application performed, and measure whether your changes actually made it better.
