Rendered by `python3 -I -B tools/youtube_build.py`; do not edit it by hand.

# youtube/: transcripts of 3 allowlisted YouTube channels

Each file here is a transcript of one video: class `transcript`, for personal study. Files come in two distinct kinds recorded in their `captions` front-matter field: YouTube English captions (`youtube-automatic` or `uploader`, converted from WebVTT and not edited) and multimodal Vertex AI Gemini transcripts (`gemini-vertex`, audio and visual slides transcribed with recorded recipe fields `prompt_version`, `fps`, `resolution`, `chunk_seconds`, `covered_seconds`). It says what was spoken or shown in the video; automatic speech recognition and model transcription can mishear names and terms. It is never a decision, a route or a rule of this host, and never evidence of a publisher's documentation. Cite a passage as `path` and its `[MM:SS]` stamp; check it against the video when the words matter.

| Folder | Channel | In scope | With transcripts | Without |
| --- | --- | --- | --- | --- |
| `cloudxberry/` ([INDEX.md](cloudxberry/INDEX.md)) | Cloud X Berry | 165 | 163 | 2 |
| `aidotengineer/` ([INDEX.md](aidotengineer/INDEX.md)) | AI Engineer | 724 | 724 | 0 |
| `palantirdev/` (no transcripts yet) | Palantir Developers | 0 | 0 | 0 |

A transcript is `<channel>/<YYYY-MM-DD>-<video id>.md`: a front matter (title, channel, video_id, url, upload_date, duration, captions `youtube-automatic`, `uploader`, or `gemini-vertex`, track, fetched, text; multimodal files also hold the 5 recipe fields) and the transcript lines, rolling automatic-caption overlaps removed while preserving genuine repeated speech across pauses, HTML entities unescaped, in paragraphs opened by a `[MM:SS]` or `[H:MM:SS]` stamp about every 30 seconds. Search them with `rg -n -i '<words>' youtube/`; each `INDEX.md` lists a channel's videos newest first.

## Scope

Allowlisted channels pinned in `youtube/channels.yaml`: Cloud X Berry (from 2026-06-05), AI Engineer (from 2026-06-05), Palantir Developers (from 2024-01-01); plus the videos listed below whatever their date; no livestreams. Raw text only, no decisions or routes; newest first. Existing multimodal `gemini-vertex` transcripts are preserved when WebVTT captions appear in `--dl`. The contract is `specs/youtube.md`; `python3 -I -B ci/check_youtube.py` holds it.

## Refresh

Download each channel's videos with yt-dlp (`--skip-download --write-info-json --write-subs --write-auto-subs --sub-langs 'en.*,en' --sub-format vtt -o '%(id)s.%(ext)s'`), then run, from the corpus root:

    python3 -I -B tools/youtube_build.py <dl-dir> [<dl-dir> ...] [--de16 <file of the kept URLs>]

then regenerate `SHA256SUMS` and run `./check`. The tool rewrites only files whose bytes change, preserves existing `gemini-vertex` transcripts, captionless `INDEX.md` rows and kept-list lines whose metadata is absent from `--dl`, removes the transcripts of videos outside the scope, and keeps a transcript whose captions are not in the given directories.

## Kept regardless of the date

- `bMBHiNDoBx0` 2026-12-03 I Bet Nobody Has Ever Explained the Data Engineering Topics Like This Before
- `LdrFyNqmsZo` 2026-11-27 SQL Full Course in 4 Hours [FREE]
- `29napblOuz0` 2026-10-27 Partition vs Sharding: The Most Confused Topic Finally Makes Sense
- `3zFOJz9zi0Q` 2026-10-19 JSON vs JSONL vs NDJSON: The Most Confused Topic Finally Makes Sense
- `NAEP-qL4VHc` 2026-10-06 The Only SQL Joins Explanation You Will Ever Need
- `YgK_J4lWYjU` 2026-09-25 Elasticsearch Will Finally Make Sense After This Video
- `hGIqNUXQlBU` 2026-09-23 10 SQL Features That Can Replace 90% of Your Backend Code
- `2snYdgNcxIg` 2026-09-15 7 Database Laws of Senior Backend Developer
- `-n4DglZ7Afc` 2026-08-17 Vector Database Will Finally Makes Sense After This
- `Sm9ZjLUsK7s` 2026-08-14 Learn MongoDB in 4 Minutes
- `yjqwhr23vCs` 2026-07-28 Apache Kafka Will Finally Makes Sense After This Video
- `18Np1pjkE3E` 2026-07-20 RAG, Embeddings & Vector Databases Explained Like You're 5 Years Old
- `Cnxrb7d8RKw` 2026-07-14 Learn Apache Airflow in 8 Minutes (Explained Clearly)
- `l8IVdDilppA` 2026-07-02 Learn Redis in 3 Minutes (Easy Explanation)
- `8z40p3gVILk` 2026-05-31 I Wish Someone Explained Databases Like This to Me (In 10 Minutes)
- `8rgC5ntNj0c` 2026-02-12 How to Pick the Right Database for Your Project?
