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

[Allocators 1.0](#allocators-10)
================================

| Metadata |  |
| --- | --- |
| Contact | [Nia](https://github.com/nia-e) |
| Status | Accepted |
| What and why | Enabling use of custom allocators in the standard library |
| Timespan | 2026-2027 |
| Zulip channel | [#t-libs/wg-allocators](https://rust-lang.zulipchat.com/#narrow/channel/197181-t-libs.2Fwg-allocators) |
| [libs](https://github.com/rust-lang/libs-team) champion | [Nia](https://github.com/nia-e) |
| [lang](http://github.com/rust-lang/lang-team) champion | [Josh Triplett](https://github.com/joshtriplett) |
| Funding contact | [Hexcat](https://hexcat.nl/) |
| Tracking issue | [rust-lang/goals#762](https://github.com/rust-lang/goals/issues/762) |
| Teams | [compiler](http://github.com/rust-lang/compiler-team), [lang](http://github.com/rust-lang/lang-team), [libs](https://github.com/rust-lang/libs-team), [types](https://github.com/rust-lang/types-team) |
| Task owners | [Nia](https://github.com/nia-e) |

[Summary](#summary)
-------------------

Work on expanding the standard library to natively integrate with custom allocators, while facilitating key ecosystem usecases for implementors and consumers.

[Motivation](#motivation)
-------------------------

### [The status quo](#the-status-quo)

Custom allocators in the standard library have been under construction in some capacity at least since [RFC 1398](https://github.com/rust-lang/rfcs/pull/1398/changes) in 2015, with the nightly [tracking issue on the matter](https://github.com/rust-lang/rust/issues/32838) open since 2016. Much work was delayed by API and usecase uncertainty, while language and typesystem support slowly pushed forward to enable previously untenable usecases.

As of the time of proposing, work is restarting in the area and there is momentum to push for deeper library integration.

### [What we propose to do about it](#what-we-propose-to-do-about-it)

Reconstitute the allocator working group, using it as a liaison between prospective implementors and the library team. Then, stabilising a few core standard library APIs - notably the base `Allocator` trait - will enable significant experimentation both in the ecosystem and in the standard library.

Much of this will consist of relatively straightforward implementation and review work; however, past experience shows that allocators are a particularly subtle source of soundness and correctness issues, thus deserving of significant scrutiny. Work going forward will focus on offering as robust and expressive a core as possible, slowly extending safe and stable APIs into more of the standard library alongside language tooling to make working with custom allocators simple.

### [Work items over the next year](#work-items-over-the-next-year)

| Task | Owner(s) | Notes |
| --- | --- | --- |
| Base trait stabilization | [Nia](https://github.com/nia-e) |  |
| Fallible collections | [Nia](https://github.com/nia-e) |  |
| Deallocators and other trait extensions | [Nia](https://github.com/nia-e) |  |
| Deeper language integration | [Nia](https://github.com/nia-e) | [Nia](https://github.com/nia-e), [Josh Triplett](https://github.com/joshtriplett) |

Following the stabilization of the base `Allocator` trait, most mentioned work can begin happening in parallel. The reconstituted allocator working group will be leading this effort.

[Team asks](#team-asks)
-----------------------

| Team | Support level | Notes |
| --- | --- | --- |
| [libs](https://github.com/rust-lang/libs-team) | Large |  |
| [lang](http://github.com/rust-lang/lang-team) | Medium | Reviewing trait evolution proposals |
| [compiler](http://github.com/rust-lang/compiler-team) | Small | Coupling allocators to backend intrinsics |
| [types](https://github.com/rust-lang/types-team) | Small |  |

[Funding](#funding)
-------------------

Allocators are currently being worked on mostly on an ad-hoc basis, as time permits. The biggest bottleneck remains review and testing time.

| Purpose | Cost | Funded | Sponsor(s) |
| --- | --- | --- | --- |
| Implementation, testing, and review | Ask | Partial | Pydantic |

[Frequently asked questions](#frequently-asked-questions)
---------------------------------------------------------

None yet :D