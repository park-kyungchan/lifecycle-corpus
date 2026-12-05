---
title: "Logs of functions (TSv1, TSv2, Python, AIP Logic, ...) as a dataset for analysis with custom arguments?"
source_url: "https://community.palantir.com/t/6172"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-03-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f0b52c8d6abf517c4e6228871da70abe2e61d70393bd8ddb127dc7c506069236"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Logs of functions (TSv1, TSv2, Python, AIP Logic, ...) as a dataset for analysis with custom arguments?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-03-11T12:34:32.051Z updated=2026-03-11T12:34:32.051Z -->

I want to analyze the logs of the execution of some of my functions: TSv1, TSv2, Python, AIP Logic functions, etc.

I would like to understand what my users are calling those functions with (= “What are the usual inputs for my functions”) and what is the quality of the output of those functions (= “What are the output of my functions”). I would like to use this for retraining/prompt-tweaking/etc.

How can I get a dataset with “logs” of the executions of my functions of a given scope (e.g. project) ? Can I get the inputs/outputs of those functions ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2026-03-11T12:34:35.631Z updated=2026-03-11T12:49:57.537Z -->

Yes it is possible.

### Logs as a dataset for analysis

A few components and things are needed.

**1. The streaming dataset of logs of the functions**

You can setup a stream dataset to receive the logs of all functions executed in a particular scope (e.g. a project).

This stream dataset should be created by organization administrator, and is **per caller organization** (who queries the functions) **not** per space (whenever this function is called, regardless of the source).

Given this can contain sensitive data (inputs/outputs of the calls) this is highly recommended to add security Markings to it.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/ffdcbd106f9ed8dccfb7acf7255d864c99386791_2_690x460.png)image1922×1282 191 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/ffdcbd106f9ed8dccfb7acf7255d864c99386791.png)

Streaming dataset logging, see: https://www.palantir.com/docs/foundry/administration/configure-logging

**2. Add logging to your functions**

Logging, see: https://www.palantir.com/docs/foundry/aip-observability/service-logs-and-debugging/#permission-required

For typescript v1, any “console.log” will be visible in the logs/logging-dataset.

For typescript v2, you need to use a logger, like:

```
import { logs } from "@opentelemetry/api-logs";

const logger = logs.getLogger("helloWorld_loggintest");

function helloWorld_loggintest(): string {
    console.log("This is some log I would like to see in the datasets of logs ! SEARCHFORME")
    // TypeScript v2 example - Good logging practices
    logger.emit({
        severityText: "INFO",
        attributes: { LOG_MESSAGE: "ter This is some log I would like to see in the datasets of logs ! SEARCHFORME" }, // Include relevant IDs
        body: { },
    });
    return "Hello World!";
}

export default helloWorld_loggintest;

```

For Python, this is not yet (but should be soon) available.

**From there, you will see the logs, including the custom logging, in the streaming dataset.**

Example contour analysis on this dataset

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/7b2e3afdfbff27501b93daaeab8ecfe1fb9d37ce_2_690x118.png)image2163×373 51.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/7b2e3afdfbff27501b93daaeab8ecfe1fb9d37ce.png)

---

### Alternative - Workflow Lineage

Note that you can see the logs of your functions directly in Workflow Lineage:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/1ae08c1a7196ee89d25f78ef5e0dde0d2bdd222e_2_690x186.png)image1758×476 60.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/1ae08c1a7196ee89d25f78ef5e0dde0d2bdd222e.png)

You might want to configure the logs-access in Control Panel to allow all users to access all logs.

See https://palantir.com/docs/foundry/administration/configure-logging/#in-platform-log-access-for-ontology-and-aip-workflows and https://www.palantir.com/docs/foundry/aip-observability/log-permissioning
