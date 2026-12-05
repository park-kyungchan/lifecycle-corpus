---
event: aipcon11
index: 13
video_id: m8v0lu2Ygyk
title: "Delivering the Power Infrastructure for AI | Eaton at AIPCon 11"
url: https://www.youtube.com/watch?v=m8v0lu2Ygyk
duration: 6:53
session_type: customer-talk
speakers:
  - name: Unknown speaker 1
  - name: Ross Shalomo
    role: Vice President, Chief Data and AI Officer, Eaton
products: [Palantir, Ontology]
organizations: [Eaton]
summary: Ross Shalomo of Eaton explains how Eaton uses Palantir and its Ontology to answer the question "Can Eaton build this, and when can Eaton deliver it?" for engineer-to-order equipment. Multiple agents reason across requirements, configuration, bill of material, suppliers, plant and commitment. In the example, an agent flags an arc-related requirement and a component with a lead time of up to a year, and a second supplier offers a faster option. People review the evidence and stay accountable for the decision, and customers see clear options on what can be built and when.
keywords: [eaton, power infrastructure, data centers, engineer-to-order, ontology, agents, bill of material, lead time, suppliers, arc flash, quote, human-ai teaming, supply chain]
source: palantir/raw/talks/aipcon11/aipcon11-13-m8v0lu2Ygyk.md
corrections: 14
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Delivering the Power Infrastructure for AI | Eaton at AIPCon 11

## TL;DR
- Eaton says every AI ambition meets the same physical reality, power, and that Eaton is helping make the data center build out possible.
- Eaton says it first took the AIPCon stage almost exactly 3 years earlier, and its ambition has grown from using Palantir to redesigning how Eaton operates.
- Eaton's customers ask "Can Eaton build this? And when can Eaton deliver it?", which in an engineer-to-order environment depends on interconnected engineering and supply chain decisions.
- Multiple bespoke agents reason across Eaton's Ontology: customer requirement, configuration, bill of material, supplier, plant and commitment.
- In the example, a BOM availability agent finds a critical arc-related component that could take up to a year to arrive, and a second supplier could remove that lead time.
- Eaton's people review the evidence and remain accountable for the decision, and customers get clear options on what can be built and when.

## Outline
1. [00:00-01:04] Introduction to Eaton and AI
2. [01:04-02:10] The engineer-to-order challenge
3. [02:10-04:47] AI agents and the Ontology
   3.1 [02:45-03:21] Arc flash requirement flagged from Eaton's standards
   3.2 [03:21-03:59] BOM availability agent finds a long lead time
   3.3 [03:59-04:47] Deciding on a second supplier and recalculating options
4. [04:47-05:39] Human-AI teaming in practice
5. [05:39-06:53] Delivering value to customers

## Transcript
### [00:00-01:04] Introduction to Eaton and AI

[00:01] **Unknown speaker 1:** Please welcome vice president, chief data and AI officer of Eaton, Ross Shalomo.

[00:01] **Ross Shalomo:** Good morning. Every AI ambition ultimately meets the same physical reality, power. Data centers need it safely, reliably, and at a scale we've never seen before. Eaton is helping make that build out possible. More than a century since its founding, Eaton has grown into a global power management company supporting the infrastructure people depend on every day. Hospitals, factories, planes, vehicles, the electrical grid, and now data centers driving the AI era. It's almost exactly 3 years to the day since Eaton first took the stage at AIPCon. Since then, our ambition has grown from simply how can we best use Palantir into how can we redesign the way Eaton operates? We're doing just that with Equipment Forge [?], connecting Eaton's entire value chain to the digital thread.

### [01:04-02:10] The engineer-to-order challenge

[01:04] **Ross Shalomo:** Our customers need complex custom-built equipment on demanding timelines. They ask a simple question. Can Eaton build this? And when can Eaton deliver it? Answering that question has traditionally required sales, engineering, supply chain, and procurement to reconcile configurations, requirements, materials, suppliers, and lead times. What makes this particularly challenging in an engineer to order environment is how interconnected the engineering and supply chain decisions that follow are. A requirement identified during the engineering analysis can determine which components must be used, which suppliers are viable, and ultimately whether the customer's delivery date is achievable. The hard part isn't generating a quote. The hard part is making a commitment that our engineering, supply chain, and factory teams can all stand behind. Let's take a look at how Eaton delivers one of these commitments with Palantir. Eaton has the expertise. Palantir gives us a way to bring that expertise together around Eaton's own Ontology so that people and agents can work from the same operating context.

### [02:10-04:47] AI agents and the Ontology

[02:10] **Ross Shalomo:** This is not just a model looking at a document in isolation. This is multiple bespoke agents reasoning across the entire Ontology: the relationship between the customer's requirement, the configuration, the bill of material, the supplier, the plant, and the commitment Eaton is about to make. That gives Eaton one operating context for the work behind the quote from the customer's requirements to the materials and suppliers that determine what we can deliver. Agents turn the customer's requirements into structured traceable decisions. They flag possible exceptions, check similar builds, and review the BOM and material lead times. For example, mitigating arc flash risk and safely managing an arc event if one occurs is a critical part of our engineering analysis. When a customer has a unique requirement for arc flashes that has important implications for the configuration and the components that we need to use downstream. Here an agent has identified a deviating arc-related issue in the requirement analysis. It does this by reasoning over our own standards, which brings together Eaton's product standards and knowledge codified from past engineering decisions. This isn't a faster PDF reader. It is the point where an unstructured customer request becomes something that the rest of Eaton can interpret and act on proactively. The requirements and engineering constraints identified here are handed directly to the BOM availability agent which reviews the initial BOM against what the customer has requested and what the design requires. It then produces a quote based on what Eaton can actually build and when Eaton can actually deliver it. These agents handle deep analysis across that value chain while Eaton's people remain accountable for the commitment that we make. Here we see highlighted in red, the BOM availability agent has identified a critical arc-related component that could take up to a year to arrive. That lead time directly affects our ability to meet the customer's request. The hard part is no longer finding the problem. It is deciding what to do about it in the full context and view applying Eaton's unique expertise rather than wasting it digging through data. Instead of coordinating the investigation through emails, spreadsheets, and manual handoffs, the decision maker can see the entire chain of impact in one place, informing a quick decision. In this case, using a second supplier could remove the long lead time and give us the ability to offer the customer an option that still meets the requirements exactly. Selecting an option triggers the next agent's reasoning. Agents work across Eaton's entire Ontology, trace the affected requirement through the configuration of the bill of material, check the relevant material and supplier context, recalculate the dependencies, and update the delivery and quote options.

### [04:47-05:39] Human-AI teaming in practice

[04:47] **Ross Shalomo:** This is human AI teaming in practice. The agent handles the analysis while Eaton's people review the evidence, weigh the trade-offs, and remain accountable for the decision before handing that decision back to agents to orchestrate those actions. As requirements change, while we partner and iterate with our customers, we've collapsed that loop to review, validate, and determine what is feasible in dramatically less time. Today, this helps us respond rapidly. As soon as a customer request arrives, the breakthrough is grounding the customer information in reality before Eaton makes the commitment, wielding [?] that complexity when it's critically needed, allowing us to move faster. Then our attention turns to the customer. As a result of this deep reasoning, these quotes can carry some complexity behind the scenes that customers should not have to work through.

### [05:39-06:53] Delivering value to customers

[05:39] **Ross Shalomo:** They need to see the clear options up front. By connecting this thread, our customer will be able to see what we can build, when we can deliver it, and which choices affect that timeline. If speed matters most, the preferred path and its trade-offs are clear. This is how Eaton delivers engineer to order of expertise with configured order [?] efficiency. Rather than sending a requirement through several teams and back to the customer, Eaton can provide a coordinated answer much earlier. Price, availability, and lead time become inputs to the commitment. Not surprises discovered after it. Eaton can compete with speed while maintaining a reputation for quality excellence. Our customers get more choice and more confidence. Power. It is the enabler of the vast ambitions you see from every organization that's been up on stage today. Eaton will help make that power available and reliable. Palantir is helping us drive those decisions that empower Eaton to deliver it faster. At Eaton, we make what matters work. And when our customers win, we win. In the face of this industrywide transformation with Palantir, we stand ready to keep winning. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Time since Eaton first took the AIPCon stage | Almost exactly 3 years | 00:26 |
| Eaton's age as a company | More than a century | 00:26 |
| Initiative connecting Eaton's value chain to the digital thread | Equipment Forge [?] | 00:26 |
| Lead time of the critical arc-related component | Up to a year | 03:21 |
| Proposed mitigation | Use a second supplier | 04:25 |
| Items Palantir connects behind a quote | Requirement, configuration, bill of material, supplier, plant, commitment | 02:10 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:26 | Ethan | Eaton | high | Company name misheard (recurs as Ethan's) |
| 00:26 | Eton | Eaton | high | Company name misheard (recurs as Eton's) |
| 01:04 | Ethon | Eaton | high | Company name misheard |
| 06:16 | Eeton | Eaton | high | Company name misheard |
| 00:26 | Palunteer | Palantir | high | Product/company name misheard (recurs at 01:41) |
| 06:16 | Palanteer | Palantir | high | Company name misheard |
| 00:26 | AICON | AIPCon | medium | Event name; description says AIPCon 11 |
| 00:26 | Equipment Forge | Equipment Forge [?] | low | Initiative name kept as heard; spelling uncertain |
| 02:10 | raising across | reasoning across | medium | Verb misheard; same sentence family says "reasoning over our own standards" |
| 02:10 | bomb | BOM | high | Bill of material; talk says "bill of material" alongside |
| 02:45 | Asian | agent | high | "Here an agent has identified"; agents are the topic |
| 03:21 | late time | lead time | high | Lead time is the topic of the next sentence |
| 05:14 | wielding | wielding [?] | low | Word unclear in context; kept as heard |
| 05:39 | configured order | configured order [?] | low | Likely a configure-to-order phrase but not certain; kept as heard |
