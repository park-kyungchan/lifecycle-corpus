---
title: "Relationship between base chart widget and vega?"
source_url: "https://community.palantir.com/t/4155"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "01bbae6c73bb9b1e64412cb5029a5b0d8dd548b33fe185f09abac78c6e33183f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Relationship between base chart widget and vega?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-09T14:04:18.724Z updated=2025-06-09T14:04:18.724Z -->

Question from customer:

There are two ways to create charts in Workshop: with the canned widgets and with a Vega config. At a glance, it looks possible that the canned widgets also generating Vega, but just don’t expose that configuration in the UI. So, two questions:

1. Are those canned charts using Vega under the hood?

2. If yes, is there an API or other sneaky way of getting at that Vega configuration?

3. If no, is there any documentation on the JSON configuration format visible in the Metadata tab?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-06-09T14:20:54.609Z updated=2025-06-09T14:20:54.609Z -->

The Vega chart widget is a completely separate charting implementation built on top of https://vega.github.io/vega/

The XY chart widget, pie chart widget, and other chart widgets offered in Workshop are not built on top of Vega. The JSON config is not explicitly documented for any Workshop widgets, this is an internal structure that changes and migrates over time. It is exposed through the Workshop UI for debugging and advanced editing purposes but is not intended to be a primary first class method of configuration or for human users to understand the widget configuration.

Since Vega is an open source spec, we have seen success in having LLMs provide vega config based on high level descriptions.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-06-09T14:24:33.609Z updated=2025-06-09T14:24:33.609Z -->

If by the “canned widget” you are referring to [Chart: XY](https://www.palantir.com/docs/foundry/workshop/widgets-chart/) in the widget picker, this widget is not backed by Vega. It is built on top of an internal charting library.

There is not any documentation on the JSON configuration in the metadata tab because, unlike Vega, we do not recommend changes to that JSON directly to modify your chart. Every possible modification can be done through the point-and-click UI.

Generally we recommend using Vega if your chart is complex enough that it cannot be configured in the “canned” XY Chart. Vega is more powerful, given that we expose the entirety of the Vega spec through the inline JSON editor, trading off the point-and-click convenience of the XY Chart widget. See more information about the Vega chart in [these docs](https://www.palantir.com/docs/foundry/workshop/widgets-vega-chart/).
