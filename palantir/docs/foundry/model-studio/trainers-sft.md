---
title: "Documentation | Model trainers > Supervised fine-tuning"
source_url: "https://www.palantir.com/docs/foundry/model-studio/trainers-sft/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Supervised fine-tuning trainer

Use supervised fine-tuning (SFT) when you have prompts or conversations paired with the responses you want the model to produce.

## Prerequisites

Before you begin, confirm that you have the following:

* Access to the trainer and a supported base model in Model Studio. Enrollment administrators choose which base models are available by enabling their [model families](/docs/foundry/aip/enable-aip-features/#enable-llms) in Control Panel.
* A project with an assigned GPU [resource queue](/docs/foundry/resource-management/resource-queues/). Review [GPU configuration](/docs/foundry/model-studio/configuration-compute-resources/#gpu) before starting training.
* The `model-studio-lm-finetuning` Python package in your environment to run the dataset examples. Contact Palantir Support if the package is unavailable.

## Prepare training data

Under **Training inputs**, choose the format that matches your dataset:

* **Conversations (recommended):** Store one conversation per row, with its messages in order. Use this format for multi-turn conversations. You can include images, tool calls and their results, or assistant reasoning if your base model supports them. The Python examples below use this format.
* **Prompt-response pairs:** Store one example per row, with separate text columns for the user prompt and the expected assistant response. You can also include columns for a system prompt and assistant reasoning.

### Create a dataset with Python

In your Python transforms repository, open **Libraries** and add `model-studio-lm-finetuning` from a [package repository available to your project](/docs/foundry/transforms-python/use-python-libraries/).

This [single-node Python transform](/docs/foundry/transforms-python/lightweight-api-evolution/#updated-syntax-for-single-node) writes two support conversations. In the first, the assistant asks a follow-up question before it can classify the request. In the second, the customer gives enough detail in the first message. Replace the output path with a dataset in your project.

```python
from transforms.api import Output, transform

from model_studio_lm_finetuning import AssistantMessage, SystemMessage, UserMessage
from model_studio_lm_finetuning.sft import SFTDataset, SFTExample


@transform.using(output=Output("/your/project/datasets/sft_conversations"))
def compute(output):
    instruction = SystemMessage.create(
        "Classify support requests as BILLING or DELIVERY. "
        "If the issue is unclear, ask a follow-up question."
    )
    examples = [
        SFTExample.create([
            instruction,
            UserMessage.create("Something went wrong with my order."),
            AssistantMessage.create("What went wrong?"),
            UserMessage.create("I was charged twice."),
            AssistantMessage.create("BILLING"),
        ]),
        SFTExample.create([
            instruction,
            UserMessage.create("My package went to the wrong address."),
            AssistantMessage.create("DELIVERY"),
        ]),
    ]
    SFTDataset.from_examples(examples).write_to_dataset(output)
```

The output has two rows. In Model Studio, map **Messages** to `messages` and leave **Tool definitions** empty. With two rows, the [automatic validation split](#validation) reserves one conversation for validation. Use a larger dataset for your own training run.

### Messages column

The `messages` column has type `Array<Struct>`. Each cell contains one conversation in message order. Each message has a `type` and a field with the same name. For example, a user message stores its content in `user.content`.

The Python example above writes these messages for the delivery request. Fields with null values are omitted.

```json
[
  {
    "type": "system",
    "system": {
      "content": "Classify support requests as BILLING or DELIVERY. If the issue is unclear, ask a follow-up question."
    }
  },
  {
    "type": "user",
    "user": {
      "content": [{ "type": "text", "text": "My package went to the wrong address." }]
    }
  },
  {
    "type": "assistant",
    "assistant": {
      "content": [{ "type": "text", "text": "DELIVERY" }]
    }
  }
]
```

If your source uses `role` and `content` fields, convert each message with the Python helper for its role, such as `UserMessage.create`.

For a vision-capable model, `user.content` can also include image parts with `type` set to `image_url` and a base64 data URL in `image_url.url`. To include reasoning alongside an assistant response, use `assistant.reasoning_content`. For tool calls and their results, see [Create tool-calling conversations with Python](#create-tool-calling-conversations-with-python).

### Tool definitions column

If your conversations use tools, map **Tool definitions** to the `tools` column. Each cell is an `Array<Struct>` listing the functions available to the assistant in that conversation.

The weather tool in the next example takes one argument, `city`. Pass its parameter schema to `FunctionTool.create` as a Python dictionary. The helper stores the schema as a JSON string in `function.parameters`.

```json
[
  {
    "type": "function",
    "function": {
      "name": "get_current_weather",
      "description": "Get current weather for a city in degrees Celsius.",
      "parameters": "{\"additionalProperties\":false,\"properties\":{\"city\":{\"type\":\"string\"}},\"required\":[\"city\"],\"type\":\"object\"}"
    }
  }
]
```

The `messages` column records the call and its result. For a request about Paris, the assistant supplies `{"city": "Paris"}` as a JSON string in `function.arguments`. The tool reply uses the call's `id` as its `tool_call_id`. When you use the trained model, your application runs the requested tool and sends the result back to the model.

### Create tool-calling conversations with Python

This transform writes two conversations using fixed sample temperatures for Paris (18°C) and Berlin (12°C).

```python
import json

from transforms.api import Output, transform

from model_studio_lm_finetuning import (
    AssistantMessage,
    FunctionCall,
    FunctionTool,
    SystemMessage,
    ToolCall,
    ToolMessage,
    UserMessage,
)
from model_studio_lm_finetuning.sft import SFTDataset, SFTExample


@transform.using(output=Output("/your/project/datasets/sft_tool_calls"))
def compute(output):
    weather_tool = FunctionTool.create(
        "get_current_weather",
        description="Get current weather for a city in degrees Celsius.",
        parameters={
            "type": "object",
            "properties": {"city": {"type": "string"}},
            "required": ["city"],
            "additionalProperties": False,
        },
    )

    examples = []
    for city, temperature in [("Paris", 18), ("Berlin", 12)]:
        call = ToolCall(
            id=f"weather_{city.lower()}",
            function=FunctionCall(
                name=weather_tool.function.name,
                arguments=json.dumps({"city": city}),
            ),
        )
        reply = ToolMessage.create(
            json.dumps({"city": city, "temperature_celsius": temperature}),
            tool_call_id=call.id,
        )
        messages = [
            SystemMessage.create("Use the weather tool for current weather."),
            UserMessage.create(f"What's the weather in {city}?"),
            AssistantMessage.create(None, tool_calls=[call]),
            reply,
            AssistantMessage.create(f"It's currently {temperature}°C in {city}."),
        ]
        examples.append(SFTExample.create(messages, tools=[weather_tool]))

    SFTDataset.from_examples(examples).write_to_dataset(output)
```

In Model Studio, select **Conversations**. Map **Messages** to `messages` and **Tool definitions** to `tools`. For your own dataset, keep each tool call, its reply, and the assistant's answer in the same conversation.

## Run training

1. In your project, create a model studio. Choose **Fine-tune an existing language model**, then **Supervised fine-tuning (SFT)**. Create or select the output model.
2. Under **Inputs**, choose your [training data format](#prepare-training-data), select the dataset, and map its columns. If you have a separate [validation dataset](#validation), select it here. Otherwise, the trainer sets aside part of the training dataset for validation.
3. To continue from a model trained in another Model Studio run, select it as the **Starting model**. Training starts from that model's trained weights and uses its base model and **LoRA configuration**. For requirements, see [Chain training runs](/docs/foundry/model-studio/chain-training-runs/).
4. Under **Model selection** on the **Inputs** step, choose a **Base model** that supports your data, unless you selected a starting model. For examples containing images, choose a vision-capable model.
5. Under **Training configuration**, review the [training parameters](#parameters).
6. Under **Resource configuration**, select a GPU from your project's queue. Review the output model and select **Start training run**. In **Review configuration**, name this configuration version and select **Start training run**.
7. In **Recent training runs**, select the completed run. Select **View experiment** to see training and validation loss, or select the model name to open the version the run produced.

To evaluate the model in AIP, [deploy and register it from the model asset's main branch](/docs/foundry/aip/model-studio-backed-models/). Then [compare the base and fine-tuned models](/docs/foundry/model-studio/tutorial-fine-tune-a-language-model/#evaluate-the-model-in-a-workflow) on the same held-out examples.

## Resume an interrupted training run

By default, Model Studio automatically saves a checkpoint up to five times per epoch. To save less or more often, set **Checkpoint frequency** to **Every epoch** or **Every N steps**. To continue from a saved checkpoint, see [Resume training](/docs/foundry/model-studio/resume-training/).

## Parameters

| Setting | Default | What it controls |
| --- | --- | --- |
| **Model weight precision** | 16-bit | Use 8-bit or 4-bit weights to reduce the GPU memory needed to load the base model. |
| **Maximum sequence length (tokens)** | 2,048 | Token limit for a training sequence. Count the full conversation, including the assistant's response. Longer sequences require more GPU memory. |
| **Training epochs** | 1 | Number of passes through the training dataset. On a small dataset, extra passes can lead to overfitting. |
| **Learning rate** | 0.0002 | Sets the size of each update to the adapter weights. With a linear or cosine schedule, the rate decreases after warmup. |
| **Batch size per training device** | 4 | Number of sequences each GPU processes at once. Reduce this if a batch exceeds GPU memory. |
| **Gradient accumulation steps** | 2 | Number of batches each GPU processes before an optimizer update. With one GPU and the defaults, two full batches of four sequences contribute to one update. |
| **Training parallelism** | Automatic | How the trainer uses more than one GPU. Automatic splits the model across the GPUs. You can also choose **Distributed Data Parallel (DDP)** or **Fully Sharded Data Parallel (FSDP)**. [Compare the multi-GPU options.](/docs/foundry/model-studio/configuration-compute-resources/#train-language-models-on-multiple-gpus) |

### Low-rank adaptation

Under **LoRA configuration**, choose how to train the adapters. Low-rank adaptation (LoRA) keeps the base model's weights fixed and trains adapters in the layers you select.

| Setting | Default | What it controls |
| --- | --- | --- |
| **Target modules** | All linear layers | Adds adapters to all eligible linear layers. Choose **Attention only** to limit adapters to the attention projections. |
| **Rank** | 8 | A higher rank gives each adapter more trainable parameters and uses more GPU memory. |
| **Alpha** | 16 | Scales the adapter's contribution. At the same rank, a higher alpha gives the adapter more influence on the output. |

## Validation

The trainer measures validation loss on examples held out from training. To supply your own examples, select a **Validation dataset** under **Inputs**. Use the same format and mapped column names as the training dataset. If several examples come from the same support ticket, keep them all in one dataset.

If you leave **Validation dataset** empty, the trainer randomly selects whole conversations or prompt-response pairs. To reproduce the split, keep the dataset, its row order, and **Random seed** (default `42`) the same.

| Training examples before the split | Reserved for validation |
| --- | --- |
| 2 to 999 | 10% |
| 1,000 to 9,999 | 5% |
| 10,000 to 99,999 | 2% |
| 100,000 or more | 1% |

The trainer rounds fractional counts up. With 25 conversations, it trains on 22 and validates on 3. If you have only one training example, supply a separate validation dataset with at least one example.

By default, the trainer evaluates after each epoch and at the end of training.

## Related trainers

* If you have two responses to the same prompt and know which one you prefer, use the [direct preference optimization (DPO) trainer](/docs/foundry/model-studio/trainers-dpo/).
* If you can write a function that scores how well an agent completes a task on each attempt, use the [group relative policy optimization (GRPO) trainer](/docs/foundry/model-studio/trainers-grpo/).
