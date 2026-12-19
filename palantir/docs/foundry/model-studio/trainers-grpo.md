---
title: "Documentation | Model trainers > Group relative policy optimization"
source_url: "https://www.palantir.com/docs/foundry/model-studio/trainers-grpo/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Group relative policy optimization trainer

Choose group relative policy optimization (GRPO) when you can measure whether an agent succeeds at a task. The trainer runs several attempts from the same starting condition, scores each rollout, and uses the relative rewards in the group to improve the model.

You provide three inputs: a pro-code agent built with the [Agent SDK](/docs/foundry/agent-sdk/overview/), a dataset of **agent starting conditions**, and a **scoring function**. You do not need to supply a target response or a chosen/rejected pair for every row.

## Prerequisites

Before you begin, confirm that you have the following:

* Access to the trainer and a supported base model in Model Studio. Enrollment administrators choose which base models are available by enabling their [model families](/docs/foundry/aip/enable-aip-features/#enable-llms) in Control Panel.
* A project with an assigned GPU [resource queue](/docs/foundry/resource-management/resource-queues/). Review [GPU configuration](/docs/foundry/model-studio/configuration-compute-resources/#gpu) before starting training.
* The `model-studio-lm-finetuning` Python package in your environment to run the dataset examples. Contact Palantir Support if the package is unavailable.

## Prepare your agent

Use a pro-code agent built with the [Agent SDK](/docs/foundry/agent-sdk/overview/) that can perform the task you want to improve. Start with the [Agent SDK getting started guide](/docs/foundry/agent-sdk/getting-started/) if you do not already have one. Make the agent available for selection in Model Studio and verify its instructions, tools, and starting arguments before training.

If the published agent function's security scope includes one Ontology, the trainer creates a separate [Ontology scenario](/docs/foundry/ontology/overview-ontology-scenario/) for each rollout. Edits made through the agent's scenario client stay in that scenario. To grade those edits, [read the rollout's scenario in the scorer](#score-ontology-edits-in-the-rollouts-scenario). If the scope omits the Ontology, the agent runs without a scenario. If the scope includes more than one Ontology, training fails during setup.

The city-name example uses a message-only starting condition with empty session arguments. For tasks that edit Ontology objects, the optional reset recipe adds session arguments and a startup Action.

## Create the agent input dataset

Use `model-studio-lm-finetuning` in a [Python transform](/docs/foundry/transforms-python/overview/). Each row describes one task that the trainer will attempt multiple times:

```python
from transforms.api import Output, transform

from model_studio_lm_finetuning import UserMessage
from model_studio_lm_finetuning.rl import (
    AgentEngineGRPODataset,
    AgentEngineGRPOInput,
    AgentMessageStart,
)


@transform.using(
    output=Output("/your/project/datasets/grpo_agent_inputs"),
)
def compute(output):
    dataset = AgentEngineGRPODataset.from_inputs([
        AgentEngineGRPOInput(
            start=AgentMessageStart(
                user_message=UserMessage.create(
                    f"What is the capital of {country}? "
                    "Return only the city name, without punctuation."
                ),
            ),
            metadata={"expected_answer": capital},
        )
        for country, capital in [("France", "Paris"), ("Germany", "Berlin")]
    ])

    dataset.write_to_dataset(output)
```

Replace the output path and sample tasks with your own. Two starting inputs allow an automatic validation split; use a larger set of representative tasks for meaningful training and evaluation.

The helper writes a structured `start` column and a `metadata` column containing a JSON-encoded object. In Model Studio, map **Agent start** to `start` and **Scoring metadata** to `metadata`.

Metadata is passed to the reward function as `rollout.metadata`. Use it for expected outcomes or other grading context; it is separate from the starting message sent to the agent.

### Choose a starting condition

Choose the starting condition that matches your task:

* `AgentMessageStart(user_message=...)`: Create a session with empty arguments, then send the user message.
* `AgentSessionStart(create_session_args={...})`: Create a session with arguments and let the agent's startup behavior drive execution.
* `AgentSessionAndMessageStart(create_session_args={...}, user_message=...)`: Create a session with arguments, then send a user message.

Import these types from `model_studio_lm_finetuning.rl`. Pass session arguments and metadata as Python dictionaries; the dataset helper handles their JSON serialization.

## Reset Ontology state between attempts

If your agent edits Ontology objects, each attempt needs the same starting conditions. For example, an agent that resolves a ticket should start with an open ticket every time. If the ticket is already resolved in the base Ontology, a fresh scenario also starts with a resolved ticket. The city-name example above does not edit objects and needs no reset.

If your task needs a specific baseline, pass a custom `resetOntologyState` argument from the training dataset. Your agent can use it at session startup to run an Action that prepares the ticket in the rollout's scenario before the model starts.

### Add a startup reset to the agent

In the TypeScript Agent SDK template, `createSession` is synchronous. Run the Action in a context-item effect, and keep that item pending until the Action finishes. This blocks model generation even if the initial user message arrives while setup is running.

Add this helper to your agent project. `resetTrainingCase` is an **example Action you implement and import through your generated Ontology SDK**. Its `caseId` and `workspaceId` parameters identify the baseline and session-specific working objects. Replace the SDK import and Action name with your own.

```typescript
// resetState.ts
import { getClient } from "@palantir/agents-core";
import {
  RenderResult,
  zodContextItem,
  zodContextItemEffect,
  zodContextItemEvent,
} from "@palantir/agents";
import { resetTrainingCase } from "@ontology/sdk";
import { z } from "zod";

const ResetFinished = zodContextItemEvent("reset-finished", z.object({}));

const ResetEffect = zodContextItemEffect(
  "reset-training-state",
  z.object({ caseId: z.string(), workspaceId: z.string() }),
  [ResetFinished],
  async ({ caseId, workspaceId }, dispatchEvent) => {
    await getClient()(resetTrainingCase).applyAction({ caseId, workspaceId });
    dispatchEvent(ResetFinished.create({}));
  },
);

export const ResetState = zodContextItem({
  type: "training-state-reset",
  dataSchema: z.object({ ready: z.boolean() }),
  createArgsSchema: z.object({
    caseId: z.string(),
    workspaceId: z.string(),
    resetOntologyState: z.boolean(),
  }),
  eventDefinitions: [ResetFinished],
  effectDefinitions: [ResetEffect],
  create: ({ caseId, workspaceId, resetOntologyState }) => ({
    data: { ready: !resetOntologyState },
    effects: resetOntologyState
      ? [ResetEffect.create({ caseId, workspaceId })]
      : [],
  }),
  handleEvent: () => ({ data: { ready: true } }),
  render: ({ ready }) =>
    ready ? RenderResult.ready([]) : RenderResult.pending(),
});
```

The completion event is sent only after the Action succeeds. If the Action fails, the item stays pending and the model cannot continue against partially reset state. Make sure the Action's completion means the baseline is ready to read; if your setup has asynchronous follow-up work, wait for that before sending `ResetFinished`.

Wire the helper into your existing agent. This example uses the template's model alias. Keep your model configuration and task tools; `createTaskTools(workspaceId)` below represents your own helper that binds every task read and write to the session's working objects.

```typescript
// myAgent.ts
import { Aliases } from "@osdk/functions";
import {
  createContextItem,
  defineAgent,
  openAi,
  setContextItemOrder,
} from "@palantir/agents";
import { z } from "zod";
import { ResetState } from "./resetState";
import { createTaskTools } from "./taskTools";

export default defineAgent({
  locator: Aliases.custom("myAgent"),
  model: openAi({
    modelRid: Aliases.model("model").rid,
    modelSettings: {},
  }),
  agentStateSchema: z.object({ workspaceId: z.string() }),
  createSessionArgsSchema: z.object({
    caseId: z.string(),
    resetOntologyState: z.boolean().optional(),
  }),
  contextItemDefinitions: [ResetState],
  createSession: (args, { sessionId }) => ({
    agentState: { workspaceId: sessionId },
    stateUpdates: [
      createContextItem(ResetState, "initial-reset", {
        caseId: args.caseId,
        workspaceId: sessionId,
        resetOntologyState: args.resetOntologyState === true,
      }),
      setContextItemOrder(["initial-reset"]),
    ],
  }),
  tools: ({ workspaceId }) => createTaskTools(workspaceId),
});
```

Include your task tools' context-item definitions alongside `ResetState`. If your agent already creates context items at startup, preserve them and include the reset item in the context order. Keep it there until setup is complete. With the flag omitted or `false`, this helper skips the reset Action.

### Pass the reset flag from your dataset

Use `AgentSessionAndMessageStart` to pass session arguments and then send the task. The argument names match `createSessionArgsSchema` exactly. Each repeated attempt gets its own session ID, so the agent derives `workspaceId` at runtime.

```python
from transforms.api import Output, transform

from model_studio_lm_finetuning import UserMessage
from model_studio_lm_finetuning.rl import (
    AgentEngineGRPODataset,
    AgentEngineGRPOInput,
    AgentSessionAndMessageStart,
)


@transform.using(
    output=Output("/your/project/datasets/grpo_stateful_inputs"),
)
def compute(output):
    dataset = AgentEngineGRPODataset.from_inputs([
        AgentEngineGRPOInput(
            start=AgentSessionAndMessageStart(
                create_session_args={
                    "caseId": case_id,
                    "resetOntologyState": True,
                },
                user_message=UserMessage.create(
                    "Resolve the ticket in your assigned workspace. "
                    "Use the task tools to inspect and update it."
                ),
            ),
            metadata={
                "case_id": case_id,
                "expected_status": "resolved",
            },
        )
        for case_id in ["ticket-case-001", "ticket-case-002"]
    ])

    dataset.write_to_dataset(output)
```

Provide baselines for both example case IDs, or replace them with your own. Map **Agent start** to `start` and **Scoring metadata** to `metadata`, as with the basic dataset.

Use a task-specific scorer that checks the working ticket's final state. Make the workspace ID available in the agent's tool results or trace so the scorer can identify it. The `case_id` identifies only the baseline, and metadata does not automatically receive the generated session ID. The city-name exact-match scorer below is for the earlier text-only example.

## Define a reward function

In your [Python Functions environment](/docs/foundry/functions/python-getting-started/), use `@reward_function` from `model-studio-lm-finetuning` to expose a scorer that accepts a `Rollout` and returns a `ScoringResult`. Higher scores should mean better outcomes for your task.

The following scorer grades the [city-name dataset](#create-the-agent-input-dataset):

```python
from model_studio_lm_finetuning.rl import (
    Metric,
    Rollout,
    ScoringResult,
    reward_function,
)


@reward_function
def score_answer(rollout: Rollout) -> ScoringResult:
    expected = rollout.metadata.get("expected_answer")
    if not isinstance(expected, str) or not expected.strip():
        raise ValueError("Each input needs a nonempty expected_answer")

    reply = rollout.trace.last_reply or ""
    matched = reply.strip().casefold() == expected.strip().casefold()
    return ScoringResult(
        score=1.0 if matched else 0.0,
        metrics=[Metric(name="exact_match", value=float(matched))],
    )
```

Publish the function in Foundry and select it as the training run's **Reward function**. The decorator handles the request and response serialization; do not add a second Functions decorator around it.

This exact-match example is appropriate for the narrow city-name task. For your own task, score the outcome you actually want, test the scorer on successful and unsuccessful attempts, and ensure its numeric scores and metrics are finite. A reward that gives every attempt the same score cannot distinguish better behavior.

### Inspect the right evidence

`rollout.trace.last_reply` returns the last delivered generated text, excluding reasoning and tool calls. Use the execution trace when you need to inspect tool use or intermediate steps; the final conversation context alone may not contain the full execution history. `rollout.stop_reason` can help distinguish completed attempts from attempts stopped by a limit.

### Score Ontology edits in the rollout's scenario

The reward function runs outside the agent's scenario. To score an Ontology edit, attach your Python Ontology SDK client to the existing scenario using `rollout.scenario_rid`. A read through the base client can return an open ticket even after the agent resolved it in its scenario.

For a task that updates an existing ticket, include its primary key in the row's scoring metadata, for example `{"ticket_id": "ticket-001"}`. The scorer below uses a [generated Python Ontology SDK](/docs/foundry/functions/python-functions-on-objects/#generate-a-python-ontology-sdk) that includes the `Ticket` object type and its `status` property. Substitute the package, object, and property names from your own SDK.

```python
from foundry_sdk_runtime import AllowBetaFeatures
from model_studio_lm_finetuning.rl import Rollout, ScoringResult, reward_function
from ontology_sdk import FoundryClient, ScenarioClient


@reward_function
def score_ticket(rollout: Rollout) -> ScoringResult:
    if rollout.scenario_rid is None:
        raise ValueError("Scoring ticket edits requires a rollout scenario RID.")
    ticket_id = rollout.metadata.get("ticket_id")
    if not isinstance(ticket_id, str) or not ticket_id:
        raise ValueError("Scoring metadata must include a ticket_id.")

    with AllowBetaFeatures():
        scenario = ScenarioClient(FoundryClient(), scenario_rid=rollout.scenario_rid)
        ticket = scenario.ontology.objects.Ticket.get(ticket_id)
        return ScoringResult(score=1.0 if ticket.status == "resolved" else 0.0)
```

If your reset Action creates a working ticket for each session, read that ticket's primary key from the tool result in the rollout trace. For a groupwise scorer, attach a client to each rollout's own `scenario_rid` before reading its ticket. See [Use scenarios with the Python OSDK](/docs/foundry/ontology/osdk-scenario/#python-osdk) for SDK version requirements.

### Score a group together

Use `@reward_function(mode="groupwise")` when your scorer needs to see all attempts together. The function takes `list[Rollout]` for one starting condition and must return one `ScoringResult` per rollout in the same order. Ties are allowed. Pointwise scoring is sufficient when each attempt can be graded independently; GRPO still compares the resulting rewards within each group.

Here is the same city-name scorer as a groupwise function. It receives all attempts together, so you can also adapt it to a rubric that compares attempts before assigning scores.

```python
from model_studio_lm_finetuning.rl import (
    Metric,
    Rollout,
    ScoringResult,
    reward_function,
)


@reward_function(mode="groupwise")
def score_answer_group(rollouts: list[Rollout]) -> list[ScoringResult]:
    results = []
    for rollout in rollouts:
        expected = rollout.metadata.get("expected_answer")
        if not isinstance(expected, str) or not expected.strip():
            raise ValueError("Each input needs a nonempty expected_answer")

        reply = rollout.trace.last_reply or ""
        matched = reply.strip().casefold() == expected.strip().casefold()
        results.append(ScoringResult(
            score=1.0 if matched else 0.0,
            metrics=[Metric(name="exact_match", value=float(matched))],
        ))

    # Preserve input order, including when multiple attempts tie.
    return results
```

Publish this function and select it as the run's **Reward function** to use the groupwise version.

## Run training

Follow these steps to train your model:

1. In your project, create a model studio. Choose **Fine-tune an existing language model**, then **Group relative policy optimization (GRPO)**. Create or select the output model.
2. Under **Inputs**, choose **Pro-code agent** under **Training inputs**. Select your **Training dataset** and map **Agent start** to `start` and **Scoring metadata** to `metadata`. Select a separate **Validation dataset** with the same columns, or leave it unset to use the [automatic validation split](#validation).
3. Select the **Agent** and your published **Reward function**.
4. To continue from a model trained in another Model Studio run, such as an SFT run, select it as the **Starting model**. Training starts from that model's trained weights and uses its base model and **LoRA configuration**. For requirements, see [Chain training runs](/docs/foundry/model-studio/chain-training-runs/).
5. Under **Model selection** on the **Inputs** step, choose a supported **Base model**, unless you selected a starting model.
6. Under **Training configuration**, review the [training parameters](#parameters). Choose the rollout mode before setting rollout limits.
7. Under **Resource configuration**, configure the required GPUs. Select **Start training run**. In **Review configuration**, name this configuration version and select **Start training run**.
8. Start with a small run. Inspect rewards, scorer metrics, rollout stop reasons, and training logs before scaling up. Evaluate the output model on tasks held out from training.

Validation generates and scores complete rollout groups on held-out agent inputs without updating model weights. It runs the agent and its tools, so it takes additional time and needs the same state isolation and reset behavior as training. Include `resetOntologyState` in stateful validation inputs too.

After a successful run, [register the fine-tuned language model in AIP](/docs/foundry/aip/model-studio-backed-models/).

## Resume an interrupted training run

By default, Model Studio automatically saves a checkpoint up to five times per epoch. To save less or more often, set **Checkpoint frequency** to **Every epoch** or **Every N steps**. To continue from a saved checkpoint, see [Resume training](/docs/foundry/model-studio/resume-training/).

## Parameters

| Setting | Default | What it controls |
| --- | --- | --- |
| **Model weight precision** | 16-bit | With shared GPUs, choose 4-bit weights to reduce the memory needed to load the base model. Dedicated generation and FSDP require 16-bit weights. |
| **Maximum sequence length (tokens)** | 2,048 | Token limit for the full context, including agent instructions, tool definitions, messages, model responses, and tool results. Longer sequences require more GPU memory. |
| **Training epochs** | 3 | Number of passes through the agent input dataset. The trainer generates new rollouts on each pass. |
| **Maximum optimizer steps** | Unset | Set a positive value to train for that many optimizer updates. This overrides the epoch count. |
| **Learning rate** | 0.00001 | Sets the size of each update to the adapter weights. Lower values make smaller changes in response to rollout rewards. |
| **Batch size per training device** | 4 | Number of rollouts each training GPU processes in one pass. Reduce this if a batch exceeds GPU memory. |
| **Gradient accumulation steps** | 2 | Number of batches each training GPU processes before an optimizer update. Increase this to combine more rollouts in one update while keeping the per-pass batch small. |
| **Optimizer** | 8-bit AdamW | Chooses the algorithm that updates the adapter weights. The default stores optimizer state in 8-bit precision to reduce memory use. |
| **Learning rate scheduler** | Linear | After warmup, the linear schedule decreases the learning rate at a constant rate. You can also choose **Cosine** or **Constant**. |
| **Warmup steps** | 5 | Number of optimizer updates over which the learning rate increases from zero to the configured rate. Set to 0 to skip warmup. The constant scheduler ignores this setting. |
| **Weight decay** | 0.001 | Controls how strongly the optimizer shrinks weights during training. Set to 0 to disable weight decay. |
| **Maximum gradient norm** | 1.0 | If the gradient norm exceeds this value, the trainer scales down the gradients before updating the weights. |

### Low-rank adaptation

Under **LoRA configuration**, choose which layers to adapt. Low-rank adaptation (LoRA) trains the adapters and keeps the base model's weights fixed.

| Setting | Default | What it controls |
| --- | --- | --- |
| **Target modules** | All linear layers | Adds adapters to all eligible linear layers. Choose **Attention only** to limit adapters to the attention projections. |
| **Rank** | 8 | A higher rank gives each adapter more trainable parameters and uses more GPU memory. |
| **Alpha** | 16 | Scales the adapter's contribution. At the same rank, a higher alpha gives the adapter more influence on the output. |

### Rollout and token limits

Under **Rollout configuration**, choose **Synchronous** or **Asynchronous** before editing rollout limits. Switching modes restores the selected mode's defaults, including concurrency, token limits, and timeouts.

| Setting | Default | What it controls |
| --- | --- | --- |
| **Rollout configuration** | Synchronous | Synchronous rollouts finish each generation batch before training. Asynchronous rollouts generate and score groups while training on completed groups. Asynchronous mode requires **Dedicated GPUs** under **Generation configuration** and 16-bit model weights. |
| **Rollouts per agent input** | 2 | Number of independent attempts the trainer scores and compares for one starting input. Each group needs at least two attempts. |
| **Maximum concurrent agents** | 4 synchronous, 64 asynchronous | Limits concurrent agents per training GPU. Synchronous mode applies the limit within the current generation batch; asynchronous mode applies it across prompts. Dedicated rollout GPUs batch the agents' model requests. Waiting for generation counts toward each agent's rollout timeout. |
| **Maximum policy staleness (optimizer steps)** | 4 in asynchronous mode | Regenerates a group if its oldest sampled turn is more than this many optimizer updates behind the current model. Accepts 0 through 8. Set to 0 to train only on groups sampled with the current weights. |
| **Maximum generated tokens per rollout** | 1,024 | Total tokens the model can generate across all turns, including reasoning and tool calls. Tool results count only toward the sequence length. Set this below **Maximum sequence length (tokens)** to leave room for the input. |
| **Maximum generated tokens per turn** | Unset | Caps a single model response. When unset, a turn can use the remaining rollout budget and sequence capacity. A per-turn limit must fit within the rollout budget. |
| **Maximum model calls per rollout** | 4 | Limits how many times the agent can call the model in one attempt. A single model call can request multiple tool executions. |
| **Rollout timeout (seconds)** | 600 | Time allowed for one attempt, including startup, tool calls, generation, and time waiting for generation. A timeout fails the run. Higher concurrency can increase wait time. |

In asynchronous mode, higher policy staleness reserves more rollout GPU memory. Faster groups can enter training updates sooner. A slow group can become stale repeatedly, so a run that ends early may train on fewer slow prompts.

### Resource sizing

| Setting | Default | What it controls |
| --- | --- | --- |
| **Training parallelism** | Automatic | Automatic and **Distributed Data Parallel (DDP)** keep a full copy of the model on each training GPU. **Fully Sharded Data Parallel (FSDP)** splits the model across them. [Compare the multi-GPU options.](/docs/foundry/model-studio/configuration-compute-resources/#train-language-models-on-multiple-gpus) |
| **Generation configuration** | Shared GPUs | Generates agent responses on the training GPUs. Choose **Dedicated GPUs** to reserve separate GPUs for generation. Synchronous rollouts support either placement; asynchronous rollouts require dedicated GPUs. |
| **Rollout GPUs** | 1 with dedicated GPUs | Number of GPUs reserved for generation when you select **Dedicated GPUs**. Leave at least one GPU for training, or two with FSDP. |
| **Generation GPU memory fraction** | 0.3 shared, 0.9 dedicated | Fraction of each generation GPU's memory reserved for generating responses. On shared GPUs, increasing this leaves less memory for training. |

To calculate the number of rollouts per optimizer update, multiply **Batch size per training device** by **Gradient accumulation steps** and by the number of training GPUs. Exclude dedicated rollout GPUs from the count. The result must be divisible by **Rollouts per agent input** so that each update contains complete reward groups.

With one training GPU, the defaults give 8 rollouts per update (4 rollouts per batch × 2 batches). The trainer compares their rewards in 4 groups of 2.

## Validation

The trainer evaluates on held-out examples during training. Select a **Validation dataset** with the same format and column names as the training dataset, or leave it unset for an automatic split. An explicit validation dataset is used as supplied, so keep its examples separate from your training data.

The automatic split reserves whole examples using **Random seed** (default `42`).

| Training examples before the split | Reserved for validation |
| --- | --- |
| 2 to 999 | 10% |
| 1,000 to 9,999 | 5% |
| 10,000 to 99,999 | 2% |
| 100,000 or more | 1% |

The held-out count is rounded up. Automatic splitting requires at least two examples; a one-example training dataset needs a separate, nonempty validation dataset. For related examples that must stay together, provide your own split so the same task or conversation does not appear in both sets.

By default, the trainer evaluates after each epoch. If you set a positive **Maximum optimizer steps**, the trainer chooses an interval for at most five scheduled evaluations. Validation also runs at the end of training.

## Related trainers

* If you have only the responses you want the model to produce, use the [SFT trainer](/docs/foundry/model-studio/trainers-sft/).
* If you have two responses to the same prompt and know which one you prefer, use the [DPO trainer](/docs/foundry/model-studio/trainers-dpo/).
