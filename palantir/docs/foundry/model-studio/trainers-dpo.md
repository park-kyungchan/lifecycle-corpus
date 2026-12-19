---
title: "Documentation | Model trainers > Direct preference optimization"
source_url: "https://www.palantir.com/docs/foundry/model-studio/trainers-dpo/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Direct preference optimization trainer

Direct preference optimization (DPO) trains a language model on pairs of responses to the same prompt: one you prefer and one you reject. Use DPO when you can say which of two responses is better, rather than only providing the response you want.

## Prerequisites

Before you begin, confirm that you have the following:

* Access to the trainer and a supported base model in Model Studio. Enrollment administrators choose which base models are available by enabling their [model families](/docs/foundry/aip/enable-aip-features/#enable-llms) in Control Panel.
* A project with an assigned GPU [resource queue](/docs/foundry/resource-management/resource-queues/). Review [GPU configuration](/docs/foundry/model-studio/configuration-compute-resources/#gpu) before starting training.
* The `model-studio-lm-finetuning` Python package in your environment to run the dataset examples. Contact Palantir Support if the package is unavailable.

## Prepare training data

Each row of the training dataset is one preference pair, with these columns:

* `prompt`: The conversation so far, shared by both responses.
* `chosen`: The preferred response.
* `rejected`: The rejected response.
* `tools`: Optional tool definitions available to both responses.

Store `prompt`, `chosen`, and `rejected` as typed `Array<Struct>` columns of messages, not as JSON strings. Messages and tool definitions use the same [message schema](/docs/foundry/model-studio/trainers-sft/#messages-column) and [tool definition schema](/docs/foundry/model-studio/trainers-sft/#tool-definitions-column) as the SFT trainer. If your source uses `role` and `content` fields, convert each message with the Python helper for its role, such as `UserMessage.create`.

`chosen` and `rejected` must each contain exactly one assistant message. Put earlier conversation turns, tool calls, tool results, and images in the shared `prompt`.

### Create a preference dataset with Python

Use a [Python transform](/docs/foundry/transforms-python/overview/). Replace the output path and sample pairs with examples from your task. Each example contains a shared `prompt`, a preferred `chosen` response, and a `rejected` response:

```python
from transforms.api import Output, transform

from model_studio_lm_finetuning import AssistantMessage, UserMessage
from model_studio_lm_finetuning.dpo import DPODataset, DPOExample


@transform.using(
    output=Output("/your/project/datasets/dpo_preferences"),
)
def compute(output):
    dataset = DPODataset.from_examples([
        DPOExample(
            prompt=[UserMessage.create("What's the capital of France?")],
            chosen=[AssistantMessage.create("Paris.")],
            rejected=[AssistantMessage.create("Berlin.")],
        ),
        DPOExample(
            prompt=[UserMessage.create("What's the capital of Spain?")],
            chosen=[AssistantMessage.create("Madrid.")],
            rejected=[AssistantMessage.create("Rome.")],
        ),
    ])

    dataset.write_to_dataset(output)
```

The output has two rows. With two pairs, the [automatic validation split](#validation) reserves one pair for validation. Use a larger, representative dataset for your own training run.

### Create tool-call preferences with Python

Preference pairs can compare tool calls as well as text responses. In this example, the preferred call uses the requested city and the rejected call uses the wrong city. Each response is one assistant message containing a tool call.

```python
import json

from transforms.api import Output, transform
from model_studio_lm_finetuning import (
    AssistantMessage,
    FunctionCall,
    FunctionTool,
    ToolCall,
    UserMessage,
)
from model_studio_lm_finetuning.dpo import DPODataset, DPOExample


@transform.using(
    output=Output("/your/project/datasets/dpo_tool_calls"),
)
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

    def weather_call(city):
        return AssistantMessage.create(
            None,
            tool_calls=[ToolCall(
                id="weather_001",
                function=FunctionCall(
                    name="get_current_weather",
                    arguments=json.dumps({"city": city}),
                ),
            )],
        )

    dataset = DPODataset.from_examples([
        DPOExample(
            prompt=[UserMessage.create(f"What's the weather in {city}?")],
            chosen=[weather_call(city)],
            rejected=[weather_call(wrong_city)],
            tools=[weather_tool],
        )
        for city, wrong_city in [("Paris", "Berlin"), ("Berlin", "Paris")]
    ])
    dataset.write_to_dataset(output)
```

The two responses are alternative continuations of the same prompt, so they can reuse a call ID. To compare answers given after a tool result instead, put the tool call and its result in the shared `prompt`, then provide one assistant answer in each response.

### Create image preference pairs with Python

To include an image, add an image part to a user message in the shared `prompt`. An image part has `type` set to `image_url` and stores the image in `image_url.url` as a base64-encoded data URL of the form `data:image/<format>;base64,<data>`. External image URLs are not supported.

This transform reads two PNG files from an input dataset, encodes each file's bytes as base64, and adds the image after the question text:

```python
import base64

from transforms.api import Input, Output, transform

from model_studio_lm_finetuning import AssistantMessage, ImagePart, ImageURL, UserMessage
from model_studio_lm_finetuning.dpo import DPODataset, DPOExample


@transform.using(
    photos=Input("/your/project/datasets/landmark_photos"),
    output=Output("/your/project/datasets/dpo_image_preferences"),
)
def compute(photos, output):
    def png_part(path):
        with photos.filesystem().open(path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode("ascii")
        return ImagePart(image_url=ImageURL(url=f"data:image/png;base64,{encoded}"))

    dataset = DPODataset.from_examples([
        DPOExample(
            prompt=[UserMessage.create(["Which city is this landmark in?", png_part(path)])],
            chosen=[AssistantMessage.create(f"{city}.")],
            rejected=[AssistantMessage.create(f"{wrong_city}.")],
        )
        for path, city, wrong_city in [
            ("eiffel_tower.png", "Paris", "Berlin"),
            ("brandenburg_gate.png", "Berlin", "Paris"),
        ]
    ])
    dataset.write_to_dataset(output)
```

`UserMessage.create` accepts a list of text and image parts and keeps them in order. For other image formats, use the matching type in the data URL, such as `data:image/jpeg;base64,` for JPEG files. Image inputs require a vision-capable base model.

## Run training

1. In your project, create a model studio. Choose **Fine-tune an existing language model**, then **Direct preference optimization (DPO)**. Create or select the output model.
2. Under **Inputs**, choose **Preference pairs** and select your **Training dataset**. Map **Prompt** to `prompt`, **Preferred response** to `chosen`, and **Rejected response** to `rejected`. If your pairs use tools, map **Tool definitions** to `tools`. If you have a separate [validation dataset](#validation), select it here.
3. To continue from a model trained in another Model Studio run, such as an SFT run, select it as the **Starting model**. Training starts from that model's trained weights and uses its base model and **LoRA configuration**. For requirements, see [Chain training runs](/docs/foundry/model-studio/chain-training-runs/).
4. Under **Model selection** on the **Inputs** step, choose a **Base model** that supports your data, unless you selected a starting model. For prompts that contain images, choose a vision-capable model.
5. Under **Training configuration**, review the [training parameters](#parameters).
6. Under **Resource configuration**, select a GPU from your project's queue. Review the output model and select **Start training run**. In **Review configuration**, name this configuration version and select **Start training run**.

## Resume an interrupted training run

By default, Model Studio automatically saves a checkpoint up to five times per epoch. To save less or more often, set **Checkpoint frequency** to **Every epoch** or **Every N steps**. To continue from a saved checkpoint, see [Resume training](/docs/foundry/model-studio/resume-training/).

## Parameters

| Setting | Default | What it controls |
| --- | --- | --- |
| **DPO beta** | 0.1 | How closely the trained model stays to the model it started from. Higher values keep it closer; lower values let it move further toward your preferences. |
| **Model weight precision** | 16-bit | Use 8-bit or 4-bit weights to reduce the GPU memory needed to load the base model. |
| **Maximum sequence length (tokens)** | 2,048 | Token limit for the shared prompt combined with each response. Images in the prompt count toward the limit. If a response does not fit, the trainer cuts off its end. Training fails if the prompt alone fills the limit. |
| **Training epochs** | 1 | Number of passes through the training dataset. |
| **Learning rate** | 0.000005 | Sets the size of each update to the adapter weights. |
| **Batch size per training device** | 4 | Number of preference pairs each GPU processes in one pass. Reduce this if a batch exceeds GPU memory. |
| **Gradient accumulation steps** | 2 | Number of batches each GPU processes before an optimizer update. With one GPU and the defaults, two batches of four pairs contribute to one update. |
| **Optimizer** | 8-bit AdamW | Chooses the algorithm that updates the adapter weights. The default stores optimizer state in 8-bit precision to reduce memory use. |
| **Learning rate scheduler** | Linear | After warmup, the linear schedule decreases the learning rate at a constant rate. You can also choose **Cosine** or **Constant**. |
| **Warmup steps** | 5 | Number of optimizer updates over which the learning rate increases from zero to the configured rate. Set to 0 to skip warmup. The constant scheduler ignores this setting. |
| **Weight decay** | 0.001 | Controls how strongly the optimizer shrinks weights during training. Set to 0 to disable weight decay. |
| **Maximum gradient norm** | 1.0 | If the gradient norm exceeds this value, the trainer scales down the gradients before updating the weights. |
| **Training parallelism** | Automatic | How the trainer uses more than one GPU. Automatic splits the model across the GPUs. You can also choose **Distributed Data Parallel (DDP)** or **Fully Sharded Data Parallel (FSDP)**. [Compare the multi-GPU options.](/docs/foundry/model-studio/configuration-compute-resources/#train-language-models-on-multiple-gpus) |

### Low-rank adaptation

Under **LoRA configuration**, choose how to train the adapters. Low-rank adaptation (LoRA) keeps the base model's weights fixed and trains adapters in the layers you select.

| Setting | Default | What it controls |
| --- | --- | --- |
| **Target modules** | All linear layers | Adds adapters to all eligible linear layers. Choose **Attention only** to limit adapters to the attention projections. |
| **Rank** | 8 | A higher rank gives each adapter more trainable parameters and uses more GPU memory. |
| **Alpha** | 16 | Scales the adapter's contribution. At the same rank, a higher alpha gives the adapter more influence on the output. |

## Validation

The trainer evaluates on preference pairs held out from training. To supply your own pairs, select a **Validation dataset** under **Inputs**. Use the same columns as the training dataset, and keep its pairs separate from your training data.

If you leave **Validation dataset** empty, the trainer randomly reserves whole pairs. To reproduce the split, keep the dataset, its row order, and **Random seed** (default `42`) the same.

| Training pairs before the split | Reserved for validation |
| --- | --- |
| 2 to 999 | 10% |
| 1,000 to 9,999 | 5% |
| 10,000 to 99,999 | 2% |
| 100,000 or more | 1% |

The trainer rounds fractional counts up. If you have only one training pair, supply a separate validation dataset with at least one pair. If several pairs come from the same conversation, provide your own split so that the conversation does not appear in both datasets.

By default, the trainer evaluates after each epoch and at the end of training.

## Evaluate and register the model

In **Recent training runs**, select the completed run, then select **View experiment**. The experiment records loss and two preference metrics for training (`train/`) and validation (`eval/`) pairs:

* `rewards/accuracies`: The fraction of pairs in which training has shifted the model toward the preferred response more than toward the rejected one, compared with the model at the start of training.
* `rewards/margins`: The average size of that difference.

To evaluate the model in AIP, [deploy and register it from the model asset's main branch](/docs/foundry/aip/model-studio-backed-models/). Then [compare the base and fine-tuned models](/docs/foundry/model-studio/tutorial-fine-tune-a-language-model/#evaluate-the-model-in-a-workflow) on prompts held out from training.

## Related trainers

* If you have only the responses you want the model to produce, use the [SFT trainer](/docs/foundry/model-studio/trainers-sft/).
* If you can score how well an agent completes a task on each attempt, use the [GRPO trainer](/docs/foundry/model-studio/trainers-grpo/).
