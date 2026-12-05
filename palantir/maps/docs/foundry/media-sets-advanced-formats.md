Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/media-sets-advanced-formats

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/media-sets-advanced-formats/add-audio-transcription.md · Documentation | Example media workflows > Transcribe an audio media set · copied 2026-12-05 · 81 lines
  - 15 Part 1: Import audio files in Foundry as a media set · 26 Part 2: Transcribe audio media set via Pipeline Builder · 50 Part 3: Ontologize transcription segments to be used in Workshop widget · 62 Part 4: Display the transcription in Workshop
- palantir/docs/foundry/media-sets-advanced-formats/add-dicom-media-set.md · Documentation | Example media workflows > Add a DICOM media set · copied 2026-12-05 · 73 lines
  - 15 Part 1: Import DICOM files · 34 Part 2: Create object type · 63 (Optional) Part 3: Create Workshop module
- palantir/docs/foundry/media-sets-advanced-formats/configure-granular-policies-media.md · Documentation | Example media workflows > Configure granular policies for media items · copied 2026-12-05 · 46 lines
  - 13 1. Create a media set · 24 2. Create a dataset and restricted view with media references · 32 3. Ontologize the media via the restricted view · 42 4. Interact with the media through the ontology
- palantir/docs/foundry/media-sets-advanced-formats/display-annotate-spreadsheets.md · Documentation | Example media workflows > Display and annotate spreadsheets · copied 2026-12-05 · 97 lines
  - 17 Prerequisites · 25 Part 1: Import spreadsheet files · 38 Part 2: Create objects from spreadsheet files · 52 › Extract cell contents · 62 Part 3: Create an annotation object type and action · 77 Part 4: Display and annotate spreadsheets in Workshop
- palantir/docs/foundry/media-sets-advanced-formats/importing-media.md · Documentation | Media sets (unstructured data) > Importing media · copied 2026-12-05 · 92 lines
  - 19 Path deduplication · 35 Media item version history · 54 Direct upload · 66 Connecting to an external source system · 68 › Data Connection · 84 › External transforms · 88 Transforms · 90 › Pipeline Builder
- palantir/docs/foundry/media-sets-advanced-formats/media-in-ontology.md · Documentation | Media sets (unstructured data) > Using media in the Ontology · copied 2026-12-05 · 33 lines
  - 11 Ontologize media using media references · 15 Custom logic using media reference properties · 26 Leveraging media with OSDK · 30 Considerations for use
- palantir/docs/foundry/media-sets-advanced-formats/media-in-workshop.md · Documentation | Media sets (unstructured data) > Using media in Workshop · copied 2026-12-05 · 28 lines
- palantir/docs/foundry/media-sets-advanced-formats/media-overview.md · Documentation | Media sets (unstructured data) > Overview · copied 2026-12-05 · 145 lines
  - 24 Supported media set schemas · 63 › Additional input formats · 79 › Multimodal media sets · 85 Media references · 97 › Media reference types · 122 Delete media items from media sets · 140 Further reading on media sets
- palantir/docs/foundry/media-sets-advanced-formats/media-set-settings.md · Documentation | Media sets (unstructured data) > Advanced media set settings · copied 2026-12-05 · 58 lines
  - 13 Transaction policies · 35 Retention policies · 41 › Permanently delete all media items older than · 45 › Permanently delete any media items that have been overwritten or deleted after · 51 › Retention policy behavior
- palantir/docs/foundry/media-sets-advanced-formats/media-usage-limits.md · Documentation | Media sets (unstructured data) > Media usage costs and limits · copied 2026-12-05 · 145 lines
  - 17 Transformations · 21 › All · 27 › Images · 47 › Audio · 58 › Video · 70 › Documents · 100 › Spreadsheets · 106 Using media at scale · 108 › Media set limits · 117 › Throttling
- palantir/docs/foundry/media-sets-advanced-formats/media-workflows-overview.md · Documentation | Example media workflows > Overview · copied 2026-12-05 · 21 lines
- palantir/docs/foundry/media-sets-advanced-formats/transforming-media.md · Documentation | Media sets (unstructured data) > Transforming media · copied 2026-12-05 · 62 lines
  - 21 Pipeline Builder · 33 Code Repositories · 52 Access patterns
- palantir/docs/foundry/media-sets-advanced-formats/upload-media.md · Documentation | Example media workflows > Upload media · copied 2026-12-05 · 56 lines
  - 13 Prerequisites · 20 Part 1: Create an action type with a media reference parameter · 31 Part 2: Configure the media reference parameter · 44 Part 3: Add the action to Workshop
- palantir/docs/foundry/media-sets-advanced-formats/use-media-in-osdk.md · Documentation | Example media workflows > Use media in OSDK applications · copied 2026-12-05 · 117 lines
  - 19 Read media reference properties · 42 Upload media to the Ontology · 95 Use uploaded media in Actions · 115 Considerations
- palantir/docs/foundry/media-sets-advanced-formats/virtual-media-sets.md · Documentation | Media sets (unstructured data) > Virtual media sets · copied 2026-12-05 · 67 lines
  - 13 Supported source types · 24 Limitations · 32 Creating a virtual media set · 38 Using transforms to register media items into virtual media sets · 45 › Example: Using a Python transform to register media items into a virtual media set
