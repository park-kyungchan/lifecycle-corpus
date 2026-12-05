---
title: "Can we run export files from an Ontology Function?"
source_url: "https://community.palantir.com/t/5947"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-02-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6bf20013be3fd1ba947cb5b9178c1eb330469f8ff882ef1ba4864774d219f6b5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 4 regular posts); usernames omitted."
---
# Can we run export files from an Ontology Function?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-02-02T22:27:09.541Z updated=2026-02-02T22:27:09.541Z -->

Can we currently run an export sync of a file from an ontology function?

source - Google Cloud Storage source.

function - python function.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2026-02-05T23:01:17.062Z updated=2026-02-05T23:01:17.062Z -->

In general, the answer seems no, but depends on the source type.

For GCS -

Follow the docs here to construct a GCS client and export files - https://docs.cloud.google.com/storage/docs/multipart-uploads

You can construct the GCS client from within your function.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2026-02-05T23:03:27.379Z updated=2026-02-05T23:04:32.244Z -->

To construct the GCS client, accessing the session credentials is not supported yet (but coming soon).

Till then, we can create a proxy big query source - which supports accessing the session credentials.

Sample code

```
from functions.api import function, String
from functions.sources import get_source

@function(sources=\[SOURCE_NAME\])
def get_alchemy_gcp_access_token() -> String:
    """
    Retrieves a GCP OAuth access token from a GCS source.
    
    This function connects to a BigQueryProxyForGCS source, 
    retrieves refreshable OAuth session credentials, and returns the 
    current access token as a string.
    
    The access token can be used to authenticate with GCP services like:
    - Google Cloud Storage (GCS)
    - BigQuery
    - Other GCP APIs
    
    Returns:
        String: The GCP OAuth access token
        
    Raises:
        Exception: If unable to retrieve credentials from the source
    """
    source = get_source(SOURCE_NAME)
    refreshable_creds = source.get_session_credentials()
    gcp_creds = refreshable_creds.get()
    
    return gcp_creds.access_token

```
