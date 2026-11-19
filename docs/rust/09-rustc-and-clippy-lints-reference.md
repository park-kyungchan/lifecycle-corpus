---
title: "rustc and Clippy Lints Reference"
description: "Official rustc lint levels, precedence, and core safety/correctness lints alongside Clippy lint groups, restriction/suspicious/nursery lints, and clippy.toml test-allowance keys."
date: "2026-11-18"
source_urls:
  - "https://doc.rust-lang.org/rustc/lints/levels.html"
  - "https://doc.rust-lang.org/rustc/lints/listing/allowed-by-default.html"
  - "https://doc.rust-lang.org/rustc/lints/listing/warn-by-default.html"
  - "https://doc.rust-lang.org/rustc/lints/listing/deny-by-default.html"
  - "https://doc.rust-lang.org/clippy/lints.html"
  - "https://doc.rust-lang.org/clippy/lint_configuration.html"
  - "https://clippy.rust-lang.org/stable/index.html"
raw_sources:
  - "sources/rust/1100-rustc-lint-levels.md"
  - "sources/rust/1100-rustc-allowed.md"
  - "sources/rust/1100-rustc-warn.md"
  - "sources/rust/1100-rustc-deny.md"
  - "sources/rust/1100-clippy-lints.md"
  - "sources/rust/1100-clippy-config.md"
  - "sources/rust/1100-clippy-stable-index.md"
category: "Primary Source — Official rustc & Clippy Lints Reference"
summary: "Primary-source reference for rustc lint levels and diagnostics, Clippy lint groups and restriction/suspicious/nursery lints, and clippy.toml test configuration keys."
---

# `rustc` and Clippy Lints Reference

> [!NOTE]
> **Provenance**: Verified directly against the official `rustc` Book (`lints/levels.html`, `allowed-by-default.html`, `warn-by-default.html`, `deny-by-default.html`) and official Clippy Documentation (`lints.html`, `lint_configuration.html`, and the stable Clippy lint index) captured in `sources/rust/1100-*`.

---

## 1. `rustc` Lint Levels, Attributes & Precedence

`rustc` defines six lint levels (`rustc/lints/levels.html`):

| Level | Behavior | CLI Flag | Attribute | Overridable? |
| --- | --- | --- | --- | --- |
| `allow` | Suppresses lint diagnostics | `-A <lint>` | `#[allow(...)]` | Yes |
| `expect` | Suppresses lint if emitted; triggers `unfulfilled_lint_expectations` if **not** emitted | *(none — attribute only)* | `#[expect(...)]` | Yes (except `force-warn`) |
| `warn` | Emits warning diagnostic without failing compilation | `-W <lint>` | `#[warn(...)]` | Yes |
| `force-warn` | Always emits a warning regardless of overrides or `--cap-lints` | `--force-warn <lint>` | *(none — CLI only)* | No |
| `deny` | Emits a compilation error | `-D <lint>` | `#[deny(...)]` | Yes (including `--cap-lints`) |
| `forbid` | Emits an error that cannot be lowered to `allow`/`warn`/`expect` by attributes or later flags | `-F <lint>` | `#[forbid(...)]` | Only via `--cap-lints` |

### 1.1 `reason` Parameter, CLI Ordering & Cargo `[lints]` Priority
- **Mandatory/explanatory `reason`**: All lint attributes support `reason = "..."`, displayed when the lint triggers (e.g., `#[expect(unused_mut, reason = "...")]`).
- **CLI flag ordering**: Later `-A`/`-W`/`-D` flags override earlier ones (e.g., `-D unused -A unused-variables`), except `force-warn` and `forbid` which cannot be overridden by subsequent level flags.
- **`--cap-lints LEVEL`**: Caps the maximum level of all lints (including `forbid`, excluding `force-warn`). Cargo passes `--cap-lints allow` to external registry dependencies.
- **Cargo `[lints.rust]` / `[lints.clippy]` priority**: In `Cargo.toml` (or `[workspace.lints.*]`), string values default to `priority = 0`. Give lint groups lower priority (e.g., `all = { level = "warn", priority = -1 }`) so specific lints at `priority = 0` take precedence.

---

## 2. Official `rustc` Lints

### 2.1 Safety, Expectations & Resource Lints

| Lint | Default Level | Official Description & Key Behavior |
| --- | --- | --- |
| `unsafe_code` | `allow` | Catches usage of `unsafe` blocks/functions/impls/traits and potentially unsound constructs (`no_mangle`, `export_name`, `link_section`, and as of `1.98.0` consistently all `unsafe` attributes). |
| `unsafe_op_in_unsafe_fn` | `allow` *(2015–2021)* / `warn` *(2024+)* | Detects unsafe operations inside `unsafe fn` bodies without an explicit nested `unsafe { ... }` block. |
| `unused_must_use` | `warn` | Detects unused results of expressions whose type is marked `#[must_use]` (including `Result`, `Future`, etc.; in `1.97.0+` `Result<T, E>` and `ControlFlow<B, C>` inherit `#[must_use]` equivalence from `T`/`C`). |
| `unfulfilled_lint_expectations` | `warn` | Triggers when a `#[expect(...)]` attribute suppresses zero occurrences of the expected lint (in `1.100.0+`, does not fire on `#[expect(dead_code)]` inside an item already covered by a dead parent's diagnostic). |
| `for_loops_over_fallibles` | `warn` | Checks for `for` loops iterating directly over `Option` or `Result` values (which silently execute 0 or 1 times). |
| `dropping_references` | `warn` | Detects calls to `std::mem::drop` (and in `1.100.0+`, `std::ptr::drop_in_place`) where the dropped type is `&T` / `&mut T` rather than an owned value (e.g., `drop(&guard)` failing to unlock a `MutexGuard`). |
| `dropping_copy_types` | `warn` | Detects calls to `std::mem::drop` (and in `1.100.0+`, `std::ptr::drop_in_place`) on `Copy` values, which copy the value and leave the original unaffected. |
| `undropped_manually_drops` | `deny` | Detects calls to `std::mem::drop` (and in `1.100.0+`, `std::ptr::drop_in_place`) on `std::mem::ManuallyDrop`, which does not drop the inner value. |
| `dead_code` | `warn` | Detects unused, unexported items (private functions, structs, fields, variants). |
| `dead_code_pub_in_binary` | `allow` *(1.97.0+)* | Detects unused `pub` items inside executable (binary) crates. |
| `unreachable_code` | `warn` | Detects unreachable statements/expressions (e.g., code after `return`, `panic!`, or `!` expressions). |
| `unreachable_patterns` | `warn` | Detects match arms/patterns shadowed by earlier irrefutable or overlapping patterns. |
| `unconditional_panic` | `deny` | Detects operations guaranteed to panic at runtime (e.g., division by zero `1 / 0`, out-of-bounds constant indexing, and as of `1.99.0` `chunks(0)` / `windows(0)`). |
| `unused_crate_dependencies` | `allow` | Detects external crate dependencies never referenced by the crate (note: crate-level; Cargo `1.100.0` `cargo::unused_dependencies` avoids cross-target false positives). |
| `linker_messages` | `warn` *(1.97.0+)* | Forwards warnings emitted by the linker; intentionally **excluded** from the `warnings` lint group (suppress explicitly if needed via `linker_messages = "allow"`). |
| `aligned_fields_in_packed` | `deny` *(1.100.0+)* | Detects fields with `#[repr(align(...))]` inside `#[repr(C, packed)]` types. |

---

## 3. Clippy Lint Groups (`clippy/lints.html`)

| Group | Default Level | Meaning & Official Guidance |
| --- | --- | --- |
| `clippy::correctness` | `deny` | Outright wrong or useless code; free of false positives. Fix rather than `#[allow]`. |
| `clippy::suspicious` | `warn` | Code that is very likely wrong or useless; fix or document locally if intentional. |
| `clippy::complexity` | `warn` | Unnecessarily complex code that can be simplified without changing semantics. |
| `clippy::perf` | `warn` | Patterns the optimizer cannot trivially optimize; easy wins to apply. |
| `clippy::style` | `warn` | Idiomatic style suggestions (opinionated; `#[allow]` freely if undesired). |
| `clippy::pedantic` | `allow` | Strict lints where occasional false positives are intentional to prevent false negatives; cherry-pick rather than enabling wholesale unless prepared for `#[allow]`s. |
| `clippy::restriction` | `allow` | Lints restricting specific Rust language/std features. **Official note**: enabling `#![warn(clippy::restriction)]` as a whole emits a Clippy warning; cherry-pick individual lints only. |
| `clippy::cargo` | `allow` | `Cargo.toml` manifest completeness checks for publishing crates. |
| `clippy::nursery` | `allow` | Experimental lints that may be buggy or incomplete; cherry-pick selectively. |
| `clippy::deprecated` | `allow` | Empty stubs preserving compatibility for `#[allow]` on removed lints. |

---

## 4. Official Clippy Lints (Key Cherry-Picked Lints)

Verified against `clippy.rust-lang.org/stable/index.html`:

| Lint | Group | Default Level | What It Checks & Why Used |
| --- | --- | --- | --- |
| `clippy::unwrap_used` | `restriction` | `allow` | Calls to `.unwrap()` or `.unwrap_err()` on `Result` and `.unwrap()` on `Option`. Enforces explicit error handling (`?`, `match`, `ok_or`) instead of panics. |
| `clippy::expect_used` | `restriction` | `allow` | Calls to `.expect()` or `.expect_err()` on `Result` and `.expect()` on `Option`. |
| `clippy::panic` | `restriction` | `allow` | Usage of `panic!()` in non-test code. |
| `clippy::unwrap_in_result` | `restriction` | `allow` | Calls to `.unwrap()` / `.expect()` inside functions whose return type is `Result`. |
| `clippy::panic_in_result_fn` | `restriction` | `allow` | Usage of `panic!` or assertions inside functions returning `Result`. |
| `clippy::todo` | `restriction` | `allow` | Usage of `todo!()`, which indicates unfinished code. |
| `clippy::unimplemented` | `restriction` | `allow` | Usage of `unimplemented!()`. |
| `clippy::dbg_macro` | `restriction` | `allow` | Usage of `dbg!()`, intended only for temporary debugging. |
| `clippy::print_stdout` / `clippy::print_stderr` | `restriction` | `allow` | Usage of `print!`/`println!` or `eprint!`/`eprintln!` (flags accidental debug printing in libraries). |
| `clippy::exit` | `restriction` | `allow` | Calls to `std::process::exit()` outside `main()` (which terminate immediately without running `Drop`). |
| `clippy::allow_attributes` | `restriction` | `allow` | Outer `#[allow(...)]` attributes, suggesting `#[expect(...)]` (`RFC 2383`) so stale suppressions are caught by `unfulfilled_lint_expectations`. |
| `clippy::allow_attributes_without_reason` | `restriction` | `allow` | `#[allow(...)]` (and `#[expect(...)]`) attributes lacking a `reason = "..."` string. |
| `clippy::debug_assert_with_mut_call` | `nursery` | `allow` | Calls taking `&mut` inside `debug_assert!`, `debug_assert_eq!`, and `debug_assert_ne!`, whose side effects vanish in release builds. *(Note: checks `&mut` parameter calls; does not catch interior mutability via `&self`.)* |
| `clippy::indexing_slicing` | `restriction` | `allow` | Slice/array indexing (`slice[i]`) or slicing (`slice[a..b]`) that may panic at runtime (encourages `.get(...)`). |
| `clippy::string_slice` | `restriction` | `allow` | Byte-index slice operations on `&str` / `String`, which panic if indices fall inside multi-byte UTF-8 codepoints. |
| `clippy::await_holding_lock` | `suspicious` | `warn` | Holding a non-async-aware `MutexGuard` (`std::sync` / `parking_lot`) across an `.await` point, risking deadlocks or panics. |
| `clippy::undocumented_unsafe_blocks` | `restriction` | `allow` | `unsafe` blocks and impls missing an explanatory `// SAFETY:` comment. |
| `clippy::multiple_unsafe_ops_per_block` | `restriction` | `allow` | `unsafe` blocks containing more than one unsafe operation. |
| `clippy::let_underscore_must_use` | `restriction` | `allow` | `let _ = <expr>` discarding a `#[must_use]` value. |
| `clippy::let_underscore_future` | `suspicious` | `warn` | `let _ = <expr>` discarding an unpolled `Future`. |
| `clippy::wildcard_enum_match_arm` | `restriction` | `allow` | Wildcard `_ =>` arms on enums (prevents silent misses when new variants are added). |

---

## 5. `clippy.toml` Configuration (`allow-*-in-tests` & Defaults)

Verified against `doc.rust-lang.org/clippy/lint_configuration.html`. Every `allow-*-in-tests` option below controls whether the corresponding lint ignores `#[test]` functions and `#[cfg(test)]` modules (leaving production library/binary code strictly checked even under `cargo clippy --all-targets`):

| `clippy.toml` Key | Default Value | Effect When `true` |
| --- | --- | --- |
| `allow-unwrap-in-tests` | `false` | Allows `unwrap_used` inside test functions / `#[cfg(test)]` |
| `allow-expect-in-tests` | `false` | Allows `expect_used` inside test functions / `#[cfg(test)]` |
| `allow-panic-in-tests` | `false` | Allows `panic` inside test functions / `#[cfg(test)]` |
| `allow-dbg-in-tests` | `false` | Allows `dbg_macro` inside test functions / `#[cfg(test)]` |
| `allow-print-in-tests` | `false` | Allows `print_stdout` / `print_stderr` inside test functions / `#[cfg(test)]` |
| `allow-indexing-slicing-in-tests` | `false` | Allows `indexing_slicing` inside test functions / `#[cfg(test)]` |
| `allow-useless-vec-in-tests` | `false` | Allows `useless_vec` inside test functions / `#[cfg(test)]` |
| `allow-large-stack-frames-in-tests` | `true` | Official doc: *"Whether functions inside `#[cfg(test)]` modules or test functions should be checked."* |

Example `clippy.toml` allowing panicking assertions in unit tests while keeping `todo!`, `unimplemented!`, and `dbg!` forbidden everywhere:

```toml
allow-unwrap-in-tests = true
allow-expect-in-tests = true
allow-panic-in-tests = true
```
