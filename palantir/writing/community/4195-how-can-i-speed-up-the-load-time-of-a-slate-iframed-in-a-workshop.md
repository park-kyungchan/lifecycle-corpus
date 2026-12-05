---
title: "How can I speed up the load time of a Slate iframed in a Workshop?"
source_url: "https://community.palantir.com/t/4195"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2d80c8e84f0bad257f8a0e7c8dbb2aaf1e21459535e3beef242fcd9ea8d488b4"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# How can I speed up the load time of a Slate iframed in a Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-06-12T09:44:24.548Z updated=2025-06-12T09:44:24.548Z -->

I’m using a Slate in a Workshop application, as a widget via the iframe widget.

Whenever a user hide this widget, the component is unmounted, and each time the user shows the widget again, Slate loads from scratch.

Questions:

- Is it possible to avoid Workshop unmounting the widget, so that we avoid the “full reload” ?

- Is it possible to speed up/improve the Slate loading time as a widget in Workshop in some way ? Is there anything specific to look at first ?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-06-13T14:56:14.515Z updated=2025-06-13T14:56:14.515Z -->

Hey @user ,

One potential solution would be to delegate the “hiding” logic to the slate app instead of the workshop widget. You could set up a variable that applies a class to the slate app that would hide it. This way the iframe will always be present, but the app will be empty when hidden.

Embedded slate app performance can also be improved if any variable data is provided via [input parameters](https://www.palantir.com/docs/foundry/workshop/widgets-iframe/#input-parameters) instead of [URL parameters](https://www.palantir.com/docs/foundry/workshop/widgets-iframe/#url-parameters).
