---
title: "HTML to Markdown in Functions on Objects"
source_url: "https://community.palantir.com/t/190"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b5188b5d8a7581e62d49b0cf851a1115bce0b0c136db32ae8d9bbb276aa7739a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# HTML to Markdown in Functions on Objects

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-02T16:07:26.256Z updated=2024-05-02T16:07:26.256Z -->

I’m trying to convert HTML string to Markdown string in a FoO, but I’m getting stuck. I found that `turndown` library can be used for that, so I installed it together with `@types/turndown` to get TypeScript definitions for this lib. Then I run this simple code:

```
import { Function } from "@foundry/functions-api";

import TurndownService = require('turndown');

export class MyFunctions {
    
    @Function()
    public myFunction(html: string): string {
        const turndownService = new TurndownService();
        return turndownService.turndown(html);
    }

}

```

And I get an error:

```
o is not a constructor.
Error Parameters: {}
TypeError: o is not a constructor
    at u.myFunction (UserCode:1:1435)
    at ie.executeFunctionInternal (FunctionsIsolateRuntimePackage:2:933189)
    at Ie (FunctionsIsolateRuntimePackage:2:932217)
    at async ie.executeFunction (FunctionsIsolateRuntimePackage:2:932560)
    at async userFunction (FunctionsInitialization:8:43)

```

The code is more or less in line with the usage example on the libs github page. I adjusted it a bit to TypeScript, am I making a mistake there? The error itself is really vague.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-16T13:35:05.575Z updated=2024-05-16T13:38:53.020Z -->

The `turndown` library has a default export. Therefore to import it you’d want to do:

```
import * as Turndown from "turndown";

```

You’d then be able to construct it as follows:

```
const turndown = new Turndown.default();

```

(this differs from the Node.js usage seen on GitHub as we do not support CommonJS)

However, the `turndown` library also relies on the existence of a global `document` object. Functions are run in a base V8 environment (“pure” JavaScript), so browser and Node.js APIs are generally not available (with the exception of `setTimeout`). You’ll need to find another library that can convert HTML to markdown using “pure” JavaScript.

There is a similar, widely-used library called `node-html-markdown` which does not rely on browser APIs. This should work.
