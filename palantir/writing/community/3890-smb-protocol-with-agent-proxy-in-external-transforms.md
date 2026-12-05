---
title: "SMB Protocol with Agent Proxy in External Transforms"
source_url: "https://community.palantir.com/t/3890"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "bbf5043cbf8112055657bc10a03cf5e0d1c61b93325d0ffac18bbcaa705a9772"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# SMB Protocol with Agent Proxy in External Transforms

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-16T10:09:11.250Z updated=2025-05-16T10:13:08.794Z -->

I’m trying to connect to an SMB server via Agent Proxy with a generic source and my idea is to utilize the underlying socket, but it seems nothing is received by the server. I know there shouldn’t be any traffic controls, is there anything I’m missing, given that the same server_name+port+agent work with the out-of-the-box SMB Foundry connector.

Here’s my simple test that’s returning an empty bytes:

```
@lightweight
@external_systems(
    source=Source("ri.magritte..source.<REDACTED UUID>")
)
@transform(files=Output(...))
def compute(source, files):
    server_name = '<REDACTED DOMAIN>'
    port = 445
    with contextlib.closing(source.create_socket(server_name, port)) as test_sock:
        test_sock.settimeout(15)
        try:
            # Send a simple SMB header to test connectivity
            test_sock.send(b'\xfeSMB')
            response = test_sock.recv(1024)
            print(f"Got response: {response}")
        except Exception as e:
            print(f"Socket test failed: {e}"

```

It doesn’t fail, but response is just empty. Sending a “proper” SMB header also returns an empty response, as well as not explicitly setting the timeout.
