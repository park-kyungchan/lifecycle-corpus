---
title: "Documentation | Boardroom > Boardroom modes"
source_url: "https://www.palantir.com/docs/foundry/boardroom/modes/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Boardroom modes

Boardroom provides several modes for interactive collaboration and producing creations. After you [create a boardroom](/docs/foundry/boardroom/create-a-boardroom/), choose the mode that matches your workflow.

## Chat

Use Boardroom's **Chat** mode to collaborate with the entire agent team in an interactive conversation. The director can delegate work to agents, run code, query and analyze Ontology data, create visualizations, and use configured Foundry tools. Chat can also start other Boardroom workflows, including document writing, slide deck generation, and plan development.

Agents can work with uploaded files and generate downloadable creations. For example, you can provide a PDF form or an incomplete spreadsheet and ask the team to populate it with information from your Ontology. The team can also create formatted reports and open supported Foundry applications alongside the conversation.

![A Chat session in a boardroom displays agent activity next to an HTML report generated from Ontology data.](/docs/resources/foundry/boardroom/boardroom-chat.png)

<a id="panel"></a>

## Meetings

Use **Meetings** to record a meeting and task agents from speech in real time.

To start a recording:

1. Open **Meetings** from the boardroom sidebar or home page.
2. To capture audio from another application or browser tab (for example, a video teleconference), enable **Include computer audio**.
3. Select **Start recording**.
4. When prompted, allow microphone access. If you enabled computer audio, choose a source with audio sharing enabled.

During recording, Boardroom transcribes the audio and extracts relevant questions, ideas, problems, and human action items, called *due outs*. An assistant assigns each question, idea, or problem to a relevant agent who conducts research and responds.

The transcript highlights the passages associated with extracted items and due outs. Hover over a highlight to open the related item in the right panel, where you can read the response, inspect research, or open the agent's session with **View session**.

Use **Due outs** to view, edit, or delete extracted action items. Saved recordings remain available in the Meetings list with their transcripts and linked items.

You can also configure additional Ontology actions to extract custom objects or display a Workshop application alongside a meeting. Learn more about [configuring shared context and tools](/docs/foundry/boardroom/configure-a-boardroom/#configure-shared-context-and-tools).

:::callout{theme="warning" title="Recording and consent are your responsibility"}
Before you record or transcribe a meeting, verify the notification and consent requirements that apply in every relevant jurisdiction. For more information, review the guidance for [recording, transcription, and consent](/docs/foundry/realtime-audio/overview/#recording-transcription-and-consent).
:::

![A meeting transcript highlights a delivery question alongside the assigned agent's answer and saved research.](/docs/resources/foundry/boardroom/boardroom-meetings.png)

## Documents

Boardroom's document writing functionality lets you create complex documents with a coordinated AI writing team. The director gathers input from you and the agent team, creates a plan, and assigns planning, research, writing, and review tasks. Agents can search the Ontology, delegate focused research, save durable research findings, draft individual sections, and review sections written by other agents.

The team improves the document through multiple coordinated passes. Generated sections include citations to the objects and research findings that informed them. You can edit the document while agents are working; the team incorporates your changes without overwriting them. When the document is complete, you can download it as a DOCX or PDF file.

Use a [document template](/docs/foundry/boardroom/skills-and-templates/#weekly-operations-report-example) to define a reusable structure for reports and other recurring documents.

![A document writing session in a boardroom displays an editable report alongside the director's research activity and citations.](/docs/resources/foundry/boardroom/boardroom-document-writing.png)

## Slide decks

You can share your findings by using Boardroom's slide generation features to create a PPTX file with the agent team. Agents conduct research to ground the presentation in data from your Ontology, while the director creates the presentation structure and styling. You can select a saved template or upload an existing PPTX file to reproduce its visual style. See the [presentation template example](/docs/foundry/boardroom/skills-and-templates/#operations-review-presentation-example) for a reusable briefing format.

![A slide deck workflow in a boardroom displays agent research next to a generated operational briefing.](/docs/resources/foundry/boardroom/boardroom-slide-deck-generation.png)

## Plans

Boardroom's planning and course of action (COA) functionality lets you optimize and iteratively improve plans through an adversarial review process: you can compare plans created by a primary agent team with critiques from an adversary team.

First, define a situation and goal with the director, then generate the adversary team. During each round of iteration, agents on the primary team propose ideas from their perspectives. The planning lead synthesizes those ideas into complete plans, and both teams review and critique the results. You can run additional rounds to refine the plans, provide feedback on an individual plan, or add guidance in the round controls.

![A planning session in a boardroom compares primary and adversary agent teams while displaying a proposed plan on a map.](/docs/resources/foundry/boardroom/boardroom-plan-development.png)
