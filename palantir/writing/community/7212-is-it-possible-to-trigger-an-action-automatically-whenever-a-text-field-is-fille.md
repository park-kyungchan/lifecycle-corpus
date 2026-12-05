---
title: "Is it possible to trigger an Action \"automatically\" whenever a text field is filled, in Workshop?"
source_url: "https://community.palantir.com/t/7212"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-09-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "693f413a1ac65873f8cae52e8a1e6b67ca7446bcc42b5977e4efcb20b3c396b8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 6 regular posts); usernames omitted."
---
# Is it possible to trigger an Action "automatically" whenever a text field is filled, in Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-09-10T14:49:24.831Z updated=2026-09-10T14:49:24.831Z -->

I have an action type, and this action takes a string.

At some point, in one Workshop application, I have a text field that the user fills. Once the text is filled in a specific way (e.g. regex matching) then I want to have an action to trigger automatically.

Is it possible ?

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2026-10-26T12:50:02.762Z updated=2026-10-26T12:50:02.762Z -->

Taking a more pragmatic example: In Workshop, I want a text field, that once filled by the user, will automatically trigger an action without any user click. The goal is to ease some data input where users copy-paste or use particular device to input data.

Here is an example of a small Foundry custom widget for scanner-style input: **the text field focuses as soon as the widget opens, and exactly 10 characters followed by Tab submits an Ontology Action**. In this example, it calls “Send notification to me.” No submit button is needed.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/77c763de667df1a98c3f91ed687a669a6c48439a_2_690x268.png)image2142×834 68.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/77c763de667df1a98c3f91ed687a669a6c48439a.png)

Here is the minimal code of the widget:

```
import { sendNotificationToMe } from "@custom-widget/sdk";
import { useOsdkAction } from "@osdk/react";
import { useRef, useState, type KeyboardEvent } from "react";

export function ScanWidget() {
  const [code, setCode] = useState("");
  const submitting = useRef(false);
  const { applyAction } = useOsdkAction(sendNotificationToMe);

  async function onKeyDown(event: KeyboardEvent<HTMLInputElement>) {
    if (event.key !== "Tab" || event.shiftKey || event.repeat) return;
    if (!/^[^\t\r\n]{10}$/.test(event.currentTarget.value)) return;

    event.preventDefault(); // Keep focus in the field for the next scan.
    if (submitting.current) return;

    submitting.current = true;
    try {
      await applyAction({});
      setCode("");
    } finally {
      submitting.current = false;
      event.currentTarget.focus();
    }
  }

  return (
    <input
      ref={(input) => input?.focus()}
      value={code}
      onChange={(event) => setCode(event.target.value)}
      onKeyDown={onKeyDown}
      aria-label="Scan a 10-character code"
    />
  );
}

```

The input’s ref focuses it on mount. Tab is normally a navigation key rather than a character in a text field, so the widget checks for it in `onKeyDown`. It intercepts Tab *only* when the field contains exactly 10 characters, submits the Action through the Ontology SDK, then clears and refocuses the field. Other Tab presses continue normal keyboard navigation.

The OSDK Action is only a trigger in this example. It takes no parameters, and this is likely to change in a more “prod” setup.

I agree with the above statement as this implementation is only linked to a given action.
