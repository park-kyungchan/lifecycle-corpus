---
title: "Trace Identifiers when calling a function - Where to find it in Foundry logs?"
source_url: "https://community.palantir.com/t/7488"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-11-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "866fde543c6f4e59a72749c993b6810217f2e30e28e61d4f87d59964abaf4d92"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Trace Identifiers when calling a function - Where to find it in Foundry logs?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-11-09T09:17:49.883Z updated=2026-11-09T09:17:49.883Z -->

I have systems calling Foundry. I want to trace the calls from those systems, to inside foundry, so that I can correlate what is happening once the query reaches foundry. It is unclear if the W3C standard or another mechanism would allow me to do this.

How can I call foundry functions (python, typescript, AIP Logic, etc.) with some trace_id, and find this trace_id in logs that Foundry exposes ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2026-11-09T09:17:53.737Z updated=2026-11-09T14:49:07.701Z -->

You can use **W3C Trace Context headers** when calling a query through Foundry’s API. Foundry attaches the execution trace ID to its telemetry as structured metadata. You don’t need to print the ID in your function.

There are - high level - two separate mechanisms:

- traceparent and tracestate → visible in observability apps (e.g. Workflow Lineage) + visible in observability logs (e.g. project level)

- X-b3-traceid → visible in observability apps (e.g. Workflow Lineage) + visible in observability logs (e.g. project level) + visible in audit logs (e.g. platform level)

### How to pass the traceparent/tracestate

This is what you need to provide as a client caller:

```
        "traceparent": f"00-{trace_id.hex}-{span_id}-01",
        "tracestate": f"palantir@owningrid={FUNCTION_RID}",

```

Below is an example with Python functions. In this code `OWNING_RID` should be a supported executable resource—e.g. the called function’s RID. You need to pass a reference to a owning rid otherwise the traceid won’t be kept.

You need to pass a UUI v7 (will be kept) and not a UUID v4 (will **not** be kept).

*Note: UUID v1 and v6 might work too, but untested myself.*

UUIDv7 + with executable resource rid = **Works**

```
from uuid6 import uuid7

trace_id = uuid7()
span_id = secrets.token_hex(8)

FUNCTION_RID = (
    "ri.function-registry.main.function."
    "e0b8ced2-8345-400e-9901-64a4d5643161"
)

request = urllib.request.Request(
    f"{BASE_URL}/api/v2/ontologies/{ONTOLOGY}/queries/traceIdTer/execute",
    data=json.dumps({
        "parameters": {"city": "UUIDv7-with-owning-rid-retest"}
    }).encode(),
    headers={
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json",
        "traceparent": f"00-{trace_id.hex}-{span_id}-01",
        "tracestate": f"palantir@owningrid={FUNCTION_RID}",
    },
    method="POST",
)

print("Submitted ID:", str(trace_id))

with urllib.request.urlopen(request, timeout=60) as response:
    returned = response.headers.get("traceparent")
    returned_id = returned.split("-")[1] if returned else None

    print("Returned traceparent:", returned)
    print("Preserved:", returned_id == trace_id.hex)
    print("Internal B3 ID:", response.headers.get("x-b3-traceid"))
    print(response.read().decode())

```

For example:

```
Submitted ID: 01a1b1c6-aac4-74e3-a25e-bb469bc6a29b
Returned traceparent: 00-01a1b1c6aac474e3a25ebb469bc6a29b-ef3b9a25ce71742a-01
Preserved: True
Internal B3 ID: d02b3726f57fe190
{"value":"example_result_returned"}

```

UUIv7 without executable resource rid = **Doesn’t** work

```
from uuid6 import uuid7

trace_id = uuid7()
span_id = secrets.token_hex(8)

FUNCTION_RID = (
    "ri.function-registry.main.function."
    "e0b8ced2-8345-400e-9901-64a4d5643161"
)

request = urllib.request.Request(
    f"{BASE_URL}/api/v2/ontologies/{ONTOLOGY}/queries/traceIdTer/execute",
    data=json.dumps({
        "parameters": {"city": "UUIDv7-with-owning-rid-retest"}
    }).encode(),
    headers={
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json",
        "traceparent": f"00-{trace_id.hex}-{span_id}-01",
        # No tracestate / owning RID.
    },
    method="POST",
)

print("Submitted ID:", str(trace_id))

with urllib.request.urlopen(request, timeout=60) as response:
    returned = response.headers.get("traceparent")
    returned_id = returned.split("-")[1] if returned else None

    print("Returned traceparent:", returned)
    print("Preserved:", returned_id == trace_id.hex)
    print("Internal B3 ID:", response.headers.get("x-b3-traceid"))
    print(response.read().decode())

```

For example:

```
Submitted ID: 01a1b1c6-a890-7fa8-a498-9dab85cb7fe1
Returned traceparent: 00-1f1da0273e1e663c948843a54558dd3d-a9e67a8a6888eb24-01
Preserved: False
Internal B3 ID: cbe0aab2472aa67f
{"value":"example_result_returned"}

```

UUIDv4 = **Doesn’t** work

```
import json
import secrets
import urllib.request
import uuid

BASE_URL = "https://your-enrollment.palantirfoundry.com"
TOKEN = "<token>"
ONTOLOGY = "<ontology-api-name-or-rid>"
QUERY = "<query-api-name>"
OWNING_RID = "<function-rid>"

trace_id = uuid.uuid4()
span_id = secrets.token_hex(8)

request = urllib.request.Request(
    f"{BASE_URL}/api/v2/ontologies/{ONTOLOGY}/queries/{QUERY}/execute",
    data=json.dumps({"parameters": {"city": "New York"}}).encode(),
    headers={
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json",
        "traceparent": f"00-{trace_id.hex}-{span_id}-01",
        "tracestate": f"palantir@owningrid={OWNING_RID}",
    },
    method="POST",
)

print("Submitted Foundry trace ID:", str(trace_id))

with urllib.request.urlopen(request, timeout=60) as response:
    print("Returned traceparent:", response.headers.get("traceparent"))
    print("Internal B3 trace ID:", response.headers.get("x-b3-traceid"))
    print(response.read().decode())

```

For example:

```
Submitted trace ID: 2c7b9bede4d44287851c27fe0e49f8d7
Submitted parent span ID: 45fb3c09633198a8
HTTP status: 200
Returned traceparent: 00-1f1da0272d2263eb94881b4e44f31a58-c8368b7676e5a997-01

```

### How to pass x-b3-traceid

This is what you need to provide as a client caller:

```
        "X-B3-TraceId": b3_trace_id,
        "X-B3-SpanId": b3_span_id,
        "X-B3-Sampled": "1",

```

For example, the below script:

```

print(" UUID v7 + owning rid + b3 trace")

import json
import secrets
import urllib.request

from uuid6 import uuid7

trace_id = uuid7()
span_id = secrets.token_hex(8)
b3_trace_id = secrets.token_hex(8)
b3_span_id = secrets.token_hex(8)

FUNCTION_RID = (
    "ri.function-registry.main.function."
    "e0b8ced2-8345-400e-9901-64a4d5643161"
)

request = urllib.request.Request(
    f"{BASE_URL}/api/v2/ontologies/{ONTOLOGY}/queries/traceIdTer/execute",
    data=json.dumps({
        "parameters": {"city": "W3C-and-B3-correlation-test"}
    }).encode(),
    headers={
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json",
        "traceparent": f"00-{trace_id.hex}-{span_id}-01",
        "tracestate": f"palantir@owningrid={FUNCTION_RID}",
        "X-B3-TraceId": b3_trace_id,
        "X-B3-SpanId": b3_span_id,
        "X-B3-Sampled": "1",
    },
    method="POST",
)

print("Submitted execution ID:", str(trace_id))
print("Submitted B3 ID:", b3_trace_id)

with urllib.request.urlopen(request, timeout=60) as response:
    returned = response.headers.get("traceparent")
    returned_id = returned.split("-")[1] if returned else None
    returned_b3 = response.headers.get("x-b3-traceid")

    print("HTTP status:", response.status)
    print("Returned traceparent:", returned)
    print("W3C ID preserved:", returned_id == trace_id.hex)
    print("Returned B3 ID:", returned_b3)
    print("B3 ID preserved:", returned_b3 == b3_trace_id)
    print(response.read().decode())

print(f"Audit.3 filter: traceId = '{b3_trace_id}'")

```

Would produce

```
Submitted execution ID: 01a1bf8e-1aa5-73ca-9e0d-3136443cd0df
Submitted B3 ID: dab3df6b2d6b7b56
HTTP status: 200
Returned traceparent: 00-01a1bf8e1aa573ca9e0d3136443cd0df-e00b6ad2842586ea-01
W3C ID preserved: True
Returned B3 ID: dab3df6b2d6b7b56
B3 ID preserved: True
{"value":"example_result_returned"}
Audit.3 filter: traceId = 'dab3df6b2d6b7b56'

```

### Where to find it

Multiple places exposes this trace_id… but the trace_id won’t show exactly the same as you sent it:

- W3C `traceparent` requires a 128-bit trace ID written as 32 hexadecimal characters without hyphens.

- Foundry’s telemetry represents that ID as a UUID string, adding hyphens in the usual `8-4-4-4-12` grouping.

For example:

```
W3C:      1f1d9e83d994619ca36a2ddbc0e6f677
Foundry:  1f1d9e83-d994-619c-a36a-2ddbc0e6f677

```

As you see in

```
Submitted ID: 01a1bf72-0549-7345-9248-ac8655586311
Returned:
- traceparent: 00-01a1bf72054973459248ac8655586311-9afcc65b8faf1b4b-01
- Internal B3 ID: 98b6619991da4edf

```

You can convert the original id passed with what is being logged in foundry by doing so:

```
foundry_id = str(uuid.UUID(hex=hex_id))
hex_id = uuid.UUID(foundry_id).hex

```

### Observability Logs

In Workflow lineage, when looking at the logs of the function called: open the function’s execution observability / trace logs and search for the submitted ID.

Even if the actual value doesn’t show up in the returned payloads, the search will filter for the id. The value is actually visible under the “tag” button/column.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/8642d915fc25a6806c8275ff5f674a2ca94d929d_2_690x156.png)image1842×418 48.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/8642d915fc25a6806c8275ff5f674a2ca94d929d.png)

Similarly, if you submit a x-b3-id, you can search by this traceid, even if it is not visible in the paylods:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/9/9080a18eeb8d9dacb65cd180e9aff2afd5d8c7f4_2_690x161.png)image1864×436 57.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/9080a18eeb8d9dacb65cd180e9aff2afd5d8c7f4.png)

Example (not from this run) of the traceid/x-b3

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/0/0653a2d84c976f35cc24dbef7727b9295a9f27b2.png)image592×482 28.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/0653a2d84c976f35cc24dbef7727b9295a9f27b2.png)

### Project level logs dataset export

If you export project logs to a dataset, the trace ID appears in the dataset.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/3021e87f0992538430ec18df0167f729c158cf76_2_690x304.jpeg)image1920×848 292 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3021e87f0992538430ec18df0167f729c158cf76.jpeg)

Namely in those nested keys:

- Service logs: `payload.serviceLogV1.traceId`

- Spans: `payload.traceLogV1.span.traceId`

Similarly, the x-b3-traceid is also visible

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a3cda43b2f745959295abf0385d224243ada90a8_2_690x331.png)image2602×1250 504 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a3cda43b2f745959295abf0385d224243ada90a8.png)

Namely in this nested key:

- `payload.traceLogV1.span.tags["x-b3-traceid"]`

Note: a plain message like the below is also automatically enriched with the traceId:

```
logger.info("Query reached Python")

```

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/6f17a06c0475a388b0c2bec76d41a8103412b095_2_690x214.png)image1690×526 111 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6f17a06c0475a388b0c2bec76d41a8103412b095.png)

### Audit logs

The audit logs can only be searched by the B3 ids, if correctly submitted by the calling clients.

Then in the audit log dataset:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/1937bf23e2e75a9549b461f94c9dfb49adff1d7c_2_690x193.png)image3094×866 228 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/1937bf23e2e75a9549b461f94c9dfb49adff1d7c.png)
