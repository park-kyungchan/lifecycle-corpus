# The root theory/

Purpose: The corpus keeps short notes on theories of learning mathematics, so that an agent that selects items for a grade-3 mathematics exam can cite, as `path:a-b`, why an item tests what it tests. A file here is of class `theory note`: a text a model wrote over one reference that two model families named blind and alike. It is a reason for a choice; it is never proof of what the work says, since the corpus holds no copy of the work, and never a rule of this host. `ci/check_theory.py` holds each requirement that names a code; `ci/test_check_theory.py` proves each of them on invented notes.

A refusal is printed as one line `<code>@<path>[:<line>]`, the path from the corpus root. A question is a number of the list under `## The questions` of `theory/README.md`.

## Requirements

### What a note says

- R1: A theory enters the root only for a question of the list, and only with a reference that two model families named blind and alike (authors, year, title, journal or publisher); asking a model whether a given reference is right does not count. Held by a reviewer.
- R2: A note says in its own words only what its writer is certain the work or its tradition claims, with no quotation, no page number of a statement, no number of subjects and no per cent; what is not certain is left out, or stands under `## Limits` as a sentence that begins with `Not verified:`. Held by a reviewer of another model family than `author_model`, and for a long quotation by R8.
- R3: Under `## Limits` a note says what the theory does not say, and where its findings are about children older than grade 3. Held by a reviewer.

### The check

- R4: While `theory/README.md` does not exist, `python3 -I -B ci/check_theory.py` shall check nothing, print `theory: no root` and exit 0; otherwise it shall print one line per refusal, then `theory: <n> notes, <k> errors`, and exit 1 on any refusal, else 0. Held by `test_no_root` and `test_a_true_tree_passes`.
- R5: Every file under `theory/` shall be `theory/README.md` or a note `theory/<slug>.md` (a slug of lower-case words and digits joined by hyphens); any other is refused `file_unexpected`. Held by `test_file_unexpected`.
- R6: A note shall open with the line `---`, then one line `<key>: <value>` for each of `title`, `class`, `author_model`, `written`, `reference`, `reference_confirmed` and `asked_by` in that order, then the line `---`; each value is a JSON string that is not blank, but `asked_by` a JSON list of question numbers, rising and not empty; `class` is `theory-note`, `written` a date `YYYY-MM-DD`, `reference` one line with the year in parentheses, `reference_confirmed` `named blind and alike by models of two families, <YYYY-MM-DD>`. If it is not so, the check shall refuse it `front_matter_invalid`. Held by `test_front_matter_invalid`.
- R7: The headings of a note shall be `## Claim`, `## Concepts`, `## Misconceptions it explains`, `## On items of grade 3` and `## Limits`, these and in this order, none empty (`sections_invalid`); the note shall have 25 to 45 lines (`length_invalid`), one sentence a line; and `## On items of grade 3` shall hold a line `- Question <n>: ...` for each number of `asked_by` and for no other (`questions_differ`). Held by `test_sections_invalid`, `test_length_invalid`, `test_questions_differ`, and by a reviewer (one sentence a line).
- R8: If a line after the front matter holds more than 8 words between double quotation marks, the check shall refuse it `quotation_too_long` at its line. Held by `test_quotation_too_long`.
- R9: The table `| File | Theory | Questions |` of `theory/README.md` shall hold one row a note, its file as a link, its `title` and its `asked_by`; the check shall refuse a row of another form `row_invalid`, a row whose file does not exist or that repeats one `row_without_file`, a row that says something else than the note `row_differs`, and a note without a row `row_missing`. Held by `test_the_table_and_the_files_are_the_same`.
- R10: `./check` shall run `python3 -I -B ci/check_theory.py` after `ci/check_transcripts.py` and before the tests of `ci/`. Held by `ci/test_check.py` through `test_order_transcripts_theory_tests`, and by `specs/corpus.md` R11.
- R11: The check shall be Python 3 with the standard library only and open no network. Held by `test_imports_only_the_standard_library_and_opens_no_network`.

### The search

- R12: `tools/find.py` shall search the notes as the root `theory` (alone with `--root theory`, else beside the other roots), give a hit the class `theory note` and the date `written`, order it among equal scores after documentation and writing and before talks and transcripts, and leave out `theory/README.md`. When every hit shown is a theory note, the answer checklist shall say what such a note counts for. Held by `ci/test_find.py` through `test_theory_notes_are_a_root_of_the_scan`.
- R13: While the full-text table of the served release holds no row of a note of `theory/`, the call without `--scan` shall find the note by the scan of newer files (`specs/corpus.md` R41). Held by `ci/test_find.py` through `test_fts_default_scans_the_files_that_the_release_does_not_hold`.

## Not included

- The works themselves, and whether a theory is true.
- An item, an answer of a child, or any text of an exam.
