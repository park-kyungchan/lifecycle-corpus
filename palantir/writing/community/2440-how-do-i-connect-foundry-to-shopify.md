---
title: "How do I connect Foundry to Shopify?"
source_url: "https://community.palantir.com/t/2440"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "16b473fc94827f3186960c9bee436bc8787c3753cdf617dc30f85c5b854c6dd3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# How do I connect Foundry to Shopify?

---

<!-- post 1 group=Palantirians admin=True moderator=False created=2025-01-06T14:57:09.340Z updated=2025-01-07T12:01:20.277Z -->

I’m going to share a quick tutorial below. It will tackle batch reads using [the connector built into Foundry](https://www.palantir.com/docs/foundry/available-connectors/shopify) and batch writes using a [python external transform](https://www.palantir.com/docs/foundry/data-integration/external-transforms-source-based). The external transform should be fairly easy to adapt to [python external functions](https://www.palantir.com/docs/foundry/functions/python-functions-api-calls) so that you can use them live through the Ontology if you want to.

One thing this doesn’t tackle is using OAuth for external calls to allow each user of your foundry built applicaiton to authenticate as themselves, which is something you may want to explore using [Foundry’s Outbound Applications](https://www.palantir.com/docs/foundry/administration/configure-outbound-applications) (though they are currently limited to Webhooks only, so you won’t be able to use the Spotify Python library).

For any sort of batch processing we generally recommend using token based auth anyway.

Ok here we go:

## Setting up the source

1. Create a new Shopify connection in Data Connection.

2. Follow the instructions [here](https://cdn.cdata.com/help/FOJ/jdbc/pg_connectionj.htm) to generate the appropriate access token.

3. Fill in your shop URL and and Access Token. Foundry will suggest an Egress policy - use it.

4. You’re done! Now you can explore the Shopify source and setup table syncs.

[![Screenshot 2025-01-06 at 7.45.15 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/2613e0116eced11ccfdc3b16465e187d3cb97478_2_445x500.png)Screenshot 2025-01-06 at 7.45.15 PM1660×1862 292 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/2613e0116eced11ccfdc3b16465e187d3cb97478.png)

## Setting External Transforms

1. Setup a new python repository and follow [these instructions](https://www.palantir.com/docs/foundry/data-integration/external-transforms-source-based) to make it an external source-based transform. Make sure you enable Code Rpositories imports on the source (and Enable exports if you want to use other datasets as inputs).

2. Import the previously created Source.

3. Add the [Shopify python library](https://github.com/Shopify/shopify_python_api) to the repository.

4. Now you can write your transform. By importing the source into the repo you autoamtically set the same egress policy as teh source and get access to the source’s secrets. Look at some sample code below:

```
from transforms.api import transform, Output
from transforms.external.systems import external_systems, Source

import shopify

# using https://github.com/Shopify/shopify_python_api
@external_systems(
    shopify_connector_source=Source(
        "ri.magritte..source.b27bab4f-05e0-4198-ba62-8ae8174c4f01"
    )
)
@transform(
    output=Output("ri.foundry.main.dataset.76df0de3-726d-4f3d-bfd6-eb21c36892dd")
)
def compute(shopify_connector_source, output):
    TOKEN = shopify_connector_source.get_secret(
        "jdbcEncryptedPropertybb2759ed701a44b8be46a2751104e79b"
    )
    SHOP_URL = "219600-56.myshopify.com/"
    API_VERSION = "2024-07"

    session = shopify.Session(SHOP_URL, API_VERSION, TOKEN)
    shopify.ShopifyResource.activate_session(session)

    product = shopify.Product() 
    product.title = "Shopify Logo T-Shirt"
    product.save()
    shopify.ShopifyResource.clear_session()

    return

```

The two caveats here are:

- The secret name is not very descriptive if you use a foundry-provided source instead of custom rest source.

- You don’t get access to the URL parameter, only the secrets. Hence SHOP_URL variable in the code above.

Despite those caveats I think it’s a cleaner solution than maintaining two sources.
