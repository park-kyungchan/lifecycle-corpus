---
title: "Can I connect to a HTTP source system via direct connection?"
source_url: "https://community.palantir.com/t/3967"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "56c940a4375ebe85036a7b486be92747d338ed29e32e561a0b6375b437ff4c5f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can I connect to a HTTP source system via direct connection?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-05-22T11:15:44.219Z updated=2025-05-22T11:15:44.219Z -->

I have a source system, over the internet, that is not a HTTPS source but  a HTTP one.

It seems that source creation is limited to HTTPS connections. How can I create an HTTP source ? How can I reach this source from External Transforms ?

Can the direct connection work with HTTP ?

Can an egress be set on an HTTP Source ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-23T02:03:23.043Z updated=2025-05-23T02:03:23.043Z -->

You can attach an appropriate egress policy to a Generic source or a Rest source and use the source in external transforms without any issues.

While the UI in the Domain configuration section for the Rest source type implies that the connection must use HTTPS, it seems that there is no such constraint in practice. In any event, configuring a Domain is optional; it’s only needed if you want to use the `get_https_connection` method on the Source in your transform.

Both of the below code samples work (the first works with either Generic or Rest sources, and the second one only works with a Rest source that has a Domain configured).

```
@external_systems(
    generic_http_source=Source("...")
)
@transform(
    output=Output("..."),
)
def compute(generic_http_source, output):
    with output.filesystem().open("response.html", "wb") as output_fp:
        resp = requests.get("http://blah.com")
        output_fp.write(resp.content)

```

```
@external_systems(
    rest_http_source=Source("...")
)
@transform(
    output=Output("..."),
)
def compute(rest_http_source, output):
    with output.filesystem().open("response.html", "wb") as output_fp:
        resp = rest_http_source.get_https_connection().get_client().get("http://blah.com")
        output_fp.write(resp.content)

```
