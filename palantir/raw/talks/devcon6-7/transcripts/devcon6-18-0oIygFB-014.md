# Feature Release: LLM Evals in Pipeline Builder | DevCon 6

- **Event**: `devcon6` (#18)
- **URL**: https://www.youtube.com/watch?v=0oIygFB-014
- **Duration**: `2:02` (`122`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=1`, `input_tokens=11195`, `output_tokens=695`)

---

- [00:00] Let's say I have a pipeline which uses an LLM to summarize action items from a construction site message.
- [00:07] How do I know whether my LLM configuration is accurate and efficient?
- [00:10] Introducing LLM evaluations in Pipeline Builder, so you can edit them in this sidebar.
- [00:16] And here, I'm going to create a new one on my LLM node.
- [00:20] So, let's call it something good, like New Evaluation.
- [00:22] Add some testing data, which specifies some test inputs to use,
- [00:26] and add an output data set, which is where the results of the evaluation suite runs will be saved to.
- [00:33] Next, let's configure some evaluators.
- [00:35] So, here, we really want these messages to be concise.
- [00:38] So, let's specify a string length evaluator.
- [00:41] Um let's also use an LLM-as-a-judge evaluator.
- [00:44] And this can use an LLM to make sure the message is clear and concise
- [00:48] and do some maybe more complicated evaluation tasks.
- [00:53] In this case, let's just select GPT-55.
- [00:58] And let's run our evaluation suite.
- [01:03] So, here, we can see a preview of our evaluation.
- [01:06] Once the run completes,
- [01:09] you can see the results here. It gives you an average and the passing percentage.
- [01:13] We can also take a look at the actual output data set.
- [01:16] In this case, maybe I actually want to configure my prompt a little more and run my evaluation again.
- [01:21] So, here, let me update the prompt
- [01:24] and rerun my evaluation suite.
- [01:29] So,
- [01:30] looking at the new results, we can compare with the old. We can go back to the data set.
- [01:35] Um, and let's say I liked my old prompt configuration better. I can go back and look at the results.
- [01:40] And I can even revert to an old prompt configuration.
- [01:45] So, here, you can kind of see a nice diff of the prompt and changes between these run versions.
- [01:53] And I can either cancel or revert.
- [01:55] In this case, I'm just going to cancel and continue on with my current configuration.
- [01:59] And this is how you can use evaluation suites in Pipeline Builder.
