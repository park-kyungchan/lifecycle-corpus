---
title: "Streaming from on-prem dashboard/service"
source_url: "https://community.palantir.com/t/1402"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c576b59a22b8f9dead7a0bc25ca502b542b7f93a1882d017d2de896314d165e9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Streaming from on-prem dashboard/service

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-09-30T11:07:18.841Z updated=2024-10-25T17:40:20.529Z -->

I have an on-prem service, exposing a dashboard with live data. The dashboard exposes a live REST endpoint, which returns updated data every few seconds.

I want to have a stream of this data in Foundry, updated every few seconds. We have an agent on the same network as the dashboard, that can communicate with the REST endpoint and Foundry.

**How can I get this data ingested at this speed ?**

Example ideas:

- Shall I use External Transforms and it polling the endpoint every few seconds ? How do we handle the start/stop of the transforms, where there won’t be any data ingested ?

- Shall I use compute modules ? Does it work with Agents ?

- Shall I use a Data Connection plugin or method ? Can it stream from this endpoint ? Does it work with Agents ?

- Shall I use a local script on/near the Agents, but which endpoint will it need to push data to ? It will need to be a custom script that fetch data from the API + Push data to Foundry ?

Larger use-case: I want Foundry to ingest this data as a stream, process it, and then hit an endpoint back on the original system if an action needs to be taken, all of this in a few seconds or so.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-10T06:07:48.427Z updated=2024-10-10T06:07:48.427Z -->

I think that external transforms polling the API would be *an option*, but I think that there are better options, because I believe that there are time limits on runs. It would need to be on a schedule that keeps it alive. Here’s what I would do instead:

1. Create a stream in Foundry by navigating to a folder, then clicking New → Stream. Setup the schema that you want, select your throughput (probably normal if it’s just a single place polling it), set up the PK column, then go to the “Push” tab. In the push tab, select the language your dashboard service is using, and it’ll auto-generate you some code. For example, with python, it’ll give you a code example which uses requests to hit an endpoint for this stream, and POST some data into it. You can create objects on this stream which will auto-refresh, and base workshops on it.

2. Write a separate service which does the above, but is a go-between the API and Foundry.

Option one requires you to be able to modify the service running the dashboard. Option 2 requires a separate service which will hit that API and then feed its responses on to Foundry.

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2024-10-25T16:57:58.697Z updated=2025-05-13T08:55:24.016Z -->

# Tutorial

Compute module allows to have essentially a service running in Foundry, which can expose Foundry Functions or perform computation (in an “always on” manner).

**Scenario 1 - The base case will be:**

- We have a datasource available on the public internet (for example, a website)

- We will develop the code in Foundry of our compute module

- We will push the updates to a stream, for further processing in Foundry (the processing being outside of the scope of the tutorial)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a277913f5a458fa913bef1ea8c9d926dceb7d94c_2_690x232.png)image1569×529 83.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a277913f5a458fa913bef1ea8c9d926dceb7d94c.png)

**Scenario 2 - On-prem datasource**

We will want to reach a source that is on-prem and not available on the broader internet

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/feee9d00053db5c5d35c8ef38d6c78a9ff8357bb_2_690x159.png)image2004×463 98 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/feee9d00053db5c5d35c8ef38d6c78a9ff8357bb.png)

**Scenario 3 - Local developement**

We will want to develop our compute module locally from our laptop instead of in Foundry

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/4fc38a0e61d9c58f34e5bdb796d89e14b97442fd_2_690x238.png)image1993×688 120 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/4fc38a0e61d9c58f34e5bdb796d89e14b97442fd.png)

---

## Scenario 1 - Base case

At a high level, the idea is to:

1. We will write some code that will “fetch some data, and push it to a stream in Foundry” in an infinite loop (in a Code Repository)

*Note: the code could do something else for other use-cases (read from dataset, writes to dataset, trigger some API calls, etc.) and a version of this supports to expose API endpoints like Foundry Function, so that you can invoke your “service” endpoint from all the places in Foundry that can call a Function.*

2. We will package this code in a container image (from Code Repository)

3. Run the container image like a service (via “Compute module”)

*Note: Compute Module will act as a way to “deploy” container images. It will handle the replica(s), give us logging and visibility, upgrade to newer versions, etc.*

*Note bis: The code inside the container will be able to perform API calls as we will grant it permission to use the source (including the egresses policies associated)*

If the website or service you are trying to pull data from is available on the public internet (it has a DNS or an IP that can be resolved publicly) then you can use a direct connection instead of an agent. In this particular case, as an example, I will use the “api.weather.gov” API.

### Scenario 1 - Steps

1. 

Create the Source

a. Navigate to Data Connection application > New Source

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/773cb4783b9ffe48e2d58d581caa62b5991cc9ff_2_690x156.png)image1093×248 20.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/773cb4783b9ffe48e2d58d581caa62b5991cc9ff.png)

b. Select the Protocol source of type “REST API”

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/22203ae5356824494a579266bc24e45e8ac748ab_2_690x477.png)image708×490 37.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/22203ae5356824494a579266bc24e45e8ac748ab.png)

c. Create the Direct Connection mode

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a06b3d13614025232fcb38d2d6fc8f8091f52d5d_2_404x500.png)image505×625 61.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a06b3d13614025232fcb38d2d6fc8f8091f52d5d.png)

d. Continue the configuration of the source

e. Configure the source domain you will access.

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/6/6bd726ee6f154b7f5e25251a09d23be2583b6f9e.png)image689×418 20.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6bd726ee6f154b7f5e25251a09d23be2583b6f9e.png)

f. Toggle on the “Allow this source to be imported into compute modules”

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/127083843d8486476848852e4604f8f6db9083ec_2_690x296.png)image1367×587 64.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/127083843d8486476848852e4604f8f6db9083ec.png)

g. Once toggled, you will need to set the API Name for the source, so that you can access it progammatically in your code, for example, to fetch the credentials. In my case the source doesn’t require credentials, but

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/b/beb8a049ddb5d6e1a814ebac0741e579d63899a0.png)image724×399 26.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/beb8a049ddb5d6e1a814ebac0741e579d63899a0.png)

h. Finish the configuration of the source

**EDIT / Important: You need to create a second source, to your own Foundry URL, as you will need to perform API calls to your Foundry enrollment itself to push records to the stream !**

1. 

Create and configure the output stream

a. Right click in the folder > New > Streaming Sync

b. Setup the Streaming sync, by defining the schema of the JSON you will push from your compute module.

For example, if you want a simple `timestamp + value` schema to push data, or if you want much more information (`timestamp + value + machine_id + type + ...` any fields you want to push)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/edb82d6c4a987d8280c7ed6be8861a2cee084c6c_2_690x399.png)image1197×693 50.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/edb82d6c4a987d8280c7ed6be8861a2cee084c6c.png)

c. You can key the stream and configure it further if you wish, but strictly speaking, you just need to have a well defined schema and to hit the “create sync” button.

*Note: In case you make a mistake in the schema, you will need to recreate the sync. This is an easy/quick operation but you will then need to change the configuration in your compute module as you will write to a new Streaming sync. So it’s not a big deal if you make a mistake here or want to “expand” the schema later. In a production setup, or you would migrate to the new schema fully (simply dropping the historical streaming sync) or if it has any value (e.g. you need it for training models, etc.) you can simply let it aside, or even union it downstream.*

2. 

Create a Compute module in Foundry

a. Right click in the folder > New > Compute Module

*Note: You have access to the docs of Compute module, from there, embedded in the app. Get a look at those as they include code snippets and a ton of useful information to start, extend and enrich your compute module !*

3. 

Write the logic of your service that will run in compute-module

a. Create a new code repository

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/8/85f0aa879d9d64f914267809599d9956fc4a49f6.png)image426×210 15.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/85f0aa879d9d64f914267809599d9956fc4a49f6.png)

b. Select “Pipeline” > “Compute modules” > “Python compute module”

*Note: Even if we select Functions, what we really want is a python compute module. We’ll delete the code for Functions and replace it by the code we used above, for pipeline. Just pick the below options to get started.*

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/fbaf8ba030f659249fb4ffb7babed759eab7a513_2_690x420.png)image1062×647 65.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/fbaf8ba030f659249fb4ffb7babed759eab7a513.png)

c. You can fully replace and edit the code of the “app.py” file and add a utils.py file.

The code can direct perform API calls (e.g. `request.get(...)`) without additional setup

*Note: Don’t forget to import the relevant library (pyyaml)*

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/4ff7ed6497b1ce548aee47f2528868ad185f9a77_2_690x313.png)image972×441 57.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/4ff7ed6497b1ce548aee47f2528868ad185f9a77.png)

d. In app.py

```
import logging as log
import time
import os
import json 
from requests.adapters import HTTPAdapter

import requests
from requests import Session

import utils as utils

# log.basicConfig(level=log.INFO)

log.basicConfig(level=log.DEBUG)
log.getLogger("requests").setLevel(log.DEBUG)
log.getLogger("urllib3").setLevel(log.DEBUG)

log.info("1. Initialization of the app")

# Harcoded values
FOUNDRY_URL = "MYFOUNDRY.com"
ENDPOINT = "https://api.weather.gov/"

# Get environement information
bearer_token = utils.get_build_token()
resource_alias_map = utils.get_resources()

# Get output stream information
output_info = resource_alias_map['foundry-stream-sync']
output_rid = output_info['rid']
output_branch = output_info['branch'] or "master"

# Some logging for tracing down information
log.info(f"bearer_token {bearer_token}")
log.info(f"resource_alias_map {resource_alias_map}")

# Functions
def put_record_to_stream(record):
    try:
        url = f"https://{FOUNDRY_URL}/stream-proxy/api/streams/{output_rid}/branches/{output_branch}/jsonRecord"
        response = requests.post(url, json=record, headers={"Authorization": f"Bearer {bearer_token}"})
        log.info(f"Record pushed to stream {response.text}")
    except requests.exceptions.RequestException as e:
        log.error(f"An error occurred when pushing value to stream: {e}")
        return None

def get_value_from_source(session):
    try:
        response = session.get(ENDPOINT)
        response.raise_for_status()  # Raises an HTTPError if the response code was unsuccessful
        log.info(f"get value from local {response.text}")
        return response.text
    except requests.exceptions.RequestException as e:
        log.error(f"An error occurred when fetching value from local: {e}")
        return None

# Main event loop
while True:
    log.info("Loop iteration start")

    # Step A. Generate the current timestamp in milliseconds
    current_timestamp = int(time.time() * 1000)

    # Step B. Generate the payload

    # Fetch data from API
    session = Session() # In case you want to implement retries, etc. you can configure the session accordingly
    curr_result = get_value_from_source(session)

    # PLACEHOLDER - FOR TEST PURPOSES ONLY
    if curr_result is None:
        log.info("no value fetched ! defaulting to NO_VALUE")
        curr_result = "NO_VALUE"

    curr_payload = {"timestamp": current_timestamp,"value": curr_result}
    log.info(f"payload sent: {curr_payload}")

    put_record_to_stream(curr_payload)
    log.info("Sleeping")
    time.sleep(5)

```

```
    d. in utils.py

```

```
 import yaml
import os
import json 

def get_build_token():
    # Get the token to access inputs and outputs
    with open(os.environ['BUILD2_TOKEN']) as f:
        bearer_token = f.read()
        return bearer_token

def get_resources():
    # Get the token to access the resources
    with open(os.environ['RESOURCE_ALIAS_MAP']) as f:
        resource_alias_map = json.load(f)
        return resource_alias_map

def get_credentials():
    with open(os.environ['SOURCE_CREDENTIALS'], 'r') as f:
        credentials = json.load(f)
        return credentials
    
def get_source_configuration():
    with open(os.environ['SOURCE_CONFIGURATIONS_PATH'], 'r') as f:
        source_configuration = json.load(f)
        return source_configuration
    
def get_services():
    with open(os.environ['FOUNDRY_SERVICE_DISCOVERY_V2'], 'r') as f:
        # service_discovery = json.load(f)
        service_discovery = yaml.safe_load(f)
        return service_discovery

def get_ca_path():
    with open(os.environ['EXTERNAL_CONNECTIONS_CA_PATH'], 'r') as f:
        return f.read()

def extract_proxy_URL(services_discovery):
    if "on_prem_proxy" in services_discovery:
        return services_discovery["on_prem_proxy"][0]
    else:
        raise Exception(f"no 'on_prem_proxy' in the list of services_discovery: {services_discovery}")

def extract_proxy_token_for_source(source_configuration):
    return source_configuration["proxyToken"]

```

```
e. Import the libraries required by the code, by importing them in the left sidebar, for example:

```

```
requests
PyYAML

```

```
f. Click the “Commit” button top right, and then the “tag” button.
g. Wait for the checks to pass for the commit and the tag. You can see the progressing in the “branches” tab at the top

```

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f112a70aba1b3ec5f93517374675a6c6838070ad_2_690x293.png)image734×312 21.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f112a70aba1b3ec5f93517374675a6c6838070ad.png)

1. 

Use the container created as a compute module

a. Open your Compute Module

b. Setup the compute module as a “pipeline module” (it will run the code forever, and not expose functions)

c. Select the output stream you created previously as an output resource of your compute module (so that the compute module will have the permission to write to this resource)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/17121adb71412592546d090073f87e29b422227b_2_690x291.png)image1032×436 39.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/17121adb71412592546d090073f87e29b422227b.png)

d. Select the container by selecting the code repository, the name of the image and the version, you created previously.

*Note: the name of the image is by default “myimage” and the version is the version you “tagged” previously.*

*Note bis: No other configuration should be required, given all the environment variables we will use are automatically populated by the Compute Module at runtime. You can tweak the resources allocated to the compute module at the bottom (e.g. in my case, for test purposes, 0.1 vCPUs and 0.75G RAM)*

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/17f679fa0bf41d2662b196a0facd8767552e83b0_2_690x299.png)image1017×441 28.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/17f679fa0bf41d2662b196a0facd8767552e83b0.png)

e. Select the Source you created previously

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/0076de67510b029037e5576f8b7162fe49c26427_2_690x112.png)image1023×167 7.17 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/0076de67510b029037e5576f8b7162fe49c26427.png)

f. You can tweak the number of replicas, and additional configuration.

For test purposes, toggle off the module persistence and set a timeout of 30m, so that if you forget to turn it off, the module won’t run a whole night before you notice ![:wink:](https://emoji.discourse-cdn.com/apple/wink.png?v=15)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/c51990a054d55682e4a8a423b53ab5b4dad0a17e_2_690x125.png)image1025×186 12.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/c51990a054d55682e4a8a423b53ab5b4dad0a17e.png)

2. 

Run your code (forever) by running the docker container in Compute module

a. Open your Compute Module and go in the “Overview” tab

b. Click “run” or “start”

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/bdfadbf5e83e8566ba106e6b43490dbe072a0cfa_2_690x221.png)image1655×532 39.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/bdfadbf5e83e8566ba106e6b43490dbe072a0cfa.png)

c. You should shortly see the logs being written, once the container started.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f24ffc1d10f4be77ff625d2a92967952c74bbccf_2_690x353.png)image822×421 61.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f24ffc1d10f4be77ff625d2a92967952c74bbccf.png)

3. 

Verify it works as expected

  1. Check the logs to verify it works as expected.

  2. Navigate to the Stream Sync output and see if new rows are added

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/5761a991d4e9f2c3559456ba7400dfe3d182bbf8_2_690x357.png)image1016×526 79.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/5761a991d4e9f2c3559456ba7400dfe3d182bbf8.png)

![:partying_face:](https://emoji.discourse-cdn.com/apple/partying_face.png?v=15) Well done ! You are now streaming the content of a website to a stream in Foundry
