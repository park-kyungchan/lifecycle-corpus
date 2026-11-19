Keyboard shortcuts
------------------

Press `←` or `→` to navigate between chapters

Press `S` or `/` to search in the book

Press `?` to show this help

Press `Esc` to hide this help

* Auto
* Light
* Rust
* Coal
* Navy
* Ayu

Rust Project Goals
==================

[Stabilize never type (`!`)](#stabilize-never-type-)
====================================================

| Metadata |  |
| --- | --- |
| Contact | [waffle](https://github.com/WaffleLapkin) |
| Status | Completed |
| Tracking issue | [rust-lang/goals#653](https://github.com/rust-lang/goals/issues/653) |
| Other tracking issues | [rust-lang/rust#35121](https://github.com/rust-lang/rust/issues/35121) |
| Highlight | Try, never, extern types |
| Zulip channel | N/A |
| Teams | [lang](http://github.com/rust-lang/lang-team), [types](https://github.com/rust-lang/types-team) |
| Task owners | [waffle](https://github.com/WaffleLapkin), [Jana Dönszelmann](https://github.com/jdonszelmann) |

[Summary](#summary)
-------------------

Stabilize the never type aka `!`.

[Motivation](#motivation)
-------------------------

### [The status quo](#the-status-quo)

The never type has been unstable for **10** years, with all previous attempts to stabilize it failing.
There is a plan to stabilize it, however it still needs to be implemented in reality.

### [What we propose to do about it](#what-we-propose-to-do-about-it)

Implement the plan!
There are only a few outstanding issues to be solved.
After they are done, the never type can be stabilized.

### [Work items over the next year](#work-items-over-the-next-year)

| Task | Owner(s) | Notes |
| --- | --- | --- |
| Don’t consider `Result<T, !>` as `must_use` unless `T` is | [waffle](https://github.com/WaffleLapkin) | [rust-lang/rust#148214](https://github.com/rust-lang/rust/issues/148214) |
| Improve dead-code lint to work with never type fallback | [Jana Dönszelmann](https://github.com/jdonszelmann), [waffle](https://github.com/WaffleLapkin) | [rust-lang/rust#146085](https://github.com/rust-lang/rust/issues/146085) |
| Further restrict what coercions are allowed on places of type `!` | [waffle](https://github.com/WaffleLapkin) | [rust-lang/rust#131297](https://github.com/rust-lang/rust/issues/131297) |
| Re-assess the breakage needed for the fallback change v | [waffle](https://github.com/WaffleLapkin) |  |
| Stabilize the never type! | [waffle](https://github.com/WaffleLapkin) |  |

[Team asks](#team-asks)
-----------------------

| Team | Support level | Notes |
| --- | --- | --- |
| [types](https://github.com/rust-lang/types-team) | small | We expect to only need normal reviews |
| [lang](http://github.com/rust-lang/lang-team) | small | Most of the plans / design was already approved, only minor sign-offs required |

[Frequently asked questions](#frequently-asked-questions)
---------------------------------------------------------

N/A