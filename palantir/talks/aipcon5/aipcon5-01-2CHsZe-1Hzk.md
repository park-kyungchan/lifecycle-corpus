---
event: aipcon5
index: 1
video_id: 2CHsZe-1Hzk
title: "Overcoming Challenges Amidst COVID-19 Supply Chain Disruptions | TrinityRail at AIPCon 5"
url: https://www.youtube.com/watch?v=2CHsZe-1Hzk
duration: 11:58
session_type: customer-talk
speakers:
  - name: Michael Shin
  - name: Stephen Ecker
products: [Foundry, AIP, Ontology, Workflow Builder]
organizations: [Trinity Rail Industries, Palantir]
summary: Michael Shin and Stephen Ecker of Trinity Rail Industries describe three generations of use cases built on one Foundry ontology. A steel substitution algorithm reduced steel purchases while steel prices rose, an AI-powered bill of materials application used AIP for part and package substitution, and an advanced shipping notice agent contacts suppliers by email. They state a 67% low point in on-time delivery, about 200 tables feeding one BOM, two and a half developers over about nine months, and a $30 million bottom-line impact on the inventory side.
keywords: [trinity rail, foundry, aip, ontology, steel substitution, bill of materials, bom, part substitution, advanced shipping notice, supplier, aip agent, supply chain, inventory, workflow builder, data lineage]
source: palantir/raw/talks/aipcon5/aipcon5-01-2CHsZe-1Hzk.md
corrections: 18
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Overcoming Challenges Amidst COVID-19 Supply Chain Disruptions | TrinityRail at AIPCon 5

## TL;DR
- Trinity Rail doubled revenue over two years from $1.5 billion to $3 billion, and its on-time delivery fell to a low of 67% under supply chain constraints.
- A Foundry steel substitution algorithm used excess steel inventory at lower prices instead of buying at higher prices when steel pricing rose two to three times within months.
- An AI-powered product lifecycle management application uses AIP and Gen AI to suggest part and package substitutions in the bill of materials; about 200 tables feed a single BOM in the ontology.
- The application was built by two and a half developers in about nine months, without significant front-end development.
- An advanced shipping notice workflow uses an AIP agent to email suppliers, review replies and escalate late shipments to management; the inventory workflow took three months with $30 million impact in bottom line.

## Outline
1. [00:05-01:21] Introduction to Trinity Rail
2. [01:21-03:42] Steel supply chain solution
3. [03:42-08:41] AI-powered design tool
   3.1 [03:42-04:36] Customization complexity and the BOM problem
   3.2 [04:36-05:59] Application walkthrough: starting BOM and part substitution
   3.3 [05:59-07:13] Package substitution, Workflow Builder and the unified ontology
   3.4 [07:13-08:41] Developer experience, data lineage and build effort
4. [08:41-10:24] Advanced shipping notification
5. [10:24-11:58] Closing remarks

## Transcript

### [00:05-01:21] Introduction to Trinity Rail

[00:05] **Michael Shin:** Well, good morning everyone. Good morning, Palantir, distinguished guests. Once again, my name is Mike Shin, and I'm Stephen Ecker's co-pilot. We're absolutely honored to follow Dr. Karp. Pretty tough act to follow, but we'll do our best. We're here to share with you a special journey. It's a real cool story about an ontology and how this one DNA strand evolved into three generations of use cases that made a financial difference for Trinity Rail Industries. Trinity Rail, we've been trading on the New York Stock Exchange for the past 50 years. We design, develop, manufacture rail cars, we lease rail cars, we do aftermarket repair, maintenance, parts and components, lease rail cars, so we're in the train business. And I forgot the clicker, bear with me. So with that, the setup is this: over the past two years we have doubled revenue from $1.5 billion to $3 billion last year. And during this period of rapid growth, we faced the most turbulent, most daunting, most challenging supply chain constraint our generation has ever seen.

### [01:21-03:42] Steel supply chain solution

[01:21] **Michael Shin:** With that, we faced a crisis: how do you deliver cars with all those supply constraints? At our lowest point, we hit 67% on-time delivery. So we were under pressure, cover it, it was my fault, our fault, we were the fall guy, we were in the hot seat. We overcame that, obviously, because we delivered on the revenue. The way you do that is, when you're 70% on time, because we're a steel business, we buy steel, we convert steel, we ship steel in rail cars. Rather than ordering a ton of steel, maybe you should order 1.3 tons. Now, at the time we faced that $2.5 billion do [?] backlog, so we had confidence that we'll need that steel, but not everything matches up. And what happens is we had inventory challenges and our excess inventory swelled. We had a problem, a big problem. When you have a big issue, why not partner with the world's best problem solver? In came Palantir here, and with Stephen and my team we worked in collaboration and developed a steel substitution algorithm so that we can utilize that excess inventory and buy less. The beauty of that equation: when you're in a hyperinflationary time where steel pricing goes up two to three times within months, what we're doing is utilizing that excess steel inventory on hand at the lower price and avoiding buying steel at the higher price. And that spread contributed to Trinity delivering stellar operating margins in Q1 and Q2, and it shows in our stock price. Right out of the gate, the team knocked it out of the park. But we're not done, we've got plenty of problems ahead of us. Now we're on the Gen 2, and my partner Steve Ecker will share with us how we collectively collaborated to solve the design challenge.

### [03:42-08:41] AI-powered design tool

[03:42] **Stephen Ecker:** Yeah. So, recognizing the success of the supply chain steel project, we started to ramp up our internal development of Foundry. Now, rail cars have a surprising amount of customization, and we pride ourselves on being a built-to-order business. But when you have all this customization, it presents complexity in our production processes. Now, this is a challenge because there are multiple teams involved and a lot of factors to consider, like regulatory, commercial and material availability, when you're constructing a bill of materials. And over time this leads to data silos. Now, operations was pushing for transformation, and we recognized Foundry as that tool to help accelerate it. So we were able to expand that initial POC of the steel supply chain ontology into what we eventually came to realize was an AI-powered product lifecycle management application. Now, this application was custom tailored for rail car manufacturing and helps us unify our materials.

[04:36] **Stephen Ecker:** So I'm going to walk you through a little bit of the application and the evolution of the functionality. We start with the customer inquiry from our CRM, and then we created a model that scores the customer requirements against prior BOMs to give us the best starting BOM as a template to work off of. Now that I've selected the most suitable starting point, I can make changes and traverse the BOM, navigating, updating, editing. Here I removed a rod right out of the bill of materials. Seems simple. Next step though, we leverage AIP to enhance our part substitution algorithm using Gen AI. This helps us identify other part substitutions that we may not have considered from our historical BOMs. Here we found a lock nut that's 20% cheaper. I initiate the substitution, I can then customize the inputs, and in this case I'm choosing a machine learning model that helps predict the price for stale and outdated cost sets. I apply the substitution, ultimately editing the BOM. And this may seem trivial, but there's a lot of lock nuts on a rail car.

[05:59] **Stephen Ecker:** And then we took it a little further, where we could substitute full packages of materials. For instance, I select an air brake package made up of multiple pieces of componentry. Again, I use Gen AI, identifying suitable replacements, and I found a package that's slightly less expensive. And as I make these substitutions, I get a running total of the changes in the dollar impact. And then I have a fully functioning workflow where I could push to SMEs like engineering for review and approval before I push it into production. Now, this might seem like a simple app, but when you open up the application in Workflow Builder, it reveals the underlying complexity. The historical BOM is made up, comes from multiple sources, and has complex relationships. We took all these systems, unified them into a single ontology. In the end there were about 200 tables feeding a single BOM. Finally, we had to encode all the analytics and models to help drive decision making for the end users. When building with Foundry and AIP, this is all in one place, helping us to iterate faster. It's our AI in the back end, as you see the AI working, it's fully integrated. Without this, we would generally require complex integrations and orchestrations with the operational application. With AIP, it comes out of the box.

[07:13] **Stephen Ecker:** Another thing our developers really loved was how easy it is to navigate and edit the functionality of the application. You can quickly spin up objects and they're easily defined. Essentially, you're navigating or traversing the ontology and enhancing and updating your application. And last, I go back to the underlying data lineage. For us, we use this a lot as that control tower, helping us spot issues in our transform pipelines, assess data quality and access, and as our BOM structure is complex, this was used a lot. So, to reiterate, for us this fully integrated system helps us build better, faster with Foundry and AIP. We can do everything without significant need for front-end development. And then the ontology that we established works as a foundation for other applications in our steel supply chain or supply chain of manufacturing function. Now, for Trinity this would have historically been a large project, a big endeavor. We were able to do it, with somewhat of a learning curve, with two and a half developers in about nine months. With that, I'll hand it back over to Mike.

### [08:41-10:24] Advanced shipping notification

[08:41] **Michael Shin:** All right, thank you, Steph. I'll tell you where we take it from there. So where are we going? Third generation of this one ontology: solved inventory, solved design, we need to solve supply chain. The problem we had was the suppliers were not confirming that they're going to ship on time. At the height of our supply chain woes, Stephen's team frantically running around chasing down our suppliers: are you going to ship on time, or are you going to ship on time? We find out they ship too late. The buyers are not doing their job. Their job is to order the material at most optimal cost, get that inventory down, as opposed to spinning our wheels chasing down suppliers. We got another problem, so in comes Palantir, working with our team again with rapid execution, developed an ASN, Advanced Shipping Notice, best that I've ever seen. I've been doing this gig for 30 years, and the speed of their execution is phenomenal. On the inventory side, three months to get to a functional workflow with $30 million impact in bottom line. With the ASN, how it works is Foundry will send an AIP agent, like, call it a chat agent, via an email. The supplier will respond to that inquiry. Gen AI will filter, review the email, and then confirm it on track. If not, it will elevate it to management. And with that visibility and transparency, we get attention, and they give us what we need on time. Sometimes suppliers don't want to tell us they're going to be late, because of what Jack Nicholson said a long time ago: you can't handle the truth. Yes, yes we can. If you tell us, we can adjust our production and cope with it. But ASN was again another solution to the problem.

### [10:24-11:58] Closing remarks

[10:24] **Michael Shin:** And with that, I'd like to close on this note. Once again, thank you very much for your engagement. A year ago I had this aha moment when I met with arz and Laya [?], and I'm going, here's a company that's world's best at finding bad guys all over the world, in remote places we never heard of, dangerous places. Well, in our balance sheet and in our operations, all of you business people, there's bad guys in there. Foundry, go help seek, find the bad guy and neutralize the bad guy. So this is just the beginning. I always say, from this one ontology, from the root to the fruit, we've got a long ways to go. And I'm here not to tout ourselves but to motivate everyone here in concert: let's embrace this technology, embrace this company, and give us a tremendous momentum where it becomes a ubiquitous, obvious solution. With that: more speed, with scale, more affordable. Thank you very much for your time. Look forward to socializing with you afterwards. [Applause]

## Key facts
| Fact | Value | Time |
|---|---|---|
| Time trading on the New York Stock Exchange | Past 50 years | 00:05 |
| Revenue growth over two years | $1.5 billion to $3 billion last year | 00:41 |
| Lowest on-time delivery point | 67% | 01:21 |
| Backlog at the time | $2.5 billion (word before "backlog" unclear) | 02:00 |
| Steel price movement in hyperinflationary period | Up two to three times within months | 02:42 |
| Cheaper lock nut found by substitution | 20% cheaper | 05:15 |
| Tables feeding a single BOM | About 200 | 06:35 |
| Application build effort | Two and a half developers, about nine months | 07:50 |
| Inventory workflow timeline and impact | Three months to a functional workflow, $30 million impact in bottom line | 09:06 |
| ASN flow | AIP agent emails supplier, Gen AI reviews reply, escalates to management if not on track | 09:46 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:05 | paler | Palantir | high | Company name; "good morning Palantir, distinguished guests" |
| 00:05 | Mike Shen | Mike Shin | high | Metadata description gives Michael Shin |
| 00:05 | Stephen eckard's | Stephen Ecker's | high | Metadata description and later "Steve Ecker" |
| 00:05 | antology | ontology | high | Palantir term; same sentence about DNA strand evolving into use cases |
| 02:00 | do backlog | do [?] backlog | low | Word unclear (possibly "dollar" or "order"); kept raw |
| 02:00 | Inc came palent here | in came Palantir here | medium | Context: partner with the world's best problem solver, then Palantir collaborated |
| 04:00 | build of material | bill of materials | high | BOM term used throughout |
| 04:00 | onp ology | ontology | medium | Context: expanding the steel supply chain POC into an application on the ontology |
| 04:36, 05:15, 06:35, 07:50 | bomb / bombs | BOM / BOMs | high | Bill of materials, per context |
| 05:15, 05:59, 09:46 | gen | Gen AI | medium | Generative AI, per context of AIP substitution and email review |
| 05:15 | lock knots / rad car | lock nuts / rail car | high | Rail car parts context |
| 05:59 | air bra package | air brake package | high | Rail car component |
| 08:30 | standing his team | Stephen's team | high | Speaker refers to Stephen Ecker |
| 08:30 | gift for 30 years | gig for 30 years | high | Idiom |
| 09:46 | founder will send an AIP agent | Foundry will send an AIP agent | high | Product name |
| 09:06 | incomes penter | in comes Palantir | high | Company name |
| 10:24 | arz and Laya | arz and Laya [?] | low | Names unclear; kept raw |
| 10:24 | motive everyone | motivate everyone | medium | Verb implied by context |
