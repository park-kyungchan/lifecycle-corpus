---
event: devcon-archive
index: 3
video_id: FWQbRZ_2eP0
title: "7Bridges: Revolutionizing Logistics: AIP for fully Automated Invoice Auditing"
url: https://www.youtube.com/watch?v=FWQbRZ_2eP0
duration: 7:44
session_type: customer-talk
speakers:
  - name: Matei Beremski
    role: Co-founder and CTO, 7Bridges
products: [AIP, Foundry, Ontology, AIP Logic, Automate, OSDK]
organizations: [7Bridges, Gmail]
summary: Matei Beremski, co-founder and CTO of 7Bridges, a UK logistics startup of about 55 people, explains how the company uses AIP to automate freight invoice auditing. He describes a three-step build: extraction of shipments and invoices from Gmail, a human-in-the-loop rate card transformer, and an LLM-based audit that creates disputes. He demos the shipment inbox, rate card variants, the Logic function and debugger, an Automate stream into the 7Bridges platform, and the OSDK.
keywords: [invoice auditing, freight, logistics, supply chain, rate card, shipment extraction, llm, logic function, ontology, automate, osdk, webhooks, human-in-the-loop]
source: palantir/raw/talks/devcon-archive/devcon-archive-03-FWQbRZ_2eP0.md
corrections: 18
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# 7Bridges: Revolutionizing Logistics: AIP for fully Automated Invoice Auditing

## TL;DR
- 7Bridges is a UK startup of about 55 people that pays freight bills by receiving, verifying and paying carrier invoices.
- The company chose AIP for speed to market, ease of use and flexibility to pivot.
- Freight audit matches three inputs: the invoices, the shipping documents and the provider contract, then disputes discrepancies with the carrier.
- The AIP build has three steps: shipment and invoice extraction from Gmail, a human-in-the-loop rate card transformer, and an LLM audit that creates disputes and alerts.
- Disputes are pushed into the 7Bridges application through an Automate-triggered stream, and data can also be pulled through the OSDK and REST APIs.
- Things were built and put into production in weeks with a smaller team than previous builds that took months.

## Outline
1. [00:00-01:16] Introduction, why AIP and how freight audit works
2. [01:16-02:32] What was built in AIP: the three steps
3. [02:32-03:50] Demo: shipment inbox and the rate card transformer
4. [03:50-05:08] The invoice audit Logic function
5. [05:08-06:26] Delivering results: webhooks, OSDK and the Automate stream
6. [06:26-07:44] The 7Bridges platform, the OSDK and closing

## Transcript
### [00:00-01:16] Introduction, why AIP and how freight audit works

[00:00] **Matei Beremski:** Hi, I'm Matei, the co-founder and CTO at 7Bridges. Today I'm going to be talking to you about AI and supply chain and logistics. We are a startup based in the UK, a small company of about 55 people, and we are doing the exciting process of paying freight bills: receiving invoices, verifying them, paying them. This is a huge market, very, very messy today, and a very manual process involving lots of people, so definitely a good candidate for automation. So why do we use AIP? For us it's three things: speed to market, ease of use, and flexibility to pivot. As a startup, we need to be able to pivot to our users' needs really, really quickly, and that's exactly what we get from AIP. We've actually been building things and getting them to production in weeks with a smaller team than it's taken us to do in months with our current team. The first thing I wanted to take you through after this is how freight audit works. There are three core inputs to this: the invoices themselves, the shipping documents, and the contract with the provider. Effectively you match these three, and then you find out any discrepancies and you dispute them. So you send a message, an email or via API, to the carrier to say this is a problem. These three data sets all come from very different systems, with very, very different terminologies, and I'll show you some of that a bit later on.

### [01:16-02:32] What was built in AIP: the three steps

[01:16] **Matei Beremski:** So what have we actually built in AIP? We've got here three steps. The first is the shipment and invoice extraction. We've built a connector to Gmail, we pull out all the threads and all the attached documents, we classify those with LLMs, and we extract structured data using Logic functions. That then creates our shipment and invoice Ontology for those pieces. Then it's the rate card and the contract. We built a human-in-the-loop workflow, a Builder workflow system, to effectively take the semantic meaning out of the rate card and put it into a structured format that an LLM can understand. On its own it's a bit too complex at this point, so we have to have that step. And finally, coming together in step three is the audit itself. This is where we take those two pieces of data and ask the LLM to see where the discrepancies exist, create disputes and alerts where those discrepancies are, and then, using an Automate function, push that through a Kafka stream [?] into our application. So let me show you a real-life example of this. Right, so here we've got the shipment inbox. We've got threads, the emails, on the left-hand side, we

### [02:32-03:50] Demo: shipment inbox and the rate card transformer

[02:32] **Matei Beremski:** have the documents in the middle, and then you can see a preview of the documents and all the classifications of those documents here. You can see the complexity of that here, and it's very messy and very different from provider to provider. On the right-hand side you've got a structured set of data of the shipment, all the details that are important for auditing, and at the same time you've also got the invoice, so all the different charges are in here, all the different totals, and you can see the totals for the shipment. What we're going to do now is look at the rate card for this shipment, and actually before that I'm going to show you just a couple of different variants so you can see the complexity here. This is a rate card for an ocean freight shipment, and you can see quite a messy spreadsheet, lots of different terminology here, quite a lot of numbers. And then this is exactly the same type of rate card for a similar type of shipment, and you can see it's completely different: different language, different structure, different logic application. So what we built is a kind of ten-step process. We've got here somewhere where the user can load the relevant sheets in from the rate card into this application. Then we pass those through an LLM, which then asks questions where there are any discrepancies, and here we've got a discrepancy and the user just said this charge is not relevant, you can ignore it. And then finally we have the kind of structured, standardized set of data. This effectively generates an applicability formula and a cost formula, so these algebraic formulas will then give us some idea of if a charge should be applied and what the cost should be.

### [03:50-05:08] The invoice audit Logic function

[03:50] **Matei Beremski:** You can see this formula is what we're going to be passing into a Logic function next. So finally, bringing it together, this is a Logic function, and what we're doing here is bringing in elements from the Ontology. The invoice comes in, we've got the shipment and any related rate cards, and we're bringing in and matching those semantically, because the charge names are not the same. Then finally there's a set of LLMs to make a number of checks on the charges themselves. You can see we're passing Ontology objects to the input data, and we're dictating a specific structure of the output that we need so that downstream systems can understand it. Then what we're going to do is use the debugger on the right-hand side. This lets us take an invoice and pass it through that chain. You can see here we're using the calculator tool built into Foundry, so this takes the formula in the rate card and pulls in the relevant variables, all done through language models. And then at the end we spit out a well-formed email message to the carrier, which you'll see in a minute, to say, okay, was there anything wrong with the shipment? And actually when we get down to it, you'll see there were two charges that were discrepancies, so this is 1 137 [?]. And this email is now ready to go.

### [05:08-06:26] Delivering results: webhooks, OSDK and the Automate stream

[05:08] **Matei Beremski:** So now we have the output, we want to send this to our system for processing. We have two ways of doing that: either we can push it to our system using webhooks, which is what I'll demo to you in a second, or we can use the OSDK and pull the data directly through the REST APIs. I'll show you a little bit about both of those methods, but just to demo the stream here, we have an Automate set so that every time an invoice object is created, we will push a set of data into our stream. We define here the payload, so this is an Ontology object with some linked objects, with six or seven different fields. And then once we have that, you can see here the topic that's receiving this data, and we've got the various different instances of this. You'll see down here that we've got the dispute coming in, the email message that you just saw, the tracking code, and then the dispute amount. Finally,

### [06:26-07:44] The 7Bridges platform, the OSDK and closing

[06:26] **Matei Beremski:** it will appear in our system. So this is the 7Bridges platform, and in here you see the audit section and you can see where we are, disputes. At the top of the list you can see the dispute that was created by Palantir, the 1 137 [?], that's been pushed into our system. It's now visible, and when we click into it we'll see the message itself, and now that's ready to go to the carrier. The carrier will receive this, they'll respond, and that'll be that. Finally, just a quick note on the OSDK. We've got here the OSDK, which allows us to query the data by API. This documentation is also generated, and you can access any of your objects this way. It's very simple, very easy to use, and what we've got here is just an example of us doing that. We're just calling the URL, sending our secret in, and then telling it what the message is that we want to send to the carrier, and this is done automatically without actually having to touch our system at all. So that's it. For us, these are the main reasons that we're using AIP. I hope it's been interesting and that you're inspired to use it for your own use cases. Thanks.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Company size | About 55 people | 00:00 |
| Company location | UK | 00:00 |
| Reasons for choosing AIP | Speed to market, ease of use, flexibility to pivot | 00:00 |
| Time to production | Weeks, with a smaller team, versus months previously | 00:39 |
| Core audit inputs | Invoices, shipping documents, provider contract | 00:39 |
| Build steps | Three: extraction, rate card transformer, audit | 01:16 |
| Rate card transformer | Ten-step process producing an applicability formula and a cost formula | 03:11 |
| Discrepancies in demo | Two charges, amount stated as 1 137 [?] | 05:08 |
| Delivery methods | Webhooks, or OSDK via REST APIs | 05:08 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:00 | hion I'm matate the co-founder in CTO at s Bridges | Hi, I'm Matei, the co-founder and CTO at 7Bridges | medium | Name and company recovered from the description (Matei Beremski, 7Bridges); the first word is garbled |
| 00:00 | Freight AIT | freight audit | medium | Title and description refer to invoice/freight auditing |
| 01:16 | connect to Gmail | connector to Gmail | medium | Context: the pipeline pulls threads and documents from Gmail |
| 01:16 | logic functions | Logic functions | medium | AIP Logic functions; casing as canonical product name |
| 01:16 | ontology | Ontology | high | Canonical product name |
| 01:16 | LM / llms | LLM / LLMs | high | Acronym for large language model |
| 01:16 | humanin the loop | human-in-the-loop | high | Words run together |
| 01:53 | using an automation function | using an Automate function | low | Canonical name is Automate; the speaker may have said a generic automation, so wording adjusted only in casing/product sense |
| 01:53 | CFA stream | Kafka stream [?] | low | Likely Kafka (streaming topic described later) but not certain; flagged |
| 03:11 | ray card | rate card | high | Rate card used throughout |
| 05:08 | this is1 137 | 1 137 [?] | low | Currency and amount unclear; raw figure kept and flagged |
| 05:08 | osdk | OSDK | high | Canonical product name |
| 05:08 | web hooks | webhooks | high | Single word |
| 05:47 | an anology object | an Ontology object | high | Anology is a misrecognition of Ontology |
| 05:47 | automation set | Automate set | low | Likely the Automate product; kept the meaning |
| 06:26 | Seven Bridges platform | 7Bridges platform | high | Company name given in the title |
| 06:26 | paler | Palantir | high | Product/company misrecognition |
| 06:26 | the car will receive this | the carrier will receive this | medium | Context: the carrier receives the dispute message |
