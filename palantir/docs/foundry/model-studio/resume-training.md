---
title: "Documentation | Model Studio > Resume training"
source_url: "https://www.palantir.com/docs/foundry/model-studio/resume-training/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Resume training

Model Studio can resume interrupted or incomplete [supervised fine-tuning (SFT)](/docs/foundry/model-studio/trainers-sft/), [direct preference optimization (DPO)](/docs/foundry/model-studio/trainers-dpo/), and [group relative policy optimization (GRPO)](/docs/foundry/model-studio/trainers-grpo/) runs on NVIDIA GPUs.

A checkpoint contains the trainable weights and training state needed to resume a run. By default, Model Studio automatically saves a checkpoint up to five times per epoch. To save less or more often, set **Checkpoint frequency** to **Every epoch** or **Every N steps**.

:::callout{theme="warning" title="Keep input data unchanged"}
Resuming restores the saved training state but reads the input datasets again. Keep your training and validation data unchanged between the original run and any resumed runs. Changes to either dataset can affect the resumed training and its results.
:::

To resume a failed or canceled run:

1. Open the model studio and select the interrupted run in **Recent training runs**.
2. Open the **Checkpoints** tab in the run details.
3. Select **Resume** for the latest available checkpoint.

**Resume** is unavailable when the latest checkpoint has expired or when the selected run does not use the latest configuration version. Resume uses the current branch and model configuration.

Resuming creates a new training run and leaves the original run in the history. Training continues from the saved progress, so any work completed after the checkpoint must be repeated. For example, resuming from a checkpoint saved at step 40 continues training with step 41.

For GRPO, resuming restores training state but does not revert external Ontology state or side effects from tool calls. If your agent changes Ontology state, use the [GRPO reset workflow](/docs/foundry/model-studio/trainers-grpo/#reset-ontology-state-between-attempts) to restore the required starting state between attempts.

If the run has no usable latest checkpoint, start a new training run.
