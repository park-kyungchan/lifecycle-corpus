---
title: "Code Review is now generally available"
source_url: "https://claude.com/resources/articles/code-review-is-now-generally-available"
publisher: "Anthropic (claude.com resources)"
date_published: "2026-10-15"
date_copied: "2026-11-20"
how_fetched: "Scrapling extract get --ai-targeted (HTTP, no browser); Markdown of the page; title, summary, category, product, date and reading time are the page's own."
note: "Code Review leaves research preview. Removed: site navigation menus, language list, the contents list, the share control, the 'Related articles' list, newsletter and footer, carousel counters such as '1/4', and a repeat of the opening summary at the page's end."
---

# Code Review is now generally available

Catch more bugs before they reach production.

* Category[Product updates](/resources/product-updates)
* ProductClaude Code
* DateOctober 15, 2026
* Reading time3 min

Code Review is out of research preview and available to Claude Team and Enterprise organizations.

> Eligible Claude Enterprise organizations can claim at least $10,000 in Code Review credits by January 15, 2027. Credits expire 30 days after you claim them. [Terms apply.](https://support.claude.com/en/articles/17603594-free-code-review-promotional-credits-for-claude-enterprise)

### What's new in Code Review

Coding agents keep increasing the pace at which teams write code, and [the review bottleneck](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) hasn't eased. For general availability, we made Code Review faster, better at finding the bugs that matter, and easier to tune to each of your repositories.

Since we released the [research preview](https://claude.com/resources/articles/code-review), Code Review has gotten sharper, catching more of the bugs that would otherwise reach production. We also run Code Review on pull requests at Anthropic, which shows us where reviews slow our own engineers down. Teams using Code Review during the preview told us the rest: it was catching real issues before a human reviewer looked at the PR, but they wanted reviews that were quieter, sized to each change, and faster. Here’s what we shipped:

* **Speed:** Most reviews now finish about 3x faster (~20 minutes down to 6-10 minutes) compared to during preview.
* **Quality:** Find more of the bugs that matter, with clear, concise findings that state the problem, what triggers it, and the fix in a few sentences.
* **Flexibility:** Admins choose Quick, Standard (default), or Deep for each repository, so routine codebases get a quick pass and the most critical ones get a deep review. Every level delivers high-quality reviews.

### Get started

Code Review is now generally available for Team and Enterprise plans.

* **For admins**: Enable Code Review in your [Claude Code settings](http://claude.ai/admin-settings/claude-code), install the GitHub App, and select repositories you’d like to run reviews on.
* **For developers**: Once enabled, reviews run automatically on new PRs. No configuration needed.

[Explore the docs](http://code.claude.com/docs/en/code-review) for more information.
