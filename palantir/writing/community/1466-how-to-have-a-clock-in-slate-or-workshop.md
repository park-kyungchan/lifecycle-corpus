---
title: "How to have a clock in Slate or Workshop?"
source_url: "https://community.palantir.com/t/1466"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b15f4b382eb79d177060a6346f4f13e1ac5c957073cfb69a3b4d827b09f2b6df"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to have a clock in Slate or Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-07T07:10:13.351Z updated=2024-10-07T07:10:13.351Z -->

Hello,

I want to display the current time in my application.

How can I have a “wall clock” in my app (Slate or Workshop) ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-10-07T07:12:58.402Z updated=2024-10-07T07:12:58.402Z -->

You can create a Slate application, and create the clock there.

Configuration in Slate:

- Create a Code Sandbox

- Set the HTML part to the below

- Set the javascript to the below

HTML

```
<p id="text"></p>

```

Javascript

```
function updateTimestamp() {
            const now = new Date();
            const timestamp = now.toLocaleString(); // You can customize the format using options
            document.getElementById('text').textContent = timestamp;
        }
updateTimestamp()
setInterval(updateTimestamp, 1000)

```

You will obtain:

![image](https://canada1.discourse-cdn.com/palantir/original/2X/f/f83fc7262068ab5741015443bf15d0e17476696c.png)

You should of course personalize it the way you like with CSS.

More docs with Code sandbox: [https://www.palantir.com/docs/foundry/slate/widgets-advanced/#code-sandbox](https://www.palantir.com/docs/foundry/slate/widgets-advanced/#code-sandbox)

If you need it in Workshop, you can embed the Slate application in Workshop with the “Slate embedding” widget.
