---
title: "Academic LLM + Rust Verification Loops & Tier-1 Compiler/Cargo Shift-Left"
description: "Empirical quantitative results and ablation failure boundaries from RustAssistant, C2SaferRust, Weiss et al. (SANER 2026), LLMloop (ICSME 2025), AutoVerus (OOPSLA 2025), and KVerus (ASE 2026), mapped to Rust 1.100.0 and Cargo 1.100.0 Tier-1 checks."
date: "2026-11-18"
source_urls:
  - "https://arxiv.org/abs/2308.05177"
  - "https://arxiv.org/html/2308.05177v1"
  - "https://arxiv.org/abs/2501.14257"
  - "https://arxiv.org/html/2501.14257v2"
  - "https://arxiv.org/abs/2512.02567"
  - "https://arxiv.org/html/2512.02567v2"
  - "https://arxiv.org/abs/2603.23613"
  - "https://arxiv.org/html/2603.23613v1"
  - "https://arxiv.org/abs/2409.13082"
  - "https://arxiv.org/abs/2605.03822"
  - "https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/"
  - "https://doc.rust-lang.org/stable/cargo/reference/lints.html"
raw_sources:
  - "sources/rust/mig-arxiv-2308-05177-rustassistant.md"
  - "sources/rust/mig-arxiv-2308-05177-full.md"
  - "sources/rust/mig-arxiv-2501-14257-c2saferrust.md"
  - "sources/rust/mig-arxiv-2501-14257-full.md"
  - "sources/rust/mig-arxiv-2512-02567-c2rust-feedback.md"
  - "sources/rust/mig-arxiv-2512-02567-full.md"
  - "sources/rust/mig-arxiv-2603-23613-llmloop.md"
  - "sources/rust/mig-arxiv-2603-23613-full.md"
  - "sources/rust/mig-arxiv-2409-13082-autoverus.md"
  - "sources/rust/mig-arxiv-2605-03822-kverus.md"
  - "sources/rust/mig-rust-1-100-0.md"
  - "sources/rust/mig-cargo-lints.md"
category: "Academic & Primary Sources — LLM Verification Loops and Rust 1.100.0 Shift-Left"
summary: "Synthesizes six peer-reviewed and arXiv empirical studies on LLM compiler repair, neurosymbolic C->Rust translation, differential fuzzing feedback loops, multi-stage test/mutation pipelines, and Verus proof synthesis, and maps Rust/Cargo 1.100.0 primitives to Tier-1 compile-time verification."
---

# Academic LLM + Rust Verification Loops & Tier-1 Shift-Left

> [!NOTE]
> **Continuity & Provenance Scope**:
> This dossier extends `04-openai-godaddy-anthropic-agentic-rust.md` (which covers Mündler et al., PLDI 2025, `arXiv:2504.09246`, evaluated on simply-typed lambda calculus and TypeScript; its full HTML `2504.09246v2` returned HTTP 404 and is excluded). All quantitative results in Sections 1–6 below are verified directly against full HTML papers (`2308.05177`, `2501.14257`, `2512.02567`, `2603.23613`) or official arXiv abstracts (`2409.13082`, `2605.03822`).

---

## 1. Comparative Matrix of Empirical Studies

| Study & Venue | Target & Loop Architecture | Headline Measured Results | Critical Ablation / Failure Boundary |
| --- | --- | --- | --- |
| **RustAssistant** — Deligiannis et al. (`arXiv:2308.05177`, Microsoft Research) | Iterative `rustc` / `cargo` diagnostic repair loop on 270 micro-benchmarks, 50 Stack Overflow tasks, 182 failing commits (925 errors) in Top-100 crates | GPT-4: **92.59%** (`250/270`, `N=5`) micro-benchmarks; **74%** (`37/50`, `N=1`) Stack Overflow; **91.46%** (`846/925`) errors & **73.63%** (`134/182`) commits fixed on Top-100 crates | Turning off **error grouping** crashes GPT-3.5 (`N=5`) Top-100 error fix rate from **55.03% -> 13.95%** (`129/925`) due to cascading edit blow-up; structured prompt design lifts GPT-3.5 micro-benchmark fixes from **10.74% -> 58.15%+** |
| **C2SaferRust** — Nitin et al. (`arXiv:2501.14257`) | Neurosymbolic pipeline: deterministic `C2Rust` -> bottom-up slice decomposition -> LLM idiomatic refactor + E2E tests on 7 GNU Coreutils + Laertes | Across all Coreutils functions: raw ptr decls **-25% avg (up to -38%)**, raw ptr derefs **-22% avg (up to -27%)**, unsafe lines **-24% avg (up to -28%)**, unsafe casts **-30% avg (up to -36%)**, **100% E2E test pass** | Beats static-only baselines (`Laertes`, `crown`, which sometimes *increased* unsafe code); external C FFI boundaries (`safe_read`, `error`) limit unsafe-call reduction to **-8% avg (up to -14%)** |
| **Weiss et al.** — Bosch Research (SANER 2026, `arXiv:2512.02567`) | Generate-and-check C -> Rust (`rustc` + `clippy` + differential fuzzing) on 50 embedded/public C files x 20 runs x 51 perturbations | GPT-4o mini `pass@5`: compilation **0.88 (<=1 iter) -> 0.98 (<=2) -> 1.00 (<=5)**; fuzzing equivalence **0.69 -> 0.78 -> 0.79**; first feedback iter adds **up to 24%** | **1) Loops equalize models**: `pass@1` ~50% gap (GPT-4o mini vs. Phi-4) narrows to **13%** (`Phi-4` beats GPT models for `k in [4, 11]`). **2) Compiles != equivalent** (`1.00` vs `0.79`). **3) Size cliff**: files **>1,000 tokens** fail in most cases |
| **LLMloop** — Ravi et al. (ICSME 2025, `arXiv:2603.23613`) | 5-loop automated pipeline (Compile -> Given Tests -> Static Analysis -> LLM/EvoSuite Tests -> Mutation Analysis) on 164 HumanEval-X tasks x 10 runs (`GPT-4o-mini`) | `pass@1`: **71.65% -> 80.85%** (+9.2 pp, `117.50 -> 132.60` solved); `pass@10`: **76.22% -> 90.24%** (+14.02 pp) | **Evaluated on Java** (not Rust); compilation loop yields largest single lift (`71.65% -> 76.40%`), given tests reach `79.51%`, static analysis `79.57%`, and generated tests + mutation reach `80.85%` |
| **AutoVerus** — Yang et al. (OOPSLA 2025, `arXiv:2409.13082`, abstract) | Multi-agent LLM network (preliminary proof, generic refinement, error-driven debugging) for Verus formal Rust proofs on 150 tasks | Automatically generates verified proofs for **>90%** of 150 tasks; **>50%** solved in **<30 s** or **<=3 LLM calls** | Single-file scope; vulnerable to Verus toolchain changes and cross-module dependencies (see KVerus comparison below) |
| **KVerus** — Liu et al. (ASE 2026, `arXiv:2605.03822`, abstract) | Retrieval-augmented self-adaptive Verus verification (dependency-aware program analysis + semantic lemma indexing + error-driven repair) | **80.2%** vs **56.9%** (`AutoVerus`) across 3 single-file benchmarks; **51.0%** vs **4.5%** multi-round baseline on 3 repo-level benchmarks; **23 upstream proofs (21.0% of proof code)** accepted in Asterinas Rust OS kernel | Identifies the **Semantic-Structural Gap**: without dependency metadata and lemma retrieval, repo-scale multi-file proof synthesis collapses to **4.5%** |

---

## 2. Detailed Evidence & Ablation Boundaries

### 2.1 `RustAssistant` (`arXiv:2308.05177`, `mig-arxiv-2308-05177-full.md`)
- **Mechanism**: Compiles Rust crates with `cargo`, groups diagnostics, prompts the LLM with localized code context to emit a structured `ChangeLog` diff format, and iteratively reapplies and re-checks fixes.
- **Ablation proof against naive one-error-at-a-time loops (Table 4)**:
  - With error grouping enabled, GPT-3.5 (`N=5`) fixed **55.03%** of Top-100 crate compilation errors (`509/925`) and **56.04%** of commits.
  - Disabling error grouping (fixing one error at a time from an ungrouped bag) collapsed GPT-3.5 (`N=5`) to **13.95%** of errors (`129/925`) and **32.42%** of commits (`59/182`)—and at `N=1` to **4.97%** (`46/925`) errors and **9.89%** (`18/182`) commits—because ungrouped edits cascaded into expanding error floods on unfixable spots instead of gracefully skipping them.
- **Prompt-format ablation (micro-benchmarks, GPT-3.5)**: Moving from `ChangeLog-basic` (`P1`: **10.74%**, `236` format failures) -> `Line prefixes` (`P2`: **24.07%**, `197` format failures) -> `Localization` (`P3`: **58.15%**, `67` format failures) demonstrated that exact line localization and diff formatting account for most of the gain before model scaling (`GPT-4` reaches **92.59%**).

### 2.2 `C2SaferRust` (`arXiv:2501.14257`, `mig-arxiv-2501-14257-full.md`)
- **Why pure transpilation + static analysis hits a ceiling**: `C2Rust` preserves C semantics faithfully but produces non-idiomatic `unsafe` Rust with raw pointers everywhere. Purely static refactoring tools (`Laertes`, `crown`) actually *increased* unsafe lines or calls on several benchmarks (negative `%Δ` in Table III, e.g., `bzip2` `-4%` to `-14%`).
- **Neurosymbolic decomposition**: `C2SaferRust` slices `C2Rust` output bottom-up into small translation units (functions and sub-blocks), supplies call-site/type context to an LLM (`gpt-4o-mini` in the Coreutils evaluation at <$0.70 per program), propagates signature changes to callers, and validates **100%** of transformations against end-to-end Bash/Perl test suites.
- **Residual ceiling**: On the 7 GNU Coreutils programs (`split`, `pwd`, `cat`, `truncate`, `uniq`, `tail`, `head`), raw pointer declarations dropped **25%** avg (**38%** max on `cat`), dereferences **22%** avg (**27%** max on `uniq`), unsafe lines **24%** avg (**28%** max on `uniq`), and unsafe casts **30%** avg (**36%** max on `tail`). When filtered strictly to test-covered functions (Table I), reductions were **13%** decls, **13%** derefs, **14%** unsafe lines, **7%** unsafe calls, and **29%** unsafe casts. Remaining `unsafe` concentrated around unmigrated C FFI calls (`safe_read`, `error`) and global C struct definitions.

### 2.3 Weiss et al. — Feedback Loops vs. Differential Fuzzing (SANER 2026, `arXiv:2512.02567`, `mig-arxiv-2512-02567-full.md`)
- **Setup**: 50 C files (embedded and public) translated across 20 stochastic runs and 51 semantic-preserving code perturbations, checked sequentially by `rustc` compilation, `clippy`, and differential fuzzing equivalence against the original C binary.
- **Three decisive empirical findings**:
  1. **Diminishing marginal returns after iteration 1–2**: On `GPT-4o mini` (`pass@5`), compilation rose **0.88** (`<=1` iter) -> **0.98** (`<=2`) -> **1.00** (`<=4–5`), while fuzzing equivalence rose **0.69** (`<=1`) -> **0.78** (`<=2`) -> **0.79** (`<=5`). Across models (`GPT-4o mini`, `o3-mini`, `GPT-5 mini`), the first feedback iteration captured the bulk of the gain (**up to 24%**).
  2. **Feedback loops neutralize raw model gaps**: Without feedback (`pass@1`), `GPT-4o mini` outperformed open-weight `Phi-4` by **~50%**; adding feedback loops narrowed the gap to **13%**, and combining feedback with `k in [4, 11]` repetitions made `Phi-4` outperform both `GPT-3.5 Turbo` and `GPT-4o mini` before plateauing near `k ≈ 10`.
  3. **The 1,000-token complexity cliff & semantic gap**: Files `<=500` tokens almost always succeeded, `500–1,000` tokens sometimes succeeded, and files **>1,000 tokens failed in most cases**. Crucially, **1.00 compilation success yielded only 0.79 differential fuzzing equivalence**, leaving **~21%** of compiling translations semantically broken.

### 2.4 `LLMloop` (ICSME 2025, `arXiv:2603.23613`) & `AutoVerus` / `KVerus` (`arXiv:2409.13082`, `2605.03822`)
- **Multi-tier loop evidence (`LLMloop`, `mig-arxiv-2603-23613-full.md`)**: Even though evaluated on Java (164 HumanEval-X tasks x 10 runs with `GPT-4o-mini`), `LLMloop` quantifies the staged verification ladder:
  - Baseline (no loop): **71.65%** `pass@1` (**76.22%** `pass@10`)
  - + Loop 1 (Compilation): **76.40%** `pass@1`
  - + Loop 2 (Given Tests): **79.51%** `pass@1`
  - + Loop 3 (Static Analysis, PMD): **79.57%** `pass@1`
  - + Loops 4–5 (LLM/EvoSuite Tests + Mutation Analysis): **80.85%** `pass@1` (**90.24%** `pass@10`)
- **Formal proof synthesis (`AutoVerus` & `KVerus`)**: Moving from isolated single-file Verus benchmarks (**>90%** on 150 tasks in `AutoVerus`; **80.2%** vs `AutoVerus` **56.9%** in `KVerus`) to multi-file repositories exposed a **Semantic-Structural Gap**: naive multi-round prompting collapsed to **4.5%**, whereas `KVerus`'s dependency-aware analysis and lemma retrieval reached **51.0%** across three repo benchmarks and produced **23 upstream-accepted proofs (21.0% of proof code)** in the Asterinas Rust OS kernel.

---

## 3. Mapping Rust 1.100.0 & Cargo 1.100.0 to Tier 1 (`cargo check`)

**Primary sources**: Announcing Rust 1.100.0 (2026-11-12, `mig-rust-1-100-0.md`); The Cargo Book — Lints (`mig-cargo-lints.md`).

Because feedback-loop studies show that compiler diagnostics drive the largest single accuracy jump (`+24%` in Weiss et al.; `91.46%` error repair in `RustAssistant`), encoding more invariants into **Tier 1 (`cargo check`)** directly shrinks downstream runtime and review defects:

| Rust / Cargo 1.100.0 Feature | Exact Mechanism / Config | Defect Class Previously Caught Late | How 1.100.0 Shifts It to Tier 1 (`cargo check`) |
| --- | --- | --- | --- |
| **Never type (`!`) & `Infallible = !`** | `std::primitive::never` (`!`) stabilized in all type positions; `core::convert::Infallible` becomes `pub type Infallible = !`; never-type fallback changed from `()` to `!` across 2015/2018/2021 editions | Unnecessary `.unwrap()` / `.expect()` panic sites on infallible `Result<T, Infallible>`; dead branches hidden by `()` fallback | `let Ok(v) = res;` on `Result<T, !>` is exhaustively checked by `rustc` with zero panic sites; `!` fallback exposes unreachable dead code at compile time |
| **`core::mem::DropGuard`** | `DropGuard::new(val, \|v\| ...)` (`Deref`/`DerefMut`) + `DropGuard::dismiss(guard)` (associated function avoiding `DerefMut` collisions) | Half-mutated state or forgotten rollback on `?` early returns or panics (caught only by Tier 2 tests or Tier 3 review) | Encodes transactional all-or-nothing rollback into RAII scope types; `rustc` guarantees cleanup executes on every unwind/return path unless explicitly `dismiss`ed |
| **`core::mem::conjure_zst`** | `pub const unsafe fn conjure_zst<T>() -> T` | Ad-hoc `mem::transmute(())` or `MaybeUninit::uninit().assume_init()` bypassing ZST capability tokens (e.g., PyO3 `Python<'py>`) | Standardizes ZST fabrication behind one grep-able `unsafe` symbol (panicking if `size_of::<T>() != 0`, requiring inhabitedness and caller invariants) for Tier 3 `// SAFETY:` auditing |
| **Cargo lints (`[lints.cargo]`)** | `unused_dependencies`, `unused_workspace_dependencies`, `missing_lints_inheritance`, `text_direction_codepoint_in_{comment,literal}` (Trojan Source defense) | Dead dependencies bloated by agentic generation; omitted workspace lint inheritance; bidirectional Unicode attacks | Runs inside `cargo check` across all package targets without `rustc`'s `unused_crate_dependencies` multi-bin false positives *(caveat: `cargo check --bin foo` skips `[dependencies]`, and `[dev-dependencies]` are not checked; move version pins to `[target."cfg(false)".dependencies]`)* |
| **Step-based `build-dir` hashing** | Organizes `build-dir/<profile>/build/<pkg>/<HASH>/` by build step instead of `deps/`/`.fingerprint/` | Cross-worktree cache collisions and missed/extra rebuilds when sharing caches across parallel agents or git worktrees | Applies build-configuration hashes consistently across all build artifacts *(caveat: breaks scripts/tests assuming `target/<profile>/deps/` paths)* |
| **Dependency cooldowns (`min-publish-age`)** | `.cargo/config.toml`: `[registry] global-min-publish-age = "3 days"` (override: `CARGO_RESOLVER_INCOMPATIBLE_PUBLISH_AGE=allow`) | Automated `cargo update` pulling freshly compromised crates before security scanners react | Enforces resolution-time publish-age quarantine *(caveat: ignores versions lacking `pubtime`, does not apply to `cargo install`, and does not re-check already-locked `Cargo.lock` entries)* |

---

## 4. What `rustc` Alone Still Misses (Why Multi-Tier Verification Remains Mandatory)

Even with Rust 1.100.0 and `[lints.cargo]`, the empirical evidence in this dossier establishes four hard limits of Tier 1 compilation alone:

1. **Compiles != semantically equivalent**: Weiss et al. (`arXiv:2512.02567`) measured **1.00** `pass@5` compilation vs. **0.79** differential fuzzing equivalence—roughly **21%** of compiling LLM translations silently altered program behavior.
2. **Specification, arithmetic, and boundary bugs**: AWS Kani (`mig-aws-kani-rust.md`) found **5** rate-limiter bugs (including a **0.01%** bandwidth overshoot) and **1** VirtIO MMIO boot crash in compiling, type-safe Firecracker Rust, plus **8** boundary-bug categories in `hifitime` despite **74** integration tests.
3. **Crash-consistency and concurrency protocol bugs**: Amazon S3 ShardStore (`mig-aws-shardstore-sosp.md`) required executable reference models to catch **16** production bugs in safe/concurrent Rust.
4. **Unit-size and cross-file dependency cliffs**: Both `C2SaferRust` (bottom-up function slicing) and Weiss et al. (>1,000-token cliff) plus `KVerus` (`4.5% -> 51.0%` via dependency/lemma indexing) confirm that LLM repair and proof loops break down unless large targets are decomposed into bounded, context-indexed units and paired with Tier 2 execution (tests, mutation testing, differential fuzzing, or model checking).
