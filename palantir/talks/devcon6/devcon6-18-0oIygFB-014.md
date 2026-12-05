---
event: devcon6
index: 18
video_id: 0oIygFB-014
title: "Feature Release: LLM Evals in Pipeline Builder"
url: https://www.youtube.com/watch?v=0oIygFB-014
duration: 2:02
session_type: feature-release
speakers:
  - name: Unknown speaker 1
products: [Pipeline Builder, AIP, AIP Evals]
organizations: []
summary: A presenter demonstrates LLM evaluations in Pipeline Builder using a pipeline that summarizes action items from construction site messages. The demo creates an evaluation on an LLM node with test data and an output dataset, then adds a string length evaluator and an LLM-as-a-judge evaluator. After running, results show average and passing percentage; a changed prompt is rerun, compared with the old run, and a prompt diff allows reverting.
keywords: [llm evaluations, pipeline builder, evaluators, llm-as-a-judge, string length, test data, output dataset, prompt diff, evaluation suite, revert]
source: palantir/raw/talks/devcon6-7/transcripts/devcon6-18-0oIygFB-014.md
corrections: 2
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Feature Release: LLM Evals in Pipeline Builder

## TL;DR
- Pipeline Builder now supports LLM evaluations edited in a sidebar, attached to an LLM node.
- An evaluation takes testing data (test inputs) and an output dataset where results of suite runs are saved.
- The demo uses a string length evaluator and an LLM-as-a-judge evaluator.
- Results show an average and a passing percentage, with the output dataset viewable.
- Runs can be compared, and a prompt diff lets the user revert to an older prompt configuration.

## Outline
1. [00:00-00:16] Problem: is the LLM configuration accurate and efficient
2. [00:16-00:58] Creating an evaluation
   2.1 [00:16-00:33] Test data and output dataset
   2.2 [00:33-00:58] Evaluators
3. [00:58-01:30] Running and results
4. [01:21-01:59] Iterating, comparing runs and reverting

## Transcript
### [00:00-00:16] Problem

[00:00] **Speaker 1:** Let's say I have a pipeline which uses an LLM to summarize action items from a construction site message. How do I know whether my LLM configuration is accurate and efficient? Introducing LLM evaluations in Pipeline Builder, so you can edit them in this sidebar.

### [00:16-00:58] Creating an evaluation

[00:16] **Speaker 1:** Here, I'm going to create a new one on my LLM node. So, let's call it something good, like New Evaluation. Add some testing data, which specifies some test inputs to use, and add an output dataset, which is where the results of the evaluation suite runs will be saved. Next, let's configure some evaluators. Here, we really want these messages to be concise. So, let's specify a string length evaluator. Let's also use an LLM-as-a-judge evaluator. And this can use an LLM to make sure the message is clear and concise and do some maybe more complicated evaluation tasks. In this case, let's just select GPT-55 [?].

### [00:58-01:21] Running and results

[00:58] **Speaker 1:** And let's run our evaluation suite. Here, we can see a preview of our evaluation. Once the run completes, you can see the results here. It gives you an average and the passing percentage. We can also take a look at the actual output dataset.

### [01:16-01:59] Iterating, comparing runs and reverting

[01:16] **Speaker 1:** In this case, maybe I actually want to configure my prompt a little more and run my evaluation again. So, let me update the prompt and rerun my evaluation suite. Looking at the new results, we can compare with the old. We can go back to the dataset, and let's say I liked my old prompt configuration better. I can go back and look at the results, and I can even revert to an old prompt configuration. Here, you can see a nice diff of the prompt and changes between these run versions. And I can either cancel or revert. In this case, I'm just going to cancel and continue on with my current configuration. And this is how you can use evaluation suites in Pipeline Builder.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Feature | LLM evaluations in Pipeline Builder, edited in a sidebar on an LLM node | 00:10 |
| Evaluators demoed | String length; LLM-as-a-judge | 00:38 |
| Judge model selected | GPT-55 [?] | 00:53 |
| Result metrics | Average and passing percentage | 01:09 |
| Revert | Prompt diff between run versions; revert or cancel | 01:45 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:53 | GPT-55 | GPT-55 [?] | low | Model name not verifiable; possibly GPT-5.5 |
| 00:16 | data set | dataset | high | Spelling |