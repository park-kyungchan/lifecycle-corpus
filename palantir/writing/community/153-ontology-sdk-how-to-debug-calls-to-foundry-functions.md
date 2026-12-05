---
title: "Ontology SDK - How to debug calls to Foundry Functions?"
source_url: "https://community.palantir.com/t/153"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1d603713e759b27d9447fc4a566c92d90d5bb4ef4ae74352cb768cb2d0112086"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Ontology SDK - How to debug calls to Foundry Functions?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-24T14:47:32.290Z updated=2024-04-24T14:47:32.290Z -->

I’m developing some [@Query Foundry Functions](https://www.palantir.com/docs/foundry/functions/query-functions/) which I’m calling via API via the [OSDK](https://www.palantir.com/docs/foundry/ontology-sdk/create-a-new-osdk/).

I received failures like

```
{
    "errorCode": "INTERNAL",
    "errorName": "Default:Internal",
    "errorInstanceId": "xxxxx",
    "parameters": {}
}

```

How can I debug further what is wrong in my function ? Is there a debug mode or something I can tweak to get more details about the failures ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-24T15:22:45.042Z updated=2024-04-24T16:11:02.675Z -->

Hi Vincent! For errors like this, it might be helpful to file a support ticket.

Otherwise, you can refer to our docs: [https://www.palantir.com/docs/foundry/api/general/overview/errors/](https://www.palantir.com/docs/foundry/api/general/overview/errors/)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-24T17:42:41.976Z updated=2024-04-24T17:43:11.666Z -->

From the question it sounds that you are using TypeScript to write a function on Object function, and you decorate it with the @query decorator

If that is true, then I would start by debugging the function within the function repository using the preview and even the debugger.

After you have it working and publish a fixed version you can try and call it from your OSDK application. – I would also recommend looking at the network tab of the call and making sure the request is what you expect (similar to the rest call on the documentation page)

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2024-04-25T06:25:18.029Z updated=2024-04-25T06:27:44.247Z -->

For reference, the issue was that I didn’t imported correctly the Links and Objects in my OSDK application, that my Function was using. Importing them made it work ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=12)

Additional information was available in the Developer Console, where it actually warned me that some imports were required.

![image](https://canada1.discourse-cdn.com/palantir/original/1X/994da29cda10f6cb965344454da2ccec6fedc7f3.png)

![image](https://canada1.discourse-cdn.com/palantir/original/1X/c2d47673f7a0f39757a7165fff35efdf93982197.png)
