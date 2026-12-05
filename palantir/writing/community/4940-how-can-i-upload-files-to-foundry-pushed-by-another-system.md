---
title: "How can I upload files to Foundry - \"pushed\" by another system?"
source_url: "https://community.palantir.com/t/4940"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-09-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d743efaec9ef6d119ca6c0084e915df8e9bee7dc1fdf0c85e8dcc81b3751a199"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# How can I upload files to Foundry - "pushed" by another system?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-09-02T11:16:13.547Z updated=2025-09-02T11:16:13.547Z -->

I want a third party system to push files in Foundry for processing. How can I do this upload ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-09-02T11:16:16.939Z updated=2025-09-02T11:27:00.045Z -->

The exact answers depends on multiple things:

- What is the type of files (records ? actual files ? CSVs ? media ? etc.)

- What is the size of those files (1 row equivalent vs multiple GB or more)

- What is the frequency of the upload (once per day vs N-events-per-second)

- What is the flexibility of the source system (do you control the source system code ? Is it something you can’t modify and have to comply with ?)

From there, there are multiple options:

- Listeners - see [https://www.palantir.com/docs/foundry/data-connection/listeners-overview](https://www.palantir.com/docs/foundry/data-connection/listeners-overview)

- Platform API - See [https://www.palantir.com/docs/foundry/api/v2/general/overview/introduction](https://www.palantir.com/docs/foundry/api/v2/general/overview/introduction) with multiple sub-options: dataset-api, streaming-api, action-api, …

- …

The exact choice depends on the entire list of requirements, but for example, to get a general idea:

- High frequency workflows should use streams.

- Non-flexible source system should use listeners.

- Rare-uploads should use Platform APIs

### Platform APIs

A straightforward approach is to create a dataset in Foundry and upload files directly using the Platform APIs. For production environments, it is recommended to use a service user with OAuth `client_id` and `client_secret` credentials to enable secure, long-term access.

So, for example:

- Create a service user, get a client_id/client_secret

  - Go in Developer Console, create an application

  - Choose the “backend” option so that you get a service user created, with a  client_id/client_secret

  - Configure the scopes so that it is allowed to hit “dataset edit”

  - [You likely need to add the service user to the right organization, project, resources, etc. and also enable the application for the organization(s) of your choice]

- When you want to push data, convert this client_id/client_secret to a token via an OAuth API call

- Hit this [`upload file` endpoint](https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/files/upload-file/) with the token and the file (and other parameters as needed)

```
import json
import requests
from requests_oauthlib import OAuth2Session
from oauthlib.oauth2 import BackendApplicationClient

# Step 1 - Transform the long term secret in a token
host = "myfoundry.com"
client_id = "TOCHANGE"
client_secret = "TOCHANGE"

token_url = f'https://{host}/multipass/api/oauth2/token' 

client = BackendApplicationClient(client_id=client_id)
oauth = OAuth2Session(client=client)

token = oauth.fetch_token(token_url=token_url, client_id=client_id, client_secret=client_secret, verify=False)
print(token)
access_token = token['access_token']

# Step 2 - With the token, perform the API call

headers = {
    'Authorization': f'Bearer {access_token}',
    'Content-Type': 'application/json'  # Replace with the desired content type
}

data = ...
datasetRid = ... 
filePath = ...

url = f"https://{host}//api/v2/datasets/{datasetRid}/files/{filePath}/upload"

response = requests.post(url, headers=headers, json=data)
print(response.status_code)
print(response.json())

```

In a similar vein, you can, by changing the API call:

- Upload a record to a stream - [https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/streams/publish-record-to-stream/](https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/streams/publish-record-to-stream/)

- Push a media in a mediaset - [https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/put-media-item/](https://www.palantir.com/docs/foundry/api/v2/media-sets-v2-resources/media-sets/put-media-item/)

- Execute an Action, for example to create objects directly in the ontology - [https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/actions/apply-action/](https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/actions/apply-action/)

### Listeners

Listeners are different, as they expose an API that might have different requirements (no authentication, specific tokens or payload shapes, etc.). A listeners will expose an endpoint that one can hit via API. The content pushed to this endpoint will be pushed to a stream.

The stream can then be consumed:

- As a stream (for example in pipeline builder, as part of a streaming pipeline)

- As a batch dataset - a stream can also be read like a “normal dataset”, in code repository or pipeline builder

- via Automate - one automation will execute on each record ingested.

See [https://www.palantir.com/docs/foundry/data-connection/listeners-event-processing](https://www.palantir.com/docs/foundry/data-connection/listeners-event-processing)

### Other

Even if the intent is to have a “pushed-to-foundry” system, it is possible that other architectural decision fits the need.

For example:

- Virtual table, which allow consumption of an upstream source without data-copy

- Streaming connector (Kafka, MQTT, etc.) - See [https://www.palantir.com/docs/foundry/data-integration/streaming-guide](https://www.palantir.com/docs/foundry/data-integration/streaming-guide)

- Other data-connection connectors (sFTP, filesystem connector, etc.)
