Rendered by `python3 -I -B ci/check_anthropic.py --render` from anthropic/index/concepts.json, anthropic/index/decisions.jsonl, anthropic/index/routes.jsonl and anthropic/index/conflicts.jsonl; do not edit it by hand.

# Cell runtime (`runtime`)

The invented cell runtime.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the passage of an Anthropic post that decides it; also: a passage that adds to it; within a role, the newest post first. Each class names the kind of post and its published date. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict; the
  conflicts of this cell close the map.

## `runtime.progress-file`: How does a long run know where the last session stopped?

- decides: anthropic/writing/engineering/crate-harness.md:16-18 · Anthropic writing: engineering post, published 2026-01-15, copied 2026-03-01 · § The progress file
- also: anthropic/writing/engineering/crate-harness.md:20-22 · Anthropic writing: engineering post, published 2026-01-15, copied 2026-03-01 · § What we measured
