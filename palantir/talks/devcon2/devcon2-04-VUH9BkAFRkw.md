---
event: devcon2
index: 4
video_id: VUH9BkAFRkw
title: "xAI x TWG for Model Tuning Infrastructure | DevCon 2"
url: https://www.youtube.com/watch?v=VUH9BkAFRkw
duration: 14:17
session_type: customer-talk
speakers:
  - name: Zach
  - name: Jeff
products: [Foundry, Grok]
organizations: [xAI, Palantir, TWG]
summary: xAI forward deployed engineers Zach and Jeff describe their work with Palantir and the customer TWG on extracting financial data from 10-K PDFs. They compare off-the-shelf models with a custom Grok model that extracts a difficult table with 100% accuracy, and show a Jupyter notebook demo of localization and confidence scoring. They report TWG results rising from 95% to 99.98% cell accuracy and from 10% to 97.5% document accuracy, then describe how xAI and Palantir work together.
keywords: [xai, grok, twg, palantir, foundry, data extraction, ocr, 10-k, localization, confidence scoring, financial analysts, forward deployed engineering, document accuracy]
source: palantir/raw/talks/devcon2/devcon2-04-VUH9BkAFRkw.md
corrections: 4
transcript_source: asr
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# xAI x TWG for Model Tuning Infrastructure | DevCon 2

## TL;DR
- xAI and Palantir worked with TWG on extracting data from financial PDFs, where a single wrong number can derail a deal. [00:11]
- A custom Grok model deployed for Palantir extracted a difficult 10-K table with 100% accuracy, where GPT-4o and off-the-shelf Grok made errors. [05:27]
- The fix was a model architecture change that required no fine tuning, and it generalized to other domains such as manufacturing. [04:55]
- Localization was solved mostly with prompting, and confidence scoring was built from an ensemble of Grok calls plus a Grok verifier. [06:31]
- For TWG, cell accuracy went from 95% to 99.98% and document accuracy from 10% to 97.5%. [11:44]
- Once xAI had access to the Foundry instance, a prototype was working in a single day. [12:46]

## Outline
1. [00:11-02:16] xAI introduction and the two problems
2. [02:16-05:27] Extraction accuracy on a 10-K table
   2.1 [02:16-03:52] Why the table is hard and where GPT-4o fails
   2.2 [03:52-05:27] Off-the-shelf Grok errors and the custom Grok model
3. [05:27-06:31] Response reliability: localization and confidence scoring
4. [06:31-11:12] Demo in a Jupyter notebook on Palantir
   4.1 [07:32-09:07] Question answering and confidence by ensembling
   4.2 [09:07-11:12] Localization, an unanswerable question and a partly confident answer
5. [11:12-12:46] Turnaround speed and accuracy gains for TWG
6. [12:46-14:17] Foundry prototype, working with xAI and Palantir, handoff to Grok 3

## Transcript

### [00:11-02:16] xAI introduction and the two problems

[00:11] **Zach:** Hi, everybody. I'm Zach. And this is Jeff. And we're here on behalf of xAI to talk a little bit about our partnership with Palantir and the work we've done with one of our first customers, TWG. So to quickly introduce our team, we at xAI are building foundation models to help humanity understand the universe. While that's a very ambitious goal, we think there's a lot of value that we can bring today with what we're building. And that's exactly why we've started our forward deployed engineering team to work with all of you guys to make sure that you're getting the most out of our models. We're incredibly excited to be working with Palantir and TWG to design solutions that go all the way from the model down to the implementation. So when we first started working with Palantir and TWG about a month ago, we kind of dove into their use case, learned a little bit more about what they were doing, and pulled out, I think, two key problems that we felt we were uniquely able to solve.

[01:13] **Zach:** The first was the inaccurate extraction they were getting. They were using just standard API models, which, while they can do a lot, are actually limited in what they can do for very specific use cases, such as OCR, because they are able to do so many other things. They're just not optimized for that. The second is reliability of the responses. TWG is working with sensitive data. They're working on tight timelines. And they need to be able to trust that the answers they get are accurate. Otherwise, their use case just doesn't work.

[01:44] **Zach:** And so we had to think a little bit about how we can help make the answers that we give them more trustworthy. So before we talk to you a little bit more about the solution that we came up with, I really wanted to drive this point home that LLMs are actually not a black box, contrary to what a lot of people think. With the right expertise and access to the actual models, we're able to peek under the hood and pull certain levers to get better results for certain use cases. So I'm going to hand it off to Jeff to talk a little bit about what we did.

### [02:16-05:27] Extraction accuracy on a 10-K table

[02:16] **Jeff:** Awesome. Thank you, Zach. So to highlight some of the results, we'll be looking at this 10-K document example that we've shown here. And we'll really focus on the first task of extraction for the two problems that Zach laid out. So for this document and this table specifically here, it's actually a really difficult example to do extraction because there's several factors. One, the text is really, really small.

[02:49] **Jeff:** Two, the margins and the gap between the rows are very, very tiny as well. And then three, there's a lot of very important formatting aspects of the document that lend a lot of information to the semantic meaning of the document. For instance, the indentation and maybe even the bolding of the title and the text. So to show you how difficult this task is, if we fed this table into GPT-4o, you'll notice immediately GPT makes numerous extraction errors all highlighted in red. We can start from the top where the year ended December 31 is in the wrong location. Operating activities is not bolded and then scattered throughout the document, there are numbers and letters being misplaced and misrepresented. If you recall from Manoj, even one number off can completely make a deal go south. So the extraction accuracy here is extremely crucial.

[03:52] **Jeff:** Now off the shelf, Grok also makes some extraction errors. While it does get the formatting of year ended December 31 and the operating activities correct, we actually missed some of the indentation structure on the left. And then there's an interesting case where the dollar signs on the net income loss actually get turned into the letter S. So what's the solution here? Like Zach mentioned, having developed these models ourselves, we know the exact levers to pull so that we can make certain fixes to solve specific tasks like what we're showing here. And the problem we identified is the text is really small and the text is really densely packed together. So we're almost asking the LLMs to take a document out here, squint, and try to make out the information, the formatting, and the content when really we need the LLM to kind of zoom in and look at the image a little bit closer.

[04:55] **Jeff:** And so we identified a particular model architecture change that actually didn't require any fine tuning. And this small tweak was able to fix a lot of these issues. We've also shown with our partners at Palantir that this is generalizable to a lot of different use cases, like high frequency errors that occur beyond just text and even different domains beyond the financial industry like manufacturing. So if we apply this custom Grok model that we deployed for Palantir, you'll notice that it actually resolves every single one of the issues that we've shown before and extracts this table with 100% accuracy.

### [05:27-06:31] Response reliability: localization and confidence scoring

[05:27] **Jeff:** So we just looked at how xAI can help with problems like inaccurate extraction. Next, we'll take a look at response reliability and how we can kind of build systems to provide more trust for the users when they're taking the outputs from LLMs. And the way we're looking to do this is with two aspects.

[06:00] **Jeff:** One, localization, which is providing exactly where the LLM is looking at when it's making its decisions, and two, confidence scoring, so providing an output to the user to indicate how confident the LLM is for a particular response so they can decide whether or not they want to use that output or not. And these were actually two feature requests that Palantir came to us with. And within that call, we provided them two suggestions. So one, for localization, it can actually mostly be solved with prompting. And then for confidence scoring, while Grok doesn't natively support this confidence metric, we engineered a solution where we take an ensemble of methods and then another verifier to compile these results and generate statistics that can simulate the model's confidence in its answer. So we'll hop over to a demo to kind of show you how easy this can be done.

### [06:31-11:12] Demo in a Jupyter notebook on Palantir

[06:31] **Jeff:** So this is just a Jupyter notebook within the Palantir system. And what we're loading here is just the 10-K document that we were showing previously. So this is the table that we saw on the slide. What we're doing here is we're going through the entire document and converting all the images into base64 so that we can feed this into Grok. And the more interesting problem, rather than just extraction, is actually this question answering task.

[07:32] **Jeff:** Can we ask Grok questions about the document to get answers that financial analysts might care about? So here, we're actually going to be using the custom Grok model that we deployed, which we showed worked great for data extraction. Since we know it can extract the data accurately, we're also confident that if we were to ask questions to this model, the internal representation it has for these numbers will be accurate as well. So what we're doing here is we're actually just feeding in 10 images from the PDF into Grok. And this is where what Lorenzo presented works perfectly here. Palantir has a great RAG system that we can use to plug in and pull in the relevant pages and documents. For the sake of this demonstration, we're just going to be pulling in 10 images from this PDF. And we're going to ask Grok, what was the company's net income in 2023? And of course, Grok does answer this correctly, $217 million. But it's missing what we were talking about recently to build trust with the user. What is the confidence in this answer from Grok? And where is it finding this answer? So let's quickly just implement that here. We'll first start with confidence. As described, what we're doing is we're just ensembling a group of models. So here, we're just calling Grok maybe five times. We're going to aggregate those responses. And then we're going to use Grok again as a verifier to aggregate these responses and output a statistic, or in this case, a confidence score for how confident we are with the output of Grok.

[09:07] **Jeff:** And then for localization, it really can be as simple as just some system prompt tuning. So at the end of our prompt, we might just ask Grok, hey, provide localization for the result. Which page, table, row, and column this information is found? And now if we were to ask the same question again, what is the company's net income in 2023? Again, it gets the answer correct. But now it provides the page number, which table it's from, the exact row and column, so the specific cell that the financial analyst can refer back to to double check the work. And then in this example, since it is pretty simple, Grok was 100% confident with the result. Now, what happens if we ask Grok a question that it cannot answer? So for instance, what is the company's total operating expense in 2027? If we feed this into Grok, it will tell us that, hey, given the documents, there is actually no information on 2027. It will still provide localization and say, I did find information for 2023, 2022, and 2021, but there is nothing on 2027. And it was confident that it could not give an answer in this case. But in many situations, some of the questions can be kind of challenging. So what if there is a question that Grok is not fully confident but still spits out an answer? So what we asked here is, what is the effect of foreign exchange between euros and dollars on cash, cash equivalents, and restricted cash? So within the 10-K documents, they only had values on the effect of foreign exchange for all cash, cash equivalents, and restricted cash. So adding those euros and dollars would actually confuse the model a bit. The answer it gives here, it still will try to find an answer for you because it actually localized a particular region within the documents that could answer this question. But you'll notice the confidence is not 100% because it is still trying to find information about euros within the document, and it could not. So as we go back to the slide, I will pass it back to Zach, who will talk about just how fast we move here at xAI and what it looks like to partner with us and Palantir.

### [11:12-12:46] Turnaround speed and accuracy gains for TWG

[11:12] **Zach:** Thanks, Jeff. Yeah, so you might be wondering, how long does this sort of thing take? Well, when you're working with xAI and Palantir, the answer to that is not very long at all. So to give you a sense of how quickly we were able to move here, we basically got introduced to TWG, and they gave us kind of an initial evaluation set with some data that kind of represented the task because we just didn't have the legal clearance to work on the actual data yet. But once we got that, we were able to turn it around in just two days and take them from 95% cell accuracy with off-the-shelf models and 10% document accuracy to 98% cell accuracy and 50% document accuracy, with document accuracy being how often do we get the entire document correct. This was pretty good. We were happy with these, but it wasn't good enough. So we asked them for another evaluation set. We were able to kind of look at that, get a more robust view of the problem, and robustify our solution as well. And with that, we were able to take it to 99.98% accuracy, so almost perfect, and 97.5% document accuracy. So going from 10% document accuracy to 97.5% document accuracy, that was an unbelievable jump that really unlocked their use case.

### [12:46-14:17] Foundry prototype, working with xAI and Palantir, handoff to Grok 3

[12:46] **Zach:** The final sprint we did was implementing localization and confidence, which Jeff just explained. And we were able to, once we got our hands on their Foundry instance, actually last Thursday, we were able to take just a single day to get a prototype up and working. So yeah, we like to move fast. It's deeply ingrained in our culture. And we're excited to do this sort of thing with all of you guys. So to kind of wrap things up, what does it look like to work with us and Palantir?

[13:17] **Zach:** So similar to what you're used to with Palantir, we have forward-deployed engineers who will kind of work with the Palantir team you're already working with to deeply understand your problem and see how we can fix it from the model side. So this includes everything from fine-tuned models to just custom deployments to just using our team's prompting expertise to help you solve your problems. We have offices in San Francisco, Palo Alto, and London. So we're quite literally available 24-7 and super excited to get working with you guys. So one thing I would like to add is that all of the results that you guys just saw was actually just done with a Grok 2-based model. And I don't know if you guys have been kind of paying attention to our news, but we released something we're pretty excited about last week. So we'll introduce Jimmy, one of our co-founders, to talk to you a little bit about Grok 3 and what's next for xAI.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Time since xAI began working with Palantir and TWG | about a month | 00:43 |
| Accuracy of custom Grok model on the 10-K table | 100% | 05:27 |
| Number of Grok calls ensembled in the demo | about five | 08:34 |
| Images from the PDF fed to Grok in the demo | 10 | 08:03 |
| Net income in 2023 in the demo answer | $217 million | 08:03 |
| TWG turnaround for first improvement | two days | 11:44 |
| First evaluation set, off-the-shelf models | 95% cell accuracy, 10% document accuracy | 11:44 |
| First evaluation set, after xAI work | 98% cell accuracy, 50% document accuracy | 11:44 |
| After second evaluation set | 99.98% accuracy, 97.5% document accuracy | 12:14 |
| Time to Foundry prototype with localization and confidence | one day | 12:46 |
| Date the Foundry instance became available | last Thursday (relative to the talk) | 12:46 |
| xAI offices | San Francisco, Palo Alto, London | 13:17 |
| Model behind all shown results | Grok 2-based | 13:48 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 00:11 | XAI | xAI | high | Company name; applies to every occurrence (00:11, 05:27, 11:12). |
| 02:49 | GPT 4.0 | GPT-4o | medium | Model name; the speaker compares against a GPT model and "4.0" is the usual recognition of "4o". |
| 03:52 | Guac | Grok | high | Product name; the speaker discusses off-the-shelf Grok in contrast to the custom Grok model. |
| 11:12 | Zak | Zach | high | Same speaker introduced himself as Zach at 00:11. |
