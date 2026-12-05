---
title: "How can I open a URL in a new tab from Slate Code Sandbox?"
source_url: "https://community.palantir.com/t/1258"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1a7761339d8f7e48df9dbb9a86f242bdf7163cc6ef7e05b5f65542f4b6ff1f16"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# How can I open a URL in a new tab from Slate Code Sandbox?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-09-11T07:38:12.120Z updated=2024-09-11T07:38:12.120Z -->

I have a slate with a Code sandbox, where we let the user click on a link to move to another place (outside Foundry). We want this link to open in a new tab, however, `<a href="https://www.example.com" target="_blank">Visit Example.com</a>` and equivalent are blocked from Code Sandbox.

How can I open a url in a new tab from Code Sandbox in Slate ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-09-11T07:45:13.245Z updated=2024-09-11T07:45:13.245Z -->

You can pass an event from CodeSandbox to Slate, and then use the “redirectToUrl” event in Slate to open the URL of your choice.

See https://www.palantir.com/docs/foundry/slate/concepts-events-and-actions-index/#slateredirecttourl

JS:

```
type or paste code here document.getElementById("button").onclick = () => {
	SlateFunctions.triggerEvent("event1", "test");
}

```

HTML:

```
<button id="button">
	Click me
</button>

```

and the event:

![image](https://canada1.discourse-cdn.com/palantir/original/2X/5/5a1e8f297317cc87b92b0ac0cda16f25cd11e852.png)

You will still have a popup, to confirm that you want to move to this page

![image](https://canada1.discourse-cdn.com/palantir/original/2X/a/adbe807b75cb3407e22aa78e4d8f9912d30ce329.png)

*Note*: you can as well pass the url to open via the variable tied to the event, for example

```
// When the button is clicked set the text box to the current time
document.getElementById("button").onclick = () => {
	SlateFunctions.triggerEvent("event1", "https://palantir.com");
}

```

In the event:

```
// Optional line, just to see in the network tab what is passed, easier for debugging
console.log("event triggered", {{slEventValue}})

return {
  "url": {{slEventValue}},
  "target": "_blank"
};

```
