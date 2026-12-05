---
title: "How to execute stateful Python functions?"
source_url: "https://community.palantir.com/t/6574"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-05-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2034973638f486ea39931c44adac02dcdda60bb84dacaf9b603d1ed3f81e30d3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to execute stateful Python functions?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-05-12T18:34:42.053Z updated=2026-05-12T18:34:42.053Z -->

I want to execute stateful functions. For example, that could share a common cache or counter, between runs.

For instance, it could only query the ontology once, keep a temporary cache, and serve a few calls before refreshing the ontology values.

How can I do so ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2026-05-12T18:41:17.595Z updated=2026-05-12T18:41:17.595Z -->

This is possible with deployed functions.

For example:

```

from functions.api import function
from datetime import datetime
# ---------------------------------------------------------------------------
# Module-level state
#
# In a *deployed* Python Function the module is loaded once when the container
# starts and stays alive for the lifetime of the deployment.  Any module-level
# variable therefore persists across successive invocations (runs) of the
# function – exactly like a global variable in a long-running server process.
#
# ⚠️  Important caveats
#   • This state is IN-MEMORY ONLY.  It is lost when the deployment is
#     restarted, upgraded, or scaled to a new instance.
#   • *Serverless* functions do NOT share state between calls because each
#     invocation may be handled by a fresh process.  Deploy the function
#     (non-serverless) to observe the stateful behaviour.
#   • There is no cross-replica sharing: if the deployment is scaled to
#     multiple replicas each replica maintains its own independent counter.
# ---------------------------------------------------------------------------
_invocation_count: int = 0
_invocation_history: list[str] = []

@function
def stateful_counter(label: str = "ping") -> str:
    """
    Increment a module-level counter every time this function is called and
    return a summary of all previous calls.

    Call this function several times (e.g. from Live Preview or Workshop) and
    watch the counter climb – proving that state is preserved between runs on
    a *deployed* function instance.

    Args:
        label: An optional tag that is recorded alongside the timestamp so you
               can distinguish individual calls.

    Returns:
        A human-readable string showing the current call number and the full
        call history accumulated since the deployment started.
    """
    global _invocation_count, _invocation_history

    _invocation_count += 1
    timestamp = datetime.utcnow().isoformat(timespec="seconds") + "Z"
    _invocation_history.append(f"#{_invocation_count} [{timestamp}] label='{label}'")

    history_lines = "\n  ".join(_invocation_history)
    return (
        f"This deployed instance has been called {_invocation_count} time(s).\n\n"
        f"Full call history:\n  {history_lines}"
    )

```

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/9/9330d1777955f4c49e1bd6acec0ac1c8b3300c1a_2_690x264.png)image1818×697 88.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/9330d1777955f4c49e1bd6acec0ac1c8b3300c1a.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/be085aad1e1f0cab37d952cd457439a93cb84ae4_2_690x287.png)image2033×847 71.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/be085aad1e1f0cab37d952cd457439a93cb84ae4.png)

See https://www.palantir.com/docs/foundry/functions/functions-deployed

For example from workshop, once the function is deployed, that’s what I see:

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/1/1f23d8e7a117f203c207bc9511554c28ff7679f0.png)image645×374 8.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/1f23d8e7a117f203c207bc9511554c28ff7679f0.png)

Whereas in serverless mode, the response stays:

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/1/13de03254550ed0d2986e6472282eedc60dfe10b.png)image683×327 7.81 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/13de03254550ed0d2986e6472282eedc60dfe10b.png)
