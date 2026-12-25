Rendered by `python3 -I -B ci/check_anthropic.py --render` from anthropic/index/concepts.json, anthropic/index/decisions.jsonl, anthropic/index/routes.jsonl and anthropic/index/conflicts.jsonl; do not edit it by hand.

# Models: choice, capabilities, prompting, evals (`models`)

Which Claude model to use and how: model choice, capabilities and limits of each model, prompting and effort, evaluations and benchmarks, and Anthropic research on how models behave (alignment, interpretability, safety evaluations).

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the passage of an Anthropic post that decides it; also: a passage that adds to it; within a role, the newest post first. Each class names the kind of post and its published date. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict; the
  conflicts of this cell close the map.

Over 40960 bytes, so in 2 parts, in order:

- anthropic/maps/cells/models-01.md: models.ai-resistant-evals to models.swe-bench
- anthropic/maps/cells/models-02.md: models.switch-compat to models.thinking-prompts
