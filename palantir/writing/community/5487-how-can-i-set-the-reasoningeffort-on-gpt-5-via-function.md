---
title: "How can I set the reasoningEffort on GPT-5 via function?"
source_url: "https://community.palantir.com/t/5487"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-11-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "404b4c9beb1a9c024946eba2e94d28fe18743b1ed98c6c9e8a92b8107935fc52"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 6 regular posts); usernames omitted."
---
# How can I set the reasoningEffort on GPT-5 via function?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-11-20T11:00:13.078Z updated=2025-11-20T11:00:13.078Z -->

I want to use the “reasoningEffort” for GPT-5 when I’m calling it from my Functions, in a code repository, in Foundry. How can I do so ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-11-20T11:13:56.512Z updated=2025-11-20T11:14:36.014Z -->

Here is an example code:

```
import { Function } from "@foundry/functions-api"
// NOTE: Model Imports must be manually added through "Resource Imports" in the left-hand panel
import { GPT_5 } from "@foundry/models-api/language-models"

/**
 * Used to send a text completion request to the model based on user input
 * @param {string} userInput - Text input to send to model
 */
export class MyFunctions {
    @Function()
    public async createChatCompletion(userInput: string): Promise<string | undefined> {
        const response = await GPT_5.createChatCompletion({
            params: {
                "temperature": 1.0,
                "maxTokens": 1000,
                "reasoningEffort": "Minimal"
            },
            messages: [{ role: "SYSTEM", contents: [{ text: "This is system prompt for completion" }] }, { role: "USER", contents: [{ text: userInput }],  }],
        });
        return response.choices[0].message.content;
    }
}

```

This code is mostly generated via Model Catalog that you can find in Foundry directly: https://www.palantir.com/docs/foundry/model-catalog/overview

Note that this parameter is available in AIP Logic too !

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/caafe051f3895e87410a820a527dc862c3e28d87_2_690x223.png)image986×320 23.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/caafe051f3895e87410a820a527dc862c3e28d87.png)

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2025-11-20T13:18:28.817Z updated=2025-11-20T13:18:28.817Z -->

Given this is in the context of pipelines, this would be worth its own topic.

1. Depends what you are looking for specific, but orchestrators have some documentation there: https://www.palantir.com/docs/foundry/transforms-python-spark/aip-orchestrators

2. Given the warning at the top of the page, it is possible. I’m not aware if it does support it.

3. For “echo” responses, I would be curious if you still face that today. Especially in sparks transforms, it might be due to some executors-related-interferences, so using KUBERNETES_NO_EXECUTORS configuration parameter should help. Reducing the number of concurrent workers (e.g. lowering driver and core memory) might help too. Batching into smaller runs would help too.

---

<!-- post 6 group=Palantirians admin=False moderator=True created=2025-11-20T13:33:37.145Z updated=2025-11-20T13:33:44.930Z -->

If you want some code to boostrap your work, you can get inspiration from the below.

This is fairly old code, but it easily runs a large number of API calls quickly, while still giving you control over the parallelism of the calls, which is important to not saturate LLMs apis in “one batch”.

```
from transforms.api import transform, Input, Output, TransformInput, TransformOutput, lightweight
import asyncio
import logging
import time
import pandas as pd
import myproject.datasets.utils as utils
'''
async def process_task_async_sleep(task_id):
    await my_processing_function_is_here()
    return task_id

'''

def get_rows(input_dataset):
    # Read the input dataset (lazy execution is not relevant given it's immediately collected)
    input_dataset = input_dataset.polars()

    # Convert the dataset to a list of dictionaries for more efficient row iteration
    rows = input_dataset.to_dicts()
    return rows

@lightweight(cpu_cores=8)
@transform(
    example_input=Input("/path/to/my_input"),
    example_output=Output("/path/to/lightweight_asyncio_8-cpu_with-semaphore"),
)
def compute(example_input:TransformInput, example_output: TransformOutput):
    # Get the input rows
    rows =get_rows(example_input)

    async def processing():
        semaphore_limit = 10  # Limit of concurrent tasks

        logging.warning("Running with async event loop")
        start_time = time.time()

        # Create a semaphore to limit the number of concurrent tasks
        semaphore = asyncio.Semaphore(semaphore_limit)

        async def sem_task(task_id):
            async with semaphore:
                return await utils.process_task_async_your_function(task_id)

        # Create tasks with the semaphore
        tasks = [asyncio.create_task(sem_task(row["id"])) for row in rows]
        done, pending = await asyncio.wait(tasks)

        results = []
        for task in done:
            try:
                result = task.result()
                results.append(result)
            except Exception as e:
                logging.error(f"Task failed with exception: {e}")

        end_time = time.time()
        logging.warning(f"async event loop completed in {end_time - start_time:.2f} seconds")

        # Sample data
        df_threadpool = pd.DataFrame(results, columns=['ThreadPoolResult'])
        example_output.write_pandas(df_threadpool)

    asyncio.run(processing())

```
