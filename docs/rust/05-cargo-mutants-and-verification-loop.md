---
title: "cargo-mutants & Incremental Verification Loops (`--in-diff`)"
description: "Official cargo-mutants documentation on PR diff mutation testing, exit codes, filtering, performance tuning, and why automated mutation testing replaces reviewer-invented mutants."
source_url: "https://mutants.rs/pr-diff.html"
raw_sources:
  - "sources/rust/mutants-pr-diff.md"
  - "sources/rust/mutants-full-docs.md"
  - "sources/rust/mutants-performance.md"
  - "sources/rust/mutants-cautions.md"
  - "sources/rust/mutants-goals.md"
category: "Tool Documentation — Verification Inner Loop & CI"
summary: "Complete reference for running cargo mutants --in-diff locally in ./check and in GitHub Actions CI, interpreting outcomes/exit codes, excluding untestable functions safely, and avoiding disk/RAM blowups on a 2-CPU/8GB host."
---

# `cargo-mutants` & Incremental Verification Loops

> [!IMPORTANT]
> **Why This Tool Replaces Manual Reviewer Mutants**: In `REVIEW-INTEGRATION-2.md` (nine sampled first-round reviews), **14 of 22 blocking items** were mutants invented by LLM reviewers on code the same review called correct, driving $191.50/day in Opus review costs and multi-round repair packets. Running `cargo mutants --in-diff` deterministically in `./check` and CI shifts test-adequacy checking down the **Checker Cost Ladder** from expensive LLM reviewers to an automated local/CI tool.

---

## 1. Incremental Pull-Request Testing (`https://mutants.rs/pr-diff.html`)

cargo-mutants
=============

[Incremental tests of pull requests](#incremental-tests-of-pull-requests)
=========================================================================

You can use `--in-diff` to test only the code that has changed in a pull request. This can be useful for incremental testing in CI, where you want to test only the code that has changed since the last commit.

For example, you can use the following workflow to test only the code that has changed in a pull request:

```
# An example of how to run cargo-mutants on only the sections of code that have changed in a pull request,
# using the `--in-diff` feature of cargo-mutants.
#
# This can give much faster feedback on pull requests, but can miss some problems that
# would be found by running mutants on the whole codebase.

name: Tests

permissions:
  contents: read

env:
  CARGO_TERM_COLOR: always

on:
  push:
    branches:
      - main
  pull_request:

jobs:
  incremental-mutants:
    runs-on: ubuntu-latest
    if: github.event_name == 'pull_request'
    steps:
      - uses: actions/checkout@v6
        with:
          fetch-depth: 0
      - name: Relative diff
        run: |
          git branch -av
          git diff origin/${{ github.base_ref }}.. | tee git.diff
      - uses: Swatinem/rust-cache@v2
      - uses: taiki-e/install-action@v2
        name: Install cargo-mutants using install-action
        with:
          tool: cargo-mutants
      - name: Mutants
        run: |
          cargo mutants --no-shuffle -vV --in-diff git.diff
      - name: Archive mutants.out
        uses: actions/upload-artifact@v7
        if: always()
        with:
          name: mutants-incremental.out
          path: mutants.out
```

---

## 2. Outcomes, Exit Codes, and `mutants.out/` Artifacts

From `mutants.rs` (`sources/rust/mutants-full-docs.md`):

### Mutant Outcomes
- **`caught`**: A test failed with this mutation applied (desired outcome).
- **`missed`**: No test failed! Indicates either a **real test gap** (or latent bug) OR an **equivalent mutant** indistinguishable from correct behavior. Investigate by checking `--diff` or `mutants.out/diff/`, then either add a public-API behavior test or suppress with `#[mutants::skip]` / `#[mutants::exclude_re("...")]` + rationale comment.
- **`unviable`**: Mutation failed to compile (`cargo build` error); inconclusive, no action required.
- **`timeout`**: Mutation caused tests to exceed timeout (e.g., infinite loop); default test timeout is `max(5 * baseline_test_time, 20s)`. Investigate hangs or mark function with `#[cfg_attr(test, mutants::skip)]`.

### Machine-Readable Exit Codes (for `./check` & CI)
| Exit Code | Meaning | Action |
| --- | --- | --- |
| `0` | Success: every viable tested mutant was caught | Pass |
| `1` | Usage / CLI argument error | Fix invocation |
| `2` | **Missed mutants found** (not covered by tests) | Kill with test or document equivalent/skip |
| `3` | **Test timeouts** (infinite loop or timeout too low) | Fix loop guard, raise `--timeout`, or skip |
| `4` | Baseline tests failed or hung before mutation | Fix baseline suite first |
| `5` | `--in-diff` new side doesn't match working tree | Regenerate diff against clean base (`git diff origin/main..`) |
| `6` | `--in-diff` file is not a valid unified diff | Fix diff generation |
| `70` | Internal error | Inspect `mutants.out/logs/` |

### Output Directory (`mutants.out/`)
- Add `/mutants.out*` to `.gitignore` (`mutants.out` rotates to `mutants.out.old` on rerun).
- Inspect `mutants.out/missed.txt`, `mutants.out/timeout.txt`, `mutants.out/outcomes.json`, `mutants.out/diff/`, and `mutants.out/logs/`.

---

## 3. Filtering, Skipping, and Avoiding Equivalent Mutants

1. **Inline attributes** (add `mutants = "0.0.5"` to regular `[dependencies]` so attributes work on non-test code; zero runtime cost):
   - `#[cfg_attr(test, mutants::skip)] // <why: e.g., returning false hangs loop / equivalent>`
   - `#[cfg_attr(test, mutants::exclude_re("replace .* -> bool"))]` (available since `mutants 0.0.5`)
   - Note: `cargo-mutants` honors `mutants::skip` / `mutants::exclude_re` inside `cfg_attr` regardless of whether the `cfg` condition holds.
2. **Repository config (`.cargo/mutants.toml`)**:
   ```toml
   profile = "mutants"
   exclude_re = ["impl Debug"]
   exclude_globs = ["src/main.rs"]
   skip_calls = ["with_capacity"] # default already skips with_capacity
   ```
3. **Rule for writing tests to kill missed mutants** (from `mutants.rs` *Using the results*):
   - Do **not** write brittle tests coupled to private implementation details just to mirror a mutant. Ask what **public-API contract or observable behavior** would break if the mutated logic were wrong, and test that.

---

## 4. Performance & Safety Rules (Especially on a 2-CPU / 8 GB RAM Host)

From `mutants.rs/performance.html` and `mutants.rs/cautions.html`:

1. **Use a stripped `mutants` Cargo profile** in `Cargo.toml` to cut incremental build time and disk usage:
   ```toml
   [profile.mutants]
   inherits = "test"
   debug = "none"
   ```
2. **Skip doctests when they only illustrate docs**: `cargo mutants -- --all-targets`.
3. **Consider `nextest` (`--test-tool=nextest`)** when test binaries have many independent tests so fail-fast stops sooner (note: test whether straggling slow integration tests make `nextest` slower than `cargo test` for your crate).
4. **Faster linkers (`mold` or `wild`)**: `wild` cut `cargo-mutants` wall time by >50% in documented benchmarks because mutant runs are link-heavy.
5. **Host resource cautions (2 CPUs, 7,940 MiB RAM, no swap)**:
   - **Never run high `-j` parallelism or `TMPDIR=/ram` ramdisks** on this host: each copied Rust build directory is 0.4–3.2 GB and `rustc` uses ~373 MiB RSS; with only ~2.4 GB available RAM and no swap, parallel mutant builds or ramdisks will OOM-kill processes. Keep `-j 1` (default) and use `--in-diff` + explicit `--timeout` bounds.
   - **Never pass `--in-place`** in a shared or dirty working tree (a crash leaves `/* ~ changed by cargo-mutants ~ */` edits behind). Default scratch-copy mode is safe.
   - **Test side effects**: Mutated deletion/IO paths run during `cargo test`; tests must be hermetic inside temp directories with zero production credentials or external side effects.

---

## 5. Integration into the Host Workflow

1. **Worker inner loop (`./check`)**:
   ```sh
   git diff origin/main...HEAD > /tmp/pr.diff
   if [ -s /tmp/pr.diff ]; then
     cargo mutants --no-shuffle --in-diff /tmp/pr.diff --timeout 60
   fi
   ```
   *(Adapt base ref and timeout to the repo's `./check` script; run under the host Cargo build lock.)*
2. **CI workflow** (for public repositories with free CI minutes, e.g. `agent-platform`, `ontology-platform`): run the official `cargo mutants --no-shuffle -vV --in-diff git.diff` workflow on `pull_request` and upload `mutants.out`.
3. **Reviewer policy (`REVIEW.md`)**: Verifier agents **do not invent manual mutants**. If `cargo mutants --in-diff` ran cleanly, test adequacy for the diff is already machine-checked; reviewers focus on behavioral bugs, data loss/leaks, broken contracts, and unguarded real-target effects.
