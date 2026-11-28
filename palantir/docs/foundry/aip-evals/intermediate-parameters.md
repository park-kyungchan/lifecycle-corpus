---
title: "Documentation | AIP Evals > Use intermediate parameters to evaluate block output"
source_url: "https://www.palantir.com/docs/foundry/aip-evals/intermediate-parameters/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-11-28"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Use intermediate parameters to evaluate block output

LLM-backed functionality often includes multiple complex operations, and only evaluating the end result may be insufficient to determine prompt performance.

With AIP Logic and AIP Evals you can set up intermediate parameters for evaluation. Similar to final function outputs, intermediate outputs can be used for setting up automated [evaluators](/docs/foundry/aip-evals/create-suite/#evaluators), or to simply look at the results. Intermediate parameter output values will be included in the evaluation suite [results dataset](/docs/foundry/aip-evals/results-dataset/) should one be set up.

## Set up intermediate parameters

To set up intermediate parameters for evaluation, follow these steps:

1. Select the flask icon on an AIP Logic block to expose the output as an intermediate parameter.
2. Select the new intermediate parameter in the evaluator configuration panel to evaluate the output.

![Set up intermediate parameters for evaluation.](/docs/resources/foundry/aip-evals/aip-evals-set-up-intermediate-parameters.png)

Intermediate parameters are not supported inside loops or custom tools. Top-level blocks with intermediate parameters are always executed, even when they are not referenced. Nested blocks with intermediate parameters are not guaranteed to run; if a nested block does not run, its intermediate parameter appears as null in the run results.
