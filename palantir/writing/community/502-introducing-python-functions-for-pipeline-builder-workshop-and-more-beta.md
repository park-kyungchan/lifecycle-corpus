---
title: "Introducing Python functions for Pipeline Builder, Workshop, and more [Beta]"
source_url: "https://community.palantir.com/t/502"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c63133683f71839ca36399cadaea28cc48c75eb69a684cc5b72a008e2b3c2fe4"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Introducing Python functions for Pipeline Builder, Workshop, and more [Beta]

---

<!-- post 1 group=Palantirians admin=True moderator=True created=2024-06-25T06:30:13.725Z updated=2024-06-25T06:30:13.725Z -->

## [Introducing Python functions for Pipeline Builder, Workshop, and more [Beta]](https://www.palantir.com/docs/foundry/announcements/#introducing-python-functions-for-pipeline-builder-workshop-and-more-beta)

[Python functions](https://www.palantir.com/docs/foundry/code-repositories/python-functions/) are now supported in [Pipeline Builder](https://www.palantir.com/docs/foundry/pipeline-builder/overview/), [Workshop](https://www.palantir.com/docs/foundry/workshop/overview/), and other Ontology-based applications. Python is a familiar, easy to learn, and well-documented language with an extensive list of libraries for everything from data science to image processing that you can now leverage in the Palantir platform.

Since user-defined Python functions in the Palantir platform are intentionally reusable across applications, you can easily pre-compute values in Pipeline Builder or calculate them in real time in Workshop module when users add inputs. This same function can also be used in other Ontology-based applications to empower decision-making processes for your organization.

The following benefits can be found across the platform when using user-defined Python functions:

- **Leverage external libraries:** Python has a huge number of libraries that can make development simpler, faster, and more performant.

- **Iterate rapidly:** Preview your code in Code Repositories as you develop to monitor your results.

### Use Python functions in Pipeline Builder

Python functions in Pipeline Builder offer efficiency and flexibility for your pipelines:

- **Release with ease:** When you are satisfied with your changes, simply tag and release your code to make it available in Pipeline Builder.

- **Improve execution time:** Reduce your build time by setting your batch size between 100 and 1000, specifying the number of rows to process in parallel.

Add a custom function to your Pipeline Builder pipeline by selecting **Reusables** in the upper right of your graph. Then, choose **User-defined functions > + Import UDF**. Here, you can choose the Python function you want to add to your pipeline. Your function will take in a single row, transform it using your logic, and output a single row for all batch and streaming pipelines.

[![importing-python-functions-1](https://canada1.discourse-cdn.com/palantir/optimized/1X/54914cf8d822dd7ab10985b51b05822dbc777556_2_690x416.png)importing-python-functions-12238×1352 247 KB](https://canada1.discourse-cdn.com/palantir/original/1X/54914cf8d822dd7ab10985b51b05822dbc777556.png)

*Importing Python functions into Pipeline Builder.*

[![add-python-functions-pb](https://canada1.discourse-cdn.com/palantir/optimized/1X/d680eb8aebf4bfb69cb0a6616c8fef8c20b53fb2_2_690x428.png)add-python-functions-pb2376×1476 287 KB](https://canada1.discourse-cdn.com/palantir/original/1X/d680eb8aebf4bfb69cb0a6616c8fef8c20b53fb2.png)

*Adding Python functions to the Pipeline Builder pipeline.*

### Use Python Functions in Workshop and Ontology-based applications

In Workshop, your function will be “deployed”, allowing it to dynamically adapt to the number of incoming requests. During periods of high usage, your deployed function will dynamically scale to support new user inputs.

[![preview-function-cr](https://canada1.discourse-cdn.com/palantir/optimized/1X/436b36465274bb8ad253d0f2bb157da8ea3404f0_2_690x417.png)preview-function-cr2618×1584 299 KB](https://canada1.discourse-cdn.com/palantir/original/1X/436b36465274bb8ad253d0f2bb157da8ea3404f0.png)

*Preview your function in Code Repositories.*

[![deployed-functions-workshop](https://canada1.discourse-cdn.com/palantir/optimized/1X/1f70e9d89ad6805ef0a4ad27439083a8b766ad7c_2_690x309.png)deployed-functions-workshop3348×1504 345 KB](https://canada1.discourse-cdn.com/palantir/original/1X/1f70e9d89ad6805ef0a4ad27439083a8b766ad7c.png)

*Deployed functions in a Workshop module.*

Learn more about Python functions and write your first user-defined Python function with our [documentation](https://www.palantir.com/docs/foundry/code-repositories/python-functions/).

### What’s next on the development roadmap?

- **A cheaper, faster backend:** We are actively working on improving backend performance for Python functions used in Workshop and other applications to match the high-level performance of TypeScript functions.

- **Bridging gaps between TypeScript and Python functions**: We continue to work to provide the same level of support to Python functions as we do with TypeScript functions. Currently, our highest priority is to provide support for Ontology edits through Python functions.

- **Marketplace compatibility:** Python functions will soon be available in [Marketplace](https://www.palantir.com/docs/foundry/marketplace/overview/) so you can share easily share your functions with other users.
