---
title: "Documentation | Bring your own model > Models fine-tuned in Model Studio"
source_url: "https://www.palantir.com/docs/foundry/aip/model-studio-backed-models/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Register a model fine-tuned in Model Studio

Register a fine-tuned language model to make it available in the AIP model selector. AIP supports registration from the model asset's **main branch** only. The direct live deployment on that branch serves requests, and the registration controls who can use the model in AIP.

For an example that takes a model from training through evaluation, follow the [Model Studio fine-tuning tutorial](/docs/foundry/model-studio/tutorial-fine-tune-a-language-model/).

## Start the model deployment

1. In [Model Studio](/docs/foundry/model-studio/overview/), open a successful training run and select the output model version.
2. In the model asset, open the main branch and verify that the version you want to register is available there. Open **Live deployment**, configure compute for the [direct model deployment](/docs/foundry/manage-models/create-a-model-deployment/), and [adjust the inference settings](#adjust-inference-settings) if needed.
3. Select **Start deployment** and wait for the deployment to serve the intended version before registering the model.

### Adjust inference settings

If your model version supports [adapter runtime configuration](/docs/foundry/manage-models/create-a-model-deployment/#override-adapter-runtime-configuration), you can configure inference during deployment setup. For an existing deployment, open **Live deployment** > **Configuration** on the model's main branch.

In **Adapter runtime configuration**, enter a JSON object with the fields you want to override. Fine-tuned language models run on the vLLM inference engine, and these fields correspond to vLLM settings. The editor suggests the fields your model version supports. For example, the following settings allow up to 16,384 tokens for a prompt and its response combined, and up to four sequences per scheduling iteration.

```json
{
  "max_model_len": 16384,
  "max_num_seqs": 4
}
```

Select **Update** to apply changes to an existing deployment. Omit a field to use its default.

If the model runs out of GPU memory at startup, try lowering `max_num_seqs`. You can also lower `max_model_len` if your prompts and responses fit within a shorter context.

| Setting | Accepted values and behavior |
| --- | --- |
| `max_model_len` | Maximum number of tokens in a prompt and its response combined. Enter a positive integer, or use `"auto"` or `-1` to fit the context to available GPU memory. |
| `max_num_seqs` | Maximum number of sequences vLLM processes per scheduling iteration. Enter a positive integer. |
| `max_num_batched_tokens` | Maximum number of tokens vLLM processes across all sequences in one scheduling iteration. Enter a positive integer. |
| `tensor_parallel_size` | Number of GPUs across which to split the model. Enter a positive integer. By default, vLLM uses all GPUs visible to the replica. |
| `gpu_memory_utilization` | Fraction of each GPU's memory that vLLM can use. Enter a number greater than `0` and at most `1`. For example, `0.8` allows up to 80%. |
| `enforce_eager` | Set to `true` to skip CUDA graph capture, which can reduce GPU memory use at startup. Set to `false` to allow graph capture. |
| `kv_cache_dtype` | Precision for the attention key and value cache. Use `"auto"` for the runtime default or `"fp8"` if the model and GPU support it. |
| `limit_mm_per_prompt` | Maximum number of media items per prompt. Enter an integer of `0` or more for each modality you want to limit, such as `{"image": 2, "video": 0, "audio": 1}`. A value of `0` disables that modality. |
| `disable_reasoning_parser` | Set to `true` to leave reasoning text in the model output. Set to `false` to use the model's reasoning parser if it has one. |
| `quantization` | Quantize model weights at load time. Choose `"fp8_per_tensor"`, `"fp8_per_channel"`, `"fp8_per_block"`, `"mxfp8"`, or `"mxfp4"` for a preset. Use `"online"` with a custom `quantization_config`. |
| `quantization_config` | Set [quantization options](#quantization-options) for specific layers or override a preset. |
| `speculative_config` | Configure [speculative decoding](#speculative-decoding-options) to propose draft tokens for the model to verify. |

#### Quantization options

Use the fields in `quantization_config` to choose which layers to quantize.

* Use `linear` for dense layers, `moe` for mixture-of-experts layers, or both. Each accepts a scheme name or an object with optional `weight` and `activation` format strings.
* To select individual layers, use `targets` in place of `linear` and `moe`. It maps layer names, glob patterns, or regular expressions prefixed with `re:` to scheme names or format objects.
* Use `ignore` to list layer names or patterns to skip.

In a format object, omit `activation` to inherit the activation format or set it to `null` to keep activations at their original precision. For MXFP4 linear layers, you can also set `hadamard_size` to a power of two to specify the rotation block size.

#### Speculative decoding options

The `speculative_config` object requires both `method` and `num_speculative_tokens`.

* `method` accepts `"ngram"` or `"ngram_gpu"` to propose tokens from matching sequences in the prompt. Use `"mtp"` if the base model has a native multi-token prediction head.
* `num_speculative_tokens` is a positive integer that sets the maximum number of draft tokens per verification step.
* For `"mtp"`, you can also set `draft_sample_method` to `"greedy"` to pick the most likely draft token or `"probabilistic"` to sample from the prediction head's distribution.

If you use speculative decoding with a [LoRA adapter](/docs/foundry/model-studio/trainers-sft/#low-rank-adaptation), set `max_num_batched_tokens` to at least `max_num_seqs * (1 + num_speculative_tokens)`.

## Register the model in Control Panel

An **Enrollment administrator** with access to the model completes these steps.

1. Open **Control Panel**, go to **AIP settings**, and select **Registered models**. Select **Register a model**. Where available, **Register in Control Panel** in the model asset opens the same workflow.

   <br><br>
   ![The Registered models tab in Control Panel shows the button to register a model.](/docs/resources/foundry/aip/registered-models-homepage.png) <br><br>

2. Under **Source selection**, select the fine-tuned **Model** asset. When Control Panel recognizes the base model, use **Autofill** to populate its known configuration. Review the fields against the capabilities of the version you deployed.

   <br><br>
   ![Source selection in Control Panel accepts a Model asset through the Select source field.](/docs/resources/foundry/aip/model-studio-registration-source.png) <br><br>

3. Enter a display name that helps builders distinguish the fine-tuned model from its base. Review the supported endpoints, capabilities, rate limits, and [data access policy](/docs/foundry/aip/control-llm-data-access-with-markings/).

4. Complete registration and enable the model for the users or groups that will build or run the workflow.
