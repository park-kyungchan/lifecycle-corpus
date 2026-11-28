# Palantir DevCon 5 / 6 / 7: Refined Corpus

Cleaned, structured versions of 42 DevCon session transcripts (DevCon 5: 10, DevCon 6: 25, DevCon 7: 7), built from ASR transcripts of the YouTube videos. Language: English.

## Read order for agents
1. `INDEX.md`: all sessions by event and by type, with file links.
2. `PRODUCTS.md`: product or feature → sessions that cover it.
3. `GLOSSARY.md`: canonical names and what each term means.
4. `<event>/README.md`: summaries, speakers, organizations per session.
5. `<event>/<file>.md`: one session. Read `TL;DR` and `Outline` first, then the matching `Transcript` section.
6. `SPEAKERS.md`, `OPEN-ISSUES.md`: who spoke, and what is uncertain.

## Layout
```
palantir-devcon-refined/
  README.md  INDEX.md  PRODUCTS.md  GLOSSARY.md  SPEAKERS.md  OPEN-ISSUES.md
  devcon5/   README.md + 10 sessions
  devcon6/   README.md + 25 sessions
  devcon7/   README.md + 7 sessions
  _work/     STYLE.md (refinement spec), groups.json, terms-1..7.md
```

## Session file format
Front matter (event, index, video_id, title, url, duration, session_type, speakers, products, organizations, summary, keywords, source, corrections), then `TL;DR`, `Outline` (hierarchical, with time ranges), `Transcript` (grouped by topic; each turn starts with `[MM:SS] **Speaker:**`), `Key facts` (table), `Corrections log` (raw → corrected, confidence).

## Reliability
- Faithful cleanup only: fillers, stutters, overlap duplicates and ASR errors removed; nothing summarized inside `Transcript`.
- 239 logged corrections and 62 `[?]` marks across all files. Low-confidence items are in each file's Corrections log and in `OPEN-ISSUES.md`.
- Source gaps (sentences lost in the raw ASR) are marked `[transcript gap]` or `[transcript incomplete]`.
- The ASR was produced by Gemini from the video, so people's names and rare terms may still be wrong. Verify against the video URL in the front matter before quoting.
- Raw originals (unchanged): `/home/palantirkc/work/palantir-devcon5/transcripts/` and `/home/palantirkc/work/palantir-devcon6-7/transcripts/`. Each file's `source` field points to its raw file.

## Timeline context
DevCon 5 announced Orchestrator and showed AI FDE, Scenarios and SuperRepo; DevCon 6 (July 2026) launched the agent infrastructure stack; DevCon 7 (October 2026) added Agent Builder / Agent Manager, evals, model training and sovereign compute.
