---
event: aipcon10
index: 5
video_id: vnhcPBf9UoY
title: "Delivering AI to Every Farmer in America | USDA at AIPCon 10"
url: https://www.youtube.com/watch?v=vnhcPBf9UoY
duration: 15:55
session_type: customer-talk
speakers:
  - name: Sam Berry
    role: Chief Information Officer, U.S. Department of Agriculture
  - name: Unknown speaker 1
products: [Palantir, Ontology]
organizations: [U.S. Department of Agriculture, Palantir]
summary: USDA Chief Information Officer Sam Berry describes how USDA replaced hundreds of fragmented legacy systems with a single governed Palantir Ontology, called One Farmer, One File. He presents the Landmark platform, including the GEAR acreage-reporting tool and the Farmer Bridge Assistance Program, an $11 billion program that delivered over $4.4 billion to farmers in its first five days. He also covers Landmark Vision for extracting acreage data from images, the security model built into the Ontology, and the admin command center for national security. He closes with a call for technology providers to build lean, AI-enabled federal platforms.
keywords: [usda, agriculture, ontology, one farmer one file, landmark, acreage reporting, farmer bridge assistance program, landmark vision, auditability, human review, foreign land ownership, admin command center, federal modernization]
source: palantir/raw/talks/aipcon10/aipcon10-05-vnhcPBf9UoY.md
corrections: 4
transcript_source: asr
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Delivering AI to Every Farmer in America | USDA at AIPCon 10

## TL;DR
- USDA's prior modernization effort ran hundreds of millions of dollars over budget, and an audit reported to Congress said an estimated 15% of what was promised was delivered.
- USDA centralized its core data assets under a single Palantir Ontology, called One Farmer, One File at USDA.
- Landmark is the platform powering One Farmer, One File; GEAR is being deployed to county offices for acreage reporting.
- The Farmer Bridge Assistance Program was an $11 billion program that delivered over $4.4 billion to farmers in its first five days and broke USDA online signup records within 62 minutes of opening.
- State office review is intentionally kept as a human step, and every action against an application is logged and auditable.
- Landmark Vision lets farmers photograph reporting documents so that models extract crop type, plant date, irrigation status and fields within the Ontology.

## Outline
1. [00:00-01:35] The role of USDA
2. [01:35-03:13] Legacy system challenges
3. [03:13-04:49] Building a unified Ontology
4. [04:49-06:58] The Landmark platform and acreage reporting
5. [06:58-09:38] Farmer Bridge Assistance Program
6. [09:38-11:42] Next-generation tooling: Landmark Vision
7. [11:42-13:22] National security and trust
8. [13:22-15:55] Future of American innovation

## Transcript
### [00:00-01:35] The role of USDA

[00:00] **Unknown speaker 1:** Please welcome Chief Information Officer of the U.S. Department of Agriculture, Sam Berry.

[00:00] **Sam Berry:** Hi, I'm Sam Berry, Chief Information Officer at the most important civilian department in the federal government, the Department of Agriculture. Going all the way back to the creation of our country, the Founding Fathers were passionate about the criticality of agriculture in national sovereignty, security, and even morality. President George Washington famously said, it will not be doubted that with reference to either individual or national welfare, agriculture is of primary importance. To this day, agriculture remains a foundational element to our nation's success, both domestically and geopolitically. Look no further than the current conflict in the Middle East and its disruption to the fertilizer supply chain. Countries that are minimally self-sufficient are left in a state of emergency, while the United States is able to adapt and persevere. This self-sufficiency is not by accident, and it requires our constant attention to defend and protect as a national security asset. In that effort, it is important for us to realize that our most consequential battlefield is invisible. It resides in the networks, machinery, and data that power the core infrastructure of our nation, including the agriculture industry. Prior to this administration, the technology behind USDA's most important systems was

### [01:35-03:13] Legacy system challenges

[01:35] **Sam Berry:** stuck in a different era. Hundreds of fragmented legacy systems, none of them designed to talk to each other. Here's how that translates to our farmer-facing systems. What you are looking at is an architecture that costs nearly a billion taxpayer dollars a year to support. Thousands of contractors, hundreds of systems, and a cybersecurity challenge, to put it mildly. An environment like this makes it impossible to deliver a positive experience to our citizens. Fragments of farmer and farm records are duplicated and distributed across dozens of systems with little to no communication. USDA previously attempted to transform this, and it resulted in a 10-year modernization project that ran hundreds of millions of dollars over budget. One audit reported to Congress that an estimated 15% of what was promised actually got delivered. The people inside USDA will tell you that that number is actually much closer to 5%. So hundreds of millions of dollars across multiple administrations and essentially zero progress. That is the estate that our current administration inherited. Thankfully, we have a team with private sector experience who is willing to focus purely on outcomes to rebuild our systems with speed and precision using modern state-of-the-art technology. We started at the foundation because all of our problems were rooted in the fact that data was everywhere.

### [03:13-04:49] Building a unified Ontology

[03:13] **Sam Berry:** This wasn't just a case of building pipelines. We had to start at the meta level and define the semantics for our department. For example, what are the different attributes, documents, and historical information that define a farmer? What are the congressionally required details and programs? Then the same exercise for a farm, and then the same exercise for a payment. These are all actually much more complex than you would expect. We realized that we were faced with an impossible task. The only way we could deliver on our mandate to reduce costs and improve security would be to take an entirely new approach. That is what led us to Palantir. At Palantir, we centralized USDA's core data assets under a single unified model of reality. One record, one source of truth for each farmer. That is Palantir's Ontology. At the USDA, we call it One Farmer, One File. It is the difference between data that sits in systems and context that actually understands the mission it serves. This of course was key to delivering the latest technology. Everyone wants to implement AI and deliver stronger, more powerful solutions. We know that pointing an LLM at hundreds of disconnected, ungoverned databases gets you a system that hallucinates, is insecure, and is unauditable. For something as consequential as our nation's agricultural data that is not just useless, it's dangerous.

### [04:49-06:58] The Landmark platform and acreage reporting

[04:49] **Sam Berry:** The Ontology has been the key to delivering AI-enabled technology to every farmer in the country. The LLMs will now be able to wield this governed model of reality, real farmers, real acreage, real programs with permissions and lineage built in. On that foundation, we built Landmark. Landmark is the platform powering One Farmer, One File. It cuts through the red tape farmers face when they need something from USDA. It gives them and our staff digital first tools they can use from home, reducing time to complete tasks such as acreage reporting and payment certification, improving our overall ability to support the farmer without complicating the process. Here's the principle behind it. We're bringing this technology directly to the Americans who grow this country's food, people who would otherwise have little or no access to such tools. For a farmer, every hour of daylight matters. They shouldn't have to leave their land to receive critical services. Acreage reporting was a natural first area of focus as it is something that nearly every farmer interfaces with. It is also the foundational data component to our larger national picture. This enables us to better understand our agricultural position so that we can respond to adverse events, provide intelligent recommendations to farmers on what crops will yield most successfully, and develop tooling which will detect foreign ownership of our farmlands. All of this while delivering a much better experience to farmers and saving them hours or days of time. We are currently deploying GEAR, the tool that you see behind me, to county offices across the country to support USDA staff in reporting acreage in partnership with farmers. This streamlines the process, allowing users to subdivide land and report and certify acreage in one spot. For the first time ever, farmers will soon be able to report their own acreage independently

### [06:58-09:38] Farmer Bridge Assistance Program

[06:58] **Sam Berry:** or work with county staff to do it on their behalf. So we started with the operational side of agriculture, meeting farmers where they needed us today, but concurrently we were able to quickly build on that same Ontology to deliver major new initiatives like the Farmer Bridge Assistance Program. For the first time ever, farmers could certify their information from the comfort of their home with a single click. One farmer told us that he submitted his application on his phone while boarding an airplane. This was the fastest deployment of capital to farmers in the history of this country. It was an $11 billion program that provided payments to row crop producers to stay solvent during market volatility. The program offered immediate cash flow relief to secure operations for the planting season while long-term market-driven policy improvements are implemented. Within 62 minutes of opening, the program broke all prior USDA records for online farmer signups. Farmers were able to enroll without visiting a county office. It delivered over $4.4 billion directly to farmers in the program's first five days. This wasn't a case of just building a new front-end portal for farmers to apply. Instead, this utilized all of the connectivity of the Ontology, enabling us to orchestrate the delivery of this program across multiple stages, their respective teams and processes. Here we see one of those applications moving through the whole process. This year [?] enabled us to connect these stages end-to-end with human operators and technology working in parallel to ensure critical reviews were completed efficiently and accurately. Some steps are fully automated, the repetitive mechanical work that used to take days. Others, like state office review, are intentionally done by a person. The human review isn't a bottleneck we failed to remove. It's a checkpoint that we chose to keep. When you're deciding whether a farmer gets paid, someone is accountable for that decision, and every one of those decisions is logged and auditable. The platform allows us to control automation and apply it where it is needed. The result? Applications don't sit waiting. Actions, reviews, and updates are timely, and our farmers get what they need faster than ever before. Then, of course, this has to scale. Thousands of farmers flowing through the process, all orchestrated on Landmark.

### [09:38-11:42] Next-generation tooling: Landmark Vision

[09:38] **Sam Berry:** Auditability is critical here. Every action taken against an application is logged and can be audited if needed. We're running this process with better visibility and accuracy than ever before without having to compromise on speed. So you've seen how we were able to rapidly solve long-standing challenges for our department and deliver transformational programs to every farmer in the country. Now I want to talk about what's next and how solving these challenges unlocks USDA to start thinking about delivering truly next-generation tooling to every American farmer. Jumping back to acreage reporting, Landmark is already reducing the time it takes for county offices to report acreage and support our most critical programs. Now we're looking at how we can make this even more seamless with AI. Landmark Vision represents the next era where farmers simply capture an image of their reporting documents and Vision models extract all the details from the report. The crop type, plant date, irrigation status, and fields can all be captured using models making it easier for farmers and staff to input information. Critically, this is built within our existing Ontology context. This ensures the models are deployed with the appropriate guardrails and evaluations to ensure incorrect or infeasible information isn't captured. That connected Ontology means that as soon as the details are extracted, all downstream actions and workflows are automatically kicked off, minimizing the need for the farmer to do any manual data entry. Workflows like this are positioning USDA for the future and this is only the start. Let's take a step back and think about the system as a whole. A platform like this only works if the people it serves trust it. How farmers' data is used and protected is of paramount importance to us

### [11:42-13:22] National security and trust

[11:42] **Sam Berry:** and it is a significant part of why we're working with Palantir. Building everything on a single governed model means security isn't a wall we put around hundreds of fragmented systems. Instead, it's built into every aspect of the Ontology. The same permission model that keeps our AI workflows evaluated and accurate is what protects the farmer. Every workflow, every integration, and every piece of farmer data is more secure than it has ever been and every action can be traced. That same approach extends to a much larger national security mandate. The same Ontology powers what we call the admin command center. Centralized visibility across the department to recognize risk before it reaches the food supply. Take foreign investment in American farmland. Tracking who owns and who is buying U.S. agricultural land used to be a slow manual process. We're digitizing it and giving USDA clear visibility into land ownership so risk is identified quickly and proactively. Here we get a full view of the U.S. agricultural landscape while also having visibility into threats and scenarios that could harm farmers and their ability to provide food. For example, being able to produce comprehensive reporting on the impact of a potential drought. These signals equip USDA with the data we need to ensure our food supply remains resilient in every scenario. You see what is possible with this incredible technology. The pace that we can move when efficiency and outcomes are the focus.

### [13:22-15:55] Future of American innovation

[13:22] **Sam Berry:** How operations can be transformed and how the entire posture of our nation can shift through AI and proper data orchestration. But this is only the start. We still have a lot of work to do inside of USDA and beyond. Zooming out to the state of our republic, we have an imbalance in what we are capable of doing and what we are actually doing. In many ways, decadence and abundance have led to excessive corruption and waste. We have 40 plus million Americans dependent on state sponsored food programs. Large corporations poisoning our food supply in favor of profits. Politicians pushing our country towards global dependence while allowing foreign adversaries to buy up our land. Intellectualism and technology distracting our society and removing us from what it truly means to be human. To be one with the land and be one with how we nourish our families, communities and nation. We have work to do. We need builders and innovators to activate and become excited about partnering with the government and serving our country. We need technology companies to operate as if every decision is life or death, leading to motivated, vibrant, hardworking cultures that develop products like what you see coming out of Palantir. Federal technology providers and their affiliates, their integrators and their contractors must stop treating the government as a permanent opportunity for cost overrun modernization efforts that too often lead to nowhere. Instead, pursue federal business with foundationally AI enabled platforms, with lean engineering teams, with rapid and aggressive deployment timelines. Learn from Palantir and our country will be stronger, more secure and more capable because of it. As an American, right now is the greatest time to be alive. We have the unique opportunity of being on the cusp of a golden age. All that we have to do is make it happen. We are on the frontier of AI. We have a president and a cabinet in a general rising political class that is relentlessly pursuing American dominance and independence. We have a younger generation that is hungry, innovative and ready to build like we've never built before. Data fusion and AI make every single person more capable. USDA is equipping farmers with the advanced technology they deserve, improving the resiliency of their operations while keeping our great nation secure. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Annual cost of the legacy farmer-facing architecture | Nearly a billion taxpayer dollars a year | 01:35 |
| Previous modernization project | 10 years, hundreds of millions of dollars over budget | 02:09 |
| Share of promised work delivered (audit to Congress) | Estimated 15%; USDA staff say closer to 5% | 02:09 |
| Farmer Bridge Assistance Program size | $11 billion | 07:30 |
| Record signups | Within 62 minutes of opening | 07:30 |
| Capital delivered in first five days | Over $4.4 billion | 08:02 |
| Americans dependent on state-sponsored food programs | 40 plus million | 13:22 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 03:45 | ontology (all instances) | Ontology | high | Palantir canonical term, capitalized throughout |
| 03:45 | one farmer, one file | One Farmer, One File | high | Initiative name per video description |
| 06:58 | farmer bridge assistance program | Farmer Bridge Assistance Program | high | Program name per video description |
| 08:34 | This year enabled us | This year [?] enabled us | low | Likely misheard word (possibly "Ontology"); raw wording kept |
