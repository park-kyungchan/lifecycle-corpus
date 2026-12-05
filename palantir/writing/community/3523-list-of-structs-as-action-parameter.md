---
title: "List of Structs as Action Parameter?"
source_url: "https://community.palantir.com/t/3523"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e9c106e8db4f8ee8dc5c67dc0a0b52e4897bddc70fd058aaa6710afcd2ac387b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# List of Structs as Action Parameter?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-04-14T10:32:30.287Z updated=2025-04-14T10:32:30.287Z -->

I’m building an AIP Logic function that extracts and defines a list of terms from a document. Previously this was implemented by giving a simple “Add Term” action as a tool to the Use LLM board and just letting the agent loop through and define as many terms as needed.

This works just fine for 99.9% of the pages, however the “Max Iteration” limit is hit for a few pages that are basically already just long lists of terms and definitions.

To work around this, I refactored the logic so that the Use LLM board outputs a list of structs that define the “term”, “type”, and “definition” for each extracted term. I then wrote an OntologyEdit Typescript function that will happily iterate through this list and make the edits asynchronously. Overall this seems cleaner, safer, and faster as well as avoiding the iteration limit issue.

However, since there is a requirement to wrap the edit function in an Action, and Action Parameters don’t support lists of structs for parameters, I seem to be at an impasse.

I’m curious if folks have other work-arounds that are more robust that stringifying a JSON blob for each term and doing the parsing of a simple string list is the function? Or if there is any timeline on supporting lists of structs for Actions?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-05-15T15:35:59.739Z updated=2025-05-15T15:35:59.739Z -->

Same ask here but with the workflow of being able to pass an array of struct to action to pass it to a webhook to perform multiple calls.
