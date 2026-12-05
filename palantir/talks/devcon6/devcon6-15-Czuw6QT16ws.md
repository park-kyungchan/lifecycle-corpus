---
event: devcon6
index: 15
video_id: Czuw6QT16ws
title: "Feature Release: Native SQL, Widget Controls & Visual Rebasing in Workshop"
url: https://www.youtube.com/watch?v=Czuw6QT16ws
duration: 1:11
session_type: feature-release
speakers:
  - name: Landon
    role: Group lead, Palantir
products: [Workshop, Ontology, Ontology SQL, AIP]
organizations: []
summary: Landon, a group lead at Palantir, presents three Workshop features. SQL variables can be added directly to a Workshop app, built on upcoming SQL ontology functions. Widget display optimization gives control over mount and unmount behavior. A visual branch rebasing UX replaces line-by-line JSON comparison with no-code review in the UI.
keywords: [workshop, sql, sql variable, ontology functions, widget mount, unmount, branching, rebasing, no-code, json]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-15-Czuw6QT16ws.md
corrections: 1
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Feature Release: Native SQL, Widget Controls & Visual Rebasing in Workshop

## TL;DR
- Workshop now supports SQL by adding a SQL variable directly, based on upcoming SQL ontology functions.
- An LLM can be prompted to write the SQL variable.
- Widget display optimization lets builders control mount and unmount behavior, such as preemptive mounting at page load or proactive unmounting to reclaim resources.
- Rebasing a Workshop branch previously required comparing JSON line by line; changes can now be reviewed visually in the UI.

## Outline
1. [00:00-00:23] SQL in Workshop
2. [00:23-00:47] Widget display optimization
3. [00:47-01:11] Branching and rebasing UX

## Transcript
### [00:00-00:23] SQL in Workshop

[00:00] **Landon:** Hi, I'm Landon. I'm a group lead here at Palantir, and today, I'm going to talk about a few features that we're launching for Workshop. First up, we have SQL in Workshop. Everyone's been asking for it, and it's finally here. This is based on our upcoming SQL ontology functions, and you can basically add a SQL variable directly to your Workshop app. Of course, you can prompt an LLM to do that for you, as well.

### [00:23-00:47] Widget display optimization

[00:23] **Landon:** Next, we have widget display optimization. It's a niche feature, but for the people that need it, you know you need it. Here, you can directly control the mount and unmount behavior, in React terms, of your widgets. So you can preemptively mount them at page load, or make sure that you're reclaiming resources by proactively unmounting them, or keep them around if you need them to reload quickly.

### [00:47-01:11] Branching and rebasing UX

[00:47] **Landon:** Finally, we have an improved branching and rebasing UX within Workshop. Under the hood, Workshop is just a JSON blob, and it used to be the case that rebasing a branch required users to read and compare that JSON line by line. The power of Workshop is that it's a no-code app. So we've made branching no-code, as well. You can now visually review branch rebase changes, and you can review the changes directly in the UI where those config changes normally happen, which makes it really intuitive to review. Really excited for you to try these features.

## Key facts
| Fact | Value | Time |
|---|---|---|
| SQL in Workshop | SQL variable added directly to a Workshop app; based on upcoming SQL ontology functions | 00:00 |
| Widget display optimization | Control over mount and unmount behavior | 00:23 |
| Rebasing | Visual review of branch rebase changes in the UI, replacing JSON line-by-line comparison | 00:47 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:13 | SQL ontology functions | SQL ontology functions | low | Kept as spoken; related to Ontology SQL / SQL native functions announced elsewhere |
