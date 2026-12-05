---
title: "Is it possible to trigger an event from Workshop to a custom widget embedded?"
source_url: "https://community.palantir.com/t/5325"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "018fdcdff777b64f61166aaa2680f1c0b5329a61274c558a795df85d887258df"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Is it possible to trigger an event from Workshop to a custom widget embedded?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-10-24T15:20:36.563Z updated=2025-10-24T15:20:36.563Z -->

A custom widget can trigger an event that propagates to Workshop.

However, is it possible to trigger an Event from Workshop that propagates to the custom widget embedded in Workshop ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-10-24T16:50:48.716Z updated=2025-10-24T16:50:48.716Z -->

There is nothing like the pattern I think this question suggests where a custom widget can register a callback that the host module will call on behalf on the custom widget.

A host module may communicate with an embedded custom widget through variable updates, which the custom widget may implement custom logic to respond to changes in value as they happen.

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-10-24T17:08:03.721Z updated=2025-10-24T17:08:03.721Z -->

I’m asking for something simpler than this, similarly to what Slate<>Workshop integration allows, where Slate can listen for events emitted by Workshop.

https://www.palantir.com/docs/foundry/workshop/widgets-iframe#triggerable-events

Like basically - going into a theoritical implementation - can Workshop emits an event using `iframe.contentWindow.postMessage`for the child custom widget to capture with, by listening for the event using the `window.addEventListener("message", ...)` handler.
