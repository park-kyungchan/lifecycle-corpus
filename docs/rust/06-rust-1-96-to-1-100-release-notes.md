---
title: "Rust 1.96.0 to 1.100.0 Official Release Notes & Breaking Changes"
description: "Primary-source synthesis of Rust 1.96.0 through 1.100.0 official release announcements and RELEASES.md entries, including never-type stabilization, edition <2024 fallback breaking changes, Allocator, DropGuard, conjure_zst, UnsafeCell, Cargo lints, build-dir layout v2, and min-publish-age."
date: "2026-11-18"
source_urls:
  - "https://blog.rust-lang.org/2026/05/28/Rust-1.96.0/"
  - "https://blog.rust-lang.org/2026/07/09/Rust-1.97.0/"
  - "https://blog.rust-lang.org/2026/08/20/Rust-1.98.0/"
  - "https://blog.rust-lang.org/2026/10/01/Rust-1.99.0/"
  - "https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/"
  - "https://raw.githubusercontent.com/rust-lang/rust/master/RELEASES.md"
  - "https://doc.rust-lang.org/edition-guide/rust-2024/never-type-fallback.html"
raw_sources:
  - "sources/rust/1100-blog-1.96.0.md"
  - "sources/rust/1100-blog-1.97.0.md"
  - "sources/rust/1100-blog-1.98.0.md"
  - "sources/rust/1100-blog-1.99.0.md"
  - "sources/rust/1100-blog-1.100.0.md"
  - "sources/rust/1100-RELEASES.md"
  - "sources/rust/1100-doc-never-fallback.md"
category: "Primary Source — Official Rust Release Notes (1.96.0–1.100.0)"
summary: "Chronological and thematic reference of all language, compiler, library, Cargo, and compatibility changes from Rust 1.96.0 (2026-05-28) through Rust 1.100.0 (2026-11-12)."
---

# Rust 1.96.0 to 1.100.0 Official Release Notes

> [!NOTE]
> **Provenance**: Compiled from official Rust Release Team blog posts (`Rust-1.96.0` through `Rust-1.100.0`), `RELEASES.md`, and the Edition Guide `never-type-fallback` chapter captured in `sources/rust/1100-*`.

## 1. Release Timeline (1.96.0 – 1.100.0)

| Version | Release Date | Headline Changes |
| --- | --- | --- |
| **1.96.0** | 2026-05-28 | `core::range` (`RFC 3550`), `assert_matches!` / `debug_assert_matches!`, WebAssembly `--allow-undefined` removal, `From<T>` for `LazyCell`/`LazyLock`/`AssertUnwindSafe`, `ManuallyDrop<Box<_>>` UB compiler fix, Cargo CVE-2026-5222 / CVE-2026-5223 |
| **1.96.1** | 2026-06-30 | Cargo timeout/retry fix (`#17131`), libssh2 CVE-2025-15661 / CVE-2026-55199 / CVE-2026-55200 patches, rustc MIR miscompilation fix (`#158214`) |
| **1.97.0** | 2026-07-09 | `v0` symbol mangling by default, `build.warnings` (`CARGO_BUILD_WARNINGS`), `linker_messages` warn-by-default lint, `resolver.lockfile-path`, integer/NonZero bit-width & isolate-one methods, `dead_code_pub_in_binary`, `Result`/`ControlFlow` `#[must_use]` inheritance |
| **1.97.1** | 2026-07-16 | LLVM optimization miscompilation backport (`#159035`) |
| **1.98.0** | 2026-08-20 | `NumBuffer<T>` & `<{integer}>::format_into`, algebraic floating-point methods, `str::substr_range` / `[T]::subslice_range` / `strip_circumfix`, `Atomic` slice helpers, `ManuallyDrop<Box<_>>` doc guarantee, `invalid_runtime_symbol_definitions` / `c_void_returns` lints |
| **1.98.1** | 2026-09-03 | rustc vtable miscompilation fix (`#161441`) |
| **1.99.0** | 2026-10-01 | `extern "C"` variadic definitions (`VaList`, `VaArgSafe`), `size_of_val_raw` / `align_of_val_raw` / `Layout::for_value_raw`, `Box::into_non_null` / `Vec::into_parts` + `Box::leak` unleaking deprecation guidance, `UnsafeCell` access-without-`get()` guarantee, `from_utf8_lossy_owned`, `set_times`, `CI` env disables incremental, `debug` profile, Edition 2024 `default-features = false` override, LLVM 23 |
| **1.99.1** | 2026-10-15 | `wcslen` UEFI/embedded fix (`#163614`), x86_64 FFI `bool` return miscompilation fix (`#163911`), macOS `rust-lld` `libLLVM` rpath (`#163947`) |
| **1.100.0** | 2026-11-12 | Never type (`!`) stabilization + `Infallible = !` + all-edition `!` fallback, `core::alloc::Allocator` (`Box`/`Vec` custom allocators), `core::mem::DropGuard`, `core::mem::conjure_zst`, `UnsafeCell::{replace,as_ref_unchecked,as_mut_unchecked}`, Cargo `[lints.cargo]` (`unused_dependencies`), `build-dir` layout v2, `[registry] global-min-publish-age`, `cargo install` `.crate` lockfile default, `CommandExt::show_window`, `trim_prefix`/`trim_suffix`, `Vec::from_fn`, `Box::{take,map}` / `Rc::map` / `Arc::map` |

---

## 2. Rust 1.100.0 (2026-11-12)

### 2.1 Never Type (`!`) Stabilization & `Infallible = !`
- **`!` stabilized everywhere** (`rust-lang/rust#155499`): After 10 years and 5 prior attempts, `!` (`std::primitive::never`) can now be named in all type positions (struct/enum fields, generic type arguments such as `Result<T, !>`, trait bounds), not just function return types (`-> !`).
- **`core::convert::Infallible` is now a type alias**: `pub type Infallible = !;`. All existing APIs using `Infallible` (such as `FromStr` / `TryFrom`) are now compatible with `!`, enabling exhaustive irrefutable destructuring such as `let Ok(v) = res;` on `Result<T, !>` or `Result<T, Infallible>`. Official docs state that `!` is preferred unless targeting older Rust versions, and `Infallible` may be deprecated in a future version.
- **Newly stabilized trait impls on `!`**: `AsRef<T>`, `AsMut<T>`, `Clone`, `Copy`, `Debug`, `Display`, `Eq`, `PartialEq`, `Ord`, `PartialOrd`, `Error`, `From<!> for TryFromIntError`.

### 2.2 Edition `< 2024` (All-Edition) Never-Type Fallback Breaking Change
- **Universal `!` fallback**: Never-to-any coercions now fall back to `!` rather than `()` in **editions before 2024 (`2015`, `2018`, `2021`)**, matching what Edition 2024 already introduced.
- **Migration lint removed**: `dependency_on_unit_never_type_fallback` has been removed.
- **Effects and failure patterns**:
  - **More unreachable code diagnostics**: Falling back to `!` instead of `()` can cause `rustc` to detect additional unreachable code.
  - **`f()?;` with unconstrained `Ok` type `T: Default`**: Previously `T` defaulted to `()`; now `T` infers as `!`, failing trait bounds such as `!: Default`. Fix: `f::<()>()?;` or `() = f()?;`.
  - **Panicking closures passed to trait-bounded functions**: `run(|| panic!())` where `R: Unit` now infers `R = !` and fails `!: Unit`. Fix: annotate the closure return type `run(|| -> () { panic!() })`.
  - **Diverging branch paired with unconstrained expression**: `if cond { Default::default() } else { return };` now infers `!` instead of `()`. Fix: `() = if cond { ... }` or `<() as Default>::default()`.
  - **`-> impl Trait` with `todo!()`**: Hidden return type infers as `!`, failing `E0277` if `!` does not implement `Trait`. Fix: cast `!` to a concrete implementing type (e.g., `todo!() as std::iter::Empty<_>`).
- If an external dependency fails to compile due to never-type fallback changes, update that dependency to a patched version.

### 2.3 Core `Allocator` API Stabilization
- Stabilized the core subset of `allocator_api` (`#156882`; tracking `#32838`), establishing the foundation of the `Allocators 1.0` project goal; remaining unstable items moved to `allocator_ext` (`#163177`).
- **Trait & standard allocators**: `core::alloc::Allocator` (dyn-compatible), `core::alloc::AllocError`, `alloc::alloc::Global`, `std::alloc::System`, plus `Allocator` impls for `Global`, `System`, `&A`, `&mut A`, `Box<T, A>`, `Rc<T, A>`, `Arc<T, A>`.
- **Standard collection/pointer support**:
  - `Box<T, A>`: `new_in`, `from_raw_in`, `from_non_null_in`, `into_raw_with_allocator`, `into_non_null_with_allocator`, `allocator`.
  - `Vec<T, A>`: `new_in`, `with_capacity_in`, `from_raw_parts_in`, `from_parts_in`, `into_raw_parts_with_allocator`, `into_parts_with_allocator`, `allocator`.
- **Compatibility note (`#161946`)**: Generalizing `Box` impls to arbitrary allocators `A` can introduce new type inference errors where `A` was previously constrained to `Global`.

### 2.4 `core::mem::DropGuard`
- Stabilized `core::mem::DropGuard<T, F: FnOnce(T)>` (`new`, `dismiss`, `Deref`, `DerefMut`, `Drop`, `Debug`).
- Runs `f(inner)` automatically when dropped on scope exit, early `return`, `?`, or panic unwind.
- `DropGuard::dismiss(guard)` is deliberately an **associated function** (not a method) to avoid name collisions with `DerefMut`-resolved methods on `T`; it returns `T` without invoking `f`, and drops `f`'s captured environment cleanly (unlike `mem::forget`).

### 2.5 `core::mem::conjure_zst` & `UnsafeCell` Helpers
- **`core::mem::conjure_zst<T>() -> T`**: `pub const unsafe fn` replacing `mem::transmute(())`, `mem::zeroed()`, `mem::uninitialized()`, and `MaybeUninit::uninit().assume_init()` for creating values of inhabited zero-sized types without a `Default` bound. Panics if `size_of::<T>() != 0`. Remains `unsafe` because uninhabited types (`!`, empty enums) are UB and ZST capability tokens (e.g., PyO3's `Python<'py>` GIL token, `!Default + !Clone` markers) encode safety invariants.
- **`UnsafeCell` helpers**: `UnsafeCell::replace(&self, value: T) -> T`, `UnsafeCell::as_ref_unchecked(&self) -> &T`, and `UnsafeCell::as_mut_unchecked(&self) -> &mut T` (both runtime and `const` stabilized in 1.100.0).

### 2.6 Cargo 1.100.0 Upgrades
- **Cargo lints (`[lints.cargo]`, `cargo#17298`)**: Stabilized Cargo's own linting table and built-in lints including `cargo::unused_dependencies`, `cargo::unused_workspace_dependencies`, `cargo::unused_workspace_package_fields`, and `cargo::missing_lints_inheritance`.
- **`build-dir` layout v2 (`cargo#17354`, `#15010`)**: Reorganizes intermediate artifacts in `build-dir/<profile>/` around package name and build step (`build/<pkg>/<HASH>/{fingerprint,out,run}`), moving hashes from filenames to parent directories to prevent cache collisions (especially when sharing `build-dir` across Git worktrees). Final artifacts in `target-dir` remain unchanged. Scripts inspecting `deps/`, `.fingerprint/`, or `OUT_DIR` depth may break and should migrate to `CARGO_BIN_EXE_<name>` or `cargo build --message-format=json`.
- **Dependency cooldowns (`min-publish-age`, RFC 3923, `cargo#17335`)**: `.cargo/config.toml` `[registry] global-min-publish-age` (e.g., `"3 days"`), `[registries.<name>] min-publish-age`, and `[resolver] incompatible-publish-age` (`"deny"` default / `"allow"`). Urgent single-update override: `CARGO_RESOLVER_INCOMPATIBLE_PUBLISH_AGE=allow cargo update <pkg> --precise <ver>`. Ignores versions lacking `pubtime` and does not apply to `cargo install`.
- **`cargo install` lockfile default (`cargo#17388`)**: `cargo install` now uses the `Cargo.lock` inside the `.crate` tarball by default (`--locked` becomes a no-op).

### 2.7 Other 1.100.0 Language, Compiler, Library & Compatibility Changes
- **Language / Lints**:
  - `extern "custom"` ABI stabilized (`#158504`).
  - Lint against repeated `#[repr(..)]` attributes (`#157036`).
  - `dropping_references`, `dropping_copy_types`, and `undropped_manually_drops` extended to `std::ptr::drop_in_place` (`#160229`).
  - `unfulfilled_lint_expectations` no longer fires on `#[expect(dead_code)]` inside code covered by a dead parent's diagnostic (`#161005`).
  - `repr(align)` fields inside `repr(packed)` turned from hard error into deny-by-default lint `aligned_fields_in_packed` (`#162160`).
  - `volatile`: allow accesses to non-AM memory to trap (`#160564`).
  - `ambiguous_glob_imported_traits` fires in slightly more cases (`#161805`).
  - `box` patterns are no longer syntactically allowed (`#156749`).
  - Closures more precisely capture variables used in `if let` (`#154210`); dyn-compatibility checked in more places (`#154992`); `let-else` respects `macro_rules` `expr` metavariable grouping (`#158515`); Query Cycle errors reported in more enum discriminant cases (`#157562`).
- **Compiler**: `-Cprofile-sample-use` stabilized (`#155942`); next trait solver enabled by default in `orphanck` (`#160668`); x86 `"Rust"` ABI uses SSE registers when always available (`#161583`); ARM `-Ctarget-feature`/`-Ctarget-cpu` ABI-altering flags rejected as hard errors (`#161280`).
- **Rustdoc**: New `invalid_markdown_table` lint (`#159583`).
- **Libraries**:
  - `PartialEq<Cow<'_, [U]>>` for `Vec<T, A>`, `&[T]`, `&mut [T]`.
  - `Box::take`, `Box::map`, `Rc::map`, `Arc::map`.
  - `Vec::from_fn`, `bool::toggle`, `impl Default for std::sync::Once`.
  - `str::trim_prefix`, `str::trim_suffix`, `[T]::trim_prefix`, `[T]::trim_suffix`, `Path::trim_prefix`.
  - `os::windows::process::CommandExt::show_window`, `ChildExt::main_thread_handle`.
  - `ENOTSUP` mapped to `std::io::ErrorKind::Unsupported` (`#158580`).
  - `str::escape_debug` always escapes grapheme extenders (`#158303`); `Iterator::{min,max}(_by_key)` `Ord` method usage updated (`#160203`); Unicode 18.0.0.
- **Test harness**: `--test-threads` and `--color` accept multiple occurrences with later arguments overriding earlier ones (`#161312`).

---

## 3. Rust 1.99.0 (2026-10-01)

- **C-variadic function definitions (`#155697`, `#159746`)**: Stabilized defining `unsafe extern "C" fn(..., mut args: ...) -> ...` (and `"C-unwind"`), plus `core::ffi::VaList` and `VaArgSafe` (and `#[unsafe(naked)]` non-"C" variadic definitions).
- **Layout of raw pointers (`#159729`, etc.)**: Stabilized `core::mem::size_of_val_raw`, `core::mem::align_of_val_raw`, and `core::alloc::Layout::for_value_raw` for `?Sized` raw pointers.
- **`Box::leak` unleaking guidance (`#160323`) & pointer round-trip APIs**: Updated `Box::leak` docs to recommend against deallocating leaked memory later (incompatible with aliasing optimizations and custom allocators). Stabilized `Box::into_non_null`, `Box::from_non_null`, `Vec::into_parts`, and `Vec::from_parts` as the supported alternative.
- **`UnsafeCell` language guarantee (`#159730`, `#159960`)**: Formally guaranteed that `UnsafeCell` contents may be accessed without going through `UnsafeCell::get()` (e.g., via raw pointer casts); adjusted `invalid_reference_casting` lint accordingly.
- **Other stabilized APIs**: `String::from_utf8_lossy_owned`, `string::FromUtf8Error::into_utf8_lossy`, `std::fs::set_times`, `std::fs::set_times_nofollow`, `LocalKey<Cell<T>>::update` / `LocalKey::update`, `VecDeque::retain_back`, `IntoIterator` for `Box<[T; N]>` / `&Box<[T; N]>` / `&mut Box<[T; N]>`, `FusedIterator for StepBy<I>`, `core::fmt::NumBuffer` re-exported in `alloc` and `std`.
- **Compiler / Lints / Targets**:
  - Enabled `static_position_independent_executables` on all GNU targets (`#158510`).
  - Extended `unconditional_panic` lint to `chunks(0)` / `windows(0)` calls (`#153563`).
  - Added allow-by-default `raw_borrows_via_references` (`#138230`); added POSIX symbols to `invalid_runtime_symbol_definitions` and `suspicious_runtime_symbol_definitions` (`#158522`); split `semicolon_in_expressions_from_non_local_macros` (`#159700`).
  - Trait methods resolved on adjusted `!` with a future-compatibility warning (`#156047`).
  - Updated to LLVM 23 (`#158734`); rustdoc trait-impl filtering 20–40% faster.
  - Compatibility: `no_mangle_generic_items` upgraded to hard error (`#154585`); legacy integral modules (`std::i32::MAX`) fully deprecated (`#146882`); `Pin::new_unchecked` safety invariants updated (`#156935`); Rust Reference no longer recommends matching a union and another value in a single pattern (`reference#2303`).
- **Cargo 1.99**:
  - **`CI` env disables incremental compilation by default** (`cargo#17220`).
  - Added built-in `debug` profile (`cargo#17214`, currently identical to `dev` in preparation for future `dev` tuning).
  - Edition 2024+ workspace members can override inherited workspace dependency `default-features = false` (RFC 3945, `cargo#17126`); earlier editions ignore it with a warning.

---

## 4. Rust 1.98.0 (2026-08-20)

- **Buffered integer formatting**: Stabilized `core::fmt::NumBuffer<T>` and `<{integer}>::format_into(&mut NumBuffer<Self>) -> &str`, performing `itoa`-class stack-buffer decimal formatting without `core::fmt` dynamic dispatch.
- **Algebraic floating-point methods**: `f32`/`f64::algebraic_{add,sub,mul,div,rem}` allow compiler reassociation/optimization without UB (non-deterministic, similar to `-ffast-math`).
- **Zero-copy slicing & combinators**: `str::substr_range`, `[T]::subslice_range`, `str::strip_circumfix`, `[T]::strip_circumfix`, `bool::ok_or`, `bool::ok_or_else`, `Option::map_or_default`, `Result::map_or_default`, `Box::as_ptr`, `Box::as_mut_ptr`, `Path::is_empty`, `PathBuf::into_string`.
- **Concurrency & std**: `Atomic<T>::from_mut`, `get_mut_slice`, `from_mut_slice`; `Send`/`Sync` for `std::process::CommandArgs`; `String::from_utf16{le,be}` and `_lossy`; `NonZero<{integer}>::from_str_radix`; `std::range::legacy`; `Location<'static>` in `PanicInfo`/`PanicHookInfo`.
- **`ManuallyDrop<Box<_>>` UB guarantee (`#155750`)**: Documented the stable guarantee (fixed in compiler in 1.96.0) that moving a `ManuallyDrop<Box<_>>` after `ManuallyDrop::drop` is not UB.
- **Language / Lints / Compatibility**:
  - Added deny-by-default `invalid_runtime_symbol_definitions` and warn-by-default `suspicious_runtime_symbol_definitions` (`#155521`), warn-by-default `c_void_returns` (`#156379`).
  - `UNSAFE_CODE` lint consistently emitted for all unsafe attributes (`#157201`).
  - Allowed shortening lifetime of `&mut` when unsize-coercing in invariant positions (`#149219`).
  - `ambiguous_glob_imports` partly turned into hard error (`#149195`); `std::env::Vars{,Os}` explicitly `!Send + !Sync` (`#155153`); stricter `repr(transparent)` trivial-layout checks (`#155299`); structural-equality hole closed for constants with manual `PartialEq` (`derive(PartialEq)` vs manual impl).

---

## 5. Rust 1.97.0 (2026-07-09)

- **`v0` symbol mangling by default (`#151994`)**: `-Csymbol-mangling-version=v0` is now default on stable, preserving generic type arguments in symbols and simplifying demangling in profilers/backtraces (legacy mangling becomes nightly-only).
- **`[build] warnings` / `CARGO_BUILD_WARNINGS` (`cargo#16796`)**: Cargo config & env var (`"warn"`, `"allow"`, `"deny"`) controlling lint warning behavior for local packages without invalidating the build cache (replacing `RUSTFLAGS=-Dwarnings`). Combine `"deny"` with `--keep-going` in CI to collect all diagnostics.
- **`linker_messages` warn-by-default lint (`#153968`)**: Surfacing linker stderr warnings rather than silencing them on successful links; excluded from the `warnings` lint group.
- **Cargo `resolver.lockfile-path` & `cargo clean` safety**: `resolver.lockfile-path` (`cargo#16694`) supports read-only source trees; `cargo clean --target-dir` validates that the directory looks like a Cargo target directory (`cargo#16712`).
- **Integer bit methods**: `bit_width`, `highest_one`, `lowest_one`, `isolate_highest_one`, `isolate_lowest_one` on primitive integers and `NonZero<{integer}>`.
- **Language / Lints / Compatibility**: `Result` and `ControlFlow` inherit `#[must_use]` equivalence from `T` (`#148214`); allow-by-default `dead_code_pub_in_binary` lint (`#149509`); `Default for RepeatN`; `Copy for ffi::FromBytesUntilNulError`; `char::is_control` in `const`; prevented deref coercions in `pin!` (`#153457`); deprecated `std::char` constants/functions (`#153873`); Windows `WSAESHUTDOWN` mapped to `ErrorKind::BrokenPipe` (`#156063`).

---

## 6. Rust 1.96.0 (2026-05-28)

- **New `Copy` range types (`RFC 3550`)**: Stabilized `core::range::{Range, RangeFrom, RangeInclusive, RangeToInclusive}` and their iterators (`RangeIter`, `RangeFromIter`, `RangeToInclusiveIter`). Unlike legacy `core::ops` ranges, these implement `IntoIterator` instead of `Iterator`, allowing them to be `Copy`. Library APIs should accept `impl RangeBounds`.
- **`assert_matches!` & `debug_assert_matches!`**: Stabilized in `core`/`std` (not in prelude to avoid third-party macro collisions). Prints the `Debug` value on failure, improving failure diagnostics over `assert!(matches!(..))`.
- **Other 1.96.0 APIs & fixes**: `From<T>` for `AssertUnwindSafe<T>`, `LazyCell<T, F>`, `LazyLock<T, F>`; `NonZero` range iteration; compiler fix for `ManuallyDrop<Box<_>>` move-after-drop UB; WebAssembly targets drop `--allow-undefined` linker flag; Cargo supports both `git` and alternate registry on a dependency (`cargo#16810`), `target.'cfg(..)'.rustdocflags` (`cargo#16846`), and fixes third-party registry vulnerabilities **CVE-2026-5222** and **CVE-2026-5223** (`crates.io` unaffected).
