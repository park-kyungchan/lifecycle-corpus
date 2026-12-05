---
title: "Your Fridge Is a Valid Payment Device — Eleonora Drykina & Nina Žižakić, In The Pocket"
channel: "AI Engineer"
video_id: "gonAewBZxfU"
url: "https://www.youtube.com/watch?v=gonAewBZxfU"
upload_date: "2026-10-14"
duration: "25:01"
captions: "youtube-automatic"
track: "en"
fetched: "2026-12-05 (yt-dlp 2026.11.23)"
text: "original captions, converted from WebVTT; not edited"
---
# Your Fridge Is a Valid Payment Device — Eleonora Drykina & Nina Žižakić, In The Pocket

[00:01] Hello, welcome to our lecture titled "Your refrigerator is a valid payment device: RAG in production." Let me start by explaining the name. So , this is a page from one of our clients' rules. This is one of the many documents on which we built our RAG system. You expect to see dry financial documents, and for the most part they are just that . But there are also

[00:32] interesting moments. For example, here is this page, which lists devices that can be used to pay. There are the expected things, like phones or cards, but there are also more creative ones: cufflinks, a handbag, clothes, and even a refrigerator. I thought it was really cool to find such an interesting fact in documents that should have been very boring. Well

[01:06] , let's introduce ourselves. This is the only photo we have together . We don't usually wear VR headsets, but that day in the office we were trying out various interesting gadgets. I am Nina. I am an AI engineer. And I am Eleanor. I am a product engineer. We work at In The Pocket, a digital product studio headquartered in

[01:36] Belgium. We help our clients with AI transformation and software development . Today we will talk about the RAG project that we created for our client, a large Belgian fintech company. We will preserve her anonymity for this report. Essentially, this is a classic RAG problem.

[02:07] In this report, we want to show the technical decisions we had to make and delve into how we built it. This is a report that would be useful for us at the beginning of this project. So, what is our problem? Our client operates the largest payment system in Belgium, and all the rules

[02:37] are written in rulebooks. That's about 270 PDF files. That is about 6,000 pages. Most of the information is contained in tables. Approximately 3000 tables. This is how they structure their knowledge. A lot of important knowledge is contained in the tables themselves. Rulebooks often refer

[03:08] to each other. One collection refers to another, that to yet another, and so on. Working with RAG for a financial institution has its own challenges. The first of these is quoting. Of course, the answers must always be correct. But in a financial context, it is especially important.

[03:40] Therefore, each answer should contain a link to a specific section and page of the rules. So that users can see where this answer came from. The second point is justification. The LLM running at the core of the system is a generic model, so it is trained on general knowledge. So she knows a lot, including about other payment systems, how they work, and what their fees are. We had to decide and

[04:11] make sure what knowledge could be used. For example, knowing what a bank is is normal, it's logical , and it's not something that will be defined in the rules. But how much another payment system charges or how it works shouldn't be in the answer if it's not in the rules. This is what the solution we created looks like. This is a chatbot. You ask

[04:42] a question and it answers based on these rules. If the answer is in the table , it will also show that table. Below the answer is a list of sources used to form it, including the section and part of the rules, so that the user can open this document. In this example, I asked, " Can I pay with my refrigerator?" I got the answer, and then I can

[05:13] ask follow-up questions. This is what the whole system looks like. It consists of two parts. On the left is indexing, which is what we do offline. With each new rule release, we convert these PDF files into fragments and store them in a vector database. And on the right is service, that is, the online part for each user question. The agent

[05:48] searches this database, and then the response is streamed to the user. I'll talk about indexing, and Eleanor will talk about the maintenance part. So, about indexing: the setup is pretty simple. We take PDF files, break them into fragments, and add metadata to each of them. We perform special

[06:19] processing of the tables and then generate embeddings. We generate two types of embeddings: dense and BM25. So, I'll go into detail about the first three steps now, and Eleanor will talk about embeddings later. The first step is to split the PDF into fragments. We extract the text from each page,

[06:49] divide it into paragraphs, and group the paragraphs into a snippet until it reaches about 2000 characters, and we make sure not to break the tables between the two snippets. We also define section headings using regular expressions, for example: " section three" or " 4.2.1". This gives each fragment its path to the partition. For example

[07:20] , this fragment is in section four, paragraph 4.2. This path is used to add a link, as well as to retrieve the entire section when the agent needs more context. This works because we don't overlap the fragments. So, a chapter is simply a collection of fragments. If you put them in the correct order,

[07:51] they are restored to their original form. For the second step, we add metadata to each fragment. For example, here is a text fragment from this refrigerator user manual. Below are some metadata fields. We need the guide title and page number so we can display them in the link or on the source card for the user. This

[08:27] allows the user to go directly to the PDF file. We also use section paths both for citation and so that the agent can get the entire section at once. We also have a fragment index that allows an agent to piece together a section or even the entire guide . The agent

[08:58] uses the guide ID to get a list of all available guides. When indexing each manual, we use LLM to generate a summary table of contents, which is added to each fragment as a description of the manual. So, this way the agent knows which document the excerpt comes from. The rest of

[09:31] the metadata are business logic fields. That is, what is the rulebook, what rules does it apply to, whether it contains a table— this is what the agent uses or receives along with the search results. The third stage is table processing. This is important because, as I said, there is a lot of knowledge in the tables

[10:01] . At first, we somehow didn't realize this. The initial processing was just a simple text extraction from the PDF file, and it formatted the tables poorly. But in this example, you can see that the "domestic" field spans multiple rows, " cross-border" spans two more rows, and " refunds" spans both. So

[10:37] if it's not clearly translated into text format, the agent could get the wrong information, and especially with important things like commissions, it's important to get the right row and the right column. So we convert the tables to CSV format, essentially duplicating those fields, and then that's how we

[11:11] get the data to the agent, and when it gets it, it reads the correct row. Exactly the one he needs. And this really improved the accuracy of the answers significantly. So, it was about indexing. Now we have about 4,000 fragments. And now Eleanor will talk about the service part. Yes.

[11:42] So, the previous part was about building an index. Now this part will be about finding those same 10 fragments out of the 4,000 prepared. An obvious step would be to use dense embeddings when asking questions and convert each fragment into a vector for distance comparison. This is great for understanding the content, but rule codes, message names, precise identifiers will look like noise

[12:13] to the embedding, even though to the user asking the question, it is often the essence of the question . With BM25 we have a mirror image. Exact tokens will work, but paraphrasing won't. Therefore, we combined both approaches in one query and combined them using the Reciprocal Rank Fusion method. Um, dense vectors—top 50 , BM25—top 50, we combine them into top 30, rerank them by the content of the sections, and pass the top 10 to the agent. And a

[12:45] nice feature of RRF is that we don't need to calibrate the estimates between these two methods. When evaluating search results alone for 63 questions, compared to dense embeddings, the hybrid approach increased the success rate from 92 to 97% and did not miss any questions that dense embeddings could have found. So, we have 10 decent chunks, but not every question

[13:15] fits into 10 chunks. Some of them are interconnected . One reference links to another, and the answer will only be complete when you follow that link. Some of them require a broader context. For example, all the fees for this type of transaction will never be in the top 10 of anything. So instead of a fixed pipeline of "search, then generate," our agent has four tools. From narrow to wide. Directory searches always come first. These are the 10 fragments we talked about on the previous slide.

[13:47] If that's not enough, the directory partition extraction tool extracts the entire partition by its path. This is exactly the approach that Nina mentioned earlier. Storing the path to the partition. And this space here, when you delete it—it's just getting each fragment with this path, sorted by fragment index. Above that, getting a full directory only works for small directories. And a list of available directories for

[14:17] cases when the agent needs to know what even exists. So, a few safeguards helped make this work in practice. First, if the directory is too large— more than 100K tokens—the full directory tool refuses to load its contents into the context and instead returns a list of available sections with a warning that the directory is too long. Second, if the

[14:49] section name doesn't match, it returns the available sections so the agent can try again rather than giving up or trying to make up a name. And the last one is a tool called " disciplinary instruction" in the query. Since most questions require two to four calls, before the sixth call, the agent is instructed to ask themselves whether they are getting something truly new or simply reframing a search that has already failed. And this idea

[15:22] came about when we were watching real-world traces where an agent would run the same search over and over again, hoping that a number would eventually appear. So the price of all this is latency, with a median of 38 seconds per response. This is not just a chat response. This is a small research task. And we rely on streaming to make 38 seconds feel like a workflow, not a frozen chat. This

[15:56] brings me to the next slide. So, in the first iteration, we really wanted to move away from the basic chatbot interface. We prepared the interface components and described them as Pydantic models available to the agent, saying, “Here are the components you have . Use them in your answer along with the text. For example, a source card was a component, an event could be made a component, a collapsible list could be a component , etc. The idea was to have a somewhat AI-generated

[16:26] interface that would be more readable than a simple sheet of text. The problem is that you can't stream a partial Pydantic object. It becomes valid JSON only after the last token arrives. As you can see, for a system that takes 38 seconds to respond, that meant 38 seconds of blank screen, and then everything appeared at once. So, the solution that saved the user experience was to split the response into parts. The agent now streams Markdown text

[16:57] token by token, and the interface styles it in real time as it arrives. And then the source card becomes a separate element that is a real component of the interface. It doesn't contain information that you would want to click on before reading the entire answer. So we have nothing to lose by waiting for a complete answer before adding this component. This gives us an interactive card instead of a regular in-text link, which is more user-friendly. But

[17:30] once that answer appears on the screen , the next question is what the user will do with it. Click on the source, copy the response, continue the conversation, or leave. It is this user experience that we want to track, and this brings us to logging. So, for now, we have chosen the simplest solution for logging—Azure Table Storage. We log every question,

[18:01] tool call, response, feedback ( positive or negative), as well as events like clicking on the source or copying a response , along with a conversation history that is intentionally kept small. These are just the last 20 posts as context. For the stage we are at now with this product, that is enough. As the product grows, we will understand what we will need at that time. And how do we know that all this really works? Our

[18:34] assessment questions come from real sources, we conducted two rounds of testing with real users, plus there are rules of conduct for our AI system regarding what it can and cannot do. For example, no advice, maintaining neutrality towards competitors, and clearly stating when something is not in the guides. We have about 86 end-to-end tests run through Promptfoo , a full evaluation by the LLM- agent against the criteria, as well as

[19:04] a check that the correct source has been cited, plus an evaluation of just the search from the previous stages. We learned two lessons from our experience that we want to share: first, LLM scores have background noise, and you need to rerun the tests before you can trust the results. For example, when we conducted our own evaluation, five out of 12

[19:34] outcome changes did not repeat. And secondly, sometimes the problem lies in the assessment system itself, not in the model. We had a case with a " hallucination" of a date for which the referee kept giving fines, and then it turned out that this date was the real text in the rules. Yes. Now about the use. We launched this

[20:05] rules assistant in June. Initially, it was only available to our clients' internal users, and the goal is to provide access to their external participants and clients by the end of the year. So, at this point, we already have some usage metrics. We

[20:37] have received about 900 questions so far. They are distributed across over 100 conversations, and about 34 people actually use them. We also collected feedback through “likes ” and “dislikes,” but most people stopped using this feature after the first month. We also have data on how many times sources were clicked on or answers were copied . But that's all the numbers are. We also

[21:10] use AI for analytics. Here on the right we see how LLM interpreted it . We noticed that in the first month when we brought people on board, there was some “ red teaming” going on. People tried to hack the assistant, make it go off topic, or asked strange questions. But by the

[21:41] third month, over 90% of the questions became real and to the point. Secondly, people use it for real-world cases. We saw users inserting emails from customers and asking for help responding to them. Or they inserted a real message from the protocol, a table, etc., and then composed the answer they wanted to check. And

[22:15] third, since we didn't get a lot of feedback through " likes" and "dislikes," we tried to determine the tone of the conversations by analyzing the following questions. So if people say "thank you" or move on to a new topic, we, yes, count that as a positive interaction. And if they ask the same thing again, it 's most likely a negative interaction.

[22:48] And we saw that most of the conversations were successful. So , to summarize, what are the main conclusions from this project so far? When it comes to documents, we found that it is important to maintain their structure. So sections are important both for getting an answer and for the agent to be able

[23:18] to capture knowledge in some way . We also saw that tables require a separate approach and special handling. On the agent side, as mentioned, it was important to provide different levels of granularity and define the amount of context needed, and overall we benefited greatly when we moved from a one-time query

[23:48] to LLM to an agent search. We saw that the assessment scores increased significantly. From a UX perspective , it was the streaming of data that made this tool convenient and useful. And we only add structured components when the

[24:19] user interface requires it. And finally, we think it's important that we tested with real users early on, and also used those interviews to create evaluation prompts that help us shape the product and decide whether what we think is an improvement is actually one.

[24:53] Thank you for listening to our report. Thank you.
