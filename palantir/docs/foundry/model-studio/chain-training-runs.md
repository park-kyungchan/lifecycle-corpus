---
title: "Documentation | Model Studio > Chain training runs"
source_url: "https://www.palantir.com/docs/foundry/model-studio/chain-training-runs/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Chain training runs

Chain Model Studio training runs to keep fine-tuning a language model that an earlier run trained. For example, train a model on the responses you want with [supervised fine-tuning (SFT)](/docs/foundry/model-studio/trainers-sft/). Then refine it on preference pairs with [direct preference optimization (DPO)](/docs/foundry/model-studio/trainers-dpo/) or on scored agent attempts with [group relative policy optimization (GRPO)](/docs/foundry/model-studio/trainers-grpo/). Each stage of the chain is its own model studio, with its own trainer, datasets, and training parameters.

Chain training runs in the following cases:

* **Combine training methods:** Your model needs more than one training method, such as SFT followed by DPO or GRPO.
* **Split training into stages:** You want to train on separate datasets or curriculum stages, so you can retrain one stage when its data changes without repeating the stages before it.

To chain runs, select the earlier stage's output model as the **Starting model** of the next model studio.

## How chaining works

A chained run loads the [low-rank adaptation (LoRA)](/docs/foundry/model-studio/trainers-sft/#low-rank-adaptation) adapters that the starting model's run trained and continues training them on the new data. It does not add new adapters to the base model.

The run uses the starting model's base model and LoRA configuration. When you select a starting model, Model Studio hides **Base model** and **LoRA configuration**, including **Target modules**, **Rank**, and **Alpha**, and shows `Inherited from the starting model` instead. Set the other training parameters for the current run.

You can chain any combination of the SFT, DPO, and GRPO trainers, including two runs of the same trainer. With DPO, **DPO beta** controls how closely the trained model stays to the starting model, not to the untuned base model.

The run produces a new version of its output model, containing the updated LoRA adapters for the inherited base model. [Deploy and register it](/docs/foundry/aip/model-studio-backed-models/) the same way as any other fine-tuned model.

## Choose a starting model

Select the starting model on the **Inputs** step of the configuration wizard.

![The Inputs step with an SFT model selected as the optional starting model, and the base model inherited from it under Model selection.](/docs/resources/foundry/model-studio/model-studio-starting-model-highlighted.png)

The starting model must meet the following requirements:

* **Trained by a supported trainer:** The model's latest successful version must come from a Model Studio SFT, DPO, or GRPO run, or be promoted into the model from such a run.
* **Has a successful version:** The model must have at least one successful version on the model studio's branch or on `main`.

The starting model can be in another project. If your project does not already reference it, selecting it adds a [reference](/docs/foundry/security/projects-and-roles/#references) to it.

## Starting model versions

The configuration stores the starting model, not one of its versions. Each training run uses the latest successful version of the starting model when the run starts. On a [global branch](/docs/foundry/model-studio/branching/), the run uses the latest successful version on that branch, or on `main` if the branch has none.

When the earlier stage produces a new version, the next run of the chained model studio continues from that version. It also inherits that version's base model and LoRA configuration. If the earlier stage changes its base model, check that the chained stage's data and **Resource configuration** still fit the new model. For example, a dataset with images requires a vision-capable base model.

To check which version a run trained from, select the run in **Recent training runs** and open the **Inputs** tab in the [sidebar](/docs/foundry/model-studio/navigation/#sidebar). After a successful run, the starting model card under **Input models** shows the **Model version** used.

![The Model Studio home page with a training run selected, and the starting model and the version the run used under Input models in the sidebar.](/docs/resources/foundry/model-studio/model-studio-run-input-models-highlighted.png)

## Run a chained training run

Follow the steps below to configure a model studio that continues training from an earlier stage's output model:

1. In your project, create a model studio. Choose **Fine-tune an existing language model**, then choose the trainer for this stage.
2. Under **Inputs**, configure the trainer's datasets as described on its trainer page. Then, under **Starting model**, select **Choose model** and select the earlier stage's output model. **Base model**, under **Model selection**, is inherited from the starting model.
3. Under **Training configuration**, review the training parameters for this stage. **LoRA configuration** is inherited from the starting model.
4. Under **Resource configuration**, select GPUs that can hold the inherited base model at the selected **Model weight precision**. Review the output model and select **Start training run**. In **Review configuration**, name this configuration version and select **Start training run**.
