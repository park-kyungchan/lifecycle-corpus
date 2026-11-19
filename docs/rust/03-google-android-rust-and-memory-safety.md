---
title: "Rust in Android: Move Fast and Fix Things — & Memory Safety Evidence Boundaries"
description: "First-party Android Rust metrics (2025-11-13), MSRC 70% CVE baseline, CISA Memory Safe Roadmaps, and why C/C++ -> Rust differs fundamentally from TypeScript/Python -> Rust."
author: "Jeff Vander Stoep (Google Android Security)"
date: "2025-11-13"
source_url: "https://security.googleblog.com/2025/11/rust-in-android-move-fast-fix-things.html"
raw_source: "sources/rust/google-android-rust-2025.md"
category: "Primary Source — Systems Memory Safety & DORA Delivery Metrics"
summary: "Google's empirical evidence that Rust yields ~1000x lower memory-safety vulnerability density, ~4x lower rollback rate, and ~25% faster reviews compared to C/C++, paired with MSRC/CISA context and a critical boundary check showing why memory safety alone does not justify porting TypeScript or Python."
---

# Rust in Android & Memory Safety — Primary Source & Scope Boundary

> [!IMPORTANT]
> **Critical Scope Distinction (C/C++ vs. TypeScript/Python)**:
> Every memory-safety vulnerability metric below compares **Rust against C and C++** (and Zig in Bun's case). **TypeScript, JavaScript, and Python are already memory-safe** via garbage collection and bounds-checked runtimes. When evaluating a migration *from TypeScript or Python to Rust*, the memory-safety argument contributes **zero** marginal value—the justification must rest strictly on **type-level domain invariants**, **single native binary / C ABI embedding**, **predictable latency/resource footprint**, or **reduced supply chain**.

---

## 1. Summary of Primary & Institutional Evidence (S3 & S6)

### A. Google Android Security Blog (2025-11-13) — First-Party Measurement
| Metric (Rust vs. C/C++ in First-Party Android) | Measured Result |
| --- | --- |
| Share of memory-safety vulnerabilities in Android (2025) | **< 20%** of total vulnerabilities for the first time (down from ~70% historical industry baseline) |
| Memory-safety vulnerability density | **~0.2 per MLOC** (~5M LOC Rust, 1 pre-release near-miss CVE-2025-48530 in CrabbyAVIF) vs. **~1,000 per MLOC** in C/C++ (**>1,000× reduction**) |
| Change rollback rate (DORA stability, medium/large changes) | **~4× lower** for Rust than C++ |
| Code review latency (DORA throughput) | **~25% less time** in code review vs. C++ |
| Revisions per change | **~20% fewer** revisions than C++ counterparts of similar Gerrit size |
| `unsafe{}` block share | ~4% of Rust code; empirical density still vastly below C/C++ due to `unsafe{}` keeping most Rust checks, encapsulation, and review scrutiny |
| Defense-in-depth | Scudo hardened allocator guard pages rendered CVE-2025-48530 non-exploitable and converted silent overflow into a noisy crash |

### B. Institutional Memory-Safety Baselines (S6 — Verified via Search)
*(Note: Primary URLs for MSRC 2019 redirected to the MSRC blog index and CISA's HTML publication page returned HTTP 404 on direct fetch; facts below were verified via `search_web` summaries against Microsoft MSRC and CISA documentation.)*

1. **Microsoft Security Response Center (MSRC, July 2019)**:
   - Blog series by Gavin Thomas / MSRC (*"A proactive approach to more secure code"*, 2019-07-16; *"We need a safer systems programming language"*, 2019-07-18; *"Why Rust for safe systems programming"*, 2019-07-22), building on Matt Miller's BlueHat IL data.
   - **Core finding**: **~70% of all Microsoft CVEs** year over year since 2004 were memory-safety issues (buffer overflows, use-after-free, heap corruption) in C/C++, despite decades of SDL training, static analysis, compiler mitigations, and fuzzing.
   - **Conclusion**: High-level GC languages (C#, Go, Python) cannot replace C/C++ in OS/kernel/bare-metal domains requiring deterministic footprints without GC pauses; therefore systems engineering needed a *memory-safe systems language* (Rust).
2. **CISA, NSA, FBI & International Partners (December 2023)**:
   - Joint publication: *"The Case for Memory Safe Roadmaps: Why Both C-Suite Executives and Technical Experts Need to Take Memory Safe Coding Seriously"*.
   - **Core guidance**: Urges software manufacturers to stop relying on developer perfection or reactive patching for memory-unsafe C/C++ components and instead publish executive-backed roadmaps transitioning systems components to memory-safe languages (Rust, Go, C#, Java, Swift).

---

## 2. Applying This Boundary on This Host

Comparing the Android/MSRC systems evidence against `REVIEW-INTEGRATION-2.md` ("Rust (Q2)" & "For this host"):

| Migration Path | Memory Safety Gain? | Resource / Latency Gain? | Type-Invariant / Correctness Gain? | Host Verdict |
| --- | --- | --- | --- | --- |
| **C / C++ / Zig → Rust** (Android, Bun) | **Massive (~1000× vuln density drop)**; eliminates use-after-free / double-free via `Drop` & borrow checker | Neutral to positive (Bun: ~20% smaller binary, 2–5% faster, leak-free `Drop`) | Moderate to high | Strong justification when manual memory bugs dominate |
| **TypeScript / Python → Rust (High-throughput / Embeddable)** (Copilot Runtime, OpenAI Habitat) | **None** (source already memory-safe) | **Massive** (Copilot: 1,383 MB → 126 MB for 10 clients, 7.55 → 120 lifecycles/s, C ABI embedding; Habitat: 6× CPU, 15× RAM) | High *only if* domain invariants are encoded in Rust types | Justified when runtime overhead, V8/GC, or FFI embedding is the bottleneck |
| **TypeScript → Rust (Low-concurrency Local MCP Server)** (This host's Academy MCP port) | **None** | **Weak** (Bun Academy server uses **34–59 MiB** per instance vs. `hindsight-api` at **2,267 MiB** and agent CLIs at **160–500 MiB**; `rustc` itself takes **373 MiB** on a 2-CPU / 7,940 MiB RAM host with no swap) | **Zero if untyped** (`enum Js` used 2,659 times + stringly `json!` actions = TypeScript semantics at 4.3× Rust line count) | **Do NOT port tool-by-tool**; replace read side via Ontology read store + generated typed SDK (`ont codegen`) |

---

## 3. Full Primary Source: Google Security Blog (2025-11-13)

Rust in Android: move fast and fix things
=========================================

Nov 13, 2025

|

---

Jeff Vander Stoep

Android

Share

---

[Last year, we wrote](https://security.googleblog.com/2024/09/eliminating-memory-safety-vulnerabilities-Android.html) about why a memory safety strategy that focuses on vulnerability prevention in new code quickly yields durable and compounding gains. This year we look at how **this approach isn’t just fixing things, but helping us move faster**.

The 2025 data continues to validate the approach, with memory safety vulnerabilities falling below 20% of total vulnerabilities for the first time.

Updated data for 2025. This data covers first-party and third-party (open source) code changes to the Android platform across C, C++, Java, Kotlin, and Rust. This post is published a couple of months before the end of 2025, but Android’s industry-standard 90-day patch window means that these results are very likely close to final. We can and will accelerate patching when necessary.

![A bar chart titled "New Insecure Memory Code and Memory Security Vulnerabilities" shows a steady decline in the total percentage of new insecure memory code and memory security vulnerabilities from 2019 to 2025. A horizontal red dotted line represents the industry standard of 70% memory security, which is exceeded in the first three years but remains below it in the last four years.](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjROV8ZUdZiVSj1rnMTi-vP1Dg7mBFBM2FkHYgIm8qwzvgYFfDd7Jl4P5EhrvQse9UC9o5WQSREZBgBBIsVeQqHmXJwLoXTJqkzjlmKD8W5oAoZJ0YWQSibsNLUxJrHOM9bQ_h2mQJqIlZdKJiofA8m8xCO2QukDD1RtRgJ853N4YNXYlVnl02R1hLV8zgK/s1600/image2.png)

We adopted Rust for its security and are seeing **a 1000x reduction in memory safety vulnerability density compared to Android’s C and C++ code**. But the biggest surprise was Rust's impact on software delivery. With Rust changes having **a 4x lower rollback rate** and spending **25% less time in code review**, the safer path is now also the faster one.

In this post, we dig into the data behind this shift and also cover:

* **How we’re expanding our reach:** We're pushing to make secure code the default across our entire software stack. We have updates on Rust adoption in first-party apps, the Linux kernel, and firmware.
* **Our first rust memory safety vulnerability...almost:** We'll analyze a near-miss memory safety bug in unsafe Rust: how it happened, how it was mitigated, and steps we're taking to prevent recurrence. It’s also a good chance to answer the question “if Rust can have memory safety issues, why bother at all?”

Building Better Software, Faster
--------------------------------

Developing an operating system requires the low-level control and predictability of systems programming languages like C, C++, and Rust. While Java and Kotlin are important for Android platform development, their role is complementary to the systems languages rather than interchangeable. [We introduced Rust into Android](https://security.googleblog.com/2021/04/rust-in-android-platform.html) as a direct alternative to C and C++, offering a similar level of control but without many of their risks. We focus this analysis on new and actively developed code because our data shows this to be [an effective approach](https://security.googleblog.com/2024/09/eliminating-memory-safety-vulnerabilities-Android.html).

When we look at development in systems languages (excluding Java and Kotlin), two trends emerge: a steep rise in Rust usage and a slower but steady decline in new C++.

Net lines of code added: Rust vs. C++, first-party Android code.  
This chart focuses on first-party (Google-developed) code (unlike the previous chart that included all first-party and third-party code in Android.) We only include systems languages, C/C++ (which is primarily C++), and Rust.

![A bar chart titled "First-Party Android Platform Development (Additions - Deletions)" shows the net change in lines of code (LOC) for Rust and C++. From 2020 to 2022, net C++ code was significantly higher than Rust's, which was minimal. In 2023, net C++ code began to decline while Rust's grew noticeably. By 2024, both languages ​​had similar levels of net code, and in the first three quarters of 2025, Rust's net code slightly surpassed C++'s. The note "Excludes third parties and vendors" is below the title. The vertical axis is labeled "LOC" and the horizontal axis "Year." A legend indicates that blue represents Rust and red represents C++.](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj-MWhK4zEb7DBnAO8eF3DRxQ-T7p_LCkl7qApGBxda2fiHroOHwMQYlIfYHsZLakB6XiyOynkJbTVShIXe5pzqw7VXcZSAzflS7PyzUrM_8ZUVXOgudYo9bmgvhA7CVACfh5OS0wfOHbBczW_poHUfI8lngMWiuLs9Z5I0arQ-Z_e7WBzgSzOCUSHymx7Z/s1600/image1%20%281%29.png)

The chart shows that the volume of new Rust code now rivals that of C++, enabling reliable comparisons of software development process metrics. To measure this, we use the DORA[1](https://security.googleblog.com/2025/11/rust-in-android-move-fast-fix-things.html#fn1) framework, a decade-long research program that has become the industry standard for evaluating software engineering team performance. [DORA metrics](https://dora.dev/guides/dora-metrics-four-keys/) focus on:

* Throughput: the velocity of delivering software changes.
* Stability: the quality of those changes.

Cross-language comparisons can be challenging. We use several techniques to ensure the comparisons are reliable.

* Similar sized changes: Rust and C++ have similar functionality density, though Rust is slightly denser. This difference favors C++, but the comparison is still valid. We use [Gerrit’s change size definitions](https://issues.gerritcodereview.com/issues/40007892).
* Similar developer pools: We only consider first-party changes from Android platform developers. Most are software engineers at Google, and there is considerable overlap between pools with many contributing in both.
* Track trends over time: As Rust adoption increases, are metrics changing steadily, accelerating the pace, or reverting to the mean?

### Throughput

Code review is a time-consuming and high-latency part of the development process. Reworking code is a primary source of these costly delays. Data shows that Rust code requires fewer revisions. This trend has been consistent since 2023. Rust changes of a similar size need about 20% fewer revisions than their C++ counterparts.

![A bar chart titled "Revisions per Change (Lower is Better)" displays data for 2023, 2024, and 2025. Each year is divided into four categories: XS, S, M, and L, ordered from lowest to highest. Each category has two bars, one blue representing Rust and one red representing C++. Generally, the number of revisions per change is lower for Rust compared to C++, especially in the larger categories for each year, suggesting better performance for Rust in terms of revisions per change.](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEisLm7jCyRVHZIyKf4awb-HpBwUdYAFui-tdFR9IqyyMN-OcdC91wsriqWRMsyTKtceUN3sGwe1DfcvFJliEH98ps2yq42sAAPGQFKtJ446pYENZK55x6AECT480e0lSTRZLkgLdRYvd-CT1cw1uXidOjw_aOJPDalbapWiL-lK8MjRGhqtduhTFINxT4AZ/s1600/image3.png)

In addition, Rust changes currently spend about 25% less time in code review compared to C++. We speculate that the significant change in favor of Rust between 2023 and 2024 is due to increased Rust expertise on the Android team.

![A bar chart titled "Average Review Time per Change (Lower is Better)" compares the Rust and C++ programming languages ​​for the years 2023, 2024, and 2025. Each year is divided into four change size categories: XS, S, M, and L, ordered from smallest to largest. Generally, the average review time increases with the size of the change. For the XS, S, and M categories in all three years, Rust tends to have a slightly shorter or similar review time compared to C++. In the L category, the review time for C++ is noticeably longer in 2024 and 2025 compared to Rust, suggesting greater complexity in reviewing large changes for C++ in those years. The chart lacks specific time units on the vertical axis.](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiwkwkwfieBcBdcnJ1hyphenhyphenzN3YpbKpZgklKmySAgHablV87Y8zxx5JKuq1bHmMeoKGtFSKdVmttH2aUOgIyn424lKNF8z8BENijo9r687GGPF6k227fnj4eMQ4RTSqLTCysgLAli84iAI9TV6RxUwETfgLfGdsQL0BApI6QQpU_QsZ7Jb4HjBdxNosz3qS3W2/s1600/image4.png)

While less rework and faster code reviews offer modest productivity gains, the most significant improvements are in the stability and quality of the changes.

### Stability

Stable and high-quality changes differentiate Rust. DORA uses rollback rate for evaluating change stability. Rust's rollback rate is very low and continues to decrease, even as its adoption in Android surpasses C++.

![A bar chart titled "Change Rollback Rate (Lower is Better)" compares Rust and C++ in 2023, 2024, and 2025. Each year is divided into four change size categories: XS, S, M, and L, ordered from smallest to largest. Generally, the change rollback rate increases with the size of the change. In all categories (X, S, M, and L) across the three years, Rust tends to have a noticeably lower rollback rate compared to C++. The rollback rate for C++ is noticeably higher in 2024 and 2025 compared to Rust, suggesting greater stability in changes for Rust during those years. The chart lacks specific rate units on the vertical axis.](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiYEeeQLKTv1uwMOjS0-f87kVn2Zl4a76OBfi1aJJhyphenhyphen8-vgGR7ma84fyNRvWpIFT7VvqNNmgdUmxKh5GKjEhyuSm2krmFq3Q_T9T58XGNHBHqg1DIYRlgXxHoyh6_wpc-9PtrAlBebNZFjcV8gcdCYWgLFv8NZJngPQNp_HJhVvVWVxbD9lNob_i6O-L34m/s1600/image5.png)

**For medium and large changes, the rollback rate of Rust changes in Android is ~4x lower than C++.** This low rollback rate doesn't just indicate stability; it actively improves overall development throughput. Rollbacks are highly disruptive to productivity, introducing organizational friction and mobilizing resources far beyond the developer who submitted the faulty change. Rollbacks necessitate rework and more code reviews, can also lead to build respins, postmortems, and blockage of other teams. Resulting postmortems often introduce new safeguards that add even more development overhead.

In a [self-reported survey from 2022](https://opensource.googleblog.com/2023/06/rust-fact-vs-fiction-5-insights-from-googles-rust-journey-2022.html), Google software engineers reported that Rust is both easier to review and more likely to be correct. The hard data on rollback rates and review times validates those impressions.

### Putting it all together

Historically, security improvements often came at a cost. More security meant more process, slower performance, or delayed features, forcing trade-offs between security and other product goals. The shift to Rust is different: we are significantly improving security *and* key development efficiency and product stability metrics.

Expanding Our Reach
-------------------

With Rust support now mature for building Android system services and libraries, we are focused on bringing its security and productivity advantages elsewhere.

* **Kernel:** Android’s 6.12 Linux kernel is our first kernel with Rust support enabled and our first production Rust driver. More exciting projects are underway, such as our ongoing [collaboration with Arm and Collabora on a Rust-based kernel-mode GPU driver](https://www.collabora.com/news-and-blog/news-and-events/introducing-tyr-a-new-rust-drm-driver.html).
* **Firmware:** The combination of high privilege, performance constraints, and limited applicability of many security measures makes firmware both high-risk, and challenging to secure. Moving firmware to Rust can yield a major improvement in security. We have been [deploying Rust in firmware for years now](https://security.googleblog.com/2023/10/bare-metal-rust-in-android.html), and even released [tutorials](https://security.googleblog.com/2024/09/deploying-rust-in-existing-firmware.html), [training](https://google.github.io/comprehensive-rust/bare-metal.html), and [code](https://github.com/google/aarch64-rt) for the wider community. We’re particularly excited about our [collaboration with Arm on Rusted Firmware-A](https://www.trustedfirmware.org/blog/rf-a-blog).
* **First-party applications:** Rust is ensuring memory safety from the ground up in several security-critical Google applications, such as:
  + [Nearby Presence](https://developers.google.com/nearby): The protocol for securely and privately discovering local devices over Bluetooth is implemented in Rust and is currently running in Google Play Services.
  + [MLS](https://www.gsma.com/newsroom/article/rcs-encryption-a-leap-towards-secure-and-interoperable-messaging/): The protocol for secure RCS messaging is implemented in Rust and will be included in the Google Messages app in a future release.
  + Chromium: Parsers for [PNG](https://chromium-review.googlesource.com/c/chromium/src/+/6085801), [JSON](https://crbug.com/40276029), and [web fonts](https://developer.chrome.com/blog/memory-safety-fonts) have been replaced with memory-safe implementations in Rust, making it easier for Chromium engineers to deal with data from the web while following the [Rule of 2](https://chromium.googlesource.com/chromium/src/+/main/docs/security/rule-of-2.md).

These examples highlight Rust's role in reducing security risks, but **memory-safe languages are only one part of a comprehensive memory safety strategy** . We continue to employ a defense-in-depth approach, the value of which was clearly demonstrated in a recent near-miss.

Our First Rust Memory Safety Vulnerability...Almost
---------------------------------------------------

We recently avoided shipping our very first Rust-based memory safety vulnerability: a linear buffer overflow in [CrabbyAVIF](https://android.googlesource.com/platform/external/rust/crabbyavif/). It was a near-miss. To ensure [the patch](https://android.googlesource.com/platform/external/rust/crabbyavif/+/5262cd9befecb4f8865925c23eb543f19967e050) received high priority and was tracked through release channels, we assigned it the identifier [CVE-2025-48530](https://source.android.com/docs/security/bulletin/2025-08-01). While it’s great that **the vulnerability never made it into a public release**, the near-miss offers valuable lessons. The following sections highlight key takeaways from our postmortem.

### Scudo Hardened Allocator for the Win

A key finding is that **Android’s Scudo hardened allocator deterministically rendered this vulnerability non-exploitable** [due to guard pages surrounding secondary allocations](https://llvm.org/docs/ScudoHardenedAllocator.html). While Scudo is Android’s default allocator, used on Google Pixel and many other devices, we continue to work with partners to make it mandatory. In the meantime, we will issue CVEs of sufficient severity for vulnerabilities that could be prevented by Scudo.

In addition to protecting against overflows, Scudo’s use of guard pages helped identify this issue by changing an overflow from silent memory corruption into a noisy crash. However, we did discover a gap in our crash reporting: it failed to clearly show that the crash was a result of an overflow, which slowed down triage and response. This has been fixed, and we now have a clear signal when overflows occur into Scudo guard pages.

### Unsafe Review and Training

Operating system development requires unsafe code, typically C, C++, or unsafe Rust (for example, for FFI and interacting with hardware), so simply banning unsafe code is not workable. When developers must use unsafe, they should understand how to do so soundly and responsibly

To that end, we are adding a new deep dive on unsafe code to our [Comprehensive Rust training](https://google.github.io/comprehensive-rust/). This new module, currently in development, aims to teach developers how to reason about unsafe Rust code, soundness and undefined behavior, as well as best practices like safety comments and encapsulating unsafe code in safe abstractions.

Better understanding of unsafe Rust will lead to even higher quality and more secure code across the open source software ecosystem and within Android. As we'll discuss in the next section, our unsafe Rust is already really quite safe. It’s exciting to consider just how high the bar can go.

Comparing Vulnerability Densities
---------------------------------

This near-miss inevitably raises the question: "If Rust can have memory safety vulnerabilities, then what’s the point?"

The point is that the density is drastically lower. So much lower that it represents a major shift in security posture. Based on our near-miss, we can make a conservative estimate. With roughly 5 million lines of Rust in the Android platform and one potential memory safety vulnerability found (and fixed pre-release), our estimated vulnerability density for Rust is 0.2 vuln per 1 million lines (MLOC).

Our historical data for C and C++ shows a density of closer to 1,000 memory safety vulnerabilities per MLOC. Our Rust code is currently tracking at a density orders of magnitude lower: **a more than 1000x reduction.**

Memory safety rightfully receives significant focus because the vulnerability class is uniquely powerful and (historically) highly prevalent. High vulnerability density undermines otherwise solid security design because these flaws can be chained to bypass defenses, including those specifically targeting memory safety exploits. Significantly lowering vulnerability density does not just reduce the number of bugs; it dramatically boosts the effectiveness of our entire security architecture.

The primary security concern regarding Rust generally centers on the approximately 4% of code written within `unsafe{}` blocks. This subset of Rust has fueled significant speculation, misconceptions, and even theories that [unsafe Rust might be more buggy than C](https://goto.ucsd.edu/~rjhala/hotos-ffi.pdf). Empirical evidence shows this to be quite wrong.

Our data indicates that even a more conservative assumption, that a line of unsafe Rust is as likely to have a bug as a line of C or C++, significantly overestimates the risk of unsafe Rust. We don’t know for sure why this is the case, but there are likely several contributing factors:

* unsafe{} doesn't actually disable all or even most of Rust’s safety checks (a common misconception).
* The practice of encapsulation enables local reasoning about safety invariants.
* The additional scrutiny that unsafe{} blocks receive.

Final Thoughts
--------------

Historically, we had to accept a trade-off: mitigating the risks of memory safety defects required substantial investments in static analysis, runtime mitigations, sandboxing, and reactive patching. This approach attempted to move fast and then pick up the pieces afterwards. These layered protections were essential, but they came at a high cost to performance and developer productivity, while still providing insufficient assurance.

While C and C++ will persist, and both software and hardware safety mechanisms remain critical for layered defense, the transition to Rust is a different approach where the more secure path is also demonstrably more efficient. Instead of moving fast and *then* later fixing the mess, we can move faster *while* fixing things. And who knows, as our code gets increasingly safe, perhaps we can start to reclaim even more of that performance and productivity that we exchanged for security, all while also *improving* security.

Acknowledgments
---------------

Thank you to the following individuals for their contributions to this post:

* Ivan Lozano for compiling the detailed postmortem on CVE-2025-48530.
* Chris Ferris for validating the postmortem’s findings and improving Scudo’s crash handling as a result.
* Dmytro Hrybenko for leading the effort to develop training for unsafe Rust and for providing extensive feedback on this post.
* Alex Rebert and Lars Bergstrom for their valuable suggestions and extensive feedback on this post.
* Peter Slatala, Matthew Riley, and Marshall Pierce for providing information on some of the places where Rust is being used in Google's apps.

Finally, a tremendous thank you to the Android Rust team, and the entire Android organization for your relentless commitment to engineering excellence and continuous improvement.

---

**Notes**

1. The DevOps Research and Assessment (DORA) program is published by Google Cloud. [↩](https://security.googleblog.com/2025/11/rust-in-android-move-fast-fix-things.html#fnref1)
