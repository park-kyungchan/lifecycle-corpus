---
title: "How can I import an OSDK application in Functions Repository or Code Repository?"
source_url: "https://community.palantir.com/t/3782"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5bc27adfee984de3c4db59189b6f95d203a3274b0478bf39e1404ddda83324f4"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I import an OSDK application in Functions Repository or Code Repository?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-05-05T13:33:51.234Z updated=2025-05-05T16:26:14.515Z -->

When writing Typescript v2 functions or python functions in a code repository, I want to interact with the Ontology, by using an existing OSDK application defined in Developer Console.

How can I import and use this OSDK application ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-05-05T13:43:08.707Z updated=2025-05-05T16:33:57.524Z -->

### In a Function code repository

You need to generate an SDK version in Developer Console:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/80919badadb9e834e9c49654780c492637f81cb6_2_690x280.png)image945×384 33.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/80919badadb9e834e9c49654780c492637f81cb6.png)

You can then import it like any other library in your Code repository:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/5b3f2ac71e0211132a562a1b8883b27e21d890a8_2_690x205.png)image1076×321 16.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/5b3f2ac71e0211132a562a1b8883b27e21d890a8.png)

And use it, for example

```
from REDACTED_sdk import FoundryClient

@function
def example_function() -> str:
    client = FoundryClient()
    objects_iterator = client.ontology.objects.Cars.iterate()
    objects = list(objects_iterator)
    print(objects)
    return "success"

```

*Note: As of today, you need the Objects Types to be imported in your Project containing your Code repository of function. If not imported, the functions **in preview** will fail with “ObjectTypeNotFound”. Publishing the functions and executing the **published** versions will succeed.*

### In a Pipeline Code Repository

Similarly, you can imported your SDK in the libraries.

You can then write the below code:

```
from pyspark.sql import DataFrame
from transforms.api import Input, Output, transform
import pandas as pd

from REDACTED_sdk import FoundryClient
from foundry_sdk_runtime.auth import ConfidentialClientAuth
from foundry_sdk_runtime.auth import UserTokenAuth

@transform(
    out=Output("/path/example_output"),
)
def compute(out):
    auth = ConfidentialClientAuth(
        client_id="TOCHANGE",
        client_secret="TOCHANGE",
        hostname="https://TOCHANGE.com",
        should_refresh=True,
    )
    auth.sign_in_as_service_user()
    # If you want to test with your own token ## auth = UserTokenAuth(hostname="https://TOCHANGE.com", token="tokenhere!")

    client = FoundryClient(auth=auth, hostname="https://TOCHANGE.com")

    objects_iterator = client.ontology.objects.Cars.iterate()
    objects = list(objects_iterator)
    print(objects)

    df = pd.DataFrame(objects)
    out.write_pandas(df)

```
