---
title: "Is a Faster Model Actually Faster? Test the Whole Job — Morgan Suo, MiniMax"
channel: "AI Engineer"
video_id: "YvQ4BVTWfHI"
url: "https://www.youtube.com/watch?v=YvQ4BVTWfHI"
upload_date: "2026-10-21"
duration: "17:42"
captions: "youtube-automatic"
track: "en-orig"
fetched: "2026-12-05 (yt-dlp 2026.11.23)"
text: "original captions, converted from WebVTT; not edited"
---
# Is a Faster Model Actually Faster? Test the Whole Job — Morgan Suo, MiniMax

[00:12] Uh I'm Morgan from Minimax. Uh how many of you knows Minimax before? Oh. Wow. I like that. Yeah, because uh our journey is made a company for three almost three years. But when we first I step into the American market, like almost no one knows us. But at that time we have the first video generation model. So I will show you something of that at the end of this speech. But first I will show you like about our the latest large language model, which will be released next week.

[00:43] So uh today I would like to My topic is the hidden cost of a faster model. So when people thinking about like if you have a AI application, your product built in in your own workflow. So when a new model arrives, when I say, "Oh, please, we have a new model. Do you want to try it?" It can generate a task faster, but yeah, I think your question is, "Should I switch to that model?"

[01:13] So you try a research task and the report just come back very soon. And but it misses a very important source. So someone has to find that source and fix that report. I think this is the thing we did every every day. So did the job really got with this faster model? Today we will look at how we reduce the model computation. And then we will ask how to test the value of those changes of this model.

[01:44] So let me show you the job that we will use to answer this question. So at Minimax, we build different multimodal models and products like people use. And the quick chat reply and research report actually have different needs. So, the task tells us what good performance means. Today, I will focus on our latest large language model M3.1 Flash and one research job. So, here's the analyst question.

[02:16] As AI server demand is growing, are the companies supplying the circuit boards turning this growth into cash? The PCB there means printed circuit board. I think you guys know that. And it connects electronic components that inside devices that such as the AI servers. So, our research case looks like companies in this supply chain. The internal review describes work across 14 company reports. And the model has

[02:46] several jobs. It must find the right reports. It must compile the same reporting periods. And it must keep different businesses separate. Then, it must explain what the numbers mean. Think about the analyst who receives the report. They need to open the source behind an important claim. And they need to check a calculation. They need to see what evidence could change the conclusion. So, a useful report gives the analyst something that they can check.

[03:17] And that is our standard for finished research job. So, one finding shows why those checks matter. This internal review highlighted a very useful distinction. So, profit can grow, but cash flow tells a different story. A company sells more, so its reported pro profit rises, but customers have not paid yet. Or it has bought materials that are still in

[03:47] storage. So, another the analyst needs to know why. The model should point to the cash flow statement and the relevant is disclosures. So a report earns trust when its claims can be checked. And the internal review here describes the research output. So we still need to verify its sources and calculations and also we also need to measure the time and cost on this same job. But the technical tasks are hard. You separate tasks. So they help us to understand

[04:19] specific trade-offs. With this job clear, so let's look at what changes inside M3.1 flash. This table shows the main changes inside M3.1 flash. So I will connect them to a few simple questions. First, where can we reduce the attention work? And second, where can we store and move large data? And third, how does us the serving setup affect the time a user waits?

[04:52] And fourth, we also can show how much reasoning the model does. These choices affect different parts of the job and each knows a check against the result we want. So every optimization has to help the finished job. And let's begin with how the model uses a long input. So nowadays I think every model says, "Oh, I have a very big context window." Like we said, we have 1 million. So among these 1 million, how it can help

[05:24] you to find the upper find your result quickly, faster, and correct? So some passenger passages like in this report matter just much more than others for this question. So sparse attention itself means like we use it's a very small selections that first like the blue uh box there. So, it scores the blocks of the text, and the main attention then calculation calculate the uses of the

[05:55] selected blocks. And the model also keeps the nearby text in view. And this selection actually they can change with the query, and different questions can also needs different passages of the the context. And the number on at the bottom show how much text this published example flash. And the full input can be much longer. For our research job, the goal is to reduce this attention work across many of these documents. But

[06:27] just within this document, a very short footnote there may change the entire conclusion. So, for a cash flow question, the footnote may matter more than the pages of industry outlook. So, we want the model to include that passage, too. Less attention work still has to find the important evidence. So, the next question is simple. Can we still find the facts we need? M3.1 flash also uses like the this

[06:58] sparse attention in its first uh three layers. That makes this retrieval an important check. So, this separate task places facts at different off positions in long inputs. So, in one run, the model passes all 39 requests, and the longest inputs were about uh 830K uh tokens. So, the the result covers the cases in this task. And for our research job, we need task with real reports. Can

[07:29] the model find the cash flow footnote? Does it use the right reporting period? And can it spot a conflict between different documents? So, move this important passage to different places in the input and then ask the same question again. A long input is useful when the model can find a key fact. So, finding the evidence is one check, too. Next, we look at the numbers we used inside this model. So, the model keeps the internal

[08:00] information from earlier text, which we call this KB cache. And M3.1 flash changes its keys and values from 8 bits to 4 bits. But, the query still stays at 8 bits. And this can reduce the data we store and move. It also changes the position of that internal information. Look at that paper. So, the average scores actually is almost the same. But, the fine score there, it drops like 6.6%. So, some but

[08:32] some other scores rises. So, the average score actually can hide a mistake we your user cares about. This compares that two full setups, but it does not tell us which changes caused each score. So, for our research job, we should check the output output again. Are the sources right? Are the calculations right? And does the explanation match the evidence? So, the same ideas applies to another part of the model. It's experts.

[09:05] Our model is the MOE MOE architecture. So, it has the computing parts that we called experts, which is the MOE MOE experts. So, it selects some of them for each token. In M3.1 flash, these selected experts use 4-bit weights and the activations. The shared expert is outside this change. And weights are stored model values and activations are values the

[09:35] model calculates. And lower precision can reduce data movement and support more efficient computation. But the full calculation has several steps. So we scale the numbers, we run the calculation, and restore the scale. The position of these steps really matters. And the table shows like where scale restore happens. And getting that order right is the part of getting the answer right. So FastMat still has to be correct.

[10:06] And when we check the complete result, we will measure the complete implementation. And for this research job, we run the same questions again. We inspect whether answers still miss our checks. And now we look at inside. We have already look at inside the model. And now we can look at how it generates an answer for you. So a serving method called speculative decoding works in two stages.

[10:36] A faster draft process that can help you to propose a short sequence of tokens. And that then the target model can checks it. And the system keeps this first part that the target accepts and makes a correction when it's needed. And then continues this whole process. And sometimes it keeps several proposed tokens, and sometimes the draft does work what it cannot keep. So the opportunity here is to guess several

[11:06] tokens from one target check. And but drafting takes time, checking takes time, rejecting these tokens also takes time. So count the time spent checking the draft, too. This checks proposed tokens. And but financial claims and sources need their own checks. So for our research job, we should also include a source retrieval, the tool calls, and retries. The final measure is the time to a report that an analyst can really use in their home own

[11:38] work. So, even when one request runs well, many users can change this experience. Here's a separate serving task. So, it's uses the story generation with low reasoning effort. But, the concurrent requests now like we rise from the 32 to 64. So, the total output per second grows about 1.9 times. But, look at the wait time. Actually, it

[12:10] the P95 wait for the first token rises. It goes from about 1.5 seconds to 11.3 seconds, 0.6 seconds. So, for 95%of this request, the first token arrives by this time. And the wait now it's becomes like eight times longer. So, the medium stay list as the the time that we can satisfied, but we we cannot only look at the medium

[12:41] time. So, it can change everything that if we only like look at that one. So, the users feel the wait and even when the throughput you you see like, "Oh, we have throughput like more than 300 per second." But, still you need to care about the final wait time. So, the first token may be reasoning and we will still need to measure when the usable report arrives. So, set a deadline for that report, then we choose a low that meets it. And there's a one more setting that change

[13:11] the work we ask the model to do. So, this is the first time we just use this different reasoning control. So, from this part, this is the the max changes that we use in the request. And it can controls how many tokens we use for this model thinking. So, in the document set up here, so thinking stays on, but if we leave the effort blank, the default is max. So,

[13:43] default can change the amount of work we request. And one coding task here shows the trade-off. So, high reasoning and a max reasoning. So, the high uses fewer output tokens than the max, but the accuracy actually fell from 80%to 68%. So, the fewer tokens came with lower accuracy on those task items. So, give this task the thinking budget it really needs.

[14:13] So, for our research job, compare these settings on the same reports and check whether each setting finds the evidence and the supports the calculations. And the quick first pass on the report ready for review may need different budgets. So, we need to record this setting uh which reasoning control we need to put and then used in our later work. Okay. Then, we ship this research

[14:44] workflow with all these um new updates we have with this model. First, we can fix this question on the source reports and use the same information cut off and grow agree on what makes a report acceptable before running this comparison. And then, we can check three things. The first is, can the analyst trust the report? And open the resources behind the important claims and check the reporting periods, recalculate the

[15:14] financial financial numbers, and then look for the evidence that could change the conclusion. And second, what did the finished job cost? How long did they take? And include retrieval, tool costs, and the retries. So, if a person must fix the report before use, count that work, too. So, include all the failed attempts in the cost of producing of producing this acceptable reports. So, test out the number of these new

[15:46] users you expect and check whether reports are within the promised time. And the measure the cost of reporting can actually use. And the third one is, can we repeat this result? Save the this model and the runtime versions, and also save the prompt, settings, and sources. So, keep these examples of failures, and we can start with a small rollout and keep a way to switch back. So, before we finish, here's a short record of today's talk. It's created

[16:18] with MiniMax A3, our AI video model, and you can check it. So, this is another model that we are working on, and it's open weights. So, everyone that who wants to build this actually is only a one problem with the text video. Okay.

[16:50] So, let's return to this our opening question today. Should we switch to a faster model? And look at this finished job that we're talking about for the last 18 minutes. So, for our analyst, that means a report with resources they can open, and it has numbers they can check. It must arrive when they need it. And for our this M3.1 flash, changes how we spend computation, And the complete task shows that those changes means for the

[17:22] user. So, measure what we cost to finish job and on time. So, faster models I think like faster models really matter. But what matter most is what we can do with them. Thank you, guys.
