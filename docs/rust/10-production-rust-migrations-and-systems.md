---
title: "Production Rust Migrations and Systems Adoption: Cloudflare, Discord, AWS, Figma, Google, and Microsoft"
description: "Primary-source dossier of measured production metrics, architectural mechanisms, documented caveats, and secondary-citation boundaries across C/C++/Lua -> Rust, Go/Elixir/TypeScript -> Rust, and kernel/VMM systems."
date: "2026-11-18"
source_urls:
  - "https://blog.cloudflare.com/how-we-built-pingora-the-proxy-that-connects-cloudflare-to-the-internet"
  - "https://blog.cloudflare.com/pingora-open-source/"
  - "https://blog.cloudflare.com/introducing-oxy/"
  - "https://discord.com/blog/why-discord-is-switching-from-go-to-rust"
  - "https://discord.com/blog/using-rust-to-scale-elixir-for-11-million-concurrent-users"
  - "https://www.figma.com/blog/rust-in-production-at-figma/"
  - "https://www.usenix.org/conference/nsdi20/presentation/agache"
  - "https://raw.githubusercontent.com/firecracker-microvm/firecracker/main/README.md"
  - "https://aws.amazon.com/blogs/opensource/how-open-source-projects-are-using-kani-to-write-better-software-in-rust/"
  - "https://www.amazon.science/publications/using-lightweight-formal-methods-to-validate-a-key-value-storage-node-in-amazon-s3"
  - "https://aws.amazon.com/blogs/opensource/sustainability-with-rust/"
  - "https://security.googleblog.com/2021/04/rust-in-linux-kernel.html"
  - "https://security.googleblog.com/2022/12/memory-safe-languages-in-android-13.html"
  - "https://security.googleblog.com/2024/09/eliminating-memory-safety-vulnerabilities-Android.html"
  - "https://docs.kernel.org/rust/general-information.html"
  - "https://docs.kernel.org/rust/coding-guidelines.html"
  - "https://raw.githubusercontent.com/microsoft/windows-drivers-rs/main/README.md"
  - "https://github.com/microsoft/windows-rs"
raw_sources:
  - "sources/rust/mig-cloudflare-pingora-2022.md"
  - "sources/rust/mig-cloudflare-pingora-open-source-2024.md"
  - "sources/rust/mig-cloudflare-oxy.md"
  - "sources/rust/mig-discord-go-to-rust.md"
  - "sources/rust/mig-discord-rust-elixir-nif.md"
  - "sources/rust/mig-figma-rust-in-production.md"
  - "sources/rust/mig-aws-firecracker-nsdi20.md"
  - "sources/rust/mig-aws-firecracker-readme.md"
  - "sources/rust/mig-aws-kani-rust.md"
  - "sources/rust/mig-aws-shardstore-sosp.md"
  - "sources/rust/mig-aws-sustainability-rust.md"
  - "sources/rust/mig-google-linux-kernel-2021-body.md"
  - "sources/rust/mig-google-android-13-2022.md"
  - "sources/rust/mig-google-android-2024-body.md"
  - "sources/rust/mig-linux-kernel-rust-docs.md"
  - "sources/rust/mig-linux-kernel-rust-guidelines.md"
  - "sources/rust/mig-ms-windows-drivers-rs.md"
  - "sources/rust/mig-ms-windows-rs-repo.md"
category: "Primary Sources — Production Systems & Enterprise Rust Migrations"
summary: "Synthesizes verified production Rust evidence across Cloudflare, Discord, AWS, Figma, Google (Android and Linux kernel), and Microsoft, explicitly separating memory-unsafe systems migrations (C/C++/Lua) from garbage-collected/managed runtime migrations (Go/Elixir/TypeScript) and marking secondary citations and unreachable primary URLs."
---

# Production Rust Migrations and Systems Adoption

> [!IMPORTANT]
> **Migration Taxonomy Boundary (C/C++/Lua vs. Go/Elixir/TypeScript)**:
> Production Rust migrations divide into two distinct engineering justifications:
> 1. **Memory-Unsafe / Systems Runtimes (`C / C++ / Lua -> Rust`)** *(Cloudflare Pingora, AWS Firecracker & ShardStore, Android, Linux Kernel, Windows WDK)*: Justified by eliminating spatial/temporal memory corruption (~1,000x lower vulnerability density in Android), enforcing compile-time locking/buffer invariants, and removing defensive process/IPC sandboxes.
> 2. **Managed / Garbage-Collected / Interpreted Runtimes (`Go / Elixir / TypeScript / JS -> Rust`)** *(Discord Read States, Discord Rustler NIF, Figma multiplayer sync, Tenable secondary report)*: **Zero** memory-safety gain over the source runtime (already GC'd and bounds-checked). Justified strictly by eliminating GC stop-the-world/periodic latency spikes, cutting resident memory per unit of isolation, and reducing CPU/energy consumption—often via **hot-path FFI/NIF or child-process extraction** rather than full-service rewrites.

---

## 1. Evidence & Provenance Boundary

Every metric in Sections 2–6 comes from directly inspected HTTP 200 captures in `sources/rust/mig-*.md`. Attempted primary URLs that returned HTTP 404, 403, or index redirects are excluded as primary sources and noted where secondary coverage appears:

| Attempted Source | Status | Handling in This Dossier |
| --- | --- | --- |
| AWS Firecracker launch blog (`aws.amazon.com/blogs/aws/announcing-the-firecracker-...`) | HTTP 404 | Excluded; replaced by NSDI '20 abstract (`mig-aws-firecracker-nsdi20.md`), Firecracker `README.md`, and AWS Kani blog (`mig-aws-kani-rust.md`). |
| Tenable Medium post (`medium.com/tenable-techblog/optimizing-700-cpus-away-with-rust-...`) | HTTP 403 | Excluded as primary; Tenable latency/CPU/memory figures are explicitly tagged as **secondary citations** quoted inside AWS's Sustainability blog (`mig-aws-sustainability-rust.md`). |
| Microsoft MSRC 2019 post (`why-rust-for-safe-systems-programming`) | Index redirect | Excluded as primary; Microsoft Windows coverage relies on `microsoft/windows-rs` (`mig-ms-windows-rs-repo.md`) and `microsoft/windows-drivers-rs` (`mig-ms-windows-drivers-rs.md`). |
| Old Google Security Blog slugs (`rust-in-the-linux-kernel.html`, `eliminating-memory-safety-vulnerabilities-at-the-source.html`) | HTTP 404 | Excluded; replaced by actual verified post URLs (`rust-in-linux-kernel.html`, `eliminating-memory-safety-vulnerabilities-Android.html`). |

---

## 2. Cloudflare — Pingora (C/Lua NGINX -> Rust) & Oxy (Greenfield Rust)

**Primary sources**: Yuchen Wu & Andrew Hauck (2022-09-14, `mig-cloudflare-pingora-2022.md`); Yuchen Wu, Edward Wang & Andrew Hauck (2024-02-28, `mig-cloudflare-pingora-open-source-2024.md`); Ivan Nikulin (2023-03-02, `mig-cloudflare-oxy.md`).

### Architectural Bottlenecks in Legacy C + Lua (NGINX / OpenResty)
1. **Process-per-worker isolation**: NGINX pins each request to one worker process, causing CPU imbalance across cores and fragmenting origin TCP/TLS connection pools per worker. Scaling up worker count degraded connection reuse.
2. **Memory safety and dynamic-scripting costs**: C modules carried memory-corruption risks even for experienced engineers, while Lua lacked static type guarantees for complex routing logic and forced copying/allocating garbage-collected strings from C structures on header access.

### Rust Architecture (`tokio` Multithreaded Work-Stealing)
- **Pingora**: Single multithreaded async Rust architecture (`tokio`) sharing lock-free / `Arc` origin connection pools across all worker threads, zero-copy header access, a custom permissive HTTP parser supporting non-RFC status codes (`599`–`999`), `#[async_trait]` request-filter callbacks mirroring OpenResty lifecycle hooks (`*_by_lua`), and zero-downtime graceful restarts. Open-sourced under Apache-2.0 in February 2024.
- **Oxy**: Reusable greenfield Rust proxy framework (`tokio` + `hyper` + BoringSSL + `#[oxy_app_settings]` macro + typed `OxyExt` extension contexts, seccomp hardening, and TypeScript-based integration testing) powering Cloudflare Zero Trust Gateway and iCloud Private Relay.

### Verified Production Metrics & Caveats
| Metric / Dimension | Verified Result | Source & Caveats |
| --- | --- | --- |
| Production traffic scale | **>1 trillion requests/day** (2022); **nearly a quadrillion Internet requests** served by Feb 2024 | `mig-cloudflare-pingora-2022.md`, `mig-cloudflare-pingora-open-source-2024.md` |
| CPU & memory resource usage | **~1/3** of legacy NGINX CPU and memory (**~70% less CPU**, **~67% less memory**) at equivalent load | `mig-cloudflare-pingora-2022.md` |
| End-user latency (TTFB) | **-5 ms** median TTFB; **-80 ms** 95th-percentile TTFB across overall traffic | `mig-cloudflare-pingora-2022.md` |
| Origin connection reuse | **1/3** as many new origin connections/sec overall; one major customer improved reuse from **87.1% -> 99.92%** (**160x** reduction in new origin connections), saving **434 years of TCP/TLS handshake time/day** | `mig-cloudflare-pingora-2022.md` |
| Service reliability | **0 service-code crashes** across hundreds of trillions of requests; rare crashes surfaced an upstream Linux kernel bug (`lkml.org/lkml/2022/3/15/6`) and hardware faults | `mig-cloudflare-pingora-2022.md` |
| Framework developer leverage (Oxy) | Teams ship production privacy proxies in **<200 lines** of Rust application code | `mig-cloudflare-oxy.md` |
| Documented caveats | Pingora 2024 open-source release still listed **HTTP/3 on the roadmap** (HTTP/1, HTTP/2, gRPC, WebSocket supported); custom HTTP parser was required because strict RFC parsers broke real-world Internet traffic; OpenSSL/BoringSSL C libraries remain in the TLS stack | `mig-cloudflare-pingora-open-source-2024.md`, `mig-cloudflare-pingora-2022.md` |

---

## 3. Discord — Read States (`Go -> Rust`) & Member List (`Elixir -> Rustler NIF`)

**Primary sources**: Jesse Howarth (2020-02-04, initial port May 2019, `mig-discord-go-to-rust.md`); Matt Nowack (2019-05-17, `mig-discord-rust-elixir-nif.md`).

### Case A: Read States Service (`Go -> Rust`)
- **Workload**: Billions of Read States (one per User per Channel), millions of users, tens of millions of Read States cached per server LRU, hundreds of thousands of atomic cache updates/sec, and tens of thousands of Cassandra writes/sec.
- **Why Go failed despite tuning**: Go's runtime (`src/runtime/proc.go`) forces a garbage collection pass at least once every **2 minutes** regardless of allocation rate. Even with minimal allocations, GC scanned the entire multi-million-entry LRU heap, triggering CPU and latency spikes every ~2 minutes. Adjusting `SetGCPercent` did not remove the forced 2-minute sweep; shrinking or partitioning the LRU cache reduced GC spikes only by causing more Cassandra cache misses and degrading P99 latency.
- **Measured Rust results**:
  - Ownership/RAII immediately deallocated evicted LRU entries without heap scans, eliminating the 2-minute CPU and tail-latency spikes completely.
  - A basic, unoptimized Rust implementation already outperformed the heavily hand-tuned Go service. After profiling (`BTreeMap` instead of `HashMap` in the LRU cache to reduce memory, fewer copies, modern concurrency metrics), Rust **outperformed Go on latency, CPU, and memory simultaneously**.
  - Discord raised LRU capacity to **8 million Read States** per host; average response time dropped into **microseconds** and maximum `@mention` latency dropped into **milliseconds**.
  - Upgrading `tokio` to `0.2` reduced fleet CPU further with no application rewrite.

### Case B: Guild Member List (`Elixir BEAM -> Rustler NIF`)
- **Workload**: Maintaining sorted member lists of up to **250,000–1,000,000** users across guilds serving **>11 million concurrent users**.
- **Bottleneck in pure Elixir**: Immutable BEAM data structures stalled large mutations (`List` append at 250k items: **170,000 µs**; Erlang `ordsets`: **27,000 µs**; custom dynamic `OrderedSet`: **4–640 µs**).
- **Rust NIF (`Rustler` + `sorted_set_nif`) results**:
  - Initial integer PoC: **0.4–2.85 µs** add latency.
  - Full Erlang-term `SortedSet` NIF across **5,000–1,000,000** items: **0.61 µs** best-case, **3.68 µs** worst-case—well inside the BEAM **1 ms** scheduler reduction budget, avoiding dirty-scheduler complexity and zero-impacting BEAM memory pressure while relying on `Rustler` safety guarantees to prevent VM crashes.
- **Caveat & architectural lesson**: Discord did **not** rewrite its Elixir real-time messaging layer in Rust; it isolated only the mutation-heavy hot-path data structure behind a safe NIF boundary, preserving Elixir's actor concurrency for control logic.

---

## 4. Figma — Multiplayer Sync Server (`TypeScript / Node.js -> Per-Doc Rust Child Process`)

**Primary source**: Evan Wallace (2018-05-02, `mig-figma-rust-in-production.md`).

- **Bottleneck in TypeScript / Node.js**: Single-threaded Node.js workers froze all documents pinned to a worker whenever one large document serialized or synced. Isolating one Node.js process per document was infeasible due to V8 VM memory overhead, forcing manual routing of "heavy" documents to a separate pool.
- **Incremental child-process architecture**: Moved only the performance-critical serialization/sync engine into **one Rust OS child process per document**, communicating with the Node.js host over `stdin`/`stdout` (`stderr` for logs).
- **Measured results**: Rust's minimal per-process memory footprint made per-document OS process isolation affordable, and document **serialization became >10x faster** (order-of-magnitude server-side speedup).
- **Documented 2018 drawbacks and pragmatic workarounds**:
  1. *Pre-NLL borrow checker friction*: Worked around by keeping a simple single-event-loop lifetime structure (data lived either for the process or one message cycle).
  2. *No `Result` stack traces*: Worked around by converting errors to strings via a macro capturing file/line/column.
  3. *Immature ecosystem crates*: Two Rust compression crates used by Servo exhibited subtle correctness bugs risking data loss; Figma linked a C compression library via LLVM/FFI instead.
  4. *Complex `futures` 0.1 nested type errors*: Pre-`async/await` HTTP/WebSocket handling produced C++-template-like compiler errors, prompting Figma to **keep network/WebSocket handling in Node.js** rather than rewriting the full server.

---

## 5. AWS — Firecracker, S3 ShardStore, Kani Formal Verification, & Sustainability

**Primary sources**: Agache et al. (NSDI '20, `mig-aws-firecracker-nsdi20.md`); Firecracker `README.md` (`mig-aws-firecracker-readme.md`); Rahul Kumar (2023-11-06, `mig-aws-kani-rust.md`); Bornholt et al. (SOSP 2021, `mig-aws-shardstore-sosp.md`); Shane Miller & Carl Lerche (2022-02-11, `mig-aws-sustainability-rust.md`).

### Firecracker MicroVM VMM & Kani Model Checking
- **Scale & mechanism**: Minimalist Rust VMM built on Linux KVM (or AWS Nitro Sandbox) with thread-specific `seccomp` filters and a cgroup/namespace `Jailer` process, powering AWS Lambda and AWS Fargate across **millions of production workloads and trillions of requests/month** with **~150 ms** microVM startup time (`mig-aws-firecracker-nsdi20.md`, `mig-aws-kani-rust.md`).
- **Why `rustc` alone was insufficient**: Compiler memory safety did not prevent arithmetic, specification, or untrusted-guest boundary bugs. Applying the **Kani Rust Verifier** (model checker) to Firecracker uncovered:
  - **5 bugs** in the I/O rate limiter, including a rounding error allowing guest VMs to exceed prescribed I/O bandwidth by up to **0.01%**.
  - **1 VirtIO bug** where an untrusted guest could configure a virtio queue overlapping MMIO memory, crashing Firecracker on boot.
  - Several misconfigured unit tests exposed by verification assertions.
- **Additional Kani evidence (`mig-aws-kani-rust.md`)**: In the `hifitime` crate (`PR #192`), Kani uncovered **at least 8 categories of boundary bugs** (partial equality, negation, addition, subtraction near zero/min/max `Duration` bounds) despite **>74 existing integration tests**. AWS also demonstrated integrating Kani with `Bolero` fuzzing and an iterative **ChatGPT + Kani** verify-repair loop.

### Amazon S3 ShardStore
- **Source**: Bornholt et al. (SOSP 2021, `mig-aws-shardstore-sosp.md`).
- **Mechanism**: New production Rust key-value storage node for Amazon S3 validated with **lightweight formal methods**—decomposing correctness into independent properties and checking the Rust implementation against executable reference models rather than attempting full end-to-end theorem proving.
- **Measured result**: Prevented **16 bugs** from reaching production (including subtle crash-consistency and concurrency defects), while remaining extensible by non-formal-methods engineers during active feature development.

### Sustainability, Energy, Secondary Tenable Citation, & Human Learning Cost
- **Energy benchmark *(secondary citation of Pereira et al., SLE 2017, inside `mig-aws-sustainability-rust.md`)*:** Across 10 benchmark tasks implemented in 27 languages, C and Rust were **~50% more energy-efficient than Java** and **~98% more energy-efficient than Python**, while matching C execution time.
- **Tenable JS -> Rust migration *(secondary citation inside `mig-aws-sustainability-rust.md`; direct Medium URL returned HTTP 403)*:** Replacing a JavaScript sidecar metric-filtering agent with Rust reportedly achieved **~50% latency improvement** (median and P95), **75% CPU reduction** (~1,000 cores -> ~300+ cores on chart), and **95% memory reduction** (~650 GB -> ~100 GB on chart).
- **Documented human-learning caveat (`mig-aws-sustainability-rust.md`)**: In the 2020 Rust Survey (>8,000 respondents), only ~100 identified as experts, and **55% of developers who stopped using Rust** cited learning or productivity friction. AWS estimated **3–6 months** of study with subject-matter-expert (SME) support for experienced engineers to become productive.

---

## 6. Google (Android & Linux Kernel) & Microsoft (`windows-rs`, `windows-drivers-rs`)

**Primary sources**: Wedson Almeida Filho (2021-04-14, `mig-google-linux-kernel-2021-body.md`); Jeff Vander Stoep (2022-12-01, `mig-google-android-13-2022.md`); Jeff Vander Stoep & Alex Rebert (2024-09-25, `mig-google-android-2024-body.md`); Linux Kernel 7.4.0-rc3 Rust Docs (`mig-linux-kernel-rust-docs.md`, `mig-linux-kernel-rust-guidelines.md`); Microsoft `windows-drivers-rs` (`mig-ms-windows-drivers-rs.md`) & `windows-rs` (`mig-ms-windows-rs-repo.md`).

### Google Android & Vulnerability Lifetime Math (2019–2024)
- **Longitudinal Android decline**:
  - Annual memory-safety vulnerabilities dropped **223 (2019) -> 85 (2022)** (`mig-google-android-13-2022.md`), with 2024 tracking **27** through the September security bulletin (extrapolated to **36** for full-year 2024, `mig-google-android-2024-body.md`).
  - Memory-safety share of Android vulnerabilities fell **76% (2019) -> 35% (2022) -> 24% (2024)** (`mig-google-android-13-2022.md`, `mig-google-android-2024-body.md`).
  - **Android 13 milestone (2022)**: First release with a majority of new code in memory-safe languages; **~1.5M LOC Rust (~21% of new native code)** across Keystore2, UWB, DNS-over-HTTP3, and AVF with **0 memory-safety vulnerabilities** found to that date. In 2022, memory-safety bugs still accounted for **86%** of critical-severity and **89%** of remotely exploitable Android bugs (and **78%** of confirmed in-the-wild Android exploits over prior years).
- **Exponential vulnerability decay (`3.4x–7.4x`)**: Citing Alexopoulos et al. (USENIX Security '22, *secondary citation inside `mig-google-android-2024-body.md`*) alongside internal Android/Chromium lifetimes (2.5-year average lifetime), **5-year-old code exhibits 3.4x to 7.4x lower vulnerability density than new code**. Consequently, prioritizing memory-safe **new code + safe FFI interop** (`Crubit`, `autocxx`, `diplomat`, backed by Google's **$1,000,000** Rust Foundation interop grant) yields compounding risk drops without rewriting stable legacy C/C++.
- **Removing mitigation tax**: Eliminating C++ IPC/process sandboxing made **Chromium's Rust QR code generator 20x faster** (`mig-google-android-2024-body.md`), and Android's in-process Rust UWB stack (containing only **2 `unsafe` blocks**) saved several MB of RAM and IPC latency (`mig-google-android-13-2022.md`).
- **Stability metric**: Android observed Rust's emergency rollback rate was **less than half** that of C++ (`mig-google-android-2024-body.md`).

### Linux Kernel Rust (`#![no_std]` Driver Invariants)
- **Compile-time safety in `rust_semaphore` vs. C (`mig-google-linux-kernel-2021-body.md`)**:
  - `Mutex<SemaphoreInner>` makes unlocked field access uncompilable (unlike C's `struct mutex` + separate fields).
  - `IoctlCommand::dispatch` + `UserSlicePtrReader` / `UserSlicePtrWriter` enforces read-once semantics (eliminating user-space TOCTOU double-reads), buffer sizes encoded in ioctl numbers, read/write direction separation, and `!Send` / `!Sync` (compile-time rejection of cross-thread user-pointer transfer) with zero dynamic-dispatch overhead via monomorphization.
- **Official Kernel Documentation & Guidelines (Linux 7.4.0-rc3, `mig-linux-kernel-rust-docs.md`, `mig-linux-kernel-rust-guidelines.md`)**:
  - Kernel Rust links only `core` (`#![no_std]`, no `std`).
  - Build/lint verification uses `make LLVM=1 CLIPPY=1` (explicitly warning that Clippy alters build steps/code generation and must not be used for production builds), `make LLVM=1 rustdoc`, and `make LLVM=1 rustfmtcheck`.
  - Mandatory machine-checked/reviewed unsafe discipline: `# Safety` doc sections on every `unsafe fn` and `// SAFETY:` comments on every `unsafe` block; vertical `rustfmt` import style with trailing `//` to minimize rebase conflicts.

### Microsoft Windows Rust Tooling (`windows-rs` & `windows-drivers-rs`)
- **`microsoft/windows-rs` (`mig-ms-windows-rs-repo.md`)**: Generates typed Win32/COM/WinRT Rust projections via `windows-bindgen` alongside modular focused crates (`windows-core`, `windows-result`, `windows-strings`, `windows-link`, `windows-services`, `windows-registry`). Explicitly advises reusable libraries to avoid the heavy `windows` and `windows-sys` umbrella crates to prevent dependency bloat and version conflicts.
- **`microsoft/windows-drivers-rs` (`mig-ms-windows-drivers-rs.md`)**: Provides `wdk-build`, `wdk-sys`, `wdk`, `wdk-panic`, `wdk-alloc`, and `wdk-macros` for WDM, KMDF (`v1.33` on crates.io), and UMDF (`v2.33`) drivers using `#![no_std]` and `panic = "abort"`. **Explicit caveat**: The README marks `windows-drivers-rs` as **early-stage development and not yet recommended for production use**, requiring `libclang` (LLVM 17.0.6, flagging an LLVM 18 ARM64 bindgen bug), `eWDK`, and `cargo-make` (transitioning to `cargo-wdk`).
