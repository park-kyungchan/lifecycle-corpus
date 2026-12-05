# palantir/talks/: session files of Palantir's conference talks

One file per session under `<event>/`, named `<event>-<NN>-<video_id>.md`; each `<event>/README.md` lists the sessions of its event with their speakers and summaries. `INDEX.md` here is rendered from the session files' front matter by `python3 -I -B ci/check_palantir.py --render`; no other file but this README sits directly under `talks/`.

## A session file

Front matter: `event`, `index`, `video_id`, `title`, `url` (the video), `duration`, `session_type`, `speakers`, `products`, `organizations`, `summary`, `keywords`, `source` (the raw transcript under `palantir/raw/talks/`), `corrections`, `transcript_source` (`asr`, `youtube-captions` or `gemini-video`), `writer_model` (the model that wrote the file from the raw transcript, `unknown` where no record names it) and `synthesized` (the sections a model wrote).

Body: `TL;DR`, `Outline`, `Transcript` (grouped under `### [MM:SS-MM:SS] Topic` headings; each turn starts with `[MM:SS] **Speaker:**`), `Key facts` and `Corrections log`.

## What may be cited

- Only the `Transcript` section, as what was said on stage (`path:a-b`, "said at <event>"). The sections `synthesized` names (TL;DR, Outline, Key facts, Corrections log) and the front matter's `summary` were written by a model and are never cited; `./check` refuses a route into them (`route_into_synthesis`).
- Every transcript here was made by Gemini from the video (`gemini-video`): names, numbers and rare terms can be misheard. The `Corrections log` lists what the writer changed from the raw transcript, with its confidence; `[?]` marks a word kept as heard.
- A talk is never documentation: where a talk and a documentation copy differ, the copy says what is documented.

## Working files

The raw transcripts and the scripts that made them are under `palantir/raw/talks/`; the refinement spec, the term lists, the glossary, the product and speaker lists and the open issues of DevCon 5-7 are under `palantir/raw/talks-refinement/`. None of them is cited.
