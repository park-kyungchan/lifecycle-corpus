---
event: aipcon8
index: 4
video_id: dQ8KeyVmfUM
title: "Weeks to Hours: Accelerating Drug Discovery with AIP | Novartis at AIPCon 8"
url: https://www.youtube.com/watch?v=dQ8KeyVmfUM
duration: 12:00
session_type: customer-talk
speakers:
  - name: Birgit Schoeberl
    role: Head of Data42 at Novartis
  - name: Unknown speaker 1
products: [AIP, Ontology]
organizations: [Novartis]
summary: Birgit Schoeberl, Head of Data42 at Novartis, describes how Novartis and Palantir have built Data42 since 2019 on the Ontology and AIP, combining real world data from over 700 million patient lives with data from 3,000 clinical trials. She presents two production applications: Chat RWE for cohort feasibility queries on real world data, and Closing the Loop, which uses AIP agents to automate human dose prediction. She reports that dose prediction time per compound fell from one week to two hours and that almost 100% of small molecule projects use it.
keywords: [novartis, data42, drug discovery, ontology, aip, ai agents, real world data, clinical trials, chat rwe, closing the loop, human dose prediction, translational modeling, reproducibility]
source: palantir/raw/talks/aipcon8/aipcon8-04-dQ8KeyVmfUM.md
corrections: 12
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Weeks to Hours: Accelerating Drug Discovery with AIP | Novartis at AIPCon 8

## TL;DR
- Novartis says it takes about 12 years and three billion dollars on average to develop a novel medicine, with an odds ratio of 1 in 10,000 for a discovery stage molecule to reach regulatory approval.
- Data42 started with Palantir in 2019 and, using the Ontology and AIP, combines tens of billions of rows from over 700 million patient lives of real world data and 3,000 clinical trials with about a million patients.
- Chat RWE is an AIP-based tool in production across Novartis that lets scientists run cohort feasibility assessments on real world data without writing SQL.
- Closing the Loop uses AIP agents to automate creation of all possible dose prediction scenarios and writes decisions back into the Ontology.
- Dose prediction time per compound fell from one week to two hours, and almost 100% of Novartis small molecule projects use Closing the Loop.

## Outline
1. [00:00-02:26] Drug discovery challenges
   1.1 [00:39-01:21] 12 years, three billion dollars and a 1 in 10,000 odds ratio
   1.2 [01:21-02:26] Three elements needed to improve probability of success
2. [02:26-05:04] The Data42 approach and building the data foundation
   2.1 [02:26-03:08] Partnership with Palantir since 2019 and the meaning of 42
   2.2 [03:08-05:04] Data scope and Ontology-linked data across compounds, trials and biomarkers
3. [05:04-07:32] Democratizing data access with Chat RWE
4. [07:32-10:47] AI in dose prediction: Closing the Loop
   4.1 [08:58-10:47] AIP agents, scenario automation and Ontology feedback
5. [10:47-12:00] Results and future impact

## Transcript

### [00:00-02:26] Drug discovery challenges

[00:00] **Unknown speaker 1:** Please welcome Head of Data42 at Novartis, Birgit Schoeberl.

[00:00] **Birgit Schoeberl:** Good morning. Now we're switching gears. My name is Birgit Schoeberl, Head of Data42 at Novartis. Novartis is a leading global medicines company and we focus on science and innovation. I'm really excited to be here today to share with you how we reimagine the way we discover novel lifesaving medicines with the power of data and AIP. So as many probably know, the pharmaceutical industry faces a big challenge. Currently it takes us about 12 years on average and three billion dollars to develop a novel medicine. This is largely driven by a low probability of success with an odds ratio of 1 in 10,000 for one of our discovery stage molecules synthesized by chemists early on to ever reach regulatory approval. So this is not a problem we can solve with vibe coding alone. So at Novartis we believe that improving the probability of success requires three critical elements. So one is a democratized access to context-enriched integrated data across discovery, preclinical, clinical and real world data. Worldclass scientific talent. And on top of that, intelligent tools including predictive and generative models that support our scientists in making breakthrough discoveries, going way beyond the classical productivity tools. So for our scientists, and for me honestly, it's not the goal to go home 30 minutes earlier to walk my dog. It's really, I want to improve this odds ratio and help our patients who are waiting for a new life-saving treatment.

### [02:26-05:04] The Data42 approach and building the data foundation

[02:26] **Birgit Schoeberl:** With Palantir as our partner, we're building a framework that allows us to use AI agents with scientific depth anchored in our data. So let me share today two examples. We started working with Palantir relatively early on, in 2019, to develop the technology behind Data42. Some of you might wonder why 42, and I guess I have the coolest job title probably here in the room. We are inspired by The Hitchhiker's Guide to the Galaxy. So in order to find the answer to life, the universe and everything, Data42's mission is to leverage and unlock the value of Novartis' data in a secure and well-governed way. This includes proprietary compound data, preclinical efficacy and safety data, clinical data including lab data and biomarker data, as well as real world data, for example electronic health records. You can see that some of the data, especially biomarker data, can be quite sensitive but also highly complex. And in order to really fully understand our clinical data, it is essential that we're able to link the structured data to unstructured data in our clinical trial protocols or scientific reports. So by leveraging the Ontology and AIP, Data42 has been able to combine tens of billions of rows of data from over 700 million patient lives from real world data as well as from our 3,000 clinical trials encompassing about a million patients. So this data is now instantly available and all within the secure and well-governed environment. So we have encoded our rich domain knowledge into the Ontology by building agents that can extract and connect data across multiple data domains and metadata captured in our documents. In this way, you can easily explore AIP generated links that connect a single compound, as you can see here in yellow, with our clinical trial data shown in red, biomarker data in green and preclinical data.

### [05:04-07:32] Democratizing data access with Chat RWE

[05:04] **Birgit Schoeberl:** So now let's take a first look at one example of how data explorers can easily query and visualize real world data from this massive enriched Ontology using one of our AIP and augmented [?] tools that is now in production and used across Novartis. It's called Chat RWE. Let's say you're a clinical scientist supporting a project team that is planning a new clinical trial in breast cancer maybe. So the first question is: can I enroll patients? Do I find the patients given certain inclusion and exclusion criteria? The answer is quite complex using real world data. You typically need to ask a data scientist because you probably don't know how to write SQL queries, and so it takes time and maybe you just move on. But now with Chat RWE, that democratizes the access to data with rapid decision making and allows us to run these cohort feasibility assessments really quickly. So in the Chat RWE tool, the immense complexity of the data traversal, the synonym retrieval and output generation is hidden behind a very intuitive user interface. You can see there's a chat and a set of curated visualizations that empower our scientists to understand whether a generated cohort is a good foundation for their research questions. So these visualizations are designed to provide the data explorer with the necessary context on the underlying data, such as for example the distribution of age, the comorbidities, clinical labs, lines of prior treatments, etc., for the patient population of interest. Yet for our data scientists that's really where their work starts, and having access to the multimodal data available on Data42, they can now do their work in a familiar pro-code environment such as Jupyter notebook to build, for example, new ML or AI models.

### [07:32-10:47] AI in dose prediction: Closing the Loop

[07:32] **Birgit Schoeberl:** So now let's take a look at the second example that is in production. We call it Closing the Loop. You will see why. It's an application that we use in all of our early discovery project teams where we are making hundreds or thousands of compounds to predict the anticipated human dose. So if you think about taking out risk, it's critical to understand and predict what might happen in human. And here we can now predict the anticipated human dose for all of our discovery molecules, learn and compare with our clinical data at scale, using this automated workflow and AI agents, as I will show you in a little bit. Our goal here was to enable one translational modeler to do something that actually they were not really able to do before. And if done for all projects at scale, basically it would take a much bigger team. So you can see that Closing the Loop is, yes, about gaining efficiencies, but it also will improve and improves our prediction quality and leads to novel insights. So predicting the right dose from animal experiments is a very complex kinetic modeling process with multiple options. So what we've done with Palantir's AIP agents is to automate the creation of all possible scenarios. This is what wasn't possible before, allowing the modeler to test the impact of different input data and scaling methods. If you do this manually, it just explodes and takes a lot of time. Valuable pieces of decision rationale and scientific context are captured back into the Ontology to create a true knowledge base that supports improved predictions downstream. So capitalizing on that, we've constructed AIP agents that combine the insights from historical clinical studies that have been integrated into the Data42 Ontology as well as organizational and industry best practices to provide recommendations on modeling decisions. So with every prediction and every scientific piece of context that we capture as lab nodes [?], this Ontology is enriched and will inform our future predictions. The AI agent not only works through the layers of the workflow but is also able to transparently justify its recommendations to the modeler while the Ontology allowing for a true human AI partnership. So at the end of this workflow, all modeling decisions, all generated charts and all data utilized from the Ontology are transformed into an electronic lab notebook entry with traceable sources and transparent artifacts to guarantee reproducibility.

### [10:47-12:00] Results and future impact

[10:47] **Birgit Schoeberl:** So in summary, I hope you can see that through this combination of agentic, automated and ad hoc decision making support with full decision traceability, we've been able to reduce the time one of our translational modelers usually spends on the human dose prediction per compound by approximately 90 98% [?], from one week down to two hours. Today, almost 100% of our small molecule projects use Closing the Loop to help us increase our consistency, reproducibility, and to derisk projects much earlier and thus increase our probability of success. So to summarize, if you comprehensive data [?], brilliant scientists, and truly intelligent tools, you can fundamentally change the process of drug discovery. So imagine being able to supercharge also your data scientists with best-in-class access to data, efficient tools, and increasingly autonomous and context-rich agents. Thank you. [Applause]

## Key facts
| Fact | Value | Time |
|---|---|---|
| Average time to develop a novel medicine | About 12 years | 00:39 |
| Average cost to develop a novel medicine | Three billion dollars | 00:39 |
| Odds ratio for a discovery stage molecule to reach regulatory approval | 1 in 10,000 | 00:39 |
| Start of Novartis work with Palantir | 2019 | 02:26 |
| Real world data covered | Over 700 million patient lives | 03:50 |
| Clinical trials covered | About 3,000 trials, about a million patients | 03:50 |
| Data volume combined | Tens of billions of rows | 03:50 |
| Time per compound for human dose prediction | From one week to two hours | 10:57 |
| Small molecule projects using Closing the Loop | Almost 100% | 10:57 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:00 | Noartis | Novartis | high | Company name; stated correctly elsewhere in the talk |
| 00:00 | Burgett Sherbold | Birgit Schoeberl | high | Speaker name given in the video description |
| 00:00 | Burg Shouba | Birgit Schoeberl | high | Speaker name given in the video description |
| 00:00 | data 42 | Data42 | high | Product and team name per description |
| 02:26 | Palunteer | Palantir | high | Company name misheard (also at 08:58) |
| 03:08 | biomarket | biomarker | high | Context: biomarker data in clinical data |
| 06:32 | coorbidities | comorbidities | high | Clinical term in list of patient characteristics |
| 05:52 | chat RW tool | Chat RWE tool | medium | Tool named Chat RWE at 05:12 |
| 05:12 | AIP and augmented | AIP and augmented [?] | low | Probably "AIP-augmented"; kept raw wording |
| 09:40 | lab nodes | lab nodes [?] | low | Possibly "lab notes"; kept raw wording |
| 10:57 | approximately 90 98% | approximately 90 98% [?] | low | Number unclear; one week to two hours is also stated |
| 11:37 | if you comprehensive data | if you comprehensive data [?] | low | Likely a missing word; not added |
