---
title: "Is there a way to programmatically get the list of all datasets that are in a compass folder, in code repo, and store this list in a list?"
source_url: "https://community.palantir.com/t/1095"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3045bff13590ef6f95291d881f70cc1c591fa7a915443195cceebf3c2e1e5fa9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 5 regular posts); usernames omitted."
---
# Is there a way to programmatically get the list of all datasets that are in a compass folder, in code repo, and store this list in a list?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-21T12:05:14.339Z updated=2024-08-21T12:05:14.339Z -->

I am trying to write a [transform generator](https://www.palantir.com/docs/foundry/transforms-python/transforms-pipelines/#transform-generation) that iterates across all datasets in a compass folder. How can I get the list of dataset names that exist in a given folder?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-21T12:28:02.196Z updated=2024-08-21T12:30:40.295Z -->

Hi @user,

There is currently no nice way to do this automatically in Foundry, however the best way I’ve found to auto generate your transforms_data for a transform generator from a folder is:

1. Inspect the network calls that load the Compass data when you load the folder page in

2. Look for the network call that hits /compass/api/folders/<your_folder_compass_rid>/children

3. Copy and paste the response data into your favourite LLM or AIP assist in Foundry and ask it to format the dataset RIDs into your required transform_data shape

That should do the trick, but let me know if you run into any issues!

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-08-21T13:09:09.848Z updated=2024-08-21T13:09:26.830Z -->

Hello - You can actually find the documentation for this endpoint at

https://{{your.stack.url}}/workspace/documentation/developer/api/compass/services/CompassService/endpoints/getChildren

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-08-21T13:43:02.226Z updated=2024-08-21T13:43:02.226Z -->

You will also need to configure your transform as an “[external transform](https://www.palantir.com/docs/foundry/data-integration/external-transforms)”, and set up egress and credentials.

Please don’t use your own API Token to authenticate your requests, as it could be abused to impersonate you. Instead you might want to consider setting up a service user via the Dev Console.
