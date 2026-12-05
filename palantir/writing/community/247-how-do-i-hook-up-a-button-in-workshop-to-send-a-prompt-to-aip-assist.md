---
title: "How do I hook up a button in workshop to send a prompt to AIP Assist?"
source_url: "https://community.palantir.com/t/247"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f0361015277ff8ea5b0bdb0a7d782a3e79d17164996ec9770281fb48579fd995"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How do I hook up a button in workshop to send a prompt to AIP Assist?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-20T12:57:35.104Z updated=2024-05-20T12:57:35.104Z -->

Hey everyone. I’ve heard that you can use configure a button in workshop with a variable prompt so that when someone clicks on the button, it opens up the AIP assist pop-out. How do I do this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-20T13:14:36.091Z updated=2024-05-20T13:14:36.091Z -->

To connect a button to send a prompt to AIP Assist in Workshop, you need to use the “Send to AIP Assist” event. This event can send either static text or the value of a string variable to AIP Assist and automatically run the query. When this event is triggered, the AIP Assist sidebar will automatically open if it is not currently open.

Here are the steps to configure a button to trigger this event:

1. Add a Button Group to your Workshop module.

2. Single-click on the Button Group within your on-screen module to open the widget’s configuration panel on the right-hand side of your screen.

3. In the **Buttons** section, adjust the **Text**, **Intent**, **Left icon**, and **Right icon** options to control the display of your button.

4. Proceed to the **On click** section to connect your intended action. Click into the **Select an event…** dropdown and then filter to and select the “Send to AIP Assist” action.

5. Set the **Parameter defaults**. You can set a default value equal to a variable in the Workshop module or leave no default.

Please see the docs for the AIP assist event in Workshop:

[Workshop • Events • AIP Assist](https://www.palantir.com/docs/foundry/workshop/concepts-events/#aip-assist)
