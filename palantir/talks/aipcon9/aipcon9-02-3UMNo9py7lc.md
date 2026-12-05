---
event: aipcon9
index: 2
video_id: 3UMNo9py7lc
title: "Accelerating American Shipbuilding with ShipOS | U.S. Navy at AIPCon 9"
url: https://www.youtube.com/watch?v=3UMNo9py7lc
duration: 07:52
session_type: customer-talk
speakers:
  - name: Seiko Okano
    role: Vice Admiral
products: [AIP, ShipOS]
organizations: [U.S. Navy, Department of the Navy]
summary: Vice Admiral Seiko Okano presents ShipOS, the Department of the Navy's AI-enabled operating system for the naval shipbuilding enterprise, which began with two shipbuilders, three public shipyards and 18 suppliers focused on submarine construction and maintenance. A demo shows an AIP agent assessing an engineering change notice and presenting three decision paths, then an intelligent communications pipeline that triages supplier messages and drafts responses. She closes by describing a single dynamic production schedule and the Navy's strategic bet on a more agile industrial base.
keywords: [shipos, shipbuilding, u.s. navy, maritime industrial base, submarine, change notice, supply chain, aip agent, intelligent communications, production schedule, suppliers, shipyards]
source: palantir/raw/talks/aipcon9/aipcon9-02-3UMNo9py7lc.md
corrections: 0
transcript_source: asr
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Accelerating American Shipbuilding with ShipOS | U.S. Navy at AIPCon 9

## TL;DR
- ShipOS is the Department of the Navy's AI-enabled operating system for the naval shipbuilding enterprise, deploying commercial AI into the maritime industrial base.
- The initial deployment covers two shipbuilders, three public shipyards and 18 suppliers, focused on submarine construction and maintenance.
- When an engineering change notice enters ShipOS, an AIP agent parses source documents, cross-references the bill of materials and identifies downstream dependencies in parallel.
- ShipOS presents three paths for a change notice (act now, defer, reject and escalate) with days, dollars and risk score for each, and the program manager approves one.
- The intelligent comms pipeline triages incoming supplier communications, resolves shop floor shorthand against actual assets, checks inventory, stages a preventative maintenance work order and drafts a reply.
- All assessments, communications and agent actions feed a single dynamic production schedule reflecting the true state of the program.

## Outline
1. [00:00-00:33] Modernizing naval logistics
2. [00:33-01:37] Introducing ShipOS
   2.1 [00:33-01:05] Initial scope: two shipbuilders, three public shipyards, 18 suppliers
   2.2 [01:05-01:37] Continuous visibility and outcome focus
3. [01:37-03:46] Managing change orders
   3.1 [01:37-02:42] The cost of an engineering change notice today versus in ShipOS
   3.2 [02:42-03:46] Agent analysis, three decision paths and audit trail
4. [03:46-05:49] Intelligent communications
   4.1 [03:46-04:49] Triaged supplier inbox and a shop floor message
   4.2 [04:49-05:49] Agent response and meeting suppliers where they are
5. [05:49-07:52] Strategic outcomes
   5.1 [05:49-06:52] A single dynamic production schedule
   5.2 [06:52-07:52] The Navy's strategic bet and closing

## Transcript
### [00:00-00:33] Modernizing naval logistics

[00:00] **Seiko Okano:** Good morning. Thanks for having me here. Under Secretary Phelan's leadership, the Department of the Navy is changing how we do business. We're done waiting for purpose-built government solutions when the best technology in the world is already proven in this room. We need speed, we need scale, and we're going to get this by deploying commercial AI directly into the maritime industrial base. This is what ShipOS is and why we're here together today.

### [00:33-01:37] Introducing ShipOS

[00:33] **Seiko Okano:** What you're about to see on the screen are capabilities of ShipOS, the Department of the Navy's AI-enabled operating system for the naval shipbuilding enterprise. We started deliberately. Two shipbuilders, three public shipyards, and 18 suppliers, all focused on submarine construction and maintenance. That's not the full industrial base that the Navy has. That's just the beachhead. And from that beachhead, the agents are already working, surfacing schedule opportunities, flagging material risk, identifying capacity that can be reallocated before it becomes a gap. Secretary Phelan has been unambiguous. We measure by outcomes. Does the fleet have what it needs? ShipOS will enable us to answer that question continuously with real-time visibility across shipyards, key suppliers, and production schedules. I want to show you two workflows inside the platform.

### [01:37-03:46] Managing change orders

[01:37] **Seiko Okano:** Now we're inside a supplier's view of their production timelines. Anyone in this room who's worked in manufacturing or defense acquisition knows what an engineering change notice means in practice. It means a phone tree, emails, somebody manually updating the production schedule, calling procurement, tracking down the shop floor supervisor, trying to hold all of it in their heads long enough to figure out what breaks. In naval shipbuilding, a single change notice can cascade across dozens of suppliers, hundreds of work orders, and a production timeline measured in years. Watch what happens when the same change notice enters ShipOS. What used to land on somebody's desk as a problem now arrives as a decision with context, options, and trade-offs already mapped. Every purchase order downstream of that change is immediately flagged. Every production stage affected is visible. The system doesn't wait for a human to map the cascade. It already has. ShipOS opens the change notice and the AIP agent starts running, parsing source documents, cross-referencing the bill of materials, identifying every downstream dependency simultaneously in parallel. Think of it as a playoff run. Every play calls the next. A missed block in the first quarter doesn't just lose a down. It changes what's available in the fourth. Now here's where the human comes back in. ShipOS presents three paths forward. Act now, minimal schedule and cost impact. Defer, defined cost growth, defined schedule risk. Reject and escalate, full manual review, maximum exposure. Each path shows the trade-offs. Clearly, days, dollars, risk score. The program manager sees the full picture, makes the call, and approves. Agents execute, systems update, notifications go out, the production plan is revised.

### [03:46-05:49] Intelligent communications

[03:46] **Seiko Okano:** The result, a decision that takes minutes with a complete audit trail that documents itself. Now I want to show you something that will look very familiar to everybody in this room. An inbox. This is the ShipOS intelligent comms pipeline. A live view of incoming supplier communications automatically triaged as they arrive. Some threads are already being worked by agents. Some are flagged for human review. Some are already resolved without anyone touching them. Now watch what happens when we open one. A message from a lead mechanic on the shop floor. Two issues. Equipment shows signs of wearing, pulling more power than baseline. Same pattern as a failure they had had before. And a material shortage. Parts needed for work starting Monday that haven't been confirmed yet. 16 workers potentially standing idle if it isn't resolved. ShipOS reads the message. It resolves shop floor shorthand. Informal references to locations and equipment. Back to the actual assets in the system. It pulls the relevant telemetry. It finds the matching failure patterns and historical maintenance records. It checks inventory, confirms the shortfall, locates an inbound shipment that covers the gap, and stages a preventative maintenance work order. Then it drafts the response. One email, two problems that would typically require separate people, separate systems, and hours of back and forth handled in the time it takes to read the message. That means every supplier, every subcontractor, every program manager, regardless of their own digital maturity, can participate in an intelligent, connected workflow simply by doing what they already do. Sending emails, sharing documents. ShipOS meets the industrial base where it is, and it lifts the entire enterprise. It doesn't ask them to change how they work.

### [05:49-07:52] Strategic outcomes

[05:49] **Seiko Okano:** It meets them where they are and makes every message they send more actionable than it would ever have been on its own. What you're seeing now is where it all comes together. Every automated change assessment, every intelligently routed communications, every agent orchestrated action, all flowing into a single dynamic production schedule that reflects the true state of the program. A more accurate schedule means risk is identified earlier, intervention happens sooner, schedule recovery is reduced, cost growth is contained. And ultimately, it means this. Capability to the fleet delivered at speed. Not the software, not the operating system, the ship in the water, the submarine at sea, ready to execute when the nation calls. The Department of the Navy has made a strategic bet. The faster path to a stronger fleet runs directly through a smarter, more agile industrial base. ShipOS is how we turn that decision into results. The next era of naval power will be shaped not only in the fleet, but in the shipyards that build it. We've seen how AI has transformed the fight, now it's transforming how we build. ShipOS gets more capability as our partners work with us to deploy it, each optimizing their own operations, maintaining full control of their data and security, and working alongside systems that already have. The Navy has made its commitment and is transforming how it acquires and builds capability for the fleet. Rebuilding the maritime industrial base will require the innovation, partnership, and leadership represented in this room. And that work is already underway. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Initial ShipOS scope: shipbuilders | 2 | 00:33 |
| Initial ShipOS scope: public shipyards | 3 | 00:33 |
| Initial ShipOS scope: suppliers | 18 | 00:33 |
| Focus of initial scope | Submarine construction and maintenance | 00:33 |
| Decision paths presented for a change notice | 3 (act now; defer; reject and escalate) | 03:13 |
| Trade-off metrics shown per path | Days, dollars, risk score | 03:13 |
| Shop floor example: workers potentially idle | 16 | 04:19 |
| Shop floor example: work start | Monday | 04:19 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| None | None | None | None | No recognition errors were certain enough to fix. |
