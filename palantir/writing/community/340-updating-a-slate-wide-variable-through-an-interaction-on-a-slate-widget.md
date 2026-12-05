---
title: "Updating a slate-wide variable through an interaction on a slate widget"
source_url: "https://community.palantir.com/t/340"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "78ad794b31752e63dfbe43781cd199e648df1c56f7a8b75eb0016505e3bae348"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Updating a slate-wide variable through an interaction on a slate widget

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-04T20:12:47.754Z updated=2024-06-04T20:12:47.754Z -->

I am trying to update a local variable (in the variables tab) through an interaction in a custom code sandbox. I am able to access and read the variable in the code sandbox by adding it into the state section in the interactions tab.

However, how do i set this variable? I am currently using `SlateFunctions.setState("<var_name>", <var_value>)` in my javascript code within sandbox, but i think that just updates the state in the context of the sandbox widget, not the actual variable in the larger slate. Would i use an event or action to do this? and if so, how can i pass in parameters from the state to these events/actions?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-04T20:16:40.824Z updated=2024-06-04T20:16:40.824Z -->

I was able to do this using events - I created a custom event for a button that sets the slate-wide variable. I call this event when the button in my custom code sandbox is clicked. Works like a charm ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=12)

See the screenshot of an example below.

[![image (1)](https://canada1.discourse-cdn.com/palantir/optimized/1X/aa56d2a95824876522abecad342cb8b96d845b80_2_690x361.png)image (1)3356×1756 486 KB](https://canada1.discourse-cdn.com/palantir/original/1X/aa56d2a95824876522abecad342cb8b96d845b80.png)
