---
event: devcon-archive
index: 6
video_id: XX2hGUP9gds
title: "Lennar: Scaling from Pilot to Production with Foundry"
url: https://www.youtube.com/watch?v=XX2hGUP9gds
duration: 6:01
session_type: customer-talk
speakers:
  - name: Seth Amigo
    role: Director of Data Analytics, Lennar
products: [Foundry, AIP, Ontology, OSDK]
organizations: [Lennar, Palantir]
summary: Seth Amigo of Lennar describes one year of scaling development with Palantir Foundry through three applications built by Lennar's Technology Group. Material Forecasting lets users compare forecasts and override them, with changes written back to the Ontology. QAI is a React Native inspection app built on the OSDK that uses a GPT-4o call to pre-populate inspection forms from photos. The third is an agent framework, built by a recent college graduate, that turns natural language questions into Python which queries the Ontology through the OSDK.
keywords: [lennar, home builder, material forecasting, supply chain, osdk, ontology, react native, quality inspection, gpt-4o, embeddings, agent framework, natural language query, python, aip]
source: palantir/raw/talks/devcon-archive/devcon-archive-06-XX2hGUP9gds.md
corrections: 15
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Lennar: Scaling from Pilot to Production with Foundry

## TL;DR
- Lennar is one of the largest home builders in the US and is on pace to deliver 80,000 homes this year.
- Lennar partnered with Palantir a year ago and shared three apps built by Lennar's Technology Group.
- Material Forecasting uses Dev, Test and Prod accounts; users can toggle between forecasts and override them, with updates going directly back to the Ontology.
- QAI is a React Native app built on the OSDK; photos of defects trigger a GPT-4o call that pre-populates the inspection form, and an embedding is compared to job tasks to suggest the responsible trade partner.
- A recent college graduate with limited Lennar and Foundry knowledge built an agent framework in which natural language goes to GPT-4o, becomes Python, and queries the Ontology through the OSDK.
- Each agent is configured with chosen Ontology objects, personality prompts, actions and instructions on how the objects work together.

## Outline
1. [00:00-00:40] Introduction: Lennar and the Palantir partnership
2. [00:40-01:57] Three applications overview and Material Forecasting
   2.1 [00:40-01:20] Overview of the three applications and the security board
   2.2 [01:20-01:57] Forecast viewing and user overrides
3. [01:57-03:50] QAI: quality assurance and inspection app
   3.1 [01:57-02:35] React Native front end on the OSDK
   3.2 [02:35-03:50] Inspection reports, defect photos and GPT-4o automation
4. [03:50-05:45] Natural language agent framework on the Ontology
   4.1 [03:50-04:30] Motivation and agent framework
   4.2 [04:30-05:45] Agent configuration and chat with Python in the middle
5. [05:45-06:01] Closing

## Transcript

### [00:00-00:40] Introduction: Lennar and the Palantir partnership
[00:00] **Seth Amigo:** I'm Seth Amigo, director of data and analytics at Lennar. Lennar is one of the largest home builders in the US, and we're on pace to deliver 80,000 homes this year. That's a lot of construction, and you can imagine it creates a very complicated data environment, which can lead to a complicated development environment. So to scale our development, we partnered with Palantir a year ago, and I wanted to share that journey through three apps built by Lennar's Technology Group. The first app, Material Forecasting, was aimed at improving our supply chain predictability. Months later, with the release of AIP, we created our

### [00:40-01:57] Three applications overview and Material Forecasting
[00:40] **Seth Amigo:** First application using GenAI and the OSDK for an application, QAI. Lastly, our last application I'll share today was developed by one of our recent college grads, somebody with limited knowledge of Lennar and limited knowledge of Foundry, who was able to stand up an application to query the Ontology using natural language. So, the first application, Material Forecasting. We spent a lot of time going through our security board, so we developed a Dev, Test, and Prod account, and that allowed our users to continuously develop without users [?]. Users can navigate to the application and view our forecasts. They can see how they're performing, and behind the scenes data scientists can continually add new and better forecasts. So you can see here they're going to open up one of the forecasts, and they're able to toggle back and forth and choose which one works best for that material. Beyond that, we allow users with on-the-ground knowledge to override forecasts. So if a user knows a price is changing or a material is no longer available, they can go ahead and make those updates, and that goes directly back to the Ontology.

### [01:57-03:50] QAI: quality assurance and inspection app
[01:57] **Seth Amigo:** Our second application, QAI, was not only the first one to utilize Gen, but it was the first one in the field. Because we used the OSDK, we had a lot of flexibility with the front end, so this application allowed us to use React Native, which is a really cool, slick application, but behind the scenes it's still using the Ontology. So users are still able to read and write to the Ontology using forms. And here the data you're seeing relates to a specific home we're building, a plan, and you can see all the plan's inspection report inspection points. We can ensure that quality managers walk the home the way we want it walked, and so users can navigate through each inspection report, again reading from the Ontology, and mark them as approved, or if they find a defect they can mark it as needing attention. So if they find a defect and mark it as needing attention, they can go ahead and upload an image or they can take a photo. If they take a photo or upload an image, they can then directly point out on the screen where the defect is, to help somebody fix it later. The really cool part is when they submit this, behind the scenes we're making a GPT-4o call. So we're taking that image and generating natural language text, and we're pre-populating the form for them. This is our automation, so users are able to just take images and we're completely automating the inspection form for them. That natural language description can also be tied back to our Ontology, so we're taking an embedding and then comparing it to the job task that we have in our system, and bringing back the trade partner that we think is either responsible or can help fix that defect, again completely automating it. That's just one inspection point, but if you multiply that by an entire home, times 880,000 [?] homes a year, it's a lot of savings.

### [03:50-05:45] Natural language agent framework on the Ontology
[03:50] **Seth Amigo:** Okay, and our final application, built by one of our recent college grads. This was an agent framework. He found himself in meetings where he knew about the Ontology but didn't know how the data was used. Reports consume the same data, but it's displayed differently depending on the user navigating it. So he built agents on top of our framework, again using the OSDK, and it allows users to ask natural language questions. That natural language goes to GPT-4o, and we can turn it into Python, which then queries the OSDK. To store tribal knowledge, we're using multiple agents and embedding the instructions on how to interpret that data within each agent's prompt. So you can see when you're creating a new agent, you can not only choose which Ontology objects you want that user to be able to query, but you can give it personality prompts, so how do you want it to respond, any actions you want it to take, and then you can also give it instructions on how those Ontology objects work together, any specific rollups or math that might have to be handled later. So you can see here the chat window where they're asking natural language questions. You can ask something like, how many homes are for sale in Miami, and it's going to go ahead and make that response. What it's doing, again, is taking that natural language, converting it to Python, which you can see on the bottom right, and then querying the Ontology. Because Python's in the middle, we're actually able to do other things in between. So if we want to return, instead of text, a chart, we have access to all of the open-source libraries. We can return tables or whatever we need to do there.

### [05:45-06:01] Closing
[05:45] **Seth Amigo:** So that's it, that's our journey with Palantir over the year. We started really simple with Material Forecasting and just stood up our environments. We started to use the OSDK and generative AI, and now we're scaling through an agent framework with our Ontology.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Homes Lennar is on pace to deliver this year | 80,000 | 00:00 |
| Time since partnering with Palantir | One year | 00:00 |
| Applications presented | 3: Material Forecasting, QAI, natural language Ontology agent framework | 00:00 |
| Material Forecasting environments | Dev, Test and Prod accounts, after a security board process | 00:40 |
| QAI front end | React Native, built on the OSDK | 01:57 |
| Model used in QAI form automation | GPT-4o | 03:13 |
| Homes per year in savings multiplier (as stated) | 880,000 [?] | 03:50 |
| Agent framework builder | Recent college graduate with limited Lennar and Foundry knowledge | 03:50 |
| Agent framework flow | Natural language to GPT-4o to Python to OSDK query of the Ontology | 03:50 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 00:00 | lenar | Lennar | high | Company name; title and description confirm |
| 00:00 | palente here | Palantir | high | Company name |
| 00:00 | L Lars Technology Group | Lennar's Technology Group | high | Company name; description says Lennar's technology group |
| 00:00 | release of AI | release of AIP | medium | Palantir product release in context of GenAI apps |
| 00:40 | gen Ani gen Ai | GenAI | high | Recognition error |
| 00:40 | osdk | OSDK | high | Palantir product acronym |
| 00:40 | qai | QAI | medium | Name of the Quality Assurance and Inspection app per description |
| 00:40 | without users users | without users [?] | low | Garbled; raw wording kept, not guessed |
| 02:35 | anology | Ontology | high | Palantir term |
| 02:35 | Market is needing attention | mark it as needing attention | high | Recognition error, parallel to preceding sentence |
| 03:13 | GPT 40 | GPT-4o | high | Model name |
| 03:50 | 880,000 | 880,000 [?] | low | Inconsistent with 80,000 homes stated earlier; number kept as spoken, not guessed |
| 04:30 | OS DK | OSDK | high | Split across timestamp chunks |
| 05:07 | palen here | Palantir | high | Company name |
| 05:45 | anology | Ontology | high | Palantir term |
