---
title: "Make long-running agents faster with message threads"
source_url: "https://claude.com/resources/articles/message-threads"
publisher: "Anthropic (claude.com resources)"
date_published: "2026-11-02"
date_copied: "2026-11-20"
how_fetched: "Scrapling extract get --ai-targeted (HTTP, no browser); Markdown of the page; title, summary, category, product, date and reading time are the page's own."
note: "Message threads (public beta): send the conversation once, then only what is new. Removed: site navigation menus, language list, the contents list, the share control, the 'Related articles' list, newsletter and footer, carousel counters such as '1/4', and a repeat of the opening summary at the page's end."
---

# Make long-running agents faster with message threads

New in the Messages API, send your conversation once, and the API receives only what’s new with every turn.

* Category[Product updates](/resources/product-updates)
* ProductClaude Platform
* DateNovember 2, 2026
* Reading time3 min

Message threads is now available in public beta on the Claude Platform. With message threads, agents no longer need to resend the full conversation history on every turn, reducing latency for long-running sessions.

### How message threads works

A coding agent might make hundreds of requests in one session, and each request resends every earlier message and tool result. Once a conversation reaches hundreds of thousands of tokens, resending all of it adds time before Claude starts responding. With message threads, agents send only what’s new since the last turn, which reduces time to first token (TTFT).

With message threads on by default for most Claude Code users, requests with 500k to 1M tokens see median TTFT drop by about 35%.

To use message threads, add the `thread` parameter to Messages API requests. The first request includes the full conversation and starts a thread. Each request after that includes only the new messages and the ID of the previous response. Between turns, we hold each thread in memory, where it’s encrypted and not written to disk. A thread expires 5 minutes after its last request and your client then resends the full conversation to start a new one. While each request is smaller with message threads, Claude still reads the full conversation on every turn, so token usage stays the same.

Message threads is best for active sessions where latency matters, including:

* **Long-running coding agents**,where each tool result or file edit adds to the conversation.
* **Computer use agents**,where screenshots stay with the thread instead of being re-uploaded on every turn.
* **Document and image-heavy workflows**, where requests are made smaller.

The more context an agent carries, the more message threads can reduce time to first token.

### Getting started

Message threads is available now in public beta on the native Claude Platform, and on Claude Platform on AWS, Claude in Microsoft Foundry, and on [Claude Models on Google Cloud (Anthropic managed)](https://claude.com/resources/articles/claude-models-on-google-cloud-anthropic-managed). Standard Claude token rates and existing rate limits apply. See the [documentation](https://platform.claude.com/docs/en/build-with-claude/message-threads) to get started.
