# Refinement spec (all subagents follow this exactly)

Goal: turn raw ASR transcripts of Palantir DevCon 5, 6 and 7 sessions into clean, hierarchical, agent-readable Markdown. Language: English only (the sources are English). Never invent content.

## Paths
- Inputs (READ ONLY, never modify): /home/palantirkc/work/palantir-devcon5/transcripts/*.md and /home/palantirkc/work/palantir-devcon6-7/transcripts/*.md
- Outputs: /home/palantirkc/work/palantir-devcon-refined/<event>/<same file name>, where <event> is devcon5, devcon6 or devcon7 (create dirs if missing).
- Also write /home/palantirkc/work/palantir-devcon-refined/_work/terms-<group>.md : a list of terms you normalized and open questions (see "Report").
- Reference only: /home/palantirkc/work/palantir-devcon5/INDEX.md, /home/palantirkc/work/palantir-devcon6-7/INDEX.md (titles, URLs, durations). Do not open any other directory.

## Output file layout (exact)
```
---
event: devcon5|devcon6|devcon7
index: <int>
video_id: <11 chars>
title: <title from the source header>
url: <url>
duration: <m:ss>
session_type: hype-reel|keynote|product-launch|deep-dive|code-in-prod|feature-release|startup-fellowship
speakers:
  - name: <best-supported spelling, or "Unknown speaker N">
    role: <only if stated in the talk, else omit>
products: [<canonical product names, see list>]
organizations: [<customers/partners named>]
summary: <3-5 sentence factual summary>
keywords: [<8-15 lowercase terms>]
source: <absolute path of the raw file>
corrections: <integer count of entries in the corrections log>
---
# <title>

## TL;DR
- 3-7 bullets, each one verifiable claim from the talk.

## Outline
Hierarchical list. H-level topics with time range, e.g.
1. [00:00-02:10] Topic
   1.1 [00:30-01:20] Sub-topic

## Transcript
Cleaned text. Group under "### [MM:SS-MM:SS] Topic" headings that match the Outline. Inside a heading, one paragraph per speaker turn, each starting with "[MM:SS] **Speaker:**". Hours: [H:MM:SS].

## Key facts
Table: | Fact | Value | Time |  (numbers, dates, metrics, product launches, customer outcomes stated in the talk)

## Corrections log
Table: | Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
```

## Cleaning rules
1. Faithful: keep every substantive statement, number and example. You may drop filler ("uh", "um", "you know" used as filler), stutters, false starts and repeated words, and join broken lines. Do not summarize inside the Transcript section.
2. Remove artifacts: wrapper sentences ("Here is the verbatim transcript..."), "<!-- segment ... -->" comments, duplicated overlap lines where two chunks repeat the same text (keep one copy), mixed timestamp styles (normalize all to [MM:SS]), markdown bold noise, HTML entities (&#39; etc.).
3. Fix ASR errors using context (the whole file, sibling files in your batch, the INDEX titles): product names, technical terms, acronyms, people and company names, numbers that are clearly misheard. Each non-trivial fix goes in the Corrections log. Trivial fixes (case, punctuation, hyphenation, obvious typos) need no log row.
4. Uncertain: keep the raw wording, add "[?]" after it, and log it as low confidence. Never guess a number; if a number is inconsistent inside the file, flag it in the log.
5. Speakers: unify one person to one label within a file. Use a real name only if said in the talk or supported by the title/INDEX. Otherwise "Speaker 1", "Speaker 2".
6. Structure comes from the talk's own flow (agenda, slides mentioned, demo vs. explanation). Typical H3 topics: Agenda, Problem, Product introduction, Demo, Architecture, Customer outcome, Roadmap, Closing.
7. Sections without content (e.g. no numbers) keep the heading with "None stated."

## Canonical names (use exactly; fix variants)
Palantir, Foundry, AIP, AI FDE (not AIFDE/AIP FDE/AI-FDE), AIP Logic, AIP Assist, AIP Agent Studio, AIP Evals, AIP Evolve, AIP Autopilot, AIP Analyst, Chatbot Studio, Ontology, Ontology Manager, Object Security Policies, Scenarios, Orchestrator, Agent Engine, Agent Builder, Agent Manager, Workshop, Workflow Builder, Workflow Lineage, Pipeline Builder, Code Repositories, OSDK, Dev Console, Foundry CLI, SuperRepo, Embedded Ontology, Apollo, Rubix, Cordite, Security Forge, Model Studio, Regional GPU Hubs, Mimesis, Multimodal Data Plane (MMDP), Virtual Tables, Iceberg, Furnace, SQL Studio, Ontology SQL, AI Hivemind (session title "Mindkit"), Gotham, Nemotron, NVIDIA NIM, Gemma, MCP, LoRA, SFT, RLVR. If you find another recurring product name, choose one spelling and list it in your terms file.

## Report (your final message to the lead, max 150 words)
List: files written (count), any file you could not finish and why, the 5 most important cross-file terminology decisions, and unresolved questions. Write the full detail into /home/palantirkc/work/palantir-devcon-refined/_work/terms-<group>.md (term | variants seen | chosen | files).

## Self-check before finishing
- Every output file has valid front matter and all 7 sections.
- Transcript timestamps are strictly non-decreasing and the last one is within the stated duration.
- No leftover "Here is", "<!--", "&#39;".
