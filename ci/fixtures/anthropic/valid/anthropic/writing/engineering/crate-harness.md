---
title: "A harness for long crate runs"
url: https://news.example.org/engineering/crate-harness
kind: engineering
date_published: "2026-01-15"
date_copied: 2026-03-01
route: direct
---

# A harness for long crate runs

## Why runs stop early

A long crate run stops early when the harness forgets what the keeper asked for at the start.

### The progress file

The harness writes a progress file after every crate so the next session reads where the last one stopped.

## What we measured

Runs with a progress file finished twice as often as runs without one in our invented trials.
