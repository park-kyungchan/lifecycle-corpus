---
title: "Introducing AIP Accelerate [Beta], your notebook environment for LLM workflows"
source_url: "https://community.palantir.com/t/348"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7ba3f21ec3d27500b596eec98b47614f48fd4ef6ee0ac935aa4c7e1730eedbac"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Introducing AIP Accelerate [Beta], your notebook environment for LLM workflows

---

<!-- post 1 group=Palantirians admin=True moderator=True created=2024-06-05T07:23:14.694Z updated=2024-06-05T07:23:14.694Z -->

## [Introducing AIP Accelerate [Beta], your notebook environment for LLM workflows.](https://www.palantir.com/docs/foundry/announcements/2024-05/#introducing-aip-accelerate-beta-your-notebook-environment-for-llm-workflows)

AIP Accelerate is a notebook environment for building large language model (LLM) powered workflows. Available the week of June 3 across enrollments, AIP Accelerate enables you to rapidly iterate on LLM prompts that leverage your data in various forms, whether it is a dataset imported from Foundry, or a file on your computer. With AIP Accelerate’s provided library of LLM operations, you can build complex chains of thought, interpret uploaded images, and generate LLM-powered insights. With support for the latest generative AI models, AIP Accelerate is a sandbox for wielding the capabilities of LLMs for investigative business workflows.

[![aib1](https://canada1.discourse-cdn.com/palantir/optimized/1X/2c067029cd41e99c81327d02da125129c7566cff_2_690x364.png)aib12550×1348 141 KB](https://canada1.discourse-cdn.com/palantir/original/1X/2c067029cd41e99c81327d02da125129c7566cff.png)

*AIP Accelerate landing page.*

A LLM’s response effectiveness highly depends on the contextual environment. AIP Accelerate enables you to carefully manage what context the LLM is given by using *Context Threads*. Context threads are one of the primary components of Accelerate, and denote a chain of information that is provided to a large language model. Cells pass information downward, via a context thread, to their sub-cells. Workflow builders can use context threads to break out of the linear-chat motif and engineer workflows that are not limited by a single context path. Furthermore, AIP Accelerate leverages primitives within the platform to enable operations on various forms of structured and unstructured data (such as tabular data, PDF, or image files) to do complex analysis.

[![aib2](https://canada1.discourse-cdn.com/palantir/optimized/1X/d1fc3d8c7f787ca195a90afd791815b822d389b1_2_690x368.jpeg)aib21920×1025 153 KB](https://canada1.discourse-cdn.com/palantir/original/1X/d1fc3d8c7f787ca195a90afd791815b822d389b1.jpeg)

*AIP Accelerate context thread where the child LLM cell inherits the context of its parent, continuing the conversation.*

In the image above, we have a two-cell context thread. We can continue nesting cells to drill into a conversation with an LLM, or branch off after any cell and go down a different path.

### Secure and customizable AI-powered analysis

The key features of AIP Accelerate include:

- 

**User-friendly interface**: AIP Accelerate has an intuitive interface that makes it easy for workflow builders to construct complex, multi-dimensional analysis using LLMs.

- 

**Generative AI models**: Customize which available LLMs to use when executing both text and vision based tasks.

- 

**Operate on real data**: Deploy LLMs over data within the platform such as datasets or mediasets (images or PDF documents).

- 

**Share results**: Save analysis results as a new dataset for use in other AIP tools or share a workflow with other users.

- 

**Data security**: AIP Accelerate is built on the same rigorous [security](https://www.palantir.com/docs/foundry/security/overview/) model that governs the rest of the Palantir platform, including user based data permissions. These platform security controls grant an LLM access only to what is necessary to complete a task.

AIP Accelerate is under active development and support for more operations are coming soon.

### Access AIP Accelerate

AIP Accelerate can be accessed from the platform’s workspace navigation bar or by using the quick search shortcuts `CMD + J` (macOS) or `CTRL + J` (Windows). Alternatively, you can create a new workflow from your **Files** by selecting **+New** and then choosing **Accelerate**, as shown below.

[![aib3](https://canada1.discourse-cdn.com/palantir/original/1X/53595bebdbec748ea413d7a65e206cbd03514a72.png)aib3350×264 36.5 KB](https://canada1.discourse-cdn.com/palantir/original/1X/53595bebdbec748ea413d7a65e206cbd03514a72.png)

*The Foundry app navigation menu.*

[Learn more about AIP Accelerate in our documentation](https://www.palantir.com/docs/foundry/accelerate/overview/).
