![Rust logo](https://www.rust-lang.org/logos/rust-logo-32x32-blk.png)  
[Rust](https://www.rust-lang.org) 1.100.0  
[0ef1bc386](https://github.com/rust-lang/rust/commit/0ef1bc386059596dada8fb65b50425aab2ea637a)

Rust Release Notes
==================

[§](#version-11000-2026-11-12)Version 1.100.0 (2026-11-12)
==========================================================

[§](#language)Language
----------------------

* [Stabilize never type](https://github.com/rust-lang/rust/pull/155499)
* [Lint against repeated `#[repr(..)]` attributes](https://github.com/rust-lang/rust/pull/157036)
* [Stabilize `extern "custom"`](https://github.com/rust-lang/rust/pull/158504)
* [Extend `dropping_references`, `dropping_copy_types` and `undropped_manually_drops` lints to `drop_in_place`](https://github.com/rust-lang/rust/pull/160229)
* [`unfulfilled_lint_expectations` no longer fires on `#[expect(dead_code)]` inside code that is covered by a dead parent’s diagnostic](https://github.com/rust-lang/rust/pull/161005)
* [Turn the error for `repr(align)` fields in a `repr(packed)` type into a deny-by-default lint `aligned_fields_in_packed`](https://github.com/rust-lang/rust/pull/162160)
* [volatile: allow accesses to non-AM memory to trap](https://github.com/rust-lang/rust/pull/160564/)

[§](#compiler)Compiler
----------------------

* [Stabilize `-Cprofile-sample-use`](https://github.com/rust-lang/rust/pull/155942)
* [Enable next solver by default in orphanck](https://github.com/rust-lang/rust/pull/160668)

[§](#platform-support)Platform Support
--------------------------------------

* [`i686-pc-windows-gnu` is now a tier 2 without host tools target](https://github.com/rust-lang/rust/pull/161681)
* [Promote `wasm32-wasip3` to Tier 2](https://github.com/rust-lang/rust/pull/161940)
* [Add new Tier 3 target `powerpc64-sony-ps3`](https://github.com/rust-lang/rust/pull/162072)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries)Libraries
------------------------

* [Stabilize custom allocators](https://github.com/rust-lang/rust/pull/156882)
* [Map `ENOTSUP` to `ErrorKind::Unsupported`](https://github.com/rust-lang/rust/pull/158580)
* [Fix soundness issues in `std::sys::pal::sgx::waitqueue::unsafe_list`](https://github.com/rust-lang/rust/pull/161334)

[§](#stabilized-apis)Stabilized APIs
------------------------------------

* [`impl PartialEq<Cow<'_, [U]>> for Vec<T, A>`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#impl-PartialEq%3CCow%3C'_,+%5BU%5D%3E%3E-for-Vec%3CT,+A%3E)
* [`impl PartialEq<Cow<'_, [U]>> for &[T]`](https://doc.rust-lang.org/stable/std/primitive.slice.html#impl-PartialEq%3CCow%3C'_,+%5BU%5D%3E%3E-for-%26%5BT%5D)
* [`impl PartialEq<Cow<'_, [U]>> for &mut [T]`](https://doc.rust-lang.org/stable/std/primitive.slice.html#impl-PartialEq%3CCow%3C'_,+%5BU%5D%3E%3E-for-%26mut+%5BT%5D)
* [`std::alloc::Allocator`](https://doc.rust-lang.org/stable/std/alloc/trait.Allocator.html)
* [`std::alloc::Global`](https://doc.rust-lang.org/stable/std/alloc/struct.Global.html)
* [`std::alloc::System`](https://doc.rust-lang.org/stable/std/alloc/struct.System.html)
* [`impl Allocator for Global`](https://doc.rust-lang.org/stable/std/alloc/trait.Allocator.html#impl-Allocator-for-Global)
* [`impl Allocator for System`](https://doc.rust-lang.org/stable/std/alloc/trait.Allocator.html#impl-Allocator-for-System)
* [`impl<A: Allocator> Allocator for &A`](https://doc.rust-lang.org/stable/std/alloc/trait.Allocator.html#impl-Allocator-for-%26A)
* [`impl<T: Allocator, A: Allocator> Allocator for Box<T, A>`](https://doc.rust-lang.org/stable/std/alloc/trait.Allocator.html#impl-Allocator-for-Box%3CT,+A%3E)
* [`impl<A: Allocator> Allocator for &mut A`](https://doc.rust-lang.org/stable/std/alloc/trait.Allocator.html#impl-Allocator-for-%26mut+A)
* [`impl<T: Allocator, A: Allocator> Allocator for Arc<T, A>`](https://doc.rust-lang.org/stable/std/alloc/trait.Allocator.html#impl-Allocator-for-Arc%3CT,+A%3E)
* [`impl<T: Allocator, A: Allocator> Allocator for Rc<T, A>`](https://doc.rust-lang.org/stable/std/alloc/trait.Allocator.html#impl-Allocator-for-Rc%3CT,+A%3E)
* [`Box::new_in`](https://doc.rust-lang.org/stable/std/boxed/struct.Box.html#method.new_in)
* [`Box::from_raw_in`](https://doc.rust-lang.org/stable/std/boxed/struct.Box.html#method.from_raw_in)
* [`Box::from_non_null_in`](https://doc.rust-lang.org/stable/std/boxed/struct.Box.html#method.from_non_null_in)
* [`Box::into_raw_with_allocator`](https://doc.rust-lang.org/std/std/boxed/struct.Box.html#method.into_raw_with_allocator)
* [`Box::into_non_null_with_allocator`](https://doc.rust-lang.org/stable/std/boxed/struct.Box.html#method.into_non_null_with_allocator)
* [`Box::allocator`](https://doc.rust-lang.org/stable/std/boxed/struct.Box.html#method.allocator)
* [`Vec::new_in`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.new_in)
* [`Vec::with_capacity_in`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.with_capacity_in)
* [`Vec::from_raw_parts_in`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.from_raw_parts_in)
* [`Vec::from_parts_in`](https://doc.rust-lang.org/stable/stable/vec/struct.Vec.html#method.from_parts_in)
* [`Vec::into_raw_parts_with_allocator`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.into_raw_parts_with_allocator)
* [`Vec::into_parts_with_allocator`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.into_parts_with_allocator)
* [`Vec::allocator`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.allocator)
* [`Child::main_thread_handle`](https://doc.rust-lang.org/stable/std/os/windows/process/trait.ChildExt.html#tymethod.main_thread_handle)
* [`impl Default for std::sync::Once`](https://doc.rust-lang.org/stable/std/sync/struct.Once.html#impl-Default-for-Once)
* [`bool::toggle`](https://doc.rust-lang.org/stable/std/primitive.bool.html#method.toggle)
* [`Box::take`](https://doc.rust-lang.org/stable/std/boxed/struct.Box.html#method.take)
* [`Box::map`](https://doc.rust-lang.org/stable/std/boxed/struct.Box.html#method.map)
* [`Rc::map`](https://doc.rust-lang.org/stable/std/rc/struct.Rc.html#method.map)
* [`Arc::map`](https://doc.rust-lang.org/stable/std/sync/struct.Arc.html#method.map)
* [`impl AsRef<T> for !`](https://doc.rust-lang.org/stable/std/primitive.never.html#impl-AsRef%3CT%3E-for-!)
* [`impl AsMut<T> for !`](https://doc.rust-lang.org/stable/std/primitive.never.html#impl-AsMut%3CT%3E-for-!)
* [`core::mem::DropGuard`](https://doc.rust-lang.org/stable/core/mem/struct.DropGuard.html)
* [`core::mem::conjure_zst`](https://doc.rust-lang.org/stable/core/mem/fn.conjure_zst.html)
* [`UnsafeCell::replace`](https://doc.rust-lang.org/stable/std/cell/struct.UnsafeCell.html#method.replace)
* [`UnsafeCell::as_ref_unchecked`](https://doc.rust-lang.org/stable/std/cell/struct.UnsafeCell.html#method.as_ref_unchecked)
* [`UnsafeCell::as_mut_unchecked`](https://doc.rust-lang.org/stable/std/cell/struct.UnsafeCell.html#method.as_mut_unchecked)
* [`str::trim_prefix`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.trim_prefix)
* [`str::trim_suffix`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.trim_suffix)
* [`[T]::trim_prefix`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.trim_prefix)
* [`[T]::trim_suffix`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.trim_suffix)
* [`Path::trim_prefix`](https://doc.rust-lang.org/stable/std/path/struct.Path.html#method.trim_prefix)
* [`Vec::from_fn`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.from_fn)
* [`os::windows::process::CommandExt::show_window`](https://doc.rust-lang.org/stable/std/os/windows/process/trait.CommandExt.html#tymethod.show_window)

[§](#cargo)Cargo
----------------

* Introduced Cargo’s own linting system: some Cargo warnings are now emitted as lints that users can control in the `[lints.cargo]` table. This includes a new built-in unused dependency check via the `cargo::unused_dependencies` lint. [docs](https://doc.rust-lang.org/stable/cargo/reference/lints.html) [#17298](https://github.com/rust-lang/cargo/pull/17298)
* Introduced minimum publish age configurations, also known as dependency cooldowns. When the relevant config is set, the resolver ignores versions published more recently than that, unless they are already in `Cargo.lock`. ([RFC 3923](https://rust-lang.github.io/rfcs/3923-cargo-min-publish-age.html)) [docs](https://doc.rust-lang.org/stable/cargo/reference/resolver.html#publish-age) [#17335](https://github.com/rust-lang/cargo/pull/17335)
* cargo-install: now uses the existing lockfile in the `.crate` tarball by default. `--locked` in cargo install becomes a no-op. [#17388](https://github.com/rust-lang/cargo/pull/17388)
* Cargo now uses a new directory layout for intermediate build artifacts. Tools that inspect the build directory may need to use [Cargo’s JSON messages](https://doc.rust-lang.org/stable/cargo/reference/external-tools.html#json-messages) to locate build artifacts instead of relying on the build directory layout. The layout is not a stable interface and is subject to change. ([build cache doc](https://doc.rust-lang.org/stable/cargo/reference/build-cache.html)) [#17354](https://github.com/rust-lang/cargo/pull/17354)

[§](#rustdoc)Rustdoc
--------------------

* [Add new `invalid_markdown_table` rustdoc lint](https://github.com/rust-lang/rust/pull/159583)

[§](#compatibility-notes)Compatibility Notes
--------------------------------------------

* [Closures now more precisely capture variables used in `if let`. This may cause new errors](https://github.com/rust-lang/rust/pull/154210)
* [Check dyn-compatibility of trait objects in more places](https://github.com/rust-lang/rust/pull/154992)
* [`Infallible` is now a type alias to `!`](https://github.com/rust-lang/rust/pull/155499)
* [The never type fallback was changed to `!` on all editions](https://github.com/rust-lang/rust/pull/155499)
* [`box` patterns are no longer syntactically allowed](https://github.com/rust-lang/rust/pull/156749)
* [Report Query Cycle errors in more cases when computing the layout of enums with explicit discriminants](https://github.com/rust-lang/rust/pull/157562)
* [Always escape grapheme extenders in `str::escape_debug`](https://github.com/rust-lang/rust/pull/158303)
* [Make let-else respect `macro_rules` `expr` metavariable grouping](https://github.com/rust-lang/rust/pull/158515)
* [`Iterator::{min,max}(_by_key)` changed which `Ord` methods they use.](https://github.com/rust-lang/rust/pull/160203) This cannot change behaviour (other than being potentially faster) for types correctly following the [`Ord` rules](https://doc.rust-lang.org/std/cmp/trait.Ord.html), but may impact types with inconsistent trait implementations.
* [Emit an error when trying to enable SSE/AVX on an x86 (32bit or 64bit) softfloat target](https://github.com/rust-lang/rust/pull/160302)
* [Require windowed (and exception) for Xtensa ABI](https://github.com/rust-lang/rust/pull/160643)
* [windows-gnullvm: always link libunwind statically](https://github.com/rust-lang/rust/pull/160712)
* [From version 1.94 up to 1.100 a number of ARMv7-A hardfloat targets required the `VFPv3-D32` FPU as a minimum, as they erroneously had the `d32` feature in their baseline list of features. Breakage introduced as a result of correcting this can be fixed by passing `-Ctarget-feature=+d32` to Rust.](https://github.com/rust-lang/rust/pull/160911)
* [Change “Rust” ABI on x86 to use SSE registers if they are always-available for the current target](https://github.com/rust-lang/rust/pull/161583)
* [Make the `ambiguous_glob_imported_traits` lint fire in slightly more cases](https://github.com/rust-lang/rust/pull/161805)
* [Make `+fix-cortex-a53-835769` a default feature for `aarch64-unknown-fuchsia`](https://github.com/rust-lang/rust/pull/161886)
* [Some impls on `Box` have been generalised to arbitrary allocators, which may cause new type inference errors](https://github.com/rust-lang/rust/pull/161946)
* [The standard library now uses Unicode version 18.0.0](https://doc.rust-lang.org/stable/std/primitive.char.html#associatedconstant.UNICODE_VERSION)
* [WASI SDK version was bumped from 33 to 34](https://github.com/rust-lang/rust/pull/163809)
* [On ARM targets, `-Ctarget-feature`/`-Ctarget-cpu` values that would alter the ABI are rejected as hard errors now.](https://github.com/rust-lang/rust/pull/161280)

[§](#other)Other
----------------

* [Test harness now allows passing `--test-threads` and `--color` multiple times, with later arguments overriding earlier ones](https://github.com/rust-lang/rust/pull/161312)

[§](#version-1991-2026-10-15)Version 1.99.1 (2026-10-15)
========================================================

* [library: fix missing symbol `wcslen` on UEFI and embedded targets](https://github.com/rust-lang/rust/issues/163614)
* [rustc: fix miscompilation of FFI `bool` return values on x86\_64](https://github.com/rust-lang/rust/issues/163911)
* [rust-lld: add the rpath for `libLLVM` on macOS](https://github.com/rust-lang/rust/issues/163947)

[§](#version-1990-2026-10-01)Version 1.99.0 (2026-10-01)
========================================================

[§](#language-1)Language
------------------------

* [Add allow-by-default `raw_borrows_via_references` lint that checks for references that decay immediately into raw borrows](https://github.com/rust-lang/rust/pull/138230)
* [Extend `unconditional_panic` lint to function calls that panic when the chunks/windows size is zero](https://github.com/rust-lang/rust/pull/153563)
* [Stabilize C-variadic function definitions](https://github.com/rust-lang/rust/pull/155697)
* [Stabilize the ability to use `#[unsafe(naked)]` functions to define C-variadic functions (`#![feature(c_variadic_naked_functions)]`).](https://github.com/rust-lang/rust/pull/159746)
* [Trait methods are now resolved on an adjusted never type (producing a FCW)](https://github.com/rust-lang/rust/pull/156047)
* [Coerce from inference variables to trait objects if the inference variable is related via subtyping to a type that is known to be `Sized`](https://github.com/rust-lang/rust/pull/157820)
* [Stabilize `#[my_macro] mod foo;`](https://github.com/rust-lang/rust/pull/157857). This allows outlined modules (`mod foo;`) anywhere in the body of a custom attribute or derive macro.
* [Fix the `overflowing_literals` lint with repeated negation](https://github.com/rust-lang/rust/pull/158302). For instance, it will now no longer lint on `--128_i8`, which is already detected by the `arithmetic_overflow` lint.
* [Add POSIX symbols to the `invalid_runtime_symbol_definitions` and `suspicious_runtime_symbol_definitions` lints](https://github.com/rust-lang/rust/pull/158522)
* [Lint unused `#[path]` attributes on inline modules](https://github.com/rust-lang/rust/pull/158835)
* [Enable `unreachable_cfg_select_predicates` lint as part of `unused` lint group](https://github.com/rust-lang/rust/pull/159179)
* [Stabilize passing 128-bit integers via vector registers with `asm!` on x86](https://github.com/rust-lang/rust/pull/159525)
* [Explicitly document that some allocations are allowed to grow in-place (but none are allowed to shrink)](https://github.com/rust-lang/rust/pull/159729)
* We now [guarantee](https://github.com/rust-lang/rust/pull/159730) that the contents of an `UnsafeCell` can be accessed without going through `get`
  + [The `invalid_reference_casting` lint was adjusted accordingly](https://github.com/rust-lang/rust/pull/159960)
* [Account for globally enabled target features in `global_asm!`](https://github.com/rust-lang/rust/pull/160594)
* [Warn if an invalid `doc` attribute is used on a macro invocation](https://github.com/rust-lang/rust/pull/161003)

[§](#compiler-1)Compiler
------------------------

* [Convert `-Ctarget-cpu` into a target-modifier for AVR, AMDGCN and NVPTX](https://github.com/rust-lang/rust/pull/150732)
* [Enable `static_position_independent_executables` on all gnu targets](https://github.com/rust-lang/rust/pull/158510)
* When providing a suggestion about a missing method, rustc now prefers an exactly matching name from a [doc alias attribute](https://doc.rust-lang.org/rustdoc/advanced-features.html#add-aliases-for-an-item-in-documentation-search) over a similarity search from other method names. If your new users sometimes expect a method under a different name, adding a doc alias will now help them find it via rustc suggestions, in addition to helping them find it via rustdoc search: [When suggesting method names, prefer *exact* doc aliases over similar names](https://github.com/rust-lang/rust/pull/160369)

[§](#platform-support-1)Platform Support
----------------------------------------

* [Promote `riscv64-unknown-linux-musl` to Tier 2 with host tools](https://github.com/rust-lang/rust/pull/158766)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-1)Libraries
--------------------------

* Iteration on `RangeInclusive` (`a..=b` ranges) is now [optimized better in some circumstances](https://github.com/rust-lang/rust/pull/155114). As a side effect of this, the behavior of `RangeInclusive` values that has already been exhausted (as an iterator) has changed. For example, the return values of `start()` and `end()` on such ranges may return different values, and using such ranges as slice indexes may have different behavior. These behaviors were not guaranteed to be stable, so these changes are considered to not be breaking changes.
* [Relax `transmute_copy` to accept `?Sized` types](https://github.com/rust-lang/rust/pull/155989)
* [Update `transmute_copy` to use a non-unwinding panic](https://github.com/rust-lang/rust/pull/155989)
* [Don’t escape U+FF9E and U+FF9F in `escape_debug_ext`](https://github.com/rust-lang/rust/pull/158057)
* [Re-export `core::fmt::NumBuffer` in `alloc` (and `std`)](https://github.com/rust-lang/rust/pull/161430)

[§](#stabilized-apis-1)Stabilized APIs
--------------------------------------

* [`IntoIterator` for `Box<[T; N]>`](https://doc.rust-lang.org/stable/std/iter/trait.IntoIterator.html#impl-IntoIterator-for-Box%3C%5BT;+N%5D,+A%3E)
* [`IntoIterator` for `&Box<[T; N]>`](https://doc.rust-lang.org/stable/std/iter/trait.IntoIterator.html#impl-IntoIterator-for-%26Box%3C%5BT;+N%5D,+A%3E)
* [`IntoIterator` for `&mut Box<[T; N]>`](https://doc.rust-lang.org/stable/std/iter/trait.IntoIterator.html#impl-IntoIterator-for-%26mut+Box%3C%5BT;+N%5D,+A%3E)
* [`VecDeque::retain_back`](https://doc.rust-lang.org/stable/std/collections/struct.VecDeque.html#method.retain_back)
* [`core::ffi::VaList`](https://doc.rust-lang.org/stable/core/ffi/struct.VaList.html)
* [`Box::into_non_null`](https://doc.rust-lang.org/stable/std/boxed/struct.Box.html#method.into_non_null)
* [`Box::from_non_null`](https://doc.rust-lang.org/stable/std/boxed/struct.Box.html#method.from_non_null)
* [`Vec::into_parts`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.into_parts)
* [`Vec::from_parts`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.from_parts)
* [`core::mem::size_of_val_raw`](https://doc.rust-lang.org/stable/core/mem/fn.size_of_val_raw.html)
* [`core::mem::align_of_val_raw`](https://doc.rust-lang.org/stable/core/mem/fn.align_of_val_raw.html)
* [`core::alloc::Layout::for_value_raw`](https://doc.rust-lang.org/stable/core/alloc/struct.Layout.html#method.for_value_raw)
* [`String::from_utf8_lossy_owned`](https://doc.rust-lang.org/stable/std/string/struct.String.html#method.from_utf8_lossy_owned)
* [`string::FromUtf8Error::into_utf8_lossy`](https://doc.rust-lang.org/stable/std/string/struct.FromUtf8Error.html#method.into_utf8_lossy)
* [`FusedIterator for StepBy<I>`](https://doc.rust-lang.org/stable/std/iter/struct.StepBy.html#impl-FusedIterator-for-StepBy%3CI%3E)
* [`std::fs::set_times`](https://doc.rust-lang.org/stable/std/fs/fn.set_times.html)
* [`std::fs::set_times_nofollow`](https://doc.rust-lang.org/stable/std/fs/fn.set_times_nofollow.html)
* [`<LocalKey<Cell<T>>>::update`](https://doc.rust-lang.org/stable/std/thread/struct.LocalKey.html#method.update)

[§](#cargo-1)Cargo
------------------

* Add a new built-in profile `debug`. This is a preparation for transitioning the `dev` profile away from debugging to give a saner default for faster development iterations. Currently there is no difference between `dev` and `debug` profiles. [docs](https://doc.rust-lang.org/nightly/cargo/reference/profiles.html#debug-1) [#17214](https://github.com/rust-lang/cargo/pull/17214)
* Workspace members on edition 2024 or later can now override an inherited workspace dependency’s `default-features` field. For example, `serde = { workspace = true, default-features = false }` now turns off default features even when the workspace definition enables them. On earlier editions, `default-features = false` is ignored with a warning. ([RFC 3945](https://github.com/rust-lang/rfcs/pull/3945)) [#17126](https://github.com/rust-lang/cargo/pull/17126)

See also the [full Cargo changelog](https://doc.rust-lang.org/nightly/cargo/CHANGELOG.html#cargo-199-2026-10-01)

[§](#rustdoc-1)Rustdoc
----------------------

* [Add new `unused_footnote_definition` rustdoc lint](https://github.com/rust-lang/rust/pull/137858)
* Smarter filtering of trait impls yields performance improvements of 20% on average and up to 40% on some real-world crates. ([1](https://github.com/rust-lang/rust/pull/159623), [2](https://github.com/rust-lang/rust/pull/159721), [3](https://github.com/rust-lang/rust/pull/159779), [4](https://github.com/rust-lang/rust/pull/159854), [5](https://github.com/rust-lang/rust/pull/159091))

[§](#compatibility-notes-1)Compatibility Notes
----------------------------------------------

* [Fully deprecate the legacy integral modules](https://github.com/rust-lang/rust/pull/146882). For example, `std::i32::MAX` should be accessed via `i32::MAX` instead.
* [Upgrade `no_mangle_generic_items` into hard error](https://github.com/rust-lang/rust/pull/154585)
* [The `Pin::new_unchecked` has had its safety invariants changed slightly](https://github.com/rust-lang/rust/pull/156935)
* [Do not promote references to extern statics](https://github.com/rust-lang/rust/pull/157641)
* [Ensure that the inferred types of `let` patterns typecheck](https://github.com/rust-lang/rust/pull/157841)
* [hermit/fs: Return `unsupported()` instead of `from_raw_os_error(22)`](https://github.com/rust-lang/rust/pull/158247)
* [Fixed a bug where `#[repr(simd)]` was accidentally allowed on macro invocations on stable Rust](https://github.com/rust-lang/rust/pull/158523)
* [Abort const-eval when there are generics in the type of the value being produced](https://github.com/rust-lang/rust/pull/159504)
* [Attributes not applying to anything are now an error in code blocks in doc comments](https://github.com/rust-lang/rust/pull/159849)
* [`Box::leak`: tell people to avoid unleaking](https://github.com/rust-lang/rust/pull/160323)
* [PowerPC inline ASM: Fix scalar floats being in the wrong vector lane on little endian](https://github.com/rust-lang/rust/pull/160441)
* [Do not take `doc(cfg())` into account when filtering doctests](https://github.com/rust-lang/rust/pull/159014)
* [Infer anonymous lifetimes in the types of associated consts as `'static`](https://github.com/rust-lang/rust/pull/156508)
* Macros that expand to a semicolon now produce a warning lint (`semicolon_in_expressions_from_non_local_macros`) even when the macro comes from another crate. Previously, such warnings only appeared for macros from the same crate, to avoid showing warnings that can’t be fixed locally; however, this masked problems, as integration tests from the crate providing the macro get compiled as a separate crate, so tests often wouldn’t reveal this issue. If you encounter a lint like this, please make sure to report it to the crate providing the macro so they can fix it; don’t just silence it in your own crate.
  + [`semicolon_in_expressions_from_macros`: Lint on non-local macros too](https://github.com/rust-lang/rust/pull/159222)
  + [Split non-local `semicolon_in_expressions_from_macros` into a separate lint](https://github.com/rust-lang/rust/pull/159700)
* In Cargo, incremental compilation is now disabled by default when running in CI. CI is detected via the `CI` environment variable. [#17220](https://github.com/rust-lang/cargo/pull/17220)
* [The Rust Reference no longer recommends using a single pattern to match a union alongside another value, such as in a manually-written tagged union](https://github.com/rust-lang/reference/pull/2303). This was because it was found that such code would, in some circumstances, result in the compiler reading the contents of the union before checking if the rest of the scrutinee matches the rest of the pattern. This can cause undefined behavior in code similar to what the reference previously recommended.

[§](#internal-changes)Internal Changes
--------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Update to LLVM 23](https://github.com/rust-lang/rust/pull/158734)

[§](#version-1981-2026-09-03)Version 1.98.1 (2026-09-03)
========================================================

* [rustc: fix miscompilation in generating vtables](https://github.com/rust-lang/rust/issues/161441)

[§](#version-1980-2026-08-20)Version 1.98.0 (2026-08-20)
========================================================

[§](#language-2)Language
------------------------

* [Allow shortening lifetime of `&mut` when unsize-coercing, even in an invariant position.](https://github.com/rust-lang/rust/pull/149219) For example, you can now coerce a `Cell<&'long mut i32>` to a `Cell<&'short mut dyn Send>`. Such shortenings were already previously allowed when coercing a `&mut` to a `&`, or coercing a `&` to a `&`.
* [Add deny-by-default `invalid_runtime_symbol_definitions` lint and warn-by-default `suspicious_runtime_symbol_definitions` lint](https://github.com/rust-lang/rust/pull/155521)
  + The lints currently specifically targets `core` runtime symbols like `memcmp`, `memset`, `strlen`, … and is planned to be expanded in the next few releases.
* [Add warn-by-default `c_void_returns` lint to check `core::ffi::c_void` as a return type](https://github.com/rust-lang/rust/pull/156379)

[§](#platform-support-2)Platform Support
----------------------------------------

* [Add `powerpc64-unknown-linux-gnuelfv2` as Tier 3](https://github.com/rust-lang/rust/pull/144220)
* [Add `aarch64-unknown-linux-pauthtest` as Tier 3 target](https://github.com/rust-lang/rust/pull/155722)
* [Promote `thumbv7a-none-eabi` to Tier 2](https://github.com/rust-lang/rust/pull/155763)
* [Promote `thumbv7a-none-eabihf` to Tier 2](https://github.com/rust-lang/rust/pull/155763)
* [Promote `thumbv7r-none-eabi` to Tier 2](https://github.com/rust-lang/rust/pull/155763)
* [Promote `thumbv7r-none-eabihf` to Tier 2](https://github.com/rust-lang/rust/pull/155763)
* [Promote `thumbv8r-none-eabihf` to Tier 2](https://github.com/rust-lang/rust/pull/155763)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-2)Libraries
--------------------------

* [Change `Location<'_>` lifetime to `'static` in `Panic[Hook]Info`](https://github.com/rust-lang/rust/pull/146561)
* [Document panic in `RangeInclusive::from(legacy::RangeInclusive)`](https://github.com/rust-lang/rust/pull/155421)
* [Document that `ManuallyDrop`’s `Box` interaction has been fixed](https://github.com/rust-lang/rust/pull/155750)
* [Stabilize LoongArch CRC Intrinsics](https://github.com/rust-lang/rust/issues/156908)
* [The `derive` macro is available at `{core,std}::derive`.](https://github.com/rust-lang/rust/issues/154645) This was previously [unintentionally stabilized in 1.96](https://github.com/rust-lang/rust/issues/159856), but is now [explicitly accepted](https://github.com/rust-lang/rust/issues/154645) as a stabilized API.
  + Please note that the MSRV for `{core,std}::derive` will be 1.96, and not 1.98.

[§](#stabilized-apis-2)Stabilized APIs
--------------------------------------

* [`str::substr_range`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.substr_range)
* [`[T]::subslice_range`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.subslice_range)
* [`core::fmt::NumBuffer`](https://doc.rust-lang.org/stable/core/fmt/struct.NumBuffer.html)
* [`<{integer}>::format_into`](https://doc.rust-lang.org/stable/core/primitive.usize.html#method.format_into)
* [`Send/Sync for std::process::CommandArgs`](https://doc.rust-lang.org/stable/std/process/struct.CommandArgs.html#impl-Send-for-CommandArgs%3C'a%3E)
* [`{fN}::algebraic_add`](https://doc.rust-lang.org/stable/core/primitive.f32.html#method.algebraic_add)
* [`{fN}::algebraic_sub`](https://doc.rust-lang.org/stable/core/primitive.f32.html#method.algebraic_sub)
* [`{fN}::algebraic_mul`](https://doc.rust-lang.org/stable/core/primitive.f32.html#method.algebraic_mul)
* [`{fN}::algebraic_div`](https://doc.rust-lang.org/stable/core/primitive.f32.html#method.algebraic_div)
* [`{fN}::algebraic_rem`](https://doc.rust-lang.org/stable/core/primitive.f32.html#method.algebraic_rem)
* [`NonZero<{integer}>::from_str_radix`](https://doc.rust-lang.org/stable/core/num/struct.NonZero.html#method.from_str_radix-4)
* [`String::from_utf16le`](https://doc.rust-lang.org/stable/std/string/struct.String.html#method.from_utf16le)
* [`String::from_utf16le_lossy`](https://doc.rust-lang.org/stable/std/string/struct.String.html#method.from_utf16le_lossy)
* [`String::from_utf16be`](https://doc.rust-lang.org/stable/std/string/struct.String.html#method.from_utf16be)
* [`String::from_utf16be_lossy`](https://doc.rust-lang.org/stable/std/string/struct.String.html#method.from_utf16be_lossy)
* [`[T]::strip_circumfix`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.strip_circumfix)
* [`str::strip_circumfix`](https://doc.rust-lang.org/stable/core/primitive.str.html#method.strip_circumfix)
* [`Atomic<T>::from_mut`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.Atomic.html#method.from_mut)
* [`Atomic<T>::get_mut_slice`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.Atomic.html#method.get_mut_slice)
* [`Atomic<T>::from_mut_slice`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.Atomic.html#method.from_mut_slice)
* [`std::range::legacy`](https://doc.rust-lang.org/stable/std/range/legacy/index.html)
* [`bool::ok_or`](https://doc.rust-lang.org/stable/std/primitive.bool.html#method.ok_or)
* [`bool::ok_or_else`](https://doc.rust-lang.org/stable/std/primitive.bool.html#method.ok_or_else)
* [`Option::map_or_default`](https://doc.rust-lang.org/stable/std/option/enum.Option.html#method.map_or_default)
* [`Result::map_or_default`](https://doc.rust-lang.org/stable/std/result/enum.Result.html#method.map_or_default)
* [`Box::as_ptr`](https://doc.rust-lang.org/stable/std/boxed/struct.Box.html#method.as_ptr)
* [`Box::as_mut_ptr`](https://doc.rust-lang.org/stable/std/boxed/struct.Box.html#method.as_mut_ptr)
* [`Path::is_empty`](https://doc.rust-lang.org/stable/std/path/struct.Path.html#method.is_empty)
* [`PathBuf::into_string`](https://doc.rust-lang.org/stable/std/path/struct.PathBuf.html#method.into_string)
* [`arch::{arm,aarch64}::vdot*`: NEON dot product intrinsics](https://github.com/rust-lang/rust/issues/117224)

[§](#compatibility-notes-2)Compatibility Notes
----------------------------------------------

* [If fully elided, lifetime bounds of trait object types may now resolve differently or even get rejected in very specific niche scenarios](https://github.com/rust-lang/rust/pull/129543)
* [Error in more cases of ambiguous imports](https://github.com/rust-lang/rust/pull/145108)
* [Switch the destructors implementation for thread locals on Windows to use Fiber Local Storage (FLS)](https://github.com/rust-lang/rust/pull/148799)
* [Convert some cases of the `ambiguous_glob_imports` lint into a hard error](https://github.com/rust-lang/rust/pull/149195)
* [Where-bounds of the form `Type = Type` and `Type == Type` are no longer syntactically allowed](https://github.com/rust-lang/rust/pull/153513)
* [Ensure Send/Sync is not implemented for std::env::Vars{,Os}](https://github.com/rust-lang/rust/pull/155153)
* [Fix that in some attributes, arguments were not properly rejected](https://github.com/rust-lang/rust/pull/155193)
* [`repr(transparent)` is now more strict about which fields have “trivial” layout and hence can be ignored: `repr(C)` types, types with private fields, and `#[non_exhaustive]` types are no longer considered “trivial”](https://github.com/rust-lang/rust/pull/155299)
* [Correctly check whether types have equal size in `transmute()` when some `repr` attributes are involved.](https://github.com/rust-lang/rust/pull/155418)
* [More characters are escaped when printing strings and chars](https://github.com/rust-lang/rust/pull/155527)
* [Implement fast path for `derive(PartialOrd)` when deriving `Ord`](https://github.com/rust-lang/rust/pull/155598)
  This can break crates in practice where a type’s PartialOrd and Ord impls were inconsistent with each other.
* [Add temporary scope to `assert_eq` and `assert_ne`](https://github.com/rust-lang/rust/pull/155739)
* Closed a hole in the pattern matching [structural equality](https://doc.rust-lang.org/reference/patterns.html#constant-patterns) check, preventing cases where a match of a constant would be allowed, despite disagreeing with a manually written `PartialEq` implementation, when a `derive(PartialEq)` implementation for that type also exists.
* [On Emscripten the WASM exception handling ABI is now unconditionally used](https://github.com/rust-lang/rust/pull/156928) The `-Zemscripten-wasm-eh=false` flag to switch back to JS exceptions has been removed.
* [The UNSAFE\_CODE lint is now consistently emitted for all unsafe attributes](https://github.com/rust-lang/rust/pull/157201)
* [Solaris: remove `File::lock` implementation, it has the wrong semantics (return “unsupported” instead)](https://github.com/rust-lang/rust/pull/157509)
* [Windows-gnu targets now specify baseline tools versions](https://github.com/rust-lang/rust/pull/158020)
* [rustfmt now discovers module files that are defined in `cfg_select!`](https://github.com/rust-lang/rust/pull/158372)
  This may cause more code to be formatted which was previously ignored.

[§](#version-1971-2026-07-16)Version 1.97.1 (2026-07-16)
========================================================

* [rustc: Fix miscompilation in LLVM optimization](https://github.com/rust-lang/rust/issues/159035)
  This backports an LLVM submodule bump to include the LLVM-side fix and a
  revert of the rustc change that is one known trigger for the bug. The rustc
  side revert should not be strictly necessary but is done out of abundance of caution.

[§](#version-1970-2026-07-09)Version 1.97.0 (2026-07-09)
========================================================

[§](#language-3)Language
------------------------

* [Consider `Result<T, Uninhabited>` and `ControlFlow<Uninhabited, T>` to be equivalent to `T` for must use lint](https://github.com/rust-lang/rust/pull/148214)
* [Add allow-by-default `dead_code_pub_in_binary` lint for unused pub items in binary crates](https://github.com/rust-lang/rust/pull/149509)
* [Stabilize the `div32`, `lam-bh`, `lamcas`, `ld-seq-sa` and `scq` target features](https://github.com/rust-lang/rust/pull/154510)
* [Stabilize `cfg(target_has_atomic_primitive_alignment)`](https://github.com/rust-lang/rust/pull/155006)
* [Allow trailing `self` in imports in more cases](https://github.com/rust-lang/rust/pull/155137)

[§](#platform-support-3)Platform Support
----------------------------------------

* [nvptx64-nvidia-cuda: drop support for old architectures and old ISAs](https://github.com/rust-lang/rust/pull/152443)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#stabilized-apis-3)Stabilized APIs
--------------------------------------

* [`Default for RepeatN`](https://doc.rust-lang.org/stable/std/iter/struct.RepeatN.html#impl-Default-for-RepeatN%3CA%3E)
* [`Copy for ffi::FromBytesUntilNulError`](https://doc.rust-lang.org/stable/std/ffi/struct.FromBytesUntilNulError.html#impl-Copy-for-FromBytesUntilNulError)
* [`Send for std::fs::File` on UEFI](https://github.com/rust-lang/rust/pull/154003)
* [`<{integer}>::isolate_highest_one`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.isolate_highest_one)
* [`<{integer}>::isolate_lowest_one`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.isolate_lowest_one)
* [`<{integer}>::highest_one`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.highest_one)
* [`<{integer}>::lowest_one`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.lowest_one)
* [`<{integer}>::bit_width`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.bit_width)
* [`NonZero<{integer}>::isolate_highest_one`](https://doc.rust-lang.org/stable/std/num/struct.NonZero.html#method.isolate_highest_one)
* [`NonZero<{integer}>::isolate_lowest_one`](https://doc.rust-lang.org/stable/std/num/struct.NonZero.html#method.isolate_lowest_one)
* [`NonZero<{integer}>::highest_one`](https://doc.rust-lang.org/stable/std/num/struct.NonZero.html#method.highest_one)
* [`NonZero<{integer}>::lowest_one`](https://doc.rust-lang.org/stable/std/num/struct.NonZero.html#method.lowest_one)
* [`NonZero<{integer}>::bit_width`](https://doc.rust-lang.org/stable/std/num/struct.NonZero.html#method.bit_width)

These previously stable APIs are now stable in const contexts:

* [`char::is_control`](https://doc.rust-lang.org/stable/std/primitive.char.html#method.is_control)

[§](#cargo-2)Cargo
------------------

* [Stabilize `build.warnings` config.](https://github.com/rust-lang/cargo/pull/16796) This controls how lint warnings from local packages are treated. Useful for enforcing a warning-free build in CI, replacing `-Dwarnings`. [docs](https://doc.rust-lang.org/nightly/cargo/reference/config.html#buildwarnings)
* [Stabilize `resolver.lockfile-path` config.](https://github.com/rust-lang/cargo/pull/16694) This allows specifying the path to the lockfile to use when resolving dependencies. Useful when working with read-only source directories. [docs](https://doc.rust-lang.org/nightly/cargo/reference/config.html#resolverlockfile-path)
* [cargo-clean: Error when `--target-dir` doesn’t look like a Cargo target directory.](https://github.com/rust-lang/cargo/pull/16712) This prevents accidental deletion of non-target directories.
* [Add `-m` shorthand for `--manifest-path`](https://github.com/rust-lang/cargo/pull/16858)
* [Remove `curl` dependency from `crates-io` crate](https://github.com/rust-lang/cargo/pull/16936)

[§](#rustdoc-2)Rustdoc
----------------------

* [Stabilize `--emit` flag](https://github.com/rust-lang/rust/pull/146220)
* [Stabilize `--remap-path-prefix`](https://github.com/rust-lang/rust/pull/155307)

[§](#compatibility-notes-3)Compatibility Notes
----------------------------------------------

* [Emit a future-compatibility warning when relying on `f32: From<{float}>` to constrain `{float}`](https://github.com/rust-lang/rust/pull/139087)
* [Rust will use the v0 symbol mangling scheme by default.](https://github.com/rust-lang/rust/pull/151994) This may cause some tools (such as debuggers or profilers, especially with old versions) to fail to demangle symbols emitted by Rust. It may also cause the formatting of text in backtraces to change.
* [Prevent deref coercions in `pin!`, in order to prevent unsoundness.](https://github.com/rust-lang/rust/pull/153457) The most likely case where this might impact users is: writing `pin!(x)` where `x` has type `&mut T` will now always correctly produce a value of type `Pin<&mut &mut T>`, instead of sometimes allowing a coercion that produces a value of type `Pin<&mut T>`. This coercion was previously incorrectly allowed since Rust 1.88.0.
* [Deprecate `std::char` constants and functions](https://github.com/rust-lang/rust/pull/153873)
* [Warn on linker output by default](https://github.com/rust-lang/rust/pull/153968)
* [Remove hidden `f64` methods which have been deprecated since 1.0](https://github.com/rust-lang/rust/pull/153975)
* [report the `varargs_without_pattern` lint in deps](https://github.com/rust-lang/rust/pull/154599)
* [Forbid passing generic arguments to module path segments even if the module reexports a generic enum variant](https://github.com/rust-lang/rust/pull/154971)
* [Error on invalid macho `link_section` specifier](https://github.com/rust-lang/rust/pull/155065)
* The encoding of certain `enum`s [have changed](https://github.com/rust-lang/rust/pull/155473). This is not a breaking change, as it only applies to `enum`s without layout guarantees, but is noted here as we’ve seen people impacted from having made assumptions about the layout algorithm.
* [Error on `#[export_name = "..."]` where the name is empty](https://github.com/rust-lang/rust/pull/155515)
* [Syntactically reject tuple index shorthands in struct patterns](https://github.com/rust-lang/rust/pull/155698)
* [validate `#[link_name = "..."]` & `#[link(name = "...")]` parameters](https://github.com/rust-lang/rust/pull/155817)
* On Windows, after calling `shutdown` on a socket to shut down the write side, attempting to write to the socket will now produce a `BrokenPipe` error rather than `Other`. [Map `WSAESHUTDOWN` to `io::ErrorKind::BrokenPipe`](https://github.com/rust-lang/rust/pull/156063)

[§](#version-1961-2026-06-30)Version 1.96.1 (2026-06-30)
========================================================

* [Cargo: fix timeout/retry behavior](https://github.com/rust-lang/cargo/pull/17131)
* [Cargo: apply patches for CVE-2025-15661, CVE-2026-55199, and CVE-2026-55200 to libssh2](https://github.com/rust-lang/cargo/pull/17140)
* [rustc: fix miscompilation in MIR optimization](https://github.com/rust-lang/rust/pull/158214)

[§](#version-1960-2026-05-28)Version 1.96.0 (2026-05-28)
========================================================

[§](#language-4)Language
------------------------

* [Allow passing `expr` metavariable to `cfg`](https://github.com/rust-lang/rust/pull/146961)
* [Always coerce never types in tuple expressions](https://github.com/rust-lang/rust/pull/147834)
* [Avoid incorrect inference guidance of function arguments in rare cases](https://github.com/rust-lang/rust/pull/150316)
* [Support s390x vector registers in inline assembly](https://github.com/rust-lang/rust/pull/154184)
* [Allow using constants of type `ManuallyDrop` as patterns (fixing a regression introduced in 1.94.0)](https://github.com/rust-lang/rust/pull/154891)

[§](#compiler-2)Compiler
------------------------

* [Enable link relaxation feature for LoongArch Linux targets](https://github.com/rust-lang/rust/pull/153427)
* [Update `riscv64gc-unknown-fuchsia` baseline to RVA22 + vector](https://github.com/rust-lang/rust/pull/155072)

[§](#libraries-3)Libraries
--------------------------

* [Support iterating over ranges of `NonZero` integers](https://github.com/rust-lang/rust/pull/127534)
* [refactor ‘valid for read/write’ definition: exclude null; add that as an exception on individual methods instead](https://github.com/rust-lang/rust/pull/152615)
* [Fix SGX delayed host lookup via ToSocketAddr](https://github.com/rust-lang/rust/pull/152851)

[§](#stabilized-apis-4)Stabilized APIs
--------------------------------------

* [`assert_matches!`](https://doc.rust-lang.org/stable/std/macro.assert_matches.html)
* [`debug_assert_matches!`](https://doc.rust-lang.org/stable/std/macro.debug_assert_matches.html)
* [`From<T> for AssertUnwindSafe<T>`](https://doc.rust-lang.org/stable/std/panic/struct.AssertUnwindSafe.html#impl-From%3CT%3E-for-AssertUnwindSafe%3CT%3E)
* [`From<T> for LazyCell<T, F>`](https://doc.rust-lang.org/stable/std/cell/struct.LazyCell.html#impl-From%3CT%3E-for-LazyCell%3CT,+F%3E)
* [`From<T> for LazyLock<T, F>`](https://doc.rust-lang.org/stable/std/sync/struct.LazyLock.html#impl-From%3CT%3E-for-LazyLock%3CT,+F%3E)
* [`core::range::RangeToInclusive`](https://doc.rust-lang.org/stable/core/range/struct.RangeToInclusive.html)
* [`core::range::RangeToInclusiveIter`](https://doc.rust-lang.org/stable/core/range/struct.RangeToInclusiveIter.html)
* [`core::range::RangeFrom`](https://doc.rust-lang.org/stable/core/ops/struct.RangeFrom.html)
* [`core::range::RangeFromIter`](https://doc.rust-lang.org/stable/core/ops/struct.RangeFromIter.html)
* [`core::range::Range`](https://doc.rust-lang.org/stable/std/range/struct.Range.html)
* [`core::range::RangeIter`](https://doc.rust-lang.org/stable/std/range/struct.RangeIter.html)

[§](#cargo-3)Cargo
------------------

* [Allow a dependency to specify both a git repository and an alternate registry.](https://github.com/rust-lang/cargo/pull/16810/) Just like with crates.io, the git repository will be used locally, but the registry version will be used when published.
* [Added `target.'cfg(..)'.rustdocflags` support in configuration.](https://github.com/rust-lang/cargo/pull/16846)
* Fixed [CVE-2026-5222](https://blog.rust-lang.org/2026/05/25/cve-2026-5222/) and [CVE-2026-5223](https://blog.rust-lang.org/2026/05/25/cve-2026-5223/).

[§](#rustdoc-3)Rustdoc
----------------------

* [Deprecation notes are now rendered like any other documentation](https://github.com/rust-lang/rust/pull/149931). Previously they used the css `white-space: pre-wrap;` property and stripped any `<p>` elements from the rendered html, however this caused issues and unintuitive behavior. The new behavior should be more predictable, however some multi-line deprecation notes will now be rendered as as single lines. If this is undesirable, you can use the standard markdown method of forcing a linebreak, which is two spaces followed by a newline (`"\n"`).
* [Don’t emit rustdoc `missing_doc_code_examples` lint on impl items](https://github.com/rust-lang/rust/pull/154048)
* [Separate methods and associated functions in sidebar](https://github.com/rust-lang/rust/pull/154644)

[§](#compatibility-notes-4)Compatibility Notes
----------------------------------------------

* [Fix layout of `#[repr(Int)]` enums in some edge cases involving fields of uninhabited zero-sized types](https://github.com/rust-lang/rust/pull/146989)
* [Prevent unsize-coercing into `Pin<Foo>` where `Foo` doesn’t implement `Deref`. Some such coercions were previously allowed, but produce a type with no useful public API.](https://github.com/rust-lang/rust/pull/149218)
* [rustc: Stop passing `--allow-undefined` on wasm targets](https://github.com/rust-lang/rust/pull/149868)
* [Gate the accidentally stabilized `#![reexport_test_harness_main]` attribute](https://github.com/rust-lang/rust/pull/152210)
* [Error on return-position-impl-trait-in-traits whose types are too private](https://github.com/rust-lang/rust/pull/152543)
* [Report the `uninhabited_static` lint in dependencies and make it deny-by-default](https://github.com/rust-lang/rust/pull/152853)
* [Distributed builds now contain non-split debuginfo for windows-gnu](https://github.com/rust-lang/rust/pull/152870)
  This appears to improve the quality of backtraces. This change has no effect on the defaults for the output of rustc/cargo on these targets.
* [Check const generic arguments are correctly typed in more positions](https://github.com/rust-lang/rust/pull/152931)
* [Remove `-Csoft-float`](https://github.com/rust-lang/rust/pull/152973)
* [Importing structs with `::{self [as name]}`, e.g., `struct S {}; use S::{self as Other};`, is now no longer permitted because `{self}` imports require a module parent.](https://github.com/rust-lang/rust/pull/152996)
* [For `export_name`, `link_name`, and `link_section` attributes, if multiple of the same attribute is present, the first one now takes precedence.](https://github.com/rust-lang/rust/pull/153041)
* [Update the minimum external LLVM to 21](https://github.com/rust-lang/rust/pull/153684)
* On `avr` targets, C’s `double` type is 32-bit by default, so [change `c_double` to `f32` on `avr` targets to match](https://github.com/rust-lang/rust/pull/154647). This is a breaking change, but necessary to make `c_double` match C’s double.
* [`BTreeMap::append()` was optimized, which may now cause panics for types with incorrect `Ord` impls](https://github.com/rust-lang/rust/pull/153107)

[§](#internal-changes-1)Internal Changes
----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [JSON targets: `aarch64` softfloat targets now have to have `rustc_abi` set to `"softfloat"`](https://github.com/rust-lang/rust/pull/152941)
* [target specs: stricter checks for LLVM ABI values, and correlate that with `cfg(target_abi)`](https://github.com/rust-lang/rust/pull/153769)

[§](#version-1950-2026-04-16)Version 1.95.0 (2026-04-16)
========================================================

[§](#language-5)Language
------------------------

* [Stabilize `if let` guards on match arms](https://github.com/rust-lang/rust/pull/141295)
* [`irrefutable_let_patterns` lint no longer lints on let chains](https://github.com/rust-lang/rust/pull/146832)
* [Support importing path-segment keywords with renaming](https://github.com/rust-lang/rust/pull/146972)
* [Stabilize inline assembly for PowerPC and PowerPC64](https://github.com/rust-lang/rust/pull/147996)
* [const-eval: be more consistent in the behavior of padding during typed copies](https://github.com/rust-lang/rust/pull/148967)
* [Const blocks are no longer evaluated to determine if expressions involving fallible operations can implicitly be constant-promoted.](https://github.com/rust-lang/rust/pull/150557). Expressions whose ability to implicitly be promoted would depend on the result of a const block are no longer implicitly promoted.
* [Make operational semantics of pattern matching independent of crate and module](https://github.com/rust-lang/rust/pull/150681)

[§](#compiler-3)Compiler
------------------------

* [Stabilize `--remap-path-scope` for controlling the scoping of how paths get remapped in the resulting binary](https://github.com/rust-lang/rust/pull/147611)
* [Apply patches for CVE-2026-6042 and CVE-2026-40200 to vendored musl](https://github.com/rust-lang/rust/pull/155171)

[§](#platform-support-4)Platform Support
----------------------------------------

* [Promote `powerpc64-unknown-linux-musl` to Tier 2 with host tools](https://github.com/rust-lang/rust/pull/149962)
* [Promote `aarch64-apple-tvos` to Tier 2](https://github.com/rust-lang/rust/pull/152021)
* [Promote `aarch64-apple-tvos-sim` to Tier 2](https://github.com/rust-lang/rust/pull/152021)
* [Promote `aarch64-apple-watchos` to Tier 2](https://github.com/rust-lang/rust/pull/152021)
* [Promote `aarch64-apple-watchos-sim` to Tier 2](https://github.com/rust-lang/rust/pull/152021)
* [Promote `aarch64-apple-visionos` to Tier 2](https://github.com/rust-lang/rust/pull/152021)
* [Promote `aarch64-apple-visionos-sim` to Tier 2](https://github.com/rust-lang/rust/pull/152021)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-4)Libraries
--------------------------

* [`thread::scope`: document how join interacts with TLS destructors](https://github.com/rust-lang/rust/pull/149482)
* [Speed up `str::contains` on aarch64 targets with `neon` target feature enabled by default](https://github.com/rust-lang/rust/pull/152176)

[§](#stabilized-apis-5)Stabilized APIs
--------------------------------------

* [`MaybeUninit<[T; N]>: From<[MaybeUninit<T>; N]>`](https://doc.rust-lang.org/stable/std/mem/union.MaybeUninit.html#impl-From%3CMaybeUninit%3C%5BT;+N%5D%3E%3E-for-%5BMaybeUninit%3CT%3E;+N%5D)
* [`MaybeUninit<[T; N]>: AsRef<[MaybeUninit<T>; N]>`](https://doc.rust-lang.org/stable/std/mem/union.MaybeUninit.html#impl-AsRef%3C%5BMaybeUninit%3CT%3E;+N%5D%3E-for-MaybeUninit%3C%5BT;+N%5D%3E)
* [`MaybeUninit<[T; N]>: AsRef<[MaybeUninit<T>]>`](https://doc.rust-lang.org/stable/std/mem/union.MaybeUninit.html#impl-AsRef%3C%5BMaybeUninit%3CT%3E%5D%3E-for-MaybeUninit%3C%5BT;+N%5D%3E)
* [`MaybeUninit<[T; N]>: AsMut<[MaybeUninit<T>; N]>`](https://doc.rust-lang.org/beta/std/mem/union.MaybeUninit.html#impl-AsMut%3C%5BMaybeUninit%3CT%3E;+N%5D%3E-for-MaybeUninit%3C%5BT;+N%5D%3E)
* [`MaybeUninit<[T; N]>: AsMut<[MaybeUninit<T>]>`](https://doc.rust-lang.org/stable/std/mem/union.MaybeUninit.html#impl-AsMut%3C%5BMaybeUninit%3CT%3E%5D%3E-for-MaybeUninit%3C%5BT;+N%5D%3E)
* [`[MaybeUninit<T>; N]: From<MaybeUninit<[T; N]>>`](https://doc.rust-lang.org/stable/std/mem/union.MaybeUninit.html#impl-From%3C%5BMaybeUninit%3CT%3E;+N%5D%3E-for-MaybeUninit%3C%5BT;+N%5D%3E)
* [`Cell<[T; N]>: AsRef<[Cell<T>; N]>`](https://doc.rust-lang.org/stable/std/cell/struct.Cell.html#impl-AsRef%3C%5BCell%3CT%3E;+N%5D%3E-for-Cell%3C%5BT;+N%5D%3E)
* [`Cell<[T; N]>: AsRef<[Cell<T>]>`](https://doc.rust-lang.org/stable/std/cell/struct.Cell.html#impl-AsRef%3C%5BCell%3CT%3E%5D%3E-for-Cell%3C%5BT;+N%5D%3E)
* [`Cell<[T]>: AsRef<[Cell<T>]>`](https://doc.rust-lang.org/stable/std/cell/struct.Cell.html#impl-AsRef%3C%5BCell%3CT%3E%5D%3E-for-Cell%3C%5BT%5D%3E)
* [`bool: TryFrom<{integer}>`](https://doc.rust-lang.org/stable/std/primitive.bool.html#impl-TryFrom%3Cu128%3E-for-bool)
* [`AtomicPtr::update`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicPtr.html#method.update)
* [`AtomicPtr::try_update`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicPtr.html#method.try_update)
* [`AtomicBool::update`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicBool.html#method.update)
* [`AtomicBool::try_update`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicBool.html#method.try_update)
* [`AtomicIn::update`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicIsize.html#method.update)
* [`AtomicIn::try_update`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicIsize.html#method.try_update)
* [`AtomicUn::update`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicUsize.html#method.update)
* [`AtomicUn::try_update`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicUsize.html#method.try_update)
* [`cfg_select!`](https://doc.rust-lang.org/stable/std/macro.cfg_select.html)
* [`mod core::range`](https://doc.rust-lang.org/stable/core/range/index.html)
* [`core::range::RangeInclusive`](https://doc.rust-lang.org/stable/core/range/struct.RangeInclusive.html)
* [`core::range::RangeInclusiveIter`](https://doc.rust-lang.org/stable/core/range/struct.RangeInclusiveIter.html)
* [`core::hint::cold_path`](https://doc.rust-lang.org/stable/core/hint/fn.cold_path.html)
* [`<*const T>::as_ref_unchecked`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.as_ref_unchecked)
* [`<*mut T>::as_ref_unchecked`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.as_ref_unchecked-1)
* [`<*mut T>::as_mut_unchecked`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.as_mut_unchecked)
* [`Vec::push_mut`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.push_mut)
* [`Vec::insert_mut`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.insert_mut)
* [`VecDeque::push_front_mut`](https://doc.rust-lang.org/stable/std/collections/struct.VecDeque.html#method.push_front_mut)
* [`VecDeque::push_back_mut`](https://doc.rust-lang.org/stable/std/collections/struct.VecDeque.html#method.push_back_mut)
* [`VecDeque::insert_mut`](https://doc.rust-lang.org/stable/std/collections/struct.VecDeque.html#method.insert_mut)
* [`LinkedList::push_front_mut`](https://doc.rust-lang.org/stable/std/collections/struct.LinkedList.html#method.push_front_mut)
* [`LinkedList::push_back_mut`](https://doc.rust-lang.org/stable/std/collections/struct.LinkedList.html#method.push_back_mut)
* [`Layout::dangling_ptr`](https://doc.rust-lang.org/stable/std/alloc/struct.Layout.html#method.dangling_ptr)
* [`Layout::repeat`](https://doc.rust-lang.org/stable/std/alloc/struct.Layout.html#method.repeat)
* [`Layout::repeat_packed`](https://doc.rust-lang.org/stable/std/alloc/struct.Layout.html#method.repeat_packed)
* [`Layout::extend_packed`](https://doc.rust-lang.org/stable/std/alloc/struct.Layout.html#method.extend_packed)
* [`core::arch::aarch64::__jcvt`](https://doc.rust-lang.org/stable/core/arch/aarch64/fn.__jcvt.html)

These previously stable APIs are now stable in const contexts:

* [`fmt::from_fn`](https://doc.rust-lang.org/stable/std/fmt/fn.from_fn.html)
* [`ControlFlow::is_break`](https://doc.rust-lang.org/stable/core/ops/enum.ControlFlow.html#method.is_break)
* [`ControlFlow::is_continue`](https://doc.rust-lang.org/stable/core/ops/enum.ControlFlow.html#method.is_continue)

[§](#rustdoc-4)Rustdoc
----------------------

* [In search results, rank unstable items lower](https://github.com/rust-lang/rust/pull/149460)
* [Add new “hide deprecated items” setting in rustdoc](https://github.com/rust-lang/rust/pull/151091)

[§](#compatibility-notes-5)Compatibility Notes
----------------------------------------------

* [Array coercions may now result in less inference constraints than before](https://github.com/rust-lang/rust/pull/140283)
* Importing `$crate` without renaming, i.e. `use $crate::{self};`, is now no longer permitted due to stricter error checking for `self` imports.
* [const-eval: be more consistent in the behavior of padding during typed copies.](https://github.com/rust-lang/rust/pull/148967)
  In very rare cases, this may cause compilation errors due to bytes from parts of a pointer ending up in the padding bytes of a `const` or `static`.
* [A future-incompatibility warning lint `ambiguous_glob_imported_traits` is now reported when using an ambiguously glob imported trait](https://github.com/rust-lang/rust/pull/149058)
* [Check lifetime bounds of types mentioning only type parameters](https://github.com/rust-lang/rust/pull/149389)
* [Report more visibility-related ambiguous import errors](https://github.com/rust-lang/rust/pull/149596)
* [Deprecate `Eq::assert_receiver_is_total_eq` and emit future compatibility warnings on manual impls](https://github.com/rust-lang/rust/pull/149978)
* [powerpc64: Use the ELF ABI version set in target spec instead of guessing](https://github.com/rust-lang/rust/pull/150468) (fixes the ELF ABI used by the OpenBSD target)
* Matching on a `#[non_exhaustive]` enum [now reads the discriminant, even if the enum has only one variant](https://github.com/rust-lang/rust/pull/150681). This can cause closures to capture values that they previously wouldn’t.
* `mut ref` and `mut ref mut` patterns, part of the unstable [Match Ergonomics 2024 RFC](https://github.com/rust-lang/rust/issues/123076), were accidentally allowed on stable within struct pattern field shorthand. These patterns are now correctly feature-gated as unstable in this position.
* [Add future-compatibility warning for derive helper attributes which conflict with built-in attributes](https://github.com/rust-lang/rust/pull/151152)
* [JSON target specs](https://doc.rust-lang.org/rustc/targets/custom.html) have been destabilized and now require `-Z unstable-options` to use. Previously, they could not be used without the standard library, which has no stable build mechanism. In preparation for the `build-std` project adding that support, JSON target specs are being proactively gated to ensure they remain unstable even if `build-std` is stabilized. Cargo now includes the `-Z json-target-spec` CLI flag to automatically pass `-Z unstable-options` to the compiler when needed. See [#150151](https://github.com/rust-lang/rust/pull/150151), [#151534](https://github.com/rust-lang/rust/pull/150151), and [rust-lang/cargo#16557](https://github.com/rust-lang/cargo/pull/16557).
* [The arguments of `#[feature]` attributes on invalid targets are now checked](https://github.com/rust-lang/rust/issues/153764)

[§](#internal-changes-2)Internal Changes
----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Update to LLVM 22](https://github.com/rust-lang/rust/pull/150722)

[§](#version-1941-2026-03-26)Version 1.94.1 (2026-03-26)
========================================================

* [Fix `std::thread::spawn` on wasm32-wasip1-threads](https://github.com/rust-lang/rust/pull/153634)
* [Remove new methods added to `std::os::windows::fs::OpenOptionsExt`](https://github.com/rust-lang/rust/pull/153491)
  The new methods were unstable, but the trait itself is not sealed and so
  cannot be extended with non-default methods.
* [Clippy: fix ICE in `match_same_arms`](https://github.com/rust-lang/rust-clippy/pull/16685)
* [Cargo: update tar to 0.4.45](https://github.com/rust-lang/cargo/pull/16769)
  This resolves CVE-2026-33055 and CVE-2026-33056. Users of crates.io are not affected.
  See [blog](https://blog.rust-lang.org/2026/03/21/cve-2026-33056/) for more details.

[§](#version-1940-2026-03-05)Version 1.94.0 (2026-03-05)
========================================================

[§](#language-6)Language
------------------------

* [Impls and impl items inherit `dead_code` lint level of the corresponding traits and trait items](https://github.com/rust-lang/rust/pull/144113)
* [Stabilize additional 29 RISC-V target features including large portions of the RVA22U64 / RVA23U64 profiles](https://github.com/rust-lang/rust/pull/145948)
* [Add warn-by-default `unused_visibilities` lint for visibility on `const _` declarations](https://github.com/rust-lang/rust/pull/147136)
* [Update to Unicode 17](https://github.com/rust-lang/rust/pull/148321)
* [Avoid incorrect lifetime errors for closures](https://github.com/rust-lang/rust/pull/148329)

[§](#platform-support-5)Platform Support
----------------------------------------

* [Add `riscv64im-unknown-none-elf` as a tier 3 target](https://github.com/rust-lang/rust/pull/148790)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-5)Libraries
--------------------------

* [Relax `T: Ord` bound for some `BinaryHeap<T>` methods.](https://github.com/rust-lang/rust/pull/149408)

[§](#stabilized-apis-6)Stabilized APIs
--------------------------------------

* [`<[T]>::array_windows`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.array_windows)
* [`<[T]>::element_offset`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.element_offset)
* [`LazyCell::get`](https://doc.rust-lang.org/stable/std/cell/struct.LazyCell.html#method.get)
* [`LazyCell::get_mut`](https://doc.rust-lang.org/stable/std/cell/struct.LazyCell.html#method.get_mut)
* [`LazyCell::force_mut`](https://doc.rust-lang.org/stable/std/cell/struct.LazyCell.html#method.force_mut)
* [`LazyLock::get`](https://doc.rust-lang.org/stable/std/sync/struct.LazyLock.html#method.get)
* [`LazyLock::get_mut`](https://doc.rust-lang.org/stable/std/sync/struct.LazyLock.html#method.get_mut)
* [`LazyLock::force_mut`](https://doc.rust-lang.org/stable/std/sync/struct.LazyLock.html#method.force_mut)
* [`impl TryFrom<char> for usize`](https://doc.rust-lang.org/stable/std/convert/trait.TryFrom.html#impl-TryFrom%3Cchar%3E-for-usize)
* [`std::iter::Peekable::next_if_map`](https://doc.rust-lang.org/stable/std/iter/struct.Peekable.html#method.next_if_map)
* [`std::iter::Peekable::next_if_map_mut`](https://doc.rust-lang.org/stable/std/iter/struct.Peekable.html#method.next_if_map_mut)
* [x86 `avx512fp16` intrinsics](https://github.com/rust-lang/rust/issues/127213)
  (excluding those that depend directly on the unstable `f16` type)
* [AArch64 NEON fp16 intrinsics](https://github.com/rust-lang/rust/issues/136306)
  (excluding those that depend directly on the unstable `f16` type)
* [`f32::consts::EULER_GAMMA`](https://doc.rust-lang.org/stable/std/f32/consts/constant.EULER_GAMMA.html)
* [`f64::consts::EULER_GAMMA`](https://doc.rust-lang.org/stable/std/f64/consts/constant.EULER_GAMMA.html)
* [`f32::consts::GOLDEN_RATIO`](https://doc.rust-lang.org/stable/std/f32/consts/constant.GOLDEN_RATIO.html)
* [`f64::consts::GOLDEN_RATIO`](https://doc.rust-lang.org/stable/std/f64/consts/constant.GOLDEN_RATIO.html)

These previously stable APIs are now stable in const contexts:

* [`f32::mul_add`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.mul_add)
* [`f64::mul_add`](https://doc.rust-lang.org/stable/std/primitive.f64.html#method.mul_add)

[§](#cargo-4)Cargo
------------------

* Stabilize the config include key. The top-level include config key allows loading additional config files, enabling better organization, sharing, and management of Cargo configurations across projects and environments. [docs](https://doc.rust-lang.org/nightly/cargo/reference/config.html#including-extra-configuration-files) [#16284](https://github.com/rust-lang/cargo/pull/16284)
* Stabilize the pubtime field in registry index. This records when a crate version was published and enables time-based dependency resolution in the future. Note that crates.io will gradually backfill existing packages when a new version is published. Not all crates have pubtime yet. [#16369](https://github.com/rust-lang/cargo/pull/16369) [#16372](https://github.com/rust-lang/cargo/pull/16372)
* Cargo now parses [TOML v1.1](https://toml.io/en/v1.1.0) for manifests and configuration files. Note that using these features in Cargo.toml will raise your development MSRV, but the published manifest remains compatible with older parsers. [#16415](https://github.com/rust-lang/cargo/pull/16415)
* [Make `CARGO_BIN_EXE_<crate>` available at runtime](https://github.com/rust-lang/cargo/pull/16421/)

[§](#compatibility-notes-6)Compatibility Notes
----------------------------------------------

* [Forbid freely casting lifetime bounds of `dyn`-types](https://github.com/rust-lang/rust/pull/136776)
* [Make closure capturing have consistent and correct behaviour around patterns](https://github.com/rust-lang/rust/pull/138961)
  Some finer details of how precise closure captures get affected by pattern matching have been changed. In some cases, this can cause a non-move closure that was previously capturing an entire variable by move, to now capture only part of that variable by move, and other parts by borrow. This can cause the borrow checker to complain where it previously didn’t, or cause `Drop` to run at a different point in time.
* [Standard library macros are now imported via prelude, not via injected `#[macro_use]`](https://github.com/rust-lang/rust/pull/139493)
  This will raise an error if macros of the same name are glob imported.
  For example if a crate defines their own `matches` macro and then glob imports that,
  it’s now ambiguous whether the custom or standard library `matches` is meant and
  an explicit import of the name is required to resolve the ambiguity.
  One exception is `core::panic` and `std::panic`, if their import is ambiguous
  a new warning ([`ambiguous_panic_imports`](https://github.com/rust-lang/rust/issues/147319)) is raised.
  This may raise a new warning ([`ambiguous_panic_imports`](https://github.com/rust-lang/rust/issues/147319)) on `#![no_std]` code glob importing the std crate.
  Both `core::panic!` and `std::panic!` are then in scope and which is used is ambiguous.
* [Don’t strip shebang in expression-context `include!(…)`s](https://github.com/rust-lang/rust/pull/146377)
  This can cause previously working includes to no longer compile if they included files which started with a shebang.
* [Ambiguous glob reexports are now also visible cross-crate](https://github.com/rust-lang/rust/pull/147984)
  This unifies behavior between local and cross-crate errors on these exports, which may introduce new ambiguity errors.
* [Don’t normalize where-clauses before checking well-formedness](https://github.com/rust-lang/rust/pull/148477)
* [Introduce a future compatibility warning on codegen attributes on body-free trait methods](https://github.com/rust-lang/rust/pull/148756)
  These attributes currently have no effect in this position.
* [On Windows `std::time::SystemTime::checked_sub_duration` will return `None` for times before the Windows epoch (1/1/1601)](https://github.com/rust-lang/rust/pull/148825)
* [Lifetime identifiers such as `'a` are now NFC normalized](https://github.com/rust-lang/rust/pull/149192).
* [Overhaul filename handling for cross-compiler consistency](https://github.com/rust-lang/rust/pull/149709)
  Any paths emitted by compiler now always respect the relative-ness of the paths and `--remap-path-prefix` given originally.
  One side-effect of this change is that paths emitted for local crates in Cargo (path dependencies and workspace members) are no longer absolute but relative when emitted as part of a diagnostic in a downstream crate.

[§](#internal-changes-3)Internal Changes
----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Switch to `annotate-snippets` for error emission](https://github.com/rust-lang/rust/pull/150032)
  This should preserve mostly the same outputs in rustc error messages.

[§](#version-1931-2026-02-12)Version 1.93.1 (2026-02-12)
========================================================

* [Don’t try to recover keyword as non-keyword identifier](https://github.com/rust-lang/rust/pull/150590), fixing an ICE that especially [affected rustfmt](https://github.com/rust-lang/rustfmt/issues/6739).
* [Fix `clippy::panicking_unwrap` false-positive on field access with implicit deref](https://github.com/rust-lang/rust-clippy/pull/16196).
* [Revert “Update wasm-related dependencies in CI”](https://github.com/rust-lang/rust/pull/152259), fixing file descriptor leaks on the `wasm32-wasip2` target.

[§](#version-1930-2026-01-22)Version 1.93.0 (2026-01-22)
========================================================

[§](#language-7)Language
------------------------

* [Stabilize several s390x `vector`-related target features and the `is_s390x_feature_detected!` macro](https://github.com/rust-lang/rust/pull/145656)
* [Stabilize declaration of C-style variadic functions for the `system` ABI](https://github.com/rust-lang/rust/pull/145954)
* [Emit error when using some keyword as a `cfg` predicate](https://github.com/rust-lang/rust/pull/146978)
* [Stabilize `asm_cfg`](https://github.com/rust-lang/rust/pull/147736)
* [During const-evaluation, support copying pointers byte-by-byte](https://github.com/rust-lang/rust/pull/148259)
* [LUB coercions now correctly handle function item types, and functions with differing safeties](https://github.com/rust-lang/rust/pull/148602)
* [Allow `const` items that contain mutable references to `static` (which is *very* unsafe, but not *always* UB)](https://github.com/rust-lang/rust/pull/148746)
* [Add warn-by-default `const_item_interior_mutations` lint to warn against calls which mutate interior mutable `const` items](https://github.com/rust-lang/rust/pull/148407)
* [Add warn-by-default `function_casts_as_integer` lint](https://github.com/rust-lang/rust/pull/141470)

[§](#compiler-4)Compiler
------------------------

* [Stabilize `-Cjump-tables=bool`](https://github.com/rust-lang/rust/pull/145974). The flag was previously called `-Zno-jump-tables`.

[§](#platform-support-6)Platform Support
----------------------------------------

* [Promote `riscv64a23-unknown-linux-gnu` to Tier 2 (without host tools)](https://github.com/rust-lang/rust/pull/148435)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-6)Libraries
--------------------------

* [Stop internally using `specialization` on the `Copy` trait as it is unsound in the presence of lifetime dependent `Copy` implementations. This may result in some performance regressions as some standard library APIs may now call `Clone::clone` instead of performing bitwise copies](https://github.com/rust-lang/rust/pull/135634)
* [Allow the global allocator to use thread-local storage and `std::thread::current()`](https://github.com/rust-lang/rust/pull/144465)
* [Make `BTree::append` not update existing keys when appending an entry which already exists](https://github.com/rust-lang/rust/pull/145628)
* [Don’t require `T: RefUnwindSafe` for `vec::IntoIter<T>: UnwindSafe`](https://github.com/rust-lang/rust/pull/145665)

[§](#stabilized-apis-7)Stabilized APIs
--------------------------------------

* [`<[MaybeUninit<T>]>::assume_init_drop`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.assume_init_drop)
* [`<[MaybeUninit<T>]>::assume_init_ref`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.assume_init_ref)
* [`<[MaybeUninit<T>]>::assume_init_mut`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.assume_init_mut)
* [`<[MaybeUninit<T>]>::write_copy_of_slice`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.write_copy_of_slice)
* [`<[MaybeUninit<T>]>::write_clone_of_slice`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.write_clone_of_slice)
* [`String::into_raw_parts`](https://doc.rust-lang.org/stable/std/string/struct.String.html#method.into_raw_parts)
* [`Vec::into_raw_parts`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.into_raw_parts)
* [`<iN>::unchecked_neg`](https://doc.rust-lang.org/stable/std/primitive.isize.html#method.unchecked_neg)
* [`<iN>::unchecked_shl`](https://doc.rust-lang.org/stable/std/primitive.isize.html#method.unchecked_shl)
* [`<iN>::unchecked_shr`](https://doc.rust-lang.org/stable/std/primitive.isize.html#method.unchecked_shr)
* [`<uN>::unchecked_shl`](https://doc.rust-lang.org/stable/std/primitive.usize.html#method.unchecked_shl)
* [`<uN>::unchecked_shr`](https://doc.rust-lang.org/stable/std/primitive.usize.html#method.unchecked_shr)
* [`<[T]>::as_array`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.as_array)
* [`<[T]>::as_mut_array`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.as_mut_array)
* [`<*const [T]>::as_array`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.as_array)
* [`<*mut [T]>::as_mut_array`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.as_mut_array)
* [`VecDeque::pop_front_if`](https://doc.rust-lang.org/stable/std/collections/struct.VecDeque.html#method.pop_front_if)
* [`VecDeque::pop_back_if`](https://doc.rust-lang.org/stable/std/collections/struct.VecDeque.html#method.pop_back_if)
* [`Duration::from_nanos_u128`](https://doc.rust-lang.org/stable/std/time/struct.Duration.html#method.from_nanos_u128)
* [`char::MAX_LEN_UTF8`](https://doc.rust-lang.org/stable/std/primitive.char.html#associatedconstant.MAX_LEN_UTF8)
* [`char::MAX_LEN_UTF16`](https://doc.rust-lang.org/stable/std/primitive.char.html#associatedconstant.MAX_LEN_UTF16)
* [`std::fmt::from_fn`](https://doc.rust-lang.org/stable/std/fmt/fn.from_fn.html)
* [`std::fmt::FromFn`](https://doc.rust-lang.org/stable/std/fmt/struct.FromFn.html)

[§](#cargo-5)Cargo
------------------

* [Enable CARGO\_CFG\_DEBUG\_ASSERTIONS in build scripts based on profile](https://github.com/rust-lang/cargo/pull/16160/)
* [In `cargo tree`, support long forms for `--format` variables](https://github.com/rust-lang/cargo/pull/16204/)
* [Add `--workspace` to `cargo clean`](https://github.com/rust-lang/cargo/pull/16263/)

[§](#rustdoc-5)Rustdoc
----------------------

* [Remove `#![doc(document_private_items)]`](https://github.com/rust-lang/rust/pull/146495)
* [Include attribute and derive macros in search filters for “macros”](https://github.com/rust-lang/rust/pull/148176)
* [Include extern crates in search filters for `import`](https://github.com/rust-lang/rust/pull/148301)
* [Validate usage of crate-level doc attributes](https://github.com/rust-lang/rust/pull/149197). This means if any of `html_favicon_url`, `html_logo_url`, `html_playground_url`, `issue_tracker_base_url`, or `html_no_source` either has a missing value, an unexpected value, or a value of the wrong type, rustdoc will emit the deny-by-default lint `rustdoc::invalid_doc_attributes`.

[§](#compatibility-notes-7)Compatibility Notes
----------------------------------------------

* [Introduce `pin_v2` into the builtin attributes namespace](https://github.com/rust-lang/rust/pull/139751)
* [Update bundled musl to 1.2.5](https://github.com/rust-lang/rust/pull/142682)
* [On Emscripten, the unwinding ABI used when compiling with `panic=unwind` was changed from the JS exception handling ABI to the wasm exception handling ABI.](https://github.com/rust-lang/rust/pull/147224) If linking C/C++ object files with Rust objects, `-fwasm-exceptions` must be passed to the linker now. On nightly Rust, it is possible to get the old behavior with `-Zwasm-emscripten-eh=false -Zbuild-std`, but it will be removed in a future release.
* The `#[test]` attribute, used to define tests, was previously ignored in various places where it had no meaning (e.g on trait methods or types). Putting the `#[test]` attribute in these places is no longer ignored, and will now result in an error; this may also result in errors when generating rustdoc. [Error when `test` attribute is applied to structs](https://github.com/rust-lang/rust/pull/147841)
* Cargo now sets the `CARGO_CFG_DEBUG_ASSERTIONS` environment variable in more situations. This will cause crates depending on `static-init` versions 1.0.1 to 1.0.3 to fail compilation with “failed to resolve: use of unresolved module or unlinked crate `parking_lot`”. See [the linked issue](https://github.com/rust-lang/rust/issues/150646#issuecomment-3718964342) for details.
* [User written types in the `offset_of!` macro are now checked to be well formed.](https://github.com/rust-lang/rust/issues/150465/)
* `cargo publish` no longer emits `.crate` files as a final artifact for user access when the `build.build-dir` config is unset
* [Upgrade the `deref_nullptr` lint from warn-by-default to deny-by-default](https://github.com/rust-lang/rust/pull/148122)
* [Add future-incompatibility warning for `...` function parameters without a pattern outside of `extern` blocks](https://github.com/rust-lang/rust/pull/143619)
* [Introduce future-compatibility warning for `repr(C)` enums whose discriminant values do not fit into a `c_int` or `c_uint`](https://github.com/rust-lang/rust/pull/147017)
* [Introduce future-compatibility warning against ignoring `repr(C)` types as part of `repr(transparent)`](https://github.com/rust-lang/rust/pull/147185)

[§](#version-1920-2025-12-11)Version 1.92.0 (2025-12-11)
========================================================

[§](#language-8)Language
------------------------

* [Document `MaybeUninit` representation and validity](https://github.com/rust-lang/rust/pull/140463)
* [Allow `&raw [mut | const]` for union field in safe code](https://github.com/rust-lang/rust/pull/141469)
* [Prefer item bounds of associated types over where-bounds for auto-traits and `Sized`](https://github.com/rust-lang/rust/pull/144064)
* [Do not materialize `X` in `[X; 0]` when `X` is unsizing a const](https://github.com/rust-lang/rust/pull/145277)
* [Support combining `#[track_caller]` and `#[no_mangle]` (requires every declaration specifying `#[track_caller]` as well)](https://github.com/rust-lang/rust/pull/145724)
* [Make never type lints `never_type_fallback_flowing_into_unsafe` and `dependency_on_unit_never_type_fallback` deny-by-default](https://github.com/rust-lang/rust/pull/146167)
* [Allow specifying multiple bounds for same associated item, except in trait objects](https://github.com/rust-lang/rust/pull/146593)
* [Slightly strengthen higher-ranked region handling in coherence](https://github.com/rust-lang/rust/pull/146725)
* [The `unused_must_use` lint no longer warns on `Result<(), Uninhabited>` (for instance, `Result<(), !>`), or `ControlFlow<Uninhabited, ()>`](https://github.com/rust-lang/rust/pull/147382). This avoids having to check for an error that can never happen.

[§](#compiler-5)Compiler
------------------------

* [Make `mips64el-unknown-linux-muslabi64` link dynamically](https://github.com/rust-lang/rust/pull/146858)
* [Remove current code for embedding command-line args in PDB](https://github.com/rust-lang/rust/pull/147022)
  Command-line information is typically not needed by debugging tools, and the removed code
  was causing problems for incremental builds even on targets that don’t use PDB debuginfo.

[§](#libraries-7)Libraries
--------------------------

* [Specialize `Iterator::eq{_by}` for `TrustedLen` iterators](https://github.com/rust-lang/rust/pull/137122)
* [Simplify `Extend` for tuples](https://github.com/rust-lang/rust/pull/138799)
* [Added details to `Debug` for `EncodeWide`](https://github.com/rust-lang/rust/pull/140153).
* [`iter::Repeat::last`](https://github.com/rust-lang/rust/pull/147258) and [`count`](https://github.com/rust-lang/rust/pull/146410) will now panic, rather than looping infinitely.

[§](#stabilized-apis-8)Stabilized APIs
--------------------------------------

* [`NonZero<u{N}>::div_ceil`](https://doc.rust-lang.org/stable/std/num/struct.NonZero.html#method.div_ceil)
* [`Location::file_as_c_str`](https://doc.rust-lang.org/stable/std/panic/struct.Location.html#method.file_as_c_str)
* [`RwLockWriteGuard::downgrade`](https://doc.rust-lang.org/stable/std/sync/struct.RwLockWriteGuard.html#method.downgrade)
* [`Box::new_zeroed`](https://doc.rust-lang.org/stable/std/boxed/struct.Box.html#method.new_zeroed)
* [`Box::new_zeroed_slice`](https://doc.rust-lang.org/stable/std/boxed/struct.Box.html#method.new_zeroed_slice)
* [`Rc::new_zeroed`](https://doc.rust-lang.org/stable/std/rc/struct.Rc.html#method.new_zeroed)
* [`Rc::new_zeroed_slice`](https://doc.rust-lang.org/stable/std/rc/struct.Rc.html#method.new_zeroed_slice)
* [`Arc::new_zeroed`](https://doc.rust-lang.org/stable/std/sync/struct.Arc.html#method.new_zeroed)
* [`Arc::new_zeroed_slice`](https://doc.rust-lang.org/stable/std/sync/struct.Arc.html#method.new_zeroed_slice)
* [`btree_map::Entry::insert_entry`](https://doc.rust-lang.org/stable/std/collections/btree_map/enum.Entry.html#method.insert_entry)
* [`btree_map::VacantEntry::insert_entry`](https://doc.rust-lang.org/stable/std/collections/btree_map/struct.VacantEntry.html#method.insert_entry)
* [`impl Extend<proc_macro::Group> for proc_macro::TokenStream`](https://doc.rust-lang.org/stable/proc_macro/struct.TokenStream.html#impl-Extend%3CGroup%3E-for-TokenStream)
* [`impl Extend<proc_macro::Literal> for proc_macro::TokenStream`](https://doc.rust-lang.org/stable/proc_macro/struct.TokenStream.html#impl-Extend%3CLiteral%3E-for-TokenStream)
* [`impl Extend<proc_macro::Punct> for proc_macro::TokenStream`](https://doc.rust-lang.org/stable/proc_macro/struct.TokenStream.html#impl-Extend%3CPunct%3E-for-TokenStream)
* [`impl Extend<proc_macro::Ident> for proc_macro::TokenStream`](https://doc.rust-lang.org/stable/proc_macro/struct.TokenStream.html#impl-Extend%3CIdent%3E-for-TokenStream)

These previously stable APIs are now stable in const contexts:

* [`<[_]>::rotate_left`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.rotate_left)
* [`<[_]>::rotate_right`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.rotate_right)

[§](#cargo-6)Cargo
------------------

* [Added a new chapter](https://github.com/rust-lang/cargo/issues/16119) to the Cargo book, [“Optimizing Build Performance”](https://doc.rust-lang.org/stable/cargo/guide/build-performance.html).

[§](#rustdoc-6)Rustdoc
----------------------

* [If a trait item appears in rustdoc search, hide the corresponding impl items](https://github.com/rust-lang/rust/pull/145898). Previously a search for “last” would show both `Iterator::last` as well as impl methods like `std::vec::IntoIter::last`. Now these impl methods will be hidden, freeing up space for inherent methods like `BTreeSet::last`.
* [Relax rules for identifiers in search](https://github.com/rust-lang/rust/pull/147860). Previously you could only search for identifiers that were valid in rust code, now searches only need to be valid as part of an identifier. For example, you can now perform a search that starts with a digit.

[§](#compatibility-notes-8)Compatibility Notes
----------------------------------------------

* [Fix backtraces with `-C panic=abort` on Linux by generating unwind tables by default](https://github.com/rust-lang/rust/pull/143613). Build with `-C force-unwind-tables=no` to keep omitting unwind tables.

* As part of the larger effort refactoring compiler built-in attributes and their diagnostics, [the future-compatibility lint `invalid_macro_export_arguments` is upgraded to deny-by-default and will be reported in dependencies too.](https://github.com/rust-lang/rust/pull/143857)
* [Update the minimum external LLVM to 20](https://github.com/rust-lang/rust/pull/145071)
* [Prevent downstream `impl DerefMut for Pin<LocalType>`](https://github.com/rust-lang/rust/pull/145608)
* [Don’t apply temporary lifetime extension rules to the arguments of non-extended `pin!` and formatting macros](https://github.com/rust-lang/rust/pull/145838)

[§](#version-1911-2025-11-10)Version 1.91.1 (2025-11-10)
========================================================

* [Enable file locking support in illumos](https://github.com/rust-lang/rust/pull/148322). This fixes Cargo not locking the build directory on illumos.
* [Fix `wasm_import_module` attribute cross-crate](https://github.com/rust-lang/rust/pull/148363). This fixes linker errors on WASM targets.

[§](#version-1910-2025-10-30)Version 1.91.0 (2025-10-30)
========================================================

[§](#language-9)Language
------------------------

* [Lower pattern bindings in the order they’re written and base drop order on primary bindings’ order](https://github.com/rust-lang/rust/pull/143764)
* [Stabilize declaration of C-style variadic functions for `sysv64`, `win64`, `efiapi`, and `aapcs` ABIs](https://github.com/rust-lang/rust/pull/144066).
  This brings these ABIs in line with the C ABI: variadic functions can be declared in extern blocks but not defined.
* [Add `dangling_pointers_from_locals` lint to warn against dangling pointers from local variables](https://github.com/rust-lang/rust/pull/144322)
* [Upgrade `semicolon_in_expressions_from_macros` from warn to deny](https://github.com/rust-lang/rust/pull/144369)
* [Stabilize LoongArch32 inline assembly](https://github.com/rust-lang/rust/pull/144402)
* [Add warn-by-default `integer_to_ptr_transmutes` lint against integer-to-pointer transmutes](https://github.com/rust-lang/rust/pull/144531)
* [Stabilize `sse4a` and `tbm` target features](https://github.com/rust-lang/rust/pull/144542)
* [Add `target_env = "macabi"` and `target_env = "sim"` cfgs](https://github.com/rust-lang/rust/pull/139451) as replacements for the `target_abi` cfgs with the same values.

[§](#compiler-6)Compiler
------------------------

* [Don’t warn on never-to-any `as` casts as unreachable](https://github.com/rust-lang/rust/pull/144804)

[§](#platform-support-7)Platform Support
----------------------------------------

* [Promote `aarch64-pc-windows-gnullvm` and `x86_64-pc-windows-gnullvm` to Tier 2 with host tools.](https://github.com/rust-lang/rust/pull/143031)
  Note: llvm-tools and MSI installers are missing but will be added in future releases.
* [Promote `aarch64-pc-windows-msvc` to Tier 1](https://github.com/rust-lang/rust/pull/145682)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-8)Libraries
--------------------------

* [Print thread ID in panic message](https://github.com/rust-lang/rust/pull/115746)
* [Fix overly restrictive lifetime in `core::panic::Location::file` return type](https://github.com/rust-lang/rust/pull/132087)
* [Guarantee parameter order for `_by()` variants of `min` / `max`/ `minmax` in `std::cmp`](https://github.com/rust-lang/rust/pull/139357)
* [Document assumptions about `Clone` and `Eq` traits](https://github.com/rust-lang/rust/pull/144330/)
* [`std::thread`: Return error if setting thread stack size fails](https://github.com/rust-lang/rust/pull/144210)
  This used to panic within the standard library.

[§](#stabilized-apis-9)Stabilized APIs
--------------------------------------

* [`Path::file_prefix`](https://doc.rust-lang.org/stable/std/path/struct.Path.html#method.file_prefix)
* [`AtomicPtr::fetch_ptr_add`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicPtr.html#method.fetch_ptr_add)
* [`AtomicPtr::fetch_ptr_sub`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicPtr.html#method.fetch_ptr_sub)
* [`AtomicPtr::fetch_byte_add`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicPtr.html#method.fetch_byte_add)
* [`AtomicPtr::fetch_byte_sub`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicPtr.html#method.fetch_byte_sub)
* [`AtomicPtr::fetch_or`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicPtr.html#method.fetch_or)
* [`AtomicPtr::fetch_and`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicPtr.html#method.fetch_and)
* [`AtomicPtr::fetch_xor`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicPtr.html#method.fetch_xor)
* [`{integer}::strict_add`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.strict_add)
* [`{integer}::strict_sub`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.strict_sub)
* [`{integer}::strict_mul`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.strict_mul)
* [`{integer}::strict_div`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.strict_div)
* [`{integer}::strict_div_euclid`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.strict_div_euclid)
* [`{integer}::strict_rem`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.strict_rem)
* [`{integer}::strict_rem_euclid`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.strict_rem_euclid)
* [`{integer}::strict_neg`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.strict_neg)
* [`{integer}::strict_shl`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.strict_shl)
* [`{integer}::strict_shr`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.strict_shr)
* [`{integer}::strict_pow`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.strict_pow)
* [`i{N}::strict_add_unsigned`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.strict_add_unsigned)
* [`i{N}::strict_sub_unsigned`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.strict_sub_unsigned)
* [`i{N}::strict_abs`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.strict_abs)
* [`u{N}::strict_add_signed`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.strict_add_signed)
* [`u{N}::strict_sub_signed`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.strict_sub_signed)
* [`PanicHookInfo::payload_as_str`](https://doc.rust-lang.org/stable/std/panic/struct.PanicHookInfo.html#method.payload_as_str)
* [`core::iter::chain`](https://doc.rust-lang.org/stable/core/iter/fn.chain.html)
* [`u{N}::checked_signed_diff`](https://doc.rust-lang.org/stable/std/primitive.u16.html#method.checked_signed_diff)
* [`core::array::repeat`](https://doc.rust-lang.org/stable/core/array/fn.repeat.html)
* [`PathBuf::add_extension`](https://doc.rust-lang.org/stable/std/path/struct.PathBuf.html#method.add_extension)
* [`PathBuf::with_added_extension`](https://doc.rust-lang.org/stable/std/path/struct.PathBuf.html#method.with_added_extension)
* [`Duration::from_mins`](https://doc.rust-lang.org/stable/std/time/struct.Duration.html#method.from_mins)
* [`Duration::from_hours`](https://doc.rust-lang.org/stable/std/time/struct.Duration.html#method.from_hours)
* [`impl PartialEq<str> for PathBuf`](https://doc.rust-lang.org/stable/std/path/struct.PathBuf.html#impl-PartialEq%3Cstr%3E-for-PathBuf)
* [`impl PartialEq<String> for PathBuf`](https://doc.rust-lang.org/stable/std/path/struct.PathBuf.html#impl-PartialEq%3CString%3E-for-PathBuf)
* [`impl PartialEq<str> for Path`](https://doc.rust-lang.org/stable/std/path/struct.Path.html#impl-PartialEq%3Cstr%3E-for-Path)
* [`impl PartialEq<String> for Path`](https://doc.rust-lang.org/stable/std/path/struct.Path.html#impl-PartialEq%3CString%3E-for-Path)
* [`impl PartialEq<PathBuf> for String`](https://doc.rust-lang.org/stable/std/string/struct.String.html#impl-PartialEq%3CPathBuf%3E-for-String)
* [`impl PartialEq<Path> for String`](https://doc.rust-lang.org/stable/std/string/struct.String.html#impl-PartialEq%3CPath%3E-for-String)
* [`impl PartialEq<PathBuf> for str`](https://doc.rust-lang.org/stable/std/primitive.str.html#impl-PartialEq%3CPathBuf%3E-for-str)
* [`impl PartialEq<Path> for str`](https://doc.rust-lang.org/stable/std/primitive.str.html#impl-PartialEq%3CPath%3E-for-str)
* [`Ipv4Addr::from_octets`](https://doc.rust-lang.org/stable/std/net/struct.Ipv4Addr.html#method.from_octets)
* [`Ipv6Addr::from_octets`](https://doc.rust-lang.org/stable/std/net/struct.Ipv6Addr.html#method.from_octets)
* [`Ipv6Addr::from_segments`](https://doc.rust-lang.org/stable/std/net/struct.Ipv6Addr.html#method.from_segments)
* [`impl<T> Default for Pin<Box<T>> where Box<T>: Default, T: ?Sized`](https://doc.rust-lang.org/stable/std/default/trait.Default.html#impl-Default-for-Pin%3CBox%3CT%3E%3E)
* [`impl<T> Default for Pin<Rc<T>> where Rc<T>: Default, T: ?Sized`](https://doc.rust-lang.org/stable/std/default/trait.Default.html#impl-Default-for-Pin%3CRc%3CT%3E%3E)
* [`impl<T> Default for Pin<Arc<T>> where Arc<T>: Default, T: ?Sized`](https://doc.rust-lang.org/stable/std/default/trait.Default.html#impl-Default-for-Pin%3CArc%3CT%3E%3E)
* [`Cell::as_array_of_cells`](https://doc.rust-lang.org/stable/std/cell/struct.Cell.html#method.as_array_of_cells)
* [`u{N}::carrying_add`](https://doc.rust-lang.org/stable/std/primitive.u64.html#method.carrying_add)
* [`u{N}::borrowing_sub`](https://doc.rust-lang.org/stable/std/primitive.u64.html#method.borrowing_sub)
* [`u{N}::carrying_mul`](https://doc.rust-lang.org/stable/std/primitive.u64.html#method.carrying_mul)
* [`u{N}::carrying_mul_add`](https://doc.rust-lang.org/stable/std/primitive.u64.html#method.carrying_mul_add)
* [`BTreeMap::extract_if`](https://doc.rust-lang.org/stable/std/collections/struct.BTreeMap.html#method.extract_if)
* [`BTreeSet::extract_if`](https://doc.rust-lang.org/stable/std/collections/struct.BTreeSet.html#method.extract_if)
* [`impl Debug for windows::ffi::EncodeWide<'_>`](https://doc.rust-lang.org/stable/std/os/windows/ffi/struct.EncodeWide.html#impl-Debug-for-EncodeWide%3C'_%3E)
* [`str::ceil_char_boundary`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.ceil_char_boundary)
* [`str::floor_char_boundary`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.floor_char_boundary)
* [`impl Sum for Saturating<u{N}>`](https://doc.rust-lang.org/stable/std/num/struct.Saturating.html#impl-Sum-for-Saturating%3Cu32%3E)
* [`impl Sum<&Self> for Saturating<u{N}>`](https://doc.rust-lang.org/stable/std/num/struct.Saturating.html#impl-Sum%3C%26Saturating%3Cu32%3E%3E-for-Saturating%3Cu32%3E)
* [`impl Product for Saturating<u{N}>`](https://doc.rust-lang.org/stable/std/num/struct.Saturating.html#impl-Product-for-Saturating%3Cu32%3E)
* [`impl Product<&Self> for Saturating<u{N}>`](https://doc.rust-lang.org/stable/std/num/struct.Saturating.html#impl-Product%3C%26Saturating%3Cu32%3E%3E-for-Saturating%3Cu32%3E)

These previously stable APIs are now stable in const contexts:

* [`<[T; N]>::each_ref`](https://doc.rust-lang.org/stable/std/primitive.array.html#method.each_ref)
* [`<[T; N]>::each_mut`](https://doc.rust-lang.org/stable/std/primitive.array.html#method.each_mut)
* [`OsString::new`](https://doc.rust-lang.org/stable/std/ffi/struct.OsString.html#method.new)
* [`PathBuf::new`](https://doc.rust-lang.org/stable/std/path/struct.PathBuf.html#method.new)
* [`TypeId::of`](https://doc.rust-lang.org/stable/std/any/struct.TypeId.html#method.of)
* [`ptr::with_exposed_provenance`](https://doc.rust-lang.org/stable/std/ptr/fn.with_exposed_provenance.html)
* [`ptr::with_exposed_provenance_mut`](https://doc.rust-lang.org/stable/std/ptr/fn.with_exposed_provenance_mut.html)

[§](#cargo-7)Cargo
------------------

* 🎉 Stabilize `build.build-dir`.
  This config sets the directory where intermediate build artifacts are stored.
  These artifacts are produced by Cargo and rustc during the build process.
  End users usually won’t need to interact with them, and the layout inside
  `build-dir` is an implementation detail that may change without notice.
  ([config doc](https://doc.rust-lang.org/stable/cargo/reference/config.html#buildbuild-dir))
  ([build cache doc](https://doc.rust-lang.org/stable/cargo/reference/build-cache.html))
  [#15833](https://github.com/rust-lang/cargo/pull/15833)
  [#15840](https://github.com/rust-lang/cargo/pull/15840)
* The `--target` flag and the `build.target` configuration can now take literal
  `"host-tuple"` string, which will internally be substituted by the host
  machine’s target triple.
  [#15838](https://github.com/rust-lang/cargo/pull/15838)
  [#16003](https://github.com/rust-lang/cargo/pull/16003)
  [#16032](https://github.com/rust-lang/cargo/pull/16032)

[§](#rustdoc-7)Rustdoc
----------------------

* [In search results, rank doc aliases lower than non-alias items with the same name](https://github.com/rust-lang/rust/pull/145100)
* [Raw pointers now work in type-based search like references](https://github.com/rust-lang/rust/pull/145731). This means you can now search for things like `*const u8 ->`, and additionally functions that take or return raw pointers will now display their signature properly in search results.

[§](#compatibility-notes-9)Compatibility Notes
----------------------------------------------

* [Always require coroutine captures to be drop-live](https://github.com/rust-lang/rust/pull/144156)
* [Apple: Always pass SDK root when linking with `cc`, and pass it via `SDKROOT` env var](https://github.com/rust-lang/rust/pull/131477). This should fix linking issues with `rustc` running inside Xcode. Libraries in `/usr/local/lib` may no longer be linked automatically, if you develop or use a crate that relies on this, you should explicitly set `cargo::rustc-link-search=/usr/local/lib` in a `build.rs` script.
* [Relaxed bounds in associated type bound position like in `TraitRef<AssocTy: ?Sized>` are now correctly forbidden](https://github.com/rust-lang/rust/pull/135331)
* [Add unstable `#[sanitize(xyz = "on|off")]` built-in attribute that shadows procedural macros with the same name](https://github.com/rust-lang/rust/pull/142681)
* [Fix the drop checker being more permissive for bindings declared with let-else](https://github.com/rust-lang/rust/pull/143028)
* [Be more strict when parsing attributes, erroring on many invalid attributes](https://github.com/rust-lang/rust/pull/144689)
  + [Error on invalid `#[should_panic]` attributes](https://github.com/rust-lang/rust/pull/143808)
  + [Error on invalid `#[link]` attributes](https://github.com/rust-lang/rust/pull/143193)
* [Mark all deprecation lints in name resolution as deny-by-default and also report in dependencies](https://github.com/rust-lang/rust/pull/143929)
* The lint `semicolon_in_expressions_from_macros`, for `macro_rules!` macros in expression position that expand to end in a semicolon (`;`), is now deny-by-default. It was already warn-by-default, and a future compatibility warning (FCW) that warned even in dependencies. This lint will become a hard error in the future.
* [Trait impl modifiers (e.g., `unsafe`, `!`, `default`) in inherent impls are no longer syntactically valid](https://github.com/rust-lang/rust/pull/144386)
* [Start reporting future breakage for `ill_formed_attribute_input` in dependencies](https://github.com/rust-lang/rust/pull/144544)
* [Restrict the scope of temporaries created by the macros `pin!`, `format_args!`, `write!`, and `writeln!` in `if let` scrutinees in Rust Edition 2024.](https://github.com/rust-lang/rust/pull/145342) This applies [Rust Edition 2024’s `if let` temporary scope rules](https://doc.rust-lang.org/edition-guide/rust-2024/temporary-if-let-scope.html) to these temporaries, which previously could live past the `if` expression regardless of Edition.
* [Invalid numeric literal suffixes in tuple indexing, tuple struct indexing, and struct field name positions are now correctly rejected](https://github.com/rust-lang/rust/pull/145463)
* [Closures marked with the keyword `static` are now syntactically invalid](https://github.com/rust-lang/rust/pull/145604)
* [Shebangs inside `--cfg` and `--check-cfg` arguments are no longer allowed](https://github.com/rust-lang/rust/pull/146211)
* [Add future incompatibility lint for temporary lifetime shortening in Rust 1.92](https://github.com/rust-lang/rust/pull/147056)

Cargo compatibility notes:

* `cargo publish` no longer keeps `.crate` tarballs as final build artifacts
  when `build.build-dir` is set. These tarballs were previously included due to
  an oversight and are now treated as intermediate artifacts.
  To get `.crate` tarballs as final artifacts, use `cargo package`.
  In a future version, this change will apply regardless of `build.build-dir`.
  [#15910](https://github.com/rust-lang/cargo/pull/15910)
* Adjust Cargo messages to match rustc diagnostic style.
  This changes some of the terminal colors used by Cargo messages.
  [#15928](https://github.com/rust-lang/cargo/pull/15928)
* Tools and projects relying on the
  [internal details of Cargo’s `build-dir`](https://doc.rust-lang.org/cargo/reference/build-cache.html)
  may not work for users changing their `build-dir` layout.
  For those doing so, we’d recommend proactively testing these cases
  particularly as we are considering changing the default location of the `build-dir` in the future
  ([cargo#16147](https://github.com/rust-lang/cargo/issues/16147)).
  If you can’t migrate off of Cargo’s internal details,
  we’d like to learn more about your use case as we prepare to change the layout of the `build-dir`
  ([cargo#15010](https://github.com/rust-lang/cargo/issues/15010)).

[§](#internal-changes-4)Internal Changes
----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Update to LLVM 21](https://github.com/rust-lang/rust/pull/143684)

[§](#version-1900-2025-09-18)Version 1.90.0 (2025-09-18)
========================================================

[§](#language-10)Language
-------------------------

* [Split up the `unknown_or_malformed_diagnostic_attributes` lint](https://github.com/rust-lang/rust/pull/140717). This lint has been split up into four finer-grained lints, with `unknown_or_malformed_diagnostic_attributes` now being the lint group that contains these lints:
  1. `unknown_diagnostic_attributes`: unknown to the current compiler
  2. `misplaced_diagnostic_attributes`: placed on the wrong item
  3. `malformed_diagnostic_attributes`: malformed attribute syntax or options
  4. `malformed_diagnostic_format_literals`: malformed format string literal
* [Allow constants whose final value has references to mutable/external memory, but reject such constants as patterns](https://github.com/rust-lang/rust/pull/140942)
* [Allow volatile access to non-Rust memory, including address 0](https://github.com/rust-lang/rust/pull/141260)

[§](#compiler-7)Compiler
------------------------

* [Use `lld` by default on `x86_64-unknown-linux-gnu`](https://github.com/rust-lang/rust/pull/140525).
* [Tier 3 `musl` targets now link dynamically by default](https://github.com/rust-lang/rust/pull/144410). Affected targets:
  + `mips64-unknown-linux-muslabi64`
  + `powerpc64-unknown-linux-musl`
  + `powerpc-unknown-linux-musl`
  + `powerpc-unknown-linux-muslspe`
  + `riscv32gc-unknown-linux-musl`
  + `s390x-unknown-linux-musl`
  + `thumbv7neon-unknown-linux-musleabihf`

[§](#platform-support-8)Platform Support
----------------------------------------

* [Demote `x86_64-apple-darwin` to Tier 2 with host tools](https://github.com/rust-lang/rust/pull/145252)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-9)Libraries
--------------------------

* [Stabilize `u*::{checked,overflowing,saturating,wrapping}_sub_signed`](https://github.com/rust-lang/rust/issues/126043)
* [Allow comparisons between `CStr`, `CString`, and `Cow<CStr>`](https://github.com/rust-lang/rust/pull/137268)
* [Remove some unsized tuple impls since unsized tuples can’t be constructed](https://github.com/rust-lang/rust/pull/138340)
* [Set `MSG_NOSIGNAL` for `UnixStream`](https://github.com/rust-lang/rust/pull/140005)
* [`proc_macro::Ident::new` now supports `$crate`.](https://github.com/rust-lang/rust/pull/141996)
* [Guarantee the pointer returned from `Thread::into_raw` has at least 8 bytes of alignment](https://github.com/rust-lang/rust/pull/143859)

[§](#stabilized-apis-10)Stabilized APIs
---------------------------------------

* [`u{n}::checked_sub_signed`](https://doc.rust-lang.org/stable/std/primitive.usize.html#method.checked_sub_signed)
* [`u{n}::overflowing_sub_signed`](https://doc.rust-lang.org/stable/std/primitive.usize.html#method.overflowing_sub_signed)
* [`u{n}::saturating_sub_signed`](https://doc.rust-lang.org/stable/std/primitive.usize.html#method.saturating_sub_signed)
* [`u{n}::wrapping_sub_signed`](https://doc.rust-lang.org/stable/std/primitive.usize.html#method.wrapping_sub_signed)
* [`impl Copy for IntErrorKind`](https://doc.rust-lang.org/stable/std/num/enum.IntErrorKind.html#impl-Copy-for-IntErrorKind)
* [`impl Hash for IntErrorKind`](https://doc.rust-lang.org/stable/std/num/enum.IntErrorKind.html#impl-Hash-for-IntErrorKind)
* [`impl PartialEq<&CStr> for CStr`](https://doc.rust-lang.org/stable/std/ffi/struct.CStr.html#impl-PartialEq%3C%26CStr%3E-for-CStr)
* [`impl PartialEq<CString> for CStr`](https://doc.rust-lang.org/stable/std/ffi/struct.CStr.html#impl-PartialEq%3CCString%3E-for-CStr)
* [`impl PartialEq<Cow<CStr>> for CStr`](https://doc.rust-lang.org/stable/std/ffi/struct.CStr.html#impl-PartialEq%3CCow%3C'_,+CStr%3E%3E-for-CStr)
* [`impl PartialEq<&CStr> for CString`](https://doc.rust-lang.org/stable/std/ffi/struct.CString.html#impl-PartialEq%3C%26CStr%3E-for-CString)
* [`impl PartialEq<CStr> for CString`](https://doc.rust-lang.org/stable/std/ffi/struct.CString.html#impl-PartialEq%3CCStr%3E-for-CString)
* [`impl PartialEq<Cow<CStr>> for CString`](https://doc.rust-lang.org/stable/std/ffi/struct.CString.html#impl-PartialEq%3CCow%3C'_,+CStr%3E%3E-for-CString)
* [`impl PartialEq<&CStr> for Cow<CStr>`](https://doc.rust-lang.org/stable/std/borrow/enum.Cow.html#impl-PartialEq%3C%26CStr%3E-for-Cow%3C'_,+CStr%3E)
* [`impl PartialEq<CStr> for Cow<CStr>`](https://doc.rust-lang.org/stable/std/borrow/enum.Cow.html#impl-PartialEq%3CCStr%3E-for-Cow%3C'_,+CStr%3E)
* [`impl PartialEq<CString> for Cow<CStr>`](https://doc.rust-lang.org/stable/std/borrow/enum.Cow.html#impl-PartialEq%3CCString%3E-for-Cow%3C'_,+CStr%3E)

These previously stable APIs are now stable in const contexts:

* [`<[T]>::reverse`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.reverse)
* [`f32::floor`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.floor)
* [`f32::ceil`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.ceil)
* [`f32::trunc`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.trunc)
* [`f32::fract`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.fract)
* [`f32::round`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.round)
* [`f32::round_ties_even`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.round_ties_even)
* [`f64::floor`](https://doc.rust-lang.org/stable/std/primitive.f64.html#method.floor)
* [`f64::ceil`](https://doc.rust-lang.org/stable/std/primitive.f64.html#method.ceil)
* [`f64::trunc`](https://doc.rust-lang.org/stable/std/primitive.f64.html#method.trunc)
* [`f64::fract`](https://doc.rust-lang.org/stable/std/primitive.f64.html#method.fract)
* [`f64::round`](https://doc.rust-lang.org/stable/std/primitive.f64.html#method.round)
* [`f64::round_ties_even`](https://doc.rust-lang.org/stable/std/primitive.f64.html#method.round_ties_even)

[§](#cargo-8)Cargo
------------------

* [Add `http.proxy-cainfo` config for proxy certs](https://github.com/rust-lang/cargo/pull/15374/)
* [Use `gix` for `cargo package`](https://github.com/rust-lang/cargo/pull/15534/)
* [feat(publish): Stabilize multi-package publishing](https://github.com/rust-lang/cargo/pull/15636/)

[§](#rustdoc-8)Rustdoc
----------------------

* [Add ways to collapse all impl blocks](https://github.com/rust-lang/rust/pull/141663). Previously the “Summary” button and “-” keyboard shortcut would never collapse `impl` blocks, now they do when shift is held
* [Display unsafe attributes with `unsafe()` wrappers](https://github.com/rust-lang/rust/pull/143662)

[§](#compatibility-notes-10)Compatibility Notes
-----------------------------------------------

* [Use `lld` by default on `x86_64-unknown-linux-gnu`](https://github.com/rust-lang/rust/pull/140525).
  See also <https://blog.rust-lang.org/2025/09/01/rust-lld-on-1.90.0-stable/>.
* [Make `core::iter::Fuse`’s `Default` impl construct `I::default()` internally as promised in the docs instead of always being empty](https://github.com/rust-lang/rust/pull/140985)
* [Set `MSG_NOSIGNAL` for `UnixStream`](https://github.com/rust-lang/rust/pull/140005)
  This may change program behavior but results in the same behavior as other primitives (e.g., stdout, network sockets).
  Programs relying on signals to terminate them should update handling of sockets to handle errors on write by exiting.
* [On Unix `std::env::home_dir` will use the fallback if the `HOME` environment variable is empty](https://github.com/rust-lang/rust/pull/141840)
* We now [reject unsupported `extern "{abi}"`s consistently in all positions](https://github.com/rust-lang/rust/pull/142134). This primarily affects the use of implementing traits on an `extern "{abi}"` function pointer, like `extern "stdcall" fn()`, on a platform that doesn’t support that, like aarch64-unknown-linux-gnu. Direct usage of these unsupported ABI strings by declaring or defining functions was already rejected, so this is only a change for consistency.
* [const-eval: error when initializing a static writes to that static](https://github.com/rust-lang/rust/pull/143084)
* [Check that the `proc_macro_derive` macro has correct arguments when applied to the crate root](https://github.com/rust-lang/rust/pull/143607)

[§](#version-1890-2025-08-07)Version 1.89.0 (2025-08-07)
========================================================

[§](#language-11)Language
-------------------------

* [Stabilize explicitly inferred const arguments (`feature(generic_arg_infer)`)](https://github.com/rust-lang/rust/pull/141610)
* [Add a warn-by-default `mismatched_lifetime_syntaxes` lint.](https://github.com/rust-lang/rust/pull/138677)
  This lint detects when the same lifetime is referred to by different syntax categories between function arguments and return values, which can be confusing to read, especially in unsafe code.
  This lint supersedes the warn-by-default `elided_named_lifetimes` lint.
* [Expand `unpredictable_function_pointer_comparisons` to also lint on function pointer comparisons in external macros](https://github.com/rust-lang/rust/pull/134536)
* [Make the `dangerous_implicit_autorefs` lint deny-by-default](https://github.com/rust-lang/rust/pull/141661)
* [Stabilize the avx512 target features](https://github.com/rust-lang/rust/pull/138940)
* [Stabilize `kl` and `widekl` target features for x86](https://github.com/rust-lang/rust/pull/140766)
* [Stabilize `sha512`, `sm3` and `sm4` target features for x86](https://github.com/rust-lang/rust/pull/140767)
* [Stabilize LoongArch target features `f`, `d`, `frecipe`, `lasx`, `lbt`, `lsx`, and `lvz`](https://github.com/rust-lang/rust/pull/135015)
* [Remove `i128` and `u128` from `improper_ctypes_definitions`](https://github.com/rust-lang/rust/pull/137306)
* [Stabilize `repr128` (`#[repr(u128)]`, `#[repr(i128)]`)](https://github.com/rust-lang/rust/pull/138285)
* [Allow `#![doc(test(attr(..)))]` everywhere](https://github.com/rust-lang/rust/pull/140560)
* [Extend temporary lifetime extension to also go through tuple struct and tuple variant constructors](https://github.com/rust-lang/rust/pull/140593)
* [`extern "C"` functions on the `wasm32-unknown-unknown` target now have a standards compliant ABI](https://blog.rust-lang.org/2025/04/04/c-abi-changes-for-wasm32-unknown-unknown/)

[§](#compiler-8)Compiler
------------------------

* [Default to non-leaf frame pointers on aarch64-linux](https://github.com/rust-lang/rust/pull/140832)
* [Enable non-leaf frame pointers for Arm64EC Windows](https://github.com/rust-lang/rust/pull/140862)
* [Set Apple frame pointers by architecture](https://github.com/rust-lang/rust/pull/141797)

[§](#platform-support-9)Platform Support
----------------------------------------

* [Add new Tier-3 targets `loongarch32-unknown-none` and `loongarch32-unknown-none-softfloat`](https://github.com/rust-lang/rust/pull/142053)
* [`x86_64-apple-darwin` is in the process of being demoted to Tier 2 with host tools](https://github.com/rust-lang/rfcs/pull/3841)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-10)Libraries
---------------------------

* [Specify the base path for `file!`](https://github.com/rust-lang/rust/pull/134442)
* [Allow storing `format_args!()` in a variable](https://github.com/rust-lang/rust/pull/140748)
* [Add `#[must_use]` to `[T; N]::map`](https://github.com/rust-lang/rust/pull/140957)
* [Implement `DerefMut` for `Lazy{Cell,Lock}`](https://github.com/rust-lang/rust/pull/129334)
* [Implement `Default` for `array::IntoIter`](https://github.com/rust-lang/rust/pull/141574)
* [Implement `Clone` for `slice::ChunkBy`](https://github.com/rust-lang/rust/pull/138016)
* [Implement `io::Seek` for `io::Take`](https://github.com/rust-lang/rust/pull/138023)

[§](#stabilized-apis-11)Stabilized APIs
---------------------------------------

* [`NonZero<char>`](https://doc.rust-lang.org/stable/std/num/struct.NonZero.html)
* Many intrinsics for x86, not enumerated here
  + [AVX512 intrinsics](https://github.com/rust-lang/rust/issues/111137)
  + [`SHA512`, `SM3` and `SM4` intrinsics](https://github.com/rust-lang/rust/issues/126624)
* [`File::lock`](https://doc.rust-lang.org/stable/std/fs/struct.File.html#method.lock)
* [`File::lock_shared`](https://doc.rust-lang.org/stable/std/fs/struct.File.html#method.lock_shared)
* [`File::try_lock`](https://doc.rust-lang.org/stable/std/fs/struct.File.html#method.try_lock)
* [`File::try_lock_shared`](https://doc.rust-lang.org/stable/std/fs/struct.File.html#method.try_lock_shared)
* [`File::unlock`](https://doc.rust-lang.org/stable/std/fs/struct.File.html#method.unlock)
* [`NonNull::from_ref`](https://doc.rust-lang.org/stable/std/ptr/struct.NonNull.html#method.from_ref)
* [`NonNull::from_mut`](https://doc.rust-lang.org/stable/std/ptr/struct.NonNull.html#method.from_mut)
* [`NonNull::without_provenance`](https://doc.rust-lang.org/stable/std/ptr/struct.NonNull.html#method.without_provenance)
* [`NonNull::with_exposed_provenance`](https://doc.rust-lang.org/stable/std/ptr/struct.NonNull.html#method.with_exposed_provenance)
* [`NonNull::expose_provenance`](https://doc.rust-lang.org/stable/std/ptr/struct.NonNull.html#method.expose_provenance)
* [`OsString::leak`](https://doc.rust-lang.org/stable/std/ffi/struct.OsString.html#method.leak)
* [`PathBuf::leak`](https://doc.rust-lang.org/stable/std/path/struct.PathBuf.html#method.leak)
* [`Result::flatten`](https://doc.rust-lang.org/stable/std/result/enum.Result.html#method.flatten)
* [`std::os::linux::net::TcpStreamExt::quickack`](https://doc.rust-lang.org/stable/std/os/linux/net/trait.TcpStreamExt.html#tymethod.quickack)
* [`std::os::linux::net::TcpStreamExt::set_quickack`](https://doc.rust-lang.org/stable/std/os/linux/net/trait.TcpStreamExt.html#tymethod.set_quickack)

These previously stable APIs are now stable in const contexts:

* [`<[T; N]>::as_mut_slice`](https://doc.rust-lang.org/stable/std/primitive.array.html#method.as_mut_slice)
* [`<[u8]>::eq_ignore_ascii_case`](https://doc.rust-lang.org/stable/std/primitive.slice.html#impl-%5Bu8%5D/method.eq_ignore_ascii_case)
* [`str::eq_ignore_ascii_case`](https://doc.rust-lang.org/stable/std/primitive.str.html#impl-str/method.eq_ignore_ascii_case)

[§](#cargo-9)Cargo
------------------

* [`cargo fix` and `cargo clippy --fix` now default to the same Cargo target selection as other build commands.](https://github.com/rust-lang/cargo/pull/15192/) Previously it would apply to all targets (like binaries, examples, tests, etc.). The `--edition` flag still applies to all targets.
* [Stabilize doctest-xcompile.](https://github.com/rust-lang/cargo/pull/15462/) Doctests are now tested when cross-compiling. Just like other tests, it will use the [`runner` setting](https://doc.rust-lang.org/cargo/reference/config.html#targettriplerunner) to run the tests. If you need to disable tests for a target, you can use the [ignore doctest attribute](https://doc.rust-lang.org/rustdoc/write-documentation/documentation-tests.html#ignoring-targets) to specify the targets to ignore.

[§](#rustdoc-9)Rustdoc
----------------------

* [On mobile, make the sidebar full width and linewrap](https://github.com/rust-lang/rust/pull/139831). This makes long section and item names much easier to deal with on mobile.

[§](#compatibility-notes-11)Compatibility Notes
-----------------------------------------------

* [Make `missing_fragment_specifier` an unconditional error](https://github.com/rust-lang/rust/pull/128425)
* [Enabling the `neon` target feature on `aarch64-unknown-none-softfloat` causes a warning](https://github.com/rust-lang/rust/pull/135160) because mixing code with and without that target feature is not properly supported by LLVM
* [Sized Hierarchy: Part I](https://github.com/rust-lang/rust/pull/137944)
  + Introduces a small breaking change affecting `?Sized` bounds on impls on recursive types which contain associated type projections. It is not expected to affect any existing published crates. Can be fixed by refactoring the involved types or opting into the `sized_hierarchy` unstable feature. See the [FCP report](https://github.com/rust-lang/rust/pull/137944#issuecomment-2912207485) for a code example.
* The warn-by-default `elided_named_lifetimes` lint is [superseded by the warn-by-default `mismatched_lifetime_syntaxes` lint.](https://github.com/rust-lang/rust/pull/138677)
* [Error on recursive opaque types earlier in the type checker](https://github.com/rust-lang/rust/pull/139419)
* [Type inference side effects from requiring element types of array repeat expressions are `Copy` are now only available at the end of type checking](https://github.com/rust-lang/rust/pull/139635)
* [The deprecated accidentally-stable `std::intrinsics::{copy,copy_nonoverlapping,write_bytes}` are now proper intrinsics](https://github.com/rust-lang/rust/pull/139916). There are no debug assertions guarding against UB, and they cannot be coerced to function pointers.
* [Remove long-deprecated `std::intrinsics::drop_in_place`](https://github.com/rust-lang/rust/pull/140151)
* [Make well-formedness predicates no longer coinductive](https://github.com/rust-lang/rust/pull/140208)
* [Remove hack when checking impl method compatibility](https://github.com/rust-lang/rust/pull/140557)
* [Remove unnecessary type inference due to built-in trait object impls](https://github.com/rust-lang/rust/pull/141352)
* [Lint against “stdcall”, “fastcall”, and “cdecl” on non-x86-32 targets](https://github.com/rust-lang/rust/pull/141435)
* [Future incompatibility warnings relating to the never type (`!`) are now reported in dependencies](https://github.com/rust-lang/rust/pull/141937)
* [Ensure `std::ptr::copy_*` intrinsics also perform the static self-init checks](https://github.com/rust-lang/rust/pull/142575)
* [`extern "C"` functions on the `wasm32-unknown-unknown` target now have a standards compliant ABI](https://blog.rust-lang.org/2025/04/04/c-abi-changes-for-wasm32-unknown-unknown/)

[§](#internal-changes-5)Internal Changes
----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Correctly un-remap compiler sources paths with the `rustc-dev` component](https://github.com/rust-lang/rust/pull/142377)

[§](#version-1880-2025-06-26)Version 1.88.0 (2025-06-26)
========================================================

[§](#language-12)Language
-------------------------

* [Stabilize `#![feature(let_chains)]` in the 2024 edition.](https://github.com/rust-lang/rust/pull/132833)
  This feature allows `&&`-chaining `let` statements inside `if` and `while`, allowing intermixture with boolean expressions. The patterns inside the `let` sub-expressions can be irrefutable or refutable.
* [Stabilize `#![feature(naked_functions)]`.](https://github.com/rust-lang/rust/pull/134213)
  Naked functions allow writing functions with no compiler-generated epilogue and prologue, allowing full control over the generated assembly for a particular function.
* [Stabilize `#![feature(cfg_boolean_literals)]`.](https://github.com/rust-lang/rust/pull/138632)
  This allows using boolean literals as `cfg` predicates, e.g. `#[cfg(true)]` and `#[cfg(false)]`.
* [Fully de-stabilize the `#[bench]` attribute](https://github.com/rust-lang/rust/pull/134273). Usage of `#[bench]` without `#![feature(custom_test_frameworks)]` already triggered a deny-by-default future-incompatibility lint since Rust 1.77, but will now become a hard error.
* [Add warn-by-default `dangerous_implicit_autorefs` lint against implicit autoref of raw pointer dereference.](https://github.com/rust-lang/rust/pull/123239)
  The lint [will be bumped to deny-by-default](https://github.com/rust-lang/rust/pull/141661) in the next version of Rust.
* [Add `invalid_null_arguments` lint to prevent invalid usage of null pointers.](https://github.com/rust-lang/rust/pull/119220)
  This lint is uplifted from `clippy::invalid_null_ptr_usage`.
* [Change trait impl candidate preference for builtin impls and trivial where-clauses.](https://github.com/rust-lang/rust/pull/138176)
* [Check types of generic const parameter defaults](https://github.com/rust-lang/rust/pull/139646)

[§](#compiler-9)Compiler
------------------------

* [Stabilize `-Cdwarf-version` for selecting the version of DWARF debug information to generate.](https://github.com/rust-lang/rust/pull/136926)

[§](#platform-support-10)Platform Support
-----------------------------------------

* [Demote `i686-pc-windows-gnu` to Tier 2.](https://blog.rust-lang.org/2025/05/26/demoting-i686-pc-windows-gnu/)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-11)Libraries
---------------------------

* [Remove backticks from `#[should_panic]` test failure message.](https://github.com/rust-lang/rust/pull/136160)
* [Guarantee that `[T; N]::from_fn` is generated in order of increasing indices.](https://github.com/rust-lang/rust/pull/139099), for those passing it a stateful closure.
* [The libtest flag `--nocapture` is deprecated in favor of the more consistent `--no-capture` flag.](https://github.com/rust-lang/rust/pull/139224)
* [Guarantee that `{float}::NAN` is a quiet NaN.](https://github.com/rust-lang/rust/pull/139483)

[§](#stabilized-apis-12)Stabilized APIs
---------------------------------------

* [`Cell::update`](https://doc.rust-lang.org/stable/std/cell/struct.Cell.html#method.update)
* [`impl Default for *const T`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#impl-Default-for-*const+T)
* [`impl Default for *mut T`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#impl-Default-for-*mut+T)
* [`HashMap::extract_if`](https://doc.rust-lang.org/stable/std/collections/struct.HashMap.html#method.extract_if)
* [`HashSet::extract_if`](https://doc.rust-lang.org/stable/std/collections/struct.HashSet.html#method.extract_if)
* [`hint::select_unpredictable`](https://doc.rust-lang.org/stable/std/hint/fn.select_unpredictable.html)
* [`proc_macro::Span::line`](https://doc.rust-lang.org/stable/proc_macro/struct.Span.html#method.line)
* [`proc_macro::Span::column`](https://doc.rust-lang.org/stable/proc_macro/struct.Span.html#method.column)
* [`proc_macro::Span::start`](https://doc.rust-lang.org/stable/proc_macro/struct.Span.html#method.start)
* [`proc_macro::Span::end`](https://doc.rust-lang.org/stable/proc_macro/struct.Span.html#method.end)
* [`proc_macro::Span::file`](https://doc.rust-lang.org/stable/proc_macro/struct.Span.html#method.file)
* [`proc_macro::Span::local_file`](https://doc.rust-lang.org/stable/proc_macro/struct.Span.html#method.local_file)
* [`<[T]>::as_chunks`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.as_chunks)
* [`<[T]>::as_chunks_mut`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.as_chunks_mut)
* [`<[T]>::as_chunks_unchecked`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.as_chunks_unchecked)
* [`<[T]>::as_chunks_unchecked_mut`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.as_chunks_unchecked_mut)
* [`<[T]>::as_rchunks`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.as_rchunks)
* [`<[T]>::as_rchunks_mut`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.as_rchunks_mut)
* [`mod ffi::c_str`](https://doc.rust-lang.org/stable/std/ffi/c_str/index.html)

These previously stable APIs are now stable in const contexts:

* [`NonNull<T>::replace`](https://doc.rust-lang.org/stable/std/ptr/struct.NonNull.html#method.replace)
* [`<*mut T>::replace`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.replace)
* [`std::ptr::swap_nonoverlapping`](https://doc.rust-lang.org/stable/std/ptr/fn.swap_nonoverlapping.html)
* [`Cell::replace`](https://doc.rust-lang.org/stable/std/cell/struct.Cell.html#method.replace)
* [`Cell::get`](https://doc.rust-lang.org/stable/std/cell/struct.Cell.html#method.get)
* [`Cell::get_mut`](https://doc.rust-lang.org/stable/std/cell/struct.Cell.html#method.get_mut)
* [`Cell::from_mut`](https://doc.rust-lang.org/stable/std/cell/struct.Cell.html#method.from_mut)
* [`Cell::as_slice_of_cells`](https://doc.rust-lang.org/stable/std/cell/struct.Cell.html#method.as_slice_of_cells)

[§](#cargo-10)Cargo
-------------------

* [Stabilize automatic garbage collection.](https://github.com/rust-lang/cargo/pull/14287/)
* [use `zlib-rs` for gzip compression in rust code](https://github.com/rust-lang/cargo/pull/15417/)

[§](#rustdoc-10)Rustdoc
-----------------------

* [Doctests can be ignored based on target names using `ignore-*` attributes.](https://github.com/rust-lang/rust/pull/137096)
* [Stabilize the `--test-runtool` and `--test-runtool-arg` CLI options to specify a program (like qemu) and its arguments to run a doctest.](https://github.com/rust-lang/rust/pull/137096)

[§](#compatibility-notes-12)Compatibility Notes
-----------------------------------------------

* [Finish changing the internal representation of pasted tokens](https://github.com/rust-lang/rust/pull/124141). Certain invalid declarative macros that were previously accepted in obscure circumstances are now correctly rejected by the compiler. Use of a `tt` fragment specifier can often fix these macros.
* [Fully de-stabilize the `#[bench]` attribute](https://github.com/rust-lang/rust/pull/134273). Usage of `#[bench]` without `#![feature(custom_test_frameworks)]` already triggered a deny-by-default future-incompatibility lint since Rust 1.77, but will now become a hard error.
* [Fix borrow checking some always-true patterns.](https://github.com/rust-lang/rust/pull/139042)
  The borrow checker was overly permissive in some cases, allowing programs that shouldn’t have compiled.
* [Update the minimum external LLVM to 19.](https://github.com/rust-lang/rust/pull/139275)
* [Make it a hard error to use a vector type with a non-Rust ABI without enabling the required target feature.](https://github.com/rust-lang/rust/pull/139309)

[§](#version-1870-2025-05-15)Version 1.87.0 (2025-05-15)
========================================================

[§](#language-13)Language
-------------------------

* [Stabilize `asm_goto` feature](https://github.com/rust-lang/rust/pull/133870)
* [Allow parsing open beginning ranges (`..EXPR`) after unary operators `!`, `-`, and `*`](https://github.com/rust-lang/rust/pull/134900).
* [Don’t require method impls for methods with `Self: Sized` bounds in `impl`s for unsized types](https://github.com/rust-lang/rust/pull/135480)
* [Stabilize `feature(precise_capturing_in_traits)` allowing `use<...>` bounds on return position `impl Trait` in `trait`s](https://github.com/rust-lang/rust/pull/138128)

[§](#compiler-10)Compiler
-------------------------

* [x86: make SSE2 required for i686 targets and use it to pass SIMD types](https://github.com/rust-lang/rust/pull/135408)

[§](#platform-support-11)Platform Support
-----------------------------------------

* [Remove `i586-pc-windows-msvc` target](https://github.com/rust-lang/rust/pull/137957)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-12)Libraries
---------------------------

* [Stabilize the anonymous pipe API](https://github.com/rust-lang/rust/issues/127154)
* [Add support for unbounded left/right shift operations](https://github.com/rust-lang/rust/issues/129375)
* [Print pointer metadata in `Debug` impl of raw pointers](https://github.com/rust-lang/rust/pull/135080)
* [`Vec::with_capacity` guarantees it allocates with the amount requested, even if `Vec::capacity` returns a different number.](https://github.com/rust-lang/rust/pull/135933)
* Most `std::arch` intrinsics which don’t take pointer arguments can now be called from safe code if the caller has the appropriate target features already enabled (https://github.com/rust-lang/stdarch/pull/1714, https://github.com/rust-lang/stdarch/pull/1716, https://github.com/rust-lang/stdarch/pull/1717)
* [Undeprecate `env::home_dir`](https://github.com/rust-lang/rust/pull/137327)
* [Denote `ControlFlow` as `#[must_use]`](https://github.com/rust-lang/rust/pull/137449)
* [Macros such as `assert_eq!` and `vec!` now support `const {...}` expressions](https://github.com/rust-lang/rust/pull/138162)

[§](#stabilized-apis-13)Stabilized APIs
---------------------------------------

* [`Vec::extract_if`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.extract_if)
* [`vec::ExtractIf`](https://doc.rust-lang.org/stable/std/vec/struct.ExtractIf.html)
* [`LinkedList::extract_if`](https://doc.rust-lang.org/stable/std/collections/struct.LinkedList.html#method.extract_if)
* [`linked_list::ExtractIf`](https://doc.rust-lang.org/stable/std/collections/linked_list/struct.ExtractIf.html)
* [`<[T]>::split_off`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.split_off)
* [`<[T]>::split_off_mut`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.split_off_mut)
* [`<[T]>::split_off_first`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.split_off_first)
* [`<[T]>::split_off_first_mut`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.split_off_first_mut)
* [`<[T]>::split_off_last`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.split_off_last)
* [`<[T]>::split_off_last_mut`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.split_off_last_mut)
* [`String::extend_from_within`](https://doc.rust-lang.org/stable/alloc/string/struct.String.html#method.extend_from_within)
* [`os_str::Display`](https://doc.rust-lang.org/stable/std/ffi/os_str/struct.Display.html)
* [`OsString::display`](https://doc.rust-lang.org/stable/std/ffi/struct.OsString.html#method.display)
* [`OsStr::display`](https://doc.rust-lang.org/stable/std/ffi/struct.OsStr.html#method.display)
* [`io::pipe`](https://doc.rust-lang.org/stable/std/io/fn.pipe.html)
* [`io::PipeReader`](https://doc.rust-lang.org/stable/std/io/struct.PipeReader.html)
* [`io::PipeWriter`](https://doc.rust-lang.org/stable/std/io/struct.PipeWriter.html)
* [`impl From<PipeReader> for OwnedHandle`](https://doc.rust-lang.org/stable/std/os/windows/io/struct.OwnedHandle.html#impl-From%3CPipeReader%3E-for-OwnedHandle)
* [`impl From<PipeWriter> for OwnedHandle`](https://doc.rust-lang.org/stable/std/os/windows/io/struct.OwnedHandle.html#impl-From%3CPipeWriter%3E-for-OwnedHandle)
* [`impl From<PipeReader> for Stdio`](https://doc.rust-lang.org/stable/std/process/struct.Stdio.html)
* [`impl From<PipeWriter> for Stdio`](https://doc.rust-lang.org/stable/std/process/struct.Stdio.html#impl-From%3CPipeWriter%3E-for-Stdio)
* [`impl From<PipeReader> for OwnedFd`](https://doc.rust-lang.org/stable/std/os/fd/struct.OwnedFd.html#impl-From%3CPipeReader%3E-for-OwnedFd)
* [`impl From<PipeWriter> for OwnedFd`](https://doc.rust-lang.org/stable/std/os/fd/struct.OwnedFd.html#impl-From%3CPipeWriter%3E-for-OwnedFd)
* [`Box<MaybeUninit<T>>::write`](https://doc.rust-lang.org/stable/std/boxed/struct.Box.html#method.write)
* [`impl TryFrom<Vec<u8>> for String`](https://doc.rust-lang.org/stable/std/string/struct.String.html#impl-TryFrom%3CVec%3Cu8%3E%3E-for-String)
* [`<*const T>::offset_from_unsigned`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.offset_from_unsigned)
* [`<*const T>::byte_offset_from_unsigned`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.byte_offset_from_unsigned)
* [`<*mut T>::offset_from_unsigned`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.offset_from_unsigned-1)
* [`<*mut T>::byte_offset_from_unsigned`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.byte_offset_from_unsigned-1)
* [`NonNull::offset_from_unsigned`](https://doc.rust-lang.org/stable/std/ptr/struct.NonNull.html#method.offset_from_unsigned)
* [`NonNull::byte_offset_from_unsigned`](https://doc.rust-lang.org/stable/std/ptr/struct.NonNull.html#method.byte_offset_from_unsigned)
* [`<uN>::cast_signed`](https://doc.rust-lang.org/stable/std/primitive.usize.html#method.cast_signed)
* [`NonZero::<uN>::cast_signed`](https://doc.rust-lang.org/stable/std/num/struct.NonZero.html#method.cast_signed-5).
* [`<iN>::cast_unsigned`](https://doc.rust-lang.org/stable/std/primitive.isize.html#method.cast_unsigned).
* [`NonZero::<iN>::cast_unsigned`](https://doc.rust-lang.org/stable/std/num/struct.NonZero.html#method.cast_unsigned-5).
* [`<uN>::is_multiple_of`](https://doc.rust-lang.org/stable/std/primitive.usize.html#method.is_multiple_of)
* [`<uN>::unbounded_shl`](https://doc.rust-lang.org/stable/std/primitive.usize.html#method.unbounded_shl)
* [`<uN>::unbounded_shr`](https://doc.rust-lang.org/stable/std/primitive.usize.html#method.unbounded_shr)
* [`<iN>::unbounded_shl`](https://doc.rust-lang.org/stable/std/primitive.isize.html#method.unbounded_shl)
* [`<iN>::unbounded_shr`](https://doc.rust-lang.org/stable/std/primitive.isize.html#method.unbounded_shr)
* [`<iN>::midpoint`](https://doc.rust-lang.org/stable/std/primitive.isize.html#method.midpoint)
* [`<str>::from_utf8`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.from_utf8)
* [`<str>::from_utf8_mut`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.from_utf8_mut)
* [`<str>::from_utf8_unchecked`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.from_utf8_unchecked)
* [`<str>::from_utf8_unchecked_mut`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.from_utf8_unchecked_mut)

These previously stable APIs are now stable in const contexts:

* [`core::str::from_utf8_mut`](https://doc.rust-lang.org/stable/std/str/fn.from_utf8_mut.html)
* [`<[T]>::copy_from_slice`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.copy_from_slice)
* [`SocketAddr::set_ip`](https://doc.rust-lang.org/stable/std/net/enum.SocketAddr.html#method.set_ip)
* [`SocketAddr::set_port`](https://doc.rust-lang.org/stable/std/net/enum.SocketAddr.html#method.set_port),
* [`SocketAddrV4::set_ip`](https://doc.rust-lang.org/stable/std/net/struct.SocketAddrV4.html#method.set_ip)
* [`SocketAddrV4::set_port`](https://doc.rust-lang.org/stable/std/net/struct.SocketAddrV4.html#method.set_port),
* [`SocketAddrV6::set_ip`](https://doc.rust-lang.org/stable/std/net/struct.SocketAddrV6.html#method.set_ip)
* [`SocketAddrV6::set_port`](https://doc.rust-lang.org/stable/std/net/struct.SocketAddrV6.html#method.set_port)
* [`SocketAddrV6::set_flowinfo`](https://doc.rust-lang.org/stable/std/net/struct.SocketAddrV6.html#method.set_flowinfo)
* [`SocketAddrV6::set_scope_id`](https://doc.rust-lang.org/stable/std/net/struct.SocketAddrV6.html#method.set_scope_id)
* [`char::is_digit`](https://doc.rust-lang.org/stable/std/primitive.char.html#method.is_digit)
* [`char::is_whitespace`](https://doc.rust-lang.org/stable/std/primitive.char.html#method.is_whitespace)
* [`<[[T; N]]>::as_flattened`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.as_flattened)
* [`<[[T; N]]>::as_flattened_mut`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.as_flattened_mut)
* [`String::into_bytes`](https://doc.rust-lang.org/stable/std/string/struct.String.html#method.into_bytes)
* [`String::as_str`](https://doc.rust-lang.org/stable/std/string/struct.String.html#method.as_str)
* [`String::capacity`](https://doc.rust-lang.org/stable/std/string/struct.String.html#method.capacity)
* [`String::as_bytes`](https://doc.rust-lang.org/stable/std/string/struct.String.html#method.as_bytes)
* [`String::len`](https://doc.rust-lang.org/stable/std/string/struct.String.html#method.len)
* [`String::is_empty`](https://doc.rust-lang.org/stable/std/string/struct.String.html#method.is_empty)
* [`String::as_mut_str`](https://doc.rust-lang.org/stable/std/string/struct.String.html#method.as_mut_str)
* [`String::as_mut_vec`](https://doc.rust-lang.org/stable/std/string/struct.String.html#method.as_mut_vec)
* [`Vec::as_ptr`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.as_ptr)
* [`Vec::as_slice`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.as_slice)
* [`Vec::capacity`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.capacity)
* [`Vec::len`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.len)
* [`Vec::is_empty`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.is_empty)
* [`Vec::as_mut_slice`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.as_mut_slice)
* [`Vec::as_mut_ptr`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.as_mut_ptr)

[§](#cargo-11)Cargo
-------------------

* [Add terminal integration via ANSI OSC 9;4 sequences](https://github.com/rust-lang/cargo/pull/14615/)
* [chore: bump openssl to v3](https://github.com/rust-lang/cargo/pull/15232/)
* [feat(package): add –exclude-lockfile flag](https://github.com/rust-lang/cargo/pull/15234/)

[§](#compatibility-notes-13)Compatibility Notes
-----------------------------------------------

* [Rust now raises an error for macro invocations inside the `#![crate_name]` attribute](https://github.com/rust-lang/rust/pull/127581)
* [Unstable fields are now always considered to be inhabited](https://github.com/rust-lang/rust/pull/133889)
* [Macro arguments of unary operators followed by open beginning ranges may now be matched differently](https://github.com/rust-lang/rust/pull/134900)
* [Make `Debug` impl of raw pointers print metadata if present](https://github.com/rust-lang/rust/pull/135080)
* [Warn against function pointers using unsupported ABI strings in dependencies](https://github.com/rust-lang/rust/pull/135767)
* [Associated types on `dyn` types are no longer deduplicated](https://github.com/rust-lang/rust/pull/136458)
* [Forbid attributes on `..` inside of struct patterns (`let Struct { #[attribute] .. }) =`](https://github.com/rust-lang/rust/pull/136490)
* [Make `ptr_cast_add_auto_to_object` lint into hard error](https://github.com/rust-lang/rust/pull/136764)
* Many `std::arch` intrinsics are now safe to call in some contexts, there may now be new `unused_unsafe` warnings in existing codebases.
* [Limit `width` and `precision` formatting options to 16 bits on all targets](https://github.com/rust-lang/rust/pull/136932)
* [Turn order dependent trait objects future incompat warning into a hard error](https://github.com/rust-lang/rust/pull/136968)
* [Denote `ControlFlow` as `#[must_use]`](https://github.com/rust-lang/rust/pull/137449)
* [Windows: The standard library no longer links `advapi32`, except on win7.](https://github.com/rust-lang/rust/pull/138233) Code such as C libraries that were relying on this assumption may need to explicitly link advapi32.
* [Proc macros can no longer observe expanded `cfg(true)` attributes.](https://github.com/rust-lang/rust/pull/138844)
* [Start changing the internal representation of pasted tokens](https://github.com/rust-lang/rust/pull/124141). Certain invalid declarative macros that were previously accepted in obscure circumstances are now correctly rejected by the compiler. Use of a `tt` fragment specifier can often fix these macros.
* [Don’t allow flattened format\_args in const.](https://github.com/rust-lang/rust/pull/139624)

[§](#internal-changes-6)Internal Changes
----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Update to LLVM 20](https://github.com/rust-lang/rust/pull/135763)

[§](#version-1860-2025-04-03)Version 1.86.0 (2025-04-03)
========================================================

[§](#language-14)Language
-------------------------

* [Stabilize upcasting trait objects to supertraits.](https://github.com/rust-lang/rust/pull/134367)
* [Allow safe functions to be marked with the `#[target_feature]` attribute.](https://github.com/rust-lang/rust/pull/134090)
* [The `missing_abi` lint now warns-by-default.](https://github.com/rust-lang/rust/pull/132397)
* Rust now lints about double negations, to catch cases that might have intended to be a prefix decrement operator (`--x`) as written in other languages. This was previously a clippy lint, `clippy::double_neg`, and is [now available directly in Rust as `double_negations`.](https://github.com/rust-lang/rust/pull/126604)
* [More pointers are now detected as definitely not-null based on their alignment in const eval.](https://github.com/rust-lang/rust/pull/133700)
* [Empty `repr()` attribute applied to invalid items are now correctly rejected.](https://github.com/rust-lang/rust/pull/133925)
* [Inner attributes `#![test]` and `#![rustfmt::skip]` are no longer accepted in more places than intended.](https://github.com/rust-lang/rust/pull/134276)

[§](#compiler-11)Compiler
-------------------------

* [Debug-assert that raw pointers are non-null on access.](https://github.com/rust-lang/rust/pull/134424)
* [Change `-O` to mean `-C opt-level=3` instead of `-C opt-level=2` to match Cargo’s defaults.](https://github.com/rust-lang/rust/pull/135439)
* [Fix emission of `overflowing_literals` under certain macro environments.](https://github.com/rust-lang/rust/pull/136393)

[§](#platform-support-12)Platform Support
-----------------------------------------

* [Replace `i686-unknown-redox` target with `i586-unknown-redox`.](https://github.com/rust-lang/rust/pull/136698)
* [Increase baseline CPU of `i686-unknown-hurd-gnu` to Pentium 4.](https://github.com/rust-lang/rust/pull/136700)
* New tier 3 targets:
  + [`{aarch64-unknown,x86_64-pc}-nto-qnx710_iosock`](https://github.com/rust-lang/rust/pull/133631).
    For supporting Neutrino QNX 7.1 with `io-socket` network stack.
  + [`{aarch64-unknown,x86_64-pc}-nto-qnx800`](https://github.com/rust-lang/rust/pull/133631).
    For supporting Neutrino QNX 8.0 (`no_std`-only).
  + [`{x86_64,i686}-win7-windows-gnu`](https://github.com/rust-lang/rust/pull/134609).
    Intended for backwards compatibility with Windows 7. `{x86_64,i686}-win7-windows-msvc` are the Windows MSVC counterparts that already exist as Tier 3 targets.
  + [`amdgcn-amd-amdhsa`](https://github.com/rust-lang/rust/pull/134740).
  + [`x86_64-pc-cygwin`](https://github.com/rust-lang/rust/pull/134999).
  + [`{mips,mipsel}-mti-none-elf`](https://github.com/rust-lang/rust/pull/135074).
    Initial bare-metal support.
  + [`m68k-unknown-none-elf`](https://github.com/rust-lang/rust/pull/135085).
  + [`armv7a-nuttx-{eabi,eabihf}`, `aarch64-unknown-nuttx`, and `thumbv7a-nuttx-{eabi,eabihf}`](https://github.com/rust-lang/rust/pull/135757).

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-13)Libraries
---------------------------

* The type of `FromBytesWithNulError` in `CStr::from_bytes_with_nul(bytes: &[u8]) -> Result<&Self, FromBytesWithNulError>` was [changed from an opaque struct to an enum](https://github.com/rust-lang/rust/pull/134143), allowing users to examine why the conversion failed.
* [Remove `RustcDecodable` and `RustcEncodable`.](https://github.com/rust-lang/rust/pull/134272)
* [Deprecate libtest’s `--logfile` option.](https://github.com/rust-lang/rust/pull/134283)
* [On recent versions of Windows, `std::fs::remove_file` will now remove read-only files.](https://github.com/rust-lang/rust/pull/134679)

[§](#stabilized-apis-14)Stabilized APIs
---------------------------------------

* [`{float}::next_down`](https://doc.rust-lang.org/stable/std/primitive.f64.html#method.next_down)
* [`{float}::next_up`](https://doc.rust-lang.org/stable/std/primitive.f64.html#method.next_up)
* [`<[_]>::get_disjoint_mut`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.get_disjoint_mut)
* [`<[_]>::get_disjoint_unchecked_mut`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.get_disjoint_unchecked_mut)
* [`slice::GetDisjointMutError`](https://doc.rust-lang.org/stable/std/slice/enum.GetDisjointMutError.html)
* [`HashMap::get_disjoint_mut`](https://doc.rust-lang.org/std/collections/hash_map/struct.HashMap.html#method.get_disjoint_mut)
* [`HashMap::get_disjoint_unchecked_mut`](https://doc.rust-lang.org/std/collections/hash_map/struct.HashMap.html#method.get_disjoint_unchecked_mut)
* [`NonZero::count_ones`](https://doc.rust-lang.org/stable/std/num/struct.NonZero.html#method.count_ones)
* [`Vec::pop_if`](https://doc.rust-lang.org/std/vec/struct.Vec.html#method.pop_if)
* [`sync::Once::wait`](https://doc.rust-lang.org/stable/std/sync/struct.Once.html#method.wait)
* [`sync::Once::wait_force`](https://doc.rust-lang.org/stable/std/sync/struct.Once.html#method.wait_force)
* [`sync::OnceLock::wait`](https://doc.rust-lang.org/stable/std/sync/struct.OnceLock.html#method.wait)

These APIs are now stable in const contexts:

* [`hint::black_box`](https://doc.rust-lang.org/stable/std/hint/fn.black_box.html)
* [`io::Cursor::get_mut`](https://doc.rust-lang.org/stable/std/io/struct.Cursor.html#method.get_mut)
* [`io::Cursor::set_position`](https://doc.rust-lang.org/stable/std/io/struct.Cursor.html#method.set_position)
* [`str::is_char_boundary`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.is_char_boundary)
* [`str::split_at`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.split_at)
* [`str::split_at_checked`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.split_at_checked)
* [`str::split_at_mut`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.split_at_mut)
* [`str::split_at_mut_checked`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.split_at_mut_checked)

[§](#cargo-12)Cargo
-------------------

* [When merging, replace rather than combine configuration keys that refer to a program path and its arguments.](https://github.com/rust-lang/cargo/pull/15066/)
* [Error if both `--package` and `--workspace` are passed but the requested package is missing.](https://github.com/rust-lang/cargo/pull/15071/) This was previously silently ignored, which was considered a bug since missing packages should be reported.
* [Deprecate the token argument in `cargo login` to avoid shell history leaks.](https://github.com/rust-lang/cargo/pull/15057/)
* [Simplify the implementation of `SourceID` comparisons.](https://github.com/rust-lang/cargo/pull/14980/) This may potentially change behavior if the canonicalized URL compares differently in alternative registries.

[§](#rustdoc-11)Rustdoc
-----------------------

* [Add a sans-serif font setting.](https://github.com/rust-lang/rust/pull/133636)

[§](#compatibility-notes-14)Compatibility Notes
-----------------------------------------------

* [The `wasm_c_abi` future compatibility warning is now a hard error.](https://github.com/rust-lang/rust/pull/133951)
  Users of `wasm-bindgen` should upgrade to at least version 0.2.89, otherwise compilation will fail.
* [Remove long-deprecated no-op attributes `#![no_start]` and `#![crate_id]`.](https://github.com/rust-lang/rust/pull/134300)
* [The future incompatibility lint `cenum_impl_drop_cast` has been made into a hard error.](https://github.com/rust-lang/rust/pull/135964) This means it is now an error to cast a field-less enum to an integer if the enum implements `Drop`.
* [SSE2 is now required for “i686” 32-bit x86 hard-float targets; disabling it causes a warning that will become a hard error eventually.](https://github.com/rust-lang/rust/pull/137037)
  To compile for pre-SSE2 32-bit x86, use a “i586” target instead.

[§](#internal-changes-7)Internal Changes
----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Build the rustc on AArch64 Linux with ThinLTO + PGO.](https://github.com/rust-lang/rust/pull/133807)
  The ARM 64-bit compiler (AArch64) on Linux is now optimized with ThinLTO and PGO, similar to the optimizations we have already performed for the x86-64 compiler on Linux. This should make it up to 30% faster.

[§](#version-1851-2025-03-18)Version 1.85.1 (2025-03-18)
========================================================

* [Fix the doctest-merging feature of the 2024 Edition.](https://github.com/rust-lang/rust/pull/137899/)
* [Relax some `target_feature` checks when generating docs.](https://github.com/rust-lang/rust/pull/137632/)
* [Fix errors in `std::fs::rename` on Windows 10, version 1607.](https://github.com/rust-lang/rust/pull/137528/)
* [Downgrade bootstrap `cc` to fix custom targets.](https://github.com/rust-lang/rust/pull/137460/)
* [Skip submodule updates when building Rust from a source tarball.](https://github.com/rust-lang/rust/pull/137338/)

[§](#version-1850-2025-02-20)Version 1.85.0 (2025-02-20)
========================================================

[§](#language-15)Language
-------------------------

* [The 2024 Edition is now stable.](https://github.com/rust-lang/rust/pull/133349)
  See [the edition guide](https://doc.rust-lang.org/nightly/edition-guide/rust-2024/index.html) for more details.
* [Stabilize async closures](https://github.com/rust-lang/rust/pull/132706)
  See [RFC 3668](https://rust-lang.github.io/rfcs/3668-async-closures.html) for more details.
* [Stabilize `#[diagnostic::do_not_recommend]`](https://github.com/rust-lang/rust/pull/132056)
* [Add `unpredictable_function_pointer_comparisons` lint to warn against function pointer comparisons](https://github.com/rust-lang/rust/pull/118833)
* [Lint on combining `#[no_mangle]` and `#[export_name]` attributes.](https://github.com/rust-lang/rust/pull/131558)

[§](#compiler-12)Compiler
-------------------------

* [The unstable flag `-Zpolymorphize` has been removed](https://github.com/rust-lang/rust/pull/133883), see https://github.com/rust-lang/compiler-team/issues/810 for some background.

[§](#platform-support-13)Platform Support
-----------------------------------------

* [Promote `powerpc64le-unknown-linux-musl` to tier 2 with host tools](https://github.com/rust-lang/rust/pull/133801)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-14)Libraries
---------------------------

* [Panics in the standard library now have a leading `library/` in their path](https://github.com/rust-lang/rust/pull/132390)
* [`std::env::home_dir()` on Windows now ignores the non-standard `$HOME` environment variable](https://github.com/rust-lang/rust/pull/132515)

  It will be un-deprecated in a subsequent release.
* [Add `AsyncFn*` to the prelude in all editions.](https://github.com/rust-lang/rust/pull/132611)

[§](#stabilized-apis-15)Stabilized APIs
---------------------------------------

* [`BuildHasherDefault::new`](https://doc.rust-lang.org/stable/std/hash/struct.BuildHasherDefault.html#method.new)
* [`ptr::fn_addr_eq`](https://doc.rust-lang.org/std/ptr/fn.fn_addr_eq.html)
* [`io::ErrorKind::QuotaExceeded`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.QuotaExceeded)
* [`io::ErrorKind::CrossesDevices`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.CrossesDevices)
* [`{float}::midpoint`](https://doc.rust-lang.org/core/primitive.f32.html#method.midpoint)
* [Unsigned `{integer}::midpoint`](https://doc.rust-lang.org/std/primitive.u64.html#method.midpoint)
* [`NonZeroU*::midpoint`](https://doc.rust-lang.org/std/num/type.NonZeroU32.html#method.midpoint)
* [impl `std::iter::Extend` for tuples with arity 1 through 12](https://doc.rust-lang.org/stable/std/iter/trait.Extend.html#impl-Extend%3C(A,)%3E-for-(EA,))
* [`FromIterator<(A, ...)>` for tuples with arity 1 through 12](https://doc.rust-lang.org/stable/std/iter/trait.FromIterator.html#impl-FromIterator%3C(EA,)%3E-for-(A,))
* [`std::task::Waker::noop`](https://doc.rust-lang.org/stable/std/task/struct.Waker.html#method.noop)

These APIs are now stable in const contexts:

* [`mem::size_of_val`](https://doc.rust-lang.org/stable/std/mem/fn.size_of_val.html)
* [`mem::align_of_val`](https://doc.rust-lang.org/stable/std/mem/fn.align_of_val.html)
* [`Layout::for_value`](https://doc.rust-lang.org/stable/std/alloc/struct.Layout.html#method.for_value)
* [`Layout::align_to`](https://doc.rust-lang.org/stable/std/alloc/struct.Layout.html#method.align_to)
* [`Layout::pad_to_align`](https://doc.rust-lang.org/stable/std/alloc/struct.Layout.html#method.pad_to_align)
* [`Layout::extend`](https://doc.rust-lang.org/stable/std/alloc/struct.Layout.html#method.extend)
* [`Layout::array`](https://doc.rust-lang.org/stable/std/alloc/struct.Layout.html#method.array)
* [`std::mem::swap`](https://doc.rust-lang.org/stable/std/mem/fn.swap.html)
* [`std::ptr::swap`](https://doc.rust-lang.org/stable/std/ptr/fn.swap.html)
* [`NonNull::new`](https://doc.rust-lang.org/stable/std/ptr/struct.NonNull.html#method.new)
* [`HashMap::with_hasher`](https://doc.rust-lang.org/stable/std/collections/struct.HashMap.html#method.with_hasher)
* [`HashSet::with_hasher`](https://doc.rust-lang.org/stable/std/collections/struct.HashSet.html#method.with_hasher)
* [`BuildHasherDefault::new`](https://doc.rust-lang.org/stable/std/hash/struct.BuildHasherDefault.html#method.new)
* [`<float>::recip`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.recip)
* [`<float>::to_degrees`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.to_degrees)
* [`<float>::to_radians`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.to_radians)
* [`<float>::max`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.max)
* [`<float>::min`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.min)
* [`<float>::clamp`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.clamp)
* [`<float>::abs`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.abs)
* [`<float>::signum`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.signum)
* [`<float>::copysign`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.copysign)
* [`MaybeUninit::write`](https://doc.rust-lang.org/stable/std/mem/union.MaybeUninit.html#method.write)

[§](#cargo-13)Cargo
-------------------

* [Add future-incompatibility warning against keywords in cfgs and add raw-idents](https://github.com/rust-lang/cargo/pull/14671/)
* [Stabilize higher precedence trailing flags](https://github.com/rust-lang/cargo/pull/14900/)
* [Pass `CARGO_CFG_FEATURE` to build scripts](https://github.com/rust-lang/cargo/pull/14902/)

[§](#rustdoc-12)Rustdoc
-----------------------

* [Doc comment on impl blocks shows the first line, even when the impl block is collapsed](https://github.com/rust-lang/rust/pull/132155)

[§](#compatibility-notes-15)Compatibility Notes
-----------------------------------------------

* [`rustc` no longer treats the `test` cfg as a well known check-cfg](https://github.com/rust-lang/rust/pull/131729), instead it is up to the build systems and users of `--check-cfg`[1](#fn1) to set it as a well known cfg using `--check-cfg=cfg(test)`.

  This is done to enable build systems like Cargo to set it conditionally, as not all source files are suitable for unit tests.
  [Cargo (for now) unconditionally sets the `test` cfg as a well known cfg](https://github.com/rust-lang/cargo/pull/14963).
* [Disable potentially incorrect type inference if there are trivial and non-trivial where-clauses](https://github.com/rust-lang/rust/pull/132325)
* `std::env::home_dir()` has been deprecated for years, because it can give surprising results in some Windows configurations if the `HOME` environment variable is set (which is not the normal configuration on Windows). We had previously avoided changing its behavior, out of concern for compatibility with code depending on this non-standard configuration. Given how long this function has been deprecated, we’re now fixing its behavior as a bugfix. A subsequent release will remove the deprecation for this function.
* [Make `core::ffi::c_char` signedness more closely match that of the platform-default `char`](https://github.com/rust-lang/rust/pull/132975)

  This changed `c_char` from an `i8` to `u8` or vice versa on many Tier 2 and 3
  targets (mostly Arm and RISC-V embedded targets). The new definition may
  result in compilation failures but fixes compatibility issues with C.

  The `libc` crate matches this change as of its 0.2.169 release.
* [When compiling a nested `macro_rules` macro from an external crate, the content of the inner `macro_rules` is now built with the edition of the external crate, not the local crate.](https://github.com/rust-lang/rust/pull/133274)
* [Increase `sparcv9-sun-solaris` and `x86_64-pc-solaris` Solaris baseline to 11.4.](https://github.com/rust-lang/rust/pull/133293)
* [Show `abi_unsupported_vector_types` lint in future breakage reports](https://github.com/rust-lang/rust/pull/133374)
* [Error if multiple super-trait instantiations of `dyn Trait` need associated types to be specified but only one is provided](https://github.com/rust-lang/rust/pull/133392)
* [Change `powerpc64-ibm-aix` default `codemodel` to large](https://github.com/rust-lang/rust/pull/133811)

[§](#internal-changes-8)Internal Changes
----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Build `x86_64-unknown-linux-gnu` with LTO for C/C++ code (e.g., `jemalloc`)](https://github.com/rust-lang/rust/pull/134690)

[§](#version-1841-2025-01-30)Version 1.84.1 (2025-01-30)
========================================================

* [Fix ICE 132920 in duplicate-crate diagnostics.](https://github.com/rust-lang/rust/pull/133304/)
* [Fix errors for overlapping impls in incremental rebuilds.](https://github.com/rust-lang/rust/pull/133828/)
* [Fix slow compilation related to the next-generation trait solver.](https://github.com/rust-lang/rust/pull/135618/)
* [Fix debuginfo when LLVM’s location discriminator value limit is exceeded.](https://github.com/rust-lang/rust/pull/135643/)
* Fixes for building Rust from source:
  + [Only try to distribute `llvm-objcopy` if llvm tools are enabled.](https://github.com/rust-lang/rust/pull/134240/)
  + [Add Profile Override for Non-Git Sources.](https://github.com/rust-lang/rust/pull/135433/)
  + [Resolve symlinks of LLVM tool binaries before copying them.](https://github.com/rust-lang/rust/pull/135585/)
  + [Make it possible to use ci-rustc on tarball sources.](https://github.com/rust-lang/rust/pull/135722/)

[§](#version-1840-2025-01-09)Version 1.84.0 (2025-01-09)
========================================================

[§](#language-16)Language
-------------------------

* [Allow `#[deny]` inside `#[forbid]` as a no-op](https://github.com/rust-lang/rust/pull/121560/)
* [Show a warning when `-Ctarget-feature` is used to toggle features that can lead to unsoundness due to ABI mismatches](https://github.com/rust-lang/rust/pull/129884)
* [Use the next-generation trait solver in coherence](https://github.com/rust-lang/rust/pull/130654)
* [Allow coercions to drop the principal of trait objects](https://github.com/rust-lang/rust/pull/131857)
* [Support `/` as the path separator for `include!()` in all cases on Windows](https://github.com/rust-lang/rust/pull/125205)
* [Taking a raw ref (`raw (const|mut)`) of a deref of a pointer (`*ptr`) is now safe](https://github.com/rust-lang/rust/pull/129248)
* [Stabilize s390x inline assembly](https://github.com/rust-lang/rust/pull/131258)
* [Stabilize Arm64EC inline assembly](https://github.com/rust-lang/rust/pull/131781)
* [Lint against creating pointers to immediately dropped temporaries](https://github.com/rust-lang/rust/pull/128985)
* [Execute drop glue when unwinding in an `extern "C"` function](https://github.com/rust-lang/rust/pull/129582)

[§](#compiler-13)Compiler
-------------------------

* [Add `--print host-tuple` flag to print the host target tuple and affirm the “target tuple” terminology over “target triple”](https://github.com/rust-lang/rust/pull/125579)
* [Declaring functions with a calling convention not supported on the current target now triggers a hard error](https://github.com/rust-lang/rust/pull/129935)
* [Set up indirect access to external data for `loongarch64-unknown-linux-{musl,ohos}`](https://github.com/rust-lang/rust/pull/131583)
* [Enable XRay instrumentation for LoongArch Linux targets](https://github.com/rust-lang/rust/pull/131818)
* [Extend the `unexpected_cfgs` lint to also warn in external macros](https://github.com/rust-lang/rust/pull/132577)
* [Stabilize WebAssembly `multivalue`, `reference-types`, and `tail-call` target features](https://github.com/rust-lang/rust/pull/131080)
* [Added Tier 2 support for the `wasm32v1-none` target](https://github.com/rust-lang/rust/pull/131487)

[§](#libraries-15)Libraries
---------------------------

* [Implement `From<&mut {slice}>` for `Box/Rc/Arc<{slice}>`](https://github.com/rust-lang/rust/pull/129329)
* [Move `<float>::copysign`, `<float>::abs`, `<float>::signum` to `core`](https://github.com/rust-lang/rust/pull/131304)
* [Add `LowerExp` and `UpperExp` implementations to `NonZero`](https://github.com/rust-lang/rust/pull/131377)
* [Implement `FromStr` for `CString` and `TryFrom<CString>` for `String`](https://github.com/rust-lang/rust/pull/130608)
* [`std::os::darwin` has been made public](https://github.com/rust-lang/rust/pull/123723)

[§](#stabilized-apis-16)Stabilized APIs
---------------------------------------

* [`Ipv6Addr::is_unique_local`](https://doc.rust-lang.org/stable/core/net/struct.Ipv6Addr.html#method.is_unique_local)
* [`Ipv6Addr::is_unicast_link_local`](https://doc.rust-lang.org/stable/core/net/struct.Ipv6Addr.html#method.is_unicast_link_local)
* [`core::ptr::with_exposed_provenance`](https://doc.rust-lang.org/stable/core/ptr/fn.with_exposed_provenance.html)
* [`core::ptr::with_exposed_provenance_mut`](https://doc.rust-lang.org/stable/core/ptr/fn.with_exposed_provenance_mut.html)
* [`<ptr>::addr`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.addr)
* [`<ptr>::expose_provenance`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.expose_provenance)
* [`<ptr>::with_addr`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.with_addr)
* [`<ptr>::map_addr`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.map_addr)
* [`<int>::isqrt`](https://doc.rust-lang.org/stable/core/primitive.i32.html#method.isqrt)
* [`<int>::checked_isqrt`](https://doc.rust-lang.org/stable/core/primitive.i32.html#method.checked_isqrt)
* [`<uint>::isqrt`](https://doc.rust-lang.org/stable/core/primitive.u32.html#method.isqrt)
* [`NonZero::isqrt`](https://doc.rust-lang.org/stable/core/num/struct.NonZero.html#impl-NonZero%3Cu128%3E/method.isqrt)
* [`core::ptr::without_provenance`](https://doc.rust-lang.org/stable/core/ptr/fn.without_provenance.html)
* [`core::ptr::without_provenance_mut`](https://doc.rust-lang.org/stable/core/ptr/fn.without_provenance_mut.html)
* [`core::ptr::dangling`](https://doc.rust-lang.org/stable/core/ptr/fn.dangling.html)
* [`core::ptr::dangling_mut`](https://doc.rust-lang.org/stable/core/ptr/fn.dangling_mut.html)
* [`Pin::as_deref_mut`](https://doc.rust-lang.org/stable/core/pin/struct.Pin.html#method.as_deref_mut)

These APIs are now stable in const contexts

* [`AtomicBool::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicBool.html#method.from_ptr)
* [`AtomicPtr::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicPtr.html#method.from_ptr)
* [`AtomicU8::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicU8.html#method.from_ptr)
* [`AtomicU16::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicU16.html#method.from_ptr)
* [`AtomicU32::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicU32.html#method.from_ptr)
* [`AtomicU64::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicU64.html#method.from_ptr)
* [`AtomicUsize::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicUsize.html#method.from_ptr)
* [`AtomicI8::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicI8.html#method.from_ptr)
* [`AtomicI16::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicI16.html#method.from_ptr)
* [`AtomicI32::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicI32.html#method.from_ptr)
* [`AtomicI64::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicI64.html#method.from_ptr)
* [`AtomicIsize::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicIsize.html#method.from_ptr)
* [`<ptr>::is_null`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.is_null-1)
* [`<ptr>::as_ref`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.as_ref-1)
* [`<ptr>::as_mut`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.as_mut)
* [`Pin::new`](https://doc.rust-lang.org/stable/core/pin/struct.Pin.html#method.new)
* [`Pin::new_unchecked`](https://doc.rust-lang.org/stable/core/pin/struct.Pin.html#method.new_unchecked)
* [`Pin::get_ref`](https://doc.rust-lang.org/stable/core/pin/struct.Pin.html#method.get_ref)
* [`Pin::into_ref`](https://doc.rust-lang.org/stable/core/pin/struct.Pin.html#method.into_ref)
* [`Pin::get_mut`](https://doc.rust-lang.org/stable/core/pin/struct.Pin.html#method.get_mut)
* [`Pin::get_unchecked_mut`](https://doc.rust-lang.org/stable/core/pin/struct.Pin.html#method.get_unchecked_mut)
* [`Pin::static_ref`](https://doc.rust-lang.org/stable/core/pin/struct.Pin.html#method.static_ref)
* [`Pin::static_mut`](https://doc.rust-lang.org/stable/core/pin/struct.Pin.html#method.static_mut)

[§](#cargo-14)Cargo
-------------------

* [Stabilize MSRV-aware resolver config](https://github.com/rust-lang/cargo/pull/14639/)
* [Stabilize resolver v3](https://github.com/rust-lang/cargo/pull/14754/)

[§](#rustdoc-13)Rustdoc
-----------------------

* [rustdoc-search: improve type-driven search](https://github.com/rust-lang/rust/pull/127589)

[§](#compatibility-notes-16)Compatibility Notes
-----------------------------------------------

* [Enable by default the `LSX` target feature for LoongArch Linux targets](https://github.com/rust-lang/rust/pull/132140)
* [The unstable `-Zprofile` flag (“gcov-style” coverage instrumentation) has been removed.](https://github.com/rust-lang/rust/pull/131829) This does not affect the stable flags for coverage instrumentation (`-Cinstrument-coverage`) and profile-guided optimization (`-Cprofile-generate`, `-Cprofile-use`), which are unrelated and remain available.
* Support for the target named `wasm32-wasi` has been removed as the target is now named `wasm32-wasip1`. This completes the [transition](https://github.com/rust-lang/compiler-team/issues/607) [plan](https://github.com/rust-lang/compiler-team/issues/695) for this target following [the introduction of `wasm32-wasip1`](https://github.com/rust-lang/rust/pull/120468) in Rust 1.78. Compiler warnings on [use of `wasm32-wasi`](https://github.com/rust-lang/rust/pull/126662) introduced in Rust 1.81 are now gone as well as the target is removed.
* [The syntax `&pin (mut|const) T` is now parsed as a type which in theory could affect macro expansion results in some edge cases](https://github.com/rust-lang/rust/pull/130635#issuecomment-2375462821)
* [Legacy syntax for calling `std::arch` functions is no longer permitted to declare items or bodies (such as closures, inline consts, or async blocks).](https://github.com/rust-lang/rust/pull/130443#issuecomment-2445678945)
* [Declaring functions with a calling convention not supported on the current target now triggers a hard error](https://github.com/rust-lang/rust/pull/129935)
* [The next-generation trait solver is now enabled for coherence, fixing multiple soundness issues](https://github.com/rust-lang/rust/pull/130654)

[§](#version-1830-2024-11-28)Version 1.83.0 (2024-11-28)
========================================================

[§](#language-17)Language
-------------------------

* [Stabilize `&mut`, `*mut`, `&Cell`, and `*const Cell` in const.](https://github.com/rust-lang/rust/pull/129195)
* [Allow creating references to statics in `const` initializers.](https://github.com/rust-lang/rust/pull/129759)
* [Implement raw lifetimes and labels (`'r#ident`).](https://github.com/rust-lang/rust/pull/126452)
* [Define behavior when atomic and non-atomic reads race.](https://github.com/rust-lang/rust/pull/128778)
* [Non-exhaustive structs may now be empty.](https://github.com/rust-lang/rust/pull/128934)
* [Disallow implicit coercions from places of type `!`](https://github.com/rust-lang/rust/pull/129392)
* [`const extern` functions can now be defined for other calling conventions.](https://github.com/rust-lang/rust/pull/129753)
* [Stabilize `expr_2021` macro fragment specifier in all editions.](https://github.com/rust-lang/rust/pull/129972)
* [The `non_local_definitions` lint now fires on less code and warns by default.](https://github.com/rust-lang/rust/pull/127117)

[§](#compiler-14)Compiler
-------------------------

* [Deprecate unsound `-Csoft-float` flag.](https://github.com/rust-lang/rust/pull/129897)
* Add many new tier 3 targets:
  + [`aarch64_unknown_nto_qnx700`](https://github.com/rust-lang/rust/pull/127897)
  + [`arm64e-apple-tvos`](https://github.com/rust-lang/rust/pull/130614)
  + [`armv7-rtems-eabihf`](https://github.com/rust-lang/rust/pull/127021)
  + [`loongarch64-unknown-linux-ohos`](https://github.com/rust-lang/rust/pull/130750)
  + [`riscv32-wrs-vxworks` and `riscv64-wrs-vxworks`](https://github.com/rust-lang/rust/pull/130549)
  + [`riscv32{e|em|emc}-unknown-none-elf`](https://github.com/rust-lang/rust/pull/130555)
  + [`x86_64-unknown-hurd-gnu`](https://github.com/rust-lang/rust/pull/128345)
  + [`x86_64-unknown-trusty`](https://github.com/rust-lang/rust/pull/130453)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-16)Libraries
---------------------------

* [Implement `PartialEq` for `ExitCode`.](https://github.com/rust-lang/rust/pull/127633)
* [Document that `catch_unwind` can deal with foreign exceptions without UB, although the exact behavior is unspecified.](https://github.com/rust-lang/rust/pull/128321)
* [Implement `Default` for `HashMap`/`HashSet` iterators that don’t already have it.](https://github.com/rust-lang/rust/pull/128711)
* [Bump Unicode to version 16.0.0.](https://github.com/rust-lang/rust/pull/130183)
* [Change documentation of `ptr::add`/`sub` to not claim equivalence with `offset`.](https://github.com/rust-lang/rust/pull/130229)

[§](#stabilized-apis-17)Stabilized APIs
---------------------------------------

* [`BufRead::skip_until`](https://doc.rust-lang.org/stable/std/io/trait.BufRead.html#method.skip_until)
* [`ControlFlow::break_value`](https://doc.rust-lang.org/stable/core/ops/enum.ControlFlow.html#method.break_value)
* [`ControlFlow::continue_value`](https://doc.rust-lang.org/stable/core/ops/enum.ControlFlow.html#method.continue_value)
* [`ControlFlow::map_break`](https://doc.rust-lang.org/stable/core/ops/enum.ControlFlow.html#method.map_break)
* [`ControlFlow::map_continue`](https://doc.rust-lang.org/stable/core/ops/enum.ControlFlow.html#method.map_continue)
* [`DebugList::finish_non_exhaustive`](https://doc.rust-lang.org/stable/core/fmt/struct.DebugList.html#method.finish_non_exhaustive)
* [`DebugMap::finish_non_exhaustive`](https://doc.rust-lang.org/stable/core/fmt/struct.DebugMap.html#method.finish_non_exhaustive)
* [`DebugSet::finish_non_exhaustive`](https://doc.rust-lang.org/stable/core/fmt/struct.DebugSet.html#method.finish_non_exhaustive)
* [`DebugTuple::finish_non_exhaustive`](https://doc.rust-lang.org/stable/core/fmt/struct.DebugTuple.html#method.finish_non_exhaustive)
* [`ErrorKind::ArgumentListTooLong`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.ArgumentListTooLong)
* [`ErrorKind::Deadlock`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.Deadlock)
* [`ErrorKind::DirectoryNotEmpty`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.DirectoryNotEmpty)
* [`ErrorKind::ExecutableFileBusy`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.ExecutableFileBusy)
* [`ErrorKind::FileTooLarge`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.FileTooLarge)
* [`ErrorKind::HostUnreachable`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.HostUnreachable)
* [`ErrorKind::IsADirectory`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.IsADirectory)
* [`ErrorKind::NetworkDown`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.NetworkDown)
* [`ErrorKind::NetworkUnreachable`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.NetworkUnreachable)
* [`ErrorKind::NotADirectory`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.NotADirectory)
* [`ErrorKind::NotSeekable`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.NotSeekable)
* [`ErrorKind::ReadOnlyFilesystem`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.ReadOnlyFilesystem)
* [`ErrorKind::ResourceBusy`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.ResourceBusy)
* [`ErrorKind::StaleNetworkFileHandle`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.StaleNetworkFileHandle)
* [`ErrorKind::StorageFull`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.StorageFull)
* [`ErrorKind::TooManyLinks`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#variant.TooManyLinks)
* [`Option::get_or_insert_default`](https://doc.rust-lang.org/stable/core/option/enum.Option.html#method.get_or_insert_default)
* [`Waker::data`](https://doc.rust-lang.org/stable/core/task/struct.Waker.html#method.data)
* [`Waker::new`](https://doc.rust-lang.org/stable/core/task/struct.Waker.html#method.new)
* [`Waker::vtable`](https://doc.rust-lang.org/stable/core/task/struct.Waker.html#method.vtable)
* [`char::MIN`](https://doc.rust-lang.org/stable/core/primitive.char.html#associatedconstant.MIN)
* [`hash_map::Entry::insert_entry`](https://doc.rust-lang.org/stable/std/collections/hash_map/enum.Entry.html#method.insert_entry)
* [`hash_map::VacantEntry::insert_entry`](https://doc.rust-lang.org/stable/std/collections/hash_map/struct.VacantEntry.html#method.insert_entry)

These APIs are now stable in const contexts:

* [`Cell::into_inner`](https://doc.rust-lang.org/stable/core/cell/struct.Cell.html#method.into_inner)
* [`Duration::as_secs_f32`](https://doc.rust-lang.org/stable/core/time/struct.Duration.html#method.as_secs_f32)
* [`Duration::as_secs_f64`](https://doc.rust-lang.org/stable/core/time/struct.Duration.html#method.as_secs_f64)
* [`Duration::div_duration_f32`](https://doc.rust-lang.org/stable/core/time/struct.Duration.html#method.div_duration_f32)
* [`Duration::div_duration_f64`](https://doc.rust-lang.org/stable/core/time/struct.Duration.html#method.div_duration_f64)
* [`MaybeUninit::as_mut_ptr`](https://doc.rust-lang.org/stable/core/mem/union.MaybeUninit.html#method.as_mut_ptr)
* [`NonNull::as_mut`](https://doc.rust-lang.org/stable/core/ptr/struct.NonNull.html#method.as_mut)
* [`NonNull::copy_from`](https://doc.rust-lang.org/stable/core/ptr/struct.NonNull.html#method.copy_from)
* [`NonNull::copy_from_nonoverlapping`](https://doc.rust-lang.org/stable/core/ptr/struct.NonNull.html#method.copy_from_nonoverlapping)
* [`NonNull::copy_to`](https://doc.rust-lang.org/stable/core/ptr/struct.NonNull.html#method.copy_to)
* [`NonNull::copy_to_nonoverlapping`](https://doc.rust-lang.org/stable/core/ptr/struct.NonNull.html#method.copy_to_nonoverlapping)
* [`NonNull::slice_from_raw_parts`](https://doc.rust-lang.org/stable/core/ptr/struct.NonNull.html#method.slice_from_raw_parts)
* [`NonNull::write`](https://doc.rust-lang.org/stable/core/ptr/struct.NonNull.html#method.write)
* [`NonNull::write_bytes`](https://doc.rust-lang.org/stable/core/ptr/struct.NonNull.html#method.write_bytes)
* [`NonNull::write_unaligned`](https://doc.rust-lang.org/stable/core/ptr/struct.NonNull.html#method.write_unaligned)
* [`OnceCell::into_inner`](https://doc.rust-lang.org/stable/core/cell/struct.OnceCell.html#method.into_inner)
* [`Option::as_mut`](https://doc.rust-lang.org/stable/core/option/enum.Option.html#method.as_mut)
* [`Option::expect`](https://doc.rust-lang.org/stable/core/option/enum.Option.html#method.expect)
* [`Option::replace`](https://doc.rust-lang.org/stable/core/option/enum.Option.html#method.replace)
* [`Option::take`](https://doc.rust-lang.org/stable/core/option/enum.Option.html#method.take)
* [`Option::unwrap`](https://doc.rust-lang.org/stable/core/option/enum.Option.html#method.unwrap)
* [`Option::unwrap_unchecked`](https://doc.rust-lang.org/stable/core/option/enum.Option.html#method.unwrap_unchecked)
* [`Option::<&_>::copied`](https://doc.rust-lang.org/stable/core/option/enum.Option.html#method.copied)
* [`Option::<&mut _>::copied`](https://doc.rust-lang.org/stable/core/option/enum.Option.html#method.copied-1)
* [`Option::<Option<_>>::flatten`](https://doc.rust-lang.org/stable/core/option/enum.Option.html#method.flatten)
* [`Option::<Result<_, _>>::transpose`](https://doc.rust-lang.org/stable/core/option/enum.Option.html#method.transpose)
* [`RefCell::into_inner`](https://doc.rust-lang.org/stable/core/cell/struct.RefCell.html#method.into_inner)
* [`Result::as_mut`](https://doc.rust-lang.org/stable/core/result/enum.Result.html#method.as_mut)
* [`Result::<&_, _>::copied`](https://doc.rust-lang.org/stable/core/result/enum.Result.html#method.copied)
* [`Result::<&mut _, _>::copied`](https://doc.rust-lang.org/stable/core/result/enum.Result.html#method.copied-1)
* [`Result::<Option<_>, _>::transpose`](https://doc.rust-lang.org/stable/core/result/enum.Result.html#method.transpose)
* [`UnsafeCell::get_mut`](https://doc.rust-lang.org/stable/core/cell/struct.UnsafeCell.html#method.get_mut)
* [`UnsafeCell::into_inner`](https://doc.rust-lang.org/stable/core/cell/struct.UnsafeCell.html#method.into_inner)
* [`array::from_mut`](https://doc.rust-lang.org/stable/core/array/fn.from_mut.html)
* [`char::encode_utf8`](https://doc.rust-lang.org/stable/core/primitive.char.html#method.encode_utf8)
* [`{float}::classify`](https://doc.rust-lang.org/stable/core/primitive.f64.html#method.classify)
* [`{float}::is_finite`](https://doc.rust-lang.org/stable/core/primitive.f64.html#method.is_finite)
* [`{float}::is_infinite`](https://doc.rust-lang.org/stable/core/primitive.f64.html#method.is_infinite)
* [`{float}::is_nan`](https://doc.rust-lang.org/stable/core/primitive.f64.html#method.is_nan)
* [`{float}::is_normal`](https://doc.rust-lang.org/stable/core/primitive.f64.html#method.is_normal)
* [`{float}::is_sign_negative`](https://doc.rust-lang.org/stable/core/primitive.f64.html#method.is_sign_negative)
* [`{float}::is_sign_positive`](https://doc.rust-lang.org/stable/core/primitive.f64.html#method.is_sign_positive)
* [`{float}::is_subnormal`](https://doc.rust-lang.org/stable/core/primitive.f64.html#method.is_subnormal)
* [`{float}::from_bits`](https://doc.rust-lang.org/stable/core/primitive.f64.html#method.from_bits)
* [`{float}::from_be_bytes`](https://doc.rust-lang.org/stable/core/primitive.f64.html#method.from_be_bytes)
* [`{float}::from_le_bytes`](https://doc.rust-lang.org/stable/core/primitive.f64.html#method.from_le_bytes)
* [`{float}::from_ne_bytes`](https://doc.rust-lang.org/stable/core/primitive.f64.html#method.from_ne_bytes)
* [`{float}::to_bits`](https://doc.rust-lang.org/stable/core/primitive.f64.html#method.to_bits)
* [`{float}::to_be_bytes`](https://doc.rust-lang.org/stable/core/primitive.f64.html#method.to_be_bytes)
* [`{float}::to_le_bytes`](https://doc.rust-lang.org/stable/core/primitive.f64.html#method.to_le_bytes)
* [`{float}::to_ne_bytes`](https://doc.rust-lang.org/stable/core/primitive.f64.html#method.to_ne_bytes)
* [`mem::replace`](https://doc.rust-lang.org/stable/core/mem/fn.replace.html)
* [`ptr::replace`](https://doc.rust-lang.org/stable/core/ptr/fn.replace.html)
* [`ptr::slice_from_raw_parts_mut`](https://doc.rust-lang.org/stable/core/ptr/fn.slice_from_raw_parts_mut.html)
* [`ptr::write`](https://doc.rust-lang.org/stable/core/ptr/fn.write.html)
* [`ptr::write_unaligned`](https://doc.rust-lang.org/stable/core/ptr/fn.write_unaligned.html)
* [`<*const _>::copy_to`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.copy_to)
* [`<*const _>::copy_to_nonoverlapping`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.copy_to_nonoverlapping)
* [`<*mut _>::copy_from`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.copy_from)
* [`<*mut _>::copy_from_nonoverlapping`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.copy_from_nonoverlapping)
* [`<*mut _>::copy_to`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.copy_to-1)
* [`<*mut _>::copy_to_nonoverlapping`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.copy_to_nonoverlapping-1)
* [`<*mut _>::write`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.write)
* [`<*mut _>::write_bytes`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.write_bytes)
* [`<*mut _>::write_unaligned`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.write_unaligned)
* [`slice::from_mut`](https://doc.rust-lang.org/stable/core/slice/fn.from_mut.html)
* [`slice::from_raw_parts_mut`](https://doc.rust-lang.org/stable/core/slice/fn.from_raw_parts_mut.html)
* [`<[_]>::first_mut`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.first_mut)
* [`<[_]>::last_mut`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.last_mut)
* [`<[_]>::first_chunk_mut`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.first_chunk_mut)
* [`<[_]>::last_chunk_mut`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.last_chunk_mut)
* [`<[_]>::split_at_mut`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.split_at_mut)
* [`<[_]>::split_at_mut_checked`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.split_at_mut_checked)
* [`<[_]>::split_at_mut_unchecked`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.split_at_mut_unchecked)
* [`<[_]>::split_first_mut`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.split_first_mut)
* [`<[_]>::split_last_mut`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.split_last_mut)
* [`<[_]>::split_first_chunk_mut`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.split_first_chunk_mut)
* [`<[_]>::split_last_chunk_mut`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.split_last_chunk_mut)
* [`str::as_bytes_mut`](https://doc.rust-lang.org/stable/core/primitive.str.html#method.as_bytes_mut)
* [`str::as_mut_ptr`](https://doc.rust-lang.org/stable/core/primitive.str.html#method.as_mut_ptr)
* [`str::from_utf8_unchecked_mut`](https://doc.rust-lang.org/stable/core/str/fn.from_utf8_unchecked_mut.html)

[§](#cargo-15)Cargo
-------------------

* [Introduced a new `CARGO_MANIFEST_PATH` environment variable, similar to `CARGO_MANIFEST_DIR` but pointing directly to the manifest file.](https://github.com/rust-lang/cargo/pull/14404/)
* [Added `package.autolib` to the manifest, allowing `[lib]` auto-discovery to be disabled.](https://github.com/rust-lang/cargo/pull/14591/)
* [Declare support level for each crate in Cargo’s Charter / crate docs.](https://github.com/rust-lang/cargo/pull/14600/)
* [Declare new Intentional Artifacts as ‘small’ changes.](https://github.com/rust-lang/cargo/pull/14599/)

[§](#rustdoc-14)Rustdoc
-----------------------

* [The sidebar / hamburger menu table of contents now includes the `# headers` from the main item’s doc comment](https://github.com/rust-lang/rust/pull/120736). This is similar to a third-party feature provided by the rustdoc-search-enhancements browser extension.

[§](#compatibility-notes-17)Compatibility Notes
-----------------------------------------------

* [Warn against function pointers using unsupported ABI strings.](https://github.com/rust-lang/rust/pull/128784)
* [Check well-formedness of the source type’s signature in fn pointer casts.](https://github.com/rust-lang/rust/pull/129021) This partly closes a soundness hole that comes when casting a function item to function pointer
* [Use equality instead of subtyping when resolving type dependent paths.](https://github.com/rust-lang/rust/pull/129073)
* Linking on macOS now correctly includes Rust’s default deployment target. Due to a linker bug, you might have to pass `MACOSX_DEPLOYMENT_TARGET` or fix your `#[link]` attributes to point to the correct frameworks. See <https://github.com/rust-lang/rust/pull/129369>.
* [Rust will now correctly raise an error for `repr(Rust)` written on non-`struct`/`enum`/`union` items, since it previously did not have any effect.](https://github.com/rust-lang/rust/pull/129422)
* The future incompatibility lint `deprecated_cfg_attr_crate_type_name` [has been made into a hard error](https://github.com/rust-lang/rust/pull/129670). It was used to deny usage of `#![crate_type]` and `#![crate_name]` attributes in `#![cfg_attr]`, which required a hack in the compiler to be able to change the used crate type and crate name after cfg expansion.
  Users can use `--crate-type` instead of `#![cfg_attr(..., crate_type = "...")]` and `--crate-name` instead of `#![cfg_attr(..., crate_name = "...")]` when running `rustc`/`cargo rustc` on the command line.
  Use of those two attributes outside of `#![cfg_attr]` continue to be fully supported.
* Until now, paths into the sysroot were always prefixed with `/rustc/$hash` in diagnostics, codegen, backtrace, e.g.

  ```
  thread 'main' panicked at 'hello world', map-panic.rs:2:50
  stack backtrace:
     0: std::panicking::begin_panic
               at /rustc/a55dd71d5fb0ec5a6a3a9e8c27b2127ba491ce52/library/std/src/panicking.rs:616:12
     1: map_panic::main::{{closure}}
               at ./map-panic.rs:2:50
     2: core::option::Option<T>::map
               at /rustc/a55dd71d5fb0ec5a6a3a9e8c27b2127ba491ce52/library/core/src/option.rs:929:29
     3: map_panic::main
               at ./map-panic.rs:2:30
     4: core::ops::function::FnOnce::call_once
               at /rustc/a55dd71d5fb0ec5a6a3a9e8c27b2127ba491ce52/library/core/src/ops/function.rs:248:5
  note: Some details are omitted, run with `RUST_BACKTRACE=full` for a verbose backtrace.
  ```

  [RFC 3127 said](https://rust-lang.github.io/rfcs/3127-trim-paths.html#changing-handling-of-sysroot-path-in-rustc)

  > We want to change this behaviour such that, when `rust-src` source files can be discovered, the virtual path is discarded and therefore the local path will be embedded, unless there is a `--remap-path-prefix` that causes this local path to be remapped in the usual way.

  [#129687](https://github.com/rust-lang/rust/pull/129687) implements this behaviour, when `rust-src` is present at compile time, `rustc` replaces `/rustc/$hash` with a real path into the local `rust-src` component with best effort.
  To sanitize this, users must explicitly supply `--remap-path-prefix=<path to rust-src>=foo` or not have the `rust-src` component installed.
* The allow-by-default `missing_docs` lint used to disable itself when invoked through `rustc --test`/`cargo test`, resulting in `#[expect(missing_docs)]` emitting false positives due to the expectation being wrongly unfulfilled. This behavior [has now been removed](https://github.com/rust-lang/rust/pull/130025), which allows `#[expect(missing_docs)]` to be fulfilled in all scenarios, but will also report new `missing_docs` diagnostics for publicly reachable `#[cfg(test)]` items, [integration test](https://doc.rust-lang.org/cargo/reference/cargo-targets.html#integration-tests) crate-level documentation, and publicly reachable items in integration tests.
* [The `armv8r-none-eabihf` target now uses the Armv8-R required set of floating-point features.](https://github.com/rust-lang/rust/pull/130295)
* [Fix a soundness bug where rustc wouldn’t detect unconstrained higher-ranked lifetimes in a `dyn Trait`’s associated types that occur due to supertraits.](https://github.com/rust-lang/rust/pull/130367)
* [Update the minimum external LLVM version to 18.](https://github.com/rust-lang/rust/pull/130487)
* [Remove `aarch64-fuchsia` and `x86_64-fuchsia` target aliases in favor of `aarch64-unknown-fuchsia` and `x86_64-unknown-fuchsia` respectively.](https://github.com/rust-lang/rust/pull/130657)
* [The ABI-level exception class of a Rust panic is now encoded with native-endian bytes, so it is legible in hex dumps.](https://github.com/rust-lang/rust/pull/130897)
* [Visual Studio 2013 is no longer supported for MSVC targets.](https://github.com/rust-lang/rust/pull/131070)
* [The sysroot no longer contains the `std` dynamic library in its top-level `lib/` dir.](https://github.com/rust-lang/rust/pull/131188)

[§](#version-1820-2024-10-17)Version 1.82.0 (2024-10-17)
========================================================

[§](#language-18)Language
-------------------------

* [Don’t make statement nonterminals match pattern nonterminals](https://github.com/rust-lang/rust/pull/120221/)
* [Patterns matching empty types can now be omitted in common cases](https://github.com/rust-lang/rust/pull/122792)
* [Enforce supertrait outlives obligations when using trait impls](https://github.com/rust-lang/rust/pull/124336)
* [`addr_of(_mut)!` macros and the newly stabilized `&raw (const|mut)` are now safe to use with all static items](https://github.com/rust-lang/rust/pull/125834)
* [size\_of\_val\_raw: for length 0 this is safe to call](https://github.com/rust-lang/rust/pull/126152/)
* [Reorder trait bound modifiers *after* `for<...>` binder in trait bounds](https://github.com/rust-lang/rust/pull/127054/)
* [Stabilize `+ use<'lt>` opaque type precise capturing (RFC 3617)](https://github.com/rust-lang/rust/pull/127672)
* [Stabilize `&raw const` and `&raw mut` operators (RFC 2582)](https://github.com/rust-lang/rust/pull/127679)
* [Stabilize unsafe extern blocks (RFC 3484)](https://github.com/rust-lang/rust/pull/127921)
* [Stabilize nested field access in `offset_of!`](https://github.com/rust-lang/rust/pull/128284)
* [Do not require `T` to be live when dropping `[T; 0]`](https://github.com/rust-lang/rust/pull/128438)
* [Stabilize `const` operands in inline assembly](https://github.com/rust-lang/rust/pull/128570)
* [Stabilize floating-point arithmetic in `const fn`](https://github.com/rust-lang/rust/pull/128596)
* [Stabilize explicit opt-in to unsafe attributes](https://github.com/rust-lang/rust/pull/128771)
* [Document NaN bit patterns guarantees](https://github.com/rust-lang/rust/pull/129559)

[§](#compiler-15)Compiler
-------------------------

* [Promote riscv64gc-unknown-linux-musl to tier 2](https://github.com/rust-lang/rust/pull/122049)
* [Promote Mac Catalyst targets `aarch64-apple-ios-macabi` and `x86_64-apple-ios-macabi` to Tier 2, and ship them with rustup](https://github.com/rust-lang/rust/pull/126450)
* [Add tier 3 NuttX based targets for RISC-V and ARM](https://github.com/rust-lang/rust/pull/127755)
* [Add tier 3 powerpc-unknown-linux-muslspe target](https://github.com/rust-lang/rust/pull/127905)
* [Improved diagnostics to explain why a pattern is unreachable](https://github.com/rust-lang/rust/pull/128034)
* [The compiler now triggers the unreachable code warning properly for async functions that don’t return/are `-> !`](https://github.com/rust-lang/rust/pull/128443)
* [Promote `aarch64-apple-darwin` to Tier 1](https://github.com/rust-lang/rust/pull/128592)
* [Add Trusty OS target `aarch64-unknown-trusty` and `armv7-unknown-trusty` as tier 3 targets](https://github.com/rust-lang/rust/pull/129490)
* [Promote `wasm32-wasip2` to Tier 2.](https://github.com/rust-lang/rust/pull/126967/)

[§](#libraries-17)Libraries
---------------------------

* [Generalize `{Rc,Arc}::make_mut()` to `Path`, `OsStr`, and `CStr`.](https://github.com/rust-lang/rust/pull/126877)

[§](#stabilized-apis-18)Stabilized APIs
---------------------------------------

* [`std::thread::Builder::spawn_unchecked`](https://doc.rust-lang.org/stable/std/thread/struct.Builder.html#method.spawn_unchecked)
* [`std::str::CharIndices::offset`](https://doc.rust-lang.org/nightly/std/str/struct.CharIndices.html#method.offset)
* [`std::option::Option::is_none_or`](https://doc.rust-lang.org/nightly/std/option/enum.Option.html#method.is_none_or)
* [`[T]::is_sorted`](https://doc.rust-lang.org/nightly/std/primitive.slice.html#method.is_sorted)
* [`[T]::is_sorted_by`](https://doc.rust-lang.org/nightly/std/primitive.slice.html#method.is_sorted_by)
* [`[T]::is_sorted_by_key`](https://doc.rust-lang.org/nightly/std/primitive.slice.html#method.is_sorted_by_key)
* [`Iterator::is_sorted`](https://doc.rust-lang.org/nightly/std/iter/trait.Iterator.html#method.is_sorted)
* [`Iterator::is_sorted_by`](https://doc.rust-lang.org/nightly/std/iter/trait.Iterator.html#method.is_sorted_by)
* [`Iterator::is_sorted_by_key`](https://doc.rust-lang.org/nightly/std/iter/trait.Iterator.html#method.is_sorted_by_key)
* [`std::future::Ready::into_inner`](https://doc.rust-lang.org/nightly/std/future/struct.Ready.html#method.into_inner)
* [`std::iter::repeat_n`](https://doc.rust-lang.org/nightly/std/iter/fn.repeat_n.html)
* [`impl<T: Clone> DoubleEndedIterator for Take<Repeat<T>>`](https://doc.rust-lang.org/nightly/std/iter/struct.Take.html#impl-DoubleEndedIterator-for-Take%3CRepeat%3CT%3E%3E)
* [`impl<T: Clone> ExactSizeIterator for Take<Repeat<T>>`](https://doc.rust-lang.org/nightly/std/iter/struct.Take.html#impl-ExactSizeIterator-for-Take%3CRepeat%3CT%3E%3E)
* [`impl<T: Clone> ExactSizeIterator for Take<RepeatWith<T>>`](https://doc.rust-lang.org/nightly/std/iter/struct.Take.html#impl-ExactSizeIterator-for-Take%3CRepeatWith%3CF%3E%3E)
* [`impl Default for std::collections::binary_heap::Iter`](https://doc.rust-lang.org/nightly/std/collections/binary_heap/struct.Iter.html#impl-Default-for-Iter%3C'_,+T%3E)
* [`impl Default for std::collections::btree_map::RangeMut`](https://doc.rust-lang.org/nightly/std/collections/btree_map/struct.RangeMut.html#impl-Default-for-RangeMut%3C'_,+K,+V%3E)
* [`impl Default for std::collections::btree_map::ValuesMut`](https://doc.rust-lang.org/nightly/std/collections/btree_map/struct.ValuesMut.html#impl-Default-for-ValuesMut%3C'_,+K,+V%3E)
* [`impl Default for std::collections::vec_deque::Iter`](https://doc.rust-lang.org/nightly/std/collections/vec_deque/struct.Iter.html#impl-Default-for-Iter%3C'_,+T%3E)
* [`impl Default for std::collections::vec_deque::IterMut`](https://doc.rust-lang.org/nightly/std/collections/vec_deque/struct.IterMut.html#impl-Default-for-IterMut%3C'_,+T%3E)
* [`Rc<T>::new_uninit`](https://doc.rust-lang.org/nightly/std/rc/struct.Rc.html#method.new_uninit)
* [`Rc<MaybeUninit<T>>::assume_init`](https://doc.rust-lang.org/nightly/std/rc/struct.Rc.html#method.assume_init)
* [`Rc<[T]>::new_uninit_slice`](https://doc.rust-lang.org/nightly/std/rc/struct.Rc.html#method.new_uninit_slice)
* [`Rc<[MaybeUninit<T>]>::assume_init`](https://doc.rust-lang.org/nightly/std/rc/struct.Rc.html#method.assume_init-1)
* [`Arc<T>::new_uninit`](https://doc.rust-lang.org/nightly/std/sync/struct.Arc.html#method.new_uninit)
* [`Arc<MaybeUninit<T>>::assume_init`](https://doc.rust-lang.org/nightly/std/sync/struct.Arc.html#method.assume_init)
* [`Arc<[T]>::new_uninit_slice`](https://doc.rust-lang.org/nightly/std/sync/struct.Arc.html#method.new_uninit_slice)
* [`Arc<[MaybeUninit<T>]>::assume_init`](https://doc.rust-lang.org/nightly/std/sync/struct.Arc.html#method.assume_init-1)
* [`Box<T>::new_uninit`](https://doc.rust-lang.org/nightly/std/boxed/struct.Box.html#method.new_uninit)
* [`Box<MaybeUninit<T>>::assume_init`](https://doc.rust-lang.org/nightly/std/boxed/struct.Box.html#method.assume_init)
* [`Box<[T]>::new_uninit_slice`](https://doc.rust-lang.org/nightly/std/boxed/struct.Box.html#method.new_uninit_slice)
* [`Box<[MaybeUninit<T>]>::assume_init`](https://doc.rust-lang.org/nightly/std/boxed/struct.Box.html#method.assume_init-1)
* [`core::arch::x86_64::_bextri_u64`](https://doc.rust-lang.org/stable/core/arch/x86_64/fn._bextri_u64.html)
* [`core::arch::x86_64::_bextri_u32`](https://doc.rust-lang.org/stable/core/arch/x86_64/fn._bextri_u32.html)
* [`core::arch::x86::_mm_broadcastsi128_si256`](https://doc.rust-lang.org/stable/core/arch/x86/fn._mm_broadcastsi128_si256.html)
* [`core::arch::x86::_mm256_stream_load_si256`](https://doc.rust-lang.org/stable/core/arch/x86/fn._mm256_stream_load_si256.html)
* [`core::arch::x86::_tzcnt_u16`](https://doc.rust-lang.org/stable/core/arch/x86/fn._tzcnt_u16.html)
* [`core::arch::x86::_mm_extracti_si64`](https://doc.rust-lang.org/stable/core/arch/x86/fn._mm_extracti_si64.html)
* [`core::arch::x86::_mm_inserti_si64`](https://doc.rust-lang.org/stable/core/arch/x86/fn._mm_inserti_si64.html)
* [`core::arch::x86::_mm_storeu_si16`](https://doc.rust-lang.org/stable/core/arch/x86/fn._mm_storeu_si16.html)
* [`core::arch::x86::_mm_storeu_si32`](https://doc.rust-lang.org/stable/core/arch/x86/fn._mm_storeu_si32.html)
* [`core::arch::x86::_mm_storeu_si64`](https://doc.rust-lang.org/stable/core/arch/x86/fn._mm_storeu_si64.html)
* [`core::arch::x86::_mm_loadu_si16`](https://doc.rust-lang.org/stable/core/arch/x86/fn._mm_loadu_si16.html)
* [`core::arch::x86::_mm_loadu_si32`](https://doc.rust-lang.org/stable/core/arch/x86/fn._mm_loadu_si32.html)
* [`core::arch::wasm32::u8x16_relaxed_swizzle`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.u8x16_relaxed_swizzle.html)
* [`core::arch::wasm32::i8x16_relaxed_swizzle`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.i8x16_relaxed_swizzle.html)
* [`core::arch::wasm32::i32x4_relaxed_trunc_f32x4`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.i32x4_relaxed_trunc_f32x4.html)
* [`core::arch::wasm32::u32x4_relaxed_trunc_f32x4`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.u32x4_relaxed_trunc_f32x4.html)
* [`core::arch::wasm32::i32x4_relaxed_trunc_f64x2_zero`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.i32x4_relaxed_trunc_f64x2_zero.html)
* [`core::arch::wasm32::u32x4_relaxed_trunc_f64x2_zero`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.u32x4_relaxed_trunc_f64x2_zero.html)
* [`core::arch::wasm32::f32x4_relaxed_madd`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.f32x4_relaxed_madd.html)
* [`core::arch::wasm32::f32x4_relaxed_nmadd`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.f32x4_relaxed_nmadd.html)
* [`core::arch::wasm32::f64x2_relaxed_madd`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.f64x2_relaxed_madd.html)
* [`core::arch::wasm32::f64x2_relaxed_nmadd`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.f64x2_relaxed_nmadd.html)
* [`core::arch::wasm32::i8x16_relaxed_laneselect`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.i8x16_relaxed_laneselect.html)
* [`core::arch::wasm32::u8x16_relaxed_laneselect`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.u8x16_relaxed_laneselect.html)
* [`core::arch::wasm32::i16x8_relaxed_laneselect`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.i16x8_relaxed_laneselect.html)
* [`core::arch::wasm32::u16x8_relaxed_laneselect`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.u16x8_relaxed_laneselect.html)
* [`core::arch::wasm32::i32x4_relaxed_laneselect`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.i32x4_relaxed_laneselect.html)
* [`core::arch::wasm32::u32x4_relaxed_laneselect`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.u32x4_relaxed_laneselect.html)
* [`core::arch::wasm32::i64x2_relaxed_laneselect`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.i64x2_relaxed_laneselect.html)
* [`core::arch::wasm32::u64x2_relaxed_laneselect`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.u64x2_relaxed_laneselect.html)
* [`core::arch::wasm32::f32x4_relaxed_min`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.f32x4_relaxed_min.html)
* [`core::arch::wasm32::f32x4_relaxed_max`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.f32x4_relaxed_max.html)
* [`core::arch::wasm32::f64x2_relaxed_min`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.f64x2_relaxed_min.html)
* [`core::arch::wasm32::f64x2_relaxed_max`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.f64x2_relaxed_max.html)
* [`core::arch::wasm32::i16x8_relaxed_q15mulr`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.i16x8_relaxed_q15mulr.html)
* [`core::arch::wasm32::u16x8_relaxed_q15mulr`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.u16x8_relaxed_q15mulr.html)
* [`core::arch::wasm32::i16x8_relaxed_dot_i8x16_i7x16`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.i16x8_relaxed_dot_i8x16_i7x16.html)
* [`core::arch::wasm32::u16x8_relaxed_dot_i8x16_i7x16`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.u16x8_relaxed_dot_i8x16_i7x16.html)
* [`core::arch::wasm32::i32x4_relaxed_dot_i8x16_i7x16_add`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.i32x4_relaxed_dot_i8x16_i7x16_add.html)
* [`core::arch::wasm32::u32x4_relaxed_dot_i8x16_i7x16_add`](https://doc.rust-lang.org/nightly/core/arch/wasm32/fn.u32x4_relaxed_dot_i8x16_i7x16_add.html)

These APIs are now stable in const contexts:

* [`std::task::Waker::from_raw`](https://doc.rust-lang.org/nightly/std/task/struct.Waker.html#method.from_raw)
* [`std::task::Context::from_waker`](https://doc.rust-lang.org/nightly/std/task/struct.Context.html#method.from_waker)
* [`std::task::Context::waker`](https://doc.rust-lang.org/nightly/std/task/struct.Context.html#method.waker)
* [`{integer}::from_str_radix`](https://doc.rust-lang.org/nightly/std/primitive.u32.html#method.from_str_radix)
* [`std::num::ParseIntError::kind`](https://doc.rust-lang.org/nightly/std/num/struct.ParseIntError.html#method.kind)

[§](#cargo-16)Cargo
-------------------

* [feat: Add `info` cargo subcommand](https://github.com/rust-lang/cargo/pull/14141/)

[§](#compatibility-notes-18)Compatibility Notes
-----------------------------------------------

* We now [disallow setting some built-in cfgs via the command-line](https://github.com/rust-lang/rust/pull/126158) with the newly added [`explicit_builtin_cfgs_in_flags`](https://doc.rust-lang.org/rustc/lints/listing/deny-by-default.html#explicit-builtin-cfgs-in-flags) lint in order to prevent incoherent state, eg. `windows` cfg active but target is Linux based. The appropriate [`rustc` flag](https://doc.rust-lang.org/rustc/command-line-arguments.html) should be used instead.
* The standard library has a new implementation of `binary_search` which significantly improves performance ([#128254](https://github.com/rust-lang/rust/pull/128254)). However when a sorted slice has multiple values which compare equal, the new implementation may select a different value among the equal ones than the old implementation.
* [illumos/Solaris now sets `MSG_NOSIGNAL` when writing to sockets](https://github.com/rust-lang/rust/pull/128259). This avoids killing the process with SIGPIPE when writing to a closed socket, which matches the existing behavior on other UNIX targets.
* [Removes a problematic hack that always passed the –whole-archive linker flag for tests, which may cause linker errors for code accidentally relying on it.](https://github.com/rust-lang/rust/pull/128400)
* The WebAssembly target features `multivalue` and `reference-types` are now
  both enabled by default. These two features both have subtle changes implied
  for generated WebAssembly binaries. For the `multivalue` feature, WebAssembly
  target support has changed when upgrading to LLVM 19. Support for generating
  functions with multiple returns no longer works and
  `-Ctarget-feature=+multivalue` has a different meaning than it did in LLVM 18
  and prior. There is no longer any supported means to generate a module that has
  a function with multiple returns in WebAssembly from Rust source code. For the
  `reference-types` feature the encoding of immediates in the `call_indirect`, a
  commonly used instruction by the WebAssembly backend, has changed. Validators
  and parsers which don’t understand the `reference-types` proposal will no
  longer accept modules produced by LLVM due to this change in encoding of
  immediates. Additionally these features being enabled are encoded in the
  `target_features` custom section and may affect downstream tooling such as
  `wasm-opt` consuming the module. Generating a WebAssembly module that disables
  default features requires `-Zbuild-std` support from Cargo and more information
  can be found at
  [rust-lang/rust#128511](https://github.com/rust-lang/rust/pull/128511).
* [Rust now raises unsafety errors for union patterns in parameter-position](https://github.com/rust-lang/rust/pull/130531)

[§](#internal-changes-9)Internal Changes
----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Update to LLVM 19](https://github.com/rust-lang/rust/pull/127513)

[§](#version-1810-2024-09-05)Version 1.81.0 (2024-09-05)
========================================================

[§](#language-19)Language
-------------------------

* [Abort on uncaught panics in `extern "C"` functions.](https://github.com/rust-lang/rust/pull/116088/)
* [Fix ambiguous cases of multiple `&` in elided self lifetimes.](https://github.com/rust-lang/rust/pull/117967/)
* [Stabilize `#[expect]` for lints (RFC 2383),](https://github.com/rust-lang/rust/pull/120924/) like `#[allow]` with a warning if the lint is *not* fulfilled.
* [Change method resolution to constrain hidden types instead of rejecting method candidates.](https://github.com/rust-lang/rust/pull/123962/)
* [Bump `elided_lifetimes_in_associated_constant` to deny.](https://github.com/rust-lang/rust/pull/124211/)
* [`offset_from`: always allow pointers to point to the same address.](https://github.com/rust-lang/rust/pull/124921/)
* [Allow constraining opaque types during subtyping in the trait system.](https://github.com/rust-lang/rust/pull/125447/)
* [Allow constraining opaque types during various unsizing casts.](https://github.com/rust-lang/rust/pull/125610/)
* [Deny keyword lifetimes pre-expansion.](https://github.com/rust-lang/rust/pull/126762/)

[§](#compiler-16)Compiler
-------------------------

* [Make casts of pointers to trait objects stricter.](https://github.com/rust-lang/rust/pull/120248/)
* [Check alias args for well-formedness even if they have escaping bound vars.](https://github.com/rust-lang/rust/pull/123737/)
* [Deprecate no-op codegen option `-Cinline-threshold=...`.](https://github.com/rust-lang/rust/pull/124712/)
* [Re-implement a type-size based limit.](https://github.com/rust-lang/rust/pull/125507/)
* [Properly account for alignment in `transmute` size checks.](https://github.com/rust-lang/rust/pull/125740/)
* [Remove the `box_pointers` lint.](https://github.com/rust-lang/rust/pull/126018/)
* [Ensure the interpreter checks bool/char for validity when they are used in a cast.](https://github.com/rust-lang/rust/pull/126265/)
* [Improve coverage instrumentation for functions containing nested items.](https://github.com/rust-lang/rust/pull/127199/)
* Target changes:
  + [Add Tier 3 `no_std` Xtensa targets:](https://github.com/rust-lang/rust/pull/125141/) `xtensa-esp32-none-elf`, `xtensa-esp32s2-none-elf`, `xtensa-esp32s3-none-elf`
  + [Add Tier 3 `std` Xtensa targets:](https://github.com/rust-lang/rust/pull/126380/) `xtensa-esp32-espidf`, `xtensa-esp32s2-espidf`, `xtensa-esp32s3-espidf`
  + [Add Tier 3 i686 Redox OS target:](https://github.com/rust-lang/rust/pull/126192/) `i686-unknown-redox`
  + [Promote `arm64ec-pc-windows-msvc` to Tier 2.](https://github.com/rust-lang/rust/pull/126039/)
  + [Promote `loongarch64-unknown-linux-musl` to Tier 2 with host tools.](https://github.com/rust-lang/rust/pull/126298/)
  + [Enable full tools and profiler for LoongArch Linux targets.](https://github.com/rust-lang/rust/pull/127078/)
  + [Unconditionally warn on usage of `wasm32-wasi`.](https://github.com/rust-lang/rust/pull/126662/) (see compatibility note below)
  + Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more information on Rust’s tiered platform support.

[§](#libraries-18)Libraries
---------------------------

* [Split core’s `PanicInfo` and std’s `PanicInfo`.](https://github.com/rust-lang/rust/pull/115974/) (see compatibility note below)
* [Generalize `{Rc,Arc}::make_mut()` to unsized types.](https://github.com/rust-lang/rust/pull/116113/)
* [Replace sort implementations with stable `driftsort` and unstable `ipnsort`.](https://github.com/rust-lang/rust/pull/124032/) All `slice::sort*` and `slice::select_nth*` methods are expected to see significant performance improvements. See the [research project](https://github.com/Voultapher/sort-research-rs) for more details.
* [Document behavior of `create_dir_all` with respect to empty paths.](https://github.com/rust-lang/rust/pull/125112/)
* [Fix interleaved output in the default panic hook when multiple threads panic simultaneously.](https://github.com/rust-lang/rust/pull/127397/)
* Fix `Command`’s batch files argument escaping not working when file name has trailing whitespace or periods (CVE-2024-43402).

[§](#stabilized-apis-19)Stabilized APIs
---------------------------------------

* [`core::error`](https://doc.rust-lang.org/stable/core/error/index.html)
* [`hint::assert_unchecked`](https://doc.rust-lang.org/stable/core/hint/fn.assert_unchecked.html)
* [`fs::exists`](https://doc.rust-lang.org/stable/std/fs/fn.exists.html)
* [`AtomicBool::fetch_not`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicBool.html#method.fetch_not)
* [`Duration::abs_diff`](https://doc.rust-lang.org/stable/core/time/struct.Duration.html#method.abs_diff)
* [`IoSlice::advance`](https://doc.rust-lang.org/stable/std/io/struct.IoSlice.html#method.advance)
* [`IoSlice::advance_slices`](https://doc.rust-lang.org/stable/std/io/struct.IoSlice.html#method.advance_slices)
* [`IoSliceMut::advance`](https://doc.rust-lang.org/stable/std/io/struct.IoSliceMut.html#method.advance)
* [`IoSliceMut::advance_slices`](https://doc.rust-lang.org/stable/std/io/struct.IoSliceMut.html#method.advance_slices)
* [`PanicHookInfo`](https://doc.rust-lang.org/stable/std/panic/struct.PanicHookInfo.html)
* [`PanicInfo::message`](https://doc.rust-lang.org/stable/core/panic/struct.PanicInfo.html#method.message)
* [`PanicMessage`](https://doc.rust-lang.org/stable/core/panic/struct.PanicMessage.html)

These APIs are now stable in const contexts:

* [`char::from_u32_unchecked`](https://doc.rust-lang.org/stable/core/char/fn.from_u32_unchecked.html) (function)
* [`char::from_u32_unchecked`](https://doc.rust-lang.org/stable/core/primitive.char.html#method.from_u32_unchecked) (method)
* [`CStr::count_bytes`](https://doc.rust-lang.org/stable/core/ffi/c_str/struct.CStr.html#method.count_bytes)
* [`CStr::from_ptr`](https://doc.rust-lang.org/stable/core/ffi/c_str/struct.CStr.html#method.from_ptr)

[§](#cargo-17)Cargo
-------------------

* [Generated `.cargo_vcs_info.json` is always included, even when `--allow-dirty` is passed.](https://github.com/rust-lang/cargo/pull/13960/)
* [Disallow `package.license-file` and `package.readme` pointing to non-existent files during packaging.](https://github.com/rust-lang/cargo/pull/13921/)
* [Disallow passing `--release`/`--debug` flag along with the `--profile` flag.](https://github.com/rust-lang/cargo/pull/13971/)
* [Remove `lib.plugin` key support in `Cargo.toml`. Rust plugin support has been deprecated for four years and was removed in 1.75.0.](https://github.com/rust-lang/cargo/pull/13902/)

[§](#compatibility-notes-19)Compatibility Notes
-----------------------------------------------

* Usage of the `wasm32-wasi` target will now issue a compiler warning and request users switch to the `wasm32-wasip1` target instead. Both targets are the same, `wasm32-wasi` is only being renamed, and this [change to the WASI target](https://blog.rust-lang.org/2024/04/09/updates-to-rusts-wasi-targets.html) is being done to enable removing `wasm32-wasi` in January 2025.
* We have renamed `std::panic::PanicInfo` to `std::panic::PanicHookInfo`. The old name will continue to work as an alias, but will result in a deprecation warning starting in Rust 1.82.0.

  `core::panic::PanicInfo` will remain unchanged, however, as this is now a *different type*.

  The reason is that these types have different roles: `std::panic::PanicHookInfo` is the argument to the [panic hook](https://doc.rust-lang.org/stable/std/panic/fn.set_hook.html) in std context (where panics can have an arbitrary payload), while `core::panic::PanicInfo` is the argument to the [`#[panic_handler]`](https://doc.rust-lang.org/nomicon/panic-handler.html) in no\_std context (where panics always carry a formatted *message*). Separating these types allows us to add more useful methods to these types, such as `std::panic::PanicHookInfo::payload_as_str()` and `core::panic::PanicInfo::message()`.
* The new sort implementations may panic if a type’s implementation of [`Ord`](https://doc.rust-lang.org/std/cmp/trait.Ord.html) (or the given comparison function) does not implement a [total order](https://en.wikipedia.org/wiki/Total_order) as the trait requires. `Ord`’s supertraits (`PartialOrd`, `Eq`, and `PartialEq`) must also be consistent. The previous implementations would not “notice” any problem, but the new implementations have a good chance of detecting inconsistencies, throwing a panic rather than returning knowingly unsorted data.
* [In very rare cases, a change in the internal evaluation order of the trait
  solver may result in new fatal overflow errors.](https://github.com/rust-lang/rust/pull/126128)

[§](#internal-changes-10)Internal Changes
-----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Add a Rust-for-Linux `auto` CI job to check kernel builds.](https://github.com/rust-lang/rust/pull/125209/)

[§](#version-1801-2024-08-08)Version 1.80.1 (2024-08-08)
========================================================

* [Fix miscompilation in the jump threading MIR optimization when comparing floats](https://github.com/rust-lang/rust/pull/128271)
* [Revert changes to the `dead_code` lint from 1.80.0](https://github.com/rust-lang/rust/pull/128618)

[§](#version-1800-2024-07-25)Version 1.80.0 (2024-07-25)
========================================================

[§](#language-20)Language
-------------------------

* [Document maximum allocation size](https://github.com/rust-lang/rust/pull/116675/)
* [Allow zero-byte offsets and ZST read/writes on arbitrary pointers](https://github.com/rust-lang/rust/pull/117329/)
* [Support C23’s variadics without a named parameter](https://github.com/rust-lang/rust/pull/124048/)
* [Stabilize `exclusive_range_pattern` feature](https://github.com/rust-lang/rust/pull/124459/)
* [Guarantee layout and ABI of `Result` in some scenarios](https://github.com/rust-lang/rust/pull/124870)

[§](#compiler-17)Compiler
-------------------------

* [Update cc crate to v1.0.97 allowing additional spectre mitigations on MSVC targets](https://github.com/rust-lang/rust/pull/124892/)
* [Allow field reordering on types marked `repr(packed(1))`](https://github.com/rust-lang/rust/pull/125360/)
* [Add a lint against never type fallback affecting unsafe code](https://github.com/rust-lang/rust/pull/123939/)
* [Disallow cast with trailing braced macro in let-else](https://github.com/rust-lang/rust/pull/125049/)
* [Expand `for_loops_over_fallibles` lint to lint on fallibles behind references.](https://github.com/rust-lang/rust/pull/125156/)
* [self-contained linker: retry linking without `-fuse-ld=lld` on CCs that don’t support it](https://github.com/rust-lang/rust/pull/125417/)
* [Do not parse CVarArgs (`...`) as a type in trait bounds](https://github.com/rust-lang/rust/pull/125863/)
* Improvements to LLDB formatting [#124458](https://github.com/rust-lang/rust/pull/124458) [#124500](https://github.com/rust-lang/rust/pull/124500)
* [For the wasm32-wasip2 target default to PIC and do not use `-fuse-ld=lld`](https://github.com/rust-lang/rust/pull/124858/)
* [Add x86\_64-unknown-linux-none as a tier 3 target](https://github.com/rust-lang/rust/pull/125023/)
* [Lint on `foo.into_iter()` resolving to `&Box<[T]>: IntoIterator`](https://github.com/rust-lang/rust/pull/124097/)

[§](#libraries-19)Libraries
---------------------------

* [Add `size_of` and `size_of_val` and `align_of` and `align_of_val` to the prelude](https://github.com/rust-lang/rust/pull/123168/)
* [Abort a process when FD ownership is violated](https://github.com/rust-lang/rust/pull/124210/)
* [io::Write::write\_fmt: panic if the formatter fails when the stream does not fail](https://github.com/rust-lang/rust/pull/125012/)
* [Panic if `PathBuf::set_extension` would add a path separator](https://github.com/rust-lang/rust/pull/125070/)
* [Add assert\_unsafe\_precondition to unchecked\_{add,sub,neg,mul,shl,shr} methods](https://github.com/rust-lang/rust/pull/121571/)
* [Update `c_char` on AIX to use the correct type](https://github.com/rust-lang/rust/pull/122986/)
* [`offset_of!` no longer returns a temporary](https://github.com/rust-lang/rust/pull/124484/)
* [Handle sigma in `str.to_lowercase` correctly](https://github.com/rust-lang/rust/pull/124773/)
* [Raise `DEFAULT_MIN_STACK_SIZE` to at least 64KiB](https://github.com/rust-lang/rust/pull/126059/)

[§](#stabilized-apis-20)Stabilized APIs
---------------------------------------

* [`impl Default for Rc<CStr>`](https://doc.rust-lang.org/beta/alloc/rc/struct.Rc.html#impl-Default-for-Rc%3CCStr%3E)
* [`impl Default for Rc<str>`](https://doc.rust-lang.org/beta/alloc/rc/struct.Rc.html#impl-Default-for-Rc%3Cstr%3E)
* [`impl Default for Rc<[T]>`](https://doc.rust-lang.org/beta/alloc/rc/struct.Rc.html#impl-Default-for-Rc%3C%5BT%5D%3E)
* [`impl Default for Arc<str>`](https://doc.rust-lang.org/beta/alloc/sync/struct.Arc.html#impl-Default-for-Arc%3Cstr%3E)
* [`impl Default for Arc<CStr>`](https://doc.rust-lang.org/beta/alloc/sync/struct.Arc.html#impl-Default-for-Arc%3CCStr%3E)
* [`impl Default for Arc<[T]>`](https://doc.rust-lang.org/beta/alloc/sync/struct.Arc.html#impl-Default-for-Arc%3C%5BT%5D%3E)
* [`impl IntoIterator for Box<[T]>`](https://doc.rust-lang.org/beta/alloc/boxed/struct.Box.html#impl-IntoIterator-for-Box%3C%5BI%5D,+A%3E)
* [`impl FromIterator<String> for Box<str>`](https://doc.rust-lang.org/beta/alloc/boxed/struct.Box.html#impl-FromIterator%3CString%3E-for-Box%3Cstr%3E)
* [`impl FromIterator<char> for Box<str>`](https://doc.rust-lang.org/beta/alloc/boxed/struct.Box.html#impl-FromIterator%3Cchar%3E-for-Box%3Cstr%3E)
* [`LazyCell`](https://doc.rust-lang.org/beta/core/cell/struct.LazyCell.html)
* [`LazyLock`](https://doc.rust-lang.org/beta/std/sync/struct.LazyLock.html)
* [`Duration::div_duration_f32`](https://doc.rust-lang.org/beta/std/time/struct.Duration.html#method.div_duration_f32)
* [`Duration::div_duration_f64`](https://doc.rust-lang.org/beta/std/time/struct.Duration.html#method.div_duration_f64)
* [`Option::take_if`](https://doc.rust-lang.org/beta/std/option/enum.Option.html#method.take_if)
* [`Seek::seek_relative`](https://doc.rust-lang.org/beta/std/io/trait.Seek.html#method.seek_relative)
* [`BinaryHeap::as_slice`](https://doc.rust-lang.org/beta/std/collections/struct.BinaryHeap.html#method.as_slice)
* [`NonNull::offset`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.offset)
* [`NonNull::byte_offset`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.byte_offset)
* [`NonNull::add`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.add)
* [`NonNull::byte_add`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.byte_add)
* [`NonNull::sub`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.sub)
* [`NonNull::byte_sub`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.byte_sub)
* [`NonNull::offset_from`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.offset_from)
* [`NonNull::byte_offset_from`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.byte_offset_from)
* [`NonNull::read`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.read)
* [`NonNull::read_volatile`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.read_volatile)
* [`NonNull::read_unaligned`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.read_unaligned)
* [`NonNull::write`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.write)
* [`NonNull::write_volatile`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.write_volatile)
* [`NonNull::write_unaligned`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.write_unaligned)
* [`NonNull::write_bytes`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.write_bytes)
* [`NonNull::copy_to`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.copy_to)
* [`NonNull::copy_to_nonoverlapping`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.copy_to_nonoverlapping)
* [`NonNull::copy_from`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.copy_from)
* [`NonNull::copy_from_nonoverlapping`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.copy_from_nonoverlapping)
* [`NonNull::replace`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.replace)
* [`NonNull::swap`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.swap)
* [`NonNull::drop_in_place`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.drop_in_place)
* [`NonNull::align_offset`](https://doc.rust-lang.org/beta/std/ptr/struct.NonNull.html#method.align_offset)
* [`<[T]>::split_at_checked`](https://doc.rust-lang.org/beta/std/primitive.slice.html#method.split_at_checked)
* [`<[T]>::split_at_mut_checked`](https://doc.rust-lang.org/beta/std/primitive.slice.html#method.split_at_mut_checked)
* [`str::split_at_checked`](https://doc.rust-lang.org/beta/std/primitive.str.html#method.split_at_checked)
* [`str::split_at_mut_checked`](https://doc.rust-lang.org/beta/std/primitive.str.html#method.split_at_mut_checked)
* [`str::trim_ascii`](https://doc.rust-lang.org/beta/std/primitive.str.html#method.trim_ascii)
* [`str::trim_ascii_start`](https://doc.rust-lang.org/beta/std/primitive.str.html#method.trim_ascii_start)
* [`str::trim_ascii_end`](https://doc.rust-lang.org/beta/std/primitive.str.html#method.trim_ascii_end)
* [`<[u8]>::trim_ascii`](https://doc.rust-lang.org/beta/core/primitive.slice.html#method.trim_ascii)
* [`<[u8]>::trim_ascii_start`](https://doc.rust-lang.org/beta/core/primitive.slice.html#method.trim_ascii_start)
* [`<[u8]>::trim_ascii_end`](https://doc.rust-lang.org/beta/core/primitive.slice.html#method.trim_ascii_end)
* [`Ipv4Addr::BITS`](https://doc.rust-lang.org/beta/core/net/struct.Ipv4Addr.html#associatedconstant.BITS)
* [`Ipv4Addr::to_bits`](https://doc.rust-lang.org/beta/core/net/struct.Ipv4Addr.html#method.to_bits)
* [`Ipv4Addr::from_bits`](https://doc.rust-lang.org/beta/core/net/struct.Ipv4Addr.html#method.from_bits)
* [`Ipv6Addr::BITS`](https://doc.rust-lang.org/beta/core/net/struct.Ipv6Addr.html#associatedconstant.BITS)
* [`Ipv6Addr::to_bits`](https://doc.rust-lang.org/beta/core/net/struct.Ipv6Addr.html#method.to_bits)
* [`Ipv6Addr::from_bits`](https://doc.rust-lang.org/beta/core/net/struct.Ipv6Addr.html#method.from_bits)
* [`Vec::<[T; N]>::into_flattened`](https://doc.rust-lang.org/beta/alloc/vec/struct.Vec.html#method.into_flattened)
* [`<[[T; N]]>::as_flattened`](https://doc.rust-lang.org/beta/core/primitive.slice.html#method.as_flattened)
* [`<[[T; N]]>::as_flattened_mut`](https://doc.rust-lang.org/beta/core/primitive.slice.html#method.as_flattened_mut)

These APIs are now stable in const contexts:

* [`<[T]>::last_chunk`](https://doc.rust-lang.org/beta/core/primitive.slice.html#method.last_chunk)
* [`BinaryHeap::new`](https://doc.rust-lang.org/beta/std/collections/struct.BinaryHeap.html#method.new)

[§](#cargo-18)Cargo
-------------------

* [Stabilize `-Zcheck-cfg` as always enabled](https://github.com/rust-lang/cargo/pull/13571/)
* [Warn, rather than fail publish, if a target is excluded](https://github.com/rust-lang/cargo/pull/13713/)
* [Add special `check-cfg` lint config for the `unexpected_cfgs` lint](https://github.com/rust-lang/cargo/pull/13913/)
* [Stabilize `cargo update --precise <yanked>`](https://github.com/rust-lang/cargo/pull/13974/)
* [Don’t change file permissions on `Cargo.toml` when using `cargo add`](https://github.com/rust-lang/cargo/pull/13898/)
* [Support using `cargo fix` on IPv6-only networks](https://github.com/rust-lang/cargo/pull/13907/)

[§](#rustdoc-15)Rustdoc
-----------------------

* [Allow searching for references](https://github.com/rust-lang/rust/pull/124148/)
* [Stabilize `custom_code_classes_in_docs` feature](https://github.com/rust-lang/rust/pull/124577/)
* [fix: In cross-crate scenarios show enum variants on type aliases of enums](https://github.com/rust-lang/rust/pull/125300/)

[§](#compatibility-notes-20)Compatibility Notes
-----------------------------------------------

* [rustfmt estimates line lengths differently when using non-ascii characters](https://github.com/rust-lang/rustfmt/issues/6203)
* [Type aliases are now handled correctly in orphan check](https://github.com/rust-lang/rust/pull/117164/)
* [Allow instructing rustdoc to read from stdin via `-`](https://github.com/rust-lang/rust/pull/124611/)
* [`std::env::{set_var, remove_var}` can no longer be converted to safe function pointers and no longer implement the `Fn` family of traits](https://github.com/rust-lang/rust/pull/124636)
* [Warn (or error) when `Self` constructor from outer item is referenced in inner nested item](https://github.com/rust-lang/rust/pull/124187/)
* [Turn `indirect_structural_match` and `pointer_structural_match` lints into hard errors](https://github.com/rust-lang/rust/pull/124661/)
* [Make `where_clause_object_safety` lint a regular object safety violation](https://github.com/rust-lang/rust/pull/125380/)
* [Turn `proc_macro_back_compat` lint into a hard error.](https://github.com/rust-lang/rust/pull/125596/)
* [Detect unused structs even when implementing private traits](https://github.com/rust-lang/rust/pull/122382/)
* [`std::sync::ReentrantLockGuard<T>` is no longer `Sync` if `T: !Sync`](https://github.com/rust-lang/rust/pull/125527) which means [`std::io::StdoutLock` and `std::io::StderrLock` are no longer Sync](https://github.com/rust-lang/rust/issues/127340)
* [Type inference will fail in some cases due to new implementations of `FromIterator for Box<str>`.](https://github.com/rust-lang/rust/pull/99969/)
  Notably, this breaks versions of the `time` crate before 0.3.35, due to no longer inferring the implementation for `Box<[_]>`.

[§](#internal-changes-11)Internal Changes
-----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* Misc improvements to size of generated html by rustdoc e.g. [#124738](https://github.com/rust-lang/rust/pull/124738/) and [#123734](https://github.com/rust-lang/rust/pull/123734/)
* [MSVC targets no longer depend on libc](https://github.com/rust-lang/rust/pull/124050/)

[§](#version-1790-2024-06-13)Version 1.79.0 (2024-06-13)
========================================================

[§](#language-21)Language
-------------------------

* [Stabilize inline `const {}` expressions.](https://github.com/rust-lang/rust/pull/104087/)
* [Prevent opaque types being instantiated twice with different regions within the same function.](https://github.com/rust-lang/rust/pull/116935/)
* [Stabilize WebAssembly target features that are in phase 4 and 5.](https://github.com/rust-lang/rust/pull/117457/)
* [Add the `redundant_lifetimes` lint to detect lifetimes which are semantically redundant.](https://github.com/rust-lang/rust/pull/118391/)
* [Stabilize the `unnameable_types` lint for public types that can’t be named.](https://github.com/rust-lang/rust/pull/120144/)
* [Enable debuginfo in macros, and stabilize `-C collapse-macro-debuginfo` and `#[collapse_debuginfo]`.](https://github.com/rust-lang/rust/pull/120845/)
* [Propagate temporary lifetime extension into `if` and `match` expressions.](https://github.com/rust-lang/rust/pull/121346/)
* [Restrict promotion of `const fn` calls.](https://github.com/rust-lang/rust/pull/121557/)
* [Warn against refining impls of crate-private traits with `refining_impl_trait` lint.](https://github.com/rust-lang/rust/pull/121720/)
* [Stabilize associated type bounds (RFC 2289).](https://github.com/rust-lang/rust/pull/122055/)
* [Stabilize importing `main` from other modules or crates.](https://github.com/rust-lang/rust/pull/122060/)
* [Check return types of function types for well-formedness](https://github.com/rust-lang/rust/pull/115538)
* [Rework `impl Trait` lifetime inference](https://github.com/rust-lang/rust/pull/116891/)
* [Change inductive trait solver cycles to be ambiguous](https://github.com/rust-lang/rust/pull/122791)

[§](#compiler-18)Compiler
-------------------------

* [Define `-C strip` to only affect binaries, not artifacts like `.pdb`.](https://github.com/rust-lang/rust/pull/115120/)
* [Stabilize `-Crelro-level` for controlling runtime link hardening.](https://github.com/rust-lang/rust/pull/121694/)
* [Stabilize checking of `cfg` names and values at compile-time with `--check-cfg`.](https://github.com/rust-lang/rust/pull/123501/)
  *Note that this only stabilizes the compiler part, the Cargo part is still unstable in this release.*
* [Add `aarch64-apple-visionos` and `aarch64-apple-visionos-sim` tier 3 targets.](https://github.com/rust-lang/rust/pull/121419/)
* [Add `riscv32ima-unknown-none-elf` tier 3 target.](https://github.com/rust-lang/rust/pull/122696/)
* [Promote several Windows targets to tier 2](https://github.com/rust-lang/rust/pull/121712): `aarch64-pc-windows-gnullvm`, `i686-pc-windows-gnullvm`, and `x86_64-pc-windows-gnullvm`.

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-20)Libraries
---------------------------

* [Implement `FromIterator` for `(impl Default + Extend, impl Default + Extend)`.](https://github.com/rust-lang/rust/pull/107462/)
* [Implement `{Div,Rem}Assign<NonZero<X>>` on `X`.](https://github.com/rust-lang/rust/pull/121952/)
* [Document overrides of `clone_from()` in core/std.](https://github.com/rust-lang/rust/pull/122201/)
* [Link MSVC default lib in core.](https://github.com/rust-lang/rust/pull/122268/)
* [Caution against using `transmute` between pointers and integers.](https://github.com/rust-lang/rust/pull/122379/)
* [Enable frame pointers for the standard library.](https://github.com/rust-lang/rust/pull/122646/)

[§](#stabilized-apis-21)Stabilized APIs
---------------------------------------

* [`{integer}::unchecked_add`](https://doc.rust-lang.org/stable/core/primitive.i32.html#method.unchecked_add)
* [`{integer}::unchecked_mul`](https://doc.rust-lang.org/stable/core/primitive.i32.html#method.unchecked_mul)
* [`{integer}::unchecked_sub`](https://doc.rust-lang.org/stable/core/primitive.i32.html#method.unchecked_sub)
* [`<[T]>::split_at_unchecked`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.split_at_unchecked)
* [`<[T]>::split_at_mut_unchecked`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.split_at_mut_unchecked)
* [`<[u8]>::utf8_chunks`](https://doc.rust-lang.org/stable/core/primitive.slice.html#method.utf8_chunks)
* [`str::Utf8Chunks`](https://doc.rust-lang.org/stable/core/str/struct.Utf8Chunks.html)
* [`str::Utf8Chunk`](https://doc.rust-lang.org/stable/core/str/struct.Utf8Chunk.html)
* [`<*const T>::is_aligned`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.is_aligned)
* [`<*mut T>::is_aligned`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.is_aligned-1)
* [`NonNull::is_aligned`](https://doc.rust-lang.org/stable/core/ptr/struct.NonNull.html#method.is_aligned)
* [`<*const [T]>::len`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.len)
* [`<*mut [T]>::len`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.len-1)
* [`<*const [T]>::is_empty`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.is_empty)
* [`<*mut [T]>::is_empty`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.is_empty-1)
* [`NonNull::<[T]>::is_empty`](https://doc.rust-lang.org/stable/core/ptr/struct.NonNull.html#method.is_empty)
* [`CStr::count_bytes`](https://doc.rust-lang.org/stable/core/ffi/c_str/struct.CStr.html#method.count_bytes)
* [`io::Error::downcast`](https://doc.rust-lang.org/stable/std/io/struct.Error.html#method.downcast)
* [`num::NonZero<T>`](https://doc.rust-lang.org/stable/core/num/struct.NonZero.html)
* [`path::absolute`](https://doc.rust-lang.org/stable/std/path/fn.absolute.html)
* [`proc_macro::Literal::byte_character`](https://doc.rust-lang.org/stable/proc_macro/struct.Literal.html#method.byte_character)
* [`proc_macro::Literal::c_string`](https://doc.rust-lang.org/stable/proc_macro/struct.Literal.html#method.c_string)

These APIs are now stable in const contexts:

* [`Atomic*::into_inner`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicUsize.html#method.into_inner)
* [`io::Cursor::new`](https://doc.rust-lang.org/stable/std/io/struct.Cursor.html#method.new)
* [`io::Cursor::get_ref`](https://doc.rust-lang.org/stable/std/io/struct.Cursor.html#method.get_ref)
* [`io::Cursor::position`](https://doc.rust-lang.org/stable/std/io/struct.Cursor.html#method.position)
* [`io::empty`](https://doc.rust-lang.org/stable/std/io/fn.empty.html)
* [`io::repeat`](https://doc.rust-lang.org/stable/std/io/fn.repeat.html)
* [`io::sink`](https://doc.rust-lang.org/stable/std/io/fn.sink.html)
* [`panic::Location::caller`](https://doc.rust-lang.org/stable/std/panic/struct.Location.html#method.caller)
* [`panic::Location::file`](https://doc.rust-lang.org/stable/std/panic/struct.Location.html#method.file)
* [`panic::Location::line`](https://doc.rust-lang.org/stable/std/panic/struct.Location.html#method.line)
* [`panic::Location::column`](https://doc.rust-lang.org/stable/std/panic/struct.Location.html#method.column)

[§](#cargo-19)Cargo
-------------------

* [Prevent dashes in `lib.name`, always normalizing to `_`.](https://github.com/rust-lang/cargo/pull/12783/)
* [Stabilize MSRV-aware version requirement selection in `cargo add`.](https://github.com/rust-lang/cargo/pull/13608/)
* [Switch to using `gitoxide` by default for listing files.](https://github.com/rust-lang/cargo/pull/13696/)

[§](#rustdoc-16)Rustdoc
-----------------------

* [Always display stability version even if it’s the same as the containing item.](https://github.com/rust-lang/rust/pull/118441/)
* [Show a single search result for items with multiple paths.](https://github.com/rust-lang/rust/pull/119912/)
* [Support typing `/` in docs to begin a search.](https://github.com/rust-lang/rust/pull/123355/)

[§](#misc)Misc
--------------

[§](#compatibility-notes-21)Compatibility Notes
-----------------------------------------------

* [Update the minimum external LLVM to 17.](https://github.com/rust-lang/rust/pull/122649/)
* [`RustcEncodable` and `RustcDecodable` are soft-destabilized, to be removed
  from the prelude in next edition.](https://github.com/rust-lang/rust/pull/116016/)
* [The `wasm_c_abi` future-incompatibility lint will warn about use of the
  non-spec-compliant C ABI.](https://github.com/rust-lang/rust/pull/117918/)
  Use `wasm-bindgen v0.2.88` to generate forward-compatible bindings.
* [Check return types of function types for well-formedness](https://github.com/rust-lang/rust/pull/115538)

[§](#version-1780-2024-05-02)Version 1.78.0 (2024-05-02)
========================================================

[§](#language-22)Language
-------------------------

* [Stabilize `#[cfg(target_abi = ...)]`](https://github.com/rust-lang/rust/pull/119590/)
* [Stabilize the `#[diagnostic]` namespace and `#[diagnostic::on_unimplemented]` attribute](https://github.com/rust-lang/rust/pull/119888/)
* [Make async-fn-in-trait implementable with concrete signatures](https://github.com/rust-lang/rust/pull/120103/)
* [Make matching on NaN a hard error, and remove the rest of `illegal_floating_point_literal_pattern`](https://github.com/rust-lang/rust/pull/116284/)
* [static mut: allow mutable reference to arbitrary types, not just slices and arrays](https://github.com/rust-lang/rust/pull/117614/)
* [Extend `invalid_reference_casting` to include references casting to bigger memory layout](https://github.com/rust-lang/rust/pull/118983/)
* [Add `non_contiguous_range_endpoints` lint for singleton gaps after exclusive ranges](https://github.com/rust-lang/rust/pull/118879/)
* [Add `wasm_c_abi` lint for use of older wasm-bindgen versions](https://github.com/rust-lang/rust/pull/117918/)
  This lint currently only works when using Cargo.
* [Update `indirect_structural_match` and `pointer_structural_match` lints to match RFC](https://github.com/rust-lang/rust/pull/120423/)
* [Make non-`PartialEq`-typed consts as patterns a hard error](https://github.com/rust-lang/rust/pull/120805/)
* [Split `refining_impl_trait` lint into `_reachable`, `_internal` variants](https://github.com/rust-lang/rust/pull/121720/)
* [Remove unnecessary type inference when using associated types inside of higher ranked `where`-bounds](https://github.com/rust-lang/rust/pull/119849)
* [Weaken eager detection of cyclic types during type inference](https://github.com/rust-lang/rust/pull/119989)
* [`trait Trait: Auto {}`: allow upcasting from `dyn Trait` to `dyn Trait + Auto`](https://github.com/rust-lang/rust/pull/119338)

[§](#compiler-19)Compiler
-------------------------

* [Made `INVALID_DOC_ATTRIBUTES` lint deny by default](https://github.com/rust-lang/rust/pull/111505/)
* [Increase accuracy of redundant `use` checking](https://github.com/rust-lang/rust/pull/117772/)
* [Suggest moving definition if non-found macro\_rules! is defined later](https://github.com/rust-lang/rust/pull/121130/)
* [Lower transmutes from int to pointer type as gep on null](https://github.com/rust-lang/rust/pull/121282/)

Target changes:

* [Windows tier 1 targets now require at least Windows 10](https://github.com/rust-lang/rust/pull/115141/)
  + [Enable CMPXCHG16B, SSE3, SAHF/LAHF and 128-bit Atomics in tier 1 Windows](https://github.com/rust-lang/rust/pull/120820/)
* [Add `wasm32-wasip1` tier 2 (without host tools) target](https://github.com/rust-lang/rust/pull/120468/)
* [Add `wasm32-wasip2` tier 3 target](https://github.com/rust-lang/rust/pull/119616/)
* [Rename `wasm32-wasi-preview1-threads` to `wasm32-wasip1-threads`](https://github.com/rust-lang/rust/pull/122170/)
* [Add `arm64ec-pc-windows-msvc` tier 3 target](https://github.com/rust-lang/rust/pull/119199/)
* [Add `armv8r-none-eabihf` tier 3 target for the Cortex-R52](https://github.com/rust-lang/rust/pull/110482/)
* [Add `loongarch64-unknown-linux-musl` tier 3 target](https://github.com/rust-lang/rust/pull/121832/)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-21)Libraries
---------------------------

* [Bump Unicode to version 15.1.0, regenerate tables](https://github.com/rust-lang/rust/pull/120777/)
* [Make align\_offset, align\_to well-behaved in all cases](https://github.com/rust-lang/rust/pull/121201/)
* [PartialEq, PartialOrd: document expectations for transitive chains](https://github.com/rust-lang/rust/pull/115386/)
* [Optimize away poison guards when std is built with panic=abort](https://github.com/rust-lang/rust/pull/100603/)
* [Replace pthread `RwLock` with custom implementation](https://github.com/rust-lang/rust/pull/110211/)
* [Implement unwind safety for Condvar on all platforms](https://github.com/rust-lang/rust/pull/121768/)
* [Add ASCII fast-path for `char::is_grapheme_extended`](https://github.com/rust-lang/rust/pull/121138/)

[§](#stabilized-apis-22)Stabilized APIs
---------------------------------------

* [`impl Read for &Stdin`](https://doc.rust-lang.org/stable/std/io/struct.Stdin.html#impl-Read-for-%26Stdin)
* [Accept non `'static` lifetimes for several `std::error::Error` related implementations](https://github.com/rust-lang/rust/pull/113833/)
* [Make `impl<Fd: AsFd>` impl take `?Sized`](https://github.com/rust-lang/rust/pull/114655/)
* [`impl From<TryReserveError> for io::Error`](https://doc.rust-lang.org/stable/std/io/struct.Error.html#impl-From%3CTryReserveError%3E-for-Error)

These APIs are now stable in const contexts:

* [`Barrier::new()`](https://doc.rust-lang.org/stable/std/sync/struct.Barrier.html#method.new)

[§](#cargo-20)Cargo
-------------------

* [Stabilize lockfile v4](https://github.com/rust-lang/cargo/pull/12852/)
* [Respect `rust-version` when generating lockfile](https://github.com/rust-lang/cargo/pull/12861/)
* [Control `--charset` via auto-detecting config value](https://github.com/rust-lang/cargo/pull/13337/)
* [Support `target.<triple>.rustdocflags` officially](https://github.com/rust-lang/cargo/pull/13197/)
* [Stabilize global cache data tracking](https://github.com/rust-lang/cargo/pull/13492/)

[§](#compatibility-notes-22)Compatibility Notes
-----------------------------------------------

* [Many unsafe precondition checks now run for user code with debug assertions enabled](https://github.com/rust-lang/rust/pull/120594/)
  This change helps users catch undefined behavior in their code, though the details of how much is checked are generally not stable.
* [riscv only supports split\_debuginfo=off for now](https://github.com/rust-lang/rust/pull/120518/)
* [Consistently check bounds on hidden types of `impl Trait`](https://github.com/rust-lang/rust/pull/121679)
* [Change equality of higher ranked types to not rely on subtyping](https://github.com/rust-lang/rust/pull/118247)
* [When called, additionally check bounds on normalized function return type](https://github.com/rust-lang/rust/pull/118882)
* [Expand coverage for `arithmetic_overflow` lint](https://github.com/rust-lang/rust/pull/119432/)
* [Fix detection of potential interior mutability in `const` initializers](https://github.com/rust-lang/rust/issues/121250)
  This code was accidentally accepted. The fix can break generic code that borrows a value of unknown type,
  as there is currently no way to declare “this type has no interior mutability”. In the future, stabilizing
  the [`Freeze` trait](https://github.com/rust-lang/rust/issues/121675) will allow proper support for such code.

[§](#internal-changes-12)Internal Changes
-----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Update to LLVM 18](https://github.com/rust-lang/rust/pull/120055/)
* [Build `rustc` with 1CGU on `x86_64-pc-windows-msvc`](https://github.com/rust-lang/rust/pull/112267/)
* [Build `rustc` with 1CGU on `x86_64-apple-darwin`](https://github.com/rust-lang/rust/pull/112268/)
* [Introduce `run-make` V2 infrastructure, a `run_make_support` library and port over 2 tests as example](https://github.com/rust-lang/rust/pull/113026/)
* [Windows: Implement condvar, mutex and rwlock using futex](https://github.com/rust-lang/rust/pull/121956/)

[§](#version-1772-2024-04-09)Version 1.77.2 (2024-04-09)
========================================================

* [CVE-2024-24576: fix escaping of Windows batch file arguments in `std::process::Command`](https://blog.rust-lang.org/2024/04/09/cve-2024-24576.html)

[§](#version-1771-2024-03-28)Version 1.77.1 (2024-03-28)
========================================================

* [Revert stripping debuginfo by default for Windows](https://github.com/rust-lang/cargo/pull/13654)
  This fixes a regression in 1.77 by reverting to the previous default.
  Platforms other than Windows are not affected.
* Internal: [Fix heading anchor rendering in doc pages](https://github.com/rust-lang/rust/pull/122693)

[§](#version-1770-2024-03-21)Version 1.77.0 (2024-03-21)
========================================================

[§](#language-23)Language
-------------------------

* [Reveal opaque types within the defining body for exhaustiveness checking.](https://github.com/rust-lang/rust/pull/116821/)
* [Stabilize C-string literals.](https://github.com/rust-lang/rust/pull/117472/)
* [Stabilize THIR unsafeck.](https://github.com/rust-lang/rust/pull/117673/)
* [Add lint `static_mut_refs` to warn on references to mutable statics.](https://github.com/rust-lang/rust/pull/117556/)
* [Support async recursive calls (as long as they have indirection).](https://github.com/rust-lang/rust/pull/117703/)
* [Undeprecate lint `unstable_features` and make use of it in the compiler.](https://github.com/rust-lang/rust/pull/118639/)
* [Make inductive cycles in coherence ambiguous always.](https://github.com/rust-lang/rust/pull/118649/)
* [Get rid of type-driven traversal in const-eval interning](https://github.com/rust-lang/rust/pull/119044/),
  only as a [future compatibility lint](https://github.com/rust-lang/rust/pull/122204) for now.
* [Deny braced macro invocations in let-else.](https://github.com/rust-lang/rust/pull/119062/)

[§](#compiler-20)Compiler
-------------------------

* [Include lint `soft_unstable` in future breakage reports.](https://github.com/rust-lang/rust/pull/116274/)
* [Make `i128` and `u128` 16-byte aligned on x86-based targets.](https://github.com/rust-lang/rust/pull/116672/)
* [Use `--verbose` in diagnostic output.](https://github.com/rust-lang/rust/pull/119129/)
* [Improve spacing between printed tokens.](https://github.com/rust-lang/rust/pull/120227/)
* [Merge the `unused_tuple_struct_fields` lint into `dead_code`.](https://github.com/rust-lang/rust/pull/118297/)
* [Error on incorrect implied bounds in well-formedness check](https://github.com/rust-lang/rust/pull/118553/),
  with a temporary exception for Bevy.
* [Fix coverage instrumentation/reports for non-ASCII source code.](https://github.com/rust-lang/rust/pull/119033/)
* [Fix `fn`/`const` items implied bounds and well-formedness check.](https://github.com/rust-lang/rust/pull/120019/)
* [Promote `riscv32{im|imafc}-unknown-none-elf` targets to tier 2.](https://github.com/rust-lang/rust/pull/118704/)
* Add several new tier 3 targets:
  + [`aarch64-unknown-illumos`](https://github.com/rust-lang/rust/pull/112936/)
  + [`hexagon-unknown-none-elf`](https://github.com/rust-lang/rust/pull/117601/)
  + [`riscv32imafc-esp-espidf`](https://github.com/rust-lang/rust/pull/119738/)
  + [`riscv32im-risc0-zkvm-elf`](https://github.com/rust-lang/rust/pull/117958/)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-22)Libraries
---------------------------

* [Implement `From<&[T; N]>` for `Cow<[T]>`.](https://github.com/rust-lang/rust/pull/113489/)
* [Remove special-case handling of `vec.split_off(0)`.](https://github.com/rust-lang/rust/pull/119917/)

[§](#stabilized-apis-23)Stabilized APIs
---------------------------------------

* [`array::each_ref`](https://doc.rust-lang.org/stable/std/primitive.array.html#method.each_ref)
* [`array::each_mut`](https://doc.rust-lang.org/stable/std/primitive.array.html#method.each_mut)
* [`core::net`](https://doc.rust-lang.org/stable/core/net/index.html)
* [`f32::round_ties_even`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.round_ties_even)
* [`f64::round_ties_even`](https://doc.rust-lang.org/stable/std/primitive.f64.html#method.round_ties_even)
* [`mem::offset_of!`](https://doc.rust-lang.org/stable/std/mem/macro.offset_of.html)
* [`slice::first_chunk`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.first_chunk)
* [`slice::first_chunk_mut`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.first_chunk_mut)
* [`slice::split_first_chunk`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.split_first_chunk)
* [`slice::split_first_chunk_mut`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.split_first_chunk_mut)
* [`slice::last_chunk`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.last_chunk)
* [`slice::last_chunk_mut`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.last_chunk_mut)
* [`slice::split_last_chunk`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.split_last_chunk)
* [`slice::split_last_chunk_mut`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.split_last_chunk_mut)
* [`slice::chunk_by`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.chunk_by)
* [`slice::chunk_by_mut`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.chunk_by_mut)
* [`Bound::map`](https://doc.rust-lang.org/stable/std/ops/enum.Bound.html#method.map)
* [`File::create_new`](https://doc.rust-lang.org/stable/std/fs/struct.File.html#method.create_new)
* [`Mutex::clear_poison`](https://doc.rust-lang.org/stable/std/sync/struct.Mutex.html#method.clear_poison)
* [`RwLock::clear_poison`](https://doc.rust-lang.org/stable/std/sync/struct.RwLock.html#method.clear_poison)

[§](#cargo-21)Cargo
-------------------

* [Extend the build directive syntax with `cargo::`.](https://github.com/rust-lang/cargo/pull/12201/)
* [Stabilize metadata `id` format as `PackageIDSpec`.](https://github.com/rust-lang/cargo/pull/12914/)
* [Pull out `cargo-util-schemas` as a crate.](https://github.com/rust-lang/cargo/pull/13178/)
* [Strip all debuginfo when debuginfo is not requested.](https://github.com/rust-lang/cargo/pull/13257/)
* [Inherit jobserver from env for all kinds of runners.](https://github.com/rust-lang/cargo/pull/12776/)
* [Deprecate rustc plugin support in cargo.](https://github.com/rust-lang/cargo/pull/13248/)

[§](#rustdoc-17)Rustdoc
-----------------------

* [Allows links in markdown headings.](https://github.com/rust-lang/rust/pull/117662/)
* [Search for tuples and unit by type with `()`.](https://github.com/rust-lang/rust/pull/118194/)
* [Clean up the source sidebar’s hide button.](https://github.com/rust-lang/rust/pull/119066/)
* [Prevent JS injection from `localStorage`.](https://github.com/rust-lang/rust/pull/120250/)

[§](#misc-1)Misc
----------------

* [Recommend version-sorting for all sorting in style guide.](https://github.com/rust-lang/rust/pull/115046/)

[§](#internal-changes-13)Internal Changes
-----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Add more weirdness to `weird-exprs.rs`.](https://github.com/rust-lang/rust/pull/119028/)

[§](#version-1760-2024-02-08)Version 1.76.0 (2024-02-08)
========================================================

[§](#language-24)Language
-------------------------

* [Document Rust ABI compatibility between various types](https://github.com/rust-lang/rust/pull/115476/)
* [Also: guarantee that char and u32 are ABI-compatible](https://github.com/rust-lang/rust/pull/118032/)
* [Add lint `ambiguous_wide_pointer_comparisons` that supersedes `clippy::vtable_address_comparisons`](https://github.com/rust-lang/rust/pull/117758)

[§](#compiler-21)Compiler
-------------------------

* [Lint pinned `#[must_use]` pointers (in particular, `Box<T>` where `T` is `#[must_use]`) in `unused_must_use`.](https://github.com/rust-lang/rust/pull/118054/)
* [Soundness fix: fix computing the offset of an unsized field in a packed struct](https://github.com/rust-lang/rust/pull/118540/)
* [Soundness fix: fix dynamic size/align computation logic for packed types with dyn Trait tail](https://github.com/rust-lang/rust/pull/118538/)
* [Add `$message_type` field to distinguish json diagnostic outputs](https://github.com/rust-lang/rust/pull/115691/)
* [Enable Rust to use the EHCont security feature of Windows](https://github.com/rust-lang/rust/pull/118013/)
* [Add tier 3 {x86\_64,i686}-win7-windows-msvc targets](https://github.com/rust-lang/rust/pull/118150/)
* [Add tier 3 aarch64-apple-watchos target](https://github.com/rust-lang/rust/pull/119074/)
* [Add tier 3 arm64e-apple-ios & arm64e-apple-darwin targets](https://github.com/rust-lang/rust/pull/115526/)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-23)Libraries
---------------------------

* [Add a column number to `dbg!()`](https://github.com/rust-lang/rust/pull/114962/)
* [Add `std::hash::{DefaultHasher, RandomState}` exports](https://github.com/rust-lang/rust/pull/115694/)
* [Fix rounding issue with exponents in fmt](https://github.com/rust-lang/rust/pull/116301/)
* [Add T: ?Sized to `RwLockReadGuard` and `RwLockWriteGuard`’s Debug impls.](https://github.com/rust-lang/rust/pull/117138/)
* [Windows: Allow `File::create` to work on hidden files](https://github.com/rust-lang/rust/pull/116438/)

[§](#stabilized-apis-24)Stabilized APIs
---------------------------------------

* [`Arc::unwrap_or_clone`](https://doc.rust-lang.org/stable/std/sync/struct.Arc.html#method.unwrap_or_clone)
* [`Rc::unwrap_or_clone`](https://doc.rust-lang.org/stable/std/rc/struct.Rc.html#method.unwrap_or_clone)
* [`Result::inspect`](https://doc.rust-lang.org/stable/std/result/enum.Result.html#method.inspect)
* [`Result::inspect_err`](https://doc.rust-lang.org/stable/std/result/enum.Result.html#method.inspect_err)
* [`Option::inspect`](https://doc.rust-lang.org/stable/std/option/enum.Option.html#method.inspect)
* [`type_name_of_val`](https://doc.rust-lang.org/stable/std/any/fn.type_name_of_val.html)
* [`std::hash::{DefaultHasher, RandomState}`](https://doc.rust-lang.org/stable/std/hash/index.html#structs)
  These were previously available only through `std::collections::hash_map`.
* [`ptr::{from_ref, from_mut}`](https://doc.rust-lang.org/stable/std/ptr/fn.from_ref.html)
* [`ptr::addr_eq`](https://doc.rust-lang.org/stable/std/ptr/fn.addr_eq.html)

[§](#cargo-22)Cargo
-------------------

See [Cargo release notes](https://github.com/rust-lang/cargo/blob/master/CHANGELOG.md#cargo-176-2024-02-08).

[§](#rustdoc-18)Rustdoc
-----------------------

* [Don’t merge cfg and doc(cfg) attributes for re-exports](https://github.com/rust-lang/rust/pull/113091/)
* [rustdoc: allow resizing the sidebar / hiding the top bar](https://github.com/rust-lang/rust/pull/115660/)
* [rustdoc-search: add support for traits and associated types](https://github.com/rust-lang/rust/pull/116085/)
* [rustdoc: Add highlighting for comments in items declaration](https://github.com/rust-lang/rust/pull/117869/)

[§](#compatibility-notes-23)Compatibility Notes
-----------------------------------------------

* [Add allow-by-default lint for unit bindings](https://github.com/rust-lang/rust/pull/112380/)
  This is expected to be upgraded to a warning by default in a future Rust
  release. Some macros emit bindings with type `()` with user-provided spans,
  which means that this lint will warn for user code.
* [Remove x86\_64-sun-solaris target.](https://github.com/rust-lang/rust/pull/118091/)
* [Remove asmjs-unknown-emscripten target](https://github.com/rust-lang/rust/pull/117338/)
* [Report errors in jobserver inherited through environment variables](https://github.com/rust-lang/rust/pull/113730/)
  This [may warn](https://github.com/rust-lang/rust/issues/120515) on benign problems too.
* [Update the minimum external LLVM to 16.](https://github.com/rust-lang/rust/pull/117947/)
* [Improve `print_tts`](https://github.com/rust-lang/rust/pull/114571/)
  This change can break some naive manual parsing of token trees in proc macro
  code which expect a particular structure after `.to_string()`, rather than just arbitrary Rust code.
* [Make `IMPLIED_BOUNDS_ENTAILMENT` into a hard error from a lint](https://github.com/rust-lang/rust/pull/117984/)
* [Vec’s allocation behavior was changed when collecting some iterators](https://github.com/rust-lang/rust/pull/110353)
  Allocation behavior is currently not specified, nevertheless changes can be surprising.
  See [`impl FromIterator for Vec`](https://doc.rust-lang.org/nightly/std/vec/struct.Vec.html#impl-FromIterator%3CT%3E-for-Vec%3CT%3E)
  for more details.
* [Properly reject `default` on free const items](https://github.com/rust-lang/rust/pull/117818/)

[§](#version-1750-2023-12-28)Version 1.75.0 (2023-12-28)
========================================================

[§](#language-25)Language
-------------------------

* [Stabilize `async fn` and return-position `impl Trait` in traits.](https://github.com/rust-lang/rust/pull/115822/)
* [Allow function pointer signatures containing `&mut T` in `const` contexts.](https://github.com/rust-lang/rust/pull/116015/)
* [Match `usize`/`isize` exhaustively with half-open ranges.](https://github.com/rust-lang/rust/pull/116692/)
* [Guarantee that `char` has the same size and alignment as `u32`.](https://github.com/rust-lang/rust/pull/116894/)
* [Document that the null pointer has the 0 address.](https://github.com/rust-lang/rust/pull/116988/)
* [Allow partially moved values in `match`.](https://github.com/rust-lang/rust/pull/103208/)
* [Add notes about non-compliant FP behavior on 32bit x86 targets.](https://github.com/rust-lang/rust/pull/113053/)
* [Stabilize ratified RISC-V target features.](https://github.com/rust-lang/rust/pull/116485/)

[§](#compiler-22)Compiler
-------------------------

* [Rework negative coherence to properly consider impls that only partly overlap.](https://github.com/rust-lang/rust/pull/112875/)
* [Bump `COINDUCTIVE_OVERLAP_IN_COHERENCE` to deny, and warn in dependencies.](https://github.com/rust-lang/rust/pull/116493/)
* [Consider alias bounds when computing liveness in NLL.](https://github.com/rust-lang/rust/pull/116733/)
* [Add the V (vector) extension to the `riscv64-linux-android` target spec.](https://github.com/rust-lang/rust/pull/116618/)
* [Automatically enable cross-crate inlining for small functions](https://github.com/rust-lang/rust/pull/116505)
* Add several new tier 3 targets:
  + [`csky-unknown-linux-gnuabiv2hf`](https://github.com/rust-lang/rust/pull/117049/)
  + [`i586-unknown-netbsd`](https://github.com/rust-lang/rust/pull/117170/)
  + [`mipsel-unknown-netbsd`](https://github.com/rust-lang/rust/pull/117356/)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-24)Libraries
---------------------------

* [Override `Waker::clone_from` to avoid cloning `Waker`s unnecessarily.](https://github.com/rust-lang/rust/pull/96979/)
* [Implement `BufRead` for `VecDeque<u8>`.](https://github.com/rust-lang/rust/pull/110604/)
* [Implement `FusedIterator` for `DecodeUtf16` when the inner iterator does.](https://github.com/rust-lang/rust/pull/110729/)
* [Implement `Not, Bit{And,Or}{,Assign}` for IP addresses.](https://github.com/rust-lang/rust/pull/113747/)
* [Implement `Default` for `ExitCode`.](https://github.com/rust-lang/rust/pull/114589/)
* [Guarantee representation of None in NPO](https://github.com/rust-lang/rust/pull/115333/)
* [Document when atomic loads are guaranteed read-only.](https://github.com/rust-lang/rust/pull/115577/)
* [Broaden the consequences of recursive TLS initialization.](https://github.com/rust-lang/rust/pull/116172/)
* [Windows: Support sub-millisecond sleep.](https://github.com/rust-lang/rust/pull/116461/)
* [Fix generic bound of `str::SplitInclusive`’s `DoubleEndedIterator` impl](https://github.com/rust-lang/rust/pull/100806/)
* [Fix exit status / wait status on non-Unix `cfg(unix)` platforms.](https://github.com/rust-lang/rust/pull/115108/)

[§](#stabilized-apis-25)Stabilized APIs
---------------------------------------

* [`Atomic*::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicUsize.html#method.from_ptr)
* [`FileTimes`](https://doc.rust-lang.org/stable/std/fs/struct.FileTimes.html)
* [`FileTimesExt`](https://doc.rust-lang.org/stable/std/os/windows/fs/trait.FileTimesExt.html)
* [`File::set_modified`](https://doc.rust-lang.org/stable/std/fs/struct.File.html#method.set_modified)
* [`File::set_times`](https://doc.rust-lang.org/stable/std/fs/struct.File.html#method.set_times)
* [`IpAddr::to_canonical`](https://doc.rust-lang.org/stable/core/net/enum.IpAddr.html#method.to_canonical)
* [`Ipv6Addr::to_canonical`](https://doc.rust-lang.org/stable/core/net/struct.Ipv6Addr.html#method.to_canonical)
* [`Option::as_slice`](https://doc.rust-lang.org/stable/core/option/enum.Option.html#method.as_slice)
* [`Option::as_mut_slice`](https://doc.rust-lang.org/stable/core/option/enum.Option.html#method.as_mut_slice)
* [`pointer::byte_add`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.byte_add)
* [`pointer::byte_offset`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.byte_offset)
* [`pointer::byte_offset_from`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.byte_offset_from)
* [`pointer::byte_sub`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.byte_sub)
* [`pointer::wrapping_byte_add`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.wrapping_byte_add)
* [`pointer::wrapping_byte_offset`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.wrapping_byte_offset)
* [`pointer::wrapping_byte_sub`](https://doc.rust-lang.org/stable/core/primitive.pointer.html#method.wrapping_byte_sub)

These APIs are now stable in const contexts:

* [`Ipv6Addr::to_ipv4_mapped`](https://doc.rust-lang.org/stable/core/net/struct.Ipv6Addr.html#method.to_ipv4_mapped)
* [`MaybeUninit::assume_init_read`](https://doc.rust-lang.org/stable/core/mem/union.MaybeUninit.html#method.assume_init_read)
* [`MaybeUninit::zeroed`](https://doc.rust-lang.org/stable/core/mem/union.MaybeUninit.html#method.zeroed)
* [`mem::discriminant`](https://doc.rust-lang.org/stable/core/mem/fn.discriminant.html)
* [`mem::zeroed`](https://doc.rust-lang.org/stable/core/mem/fn.zeroed.html)

[§](#cargo-23)Cargo
-------------------

* [Add new packages to `[workspace.members]` automatically.](https://github.com/rust-lang/cargo/pull/12779/)
* [Allow version-less `Cargo.toml` manifests.](https://github.com/rust-lang/cargo/pull/12786/)
* [Make browser links out of HTML file paths.](https://github.com/rust-lang/cargo/pull/12889)

[§](#rustdoc-19)Rustdoc
-----------------------

* [Accept less invalid Rust in rustdoc.](https://github.com/rust-lang/rust/pull/117450/)
* [Document lack of object safety on affected traits.](https://github.com/rust-lang/rust/pull/113241/)
* [Hide `#[repr(transparent)]` if it isn’t part of the public ABI.](https://github.com/rust-lang/rust/pull/115439/)
* [Show enum discriminant if it is a C-like variant.](https://github.com/rust-lang/rust/pull/116142/)

[§](#compatibility-notes-24)Compatibility Notes
-----------------------------------------------

* [FreeBSD targets now require at least version 12.](https://github.com/rust-lang/rust/pull/114521/)
* [Formally demote tier 2 MIPS targets to tier 3.](https://github.com/rust-lang/rust/pull/115238/)
* [Make misalignment a hard error in `const` contexts.](https://github.com/rust-lang/rust/pull/115524/)
* [Fix detecting references to packed unsized fields.](https://github.com/rust-lang/rust/pull/115583/)
* [Remove support for compiler plugins.](https://github.com/rust-lang/rust/pull/116412/)

[§](#internal-changes-14)Internal Changes
-----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Optimize `librustc_driver.so` with BOLT.](https://github.com/rust-lang/rust/pull/116352/)
* [Enable parallel rustc front end in dev and nightly builds.](https://github.com/rust-lang/rust/pull/117435/)
* [Distribute `rustc-codegen-cranelift` as rustup component on the nightly channel.](https://github.com/rust-lang/rust/pull/81746/)

[§](#version-1741-2023-12-07)Version 1.74.1 (2023-12-07)
========================================================

* [Resolved spurious STATUS\_ACCESS\_VIOLATIONs in LLVM](https://github.com/rust-lang/rust/pull/118464)
* [Clarify guarantees for std::mem::discriminant](https://github.com/rust-lang/rust/pull/118006)
* [Fix some subtyping-related regressions](https://github.com/rust-lang/rust/pull/116415)

[§](#version-1740-2023-11-16)Version 1.74.0 (2023-11-16)
========================================================

[§](#language-26)Language
-------------------------

* [Codify that `std::mem::Discriminant<T>` does not depend on any lifetimes in T](https://github.com/rust-lang/rust/pull/104299/)
* [Replace `private_in_public` lint with `private_interfaces` and `private_bounds` per RFC 2145.](https://github.com/rust-lang/rust/pull/113126/)
  Read more in [RFC 2145](https://rust-lang.github.io/rfcs/2145-type-privacy.html).
* [Allow explicit `#[repr(Rust)]`](https://github.com/rust-lang/rust/pull/114201/)
* [closure field capturing: don’t depend on alignment of packed fields](https://github.com/rust-lang/rust/pull/115315/)
* [Enable MIR-based drop-tracking for `async` blocks](https://github.com/rust-lang/rust/pull/107421/)
* [Stabilize `impl_trait_projections`](https://github.com/rust-lang/rust/pull/115659)

[§](#compiler-23)Compiler
-------------------------

* [stabilize combining +bundle and +whole-archive link modifiers](https://github.com/rust-lang/rust/pull/113301/)
* [Stabilize `PATH` option for `--print KIND=PATH`](https://github.com/rust-lang/rust/pull/114183/)
* [Enable ASAN/LSAN/TSAN for `*-apple-ios-macabi`](https://github.com/rust-lang/rust/pull/115644/)
* [Promote loongarch64-unknown-none\* to Tier 2](https://github.com/rust-lang/rust/pull/115368/)
* [Add `i686-pc-windows-gnullvm` as a tier 3 target](https://github.com/rust-lang/rust/pull/115687/)

[§](#libraries-25)Libraries
---------------------------

* [Implement `From<OwnedFd/Handle>` for ChildStdin/out/err](https://github.com/rust-lang/rust/pull/98704/)
* [Implement `From<{&,&mut} [T; N]>` for `Vec<T>` where `T: Clone`](https://github.com/rust-lang/rust/pull/111278/)
* [impl Step for IP addresses](https://github.com/rust-lang/rust/pull/113748/)
* [Implement `From<[T; N]>` for `Rc<[T]>` and `Arc<[T]>`](https://github.com/rust-lang/rust/pull/114041/)
* [`impl TryFrom<char> for u16`](https://github.com/rust-lang/rust/pull/114065/)
* [Stabilize `io_error_other` feature](https://github.com/rust-lang/rust/pull/115453/)
* [Stabilize the `Saturating` type](https://github.com/rust-lang/rust/pull/115477/)
* [Stabilize const\_transmute\_copy](https://github.com/rust-lang/rust/pull/115520/)

[§](#stabilized-apis-26)Stabilized APIs
---------------------------------------

* [`core::num::Saturating`](https://doc.rust-lang.org/stable/std/num/struct.Saturating.html)
* [`impl From<io::Stdout> for std::process::Stdio`](https://doc.rust-lang.org/stable/std/process/struct.Stdio.html#impl-From%3CStdout%3E-for-Stdio)
* [`impl From<io::Stderr> for std::process::Stdio`](https://doc.rust-lang.org/stable/std/process/struct.Stdio.html#impl-From%3CStderr%3E-for-Stdio)
* [`impl From<OwnedHandle> for std::process::Child{Stdin, Stdout, Stderr}`](https://doc.rust-lang.org/stable/std/process/struct.ChildStderr.html#impl-From%3COwnedHandle%3E-for-ChildStderr)
* [`impl From<OwnedFd> for std::process::Child{Stdin, Stdout, Stderr}`](https://doc.rust-lang.org/stable/std/process/struct.ChildStderr.html#impl-From%3COwnedFd%3E-for-ChildStderr)
* [`std::ffi::OsString::from_encoded_bytes_unchecked`](https://doc.rust-lang.org/stable/std/ffi/struct.OsString.html#method.from_encoded_bytes_unchecked)
* [`std::ffi::OsString::into_encoded_bytes`](https://doc.rust-lang.org/stable/std/ffi/struct.OsString.html#method.into_encoded_bytes)
* [`std::ffi::OsStr::from_encoded_bytes_unchecked`](https://doc.rust-lang.org/stable/std/ffi/struct.OsStr.html#method.from_encoded_bytes_unchecked)
* [`std::ffi::OsStr::as_encoded_bytes`](https://doc.rust-lang.org/stable/std/ffi/struct.OsStr.html#method.as_encoded_bytes)
* [`std::io::Error::other`](https://doc.rust-lang.org/stable/std/io/struct.Error.html#method.other)
* [`impl TryFrom<char> for u16`](https://doc.rust-lang.org/stable/std/primitive.u16.html#impl-TryFrom%3Cchar%3E-for-u16)
* [`impl<T: Clone, const N: usize> From<&[T; N]> for Vec<T>`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#impl-From%3C%26%5BT;+N%5D%3E-for-Vec%3CT,+Global%3E)
* [`impl<T: Clone, const N: usize> From<&mut [T; N]> for Vec<T>`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#impl-From%3C%26mut+%5BT;+N%5D%3E-for-Vec%3CT,+Global%3E)
* [`impl<T, const N: usize> From<[T; N]> for Arc<[T]>`](https://doc.rust-lang.org/stable/std/sync/struct.Arc.html#impl-From%3C%5BT;+N%5D%3E-for-Arc%3C%5BT%5D,+Global%3E)
* [`impl<T, const N: usize> From<[T; N]> for Rc<[T]>`](https://doc.rust-lang.org/stable/std/rc/struct.Rc.html#impl-From%3C%5BT;+N%5D%3E-for-Rc%3C%5BT%5D,+Global%3E)

These APIs are now stable in const contexts:

* [`core::mem::transmute_copy`](https://doc.rust-lang.org/beta/std/mem/fn.transmute_copy.html)
* [`str::is_ascii`](https://doc.rust-lang.org/beta/std/primitive.str.html#method.is_ascii)
* [`[u8]::is_ascii`](https://doc.rust-lang.org/beta/std/primitive.slice.html#method.is_ascii)

[§](#cargo-24)Cargo
-------------------

* [In `Cargo.toml`, stabilize `[lints]`](https://github.com/rust-lang/cargo/pull/12648/)
* [Stabilize credential-process and registry-auth](https://github.com/rust-lang/cargo/pull/12649/)
* [Stabilize `--keep-going` build flag](https://github.com/rust-lang/cargo/pull/12568/)
* [Add styling to `--help` output](https://github.com/rust-lang/cargo/pull/12578/)
* [For `cargo clean`, add `--dry-run` flag and summary line at the end](https://github.com/rust-lang/cargo/pull/12638)
* [For `cargo update`, make `--package` more convenient by being positional](https://github.com/rust-lang/cargo/pull/12545/)
* [For `cargo update`, clarify meaning of –aggressive as –recursive](https://github.com/rust-lang/cargo/pull/12544/)
* [Add ‘-n’ as an alias for `--dry-run`](https://github.com/rust-lang/cargo/pull/12660/)
* [Allow version-prefixes in pkgid’s (e.g. `--package` flags) to resolve ambiguities](https://github.com/rust-lang/cargo/pull/12614/)
* [In `.cargo/config.toml`, merge lists in precedence order](https://github.com/rust-lang/cargo/pull/12515/)
* [Add support for `target.'cfg(..)'.linker`](https://github.com/rust-lang/cargo/pull/12535/)

[§](#rustdoc-20)Rustdoc
-----------------------

* [Add warning block support in rustdoc](https://github.com/rust-lang/rust/pull/106561/)
* [rustdoc-search: add support for type parameters](https://github.com/rust-lang/rust/pull/112725/)
* [rustdoc: show inner enum and struct in type definition for concrete type](https://github.com/rust-lang/rust/pull/114855/)

[§](#compatibility-notes-25)Compatibility Notes
-----------------------------------------------

* [Raise minimum supported Apple OS versions](https://github.com/rust-lang/rust/pull/104385/)
* [make Cell::swap panic if the Cells partially overlap](https://github.com/rust-lang/rust/pull/114795/)
* [Reject invalid crate names in `--extern`](https://github.com/rust-lang/rust/pull/116001/)
* [Don’t resolve generic impls that may be shadowed by dyn built-in impls](https://github.com/rust-lang/rust/pull/114941/)
* [The new `impl From<{&,&mut} [T; N]> for Vec<T>` is known to cause some inference failures with overly-generic code.](https://github.com/rust-lang/rust/issues/117054) In those examples using the `tui` crate, the combination of `AsRef<_>` and `Into<Vec>` leaves the middle type ambiguous, and the new `impl` adds another possibility, so it now requires an explicit type annotation.

[§](#internal-changes-15)Internal Changes
-----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

None this cycle.

[§](#version-1730-2023-10-05)Version 1.73.0 (2023-10-05)
========================================================

[§](#language-27)Language
-------------------------

* [Uplift `clippy::fn_null_check` lint as `useless_ptr_null_checks`.](https://github.com/rust-lang/rust/pull/111717/)
* [Make `noop_method_call` warn by default.](https://github.com/rust-lang/rust/pull/111916/)
* [Support interpolated block for `try` and `async` in macros.](https://github.com/rust-lang/rust/pull/112953/)
* [Make `unconditional_recursion` lint detect recursive drops.](https://github.com/rust-lang/rust/pull/113902/)
* [Future compatibility warning for some impls being incorrectly considered not overlapping.](https://github.com/rust-lang/rust/pull/114023/)
* [The `invalid_reference_casting` lint is now **deny-by-default** (instead of allow-by-default)](https://github.com/rust-lang/rust/pull/112431)

[§](#compiler-24)Compiler
-------------------------

* [Write version information in a `.comment` section like GCC/Clang.](https://github.com/rust-lang/rust/pull/97550/)
* [Add documentation on v0 symbol mangling.](https://github.com/rust-lang/rust/pull/97571/)
* [Stabilize `extern "thiscall"` and `"thiscall-unwind"` ABIs.](https://github.com/rust-lang/rust/pull/114562/)
* [Only check outlives goals on impl compared to trait.](https://github.com/rust-lang/rust/pull/109356/)
* [Infer type in irrefutable slice patterns with fixed length as array.](https://github.com/rust-lang/rust/pull/113199/)
* [Discard default auto trait impls if explicit ones exist.](https://github.com/rust-lang/rust/pull/113312/)
* Add several new tier 3 targets:
  + [`aarch64-unknown-teeos`](https://github.com/rust-lang/rust/pull/113480/)
  + [`csky-unknown-linux-gnuabiv2`](https://github.com/rust-lang/rust/pull/113658/)
  + [`riscv64-linux-android`](https://github.com/rust-lang/rust/pull/112858/)
  + [`riscv64gc-unknown-hermit`](https://github.com/rust-lang/rust/pull/114004/)
  + [`x86_64-unikraft-linux-musl`](https://github.com/rust-lang/rust/pull/113411/)
  + [`x86_64-unknown-linux-ohos`](https://github.com/rust-lang/rust/pull/113061/)
* [Add `wasm32-wasi-preview1-threads` as a tier 2 target.](https://github.com/rust-lang/rust/pull/112922/)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-26)Libraries
---------------------------

* [Add `Read`, `Write` and `Seek` impls for `Arc<File>`.](https://github.com/rust-lang/rust/pull/94748/)
* [Merge functionality of `io::Sink` into `io::Empty`.](https://github.com/rust-lang/rust/pull/98154/)
* [Implement `RefUnwindSafe` for `Backtrace`](https://github.com/rust-lang/rust/pull/100455/)
* [Make `ExitStatus` implement `Default`](https://github.com/rust-lang/rust/pull/106425/)
* [`impl SliceIndex<str> for (Bound<usize>, Bound<usize>)`](https://github.com/rust-lang/rust/pull/111081/)
* [Change default panic handler message format.](https://github.com/rust-lang/rust/pull/112849/)
* [Cleaner `assert_eq!` & `assert_ne!` panic messages.](https://github.com/rust-lang/rust/pull/111071/)
* [Correct the (deprecated) Android `stat` struct definitions.](https://github.com/rust-lang/rust/pull/113130/)

[§](#stabilized-apis-27)Stabilized APIs
---------------------------------------

* [Unsigned `{integer}::div_ceil`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.div_ceil)
* [Unsigned `{integer}::next_multiple_of`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.next_multiple_of)
* [Unsigned `{integer}::checked_next_multiple_of`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.checked_next_multiple_of)
* [`std::ffi::FromBytesUntilNulError`](https://doc.rust-lang.org/stable/std/ffi/struct.FromBytesUntilNulError.html)
* [`std::os::unix::fs::chown`](https://doc.rust-lang.org/stable/std/os/unix/fs/fn.chown.html)
* [`std::os::unix::fs::fchown`](https://doc.rust-lang.org/stable/std/os/unix/fs/fn.fchown.html)
* [`std::os::unix::fs::lchown`](https://doc.rust-lang.org/stable/std/os/unix/fs/fn.lchown.html)
* [`LocalKey::<Cell<T>>::get`](https://doc.rust-lang.org/stable/std/thread/struct.LocalKey.html#method.get)
* [`LocalKey::<Cell<T>>::set`](https://doc.rust-lang.org/stable/std/thread/struct.LocalKey.html#method.set)
* [`LocalKey::<Cell<T>>::take`](https://doc.rust-lang.org/stable/std/thread/struct.LocalKey.html#method.take)
* [`LocalKey::<Cell<T>>::replace`](https://doc.rust-lang.org/stable/std/thread/struct.LocalKey.html#method.replace)
* [`LocalKey::<RefCell<T>>::with_borrow`](https://doc.rust-lang.org/stable/std/thread/struct.LocalKey.html#method.with_borrow)
* [`LocalKey::<RefCell<T>>::with_borrow_mut`](https://doc.rust-lang.org/stable/std/thread/struct.LocalKey.html#method.with_borrow_mut)
* [`LocalKey::<RefCell<T>>::set`](https://doc.rust-lang.org/stable/std/thread/struct.LocalKey.html#method.set-1)
* [`LocalKey::<RefCell<T>>::take`](https://doc.rust-lang.org/stable/std/thread/struct.LocalKey.html#method.take-1)
* [`LocalKey::<RefCell<T>>::replace`](https://doc.rust-lang.org/stable/std/thread/struct.LocalKey.html#method.replace-1)

These APIs are now stable in const contexts:

* [`rc::Weak::new`](https://doc.rust-lang.org/stable/alloc/rc/struct.Weak.html#method.new)
* [`sync::Weak::new`](https://doc.rust-lang.org/stable/alloc/sync/struct.Weak.html#method.new)
* [`NonNull::as_ref`](https://doc.rust-lang.org/stable/core/ptr/struct.NonNull.html#method.as_ref)

[§](#cargo-25)Cargo
-------------------

* [Bail out an error when using `cargo::` in custom build script.](https://github.com/rust-lang/cargo/pull/12332/)

[§](#misc-2)Misc
----------------

[§](#compatibility-notes-26)Compatibility Notes
-----------------------------------------------

* [Update the minimum external LLVM to 15.](https://github.com/rust-lang/rust/pull/114148/)
* [Check for non-defining uses of return position `impl Trait`.](https://github.com/rust-lang/rust/pull/112842/)

[§](#internal-changes-16)Internal Changes
-----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Remove LLVM pointee types, supporting only opaque pointers.](https://github.com/rust-lang/rust/pull/105545/)
* [Port PGO/LTO/BOLT optimized build pipeline to Rust.](https://github.com/rust-lang/rust/pull/112235/)
* [Replace in-tree `rustc_apfloat` with the new version of the crate.](https://github.com/rust-lang/rust/pull/113843/)
* [Update to LLVM 17.](https://github.com/rust-lang/rust/pull/114048/)
* [Add `internal_features` lint for internal unstable features.](https://github.com/rust-lang/rust/pull/108955/)
* [Mention style for new syntax in tracking issue template.](https://github.com/rust-lang/rust/pull/113586/)

[§](#version-1721-2023-09-19)Version 1.72.1 (2023-09-19)
========================================================

* [Adjust codegen change to improve LLVM codegen](https://github.com/rust-lang/rust/pull/115236)
* [rustdoc: Fix self ty params in objects with lifetimes](https://github.com/rust-lang/rust/pull/115276)
* [Fix regression in compile times](https://github.com/rust-lang/rust/pull/114948)
* Resolve some ICE regressions in the compiler:
  + [#115215](https://github.com/rust-lang/rust/pull/115215)
  + [#115559](https://github.com/rust-lang/rust/pull/115559)

[§](#version-1720-2023-08-24)Version 1.72.0 (2023-08-24)
========================================================

[§](#language-28)Language
-------------------------

* [Replace const eval limit by a lint and add an exponential backoff warning](https://github.com/rust-lang/rust/pull/103877/)
* [expand: Change how `#![cfg(FALSE)]` behaves on crate root](https://github.com/rust-lang/rust/pull/110141/)
* [Stabilize inline asm for LoongArch64](https://github.com/rust-lang/rust/pull/111235/)
* [Uplift `clippy::undropped_manually_drops` lint](https://github.com/rust-lang/rust/pull/111530/)
* [Uplift `clippy::invalid_utf8_in_unchecked` lint](https://github.com/rust-lang/rust/pull/111543/) as `invalid_from_utf8_unchecked` and `invalid_from_utf8`
* [Uplift `clippy::cast_ref_to_mut` lint](https://github.com/rust-lang/rust/pull/111567/) as `invalid_reference_casting`
* [Uplift `clippy::cmp_nan` lint](https://github.com/rust-lang/rust/pull/111818/) as `invalid_nan_comparisons`
* [resolve: Remove artificial import ambiguity errors](https://github.com/rust-lang/rust/pull/112086/)
* [Don’t require associated types with Self: Sized bounds in `dyn Trait` objects](https://github.com/rust-lang/rust/pull/112319/)

[§](#compiler-25)Compiler
-------------------------

* [Remember names of `cfg`-ed out items to mention them in diagnostics](https://github.com/rust-lang/rust/pull/109005/)
* [Support for native WASM exceptions](https://github.com/rust-lang/rust/pull/111322/)
* [Add support for NetBSD/aarch64-be (big-endian arm64).](https://github.com/rust-lang/rust/pull/111326/)
* [Write to stdout if `-` is given as output file](https://github.com/rust-lang/rust/pull/111626/)
* [Force all native libraries to be statically linked when linking a static binary](https://github.com/rust-lang/rust/pull/111698/)
* [Add Tier 3 support for `loongarch64-unknown-none*`](https://github.com/rust-lang/rust/pull/112310/)
* [Prevent `.eh_frame` from being emitted for `-C panic=abort`](https://github.com/rust-lang/rust/pull/112403/)
* [Support 128-bit enum variant in debuginfo codegen](https://github.com/rust-lang/rust/pull/112474/)
* [compiler: update solaris/illumos to enable tsan support.](https://github.com/rust-lang/rust/pull/112039/)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-27)Libraries
---------------------------

* [Document memory orderings of `thread::{park, unpark}`](https://github.com/rust-lang/rust/pull/99587/)
* [io: soften ‘at most one write attempt’ requirement in io::Write::write](https://github.com/rust-lang/rust/pull/107200/)
* [Specify behavior of HashSet::insert](https://github.com/rust-lang/rust/pull/107619/)
* [Relax implicit `T: Sized` bounds on `BufReader<T>`, `BufWriter<T>` and `LineWriter<T>`](https://github.com/rust-lang/rust/pull/111074/)
* [Update runtime guarantee for `select_nth_unstable`](https://github.com/rust-lang/rust/pull/111974/)
* [Return `Ok` on kill if process has already exited](https://github.com/rust-lang/rust/pull/112594/)
* [Implement PartialOrd for `Vec`s over different allocators](https://github.com/rust-lang/rust/pull/112632/)
* [Use 128 bits for TypeId hash](https://github.com/rust-lang/rust/pull/109953/)
* [Don’t drain-on-drop in DrainFilter impls of various collections.](https://github.com/rust-lang/rust/pull/104455/)
* [Make `{Arc,Rc,Weak}::ptr_eq` ignore pointer metadata](https://github.com/rust-lang/rust/pull/106450/)

[§](#rustdoc-21)Rustdoc
-----------------------

* [Allow whitespace as path separator like double colon](https://github.com/rust-lang/rust/pull/108537/)
* [Add search result item types after their name](https://github.com/rust-lang/rust/pull/110688/)
* [Search for slices and arrays by type with `[]`](https://github.com/rust-lang/rust/pull/111958/)
* [Clean up type unification and “unboxing”](https://github.com/rust-lang/rust/pull/112233/)

[§](#stabilized-apis-28)Stabilized APIs
---------------------------------------

* [`impl<T: Send> Sync for mpsc::Sender<T>`](https://doc.rust-lang.org/stable/std/sync/mpsc/struct.Sender.html#impl-Sync-for-Sender%3CT%3E)
* [`impl TryFrom<&OsStr> for &str`](https://doc.rust-lang.org/stable/std/primitive.str.html#impl-TryFrom%3C%26'a+OsStr%3E-for-%26'a+str)
* [`String::leak`](https://doc.rust-lang.org/stable/alloc/string/struct.String.html#method.leak)

These APIs are now stable in const contexts:

* [`CStr::from_bytes_with_nul`](https://doc.rust-lang.org/stable/std/ffi/struct.CStr.html#method.from_bytes_with_nul)
* [`CStr::to_bytes`](https://doc.rust-lang.org/stable/std/ffi/struct.CStr.html#method.to_bytes)
* [`CStr::to_bytes_with_nul`](https://doc.rust-lang.org/stable/std/ffi/struct.CStr.html#method.to_bytes_with_nul)
* [`CStr::to_str`](https://doc.rust-lang.org/stable/std/ffi/struct.CStr.html#method.to_str)

[§](#cargo-26)Cargo
-------------------

* Enable `-Zdoctest-in-workspace` by default. When running each documentation
  test, the working directory is set to the root directory of the package the
  test belongs to.
  [docs](https://doc.rust-lang.org/nightly/cargo/commands/cargo-test.html#working-directory-of-tests)
  [#12221](https://github.com/rust-lang/cargo/pull/12221)
  [#12288](https://github.com/rust-lang/cargo/pull/12288)
* Add support of the “default” keyword to reset previously set `build.jobs`
  parallelism back to the default.
  [#12222](https://github.com/rust-lang/cargo/pull/12222)

[§](#compatibility-notes-27)Compatibility Notes
-----------------------------------------------

* [Alter `Display` for `Ipv6Addr` for IPv4-compatible addresses](https://github.com/rust-lang/rust/pull/112606/)
* Cargo changed feature name validation check to a hard error. The warning was
  added in Rust 1.49. These extended characters aren’t allowed on crates.io, so
  this should only impact users of other registries, or people who don’t publish
  to a registry.
  [#12291](https://github.com/rust-lang/cargo/pull/12291)
* [Demoted `mips*-unknown-linux-gnu*` targets from host tier 2 to target tier 3 support.](https://github.com/rust-lang/rust/pull/113274)

[§](#version-1711-2023-08-03)Version 1.71.1 (2023-08-03)
========================================================

* [Fix CVE-2023-38497: Cargo did not respect the umask when extracting dependencies](https://github.com/rust-lang/cargo/security/advisories/GHSA-j3xp-wfr4-hx87)
* [Fix bash completion for users of Rustup](https://github.com/rust-lang/rust/pull/113579)
* [Do not show `suspicious_double_ref_op` lint when calling `borrow()`](https://github.com/rust-lang/rust/pull/112517)
* [Fix ICE: substitute types before checking inlining compatibility](https://github.com/rust-lang/rust/pull/113802)
* [Fix ICE: don’t use `can_eq` in `derive(..)` suggestion for missing method](https://github.com/rust-lang/rust/pull/111516)
* [Fix building Rust 1.71.0 from the source tarball](https://github.com/rust-lang/rust/issues/113678)

[§](#version-1710-2023-07-13)Version 1.71.0 (2023-07-13)
========================================================

[§](#language-29)Language
-------------------------

* [Stabilize `raw-dylib`, `link_ordinal`, `import_name_type` and `-Cdlltool`.](https://github.com/rust-lang/rust/pull/109677/)
* [Uplift `clippy::{drop,forget}_{ref,copy}` lints.](https://github.com/rust-lang/rust/pull/109732/)
* [Type inference is more conservative around constrained vars.](https://github.com/rust-lang/rust/pull/110100/)
* [Use fulfillment to check `Drop` impl compatibility](https://github.com/rust-lang/rust/pull/110577/)

[§](#compiler-26)Compiler
-------------------------

* [Evaluate place expression in `PlaceMention`](https://github.com/rust-lang/rust/pull/104844/),
  making `let _ =` patterns more consistent with respect to the borrow checker.
* [Add `--print deployment-target` flag for Apple targets.](https://github.com/rust-lang/rust/pull/105354/)
* [Stabilize `extern "C-unwind"` and friends.](https://github.com/rust-lang/rust/pull/106075/)
  The existing `extern "C"` etc. may change behavior for cross-language unwinding in a future release.
* [Update the version of musl used on `*-linux-musl` targets to 1.2.3](https://github.com/rust-lang/rust/pull/107129/),
  enabling [time64](https://musl.libc.org/time64.html) on 32-bit systems.
* [Stabilize `debugger_visualizer`](https://github.com/rust-lang/rust/pull/108668/)
  for embedding metadata like Microsoft’s Natvis.
* [Enable flatten-format-args by default.](https://github.com/rust-lang/rust/pull/109999/)
* [Make `Self` respect tuple constructor privacy.](https://github.com/rust-lang/rust/pull/111245/)
* [Improve niche placement by trying two strategies and picking the better result.](https://github.com/rust-lang/rust/pull/108106/)
* [Use `apple-m1` as the target CPU for `aarch64-apple-darwin`.](https://github.com/rust-lang/rust/pull/109899/)
* [Add Tier 3 support for the `x86_64h-apple-darwin` target.](https://github.com/rust-lang/rust/pull/108795/)
* [Promote `loongarch64-unknown-linux-gnu` to Tier 2 with host tools.](https://github.com/rust-lang/rust/pull/110936/)

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-28)Libraries
---------------------------

* [Rework handling of recursive panics.](https://github.com/rust-lang/rust/pull/110975/)
  Additional panics are allowed while unwinding, as long as they are caught before escaping
  a `Drop` implementation, but panicking within a panic hook is now an immediate abort.
* [Loosen `From<&[T]> for Box<[T]>` bound to `T: Clone`.](https://github.com/rust-lang/rust/pull/103406/)
* [Remove unnecessary `T: Send` bound](https://github.com/rust-lang/rust/pull/111134/)
  in `Error for mpsc::SendError<T>` and `TrySendError<T>`.
* [Fix docs for `alloc::realloc`](https://github.com/rust-lang/rust/pull/108630/)
  to match `Layout` requirements that the size must not exceed `isize::MAX`.
* [Document `const {}` syntax for `std::thread_local`.](https://github.com/rust-lang/rust/pull/110620/)
  This syntax was stabilized in Rust 1.59, but not previously mentioned in release notes.

[§](#stabilized-apis-29)Stabilized APIs
---------------------------------------

* [`CStr::is_empty`](https://doc.rust-lang.org/stable/std/ffi/struct.CStr.html#method.is_empty)
* [`BuildHasher::hash_one`](https://doc.rust-lang.org/stable/std/hash/trait.BuildHasher.html#method.hash_one)
* [`NonZeroI*::is_positive`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroI32.html#method.is_positive)
* [`NonZeroI*::is_negative`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroI32.html#method.is_negative)
* [`NonZeroI*::checked_neg`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroI32.html#method.checked_neg)
* [`NonZeroI*::overflowing_neg`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroI32.html#method.overflowing_neg)
* [`NonZeroI*::saturating_neg`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroI32.html#method.saturating_neg)
* [`NonZeroI*::wrapping_neg`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroI32.html#method.wrapping_neg)
* [`Neg for NonZeroI*`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroI32.html#impl-Neg-for-NonZeroI32)
* [`Neg for &NonZeroI*`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroI32.html#impl-Neg-for-%26NonZeroI32)
* [`From<[T; N]> for (T...)`](https://doc.rust-lang.org/stable/std/primitive.array.html#impl-From%3C%5BT;+1%5D%3E-for-(T,))
  (array to N-tuple for N in 1..=12)
* [`From<(T...)> for [T; N]`](https://doc.rust-lang.org/stable/std/primitive.array.html#impl-From%3C(T,)%3E-for-%5BT;+1%5D)
  (N-tuple to array for N in 1..=12)
* [`windows::io::AsHandle for Box<T>`](https://doc.rust-lang.org/stable/std/os/windows/io/trait.AsHandle.html#impl-AsHandle-for-Box%3CT%3E)
* [`windows::io::AsHandle for Rc<T>`](https://doc.rust-lang.org/stable/std/os/windows/io/trait.AsHandle.html#impl-AsHandle-for-Rc%3CT%3E)
* [`windows::io::AsHandle for Arc<T>`](https://doc.rust-lang.org/stable/std/os/windows/io/trait.AsHandle.html#impl-AsHandle-for-Arc%3CT%3E)
* [`windows::io::AsSocket for Box<T>`](https://doc.rust-lang.org/stable/std/os/windows/io/trait.AsSocket.html#impl-AsSocket-for-Box%3CT%3E)
* [`windows::io::AsSocket for Rc<T>`](https://doc.rust-lang.org/stable/std/os/windows/io/trait.AsSocket.html#impl-AsSocket-for-Rc%3CT%3E)
* [`windows::io::AsSocket for Arc<T>`](https://doc.rust-lang.org/stable/std/os/windows/io/trait.AsSocket.html#impl-AsSocket-for-Arc%3CT%3E)

These APIs are now stable in const contexts:

* [`<*const T>::read`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.read)
* [`<*const T>::read_unaligned`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.read_unaligned)
* [`<*mut T>::read`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.read-1)
* [`<*mut T>::read_unaligned`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.read_unaligned-1)
* [`ptr::read`](https://doc.rust-lang.org/stable/std/ptr/fn.read.html)
* [`ptr::read_unaligned`](https://doc.rust-lang.org/stable/std/ptr/fn.read_unaligned.html)
* [`<[T]>::split_at`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.split_at)

[§](#cargo-27)Cargo
-------------------

* [Allow named debuginfo options in `Cargo.toml`.](https://github.com/rust-lang/cargo/pull/11958/)
* [Add `workspace_default_members` to the output of `cargo metadata`.](https://github.com/rust-lang/cargo/pull/11978/)
* [Automatically inherit workspace fields when running `cargo new`/`cargo init`.](https://github.com/rust-lang/cargo/pull/12069/)

[§](#rustdoc-22)Rustdoc
-----------------------

* [Add a new `rustdoc::unescaped_backticks` lint for broken inline code.](https://github.com/rust-lang/rust/pull/105848/)
* [Support strikethrough with single tildes.](https://github.com/rust-lang/rust/pull/111152/) (`~~old~~` vs. `~new~`)

[§](#misc-3)Misc
----------------

[§](#compatibility-notes-28)Compatibility Notes
-----------------------------------------------

* [Remove structural match from `TypeId`.](https://github.com/rust-lang/rust/pull/103291/)
  Code that uses a constant `TypeId` in a pattern will potentially be broken.
  Known cases have already been fixed – in particular, users of the `log`
  crate’s `kv_unstable` feature should update to `log v0.4.18` or later.
* [Add a `sysroot` crate to represent the standard library crates.](https://github.com/rust-lang/rust/pull/108865/)
  This does not affect stable users, but may require adjustment in tools that build their own standard library.
* [Cargo optimizes its usage under `rustup`.](https://github.com/rust-lang/cargo/pull/11917/) When
  Cargo detects it will run `rustc` pointing to a rustup proxy, it’ll try bypassing the proxy and
  use the underlying binary directly. There are assumptions around the interaction with rustup and
  `RUSTUP_TOOLCHAIN`. However, it’s not expected to affect normal users.
* [When querying a package, Cargo tries only the original name, all hyphens, and all underscores to
  handle misspellings.](https://github.com/rust-lang/cargo/pull/12083/) Previously, Cargo tried each
  combination of hyphens and underscores, causing excessive requests to crates.io.
* Cargo now [disallows `RUSTUP_HOME`](https://github.com/rust-lang/cargo/pull/12101/) and
  [`RUSTUP_TOOLCHAIN`](https://github.com/rust-lang/cargo/pull/12107/) in the `[env]` configuration
  table. This is considered to be not a use case Cargo would like to support, since it will likely
  cause problems or lead to confusion.

[§](#internal-changes-17)Internal Changes
-----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

[§](#version-1700-2023-06-01)Version 1.70.0 (2023-06-01)
========================================================

[§](#language-30)Language
-------------------------

* [Relax ordering rules for `asm!` operands](https://github.com/rust-lang/rust/pull/105798/)
* [Properly allow macro expanded `format_args` invocations to uses captures](https://github.com/rust-lang/rust/pull/106505/)
* [Lint ambiguous glob re-exports](https://github.com/rust-lang/rust/pull/107880/)
* [Perform const and unsafe checking for expressions in `let _ = expr` position.](https://github.com/rust-lang/rust/pull/102256/)

[§](#compiler-27)Compiler
-------------------------

* [Extend -Cdebuginfo with new options and named aliases](https://github.com/rust-lang/rust/pull/109808/)
  This provides a smaller version of debuginfo for cases that only need line number information
  (`-Cdebuginfo=line-tables-only`), which may eventually become the default for `-Cdebuginfo=1`.
* [Make `unused_allocation` lint against `Box::new` too](https://github.com/rust-lang/rust/pull/104363/)
* [Detect uninhabited types early in const eval](https://github.com/rust-lang/rust/pull/109435/)
* [Switch to LLD as default linker for {arm,thumb}v4t-none-eabi](https://github.com/rust-lang/rust/pull/109721/)
* [Add tier 3 target `loongarch64-unknown-linux-gnu`](https://github.com/rust-lang/rust/pull/96971)
* [Add tier 3 target for `i586-pc-nto-qnx700` (QNX Neutrino RTOS, version 7.0)](https://github.com/rust-lang/rust/pull/109173/),
* [Insert alignment checks for pointer dereferences as debug assertions](https://github.com/rust-lang/rust/pull/98112)
  This catches undefined behavior at runtime, and may cause existing code to fail.

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-29)Libraries
---------------------------

* [Document NonZeroXxx layout guarantees](https://github.com/rust-lang/rust/pull/94786/)
* [Windows: make `Command` prefer non-verbatim paths](https://github.com/rust-lang/rust/pull/96391/)
* [Implement Default for some alloc/core iterators](https://github.com/rust-lang/rust/pull/99929/)
* [Fix handling of trailing bare CR in str::lines](https://github.com/rust-lang/rust/pull/100311/)
* [allow negative numeric literals in `concat!`](https://github.com/rust-lang/rust/pull/106844/)
* [Add documentation about the memory layout of `Cell`](https://github.com/rust-lang/rust/pull/106921/)
* [Use `partial_cmp` to implement tuple `lt`/`le`/`ge`/`gt`](https://github.com/rust-lang/rust/pull/108157/)
* [Stabilize `atomic_as_ptr`](https://github.com/rust-lang/rust/pull/108419/)
* [Stabilize `nonnull_slice_from_raw_parts`](https://github.com/rust-lang/rust/pull/97506/)
* [Partial stabilization of `once_cell`](https://github.com/rust-lang/rust/pull/105587/)
* [Stabilize `nonzero_min_max`](https://github.com/rust-lang/rust/pull/106633/)
* [Flatten/inline format\_args!() and (string and int) literal arguments into format\_args!()](https://github.com/rust-lang/rust/pull/106824/)
* [Stabilize movbe target feature](https://github.com/rust-lang/rust/pull/107711/)
* [don’t splice from files into pipes in io::copy](https://github.com/rust-lang/rust/pull/108283/)
* [Add a builtin unstable `FnPtr` trait that is implemented for all function pointers](https://github.com/rust-lang/rust/pull/108080/)
  This extends `Debug`, `Pointer`, `Hash`, `PartialEq`, `Eq`, `PartialOrd`, and `Ord`
  implementations for function pointers with all ABIs.

[§](#stabilized-apis-30)Stabilized APIs
---------------------------------------

* [`NonZero*::MIN/MAX`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroI8.html#associatedconstant.MIN)
* [`BinaryHeap::retain`](https://doc.rust-lang.org/stable/std/collections/struct.BinaryHeap.html#method.retain)
* [`Default for std::collections::binary_heap::IntoIter`](https://doc.rust-lang.org/stable/std/collections/binary_heap/struct.IntoIter.html)
* [`Default for std::collections::btree_map::{IntoIter, Iter, IterMut}`](https://doc.rust-lang.org/stable/std/collections/btree_map/struct.IntoIter.html)
* [`Default for std::collections::btree_map::{IntoKeys, Keys}`](https://doc.rust-lang.org/stable/std/collections/btree_map/struct.IntoKeys.html)
* [`Default for std::collections::btree_map::{IntoValues, Values}`](https://doc.rust-lang.org/stable/std/collections/btree_map/struct.IntoValues.html)
* [`Default for std::collections::btree_map::Range`](https://doc.rust-lang.org/stable/std/collections/btree_map/struct.Range.html)
* [`Default for std::collections::btree_set::{IntoIter, Iter}`](https://doc.rust-lang.org/stable/std/collections/btree_set/struct.IntoIter.html)
* [`Default for std::collections::btree_set::Range`](https://doc.rust-lang.org/stable/std/collections/btree_set/struct.Range.html)
* [`Default for std::collections::linked_list::{IntoIter, Iter, IterMut}`](https://doc.rust-lang.org/stable/alloc/collections/linked_list/struct.IntoIter.html)
* [`Default for std::vec::IntoIter`](https://doc.rust-lang.org/stable/alloc/vec/struct.IntoIter.html#impl-Default-for-IntoIter%3CT,+A%3E)
* [`Default for std::iter::Chain`](https://doc.rust-lang.org/stable/std/iter/struct.Chain.html)
* [`Default for std::iter::Cloned`](https://doc.rust-lang.org/stable/std/iter/struct.Cloned.html)
* [`Default for std::iter::Copied`](https://doc.rust-lang.org/stable/std/iter/struct.Copied.html)
* [`Default for std::iter::Enumerate`](https://doc.rust-lang.org/stable/std/iter/struct.Enumerate.html)
* [`Default for std::iter::Flatten`](https://doc.rust-lang.org/stable/std/iter/struct.Flatten.html)
* [`Default for std::iter::Fuse`](https://doc.rust-lang.org/stable/std/iter/struct.Fuse.html)
* [`Default for std::iter::Rev`](https://doc.rust-lang.org/stable/std/iter/struct.Rev.html)
* [`Default for std::slice::Iter`](https://doc.rust-lang.org/stable/std/slice/struct.Iter.html)
* [`Default for std::slice::IterMut`](https://doc.rust-lang.org/stable/std/slice/struct.IterMut.html)
* [`Rc::into_inner`](https://doc.rust-lang.org/stable/alloc/rc/struct.Rc.html#method.into_inner)
* [`Arc::into_inner`](https://doc.rust-lang.org/stable/alloc/sync/struct.Arc.html#method.into_inner)
* [`std::cell::OnceCell`](https://doc.rust-lang.org/stable/std/cell/struct.OnceCell.html)
* [`Option::is_some_and`](https://doc.rust-lang.org/stable/std/option/enum.Option.html#method.is_some_and)
* [`NonNull::slice_from_raw_parts`](https://doc.rust-lang.org/stable/std/ptr/struct.NonNull.html#method.slice_from_raw_parts)
* [`Result::is_ok_and`](https://doc.rust-lang.org/stable/std/result/enum.Result.html#method.is_ok_and)
* [`Result::is_err_and`](https://doc.rust-lang.org/stable/std/result/enum.Result.html#method.is_err_and)
* [`std::sync::atomic::Atomic*::as_ptr`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicU8.html#method.as_ptr)
* [`std::io::IsTerminal`](https://doc.rust-lang.org/stable/std/io/trait.IsTerminal.html)
* [`std::os::linux::net::SocketAddrExt`](https://doc.rust-lang.org/stable/std/os/linux/net/trait.SocketAddrExt.html)
* [`std::os::unix::net::UnixDatagram::bind_addr`](https://doc.rust-lang.org/stable/std/os/unix/net/struct.UnixDatagram.html#method.bind_addr)
* [`std::os::unix::net::UnixDatagram::connect_addr`](https://doc.rust-lang.org/stable/std/os/unix/net/struct.UnixDatagram.html#method.connect_addr)
* [`std::os::unix::net::UnixDatagram::send_to_addr`](https://doc.rust-lang.org/stable/std/os/unix/net/struct.UnixDatagram.html#method.send_to_addr)
* [`std::os::unix::net::UnixListener::bind_addr`](https://doc.rust-lang.org/stable/std/os/unix/net/struct.UnixListener.html#method.bind_addr)
* [`std::path::Path::as_mut_os_str`](https://doc.rust-lang.org/stable/std/path/struct.Path.html#method.as_mut_os_str)
* [`std::sync::OnceLock`](https://doc.rust-lang.org/stable/std/sync/struct.OnceLock.html)

[§](#cargo-28)Cargo
-------------------

* [Add `CARGO_PKG_README`](https://github.com/rust-lang/cargo/pull/11645/)
* [Make `sparse` the default protocol for crates.io](https://github.com/rust-lang/cargo/pull/11791/)
* [Accurately show status when downgrading dependencies](https://github.com/rust-lang/cargo/pull/11839/)
* [Use registry.default for login/logout](https://github.com/rust-lang/cargo/pull/11949/)
* [Stabilize `cargo logout`](https://github.com/rust-lang/cargo/pull/11950/)

[§](#misc-4)Misc
----------------

* [Stabilize rustdoc `--test-run-directory`](https://github.com/rust-lang/rust/pull/103682/)

[§](#compatibility-notes-29)Compatibility Notes
-----------------------------------------------

* [Prevent stable `libtest` from supporting `-Zunstable-options`](https://github.com/rust-lang/rust/pull/109044/)
* [Perform const and unsafe checking for expressions in `let _ = expr` position.](https://github.com/rust-lang/rust/pull/102256/)
* [WebAssembly targets enable `sign-ext` and `mutable-globals` features in codegen](https://github.com/rust-lang/rust/issues/109807)
  This may cause incompatibility with older execution environments.
* [Insert alignment checks for pointer dereferences as debug assertions](https://github.com/rust-lang/rust/pull/98112)
  This catches undefined behavior at runtime, and may cause existing code to fail.

[§](#internal-changes-18)Internal Changes
-----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Upgrade to LLVM 16](https://github.com/rust-lang/rust/pull/109474/)
* [Use SipHash-1-3 instead of SipHash-2-4 for StableHasher](https://github.com/rust-lang/rust/pull/107925/)

[§](#version-1690-2023-04-20)Version 1.69.0 (2023-04-20)
========================================================

[§](#language-31)Language
-------------------------

* [Deriving built-in traits on packed structs works with `Copy` fields.](https://github.com/rust-lang/rust/pull/104429/)
* [Stabilize the `cmpxchg16b` target feature on x86 and x86\_64.](https://github.com/rust-lang/rust/pull/106774/)
* [Improve analysis of trait bounds for associated types.](https://github.com/rust-lang/rust/pull/103695/)
* [Allow associated types to be used as union fields.](https://github.com/rust-lang/rust/pull/106938/)
* [Allow `Self: Autotrait` bounds on dyn-safe trait methods.](https://github.com/rust-lang/rust/pull/107082/)
* [Treat `str` as containing `[u8]` for auto trait purposes.](https://github.com/rust-lang/rust/pull/107941/)

[§](#compiler-28)Compiler
-------------------------

* [Upgrade `*-pc-windows-gnu` on CI to mingw-w64 v10 and GCC 12.2.](https://github.com/rust-lang/rust/pull/100178/)
* [Rework min\_choice algorithm of member constraints.](https://github.com/rust-lang/rust/pull/105300/)
* [Support `true` and `false` as boolean flags in compiler arguments.](https://github.com/rust-lang/rust/pull/107043/)
* [Default `repr(C)` enums to `c_int` size.](https://github.com/rust-lang/rust/pull/107592/)

[§](#libraries-30)Libraries
---------------------------

* [Implement the unstable `DispatchFromDyn` for cell types, allowing downstream experimentation with custom method receivers.](https://github.com/rust-lang/rust/pull/97373/)
* [Document that `fmt::Arguments::as_str()` may return `Some(_)` in more cases after optimization, subject to change.](https://github.com/rust-lang/rust/pull/106823/)
* [Implement `AsFd` and `AsRawFd` for `Rc`.](https://github.com/rust-lang/rust/pull/107317/)

[§](#stabilized-apis-31)Stabilized APIs
---------------------------------------

* [`CStr::from_bytes_until_nul`](https://doc.rust-lang.org/stable/core/ffi/struct.CStr.html#method.from_bytes_until_nul)
* [`core::ffi::FromBytesUntilNulError`](https://doc.rust-lang.org/stable/core/ffi/struct.FromBytesUntilNulError.html)

These APIs are now stable in const contexts:

* [`SocketAddr::new`](https://doc.rust-lang.org/stable/std/net/enum.SocketAddr.html#method.new)
* [`SocketAddr::ip`](https://doc.rust-lang.org/stable/std/net/enum.SocketAddr.html#method.ip)
* [`SocketAddr::port`](https://doc.rust-lang.org/stable/std/net/enum.SocketAddr.html#method.port)
* [`SocketAddr::is_ipv4`](https://doc.rust-lang.org/stable/std/net/enum.SocketAddr.html#method.is_ipv4)
* [`SocketAddr::is_ipv6`](https://doc.rust-lang.org/stable/std/net/enum.SocketAddr.html#method.is_ipv6)
* [`SocketAddrV4::new`](https://doc.rust-lang.org/stable/std/net/struct.SocketAddrV4.html#method.new)
* [`SocketAddrV4::ip`](https://doc.rust-lang.org/stable/std/net/struct.SocketAddrV4.html#method.ip)
* [`SocketAddrV4::port`](https://doc.rust-lang.org/stable/std/net/struct.SocketAddrV4.html#method.port)
* [`SocketAddrV6::new`](https://doc.rust-lang.org/stable/std/net/struct.SocketAddrV6.html#method.new)
* [`SocketAddrV6::ip`](https://doc.rust-lang.org/stable/std/net/struct.SocketAddrV6.html#method.ip)
* [`SocketAddrV6::port`](https://doc.rust-lang.org/stable/std/net/struct.SocketAddrV6.html#method.port)
* [`SocketAddrV6::flowinfo`](https://doc.rust-lang.org/stable/std/net/struct.SocketAddrV6.html#method.flowinfo)
* [`SocketAddrV6::scope_id`](https://doc.rust-lang.org/stable/std/net/struct.SocketAddrV6.html#method.scope_id)

[§](#cargo-29)Cargo
-------------------

* [Cargo now suggests `cargo fix` or `cargo clippy --fix` when compilation warnings are auto-fixable.](https://github.com/rust-lang/cargo/pull/11558/)
* [Cargo now suggests `cargo add` if you try to install a library crate.](https://github.com/rust-lang/cargo/pull/11410/)
* [Cargo now sets the `CARGO_BIN_NAME` environment variable also for binary examples.](https://github.com/rust-lang/cargo/pull/11705/)

[§](#rustdoc-23)Rustdoc
-----------------------

* [Vertically compact trait bound formatting.](https://github.com/rust-lang/rust/pull/102842/)
* [Only include stable lints in `rustdoc::all` group.](https://github.com/rust-lang/rust/pull/106316/)
* [Compute maximum Levenshtein distance based on the query.](https://github.com/rust-lang/rust/pull/107141/)
* [Remove inconsistently-present sidebar tooltips.](https://github.com/rust-lang/rust/pull/107490/)
* [Search by macro when query ends with `!`.](https://github.com/rust-lang/rust/pull/108143/)

[§](#compatibility-notes-30)Compatibility Notes
-----------------------------------------------

* [The `rust-analysis` component from `rustup` now only contains a warning placeholder.](https://github.com/rust-lang/rust/pull/101841/) This was primarily intended for RLS, and the corresponding `-Zsave-analysis` flag has been removed from the compiler as well.
* [Unaligned references to packed fields are now a hard error.](https://github.com/rust-lang/rust/pull/102513/) This has been a warning since 1.53, and denied by default with a future-compatibility warning since 1.62.
* [Update the minimum external LLVM to 14.](https://github.com/rust-lang/rust/pull/107573/)
* [Cargo now emits errors on invalid characters in a registry token.](https://github.com/rust-lang/cargo/pull/11600/)
* [When `default-features` is set to false of a workspace dependency, and an inherited dependency of a member has `default-features = true`, Cargo will enable default features of that dependency.](https://github.com/rust-lang/cargo/pull/11409/)
* [Cargo denies `CARGO_HOME` in the `[env]` configuration table. Cargo itself doesn’t pick up this value, but recursive calls to cargo would, which was not intended.](https://github.com/rust-lang/cargo/pull/11644/)
* [Debuginfo for build dependencies is now off if not explicitly set. This is expected to improve the overall build time.](https://github.com/rust-lang/cargo/pull/11252/)
* [The Rust distribution no longer always includes rustdoc](https://github.com/rust-lang/rust/pull/106886)
  If `tools = [...]` is set in bootstrap.toml, we will respect a missing rustdoc in that list. By
  default rustdoc remains included. To retain the prior behavior explicitly add `"rustdoc"` to the
  list.

[§](#internal-changes-19)Internal Changes
-----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Move `format_args!()` into AST (and expand it during AST lowering)](https://github.com/rust-lang/rust/pull/106745/)

[§](#version-1682-2023-03-28)Version 1.68.2 (2023-03-28)
========================================================

* [Update the GitHub RSA host key bundled within Cargo](https://github.com/rust-lang/cargo/pull/11883).
  The key was [rotated by GitHub](https://github.blog/2023-03-23-we-updated-our-rsa-ssh-host-key/)
  on 2023-03-24 after the old one leaked.
* [Mark the old GitHub RSA host key as revoked](https://github.com/rust-lang/cargo/pull/11889).
  This will prevent Cargo from accepting the leaked key even when trusted by
  the system.
* [Add support for `@revoked` and a better error message for `@cert-authority` in Cargo’s SSH host key verification](https://github.com/rust-lang/cargo/pull/11635)

[§](#version-1681-2023-03-23)Version 1.68.1 (2023-03-23)
========================================================

* [Fix miscompilation in produced Windows MSVC artifacts](https://github.com/rust-lang/rust/pull/109094)
  This was introduced by enabling ThinLTO for the distributed rustc which led
  to miscompilations in the resulting binary. Currently this is believed to be
  limited to the -Zdylib-lto flag used for rustc compilation, rather than a
  general bug in ThinLTO, so only rustc artifacts should be affected.
* [Fix –enable-local-rust builds](https://github.com/rust-lang/rust/pull/109111/)
* [Treat `$prefix-clang` as `clang` in linker detection code](https://github.com/rust-lang/rust/pull/109156)
* [Fix panic in compiler code](https://github.com/rust-lang/rust/pull/108162)

[§](#version-1680-2023-03-09)Version 1.68.0 (2023-03-09)
========================================================

[§](#language-32)Language
-------------------------

* [Stabilize default\_alloc\_error\_handler](https://github.com/rust-lang/rust/pull/102318/)
  This allows usage of `alloc` on stable without requiring the
  definition of a handler for allocation failure. Defining custom handlers is still unstable.
* [Stabilize `efiapi` calling convention.](https://github.com/rust-lang/rust/pull/105795/)
* [Remove implicit promotion for types with drop glue](https://github.com/rust-lang/rust/pull/105085/)

[§](#compiler-29)Compiler
-------------------------

* [Change `bindings_with_variant_name` to deny-by-default](https://github.com/rust-lang/rust/pull/104154/)
* [Allow .. to be parsed as let initializer](https://github.com/rust-lang/rust/pull/105701/)
* [Add `armv7-sony-vita-newlibeabihf` as a tier 3 target](https://github.com/rust-lang/rust/pull/105712/)
* [Always check alignment during compile-time const evaluation](https://github.com/rust-lang/rust/pull/104616/)
* [Disable “split dwarf inlining” by default.](https://github.com/rust-lang/rust/pull/106709/)
* [Add vendor to Fuchsia’s target triple](https://github.com/rust-lang/rust/pull/106429/)
* [Enable sanitizers for s390x-linux](https://github.com/rust-lang/rust/pull/107127/)

[§](#libraries-31)Libraries
---------------------------

* [Loosen the bound on the Debug implementation of Weak.](https://github.com/rust-lang/rust/pull/90291/)
* [Make `std::task::Context` !Send and !Sync](https://github.com/rust-lang/rust/pull/95985/)
* [PhantomData layout guarantees](https://github.com/rust-lang/rust/pull/104081/)
* [Don’t derive Debug for `OnceWith` & `RepeatWith`](https://github.com/rust-lang/rust/pull/104163/)
* [Implement DerefMut for PathBuf](https://github.com/rust-lang/rust/pull/105018/)
* [Add O(1) `Vec -> VecDeque` conversion guarantee](https://github.com/rust-lang/rust/pull/105128/)
* [Leak amplification for peek\_mut() to ensure BinaryHeap’s invariant is always met](https://github.com/rust-lang/rust/pull/105851/)

[§](#stabilized-apis-32)Stabilized APIs
---------------------------------------

* [`{core,std}::pin::pin!`](https://doc.rust-lang.org/stable/std/pin/macro.pin.html)
* [`impl From<bool> for {f32,f64}`](https://doc.rust-lang.org/stable/std/primitive.f32.html#impl-From%3Cbool%3E-for-f32)
* [`std::path::MAIN_SEPARATOR_STR`](https://doc.rust-lang.org/stable/std/path/constant.MAIN_SEPARATOR_STR.html)
* [`impl DerefMut for PathBuf`](https://doc.rust-lang.org/stable/std/path/struct.PathBuf.html#impl-DerefMut-for-PathBuf)

These APIs are now stable in const contexts:

* [`VecDeque::new`](https://doc.rust-lang.org/stable/std/collections/struct.VecDeque.html#method.new)

[§](#cargo-30)Cargo
-------------------

* [Stabilize sparse registry support for crates.io](https://github.com/rust-lang/cargo/pull/11224/)
* [`cargo build --verbose` tells you more about why it recompiles.](https://github.com/rust-lang/cargo/pull/11407/)
* [Show progress of crates.io index update even `net.git-fetch-with-cli` option enabled](https://github.com/rust-lang/cargo/pull/11579/)

[§](#misc-5)Misc
----------------

[§](#compatibility-notes-31)Compatibility Notes
-----------------------------------------------

* [Only support Android NDK 25 or newer](https://blog.rust-lang.org/2023/01/09/android-ndk-update-r25.html)
* [Add `SEMICOLON_IN_EXPRESSIONS_FROM_MACROS` to future-incompat report](https://github.com/rust-lang/rust/pull/103418/)
* [Only specify `--target` by default for `-Zgcc-ld=lld` on wasm](https://github.com/rust-lang/rust/pull/101792/)
* [Bump `IMPLIED_BOUNDS_ENTAILMENT` to Deny + ReportNow](https://github.com/rust-lang/rust/pull/106465/)
* [`std::task::Context` no longer implements Send and Sync](https://github.com/rust-lang/rust/pull/95985)

[§](#internal-changes-20)Internal Changes
-----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Encode spans relative to the enclosing item](https://github.com/rust-lang/rust/pull/84762/)
* [Don’t normalize in AstConv](https://github.com/rust-lang/rust/pull/101947/)
* [Find the right lower bound region in the scenario of partial order relations](https://github.com/rust-lang/rust/pull/104765/)
* [Fix impl block in const expr](https://github.com/rust-lang/rust/pull/104889/)
* [Check ADT fields for copy implementations considering regions](https://github.com/rust-lang/rust/pull/105102/)
* [rustdoc: simplify JS search routine by not messing with lev distance](https://github.com/rust-lang/rust/pull/105796/)
* [Enable ThinLTO for rustc on `x86_64-pc-windows-msvc`](https://github.com/rust-lang/rust/pull/103591/)
* [Enable ThinLTO for rustc on `x86_64-apple-darwin`](https://github.com/rust-lang/rust/pull/103647/)

[§](#version-1671-2023-02-09)Version 1.67.1 (2023-02-09)
========================================================

* [Fix interoperability with thin archives.](https://github.com/rust-lang/rust/pull/107360)
* [Fix an internal error in the compiler build process.](https://github.com/rust-lang/rust/pull/105624)
* [Downgrade `clippy::uninlined_format_args` to pedantic.](https://github.com/rust-lang/rust-clippy/pull/10265)

[§](#version-1670-2023-01-26)Version 1.67.0 (2023-01-26)
========================================================

[§](#language-33)Language
-------------------------

* [Make `Sized` predicates coinductive, allowing cycles.](https://github.com/rust-lang/rust/pull/100386/)
* [`#[must_use]` annotations on `async fn` also affect the `Future::Output`.](https://github.com/rust-lang/rust/pull/100633/)
* [Elaborate supertrait obligations when deducing closure signatures.](https://github.com/rust-lang/rust/pull/101834/)
* [Invalid literals are no longer an error under `cfg(FALSE)`.](https://github.com/rust-lang/rust/pull/102944/)
* [Unreserve braced enum variants in value namespace.](https://github.com/rust-lang/rust/pull/103578/)

[§](#compiler-30)Compiler
-------------------------

* [Enable varargs support for calling conventions other than `C` or `cdecl`.](https://github.com/rust-lang/rust/pull/97971/)
* [Add new MIR constant propagation based on dataflow analysis.](https://github.com/rust-lang/rust/pull/101168/)
* [Optimize field ordering by grouping m\*2^n-sized fields with equivalently aligned ones.](https://github.com/rust-lang/rust/pull/102750/)
* [Stabilize native library modifier `verbatim`.](https://github.com/rust-lang/rust/pull/104360/)

Added, updated, and removed targets:

* [Add a tier 3 target for PowerPC on AIX](https://github.com/rust-lang/rust/pull/102293/), `powerpc64-ibm-aix`.
* [Add a tier 3 target for the Sony PlayStation 1](https://github.com/rust-lang/rust/pull/102689/), `mipsel-sony-psx`.
* [Add tier 3 `no_std` targets for the QNX Neutrino RTOS](https://github.com/rust-lang/rust/pull/102701/),
  `aarch64-unknown-nto-qnx710` and `x86_64-pc-nto-qnx710`.
* [Promote UEFI targets to tier 2](https://github.com/rust-lang/rust/pull/103933/), `aarch64-unknown-uefi`, `i686-unknown-uefi`, and `x86_64-unknown-uefi`.
* [Remove tier 3 `linuxkernel` targets](https://github.com/rust-lang/rust/pull/104015/) (not used by the actual kernel).

Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html)
for more information on Rust’s tiered platform support.

[§](#libraries-32)Libraries
---------------------------

* [Merge `crossbeam-channel` into `std::sync::mpsc`.](https://github.com/rust-lang/rust/pull/93563/)
* [Fix inconsistent rounding of 0.5 when formatted to 0 decimal places.](https://github.com/rust-lang/rust/pull/102935/)
* [Derive `Eq` and `Hash` for `ControlFlow`.](https://github.com/rust-lang/rust/pull/103084/)
* [Don’t build `compiler_builtins` with `-C panic=abort`.](https://github.com/rust-lang/rust/pull/103786/)

[§](#stabilized-apis-33)Stabilized APIs
---------------------------------------

* [`{integer}::checked_ilog`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.checked_ilog)
* [`{integer}::checked_ilog2`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.checked_ilog2)
* [`{integer}::checked_ilog10`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.checked_ilog10)
* [`{integer}::ilog`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.ilog)
* [`{integer}::ilog2`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.ilog2)
* [`{integer}::ilog10`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.ilog10)
* [`NonZeroU*::ilog2`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroU32.html#method.ilog2)
* [`NonZeroU*::ilog10`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroU32.html#method.ilog10)
* [`NonZero*::BITS`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroU32.html#associatedconstant.BITS)

These APIs are now stable in const contexts:

* [`char::from_u32`](https://doc.rust-lang.org/stable/std/primitive.char.html#method.from_u32)
* [`char::from_digit`](https://doc.rust-lang.org/stable/std/primitive.char.html#method.from_digit)
* [`char::to_digit`](https://doc.rust-lang.org/stable/std/primitive.char.html#method.to_digit)
* [`core::char::from_u32`](https://doc.rust-lang.org/stable/core/char/fn.from_u32.html)
* [`core::char::from_digit`](https://doc.rust-lang.org/stable/core/char/fn.from_digit.html)

[§](#compatibility-notes-32)Compatibility Notes
-----------------------------------------------

* [The layout of `repr(Rust)` types now groups m\*2^n-sized fields with
  equivalently aligned ones.](https://github.com/rust-lang/rust/pull/102750/)
  This is intended to be an optimization, but it is also known to increase type
  sizes in a few cases for the placement of enum tags. As a reminder, the layout
  of `repr(Rust)` types is an implementation detail, subject to change.
* [0.5 now rounds to 0 when formatted to 0 decimal places.](https://github.com/rust-lang/rust/pull/102935/)
  This makes it consistent with the rest of floating point formatting that
  rounds ties toward even digits.
* [Chains of `&&` and `||` will now drop temporaries from their sub-expressions in
  evaluation order, left-to-right.](https://github.com/rust-lang/rust/pull/103293/)
  Previously, it was “twisted” such that the *first* expression dropped its
  temporaries *last*, after all of the other expressions dropped in order.
* [Underscore suffixes on string literals are now a hard error.](https://github.com/rust-lang/rust/pull/103914/)
  This has been a future-compatibility warning since 1.20.0.
* [Stop passing `-export-dynamic` to `wasm-ld`.](https://github.com/rust-lang/rust/pull/105405/)
* [`main` is now mangled as `__main_void` on `wasm32-wasi`.](https://github.com/rust-lang/rust/pull/105468/)
* [Cargo now emits an error if there are multiple registries in the configuration
  with the same index URL.](https://github.com/rust-lang/cargo/pull/10592)

[§](#internal-changes-21)Internal Changes
-----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Rewrite LLVM’s archive writer in Rust.](https://github.com/rust-lang/rust/pull/97485/)

[§](#version-1661-2023-01-10)Version 1.66.1 (2023-01-10)
========================================================

* Added validation of SSH host keys for git URLs in Cargo ([CVE-2022-46176](https://www.cve.org/CVERecord?id=CVE-2022-46176))

[§](#version-1660-2022-12-15)Version 1.66.0 (2022-12-15)
========================================================

[§](#language-34)Language
-------------------------

* [Permit specifying explicit discriminants on all `repr(Int)` enums](https://github.com/rust-lang/rust/pull/95710/)

  ```
  #[repr(u8)]
  enum Foo {
      A(u8) = 0,
      B(i8) = 1,
      C(bool) = 42,
  }
  ```
* [Allow transmutes between the same type differing only in lifetimes](https://github.com/rust-lang/rust/pull/101520/)
* [Change constant evaluation errors from a deny-by-default lint to a hard error](https://github.com/rust-lang/rust/pull/102091/)
* [Trigger `must_use` on `impl Trait` for supertraits](https://github.com/rust-lang/rust/pull/102287/)
  This makes `impl ExactSizeIterator` respect the existing `#[must_use]` annotation on `Iterator`.
* [Allow `..=X` in patterns](https://github.com/rust-lang/rust/pull/102275/)
* [Uplift `clippy::for_loops_over_fallibles` lint into rustc](https://github.com/rust-lang/rust/pull/99696/)
* [Stabilize `sym` operands in inline assembly](https://github.com/rust-lang/rust/pull/103168/)
* [Update to Unicode 15](https://github.com/rust-lang/rust/pull/101912/)
* [Opaque types no longer imply lifetime bounds](https://github.com/rust-lang/rust/pull/95474/)
  This is a soundness fix which may break code that was erroneously relying on this behavior.

[§](#compiler-31)Compiler
-------------------------

* [Add armv5te-none-eabi and thumbv5te-none-eabi tier 3 targets](https://github.com/rust-lang/rust/pull/101329/)
  + Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
    information on Rust’s tiered platform support.
* [Add support for linking against macOS universal libraries](https://github.com/rust-lang/rust/pull/98736)

[§](#libraries-33)Libraries
---------------------------

* [Fix `#[derive(Default)]` on a generic `#[default]` enum adding unnecessary `Default` bounds](https://github.com/rust-lang/rust/pull/101040/)
* [Update to Unicode 15](https://github.com/rust-lang/rust/pull/101821/)

[§](#stabilized-apis-34)Stabilized APIs
---------------------------------------

* [`proc_macro::Span::source_text`](https://doc.rust-lang.org/stable/proc_macro/struct.Span.html#method.source_text)
* [`uX::{checked_add_signed, overflowing_add_signed, saturating_add_signed, wrapping_add_signed}`](https://doc.rust-lang.org/stable/std/primitive.u8.html#method.checked_add_signed)
* [`iX::{checked_add_unsigned, overflowing_add_unsigned, saturating_add_unsigned, wrapping_add_unsigned}`](https://doc.rust-lang.org/stable/std/primitive.i8.html#method.checked_add_unsigned)
* [`iX::{checked_sub_unsigned, overflowing_sub_unsigned, saturating_sub_unsigned, wrapping_sub_unsigned}`](https://doc.rust-lang.org/stable/std/primitive.i8.html#method.checked_sub_unsigned)
* [`BTreeSet::{first, last, pop_first, pop_last}`](https://doc.rust-lang.org/stable/std/collections/struct.BTreeSet.html#method.first)
* [`BTreeMap::{first_key_value, last_key_value, first_entry, last_entry, pop_first, pop_last}`](https://doc.rust-lang.org/stable/std/collections/struct.BTreeMap.html#method.first_key_value)
* [Add `AsFd` implementations for stdio lock types on WASI.](https://github.com/rust-lang/rust/pull/101768/)
* [`impl TryFrom<Vec<T>> for Box<[T; N]>`](https://doc.rust-lang.org/stable/std/boxed/struct.Box.html#impl-TryFrom%3CVec%3CT%2C%20Global%3E%3E-for-Box%3C%5BT%3B%20N%5D%2C%20Global%3E)
* [`core::hint::black_box`](https://doc.rust-lang.org/stable/std/hint/fn.black_box.html)
* [`Duration::try_from_secs_{f32,f64}`](https://doc.rust-lang.org/stable/std/time/struct.Duration.html#method.try_from_secs_f32)
* [`Option::unzip`](https://doc.rust-lang.org/stable/std/option/enum.Option.html#method.unzip)
* [`std::os::fd`](https://doc.rust-lang.org/stable/std/os/fd/index.html)

[§](#rustdoc-24)Rustdoc
-----------------------

* [Add Rustdoc warning for invalid HTML tags in the documentation](https://github.com/rust-lang/rust/pull/101720/)

[§](#cargo-31)Cargo
-------------------

* [Added `cargo remove` to remove dependencies from Cargo.toml](https://doc.rust-lang.org/nightly/cargo/commands/cargo-remove.html)
* [`cargo publish` now waits for the new version to be downloadable before exiting](https://github.com/rust-lang/cargo/pull/11062)

See [detailed release notes](https://github.com/rust-lang/cargo/blob/master/CHANGELOG.md#cargo-166-2022-12-15) for more.

[§](#compatibility-notes-33)Compatibility Notes
-----------------------------------------------

* [Only apply `ProceduralMasquerade` hack to older versions of `rental`](https://github.com/rust-lang/rust/pull/94063/)
* [Don’t export `__heap_base` and `__data_end` on wasm32-wasi.](https://github.com/rust-lang/rust/pull/102385/)
* [Don’t export `__wasm_init_memory` on WebAssembly.](https://github.com/rust-lang/rust/pull/102426/)
* [Only export `__tls_*` on wasm32-unknown-unknown.](https://github.com/rust-lang/rust/pull/102440/)
* [Don’t link to `libresolv` in libstd on Darwin](https://github.com/rust-lang/rust/pull/102766/)
* [Update libstd’s libc to 0.2.135 (to make `libstd` no longer pull in `libiconv.dylib` on Darwin)](https://github.com/rust-lang/rust/pull/103277/)
* [Opaque types no longer imply lifetime bounds](https://github.com/rust-lang/rust/pull/95474/)
  This is a soundness fix which may break code that was erroneously relying on this behavior.
* [Make `order_dependent_trait_objects` show up in future-breakage reports](https://github.com/rust-lang/rust/pull/102635/)
* [Change std::process::Command spawning to default to inheriting the parent’s signal mask](https://github.com/rust-lang/rust/pull/101077/)

[§](#internal-changes-22)Internal Changes
-----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Enable BOLT for LLVM compilation](https://github.com/rust-lang/rust/pull/94381/)
* [Enable LTO for rustc\_driver.so](https://github.com/rust-lang/rust/pull/101403/)

[§](#version-1650-2022-11-03)Version 1.65.0 (2022-11-03)
========================================================

[§](#language-35)Language
-------------------------

* [Error on `as` casts of enums with `#[non_exhaustive]` variants](https://github.com/rust-lang/rust/pull/92744/)
* [Stabilize `let else`](https://github.com/rust-lang/rust/pull/93628/)
* [Stabilize generic associated types (GATs)](https://github.com/rust-lang/rust/pull/96709/)
* [Add lints `let_underscore_drop` and `let_underscore_lock` from Clippy](https://github.com/rust-lang/rust/pull/97739/)
* [Stabilize `break`ing from arbitrary labeled blocks (“label-break-value”)](https://github.com/rust-lang/rust/pull/99332/)
* [Uninitialized integers, floats, and raw pointers are now considered immediate UB](https://github.com/rust-lang/rust/pull/98919/).
  Usage of `MaybeUninit` is the correct way to work with uninitialized memory.
* [Stabilize raw-dylib for Windows x86\_64, aarch64, and thumbv7a](https://github.com/rust-lang/rust/pull/99916/)
* [Do not allow `Drop` impl on foreign ADTs](https://github.com/rust-lang/rust/pull/99576/)

[§](#compiler-32)Compiler
-------------------------

* [Stabilize -Csplit-debuginfo on Linux](https://github.com/rust-lang/rust/pull/98051/)
* [Use niche-filling optimization even when multiple variants have data](https://github.com/rust-lang/rust/pull/94075/)
* [Associated type projections are now verified to be well-formed prior to resolving the underlying type](https://github.com/rust-lang/rust/pull/99217/#issuecomment-1209365630)
* [Stringify non-shorthand visibility correctly](https://github.com/rust-lang/rust/pull/100350/)
* [Normalize struct field types when unsizing](https://github.com/rust-lang/rust/pull/101831/)
* [Update to LLVM 15](https://github.com/rust-lang/rust/pull/99464/)
* [Fix aarch64 call abi to correctly zeroext when needed](https://github.com/rust-lang/rust/pull/97800/)
* [debuginfo: Generalize C++-like encoding for enums](https://github.com/rust-lang/rust/pull/98393/)
* [Add `special_module_name` lint](https://github.com/rust-lang/rust/pull/94467/)
* [Add support for generating unique profraw files by default when using `-C instrument-coverage`](https://github.com/rust-lang/rust/pull/100384/)
* [Allow dynamic linking for iOS/tvOS targets](https://github.com/rust-lang/rust/pull/100636/)

New targets:

* [Add armv4t-none-eabi as a tier 3 target](https://github.com/rust-lang/rust/pull/100244/)
* [Add powerpc64-unknown-openbsd and riscv64-unknown-openbsd as tier 3 targets](https://github.com/rust-lang/rust/pull/101025/)
  + Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
    information on Rust’s tiered platform support.

[§](#libraries-34)Libraries
---------------------------

* [Don’t generate `PartialEq::ne` in derive(PartialEq)](https://github.com/rust-lang/rust/pull/98655/)
* [Windows RNG: Use `BCRYPT_RNG_ALG_HANDLE` by default](https://github.com/rust-lang/rust/pull/101325/)
* [Forbid mixing `System` with direct system allocator calls](https://github.com/rust-lang/rust/pull/101394/)
* [Document no support for writing to non-blocking stdio/stderr](https://github.com/rust-lang/rust/pull/101416/)
* [`std::layout::Layout` size must not overflow `isize::MAX` when rounded up to `align`](https://github.com/rust-lang/rust/pull/95295)
  This also changes the safety conditions on `Layout::from_size_align_unchecked`.

[§](#stabilized-apis-35)Stabilized APIs
---------------------------------------

* [`std::backtrace::Backtrace`](https://doc.rust-lang.org/stable/std/backtrace/struct.Backtrace.html)
* [`Bound::as_ref`](https://doc.rust-lang.org/stable/std/ops/enum.Bound.html#method.as_ref)
* [`std::io::read_to_string`](https://doc.rust-lang.org/stable/std/io/fn.read_to_string.html)
* [`<*const T>::cast_mut`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.cast_mut)
* [`<*mut T>::cast_const`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.cast_const)

These APIs are now stable in const contexts:

* [`<*const T>::offset_from`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.offset_from)
* [`<*mut T>::offset_from`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.offset_from)

[§](#cargo-32)Cargo
-------------------

* [Apply GitHub fast path even for partial hashes](https://github.com/rust-lang/cargo/pull/10807/)
* [Do not add home bin path to PATH if it’s already there](https://github.com/rust-lang/cargo/pull/11023/)
* [Take priority into account within the pending queue](https://github.com/rust-lang/cargo/pull/11032/).
  This slightly optimizes job scheduling by Cargo, with typically small improvements on larger crate graph builds.

[§](#compatibility-notes-34)Compatibility Notes
-----------------------------------------------

* [`std::layout::Layout` size must not overflow `isize::MAX` when rounded up to `align`](https://github.com/rust-lang/rust/pull/95295).
  This also changes the safety conditions on `Layout::from_size_align_unchecked`.
* [`PollFn` now only implements `Unpin` if the closure is `Unpin`](https://github.com/rust-lang/rust/pull/102737).
  This is a possible breaking change if users were relying on the blanket unpin implementation.
  See discussion on the PR for details of why this change was made.
* [Drop ExactSizeIterator impl from std::char::EscapeAscii](https://github.com/rust-lang/rust/pull/99880)
  This is a backwards-incompatible change to the standard library’s surface
  area, but is unlikely to affect real world usage.
* [Do not consider a single repeated lifetime eligible for elision in the return type](https://github.com/rust-lang/rust/pull/103450)
  This behavior was unintentionally changed in 1.64.0, and this release reverts that change by making this an error again.
* [Reenable disabled early syntax gates as future-incompatibility lints](https://github.com/rust-lang/rust/pull/99935/)
* [Update the minimum external LLVM to 13](https://github.com/rust-lang/rust/pull/100460/)
* [Don’t duplicate file descriptors into stdio fds](https://github.com/rust-lang/rust/pull/101426/)
* [Sunset RLS](https://github.com/rust-lang/rust/pull/100863/)
* [Deny usage of `#![cfg_attr(..., crate_type = ...)]` to set the crate type](https://github.com/rust-lang/rust/pull/99784/)
  This strengthens the forward compatibility lint deprecated\_cfg\_attr\_crate\_type\_name to deny.
* [`llvm-has-rust-patches` allows setting the build system to treat the LLVM as having Rust-specific patches](https://github.com/rust-lang/rust/pull/101072)
  This option may need to be set for distributions that are building Rust with a patched LLVM via `llvm-config`, not the built-in LLVM.
* Combining three or more languages (e.g. Objective C, C++ and Rust) into one binary may hit linker limitations when using `lld`. For more information, see [issue 102754](https://github.com/rust-lang/rust/issues/102754).

[§](#internal-changes-23)Internal Changes
-----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* [Add `x.sh` and `x.ps1` shell scripts](https://github.com/rust-lang/rust/pull/99992/)
* [compiletest: use target cfg instead of hard-coded tables](https://github.com/rust-lang/rust/pull/100260/)
* [Use object instead of LLVM for reading bitcode from rlibs](https://github.com/rust-lang/rust/pull/98100/)
* [Enable MIR inlining for optimized compilations](https://github.com/rust-lang/rust/pull/91743)
  This provides a 3-10% improvement in compiletimes for real world crates. See [perf results](https://perf.rust-lang.org/compare.html?start=aedf78e56b2279cc869962feac5153b6ba7001ed&end=0075bb4fad68e64b6d1be06bf2db366c30bc75e1&stat=instructions:u).

[§](#version-1640-2022-09-22)Version 1.64.0 (2022-09-22)
========================================================

[§](#language-36)Language
-------------------------

* [Unions with mutable references or tuples of allowed types are now allowed](https://github.com/rust-lang/rust/pull/97995/)
* It is now considered valid to deallocate memory pointed to by a shared reference `&T` [if every byte in `T` is inside an `UnsafeCell`](https://github.com/rust-lang/rust/pull/98017/)
* Unused tuple struct fields are now warned against in an allow-by-default lint, [`unused_tuple_struct_fields`](https://github.com/rust-lang/rust/pull/95977/), similar to the existing warning for unused struct fields. This lint will become warn-by-default in the future.

[§](#compiler-33)Compiler
-------------------------

* [Add Nintendo Switch as tier 3 target](https://github.com/rust-lang/rust/pull/88991/)
  + Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
    information on Rust’s tiered platform support.
* [Only compile `#[used]` as llvm.compiler.used for ELF targets](https://github.com/rust-lang/rust/pull/93718/)
* [Add the `--diagnostic-width` compiler flag to define the terminal width.](https://github.com/rust-lang/rust/pull/95635/)
* [Add support for link-flavor `rust-lld` for iOS, tvOS and watchOS](https://github.com/rust-lang/rust/pull/98771/)

[§](#libraries-35)Libraries
---------------------------

* [Remove restrictions on compare-exchange memory ordering.](https://github.com/rust-lang/rust/pull/98383/)
* You can now `write!` or `writeln!` into an `OsString`: [Implement `fmt::Write` for `OsString`](https://github.com/rust-lang/rust/pull/97915/)
* [Make RwLockReadGuard covariant](https://github.com/rust-lang/rust/pull/96820/)
* [Implement `FusedIterator` for `std::net::[Into]Incoming`](https://github.com/rust-lang/rust/pull/97300/)
* [`impl<T: AsRawFd> AsRawFd for {Arc,Box}<T>`](https://github.com/rust-lang/rust/pull/97437/)
* [`ptr::copy` and `ptr::swap` are doing untyped copies](https://github.com/rust-lang/rust/pull/97712/)
* [Add cgroupv1 support to `available_parallelism`](https://github.com/rust-lang/rust/pull/97925/)
* [Mitigate many incorrect uses of `mem::uninitialized`](https://github.com/rust-lang/rust/pull/99182/)

[§](#stabilized-apis-36)Stabilized APIs
---------------------------------------

* [`future::IntoFuture`](https://doc.rust-lang.org/stable/std/future/trait.IntoFuture.html)
* [`future::poll_fn`](https://doc.rust-lang.org/stable/std/future/fn.poll_fn.html)
* [`task::ready!`](https://doc.rust-lang.org/stable/std/task/macro.ready.html)
* [`num::NonZero*::checked_mul`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroUsize.html#method.checked_mul)
* [`num::NonZero*::checked_pow`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroUsize.html#method.checked_pow)
* [`num::NonZero*::saturating_mul`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroUsize.html#method.saturating_mul)
* [`num::NonZero*::saturating_pow`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroUsize.html#method.saturating_pow)
* [`num::NonZeroI*::abs`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroIsize.html#method.abs)
* [`num::NonZeroI*::checked_abs`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroIsize.html#method.checked_abs)
* [`num::NonZeroI*::overflowing_abs`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroIsize.html#method.overflowing_abs)
* [`num::NonZeroI*::saturating_abs`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroIsize.html#method.saturating_abs)
* [`num::NonZeroI*::unsigned_abs`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroIsize.html#method.unsigned_abs)
* [`num::NonZeroI*::wrapping_abs`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroIsize.html#method.wrapping_abs)
* [`num::NonZeroU*::checked_add`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroUsize.html#method.checked_add)
* [`num::NonZeroU*::checked_next_power_of_two`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroUsize.html#method.checked_next_power_of_two)
* [`num::NonZeroU*::saturating_add`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroUsize.html#method.saturating_add)
* [`os::unix::process::CommandExt::process_group`](https://doc.rust-lang.org/stable/std/os/unix/process/trait.CommandExt.html#tymethod.process_group)
* [`os::windows::fs::FileTypeExt::is_symlink_dir`](https://doc.rust-lang.org/stable/std/os/windows/fs/trait.FileTypeExt.html#tymethod.is_symlink_dir)
* [`os::windows::fs::FileTypeExt::is_symlink_file`](https://doc.rust-lang.org/stable/std/os/windows/fs/trait.FileTypeExt.html#tymethod.is_symlink_file)

These types were previously stable in `std::ffi`, but are now also available in `core` and `alloc`:

* [`core::ffi::CStr`](https://doc.rust-lang.org/stable/core/ffi/struct.CStr.html)
* [`core::ffi::FromBytesWithNulError`](https://doc.rust-lang.org/stable/core/ffi/struct.FromBytesWithNulError.html)
* [`alloc::ffi::CString`](https://doc.rust-lang.org/stable/alloc/ffi/struct.CString.html)
* [`alloc::ffi::FromVecWithNulError`](https://doc.rust-lang.org/stable/alloc/ffi/struct.FromVecWithNulError.html)
* [`alloc::ffi::IntoStringError`](https://doc.rust-lang.org/stable/alloc/ffi/struct.IntoStringError.html)
* [`alloc::ffi::NulError`](https://doc.rust-lang.org/stable/alloc/ffi/struct.NulError.html)

These types were previously stable in `std::os::raw`, but are now also available in `core::ffi` and `std::ffi`:

* [`ffi::c_char`](https://doc.rust-lang.org/stable/std/ffi/type.c_char.html)
* [`ffi::c_double`](https://doc.rust-lang.org/stable/std/ffi/type.c_double.html)
* [`ffi::c_float`](https://doc.rust-lang.org/stable/std/ffi/type.c_float.html)
* [`ffi::c_int`](https://doc.rust-lang.org/stable/std/ffi/type.c_int.html)
* [`ffi::c_long`](https://doc.rust-lang.org/stable/std/ffi/type.c_long.html)
* [`ffi::c_longlong`](https://doc.rust-lang.org/stable/std/ffi/type.c_longlong.html)
* [`ffi::c_schar`](https://doc.rust-lang.org/stable/std/ffi/type.c_schar.html)
* [`ffi::c_short`](https://doc.rust-lang.org/stable/std/ffi/type.c_short.html)
* [`ffi::c_uchar`](https://doc.rust-lang.org/stable/std/ffi/type.c_uchar.html)
* [`ffi::c_uint`](https://doc.rust-lang.org/stable/std/ffi/type.c_uint.html)
* [`ffi::c_ulong`](https://doc.rust-lang.org/stable/std/ffi/type.c_ulong.html)
* [`ffi::c_ulonglong`](https://doc.rust-lang.org/stable/std/ffi/type.c_ulonglong.html)
* [`ffi::c_ushort`](https://doc.rust-lang.org/stable/std/ffi/type.c_ushort.html)

These APIs are now usable in const contexts:

* [`slice::from_raw_parts`](https://doc.rust-lang.org/stable/core/slice/fn.from_raw_parts.html)

[§](#cargo-33)Cargo
-------------------

* [Packages can now inherit settings from the workspace so that the settings
  can be centralized in one place.](https://github.com/rust-lang/cargo/pull/10859) See
  [`workspace.package`](https://doc.rust-lang.org/nightly/cargo/reference/workspaces.html#the-workspacepackage-table)
  and
  [`workspace.dependencies`](https://doc.rust-lang.org/nightly/cargo/reference/workspaces.html#the-workspacedependencies-table)
  for more details on how to define these common settings.
* [Cargo commands can now accept multiple `--target` flags to build for
  multiple targets at once](https://github.com/rust-lang/cargo/pull/10766), and the
  [`build.target`](https://doc.rust-lang.org/nightly/cargo/reference/config.html#buildtarget)
  config option may now take an array of multiple targets.
* [The `--jobs` argument can now take a negative number to count backwards from
  the max CPUs.](https://github.com/rust-lang/cargo/pull/10844)
* [`cargo add` will now update `Cargo.lock`.](https://github.com/rust-lang/cargo/pull/10902)
* [Added](https://github.com/rust-lang/cargo/pull/10838) the
  [`--crate-type`](https://doc.rust-lang.org/nightly/cargo/commands/cargo-rustc.html#option-cargo-rustc---crate-type)
  flag to `cargo rustc` to override the crate type.
* [Significantly improved the performance fetching git dependencies from GitHub
  when using a hash in the `rev` field.](https://github.com/rust-lang/cargo/pull/10079)

[§](#misc-6)Misc
----------------

* [The `rust-analyzer` rustup component is now available on the stable channel.](https://github.com/rust-lang/rust/pull/98640/)

[§](#compatibility-notes-35)Compatibility Notes
-----------------------------------------------

* The minimum required versions for all `-linux-gnu` targets are now at least kernel 3.2 and glibc 2.17, for targets that previously supported older versions: [Increase the minimum linux-gnu versions](https://github.com/rust-lang/rust/pull/95026/)
* [Network primitives are now implemented with the ideal Rust layout, not the C system layout](https://github.com/rust-lang/rust/pull/78802/). This can cause problems when transmuting the types.
* [Add assertion that `transmute_copy`’s `U` is not larger than `T`](https://github.com/rust-lang/rust/pull/98839/)
* [A soundness bug in `BTreeMap` was fixed](https://github.com/rust-lang/rust/pull/99413/) that allowed data it was borrowing to be dropped before the container.
* [The Drop behavior of C-like enums cast to ints has changed](https://github.com/rust-lang/rust/pull/96862/). These are already discouraged by a compiler warning.
* [Relate late-bound closure lifetimes to parent fn in NLL](https://github.com/rust-lang/rust/pull/98835/)
* [Errors at const-eval time are now in future incompatibility reports](https://github.com/rust-lang/rust/pull/97743/)
* On the `thumbv6m-none-eabi` target, some incorrect `asm!` statements were erroneously accepted if they used the high registers (r8 to r14) as an input/output operand. [This is no longer accepted](https://github.com/rust-lang/rust/pull/99155/).
* [`impl Trait` was accidentally accepted as the associated type value of return-position `impl Trait`](https://github.com/rust-lang/rust/pull/97346/), without fulfilling all the trait bounds of that associated type, as long as the hidden type satisfies said bounds. This has been fixed.

[§](#internal-changes-24)Internal Changes
-----------------------------------------

These changes do not affect any public interfaces of Rust, but they represent
significant improvements to the performance or internals of rustc and related
tools.

* Windows builds now use profile-guided optimization, providing 10-20% improvements to compiler performance: [Utilize PGO for windows x64 rustc dist builds](https://github.com/rust-lang/rust/pull/96978/)
* [Stop keeping metadata in memory before writing it to disk](https://github.com/rust-lang/rust/pull/96544/)
* [compiletest: strip debuginfo by default for mode=ui](https://github.com/rust-lang/rust/pull/98140/)
* Many improvements to generated code for derives, including performance improvements:
  + [Don’t use match-destructuring for derived ops on structs.](https://github.com/rust-lang/rust/pull/98446/)
  + [Many small deriving cleanups](https://github.com/rust-lang/rust/pull/98741/)
  + [More derive output improvements](https://github.com/rust-lang/rust/pull/98758/)
  + [Clarify deriving code](https://github.com/rust-lang/rust/pull/98915/)
  + [Final derive output improvements](https://github.com/rust-lang/rust/pull/99046/)
  + [Stop injecting `#[allow(unused_qualifications)]` in generated `derive` implementations](https://github.com/rust-lang/rust/pull/99485/)
  + [Improve `derive(Debug)`](https://github.com/rust-lang/rust/pull/98190/)
* [Bump to clap 3](https://github.com/rust-lang/rust/pull/98213/)
* [fully move dropck to mir](https://github.com/rust-lang/rust/pull/98641/)
* [Optimize `Vec::insert` for the case where `index == len`.](https://github.com/rust-lang/rust/pull/98755/)
* [Convert rust-analyzer to an in-tree tool](https://github.com/rust-lang/rust/pull/99603/)

[§](#version-1630-2022-08-11)Version 1.63.0 (2022-08-11)
========================================================

[§](#language-37)Language
-------------------------

* [Remove migrate borrowck mode for pre-NLL errors.](https://github.com/rust-lang/rust/pull/95565/)
* [Modify MIR building to drop repeat expressions with length zero.](https://github.com/rust-lang/rust/pull/95953/)
* [Remove label/lifetime shadowing warnings.](https://github.com/rust-lang/rust/pull/96296/)
* [Allow explicit generic arguments in the presence of `impl Trait` args.](https://github.com/rust-lang/rust/pull/96868/)
* [Make `cenum_impl_drop_cast` warnings deny-by-default.](https://github.com/rust-lang/rust/pull/97652/)
* [Prevent unwinding when `-C panic=abort` is used regardless of declared ABI.](https://github.com/rust-lang/rust/pull/96959/)
* [lub: don’t bail out due to empty binders.](https://github.com/rust-lang/rust/pull/97867/)

[§](#compiler-34)Compiler
-------------------------

* [Stabilize the `bundle` native library modifier,](https://github.com/rust-lang/rust/pull/95818/) also removing the
  deprecated `static-nobundle` linking kind.
* [Add Apple WatchOS compile targets\*.](https://github.com/rust-lang/rust/pull/95243/)
* [Add a Windows application manifest to rustc-main.](https://github.com/rust-lang/rust/pull/96737/)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-36)Libraries
---------------------------

* [Implement `Copy`, `Clone`, `PartialEq` and `Eq` for `core::fmt::Alignment`.](https://github.com/rust-lang/rust/pull/94530/)
* [Extend `ptr::null` and `null_mut` to all thin (including extern) types.](https://github.com/rust-lang/rust/pull/94954/)
* [`impl Read and Write for VecDeque<u8>`.](https://github.com/rust-lang/rust/pull/95632/)
* [STD support for the Nintendo 3DS.](https://github.com/rust-lang/rust/pull/95897/)
* [Use rounding in float to Duration conversion methods.](https://github.com/rust-lang/rust/pull/96051/)
* [Make write/print macros eagerly drop temporaries.](https://github.com/rust-lang/rust/pull/96455/)
* [Implement internal traits that enable `[OsStr]::join`.](https://github.com/rust-lang/rust/pull/96881/)
* [Implement `Hash` for `core::alloc::Layout`.](https://github.com/rust-lang/rust/pull/97034/)
* [Add capacity documentation for `OsString`.](https://github.com/rust-lang/rust/pull/97202/)
* [Put a bound on collection misbehavior.](https://github.com/rust-lang/rust/pull/97316/)
* [Make `std::mem::needs_drop` accept `?Sized`.](https://github.com/rust-lang/rust/pull/97675/)
* [`impl Termination for Infallible` and then make the `Result` impls of `Termination` more generic.](https://github.com/rust-lang/rust/pull/97803/)
* [Document Rust’s stance on `/proc/self/mem`.](https://github.com/rust-lang/rust/pull/97837/)

[§](#stabilized-apis-37)Stabilized APIs
---------------------------------------

* [`array::from_fn`](https://doc.rust-lang.org/stable/std/array/fn.from_fn.html)
* [`Box::into_pin`](https://doc.rust-lang.org/stable/std/boxed/struct.Box.html#method.into_pin)
* [`BinaryHeap::try_reserve`](https://doc.rust-lang.org/stable/std/collections/struct.BinaryHeap.html#method.try_reserve)
* [`BinaryHeap::try_reserve_exact`](https://doc.rust-lang.org/stable/alloc/collections/binary_heap/struct.BinaryHeap.html#method.try_reserve_exact)
* [`OsString::try_reserve`](https://doc.rust-lang.org/stable/std/ffi/struct.OsString.html#method.try_reserve)
* [`OsString::try_reserve_exact`](https://doc.rust-lang.org/stable/std/ffi/struct.OsString.html#method.try_reserve_exact)
* [`PathBuf::try_reserve`](https://doc.rust-lang.org/stable/std/path/struct.PathBuf.html#method.try_reserve)
* [`PathBuf::try_reserve_exact`](https://doc.rust-lang.org/stable/std/path/struct.PathBuf.html#method.try_reserve_exact)
* [`Path::try_exists`](https://doc.rust-lang.org/stable/std/path/struct.Path.html#method.try_exists)
* [`Ref::filter_map`](https://doc.rust-lang.org/stable/std/cell/struct.Ref.html#method.filter_map)
* [`RefMut::filter_map`](https://doc.rust-lang.org/stable/std/cell/struct.RefMut.html#method.filter_map)
* [`NonNull::<[T]>::len`](https://doc.rust-lang.org/stable/std/ptr/struct.NonNull.html#method.len)
* [`ToOwned::clone_into`](https://doc.rust-lang.org/stable/std/borrow/trait.ToOwned.html#method.clone_into)
* [`Ipv6Addr::to_ipv4_mapped`](https://doc.rust-lang.org/stable/std/net/struct.Ipv6Addr.html#method.to_ipv4_mapped)
* [`unix::io::AsFd`](https://doc.rust-lang.org/stable/std/os/unix/io/trait.AsFd.html)
* [`unix::io::BorrowedFd<'fd>`](https://doc.rust-lang.org/stable/std/os/unix/io/struct.BorrowedFd.html)
* [`unix::io::OwnedFd`](https://doc.rust-lang.org/stable/std/os/unix/io/struct.OwnedFd.html)
* [`windows::io::AsHandle`](https://doc.rust-lang.org/stable/std/os/windows/io/trait.AsHandle.html)
* [`windows::io::BorrowedHandle<'handle>`](https://doc.rust-lang.org/stable/std/os/windows/io/struct.BorrowedHandle.html)
* [`windows::io::OwnedHandle`](https://doc.rust-lang.org/stable/std/os/windows/io/struct.OwnedHandle.html)
* [`windows::io::HandleOrInvalid`](https://doc.rust-lang.org/stable/std/os/windows/io/struct.HandleOrInvalid.html)
* [`windows::io::HandleOrNull`](https://doc.rust-lang.org/stable/std/os/windows/io/struct.HandleOrNull.html)
* [`windows::io::InvalidHandleError`](https://doc.rust-lang.org/stable/std/os/windows/io/struct.InvalidHandleError.html)
* [`windows::io::NullHandleError`](https://doc.rust-lang.org/stable/std/os/windows/io/struct.NullHandleError.html)
* [`windows::io::AsSocket`](https://doc.rust-lang.org/stable/std/os/windows/io/trait.AsSocket.html)
* [`windows::io::BorrowedSocket<'handle>`](https://doc.rust-lang.org/stable/std/os/windows/io/struct.BorrowedSocket.html)
* [`windows::io::OwnedSocket`](https://doc.rust-lang.org/stable/std/os/windows/io/struct.OwnedSocket.html)
* [`thread::scope`](https://doc.rust-lang.org/stable/std/thread/fn.scope.html)
* [`thread::Scope`](https://doc.rust-lang.org/stable/std/thread/fn.scope.html)
* [`thread::ScopedJoinHandle`](https://doc.rust-lang.org/stable/std/thread/struct.ScopedJoinHandle.html)

These APIs are now usable in const contexts:

* [`array::from_ref`](https://doc.rust-lang.org/stable/std/array/fn.from_ref.html)
* [`slice::from_ref`](https://doc.rust-lang.org/stable/std/slice/fn.from_ref.html)
* [`intrinsics::copy`](https://doc.rust-lang.org/stable/std/intrinsics/fn.copy.html)
* [`intrinsics::copy_nonoverlapping`](https://doc.rust-lang.org/stable/std/intrinsics/fn.copy_nonoverlapping.html)
* [`<*const T>::copy_to`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.copy_to)
* [`<*const T>::copy_to_nonoverlapping`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.copy_to_nonoverlapping)
* [`<*mut T>::copy_to`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.copy_to-1)
* [`<*mut T>::copy_to_nonoverlapping`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.copy_to_nonoverlapping-1)
* [`<*mut T>::copy_from`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.copy_from)
* [`<*mut T>::copy_from_nonoverlapping`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.copy_from_nonoverlapping)
* [`str::from_utf8`](https://doc.rust-lang.org/stable/std/str/fn.from_utf8.html)
* [`Utf8Error::error_len`](https://doc.rust-lang.org/stable/std/str/struct.Utf8Error.html#method.error_len)
* [`Utf8Error::valid_up_to`](https://doc.rust-lang.org/stable/std/str/struct.Utf8Error.html#method.valid_up_to)
* [`Condvar::new`](https://doc.rust-lang.org/stable/std/sync/struct.Condvar.html#method.new)
* [`Mutex::new`](https://doc.rust-lang.org/stable/std/sync/struct.Mutex.html#method.new)
* [`RwLock::new`](https://doc.rust-lang.org/stable/std/sync/struct.RwLock.html#method.new)

[§](#cargo-34)Cargo
-------------------

* [Stabilize the `--config path` command-line argument.](https://github.com/rust-lang/cargo/pull/10755/)
* [Expose rust-version in the environment as `CARGO_PKG_RUST_VERSION`.](https://github.com/rust-lang/cargo/pull/10713/)

[§](#compatibility-notes-36)Compatibility Notes
-----------------------------------------------

* [`#[link]` attributes are now checked more strictly,](https://github.com/rust-lang/rust/pull/96885/) which may introduce
  errors for invalid attribute arguments that were previously ignored.
* [Rounding is now used when converting a float to a `Duration`.](https://github.com/rust-lang/rust/pull/96051/) The converted
  duration can differ slightly from what it was.

[§](#internal-changes-25)Internal Changes
-----------------------------------------

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc
and related tools.

* [Prepare Rust for LLVM opaque pointers.](https://github.com/rust-lang/rust/pull/94214/)

[§](#version-1621-2022-07-19)Version 1.62.1 (2022-07-19)
========================================================

Rust 1.62.1 addresses a few recent regressions in the compiler and standard
library, and also mitigates a CPU vulnerability on Intel SGX.

* [The compiler fixed unsound function coercions involving `impl Trait` return types.](https://github.com/rust-lang/rust/issues/98608)
* [The compiler fixed an incremental compilation bug with `async fn` lifetimes.](https://github.com/rust-lang/rust/issues/98890)
* [Windows added a fallback for overlapped I/O in synchronous reads and writes.](https://github.com/rust-lang/rust/pull/98950)
* [The `x86_64-fortanix-unknown-sgx` target added a mitigation for the
  MMIO stale data vulnerability](https://github.com/rust-lang/rust/pull/98126), advisory [INTEL-SA-00615](https://www.intel.com/content/www/us/en/security-center/advisory/intel-sa-00615.html).

[§](#version-1620-2022-06-30)Version 1.62.0 (2022-06-30)
========================================================

[§](#language-38)Language
-------------------------

* [Stabilize `#[derive(Default)]` on enums with a `#[default]` variant](https://github.com/rust-lang/rust/pull/94457/)
* [Teach flow sensitive checks that visibly uninhabited call expressions never return](https://github.com/rust-lang/rust/pull/93313/)
* [Fix constants not getting dropped if part of a diverging expression](https://github.com/rust-lang/rust/pull/94775/)
* [Support unit struct/enum variant in destructuring assignment](https://github.com/rust-lang/rust/pull/95380/)
* [Remove mutable\_borrow\_reservation\_conflict lint and allow the code pattern](https://github.com/rust-lang/rust/pull/96268/)
* [`const` functions may now specify `extern "C"` or `extern "Rust"`](https://github.com/rust-lang/rust/pull/95346/)

[§](#compiler-35)Compiler
-------------------------

* [linker: Stop using whole-archive on dependencies of dylibs](https://github.com/rust-lang/rust/pull/96436/)
* [Make `unaligned_references` lint deny-by-default](https://github.com/rust-lang/rust/pull/95372/)
  This lint is also a future compatibility lint, and is expected to eventually
  become a hard error.
* [Only add codegen backend to dep info if -Zbinary-dep-depinfo is used](https://github.com/rust-lang/rust/pull/93969/)
* [Reject `#[thread_local]` attribute on non-static items](https://github.com/rust-lang/rust/pull/95006/)
* [Add tier 3 `aarch64-pc-windows-gnullvm` and `x86_64-pc-windows-gnullvm` targets\*](https://github.com/rust-lang/rust/pull/94872/)
* [Implement a lint to warn about unused macro rules](https://github.com/rust-lang/rust/pull/96150/)
* [Promote `x86_64-unknown-none` target to Tier 2\*](https://github.com/rust-lang/rust/pull/95705/)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-37)Libraries
---------------------------

* [Windows: Use a pipe relay for chaining pipes](https://github.com/rust-lang/rust/pull/95841/)
* [Replace Linux Mutex and Condvar with futex based ones.](https://github.com/rust-lang/rust/pull/95035/)
* [Replace RwLock by a futex based one on Linux](https://github.com/rust-lang/rust/pull/95801/)
* [std: directly use pthread in UNIX parker implementation](https://github.com/rust-lang/rust/pull/96393/)

[§](#stabilized-apis-38)Stabilized APIs
---------------------------------------

* [`bool::then_some`](https://doc.rust-lang.org/stable/std/primitive.bool.html#method.then_some)
* [`f32::total_cmp`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.total_cmp)
* [`f64::total_cmp`](https://doc.rust-lang.org/stable/std/primitive.f64.html#method.total_cmp)
* [`Stdin::lines`](https://doc.rust-lang.org/stable/std/io/struct.Stdin.html#method.lines)
* [`windows::CommandExt::raw_arg`](https://doc.rust-lang.org/stable/std/os/windows/process/trait.CommandExt.html#tymethod.raw_arg)
* [`impl<T: Default> Default for AssertUnwindSafe<T>`](https://doc.rust-lang.org/stable/std/panic/struct.AssertUnwindSafe.html#impl-Default)
* [`From<Rc<str>> for Rc<[u8]>`](https://doc.rust-lang.org/stable/std/rc/struct.Rc.html#impl-From%3CRc%3Cstr%3E%3E)
* [`From<Arc<str>> for Arc<[u8]>`](https://doc.rust-lang.org/stable/std/sync/struct.Arc.html#impl-From%3CArc%3Cstr%3E%3E)
* [`FusedIterator for EncodeWide`](https://doc.rust-lang.org/stable/std/os/windows/ffi/struct.EncodeWide.html#impl-FusedIterator)
* [RDM intrinsics on aarch64](https://github.com/rust-lang/stdarch/pull/1285)

[§](#clippy)Clippy
------------------

* [Create clippy lint against unexpectedly late drop for temporaries in match scrutinee expressions](https://github.com/rust-lang/rust/pull/94206/)

[§](#cargo-35)Cargo
-------------------

* Added the `cargo add` command for adding dependencies to `Cargo.toml` from
  the command-line.
  [docs](https://doc.rust-lang.org/nightly/cargo/commands/cargo-add.html)
* Package ID specs now support `name@version` syntax in addition to the
  previous `name:version` to align with the behavior in `cargo add` and other
  tools. `cargo install` and `cargo yank` also now support this syntax so the
  version does not need to passed as a separate flag.
* The `git` and `registry` directories in Cargo’s home directory (usually
  `~/.cargo`) are now marked as cache directories so that they are not
  included in backups or content indexing (on Windows).
* Added automatic `@` argfile support, which will use “response files” if the
  command-line to `rustc` exceeds the operating system’s limit.

[§](#compatibility-notes-37)Compatibility Notes
-----------------------------------------------

* `cargo test` now passes `--target` to `rustdoc` if the specified target is
  the same as the host target.
  [#10594](https://github.com/rust-lang/cargo/pull/10594)
* [rustdoc: doctests are now run on unexported `macro_rules!` macros, matching other private items](https://github.com/rust-lang/rust/pull/96630/)
* [rustdoc: Remove .woff font files](https://github.com/rust-lang/rust/pull/96279/)
* [Enforce Copy bounds for repeat elements while considering lifetimes](https://github.com/rust-lang/rust/pull/95819/)
* [Windows: Fix potential unsoundness by aborting if `File` reads or writes cannot
  complete synchronously](https://github.com/rust-lang/rust/pull/95469/).

[§](#internal-changes-26)Internal Changes
-----------------------------------------

* [Unify ReentrantMutex implementations across all platforms](https://github.com/rust-lang/rust/pull/96042/)

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc
and related tools.

[§](#version-1610-2022-05-19)Version 1.61.0 (2022-05-19)
========================================================

[§](#language-39)Language
-------------------------

* [`const fn` signatures can now include generic trait bounds](https://github.com/rust-lang/rust/pull/93827/)
* [`const fn` signatures can now use `impl Trait` in argument and return position](https://github.com/rust-lang/rust/pull/93827/)
* [Function pointers can now be created, cast, and passed around in a `const fn`](https://github.com/rust-lang/rust/pull/93827/)
* [Recursive calls can now set the value of a function’s opaque `impl Trait` return type](https://github.com/rust-lang/rust/pull/94081/)

[§](#compiler-36)Compiler
-------------------------

* [Linking modifier syntax in `#[link]` attributes and on the command line, as well as the `whole-archive` modifier specifically, are now supported](https://github.com/rust-lang/rust/pull/93901/)
* [The `char` type is now described as UTF-32 in debuginfo](https://github.com/rust-lang/rust/pull/89887/)
* The [`#[target_feature]`](https://doc.rust-lang.org/reference/attributes/codegen.html#the-target_feature-attribute) attribute [can now be used with aarch64 features](https://github.com/rust-lang/rust/pull/90621/)
* X86 [`#[target_feature = "adx"]` is now stable](https://github.com/rust-lang/rust/pull/93745/)

[§](#libraries-38)Libraries
---------------------------

* [`ManuallyDrop<T>` is now documented to have the same layout as `T`](https://github.com/rust-lang/rust/pull/88375/)
* [`#[ignore = "…"]` messages are printed when running tests](https://github.com/rust-lang/rust/pull/92714/)
* [Consistently show absent stdio handles on Windows as NULL handles](https://github.com/rust-lang/rust/pull/93263/)
* [Make `std::io::stdio::lock()` return `'static` handles.](https://github.com/rust-lang/rust/pull/93965/) Previously, the creation of locked handles to stdin/stdout/stderr would borrow the handles being locked, which prevented writing `let out = std::io::stdout().lock();` because `out` would outlive the return value of `stdout()`. Such code now works, eliminating a common pitfall that affected many Rust users.
* [`Vec::from_raw_parts` is now less restrictive about its inputs](https://github.com/rust-lang/rust/pull/95016/)
* [`std::thread::available_parallelism` now takes cgroup quotas into account.](https://github.com/rust-lang/rust/pull/92697/) Since `available_parallelism` is often used to create a thread pool for parallel computation, which may be CPU-bound for performance, `available_parallelism` will return a value consistent with the ability to use that many threads continuously, if possible. For instance, in a container with 8 virtual CPUs but quotas only allowing for 50% usage, `available_parallelism` will return 4.

[§](#stabilized-apis-39)Stabilized APIs
---------------------------------------

* [`Pin::static_mut`](https://doc.rust-lang.org/stable/std/pin/struct.Pin.html#method.static_mut)
* [`Pin::static_ref`](https://doc.rust-lang.org/stable/std/pin/struct.Pin.html#method.static_ref)
* [`Vec::retain_mut`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.retain_mut)
* [`VecDeque::retain_mut`](https://doc.rust-lang.org/stable/std/collections/struct.VecDeque.html#method.retain_mut)
* [`Write` for `Cursor<[u8; N]>`](https://doc.rust-lang.org/stable/std/io/struct.Cursor.html#impl-Write-4)
* [`std::os::unix::net::SocketAddr::from_pathname`](https://doc.rust-lang.org/stable/std/os/unix/net/struct.SocketAddr.html#method.from_pathname)
* [`std::process::ExitCode`](https://doc.rust-lang.org/stable/std/process/struct.ExitCode.html) and [`std::process::Termination`](https://doc.rust-lang.org/stable/std/process/trait.Termination.html). The stabilization of these two APIs now makes it possible for programs to return errors from `main` with custom exit codes.
* [`std::thread::JoinHandle::is_finished`](https://doc.rust-lang.org/stable/std/thread/struct.JoinHandle.html#method.is_finished)

These APIs are now usable in const contexts:

* [`<*const T>::offset` and `<*mut T>::offset`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.offset)
* [`<*const T>::wrapping_offset` and `<*mut T>::wrapping_offset`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.wrapping_offset)
* [`<*const T>::add` and `<*mut T>::add`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.add)
* [`<*const T>::sub` and `<*mut T>::sub`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.sub)
* [`<*const T>::wrapping_add` and `<*mut T>::wrapping_add`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.wrapping_add)
* [`<*const T>::wrapping_sub` and `<*mut T>::wrapping_sub`](https://doc.rust-lang.org/stable/std/primitive.pointer.html#method.wrapping_sub)
* [`<[T]>::as_mut_ptr`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.as_mut_ptr)
* [`<[T]>::as_ptr_range`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.as_ptr_range)
* [`<[T]>::as_mut_ptr_range`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.as_mut_ptr_range)

[§](#cargo-36)Cargo
-------------------

No feature changes, but see compatibility notes.

[§](#compatibility-notes-38)Compatibility Notes
-----------------------------------------------

* Previously native static libraries were linked as `whole-archive` in some cases, but now rustc tries not to use `whole-archive` unless explicitly requested. This [change](https://github.com/rust-lang/rust/pull/93901/) may result in linking errors in some cases. To fix such errors, native libraries linked from the command line, build scripts, or [`#[link]` attributes](https://doc.rust-lang.org/stable/reference/items/external-blocks.html#the-link-attribute) need to
  + (more common) either be reordered to respect dependencies between them (if `a` depends on `b` then `a` should go first and `b` second)
  + (less common) or be updated to use the [`+whole-archive`](https://doc.rust-lang.org/stable/rustc/command-line-arguments.html#linking-modifiers-whole-archive) modifier.
* [Catching a second unwind from FFI code while cleaning up from a Rust panic now causes the process to abort](https://github.com/rust-lang/rust/pull/92911/)
* [Proc macros no longer see `ident` matchers wrapped in groups](https://github.com/rust-lang/rust/pull/92472/)
* [The number of `#` in `r#` raw string literals is now required to be less than 256](https://github.com/rust-lang/rust/pull/95251/)
* [When checking that a dyn type satisfies a trait bound, supertrait bounds are now enforced](https://github.com/rust-lang/rust/pull/92285/)
* [`cargo vendor` now only accepts one value for each `--sync` flag](https://github.com/rust-lang/cargo/pull/10448/)
* [`cfg` predicates in `all()` and `any()` are always evaluated to detect errors, instead of short-circuiting.](https://github.com/rust-lang/rust/pull/94295/) The compatibility considerations here arise in nightly-only code that used the short-circuiting behavior of `all` to write something like `cfg(all(feature = "nightly", syntax-requiring-nightly))`, which will now fail to compile. Instead, use either `cfg_attr(feature = "nightly", ...)` or nested uses of `cfg`.
* [bootstrap: static-libstdcpp is now enabled by default, and can now be disabled when llvm-tools is enabled](https://github.com/rust-lang/rust/pull/94832/)

[§](#internal-changes-27)Internal Changes
-----------------------------------------

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc
and related tools.

* [debuginfo: Refactor debuginfo generation for types](https://github.com/rust-lang/rust/pull/94261/)
* [Remove the everybody loops pass](https://github.com/rust-lang/rust/pull/93913/)

[§](#version-1600-2022-04-07)Version 1.60.0 (2022-04-07)
========================================================

[§](#language-40)Language
-------------------------

* [Stabilize `#[cfg(panic = "...")]` for either `"unwind"` or `"abort"`.](https://github.com/rust-lang/rust/pull/93658)
* [Stabilize `#[cfg(target_has_atomic = "...")]` for each integer size and `"ptr"`.](https://github.com/rust-lang/rust/pull/93824)

[§](#compiler-37)Compiler
-------------------------

* [Enable combining `+crt-static` and `relocation-model=pic` on `x86_64-unknown-linux-gnu`](https://github.com/rust-lang/rust/pull/86374)
* [Fixes wrong `unreachable_pub` lints on nested and glob public reexport](https://github.com/rust-lang/rust/pull/87487)
* [Stabilize `-Z instrument-coverage` as `-C instrument-coverage`](https://github.com/rust-lang/rust/pull/90132)
* [Stabilize `-Z print-link-args` as `--print link-args`](https://github.com/rust-lang/rust/pull/91606)
* [Add new Tier 3 target `mips64-openwrt-linux-musl`\*](https://github.com/rust-lang/rust/pull/92300)
* [Add new Tier 3 target `armv7-unknown-linux-uclibceabi` (softfloat)\*](https://github.com/rust-lang/rust/pull/92383)
* [Fix invalid removal of newlines from doc comments](https://github.com/rust-lang/rust/pull/92357)
* [Add kernel target for RustyHermit](https://github.com/rust-lang/rust/pull/92670)
* [Deny mixing bin crate type with lib crate types](https://github.com/rust-lang/rust/pull/92933)
* [Make rustc use `RUST_BACKTRACE=full` by default](https://github.com/rust-lang/rust/pull/93566)
* [Upgrade to LLVM 14](https://github.com/rust-lang/rust/pull/93577)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-39)Libraries
---------------------------

* [Guarantee call order for `sort_by_cached_key`](https://github.com/rust-lang/rust/pull/89621)
* [Improve `Duration::try_from_secs_f32`/`f64` accuracy by directly processing exponent and mantissa](https://github.com/rust-lang/rust/pull/90247)
* [Make `Instant::{duration_since, elapsed, sub}` saturating](https://github.com/rust-lang/rust/pull/89926)
* [Remove non-monotonic clocks workarounds in `Instant::now`](https://github.com/rust-lang/rust/pull/89926)
* [Make `BuildHasherDefault`, `iter::Empty` and `future::Pending` covariant](https://github.com/rust-lang/rust/pull/92630)

[§](#stabilized-apis-40)Stabilized APIs
---------------------------------------

* [`Arc::new_cyclic`](https://doc.rust-lang.org/stable/std/sync/struct.Arc.html#method.new_cyclic)
* [`Rc::new_cyclic`](https://doc.rust-lang.org/stable/std/rc/struct.Rc.html#method.new_cyclic)
* [`slice::EscapeAscii`](https://doc.rust-lang.org/stable/std/slice/struct.EscapeAscii.html)
* [`<[u8]>::escape_ascii`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.escape_ascii)
* [`u8::escape_ascii`](https://doc.rust-lang.org/stable/std/primitive.u8.html#method.escape_ascii)
* [`Vec::spare_capacity_mut`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.spare_capacity_mut)
* [`MaybeUninit::assume_init_drop`](https://doc.rust-lang.org/stable/std/mem/union.MaybeUninit.html#method.assume_init_drop)
* [`MaybeUninit::assume_init_read`](https://doc.rust-lang.org/stable/std/mem/union.MaybeUninit.html#method.assume_init_read)
* [`i8::abs_diff`](https://doc.rust-lang.org/stable/std/primitive.i8.html#method.abs_diff)
* [`i16::abs_diff`](https://doc.rust-lang.org/stable/std/primitive.i16.html#method.abs_diff)
* [`i32::abs_diff`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.abs_diff)
* [`i64::abs_diff`](https://doc.rust-lang.org/stable/std/primitive.i64.html#method.abs_diff)
* [`i128::abs_diff`](https://doc.rust-lang.org/stable/std/primitive.i128.html#method.abs_diff)
* [`isize::abs_diff`](https://doc.rust-lang.org/stable/std/primitive.isize.html#method.abs_diff)
* [`u8::abs_diff`](https://doc.rust-lang.org/stable/std/primitive.u8.html#method.abs_diff)
* [`u16::abs_diff`](https://doc.rust-lang.org/stable/std/primitive.u16.html#method.abs_diff)
* [`u32::abs_diff`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.abs_diff)
* [`u64::abs_diff`](https://doc.rust-lang.org/stable/std/primitive.u64.html#method.abs_diff)
* [`u128::abs_diff`](https://doc.rust-lang.org/stable/std/primitive.u128.html#method.abs_diff)
* [`usize::abs_diff`](https://doc.rust-lang.org/stable/std/primitive.usize.html#method.abs_diff)
* [`Display for io::ErrorKind`](https://doc.rust-lang.org/stable/std/io/enum.ErrorKind.html#impl-Display)
* [`From<u8> for ExitCode`](https://doc.rust-lang.org/stable/std/process/struct.ExitCode.html#impl-From%3Cu8%3E)
* [`Not for !` (the “never” type)](https://doc.rust-lang.org/stable/std/primitive.never.html#impl-Not)
* [*Op*`Assign<$t> for Wrapping<$t>`](https://doc.rust-lang.org/stable/std/num/struct.Wrapping.html#trait-implementations)
* [`arch::is_aarch64_feature_detected!`](https://doc.rust-lang.org/stable/std/arch/macro.is_aarch64_feature_detected.html)

[§](#cargo-37)Cargo
-------------------

* [Port cargo from `toml-rs` to `toml_edit`](https://github.com/rust-lang/cargo/pull/10086)
* [Stabilize `-Ztimings` as `--timings`](https://github.com/rust-lang/cargo/pull/10245)
* [Stabilize namespaced and weak dependency features.](https://github.com/rust-lang/cargo/pull/10269)
* [Accept more `cargo:rustc-link-arg-*` types from build script output.](https://github.com/rust-lang/cargo/pull/10274)
* [cargo-new should not add ignore rule on Cargo.lock inside subdirs](https://github.com/rust-lang/cargo/pull/10379)

[§](#misc-7)Misc
----------------

* [Ship docs on Tier 2 platforms by reusing the closest Tier 1 platform docs](https://github.com/rust-lang/rust/pull/92800)
* [Drop rustc-docs from complete profile](https://github.com/rust-lang/rust/pull/93742)
* [bootstrap: tidy up flag handling for llvm build](https://github.com/rust-lang/rust/pull/93918)

[§](#compatibility-notes-39)Compatibility Notes
-----------------------------------------------

* [Remove compiler-rt linking hack on Android](https://github.com/rust-lang/rust/pull/83822)
* [Mitigations for platforms with non-monotonic clocks have been removed from
  `Instant::now`](https://github.com/rust-lang/rust/pull/89926). On platforms that don’t provide monotonic clocks, an
  instant is not guaranteed to be greater than an earlier instant anymore.
* [`Instant::{duration_since, elapsed, sub}` do not panic anymore on underflow,
  saturating to `0` instead](https://github.com/rust-lang/rust/pull/89926). In the real world the panic happened mostly
  on platforms with buggy monotonic clock implementations rather than catching
  programming errors like reversing the start and end times. Such programming
  errors will now result in `0` rather than a panic.
* In a future release we’re planning to increase the baseline requirements for
  the Linux kernel to version 3.2, and for glibc to version 2.17. We’d love
  your feedback in [PR #95026](https://github.com/rust-lang/rust/pull/95026).

[§](#internal-changes-28)Internal Changes
-----------------------------------------

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc
and related tools.

* [Switch all libraries to the 2021 edition](https://github.com/rust-lang/rust/pull/92068)

[§](#version-1590-2022-02-24)Version 1.59.0 (2022-02-24)
========================================================

[§](#language-41)Language
-------------------------

* [Stabilize default arguments for const parameters and remove the ordering restriction for type and const parameters](https://github.com/rust-lang/rust/pull/90207/)
* [Stabilize destructuring assignment](https://github.com/rust-lang/rust/pull/90521/)
* [Relax private in public lint on generic bounds and where clauses of trait impls](https://github.com/rust-lang/rust/pull/90586/)
* [Stabilize asm! and global\_asm! for x86, x86\_64, ARM, Aarch64, and RISC-V](https://github.com/rust-lang/rust/pull/91728/)

[§](#compiler-38)Compiler
-------------------------

* [Stabilize new symbol mangling format, leaving it opt-in (-Csymbol-mangling-version=v0)](https://github.com/rust-lang/rust/pull/90128/)
* [Emit LLVM optimization remarks when enabled with `-Cremark`](https://github.com/rust-lang/rust/pull/90833/)
* [Fix sparc64 ABI for aggregates with floating point members](https://github.com/rust-lang/rust/pull/91003/)
* [Warn when a `#[test]`-like built-in attribute macro is present multiple times.](https://github.com/rust-lang/rust/pull/91172/)
* [Add support for riscv64gc-unknown-freebsd](https://github.com/rust-lang/rust/pull/91284/)
* [Stabilize `-Z emit-future-incompat` as `--json future-incompat`](https://github.com/rust-lang/rust/pull/91535/)
* [Soft disable incremental compilation](https://github.com/rust-lang/rust/issues/94124)

This release disables incremental compilation, unless the user has explicitly
opted in via the newly added RUSTC\_FORCE\_INCREMENTAL=1 environment variable.
This is due to a known and relatively frequently occurring bug in incremental
compilation, which causes builds to issue internal compiler errors. This
particular bug is already fixed on nightly, but that fix has not yet rolled out
to stable and is deemed too risky for a direct stable backport.

As always, we encourage users to test with nightly and report bugs so that we
can track failures and fix issues earlier.

See [94124](https://github.com/rust-lang/rust/issues/94124) for more details.

[§](#libraries-40)Libraries
---------------------------

* [Remove unnecessary bounds for some Hash{Map,Set} methods](https://github.com/rust-lang/rust/pull/91593/)

[§](#stabilized-apis-41)Stabilized APIs
---------------------------------------

* [`std::thread::available_parallelism`](https://doc.rust-lang.org/stable/std/thread/fn.available_parallelism.html)
* [`Result::copied`](https://doc.rust-lang.org/stable/std/result/enum.Result.html#method.copied)
* [`Result::cloned`](https://doc.rust-lang.org/stable/std/result/enum.Result.html#method.cloned)
* [`arch::asm!`](https://doc.rust-lang.org/stable/core/arch/macro.asm.html)
* [`arch::global_asm!`](https://doc.rust-lang.org/stable/core/arch/macro.global_asm.html)
* [`ops::ControlFlow::is_break`](https://doc.rust-lang.org/stable/std/ops/enum.ControlFlow.html#method.is_break)
* [`ops::ControlFlow::is_continue`](https://doc.rust-lang.org/stable/std/ops/enum.ControlFlow.html#method.is_continue)
* [`TryFrom<char> for u8`](https://doc.rust-lang.org/stable/std/primitive.char.html#impl-TryFrom%3Cchar%3E)
* [`char::TryFromCharError`](https://doc.rust-lang.org/stable/std/char/struct.TryFromCharError.html)
  implementing `Clone`, `Debug`, `Display`, `PartialEq`, `Copy`, `Eq`, `Error`
* [`iter::zip`](https://doc.rust-lang.org/stable/std/iter/fn.zip.html)
* [`NonZeroU8::is_power_of_two`](https://doc.rust-lang.org/stable/core/num/struct.NonZeroU8.html#method.is_power_of_two)
* [`NonZeroU16::is_power_of_two`](https://doc.rust-lang.org/stable/core/num/struct.NonZeroU16.html#method.is_power_of_two)
* [`NonZeroU32::is_power_of_two`](https://doc.rust-lang.org/stable/core/num/struct.NonZeroU32.html#method.is_power_of_two)
* [`NonZeroU64::is_power_of_two`](https://doc.rust-lang.org/stable/core/num/struct.NonZeroU64.html#method.is_power_of_two)
* [`NonZeroU128::is_power_of_two`](https://doc.rust-lang.org/stable/core/num/struct.NonZeroU128.html#method.is_power_of_two)
* [`NonZeroUsize::is_power_of_two`](https://doc.rust-lang.org/stable/core/num/struct.NonZeroUsize.html#method.is_power_of_two)
* [`DoubleEndedIterator for ToLowercase`](https://doc.rust-lang.org/stable/std/char/struct.ToLowercase.html#impl-DoubleEndedIterator)
* [`DoubleEndedIterator for ToUppercase`](https://doc.rust-lang.org/stable/std/char/struct.ToUppercase.html#impl-DoubleEndedIterator)
* [`TryFrom<&mut [T]> for [T; N]`](https://doc.rust-lang.org/stable/std/convert/trait.TryFrom.html#impl-TryFrom%3C%26%27_%20mut%20%5BT%5D%3E)
* [`UnwindSafe for Once`](https://doc.rust-lang.org/stable/std/sync/struct.Once.html#impl-UnwindSafe)
* [`RefUnwindSafe for Once`](https://doc.rust-lang.org/stable/std/sync/struct.Once.html#impl-RefUnwindSafe)
* [armv8 neon intrinsics for aarch64](https://github.com/rust-lang/stdarch/pull/1266)

Const-stable:

* [`mem::MaybeUninit::as_ptr`](https://doc.rust-lang.org/stable/std/mem/union.MaybeUninit.html#method.as_ptr)
* [`mem::MaybeUninit::assume_init`](https://doc.rust-lang.org/stable/std/mem/union.MaybeUninit.html#method.assume_init)
* [`mem::MaybeUninit::assume_init_ref`](https://doc.rust-lang.org/stable/std/mem/union.MaybeUninit.html#method.assume_init_ref)
* [`ffi::CStr::from_bytes_with_nul_unchecked`](https://doc.rust-lang.org/stable/std/ffi/struct.CStr.html#method.from_bytes_with_nul_unchecked)

[§](#cargo-38)Cargo
-------------------

* [Stabilize the `strip` profile option](https://github.com/rust-lang/cargo/pull/10088/)
* [Stabilize future-incompat-report](https://github.com/rust-lang/cargo/pull/10165/)
* [Support abbreviating `--release` as `-r`](https://github.com/rust-lang/cargo/pull/10133/)
* [Support `term.quiet` configuration](https://github.com/rust-lang/cargo/pull/10152/)
* [Remove `--host` from cargo {publish,search,login}](https://github.com/rust-lang/cargo/pull/10145/)

[§](#compatibility-notes-40)Compatibility Notes
-----------------------------------------------

* [Refactor weak symbols in std::sys::unix](https://github.com/rust-lang/rust/pull/90846/)
  This may add new, versioned, symbols when building with a newer glibc, as the
  standard library uses weak linkage rather than dynamically attempting to load
  certain symbols at runtime.
* [Deprecate crate\_type and crate\_name nested inside `#![cfg_attr]`](https://github.com/rust-lang/rust/pull/83744/)
  This adds a future compatibility lint to supporting the use of cfg\_attr
  wrapping either crate\_type or crate\_name specification within Rust files;
  it is recommended that users migrate to setting the equivalent command line
  flags.
* [Remove effect of `#[no_link]` attribute on name resolution](https://github.com/rust-lang/rust/pull/92034/)
  This may expose new names, leading to conflicts with preexisting names in a
  given namespace and a compilation failure.
* [Cargo will document libraries before binaries.](https://github.com/rust-lang/cargo/pull/10172/)
* [Respect doc=false in dependencies, not just the root crate](https://github.com/rust-lang/cargo/pull/10201/)
* [Weaken guarantee around advancing underlying iterators in zip](https://github.com/rust-lang/rust/pull/83791/)
* [Make split\_inclusive() on an empty slice yield an empty output](https://github.com/rust-lang/rust/pull/89825/)
* [Update std::env::temp\_dir to use GetTempPath2 on Windows when available.](https://github.com/rust-lang/rust/pull/89999/)
* [unreachable! was updated to match other formatting macro behavior on Rust 2021](https://github.com/rust-lang/rust/pull/92137/)

[§](#internal-changes-29)Internal Changes
-----------------------------------------

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc
and related tools.

* [Fix many cases of normalization-related ICEs](https://github.com/rust-lang/rust/pull/91255/)
* [Replace dominators algorithm with simple Lengauer-Tarjan](https://github.com/rust-lang/rust/pull/85013/)
* [Store liveness in interval sets for region inference](https://github.com/rust-lang/rust/pull/90637/)
* [Remove `in_band_lifetimes` from the compiler and standard library, in preparation for removing this
  unstable feature.](https://github.com/rust-lang/rust/issues/91867)

[§](#version-1581-2022-01-20)Version 1.58.1 (2022-01-20)
========================================================

* Fix race condition in `std::fs::remove_dir_all` ([CVE-2022-21658](https://www.cve.org/CVERecord?id=CVE-2022-21658))
* [Handle captured arguments in the `useless_format` Clippy lint](https://github.com/rust-lang/rust-clippy/pull/8295)
* [Move `non_send_fields_in_send_ty` Clippy lint to nursery](https://github.com/rust-lang/rust-clippy/pull/8075)
* [Fix wrong error message displayed when some imports are missing](https://github.com/rust-lang/rust/pull/91254)
* [Fix rustfmt not formatting generated files from stdin](https://github.com/rust-lang/rust/pull/92912)

[§](#version-1580-2022-01-13)Version 1.58.0 (2022-01-13)
========================================================

[§](#language-42)Language
-------------------------

* [Format strings can now capture arguments simply by writing `{ident}` in the string.](https://github.com/rust-lang/rust/pull/90473/) This works in all macros accepting format strings. Support for this in `panic!` (`panic!("{ident}")`) requires the 2021 edition; panic invocations in previous editions that appear to be trying to use this will result in a warning lint about not having the intended effect.
* [`*const T` pointers can now be dereferenced in const contexts.](https://github.com/rust-lang/rust/pull/89551/)
* [The rules for when a generic struct implements `Unsize` have been relaxed.](https://github.com/rust-lang/rust/pull/90417/)

[§](#compiler-39)Compiler
-------------------------

* [Add LLVM CFI support to the Rust compiler](https://github.com/rust-lang/rust/pull/89652/)
* [Stabilize -Z strip as -C strip](https://github.com/rust-lang/rust/pull/90058/). Note that while release builds already don’t add debug symbols for the code you compile, the compiled standard library that ships with Rust includes debug symbols, so you may want to use the `strip` option to remove these symbols to produce smaller release binaries. Note that this release only includes support in rustc, not directly in cargo.
* [Add support for LLVM coverage mapping format versions 5 and 6](https://github.com/rust-lang/rust/pull/91207/)
* [Emit LLVM optimization remarks when enabled with `-Cremark`](https://github.com/rust-lang/rust/pull/90833/)
* [Update the minimum external LLVM to 12](https://github.com/rust-lang/rust/pull/90175/)
* [Add `x86_64-unknown-none` at Tier 3\*](https://github.com/rust-lang/rust/pull/89062/)
* [Build musl dist artifacts with debuginfo enabled](https://github.com/rust-lang/rust/pull/90733/). When building release binaries using musl, you may want to use the newly stabilized strip option to remove these debug symbols, reducing the size of your binaries.
* [Don’t abort compilation after giving a lint error](https://github.com/rust-lang/rust/pull/87337/)
* [Error messages point at the source of trait bound obligations in more places](https://github.com/rust-lang/rust/pull/89580/)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-41)Libraries
---------------------------

* [All remaining functions in the standard library have `#[must_use]` annotations where appropriate](https://github.com/rust-lang/rust/issues/89692/), producing a warning when ignoring their return value. This helps catch mistakes such as expecting a function to mutate a value in place rather than return a new value.
* [Paths are automatically canonicalized on Windows for operations that support it](https://github.com/rust-lang/rust/pull/89174/)
* [Re-enable debug checks for `copy` and `copy_nonoverlapping`](https://github.com/rust-lang/rust/pull/90041/)
* [Implement `RefUnwindSafe` for `Rc<T>`](https://github.com/rust-lang/rust/pull/87467/)
* [Make RSplit<T, P>: Clone not require T: Clone](https://github.com/rust-lang/rust/pull/90117/)
* [Implement `Termination` for `Result<Infallible, E>`](https://github.com/rust-lang/rust/pull/88601/). This allows writing `fn main() -> Result<Infallible, ErrorType>`, for a program whose successful exits never involve returning from `main` (for instance, a program that calls `exit`, or that uses `exec` to run another program).

[§](#stabilized-apis-42)Stabilized APIs
---------------------------------------

* [`Metadata::is_symlink`](https://doc.rust-lang.org/stable/std/fs/struct.Metadata.html#method.is_symlink)
* [`Path::is_symlink`](https://doc.rust-lang.org/stable/std/path/struct.Path.html#method.is_symlink)
* [`{integer}::saturating_div`](https://doc.rust-lang.org/stable/std/primitive.i8.html#method.saturating_div)
* [`Option::unwrap_unchecked`](https://doc.rust-lang.org/stable/std/option/enum.Option.html#method.unwrap_unchecked)
* [`Result::unwrap_unchecked`](https://doc.rust-lang.org/stable/std/result/enum.Result.html#method.unwrap_unchecked)
* [`Result::unwrap_err_unchecked`](https://doc.rust-lang.org/stable/std/result/enum.Result.html#method.unwrap_err_unchecked)
* [`File::options`](https://doc.rust-lang.org/stable/std/fs/struct.File.html#method.options)

These APIs are now usable in const contexts:

* [`Duration::new`](https://doc.rust-lang.org/stable/std/time/struct.Duration.html#method.new)
* [`Duration::checked_add`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.checked_add)
* [`Duration::saturating_add`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.saturating_add)
* [`Duration::checked_sub`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.checked_sub)
* [`Duration::saturating_sub`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.saturating_sub)
* [`Duration::checked_mul`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.checked_mul)
* [`Duration::saturating_mul`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.saturating_mul)
* [`Duration::checked_div`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.checked_div)

[§](#cargo-39)Cargo
-------------------

* [Add –message-format for install command](https://github.com/rust-lang/cargo/pull/10107/)
* [Warn when alias shadows external subcommand](https://github.com/rust-lang/cargo/pull/10082/)

[§](#rustdoc-25)Rustdoc
-----------------------

* [Show all Deref implementations recursively in rustdoc](https://github.com/rust-lang/rust/pull/90183/)
* [Use computed visibility in rustdoc](https://github.com/rust-lang/rust/pull/88447/)

[§](#compatibility-notes-41)Compatibility Notes
-----------------------------------------------

* [Try all stable method candidates first before trying unstable ones](https://github.com/rust-lang/rust/pull/90329/). This change ensures that adding new nightly-only methods to the Rust standard library will not break code invoking methods of the same name from traits outside the standard library.
* Windows: [`std::process::Command` will no longer search the current directory for executables.](https://github.com/rust-lang/rust/pull/87704/)
* [All proc-macro backward-compatibility lints are now deny-by-default.](https://github.com/rust-lang/rust/pull/88041/)
* [proc\_macro: Append .0 to unsuffixed float if it would otherwise become int token](https://github.com/rust-lang/rust/pull/90297/)
* [Refactor weak symbols in std::sys::unix](https://github.com/rust-lang/rust/pull/90846/). This optimizes accesses to glibc functions, by avoiding the use of dlopen. This does not increase the [minimum expected version of glibc](https://doc.rust-lang.org/nightly/rustc/platform-support.html). However, software distributions that use symbol versions to detect library dependencies, and which take weak symbols into account in that analysis, may detect rust binaries as requiring newer versions of glibc.
* [rustdoc now rejects some unexpected semicolons in doctests](https://github.com/rust-lang/rust/pull/91026/)

[§](#internal-changes-30)Internal Changes
-----------------------------------------

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc
and related tools.

* [Implement coherence checks for negative trait impls](https://github.com/rust-lang/rust/pull/90104/)
* [Add rustc lint, warning when iterating over hashmaps](https://github.com/rust-lang/rust/pull/89558/)
* [Optimize live point computation](https://github.com/rust-lang/rust/pull/90491/)
* [Enable verification for 1/32nd of queries loaded from disk](https://github.com/rust-lang/rust/pull/90361/)
* [Implement version of normalize\_erasing\_regions that allows for normalization failure](https://github.com/rust-lang/rust/pull/91255/)

[§](#version-1570-2021-12-02)Version 1.57.0 (2021-12-02)
========================================================

[§](#language-43)Language
-------------------------

* [Macro attributes may follow `#[derive]` and will see the original (pre-`cfg`) input.](https://github.com/rust-lang/rust/pull/87220/)
* [Accept curly-brace macros in expressions, like `m!{ .. }.method()` and `m!{ .. }?`.](https://github.com/rust-lang/rust/pull/88690/)
* [Allow panicking in constant evaluation.](https://github.com/rust-lang/rust/pull/89508/)
* [Ignore derived `Clone` and `Debug` implementations during dead code analysis.](https://github.com/rust-lang/rust/pull/85200/)

[§](#compiler-40)Compiler
-------------------------

* [Create more accurate debuginfo for vtables.](https://github.com/rust-lang/rust/pull/89597/)
* [Add `armv6k-nintendo-3ds` at Tier 3\*.](https://github.com/rust-lang/rust/pull/88529/)
* [Add `armv7-unknown-linux-uclibceabihf` at Tier 3\*.](https://github.com/rust-lang/rust/pull/88952/)
* [Add `m68k-unknown-linux-gnu` at Tier 3\*.](https://github.com/rust-lang/rust/pull/88321/)
* [Add SOLID targets at Tier 3\*:](https://github.com/rust-lang/rust/pull/86191/) `aarch64-kmc-solid_asp3`, `armv7a-kmc-solid_asp3-eabi`, `armv7a-kmc-solid_asp3-eabihf`

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-42)Libraries
---------------------------

* [Avoid allocations and copying in `Vec::leak`](https://github.com/rust-lang/rust/pull/89337/)
* [Add `#[repr(i8)]` to `Ordering`](https://github.com/rust-lang/rust/pull/89507/)
* [Optimize `File::read_to_end` and `read_to_string`](https://github.com/rust-lang/rust/pull/89582/)
* [Update to Unicode 14.0](https://github.com/rust-lang/rust/pull/89614/)
* [Many more functions are marked `#[must_use]`](https://github.com/rust-lang/rust/issues/89692/), producing a warning
  when ignoring their return value. This helps catch mistakes such as expecting
  a function to mutate a value in place rather than return a new value.

[§](#stabilised-apis)Stabilised APIs
------------------------------------

* [`[T; N]::as_mut_slice`](https://doc.rust-lang.org/std/primitive.array.html#method.as_mut_slice)
* [`[T; N]::as_slice`](https://doc.rust-lang.org/std/primitive.array.html#method.as_slice)
* [`collections::TryReserveError`](https://doc.rust-lang.org/std/collections/struct.TryReserveError.html)
* [`HashMap::try_reserve`](https://doc.rust-lang.org/std/collections/hash_map/struct.HashMap.html#method.try_reserve)
* [`HashSet::try_reserve`](https://doc.rust-lang.org/std/collections/hash_set/struct.HashSet.html#method.try_reserve)
* [`String::try_reserve`](https://doc.rust-lang.org/alloc/string/struct.String.html#method.try_reserve)
* [`String::try_reserve_exact`](https://doc.rust-lang.org/alloc/string/struct.String.html#method.try_reserve_exact)
* [`Vec::try_reserve`](https://doc.rust-lang.org/std/vec/struct.Vec.html#method.try_reserve)
* [`Vec::try_reserve_exact`](https://doc.rust-lang.org/std/vec/struct.Vec.html#method.try_reserve_exact)
* [`VecDeque::try_reserve`](https://doc.rust-lang.org/std/collections/struct.VecDeque.html#method.try_reserve)
* [`VecDeque::try_reserve_exact`](https://doc.rust-lang.org/std/collections/struct.VecDeque.html#method.try_reserve_exact)
* [`Iterator::map_while`](https://doc.rust-lang.org/std/iter/trait.Iterator.html#method.map_while)
* [`iter::MapWhile`](https://doc.rust-lang.org/std/iter/struct.MapWhile.html)
* [`proc_macro::is_available`](https://doc.rust-lang.org/proc_macro/fn.is_available.html)
* [`Command::get_program`](https://doc.rust-lang.org/std/process/struct.Command.html#method.get_program)
* [`Command::get_args`](https://doc.rust-lang.org/std/process/struct.Command.html#method.get_args)
* [`Command::get_envs`](https://doc.rust-lang.org/std/process/struct.Command.html#method.get_envs)
* [`Command::get_current_dir`](https://doc.rust-lang.org/std/process/struct.Command.html#method.get_current_dir)
* [`CommandArgs`](https://doc.rust-lang.org/std/process/struct.CommandArgs.html)
* [`CommandEnvs`](https://doc.rust-lang.org/std/process/struct.CommandEnvs.html)

These APIs are now usable in const contexts:

* [`hint::unreachable_unchecked`](https://doc.rust-lang.org/std/hint/fn.unreachable_unchecked.html)

[§](#cargo-40)Cargo
-------------------

* [Stabilize custom profiles](https://github.com/rust-lang/cargo/pull/9943/)

[§](#compatibility-notes-42)Compatibility notes
-----------------------------------------------

* [Ignore derived `Clone` and `Debug` implementations during dead code analysis.](https://github.com/rust-lang/rust/pull/85200/)
  This will break some builds that set `#![deny(dead_code)]`.

[§](#internal-changes-31)Internal changes
-----------------------------------------

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc
and related tools.

* [Added an experimental backend for codegen with `libgccjit`.](https://github.com/rust-lang/rust/pull/87260/)

[§](#version-1561-2021-11-01)Version 1.56.1 (2021-11-01)
========================================================

* New lints to detect the presence of bidirectional-override Unicode
  codepoints in the compiled source code ([CVE-2021-42574](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2021-42574))

[§](#version-1560-2021-10-21)Version 1.56.0 (2021-10-21)
========================================================

[§](#language-44)Language
-------------------------

* [The 2021 Edition is now stable.](https://github.com/rust-lang/rust/pull/88100)
  See [the edition guide](https://doc.rust-lang.org/nightly/edition-guide/rust-2021/index.html) for more details.
* [The pattern in `binding @ pattern` can now also introduce new bindings.](https://github.com/rust-lang/rust/pull/85305)
* [Union field access is permitted in `const fn`.](https://github.com/rust-lang/rust/pull/85769#issuecomment-854363720)

[§](#compiler-41)Compiler
-------------------------

* [Upgrade to LLVM 13.](https://github.com/rust-lang/rust/pull/87570)
* [Support memory, address, and thread sanitizers on aarch64-unknown-freebsd.](https://github.com/rust-lang/rust/pull/88023)
* [Allow specifying a deployment target version for all iOS targets](https://github.com/rust-lang/rust/pull/87699)
* [Warnings can be forced on with `--force-warn`.](https://github.com/rust-lang/rust/pull/87472)
  This feature is primarily intended for usage by `cargo fix`, rather than end users.
* [Promote `aarch64-apple-ios-sim` to Tier 2\*.](https://github.com/rust-lang/rust/pull/87760)
* [Add `powerpc-unknown-freebsd` at Tier 3\*.](https://github.com/rust-lang/rust/pull/87370)
* [Add `riscv32imc-esp-espidf` at Tier 3\*.](https://github.com/rust-lang/rust/pull/87666)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-43)Libraries
---------------------------

* [Allow writing of incomplete UTF-8 sequences via stdout/stderr on Windows.](https://github.com/rust-lang/rust/pull/83342)
  The Windows console still requires valid Unicode, but this change allows
  splitting a UTF-8 character across multiple write calls. This allows, for
  instance, programs that just read and write data buffers (e.g. copying a file
  to stdout) without regard for Unicode or character boundaries.
* [Prefer `AtomicU{64,128}` over Mutex for Instant backsliding protection.](https://github.com/rust-lang/rust/pull/83093)
  For this use case, atomics scale much better under contention.
* [Implement `Extend<(A, B)>` for `(Extend<A>, Extend<B>)`](https://github.com/rust-lang/rust/pull/85835)
* [impl Default, Copy, Clone for std::io::Sink and std::io::Empty](https://github.com/rust-lang/rust/pull/86744)
* [`impl From<[(K, V); N]>` for all collections.](https://github.com/rust-lang/rust/pull/84111)
* [Remove `P: Unpin` bound on impl Future for Pin.](https://github.com/rust-lang/rust/pull/81363)
* [Treat invalid environment variable names as nonexistent.](https://github.com/rust-lang/rust/pull/86183)
  Previously, the environment functions would panic if given a variable name
  with an internal null character or equal sign (`=`). Now, these functions will
  just treat such names as nonexistent variables, since the OS cannot represent
  the existence of a variable with such a name.

[§](#stabilised-apis-1)Stabilised APIs
--------------------------------------

* [`std::os::unix::fs::chroot`](https://doc.rust-lang.org/stable/std/os/unix/fs/fn.chroot.html)
* [`UnsafeCell::raw_get`](https://doc.rust-lang.org/stable/std/cell/struct.UnsafeCell.html#method.raw_get)
* [`BufWriter::into_parts`](https://doc.rust-lang.org/stable/std/io/struct.BufWriter.html#method.into_parts)
* [`core::panic::{UnwindSafe, RefUnwindSafe, AssertUnwindSafe}`](https://github.com/rust-lang/rust/pull/84662)
  These APIs were previously stable in `std`, but are now also available in `core`.
* [`Vec::shrink_to`](https://doc.rust-lang.org/stable/std/vec/struct.Vec.html#method.shrink_to)
* [`String::shrink_to`](https://doc.rust-lang.org/stable/std/string/struct.String.html#method.shrink_to)
* [`OsString::shrink_to`](https://doc.rust-lang.org/stable/std/ffi/struct.OsString.html#method.shrink_to)
* [`PathBuf::shrink_to`](https://doc.rust-lang.org/stable/std/path/struct.PathBuf.html#method.shrink_to)
* [`BinaryHeap::shrink_to`](https://doc.rust-lang.org/stable/std/collections/struct.BinaryHeap.html#method.shrink_to)
* [`VecDeque::shrink_to`](https://doc.rust-lang.org/stable/std/collections/struct.VecDeque.html#method.shrink_to)
* [`HashMap::shrink_to`](https://doc.rust-lang.org/stable/std/collections/hash_map/struct.HashMap.html#method.shrink_to)
* [`HashSet::shrink_to`](https://doc.rust-lang.org/stable/std/collections/hash_set/struct.HashSet.html#method.shrink_to)

These APIs are now usable in const contexts:

* [`std::mem::transmute`](https://doc.rust-lang.org/stable/std/mem/fn.transmute.html)
* [`[T]::first`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.first)
* [`[T]::split_first`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.split_first)
* [`[T]::last`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.last)
* [`[T]::split_last`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.split_last)

[§](#cargo-41)Cargo
-------------------

* [Cargo supports specifying a minimum supported Rust version in Cargo.toml.](https://doc.rust-lang.org/nightly/cargo/reference/manifest.html#the-rust-version-field)
  This has no effect at present on dependency version selection.
  We encourage crates to specify their minimum supported Rust version, and we encourage CI systems
  that support Rust code to include a crate’s specified minimum version in the test matrix for that
  crate by default.

[§](#compatibility-notes-43)Compatibility notes
-----------------------------------------------

* [Update to new argument parsing rules on Windows.](https://github.com/rust-lang/rust/pull/87580)
  This adjusts Rust’s standard library to match the behavior of the standard
  libraries for C/C++. The rules have changed slightly over time, and this PR
  brings us to the latest set of rules (changed in 2008).
* [Disallow the aapcs calling convention on aarch64](https://github.com/rust-lang/rust/pull/88399)
  This was already not supported by LLVM; this change surfaces this lack of
  support with a better error message.
* [Make `SEMICOLON_IN_EXPRESSIONS_FROM_MACROS` warn by default](https://github.com/rust-lang/rust/pull/87385)
* [Warn when an escaped newline skips multiple lines.](https://github.com/rust-lang/rust/pull/87671)
* [Calls to `libc::getpid` / `std::process::id` from `Command::pre_exec`
  may return different values on glibc <= 2.24.](https://github.com/rust-lang/rust/pull/81825#issuecomment-808406918)
  Rust now invokes the `clone3` system call directly, when available, to use new functionality
  available via that system call. Older versions of glibc cache the result of `getpid`, and only
  update that cache when calling glibc’s clone/fork functions, so a direct system call bypasses
  that cache update. glibc 2.25 and newer no longer cache `getpid` for exactly this reason.

[§](#internal-changes-32)Internal changes
-----------------------------------------

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc
and related tools.

* [LLVM is compiled with PGO in published x86\_64-unknown-linux-gnu artifacts.](https://github.com/rust-lang/rust/pull/88069)
  This improves the performance of most Rust builds.
* [Unify representation of macros in internal data structures.](https://github.com/rust-lang/rust/pull/88019)
  This change fixes a host of bugs with the handling of macros by the compiler,
  as well as rustdoc.

[§](#version-1550-2021-09-09)Version 1.55.0 (2021-09-09)
========================================================

[§](#language-45)Language
-------------------------

* [You can now write open “from” range patterns (`X..`), which will start at `X` and
  will end at the maximum value of the integer.](https://github.com/rust-lang/rust/pull/83918)
* [You can now explicitly import the prelude of different editions
  through `std::prelude` (e.g. `use std::prelude::rust_2021::*;`).](https://github.com/rust-lang/rust/pull/86294)

[§](#compiler-42)Compiler
-------------------------

* [Added tier 3\* support for `powerpc64le-unknown-freebsd`.](https://github.com/rust-lang/rust/pull/83572)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-44)Libraries
---------------------------

* [Updated std’s float parsing to use the Eisel-Lemire algorithm.](https://github.com/rust-lang/rust/pull/86761)
  These improvements should in general provide faster string parsing of floats,
  no longer reject certain valid floating point values, and reduce
  the produced code size for non-stripped artifacts.
* [`string::Drain` now implements `AsRef<str>` and `AsRef<[u8]>`.](https://github.com/rust-lang/rust/pull/86858)

[§](#stabilised-apis-2)Stabilised APIs
--------------------------------------

* [`Bound::cloned`](https://doc.rust-lang.org/stable/std/ops/enum.Bound.html#method.cloned)
* [`Drain::as_str`](https://doc.rust-lang.org/stable/std/string/struct.Drain.html#method.as_str)
* [`IntoInnerError::into_error`](https://doc.rust-lang.org/stable/std/io/struct.IntoInnerError.html#method.into_error)
* [`IntoInnerError::into_parts`](https://doc.rust-lang.org/stable/std/io/struct.IntoInnerError.html#method.into_parts)
* [`MaybeUninit::assume_init_mut`](https://doc.rust-lang.org/stable/std/mem/union.MaybeUninit.html#method.assume_init_mut)
* [`MaybeUninit::assume_init_ref`](https://doc.rust-lang.org/stable/std/mem/union.MaybeUninit.html#method.assume_init_ref)
* [`MaybeUninit::write`](https://doc.rust-lang.org/stable/std/mem/union.MaybeUninit.html#method.write)
* [`array::map`](https://doc.rust-lang.org/stable/std/primitive.array.html#method.map)
* [`ops::ControlFlow`](https://doc.rust-lang.org/stable/std/ops/enum.ControlFlow.html)
* [`x86::_bittest`](https://doc.rust-lang.org/stable/core/arch/x86/fn._bittest.html)
* [`x86::_bittestandcomplement`](https://doc.rust-lang.org/stable/core/arch/x86/fn._bittestandcomplement.html)
* [`x86::_bittestandreset`](https://doc.rust-lang.org/stable/core/arch/x86/fn._bittestandreset.html)
* [`x86::_bittestandset`](https://doc.rust-lang.org/stable/core/arch/x86/fn._bittestandset.html)
* [`x86_64::_bittest64`](https://doc.rust-lang.org/stable/core/arch/x86_64/fn._bittest64.html)
* [`x86_64::_bittestandcomplement64`](https://doc.rust-lang.org/stable/core/arch/x86_64/fn._bittestandcomplement64.html)
* [`x86_64::_bittestandreset64`](https://doc.rust-lang.org/stable/core/arch/x86_64/fn._bittestandreset64.html)
* [`x86_64::_bittestandset64`](https://doc.rust-lang.org/stable/core/arch/x86_64/fn._bittestandset64.html)

The following previously stable functions are now `const`.

* [`str::from_utf8_unchecked`](https://doc.rust-lang.org/stable/std/str/fn.from_utf8_unchecked.html)

[§](#cargo-42)Cargo
-------------------

* [Cargo will now deduplicate compiler diagnostics to the terminal when invoking
  rustc in parallel such as when using `cargo test`.](https://github.com/rust-lang/cargo/pull/9675)
* [The package definition in `cargo metadata` now includes the `"default_run"`
  field from the manifest.](https://github.com/rust-lang/cargo/pull/9550)
* [Added `cargo d` as an alias for `cargo doc`.](https://github.com/rust-lang/cargo/pull/9680)
* [Added `{lib}` as formatting option for `cargo tree` to print the `"lib_name"`
  of packages.](https://github.com/rust-lang/cargo/pull/9663)

[§](#rustdoc-26)Rustdoc
-----------------------

* [Added “Go to item on exact match” search option.](https://github.com/rust-lang/rust/pull/85876)
* [The “Implementors” section on traits no longer shows redundant
  method definitions.](https://github.com/rust-lang/rust/pull/85970)
* [Trait implementations are toggled open by default.](https://github.com/rust-lang/rust/pull/86260) This should make the
  implementations more searchable by tools like `CTRL+F` in your browser.
* [Intra-doc links should now correctly resolve associated items (e.g. methods)
  through type aliases.](https://github.com/rust-lang/rust/pull/86334)
* [Traits which are marked with `#[doc(hidden)]` will no longer appear in the
  “Trait Implementations” section.](https://github.com/rust-lang/rust/pull/86513)

[§](#compatibility-notes-44)Compatibility Notes
-----------------------------------------------

* [std functions that return an `io::Error` will no longer use the
  `ErrorKind::Other` variant.](https://github.com/rust-lang/rust/pull/85746) This is to better reflect that these
  kinds of errors could be categorised [into newer more specific `ErrorKind`
  variants](https://github.com/rust-lang/rust/pull/79965), and that they do not represent a user error.
* [Using environment variable names with `process::Command` on Windows now
  behaves as expected.](https://github.com/rust-lang/rust/pull/85270) Previously using environment variables with
  `Command` would cause them to be ASCII-uppercased.
* [Rustdoc will now warn on using rustdoc lints that aren’t prefixed
  with `rustdoc::`](https://github.com/rust-lang/rust/pull/86849)
* `RUSTFLAGS` is no longer set for build scripts. Build scripts
  should use `CARGO_ENCODED_RUSTFLAGS` instead. See the
  [documentation](https://doc.rust-lang.org/nightly/cargo/reference/environment-variables.html#environment-variables-cargo-sets-for-build-scripts)
  for more details.

[§](#version-1540-2021-07-29)Version 1.54.0 (2021-07-29)
========================================================

[§](#language-46)Language
-------------------------

* [You can now use macros for values in some built-in attributes.](https://github.com/rust-lang/rust/pull/83366)
  This primarily allows you to call macros within the `#[doc]` attribute. For
  example, to include external documentation in your crate, you can now write
  the following:

  ```
  #![doc = include_str!("README.md")]
  ```
* [You can now cast between unsized slice types (and types which contain
  unsized slices) in `const fn`.](https://github.com/rust-lang/rust/pull/85078)
* [You can now use multiple generic lifetimes with `impl Trait` where the
  lifetimes don’t explicitly outlive another.](https://github.com/rust-lang/rust/pull/84701) In code this means
  that you can now have `impl Trait<'a, 'b>` where as before you could
  only have `impl Trait<'a, 'b> where 'b: 'a`.

[§](#compiler-43)Compiler
-------------------------

* [Rustc will now search for custom JSON targets in
  `/lib/rustlib/<target-triple>/target.json` where `/` is the “sysroot”
  directory.](https://github.com/rust-lang/rust/pull/83800) You can find your sysroot directory by running
  `rustc --print sysroot`.
* [Added `wasm` as a `target_family` for WebAssembly platforms.](https://github.com/rust-lang/rust/pull/84072)
* [You can now use `#[target_feature]` on safe functions when targeting
  WebAssembly platforms.](https://github.com/rust-lang/rust/pull/84988)
* [Improved debugger output for enums on Windows MSVC platforms.](https://github.com/rust-lang/rust/pull/85292)
* [Added tier 3\* support for `bpfel-unknown-none`
  and `bpfeb-unknown-none`.](https://github.com/rust-lang/rust/pull/79608)
* [`-Zmutable-noalias=yes`](https://github.com/rust-lang/rust/pull/82834) is enabled by default when using LLVM 12 or above.

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-45)Libraries
---------------------------

* [`panic::panic_any` will now `#[track_caller]`.](https://github.com/rust-lang/rust/pull/85745)
* [Added `OutOfMemory` as a variant of `io::ErrorKind`.](https://github.com/rust-lang/rust/pull/84744)
* [`proc_macro::Literal` now implements `FromStr`.](https://github.com/rust-lang/rust/pull/84717)
* [The implementations of vendor intrinsics in core::arch have been
  significantly refactored.](https://github.com/rust-lang/rust/pull/83278) The main user-visible changes are
  a 50% reduction in the size of libcore.rlib and stricter validation
  of constant operands passed to intrinsics. The latter is technically
  a breaking change, but allows Rust to more closely match the C vendor
  intrinsics API.

[§](#stabilized-apis-43)Stabilized APIs
---------------------------------------

* [`BTreeMap::into_keys`](https://doc.rust-lang.org/std/collections/struct.BTreeMap.html#method.into_keys)
* [`BTreeMap::into_values`](https://doc.rust-lang.org/std/collections/struct.BTreeMap.html#method.into_values)
* [`HashMap::into_keys`](https://doc.rust-lang.org/std/collections/struct.HashMap.html#method.into_keys)
* [`HashMap::into_values`](https://doc.rust-lang.org/std/collections/struct.HashMap.html#method.into_values)
* [`arch::wasm32`](https://doc.rust-lang.org/core/arch/wasm32/index.html)
* [`VecDeque::binary_search`](https://doc.rust-lang.org/std/collections/struct.VecDeque.html#method.binary_search)
* [`VecDeque::binary_search_by`](https://doc.rust-lang.org/std/collections/struct.VecDeque.html#method.binary_search_by)
* [`VecDeque::binary_search_by_key`](https://doc.rust-lang.org/std/collections/struct.VecDeque.html#method.binary_search_by_key)
* [`VecDeque::partition_point`](https://doc.rust-lang.org/std/collections/struct.VecDeque.html#method.partition_point)

[§](#cargo-43)Cargo
-------------------

* [Added the `--prune <spec>` option to `cargo-tree` to remove a package from
  the dependency graph.](https://github.com/rust-lang/cargo/pull/9520)
* [Added the `--depth` option to `cargo-tree` to print only to a certain depth
  in the tree](https://github.com/rust-lang/cargo/pull/9499)
* [Added the `no-proc-macro` value to `cargo-tree --edges` to hide procedural
  macro dependencies.](https://github.com/rust-lang/cargo/pull/9488)
* [A new environment variable named `CARGO_TARGET_TMPDIR` is available.](https://github.com/rust-lang/cargo/pull/9375)
  This variable points to a directory that integration tests and benches
  can use as a “scratchpad” for testing filesystem operations.

[§](#compatibility-notes-45)Compatibility Notes
-----------------------------------------------

* [Mixing Option and Result via `?` is no longer permitted in closures for inferred types.](https://github.com/rust-lang/rust/issues/86831)
* [Previously unsound code is no longer permitted where different constructors in branches
  could require different lifetimes.](https://github.com/rust-lang/rust/issues/85574)
* As previously mentioned the [`std::arch` intrinsics now uses stricter const checking](https://github.com/rust-lang/rust/pull/83278)
  than before and may reject some previously accepted code.
* [`i128` multiplication on Cortex M0+ platforms currently unconditionally causes overflow
  when compiled with `codegen-units = 1`.](https://github.com/rust-lang/rust/issues/86063)

[§](#version-1530-2021-06-17)Version 1.53.0 (2021-06-17)
========================================================

[§](#language-47)Language
-------------------------

* [You can now use unicode for identifiers.](https://github.com/rust-lang/rust/pull/83799) This allows multilingual
  identifiers but still doesn’t allow glyphs that are not considered characters
  such as `◆` or `🦀`. More specifically you can now use any identifier that
  matches the UAX #31 “Unicode Identifier and Pattern Syntax” standard. This
  is the same standard as languages like Python, however Rust uses NFC
  normalization which may be different from other languages.
* [You can now specify “or patterns” inside pattern matches.](https://github.com/rust-lang/rust/pull/79278)
  Previously you could only use `|` (OR) on complete patterns. E.g.

  ```
  let x = Some(2u8);
  // Before
  matches!(x, Some(1) | Some(2));
  // Now
  matches!(x, Some(1 | 2));
  ```
* [Added the `:pat_param` `macro_rules!` matcher.](https://github.com/rust-lang/rust/pull/83386) This matcher
  has the same semantics as the `:pat` matcher. This is to allow `:pat`
  to change semantics to being a pattern fragment in a future edition.

[§](#compiler-44)Compiler
-------------------------

* [Updated the minimum external LLVM version to LLVM 10.](https://github.com/rust-lang/rust/pull/83387)
* [Added Tier 3\* support for the `wasm64-unknown-unknown` target.](https://github.com/rust-lang/rust/pull/80525)
* [Improved debuginfo for closures and async functions on Windows MSVC.](https://github.com/rust-lang/rust/pull/83941)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-46)Libraries
---------------------------

* [Abort messages will now forward to `android_set_abort_message` on
  Android platforms when available.](https://github.com/rust-lang/rust/pull/81469)
* [`slice::IterMut<'_, T>` now implements `AsRef<[T]>`](https://github.com/rust-lang/rust/pull/82771)
* [Arrays of any length now implement `IntoIterator`.](https://github.com/rust-lang/rust/pull/84147)
  Currently calling `.into_iter()` as a method on an array will
  return `impl Iterator<Item=&T>`, but this may change in a
  future edition to change `Item` to `T`. Calling `IntoIterator::into_iter`
  directly on arrays will provide `impl Iterator<Item=T>` as expected.
* [`leading_zeros`, and `trailing_zeros` are now available on all
  `NonZero` integer types.](https://github.com/rust-lang/rust/pull/84082)
* [`{f32, f64}::from_str` now parse and print special values
  (`NaN`, `-0`) according to IEEE 754.](https://github.com/rust-lang/rust/pull/78618)
* [You can now index into slices using `(Bound<usize>, Bound<usize>)`.](https://github.com/rust-lang/rust/pull/77704)
* [Add the `BITS` associated constant to all numeric types.](https://github.com/rust-lang/rust/pull/82565)

[§](#stabilised-apis-3)Stabilised APIs
--------------------------------------

* [`AtomicBool::fetch_update`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicBool.html#method.fetch_update)
* [`AtomicPtr::fetch_update`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicPtr.html#method.fetch_update)
* [`BTreeMap::retain`](https://doc.rust-lang.org/std/collections/struct.BTreeMap.html#method.retain)
* [`BTreeSet::retain`](https://doc.rust-lang.org/std/collections/struct.BTreeSet.html#method.retain)
* [`BufReader::seek_relative`](https://doc.rust-lang.org/std/io/struct.BufReader.html#method.seek_relative)
* [`DebugStruct::non_exhaustive`](https://doc.rust-lang.org/std/fmt/struct.DebugStruct.html#method.finish_non_exhaustive)
* [`Duration::MAX`](https://doc.rust-lang.org/std/time/struct.Duration.html#associatedconstant.MAX)
* [`Duration::ZERO`](https://doc.rust-lang.org/std/time/struct.Duration.html#associatedconstant.ZERO)
* [`Duration::is_zero`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.is_zero)
* [`Duration::saturating_add`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.saturating_add)
* [`Duration::saturating_mul`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.saturating_mul)
* [`Duration::saturating_sub`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.saturating_sub)
* [`ErrorKind::Unsupported`](https://doc.rust-lang.org/std/io/enum.ErrorKind.html#variant.Unsupported)
* [`Option::insert`](https://doc.rust-lang.org/std/option/enum.Option.html#method.insert)
* [`Ordering::is_eq`](https://doc.rust-lang.org/std/cmp/enum.Ordering.html#method.is_eq)
* [`Ordering::is_ge`](https://doc.rust-lang.org/std/cmp/enum.Ordering.html#method.is_ge)
* [`Ordering::is_gt`](https://doc.rust-lang.org/std/cmp/enum.Ordering.html#method.is_gt)
* [`Ordering::is_le`](https://doc.rust-lang.org/std/cmp/enum.Ordering.html#method.is_le)
* [`Ordering::is_lt`](https://doc.rust-lang.org/std/cmp/enum.Ordering.html#method.is_lt)
* [`Ordering::is_ne`](https://doc.rust-lang.org/std/cmp/enum.Ordering.html#method.is_ne)
* [`OsStr::is_ascii`](https://doc.rust-lang.org/std/ffi/struct.OsStr.html#method.is_ascii)
* [`OsStr::make_ascii_lowercase`](https://doc.rust-lang.org/std/ffi/struct.OsStr.html#method.make_ascii_lowercase)
* [`OsStr::make_ascii_uppercase`](https://doc.rust-lang.org/std/ffi/struct.OsStr.html#method.make_ascii_uppercase)
* [`OsStr::to_ascii_lowercase`](https://doc.rust-lang.org/std/ffi/struct.OsStr.html#method.to_ascii_lowercase)
* [`OsStr::to_ascii_uppercase`](https://doc.rust-lang.org/std/ffi/struct.OsStr.html#method.to_ascii_uppercase)
* [`Peekable::peek_mut`](https://doc.rust-lang.org/std/iter/struct.Peekable.html#method.peek_mut)
* [`Rc::decrement_strong_count`](https://doc.rust-lang.org/std/rc/struct.Rc.html#method.decrement_strong_count)
* [`Rc::increment_strong_count`](https://doc.rust-lang.org/std/rc/struct.Rc.html#method.increment_strong_count)
* [`Vec::extend_from_within`](https://doc.rust-lang.org/beta/std/vec/struct.Vec.html#method.extend_from_within)
* [`array::from_mut`](https://doc.rust-lang.org/beta/std/array/fn.from_mut.html)
* [`array::from_ref`](https://doc.rust-lang.org/stable/std/array/fn.from_ref.html)
* [`cmp::max_by_key`](https://doc.rust-lang.org/beta/std/cmp/fn.max_by_key.html)
* [`cmp::max_by`](https://doc.rust-lang.org/beta/std/cmp/fn.max_by.html)
* [`cmp::min_by_key`](https://doc.rust-lang.org/beta/std/cmp/fn.min_by_key.html)
* [`cmp::min_by`](https://doc.rust-lang.org/beta/std/cmp/fn.min_by.html)
* [`f32::is_subnormal`](https://doc.rust-lang.org/std/primitive.f32.html#method.is_subnormal)
* [`f64::is_subnormal`](https://doc.rust-lang.org/std/primitive.f64.html#method.is_subnormal)

[§](#cargo-44)Cargo
-------------------

* [Cargo now supports git repositories where the default `HEAD` branch is not
  “master”.](https://github.com/rust-lang/cargo/pull/9392) This also includes a switch to the version 3 `Cargo.lock` format
  which can handle default branches correctly.
* [macOS targets now default to `unpacked` split-debuginfo.](https://github.com/rust-lang/cargo/pull/9298)
* [The `authors` field is no longer included in `Cargo.toml` for new
  projects.](https://github.com/rust-lang/cargo/pull/9282)

[§](#rustdoc-27)Rustdoc
-----------------------

* [Added the `rustdoc::bare_urls` lint that warns when you have URLs
  without hyperlinks.](https://github.com/rust-lang/rust/pull/81764)

[§](#compatibility-notes-46)Compatibility Notes
-----------------------------------------------

* [Implement token-based handling of attributes during expansion](https://github.com/rust-lang/rust/pull/82608)
* [`Ipv4::from_str` will now reject octal format IP addresses in addition
  to rejecting hexadecimal IP addresses.](https://github.com/rust-lang/rust/pull/83652) The octal format can lead
  to confusion and potential security vulnerabilities and [is no
  longer recommended](https://datatracker.ietf.org/doc/html/rfc6943#section-3.1.1).
* [The added `BITS` constant may conflict with external definitions.](https://github.com/rust-lang/rust/pull/85667)
  In particular, this was known to be a problem in the `lexical-core` crate,
  but they have published fixes for semantic versions 0.4 through 0.7. To
  update this dependency alone, use `cargo update -p lexical-core`.
* Incremental compilation remains off by default, unless one uses the `RUSTC_FORCE_INCREMENTAL=1` environment variable added in 1.52.1.

[§](#internal-only)Internal Only
--------------------------------

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc and
related tools.

* [Rework the `std::sys::windows::alloc` implementation.](https://github.com/rust-lang/rust/pull/83065)
* [rustdoc: Don’t enter an infer\_ctxt in get\_blanket\_impls for impls that aren’t blanket impls.](https://github.com/rust-lang/rust/pull/82864)
* [rustdoc: Only look at blanket impls in `get_blanket_impls`](https://github.com/rust-lang/rust/pull/83681)
* [Rework rustdoc const type](https://github.com/rust-lang/rust/pull/82873)

[§](#version-1521-2021-05-10)Version 1.52.1 (2021-05-10)
========================================================

This release disables incremental compilation, unless the user has explicitly
opted in via the newly added RUSTC\_FORCE\_INCREMENTAL=1 environment variable.

This is due to the widespread, and frequently occurring, breakage encountered by
Rust users due to newly enabled incremental verification in 1.52.0. Notably,
Rust users **should** upgrade to 1.52.0 or 1.52.1: the bugs that are detected by
newly added incremental verification are still present in past stable versions,
and are not yet fixed on any channel. These bugs can lead to miscompilation of
Rust binaries.

These problems only affect incremental builds, so release builds with Cargo
should not be affected unless the user has explicitly opted into incremental.
Debug and check builds are affected.

See [84970](https://github.com/rust-lang/rust/issues/84970) for more details.

[§](#version-1520-2021-05-06)Version 1.52.0 (2021-05-06)
========================================================

[§](#language-48)Language
-------------------------

* [Added the `unsafe_op_in_unsafe_fn` lint, which checks whether the unsafe code
  in an `unsafe fn` is wrapped in a `unsafe` block.](https://github.com/rust-lang/rust/pull/79208) This lint
  is allowed by default, and may become a warning or hard error in a
  future edition.
* [You can now cast mutable references to arrays to a pointer of the same type as
  the element.](https://github.com/rust-lang/rust/pull/81479)

[§](#compiler-45)Compiler
-------------------------

* [Upgraded the default LLVM to LLVM 12.](https://github.com/rust-lang/rust/pull/81451)

Added tier 3\* support for the following targets.

* [`s390x-unknown-linux-musl`](https://github.com/rust-lang/rust/pull/82166)
* [`riscv32gc-unknown-linux-musl` & `riscv64gc-unknown-linux-musl`](https://github.com/rust-lang/rust/pull/82202)
* [`powerpc-unknown-openbsd`](https://github.com/rust-lang/rust/pull/82733)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-47)Libraries
---------------------------

* [`OsString` now implements `Extend` and `FromIterator`.](https://github.com/rust-lang/rust/pull/82121)
* [`cmp::Reverse` now has `#[repr(transparent)]` representation.](https://github.com/rust-lang/rust/pull/81879)
* [`Arc<impl Error>` now implements `error::Error`.](https://github.com/rust-lang/rust/pull/80553)
* [All integer division and remainder operations are now `const`.](https://github.com/rust-lang/rust/pull/80962)

[§](#stabilised-apis-4)Stabilised APIs
--------------------------------------

* [`Arguments::as_str`](https://doc.rust-lang.org/stable/std/fmt/struct.Arguments.html#method.as_str)
* [`char::MAX`](https://doc.rust-lang.org/std/primitive.char.html#associatedconstant.MAX)
* [`char::REPLACEMENT_CHARACTER`](https://doc.rust-lang.org/std/primitive.char.html#associatedconstant.REPLACEMENT_CHARACTER)
* [`char::UNICODE_VERSION`](https://doc.rust-lang.org/std/primitive.char.html#associatedconstant.UNICODE_VERSION)
* [`char::decode_utf16`](https://doc.rust-lang.org/std/primitive.char.html#method.decode_utf16)
* [`char::from_digit`](https://doc.rust-lang.org/std/primitive.char.html#method.from_digit)
* [`char::from_u32_unchecked`](https://doc.rust-lang.org/std/primitive.char.html#method.from_u32_unchecked)
* [`char::from_u32`](https://doc.rust-lang.org/std/primitive.char.html#method.from_u32)
* [`slice::partition_point`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.partition_point)
* [`str::rsplit_once`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.rsplit_once)
* [`str::split_once`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.split_once)

The following previously stable APIs are now `const`.

* [`char::len_utf8`](https://doc.rust-lang.org/stable/std/primitive.char.html#method.len_utf8)
* [`char::len_utf16`](https://doc.rust-lang.org/stable/std/primitive.char.html#method.len_utf16)
* [`char::to_ascii_uppercase`](https://doc.rust-lang.org/stable/std/primitive.char.html#method.to_ascii_uppercase)
* [`char::to_ascii_lowercase`](https://doc.rust-lang.org/stable/std/primitive.char.html#method.to_ascii_lowercase)
* [`char::eq_ignore_ascii_case`](https://doc.rust-lang.org/stable/std/primitive.char.html#method.eq_ignore_ascii_case)
* [`u8::to_ascii_uppercase`](https://doc.rust-lang.org/stable/std/primitive.u8.html#method.to_ascii_uppercase)
* [`u8::to_ascii_lowercase`](https://doc.rust-lang.org/stable/std/primitive.u8.html#method.to_ascii_lowercase)
* [`u8::eq_ignore_ascii_case`](https://doc.rust-lang.org/stable/std/primitive.u8.html#method.eq_ignore_ascii_case)

[§](#rustdoc-28)Rustdoc
-----------------------

* [Rustdoc lints are now treated as a tool lint, meaning that
  lints are now prefixed with `rustdoc::` (e.g. `#[warn(rustdoc::broken_intra_doc_links)]`).](https://github.com/rust-lang/rust/pull/80527)
  Using the old style is still allowed, and will become a warning in
  a future release.
* [Rustdoc now supports argument files.](https://github.com/rust-lang/rust/pull/82261)
* [Rustdoc now generates smart punctuation for documentation.](https://github.com/rust-lang/rust/pull/79423)
* [You can now use “task lists” in Rustdoc Markdown.](https://github.com/rust-lang/rust/pull/81766) E.g.

  ```
  - [x] Complete
  - [ ] Todo
  ```

[§](#misc-8)Misc
----------------

* [You can now pass multiple filters to tests.](https://github.com/rust-lang/rust/pull/81356) E.g.
  `cargo test -- foo bar` will run all tests that match `foo` and `bar`.
* [Rustup now distributes PDB symbols for the `std` library on Windows,
  allowing you to see `std` symbols when debugging.](https://github.com/rust-lang/rust/pull/82218)

[§](#internal-only-1)Internal Only
----------------------------------

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc and
related tools.

* [Check the result cache before the DepGraph when ensuring queries](https://github.com/rust-lang/rust/pull/81855)
* [Try fast\_reject::simplify\_type in coherence before doing full check](https://github.com/rust-lang/rust/pull/81744)
* [Only store a LocalDefId in some HIR nodes](https://github.com/rust-lang/rust/pull/81611)
* [Store HIR attributes in a side table](https://github.com/rust-lang/rust/pull/79519)

[§](#compatibility-notes-47)Compatibility Notes
-----------------------------------------------

* [Cargo build scripts are now forbidden from setting `RUSTC_BOOTSTRAP`.](https://github.com/rust-lang/cargo/pull/9181)
* [Removed support for the `x86_64-rumprun-netbsd` target.](https://github.com/rust-lang/rust/pull/82594)
* [Deprecated the `x86_64-sun-solaris` target in favor of `x86_64-pc-solaris`.](https://github.com/rust-lang/rust/pull/82216)
* [Rustdoc now only accepts `,`, , and `\t` as delimiters for specifying
  languages in code blocks.](https://github.com/rust-lang/rust/pull/78429)
* [Rustc now catches more cases of `pub_use_of_private_extern_crate`](https://github.com/rust-lang/rust/pull/80763)
* [Changes in how proc macros handle whitespace may lead to panics when used
  with older `proc-macro-hack` versions. A `cargo update` should be sufficient to fix this in all cases.](https://github.com/rust-lang/rust/issues/84136)
* [Turn `#[derive]` into a regular macro attribute](https://github.com/rust-lang/rust/pull/79078)

[§](#version-1510-2021-03-25)Version 1.51.0 (2021-03-25)
========================================================

[§](#language-49)Language
-------------------------

* [You can now parameterize items such as functions, traits, and `struct`s by constant
  values in addition to by types and lifetimes.](https://github.com/rust-lang/rust/pull/79135) Also known as “const generics”
  E.g. you can now write the following. Note: Only values of primitive integers,
  `bool`, or `char` types are currently permitted.

  ```
  struct GenericArray<T, const LENGTH: usize> {
      inner: [T; LENGTH]
  }

  impl<T, const LENGTH: usize> GenericArray<T, LENGTH> {
      const fn last(&self) -> Option<&T> {
          if LENGTH == 0 {
              None
          } else {
              Some(&self.inner[LENGTH - 1])
          }
      }
  }
  ```

[§](#compiler-46)Compiler
-------------------------

* [Added the `-Csplit-debuginfo` codegen option for macOS platforms.](https://github.com/rust-lang/rust/pull/79570)
  This option controls whether debug information is split across multiple files
  or packed into a single file. **Note** This option is unstable on other platforms.
* [Added tier 3\* support for `aarch64_be-unknown-linux-gnu`,
  `aarch64-unknown-linux-gnu_ilp32`, and `aarch64_be-unknown-linux-gnu_ilp32` targets.](https://github.com/rust-lang/rust/pull/81455)
* [Added tier 3 support for `i386-unknown-linux-gnu` and `i486-unknown-linux-gnu` targets.](https://github.com/rust-lang/rust/pull/80662)
* [The `target-cpu=native` option will now detect individual features of CPUs.](https://github.com/rust-lang/rust/pull/80749)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-48)Libraries
---------------------------

* [`Box::downcast` is now also implemented for any `dyn Any + Send + Sync` object.](https://github.com/rust-lang/rust/pull/80945)
* [`str` now implements `AsMut<str>`.](https://github.com/rust-lang/rust/pull/80279)
* [`u64` and `u128` now implement `From<char>`.](https://github.com/rust-lang/rust/pull/79502)
* [`Error` is now implemented for `&T` where `T` implements `Error`.](https://github.com/rust-lang/rust/pull/75180)
* [`Poll::{map_ok, map_err}` are now implemented for `Poll<Option<Result<T, E>>>`.](https://github.com/rust-lang/rust/pull/80968)
* [`unsigned_abs` is now implemented for all signed integer types.](https://github.com/rust-lang/rust/pull/80959)
* [`io::Empty` now implements `io::Seek`.](https://github.com/rust-lang/rust/pull/78044)
* [`rc::Weak<T>` and `sync::Weak<T>`’s methods such as `as_ptr` are now implemented for
  `T: ?Sized` types.](https://github.com/rust-lang/rust/pull/80764)
* [`Div` and `Rem` by their `NonZero` variant is now implemented for all unsigned integers.](https://github.com/rust-lang/rust/pull/79134)

[§](#stabilized-apis-44)Stabilized APIs
---------------------------------------

* [`Arc::decrement_strong_count`](https://doc.rust-lang.org/nightly/std/sync/struct.Arc.html#method.decrement_strong_count)
* [`Arc::increment_strong_count`](https://doc.rust-lang.org/nightly/std/sync/struct.Arc.html#method.increment_strong_count)
* [`Once::call_once_force`](https://doc.rust-lang.org/stable/std/sync/struct.Once.html#method.call_once_force)
* [`Peekable::next_if_eq`](https://doc.rust-lang.org/stable/std/iter/struct.Peekable.html#method.next_if_eq)
* [`Peekable::next_if`](https://doc.rust-lang.org/stable/std/iter/struct.Peekable.html#method.next_if)
* [`Seek::stream_position`](https://doc.rust-lang.org/nightly/std/io/trait.Seek.html#method.stream_position)
* [`array::IntoIter`](https://doc.rust-lang.org/nightly/std/array/struct.IntoIter.html)
* [`panic::panic_any`](https://doc.rust-lang.org/stable/std/panic/fn.panic_any.html)
* [`ptr::addr_of!`](https://doc.rust-lang.org/nightly/std/ptr/macro.addr_of.html)
* [`ptr::addr_of_mut!`](https://doc.rust-lang.org/nightly/std/ptr/macro.addr_of_mut.html)
* [`slice::fill_with`](https://doc.rust-lang.org/nightly/std/primitive.slice.html#method.fill_with)
* [`slice::split_inclusive_mut`](https://doc.rust-lang.org/nightly/std/primitive.slice.html#method.split_inclusive_mut)
* [`slice::split_inclusive`](https://doc.rust-lang.org/nightly/std/primitive.slice.html#method.split_inclusive)
* [`slice::strip_prefix`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.strip_prefix)
* [`slice::strip_suffix`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.strip_suffix)
* [`str::split_inclusive`](https://doc.rust-lang.org/nightly/std/primitive.str.html#method.split_inclusive)
* [`sync::OnceState`](https://doc.rust-lang.org/stable/std/sync/struct.OnceState.html)
* [`task::Wake`](https://doc.rust-lang.org/nightly/std/task/trait.Wake.html)
* [`VecDeque::range`](https://doc.rust-lang.org/nightly/std/collections/struct.VecDeque.html#method.range)
* [`VecDeque::range_mut`](https://doc.rust-lang.org/nightly/std/collections/struct.VecDeque.html#method.range_mut)

[§](#cargo-45)Cargo
-------------------

* [Added the `split-debuginfo` profile option to control the -Csplit-debuginfo
  codegen option.](https://github.com/rust-lang/cargo/pull/9112)
* [Added the `resolver` field to `Cargo.toml` to enable the new feature resolver
  and CLI option behavior.](https://github.com/rust-lang/cargo/pull/8997) Version 2 of the feature resolver will try
  to avoid unifying features of dependencies where that unification could be unwanted.
  Such as using the same dependency with a `std` feature in a build scripts and
  proc-macros, while using the `no-std` feature in the final binary. See the
  [Cargo book documentation](https://doc.rust-lang.org/nightly/cargo/reference/features.html#feature-resolver-version-2) for more information on the feature.

[§](#rustdoc-29)Rustdoc
-----------------------

* [Rustdoc will now include documentation for methods available from *nested* `Deref` traits.](https://github.com/rust-lang/rust/pull/80653)
* [You can now provide a `--default-theme` flag which sets the default theme to use for
  documentation.](https://github.com/rust-lang/rust/pull/79642)

Various improvements to intra-doc links:

* [You can link to non-path primitives such as `slice`.](https://github.com/rust-lang/rust/pull/80181)
* [You can link to associated items.](https://github.com/rust-lang/rust/pull/74489)
* [You can now include generic parameters when linking to items, like `Vec<T>`.](https://github.com/rust-lang/rust/pull/76934)

[§](#misc-9)Misc
----------------

* [You can now pass `--include-ignored` to tests (e.g. with
  `cargo test -- --include-ignored`) to include testing tests marked `#[ignore]`.](https://github.com/rust-lang/rust/pull/80053)

[§](#compatibility-notes-48)Compatibility Notes
-----------------------------------------------

* [WASI platforms no longer use the `wasm-bindgen` ABI, and instead use the wasm32 ABI.](https://github.com/rust-lang/rust/pull/79998)
* [`rustc` no longer promotes division, modulo and indexing operations to `const` that
  could fail.](https://github.com/rust-lang/rust/pull/80579)
* [The minimum version of glibc for the following platforms has been bumped to version 2.31
  for the distributed artifacts.](https://github.com/rust-lang/rust/pull/81521)
  + `armv5te-unknown-linux-gnueabi`
  + `sparc64-unknown-linux-gnu`
  + `thumbv7neon-unknown-linux-gnueabihf`
  + `armv7-unknown-linux-gnueabi`
  + `x86_64-unknown-linux-gnux32`
* [`atomic::spin_loop_hint` has been deprecated.](https://github.com/rust-lang/rust/pull/80966) It’s recommended to use `hint::spin_loop` instead.

[§](#internal-only-2)Internal Only
----------------------------------

* [Consistently avoid constructing optimized MIR when not doing codegen](https://github.com/rust-lang/rust/pull/80718)

[§](#version-1500-2021-02-11)Version 1.50.0 (2021-02-11)
========================================================

[§](#language-50)Language
-------------------------

* [You can now use `const` values for `x` in `[x; N]` array expressions.](https://github.com/rust-lang/rust/pull/79270)
  This has been technically possible since 1.38.0, as it was unintentionally stabilized.
* [Assignments to `ManuallyDrop<T>` union fields are now considered safe.](https://github.com/rust-lang/rust/pull/78068)

[§](#compiler-47)Compiler
-------------------------

* [Added tier 3\* support for the `armv5te-unknown-linux-uclibceabi` target.](https://github.com/rust-lang/rust/pull/78142)
* [Added tier 3 support for the `aarch64-apple-ios-macabi` target.](https://github.com/rust-lang/rust/pull/77484)
* [The `x86_64-unknown-freebsd` is now built with the full toolset.](https://github.com/rust-lang/rust/pull/79484)
* [Dropped support for all cloudabi targets.](https://github.com/rust-lang/rust/pull/78439)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-49)Libraries
---------------------------

* [`proc_macro::Punct` now implements `PartialEq<char>`.](https://github.com/rust-lang/rust/pull/78636)
* [`ops::{Index, IndexMut}` are now implemented for fixed sized arrays of any length.](https://github.com/rust-lang/rust/pull/74989)
* [On Unix platforms, the `std::fs::File` type now has a “niche” of `-1`.](https://github.com/rust-lang/rust/pull/74699)
  This value cannot be a valid file descriptor, and now means `Option<File>` takes
  up the same amount of space as `File`.

[§](#stabilized-apis-45)Stabilized APIs
---------------------------------------

* [`bool::then`](https://doc.rust-lang.org/stable/std/primitive.bool.html#method.then)
* [`btree_map::Entry::or_insert_with_key`](https://doc.rust-lang.org/stable/std/collections/btree_map/enum.Entry.html#method.or_insert_with_key)
* [`f32::clamp`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.clamp)
* [`f64::clamp`](https://doc.rust-lang.org/stable/std/primitive.f64.html#method.clamp)
* [`hash_map::Entry::or_insert_with_key`](https://doc.rust-lang.org/stable/std/collections/hash_map/enum.Entry.html#method.or_insert_with_key)
* [`Ord::clamp`](https://doc.rust-lang.org/stable/std/cmp/trait.Ord.html#method.clamp)
* [`RefCell::take`](https://doc.rust-lang.org/stable/std/cell/struct.RefCell.html#method.take)
* [`slice::fill`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.fill)
* [`UnsafeCell::get_mut`](https://doc.rust-lang.org/stable/std/cell/struct.UnsafeCell.html#method.get_mut)

The following previously stable methods are now `const`.

* [`IpAddr::is_ipv4`](https://doc.rust-lang.org/stable/std/net/enum.IpAddr.html#method.is_ipv4)
* [`IpAddr::is_ipv6`](https://doc.rust-lang.org/stable/std/net/enum.IpAddr.html#method.is_ipv6)
* [`IpAddr::is_unspecified`](https://doc.rust-lang.org/stable/std/net/enum.IpAddr.html#method.is_unspecified)
* [`IpAddr::is_loopback`](https://doc.rust-lang.org/stable/std/net/enum.IpAddr.html#method.is_loopback)
* [`IpAddr::is_multicast`](https://doc.rust-lang.org/stable/std/net/enum.IpAddr.html#method.is_multicast)
* [`Ipv4Addr::octets`](https://doc.rust-lang.org/stable/std/net/struct.Ipv4Addr.html#method.octets)
* [`Ipv4Addr::is_loopback`](https://doc.rust-lang.org/stable/std/net/struct.Ipv4Addr.html#method.is_loopback)
* [`Ipv4Addr::is_private`](https://doc.rust-lang.org/stable/std/net/struct.Ipv4Addr.html#method.is_private)
* [`Ipv4Addr::is_link_local`](https://doc.rust-lang.org/stable/std/net/struct.Ipv4Addr.html#method.is_link_local)
* [`Ipv4Addr::is_multicast`](https://doc.rust-lang.org/stable/std/net/struct.Ipv4Addr.html#method.is_multicast)
* [`Ipv4Addr::is_broadcast`](https://doc.rust-lang.org/stable/std/net/struct.Ipv4Addr.html#method.is_broadcast)
* [`Ipv4Addr::is_documentation`](https://doc.rust-lang.org/stable/std/net/struct.Ipv4Addr.html#method.is_documentation)
* [`Ipv4Addr::to_ipv6_compatible`](https://doc.rust-lang.org/stable/std/net/struct.Ipv4Addr.html#method.to_ipv6_compatible)
* [`Ipv4Addr::to_ipv6_mapped`](https://doc.rust-lang.org/stable/std/net/struct.Ipv4Addr.html#method.to_ipv6_mapped)
* [`Ipv6Addr::segments`](https://doc.rust-lang.org/stable/std/net/struct.Ipv6Addr.html#method.segments)
* [`Ipv6Addr::is_unspecified`](https://doc.rust-lang.org/stable/std/net/struct.Ipv6Addr.html#method.is_unspecified)
* [`Ipv6Addr::is_loopback`](https://doc.rust-lang.org/stable/std/net/struct.Ipv6Addr.html#method.is_loopback)
* [`Ipv6Addr::is_multicast`](https://doc.rust-lang.org/stable/std/net/struct.Ipv6Addr.html#method.is_multicast)
* [`Ipv6Addr::to_ipv4`](https://doc.rust-lang.org/stable/std/net/struct.Ipv6Addr.html#method.to_ipv4)
* [`Layout::size`](https://doc.rust-lang.org/stable/std/alloc/struct.Layout.html#method.size)
* [`Layout::align`](https://doc.rust-lang.org/stable/std/alloc/struct.Layout.html#method.align)
* [`Layout::from_size_align`](https://doc.rust-lang.org/stable/std/alloc/struct.Layout.html#method.from_size_align)
* `pow` for all integer types.
* `checked_pow` for all integer types.
* `saturating_pow` for all integer types.
* `wrapping_pow` for all integer types.
* `next_power_of_two` for all unsigned integer types.
* `checked_next_power_of_two` for all unsigned integer types.

[§](#cargo-46)Cargo
-------------------

* [Added the `[build.rustc-workspace-wrapper]` option.](https://github.com/rust-lang/cargo/pull/8976)
  This option sets a wrapper to execute instead of `rustc`, for workspace members only.
* [`cargo:rerun-if-changed` will now, if provided a directory, scan the entire
  contents of that directory for changes.](https://github.com/rust-lang/cargo/pull/8973)
* [Added the `--workspace` flag to the `cargo update` command.](https://github.com/rust-lang/cargo/pull/8725)

[§](#misc-10)Misc
-----------------

* [The search results tab and the help button are focusable with keyboard in rustdoc.](https://github.com/rust-lang/rust/pull/79896)
* [Running tests will now print the total time taken to execute.](https://github.com/rust-lang/rust/pull/75752)

[§](#compatibility-notes-49)Compatibility Notes
-----------------------------------------------

* [The `compare_and_swap` method on atomics has been deprecated.](https://github.com/rust-lang/rust/pull/79261) It’s
  recommended to use the `compare_exchange` and `compare_exchange_weak` methods instead.
* [Changes in how `TokenStream`s are checked have fixed some cases where you could write
  unhygenic `macro_rules!` macros.](https://github.com/rust-lang/rust/pull/79472)
* [`#![test]` as an inner attribute is now considered unstable like other inner macro
  attributes, and reports an error by default through the `soft_unstable` lint.](https://github.com/rust-lang/rust/pull/79003)
* [Overriding a `forbid` lint at the same level that it was set is now a hard error.](https://github.com/rust-lang/rust/pull/78864)
* [You can no longer intercept `panic!` calls by supplying your own macro.](https://github.com/rust-lang/rust/pull/78343) It’s
  recommended to use the `#[panic_handler]` attribute to provide your own implementation.
* [Semi-colons after item statements (e.g. `struct Foo {};`) now produce a warning.](https://github.com/rust-lang/rust/pull/78296)

[§](#version-1490-2020-12-31)Version 1.49.0 (2020-12-31)
========================================================

[§](#language-51)Language
-------------------------

* [Unions can now implement `Drop`, and you can now have a field in a union
  with `ManuallyDrop<T>`.](https://github.com/rust-lang/rust/pull/77547)
* [You can now cast uninhabited enums to integers.](https://github.com/rust-lang/rust/pull/76199)
* [You can now bind by reference and by move in patterns.](https://github.com/rust-lang/rust/pull/76119) This
  allows you to selectively borrow individual components of a type. E.g.

  ```
  #[derive(Debug)]
  struct Person {
      name: String,
      age: u8,
  }

  let person = Person {
      name: String::from("Alice"),
      age: 20,
  };

  // `name` is moved out of person, but `age` is referenced.
  let Person { name, ref age } = person;
  println!("{} {}", name, age);
  ```

[§](#compiler-48)Compiler
-------------------------

* [Added tier 1\* support for `aarch64-unknown-linux-gnu`.](https://github.com/rust-lang/rust/pull/78228)
* [Added tier 2 support for `aarch64-apple-darwin`.](https://github.com/rust-lang/rust/pull/75991)
* [Added tier 2 support for `aarch64-pc-windows-msvc`.](https://github.com/rust-lang/rust/pull/75914)
* [Added tier 3 support for `mipsel-unknown-none`.](https://github.com/rust-lang/rust/pull/78676)
* [Raised the minimum supported LLVM version to LLVM 9.](https://github.com/rust-lang/rust/pull/78848)
* [Output from threads spawned in tests is now captured.](https://github.com/rust-lang/rust/pull/78227)
* [Change os and vendor values to “none” and “unknown” for some targets](https://github.com/rust-lang/rust/pull/78951)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-50)Libraries
---------------------------

* [`RangeInclusive` now checks for exhaustion when calling `contains` and indexing.](https://github.com/rust-lang/rust/pull/78109)
* [`ToString::to_string` now no longer shrinks the internal buffer in the default implementation.](https://github.com/rust-lang/rust/pull/77997)

[§](#stabilized-apis-46)Stabilized APIs
---------------------------------------

* [`slice::select_nth_unstable`](https://doc.rust-lang.org/nightly/std/primitive.slice.html#method.select_nth_unstable)
* [`slice::select_nth_unstable_by`](https://doc.rust-lang.org/nightly/std/primitive.slice.html#method.select_nth_unstable_by)
* [`slice::select_nth_unstable_by_key`](https://doc.rust-lang.org/nightly/std/primitive.slice.html#method.select_nth_unstable_by_key)

The following previously stable methods are now `const`.

* [`Poll::is_ready`](https://doc.rust-lang.org/stable/std/task/enum.Poll.html#method.is_ready)
* [`Poll::is_pending`](https://doc.rust-lang.org/stable/std/task/enum.Poll.html#method.is_pending)

[§](#cargo-47)Cargo
-------------------

* [Building a crate with `cargo-package` should now be independently reproducible.](https://github.com/rust-lang/cargo/pull/8864)
* [`cargo-tree` now marks proc-macro crates.](https://github.com/rust-lang/cargo/pull/8765)
* [Added `CARGO_PRIMARY_PACKAGE` build-time environment variable.](https://github.com/rust-lang/cargo/pull/8758) This
  variable will be set if the crate being built is one the user selected to build, either
  with `-p` or through defaults.
* [You can now use glob patterns when specifying packages & targets.](https://github.com/rust-lang/cargo/pull/8752)

[§](#compatibility-notes-50)Compatibility Notes
-----------------------------------------------

* [Demoted `i686-unknown-freebsd` from host tier 2 to target tier 2 support.](https://github.com/rust-lang/rust/pull/78746)
* [Macros that end with a semi-colon are now treated as statements even if they expand to nothing.](https://github.com/rust-lang/rust/pull/78376)
* [Rustc will now check for the validity of some built-in attributes on enum variants.](https://github.com/rust-lang/rust/pull/77015)
  Previously such invalid or unused attributes could be ignored.
* Leading whitespace is stripped more uniformly in documentation comments, which may change behavior. You
  read [this post about the changes](https://blog.guillaume-gomez.fr/articles/2020-11-11+New+doc+comment+handling+in+rustdoc) for more details.
* [Trait bounds are no longer inferred for associated types.](https://github.com/rust-lang/rust/issues/79904)

[§](#internal-only-3)Internal Only
----------------------------------

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc and
related tools.

* [rustc’s internal crates are now compiled using the `initial-exec` Thread
  Local Storage model.](https://github.com/rust-lang/rust/pull/78201)
* [Calculate visibilities once in resolve.](https://github.com/rust-lang/rust/pull/78077)
* [Added `system` to the `llvm-libunwind` bootstrap config option.](https://github.com/rust-lang/rust/pull/77703)
* [Added `--color` for configuring terminal color support to bootstrap.](https://github.com/rust-lang/rust/pull/79004)

[§](#version-1480-2020-11-19)Version 1.48.0 (2020-11-19)
========================================================

[§](#language-52)Language
-------------------------

* [The `unsafe` keyword is now syntactically permitted on modules.](https://github.com/rust-lang/rust/pull/75857/) This
  is still rejected *semantically*, but can now be parsed by procedural macros.

[§](#compiler-49)Compiler
-------------------------

* [Stabilised the `-C link-self-contained=<yes|no>` compiler flag.](https://github.com/rust-lang/rust/pull/76158/) This tells
  `rustc` whether to link its own C runtime and libraries or to rely on a external
  linker to find them. (Supported only on `windows-gnu`, `linux-musl`, and `wasi` platforms.)
* [You can now use `-C target-feature=+crt-static` on `linux-gnu` targets.](https://github.com/rust-lang/rust/pull/77386/)
  Note: If you’re using cargo you must explicitly pass the `--target` flag.
* [Added tier 2\* support for `aarch64-unknown-linux-musl`.](https://github.com/rust-lang/rust/pull/76420/)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-51)Libraries
---------------------------

* [`io::Write` is now implemented for `&ChildStdin` `&Sink`, `&Stdout`,
  and `&Stderr`.](https://github.com/rust-lang/rust/pull/76275/)
* [All arrays of any length now implement `TryFrom<Vec<T>>`.](https://github.com/rust-lang/rust/pull/76310/)
* [The `matches!` macro now supports having a trailing comma.](https://github.com/rust-lang/rust/pull/74880/)
* [`Vec<A>` now implements `PartialEq<[B]>` where `A: PartialEq<B>`.](https://github.com/rust-lang/rust/pull/74194/)
* [The `RefCell::{replace, replace_with, clone}` methods now all use `#[track_caller]`.](https://github.com/rust-lang/rust/pull/77055/)

[§](#stabilized-apis-47)Stabilized APIs
---------------------------------------

* [`slice::as_ptr_range`](https://doc.rust-lang.org/std/primitive.slice.html#method.as_ptr_range)
* [`slice::as_mut_ptr_range`](https://doc.rust-lang.org/std/primitive.slice.html#method.as_mut_ptr_range)
* [`VecDeque::make_contiguous`](https://doc.rust-lang.org/std/collections/struct.VecDeque.html#method.make_contiguous)
* [`future::pending`](https://doc.rust-lang.org/std/future/fn.pending.html)
* [`future::ready`](https://doc.rust-lang.org/std/future/fn.ready.html)

The following previously stable methods are now `const fn`’s:

* [`Option::is_some`](https://doc.rust-lang.org/std/option/enum.Option.html#method.is_some)
* [`Option::is_none`](https://doc.rust-lang.org/std/option/enum.Option.html#method.is_none)
* [`Option::as_ref`](https://doc.rust-lang.org/std/option/enum.Option.html#method.as_ref)
* [`Result::is_ok`](https://doc.rust-lang.org/std/result/enum.Result.html#method.is_ok)
* [`Result::is_err`](https://doc.rust-lang.org/std/result/enum.Result.html#method.is_err)
* [`Result::as_ref`](https://doc.rust-lang.org/std/result/enum.Result.html#method.as_ref)
* [`Ordering::reverse`](https://doc.rust-lang.org/std/cmp/enum.Ordering.html#method.reverse)
* [`Ordering::then`](https://doc.rust-lang.org/std/cmp/enum.Ordering.html#method.then)

[§](#cargo-48)Cargo
-------------------

[§](#rustdoc-30)Rustdoc
-----------------------

* [You can now link to items in `rustdoc` using the intra-doc link
  syntax.](https://github.com/rust-lang/rust/pull/74430/) E.g. `` /// Uses [`std::future`] `` will automatically generate
  a link to `std::future`’s documentation. See [“Linking to items by
  name”](https://doc.rust-lang.org/rustdoc/linking-to-items-by-name.html) for more information.
* [You can now specify `#[doc(alias = "<alias>")]` on items to add search aliases
  when searching through `rustdoc`’s UI.](https://github.com/rust-lang/rust/pull/75740/)

[§](#compatibility-notes-51)Compatibility Notes
-----------------------------------------------

* [Promotion of references to `'static` lifetime inside `const fn` now follows the
  same rules as inside a `fn` body.](https://github.com/rust-lang/rust/pull/75502/) In particular, `&foo()` will not be
  promoted to `'static` lifetime any more inside `const fn`s.
* [Associated type bindings on trait objects are now verified to meet the bounds
  declared on the trait when checking that they implement the trait.](https://github.com/rust-lang/rust/issues/27675/)
* [When trait bounds on associated types or opaque types are ambiguous, the
  compiler no longer makes an arbitrary choice on which bound to use.](https://github.com/rust-lang/rust/issues/54121/)
* [Fixed recursive nonterminals not being expanded in macros during
  pretty-print/reparse check.](https://github.com/rust-lang/rust/pull/77153/) This may cause errors if your macro wasn’t
  correctly handling recursive nonterminal tokens.
* [`&mut` references to non zero-sized types are no longer promoted.](https://github.com/rust-lang/rust/pull/75585/)
* [`rustc` will now warn if you use attributes like `#[link_name]` or `#[cold]`
  in places where they have no effect.](https://github.com/rust-lang/rust/pull/73461/)
* [Updated `_mm256_extract_epi8` and `_mm256_extract_epi16` signatures in
  `arch::{x86, x86_64}` to return `i32` to match the vendor signatures.](https://github.com/rust-lang/rust/pull/73166/)
* [`mem::uninitialized` will now panic if any inner types inside a struct or enum
  disallow zero-initialization.](https://github.com/rust-lang/rust/pull/71274/)
* [`#[target_feature]` will now error if used in a place where it has no effect.](https://github.com/rust-lang/rust/issues/78143)
* [Foreign exceptions are now caught by `catch_unwind` and will cause an abort.](https://github.com/rust-lang/rust/pull/70212/)
  Note: This behaviour is not guaranteed and is still considered undefined behaviour,
  see the [`catch_unwind`](https://doc.rust-lang.org/std/panic/fn.catch_unwind.html) documentation for further information.

[§](#internal-only-4)Internal Only
----------------------------------

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc and
related tools.

* [Building `rustc` from source now uses `ninja` by default over `make`.](https://github.com/rust-lang/rust/pull/74922/)
  You can continue building with `make` by setting `ninja=false` in
  your `bootstrap.toml`.
* [cg\_llvm: `fewer_names` in `uncached_llvm_type`](https://github.com/rust-lang/rust/pull/76030/)
* [Made `ensure_sufficient_stack()` non-generic](https://github.com/rust-lang/rust/pull/76680/)

[§](#version-1470-2020-10-08)Version 1.47.0 (2020-10-08)
========================================================

[§](#language-53)Language
-------------------------

* [Closures will now warn when not used.](https://github.com/rust-lang/rust/pull/74869/)

[§](#compiler-50)Compiler
-------------------------

* [Stabilized the `-C control-flow-guard` codegen option](https://github.com/rust-lang/rust/pull/73893/), which enables
  [Control Flow Guard](https://docs.microsoft.com/en-us/windows/win32/secbp/control-flow-guard) for Windows platforms, and is ignored on other
  platforms.
* [Upgraded to LLVM 11.](https://github.com/rust-lang/rust/pull/73526/)
* [Added tier 3\* support for the `thumbv4t-none-eabi` target.](https://github.com/rust-lang/rust/pull/74419/)
* [Upgrade the FreeBSD toolchain to version 11.4](https://github.com/rust-lang/rust/pull/75204/)
* [`RUST_BACKTRACE`’s output is now more compact.](https://github.com/rust-lang/rust/pull/75048/)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-52)Libraries
---------------------------

* [`CStr` now implements `Index<RangeFrom<usize>>`.](https://github.com/rust-lang/rust/pull/74021/)
* [Traits in `std`/`core` are now implemented for arrays of any length, not just
  those of length less than 33.](https://github.com/rust-lang/rust/pull/74060/)
* [`ops::RangeFull` and `ops::Range` now implement Default.](https://github.com/rust-lang/rust/pull/73197/)
* [`panic::Location` now implements `Copy`, `Clone`, `Eq`, `Hash`, `Ord`,
  `PartialEq`, and `PartialOrd`.](https://github.com/rust-lang/rust/pull/73583/)

[§](#stabilized-apis-48)Stabilized APIs
---------------------------------------

* [`Ident::new_raw`](https://doc.rust-lang.org/nightly/proc_macro/struct.Ident.html#method.new_raw)
* [`Range::is_empty`](https://doc.rust-lang.org/nightly/std/ops/struct.Range.html#method.is_empty)
* [`RangeInclusive::is_empty`](https://doc.rust-lang.org/nightly/std/ops/struct.RangeInclusive.html#method.is_empty)
* [`Result::as_deref`](https://doc.rust-lang.org/nightly/std/result/enum.Result.html#method.as_deref)
* [`Result::as_deref_mut`](https://doc.rust-lang.org/nightly/std/result/enum.Result.html#method.as_deref_mut)
* [`Vec::leak`](https://doc.rust-lang.org/nightly/std/vec/struct.Vec.html#method.leak)
* [`pointer::offset_from`](https://doc.rust-lang.org/nightly/std/primitive.pointer.html#method.offset_from)
* [`f32::TAU`](https://doc.rust-lang.org/nightly/std/f32/consts/constant.TAU.html)
* [`f64::TAU`](https://doc.rust-lang.org/nightly/std/f64/consts/constant.TAU.html)

The following previously stable APIs have now been made const.

* [The `new` method for all `NonZero` integers.](https://github.com/rust-lang/rust/pull/73858/)
* [The `checked_add`,`checked_sub`,`checked_mul`,`checked_neg`, `checked_shl`,
  `checked_shr`, `saturating_add`, `saturating_sub`, and `saturating_mul`
  methods for all integers.](https://github.com/rust-lang/rust/pull/73858/)
* [The `checked_abs`, `saturating_abs`, `saturating_neg`, and `signum` for all
  signed integers.](https://github.com/rust-lang/rust/pull/73858/)
* [The `is_ascii_alphabetic`, `is_ascii_uppercase`, `is_ascii_lowercase`,
  `is_ascii_alphanumeric`, `is_ascii_digit`, `is_ascii_hexdigit`,
  `is_ascii_punctuation`, `is_ascii_graphic`, `is_ascii_whitespace`, and
  `is_ascii_control` methods for `char` and `u8`.](https://github.com/rust-lang/rust/pull/73858/)

[§](#cargo-49)Cargo
-------------------

* [`build-dependencies` are now built with opt-level 0 by default.](https://github.com/rust-lang/cargo/pull/8500/)
  You can override this by setting the following in your `Cargo.toml`.

  ```
  [profile.release.build-override]
  opt-level = 3
  ```
* [`cargo-help` will now display man pages for commands rather just the
  `--help` text.](https://github.com/rust-lang/cargo/pull/8456/)
* [`cargo-metadata` now emits a `test` field indicating if a target has
  tests enabled.](https://github.com/rust-lang/cargo/pull/8478/)
* [`workspace.default-members` now respects `workspace.exclude`.](https://github.com/rust-lang/cargo/pull/8485/)
* [`cargo-publish` will now use an alternative registry by default if it’s the
  only registry specified in `package.publish`.](https://github.com/rust-lang/cargo/pull/8571/)

[§](#misc-11)Misc
-----------------

* [Added a help button beside Rustdoc’s searchbar that explains rustdoc’s
  type based search.](https://github.com/rust-lang/rust/pull/75366/)
* [Added the Ayu theme to rustdoc.](https://github.com/rust-lang/rust/pull/71237/)

[§](#compatibility-notes-52)Compatibility Notes
-----------------------------------------------

* [Bumped the minimum supported Emscripten version to 1.39.20.](https://github.com/rust-lang/rust/pull/75716/)
* [Fixed a regression parsing `{} && false` in tail expressions.](https://github.com/rust-lang/rust/pull/74650/)
* [Added changes to how proc-macros are expanded in `macro_rules!` that should
  help to preserve more span information.](https://github.com/rust-lang/rust/pull/73084/) These changes may cause
  compilation errors if your macro was unhygenic or didn’t correctly handle
  `Delimiter::None`.
* [Moved support for the CloudABI target to tier 3.](https://github.com/rust-lang/rust/pull/75568/)
* [`linux-gnu` targets now require minimum kernel 2.6.32 and glibc 2.11.](https://github.com/rust-lang/rust/pull/74163/)
* [Added the `rustc-docs` component.](https://github.com/rust-lang/rust/pull/75560/) This allows you to install
  and read the documentation for the compiler internal APIs. (Currently only
  available for `x86_64-unknown-linux-gnu`.)

[§](#internal-only-5)Internal Only
----------------------------------

* [Improved default settings for bootstrapping in `x.py`.](https://github.com/rust-lang/rust/pull/73964/) You can read details about this change in the [“Changes to `x.py` defaults”](https://blog.rust-lang.org/inside-rust/2020/08/30/changes-to-x-py-defaults.html) post on the Inside Rust blog.

[§](#version-1460-2020-08-27)Version 1.46.0 (2020-08-27)
========================================================

[§](#language-54)Language
-------------------------

* [`if`, `match`, and `loop` expressions can now be used in const functions.](https://github.com/rust-lang/rust/pull/72437/)
* [Additionally you are now also able to coerce and cast to slices (`&[T]`) in
  const functions.](https://github.com/rust-lang/rust/pull/73862/)
* [The `#[track_caller]` attribute can now be added to functions to use the
  function’s caller’s location information for panic messages.](https://github.com/rust-lang/rust/pull/72445/)
* [Recursively indexing into tuples no longer needs parentheses.](https://github.com/rust-lang/rust/pull/71322/) E.g.
  `x.0.0` over `(x.0).0`.
* [`mem::transmute` can now be used in statics and constants.](https://github.com/rust-lang/rust/pull/72920/) **Note**
  You currently can’t use `mem::transmute` in constant functions.

[§](#compiler-51)Compiler
-------------------------

* [You can now use the `cdylib` target on Apple iOS and tvOS platforms.](https://github.com/rust-lang/rust/pull/73516/)
* [Enabled static “Position Independent Executables” by default
  for `x86_64-unknown-linux-musl`.](https://github.com/rust-lang/rust/pull/70740/)

[§](#libraries-53)Libraries
---------------------------

* [`mem::forget` is now a `const fn`.](https://github.com/rust-lang/rust/pull/73887/)
* [`String` now implements `From<char>`.](https://github.com/rust-lang/rust/pull/73466/)
* [The `leading_ones`, and `trailing_ones` methods have been stabilised for all
  integer types.](https://github.com/rust-lang/rust/pull/73032/)
* [`vec::IntoIter<T>` now implements `AsRef<[T]>`.](https://github.com/rust-lang/rust/pull/72583/)
* [All non-zero integer types (`NonZeroU8`) now implement `TryFrom` for their
  zero-able equivalent (e.g. `TryFrom<u8>`).](https://github.com/rust-lang/rust/pull/72717/)
* [`&[T]` and `&mut [T]` now implement `PartialEq<Vec<T>>`.](https://github.com/rust-lang/rust/pull/71660/)
* [`(String, u16)` now implements `ToSocketAddrs`.](https://github.com/rust-lang/rust/pull/73007/)
* [`vec::Drain<'_, T>` now implements `AsRef<[T]>`.](https://github.com/rust-lang/rust/pull/72584/)

[§](#stabilized-apis-49)Stabilized APIs
---------------------------------------

* [`Option::zip`](https://doc.rust-lang.org/stable/std/option/enum.Option.html#method.zip)
* [`vec::Drain::as_slice`](https://doc.rust-lang.org/stable/std/vec/struct.Drain.html#method.as_slice)

[§](#cargo-50)Cargo
-------------------

Added a number of new environment variables that are now available when
compiling your crate.

* [`CARGO_BIN_NAME` and `CARGO_CRATE_NAME`](https://github.com/rust-lang/cargo/pull/8270/) Providing the name of
  the specific binary being compiled and the name of the crate.
* [`CARGO_PKG_LICENSE`](https://github.com/rust-lang/cargo/pull/8325/) The license from the manifest of the package.
* [`CARGO_PKG_LICENSE_FILE`](https://github.com/rust-lang/cargo/pull/8387/) The path to the license file.

[§](#compatibility-notes-53)Compatibility Notes
-----------------------------------------------

* [The target configuration option `abi_blacklist` has been renamed
  to `unsupported_abis`.](https://github.com/rust-lang/rust/pull/74150/) The old name will still continue to work.
* [Rustc will now warn if you cast a C-like enum that implements `Drop`.](https://github.com/rust-lang/rust/pull/72331/)
  This was previously accepted but will become a hard error in a future release.
* [Rustc will fail to compile if you have a struct with
  `#[repr(i128)]` or `#[repr(u128)]`.](https://github.com/rust-lang/rust/pull/74109/) This representation is currently only
  allowed on `enum`s.
* [Tokens passed to `macro_rules!` are now always captured.](https://github.com/rust-lang/rust/pull/73293/) This helps
  ensure that spans have the correct information, and may cause breakage if you
  were relying on receiving spans with dummy information.
* [The InnoSetup installer for Windows is no longer available.](https://github.com/rust-lang/rust/pull/72569/) This was
  a legacy installer that was replaced by a MSI installer a few years ago but
  was still being built.
* [`{f32, f64}::asinh` now returns the correct values for negative numbers.](https://github.com/rust-lang/rust/pull/72486/)
* [Rustc will no longer accept overlapping trait implementations that only
  differ in how the lifetime was bound.](https://github.com/rust-lang/rust/pull/72493/)
* [Rustc now correctly relates the lifetime of an existential associated
  type.](https://github.com/rust-lang/rust/pull/71896/) This fixes some edge cases where `rustc` would erroneously allow
  you to pass a shorter lifetime than expected.
* [Rustc now dynamically links to `libz` (also called `zlib`) on Linux.](https://github.com/rust-lang/rust/issues/74420/)
  The library will need to be installed for `rustc` to work, even though we
  expect it to be already available on most systems.
* [Tests annotated with `#[should_panic]` are broken on ARMv7 while running
  under QEMU.](https://github.com/rust-lang/rust/issues/74820/)
* [Pretty printing of some tokens in procedural macros changed.](https://github.com/rust-lang/rust/issues/75453/) The
  exact output returned by rustc’s pretty printing is an unstable
  implementation detail: we recommend any macro relying on it to switch to a
  more robust parsing system.

[§](#version-1452-2020-08-03)Version 1.45.2 (2020-08-03)
========================================================

* [Fix bindings in tuple struct patterns](https://github.com/rust-lang/rust/issues/74954)
* [Fix track\_caller integration with trait objects](https://github.com/rust-lang/rust/issues/74784)

[§](#version-1451-2020-07-30)Version 1.45.1 (2020-07-30)
========================================================

* [Fix const propagation with references.](https://github.com/rust-lang/rust/pull/73613)
* [rustfmt accepts rustfmt\_skip in cfg\_attr again.](https://github.com/rust-lang/rust/issues/73078)
* [Avoid spurious implicit region bound.](https://github.com/rust-lang/rust/pull/74509)
* [Install clippy on x.py install](https://github.com/rust-lang/rust/pull/74457)

[§](#version-1450-2020-07-16)Version 1.45.0 (2020-07-16)
========================================================

[§](#language-55)Language
-------------------------

* [Out of range float to int conversions using `as` has been defined as a saturating
  conversion.](https://github.com/rust-lang/rust/pull/71269/) This was previously undefined behaviour, but you can use the
  `{f64, f32}::to_int_unchecked` methods to continue using the current behaviour, which
  may be desirable in rare performance sensitive situations.
* [`mem::Discriminant<T>` now uses `T`’s discriminant type instead of always
  using `u64`.](https://github.com/rust-lang/rust/pull/70705/)
* [Function like procedural macros can now be used in expression, pattern, and statement
  positions.](https://github.com/rust-lang/rust/pull/68717/) This means you can now use a function-like procedural macro
  anywhere you can use a declarative (`macro_rules!`) macro.

[§](#compiler-52)Compiler
-------------------------

* [You can now override individual target features through the `target-feature`
  flag.](https://github.com/rust-lang/rust/pull/72094/) E.g. `-C target-feature=+avx2 -C target-feature=+fma` is now
  equivalent to `-C target-feature=+avx2,+fma`.
* [Added the `force-unwind-tables` flag.](https://github.com/rust-lang/rust/pull/69984/) This option allows
  rustc to always generate unwind tables regardless of panic strategy.
* [Added the `embed-bitcode` flag.](https://github.com/rust-lang/rust/pull/71716/) This codegen flag allows rustc
  to include LLVM bitcode into generated `rlib`s (this is on by default).
* [Added the `tiny` value to the `code-model` codegen flag.](https://github.com/rust-lang/rust/pull/72397/)
* [Added tier 3 support\* for the `mipsel-sony-psp` target.](https://github.com/rust-lang/rust/pull/72062/)
* [Added tier 3 support for the `thumbv7a-uwp-windows-msvc` target.](https://github.com/rust-lang/rust/pull/72133/)
* [Upgraded to LLVM 10.](https://github.com/rust-lang/rust/pull/67759/)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-54)Libraries
---------------------------

* [`net::{SocketAddr, SocketAddrV4, SocketAddrV6}` now implements `PartialOrd`
  and `Ord`.](https://github.com/rust-lang/rust/pull/72239/)
* [`proc_macro::TokenStream` now implements `Default`.](https://github.com/rust-lang/rust/pull/72234/)
* [You can now use `char` with
  `ops::{Range, RangeFrom, RangeFull, RangeInclusive, RangeTo}` to iterate over
  a range of codepoints.](https://github.com/rust-lang/rust/pull/72413/) E.g.
  you can now write the following;

  ```
  for ch in 'a'..='z' {
      print!("{}", ch);
  }
  println!();
  // Prints "abcdefghijklmnopqrstuvwxyz"
  ```
* [`OsString` now implements `FromStr`.](https://github.com/rust-lang/rust/pull/71662/)
* [The `saturating_neg` method has been added to all signed integer primitive
  types, and the `saturating_abs` method has been added for all integer
  primitive types.](https://github.com/rust-lang/rust/pull/71886/)
* [`Arc<T>`, `Rc<T>` now implement `From<Cow<'_, T>>`, and `Box` now
  implements `From<Cow>` when `T` is `[T: Copy]`, `str`, `CStr`, `OsStr`,
  or `Path`.](https://github.com/rust-lang/rust/pull/71447/)
* [`Box<[T]>` now implements `From<[T; N]>`.](https://github.com/rust-lang/rust/pull/71095/)
* [`BitOr` and `BitOrAssign` are implemented for all `NonZero`
  integer types.](https://github.com/rust-lang/rust/pull/69813/)
* [The `fetch_min`, and `fetch_max` methods have been added to all atomic
  integer types.](https://github.com/rust-lang/rust/pull/72324/)
* [The `fetch_update` method has been added to all atomic integer types.](https://github.com/rust-lang/rust/pull/71843/)

[§](#stabilized-apis-50)Stabilized APIs
---------------------------------------

* [`Arc::as_ptr`](https://doc.rust-lang.org/stable/std/sync/struct.Arc.html#method.as_ptr)
* [`BTreeMap::remove_entry`](https://doc.rust-lang.org/stable/std/collections/struct.BTreeMap.html#method.remove_entry)
* [`Rc::as_ptr`](https://doc.rust-lang.org/stable/std/rc/struct.Rc.html#method.as_ptr)
* [`rc::Weak::as_ptr`](https://doc.rust-lang.org/stable/std/rc/struct.Weak.html#method.as_ptr)
* [`rc::Weak::from_raw`](https://doc.rust-lang.org/stable/std/rc/struct.Weak.html#method.from_raw)
* [`rc::Weak::into_raw`](https://doc.rust-lang.org/stable/std/rc/struct.Weak.html#method.into_raw)
* [`str::strip_prefix`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.strip_prefix)
* [`str::strip_suffix`](https://doc.rust-lang.org/stable/std/primitive.str.html#method.strip_suffix)
* [`sync::Weak::as_ptr`](https://doc.rust-lang.org/stable/std/sync/struct.Weak.html#method.as_ptr)
* [`sync::Weak::from_raw`](https://doc.rust-lang.org/stable/std/sync/struct.Weak.html#method.from_raw)
* [`sync::Weak::into_raw`](https://doc.rust-lang.org/stable/std/sync/struct.Weak.html#method.into_raw)
* [`char::UNICODE_VERSION`](https://doc.rust-lang.org/std/primitive.char.html#associatedconstant.UNICODE_VERSION)
* [`Span::resolved_at`](https://doc.rust-lang.org/stable/proc_macro/struct.Span.html#method.resolved_at)
* [`Span::located_at`](https://doc.rust-lang.org/stable/proc_macro/struct.Span.html#method.located_at)
* [`Span::mixed_site`](https://doc.rust-lang.org/stable/proc_macro/struct.Span.html#method.mixed_site)
* [`unix::process::CommandExt::arg0`](https://doc.rust-lang.org/std/os/unix/process/trait.CommandExt.html#tymethod.arg0)

[§](#cargo-51)Cargo
-------------------

* [Cargo uses the `embed-bitcode` flag to optimize disk usage and build
  time.](https://github.com/rust-lang/cargo/pull/8066)

[§](#misc-12)Misc
-----------------

* [Rustdoc now supports strikethrough text in Markdown.](https://github.com/rust-lang/rust/pull/71928/) E.g.
  `~~outdated information~~` becomes “~~outdated information~~”.
* [Added an emoji to Rustdoc’s deprecated API message.](https://github.com/rust-lang/rust/pull/72014/)

[§](#compatibility-notes-54)Compatibility Notes
-----------------------------------------------

* [Trying to self initialize a static value (that is creating a value using
  itself) is unsound and now causes a compile error.](https://github.com/rust-lang/rust/pull/71140/)
* [`{f32, f64}::powi` now returns a slightly different value on Windows.](https://github.com/rust-lang/rust/issues/73420/)
  This is due to changes in LLVM’s intrinsics which `{f32, f64}::powi` uses.
* [Rustdoc’s CLI’s extra error exit codes have been removed.](https://github.com/rust-lang/rust/pull/71900/) These were
  previously undocumented and not intended for public use. Rustdoc still provides
  a non-zero exit code on errors.
* [Rustc’s `lto` flag is incompatible with the new `embed-bitcode=no`.](https://github.com/rust-lang/rust/issues/71848/)
  This may cause issues if LTO is enabled through `RUSTFLAGS` or `cargo rustc`
  flags while cargo is adding `embed-bitcode` itself. The recommended way to
  control LTO is with Cargo profiles, either in `Cargo.toml` or `.cargo/config`,
  or by setting `CARGO_PROFILE_<name>_LTO` in the environment.

[§](#internals-only)Internals Only
----------------------------------

* [Make clippy a git subtree instead of a git submodule](https://github.com/rust-lang/rust/pull/70655/)
* [Unify the undo log of all snapshot types](https://github.com/rust-lang/rust/pull/69464/)

[§](#version-1441-2020-06-18)Version 1.44.1 (2020-06-18)
========================================================

* [rustfmt accepts rustfmt\_skip in cfg\_attr again.](https://github.com/rust-lang/rust/issues/73078)
* [Don’t hash executable filenames on apple platforms, fixing backtraces.](https://github.com/rust-lang/cargo/pull/8329)
* [Fix crashes when finding backtrace on macOS.](https://github.com/rust-lang/rust/issues/71397)
* [Clippy applies lint levels into different files.](https://github.com/rust-lang/rust-clippy/issues/5356)

[§](#version-1440-2020-06-04)Version 1.44.0 (2020-06-04)
========================================================

[§](#language-56)Language
-------------------------

* [You can now use `async/.await` with `#[no_std]` enabled.](https://github.com/rust-lang/rust/pull/69033/)
* [Added the `unused_braces` lint.](https://github.com/rust-lang/rust/pull/70081/)

**Syntax-only changes**

* [Expansion-driven outline module parsing](https://github.com/rust-lang/rust/pull/69838/)

```
#[cfg(FALSE)]
mod foo {
    mod bar {
        mod baz; // `foo/bar/baz.rs` doesn't exist, but no error!
    }
}
```

These are still rejected semantically, so you will likely receive an error but
these changes can be seen and parsed by macros and conditional compilation.

[§](#compiler-53)Compiler
-------------------------

* [Rustc now respects the `-C codegen-units` flag in incremental mode.](https://github.com/rust-lang/rust/pull/70156/)
  Additionally when in incremental mode rustc defaults to 256 codegen units.
* [Refactored `catch_unwind` to have zero-cost, unless unwinding is enabled and
  a panic is thrown.](https://github.com/rust-lang/rust/pull/67502/)
* [Added tier 3\* support for the `aarch64-unknown-none` and
  `aarch64-unknown-none-softfloat` targets.](https://github.com/rust-lang/rust/pull/68334/)
* [Added tier 3 support for `arm64-apple-tvos` and
  `x86_64-apple-tvos` targets.](https://github.com/rust-lang/rust/pull/68191/)

[§](#libraries-55)Libraries
---------------------------

* [Special cased `vec![]` to map directly to `Vec::new()`.](https://github.com/rust-lang/rust/pull/70632/) This allows
  `vec![]` to be able to be used in `const` contexts.
* [`convert::Infallible` now implements `Hash`.](https://github.com/rust-lang/rust/pull/70281/)
* [`OsString` now implements `DerefMut` and `IndexMut` returning
  a `&mut OsStr`.](https://github.com/rust-lang/rust/pull/70048/)
* [Unicode 13 is now supported.](https://github.com/rust-lang/rust/pull/69929/)
* [`String` now implements `From<&mut str>`.](https://github.com/rust-lang/rust/pull/69661/)
* [`IoSlice` now implements `Copy`.](https://github.com/rust-lang/rust/pull/69403/)
* [`Vec<T>` now implements `From<[T; N]>`.](https://github.com/rust-lang/rust/pull/68692/) Where `N` is at most 32.
* [`proc_macro::LexError` now implements `fmt::Display` and `Error`.](https://github.com/rust-lang/rust/pull/68899/)
* [`from_le_bytes`, `to_le_bytes`, `from_be_bytes`, `to_be_bytes`,
  `from_ne_bytes`, and `to_ne_bytes` methods are now `const` for all
  integer types.](https://github.com/rust-lang/rust/pull/69373/)

[§](#stabilized-apis-51)Stabilized APIs
---------------------------------------

* [`PathBuf::with_capacity`](https://doc.rust-lang.org/std/path/struct.PathBuf.html#method.with_capacity)
* [`PathBuf::capacity`](https://doc.rust-lang.org/std/path/struct.PathBuf.html#method.capacity)
* [`PathBuf::clear`](https://doc.rust-lang.org/std/path/struct.PathBuf.html#method.clear)
* [`PathBuf::reserve`](https://doc.rust-lang.org/std/path/struct.PathBuf.html#method.reserve)
* [`PathBuf::reserve_exact`](https://doc.rust-lang.org/std/path/struct.PathBuf.html#method.reserve_exact)
* [`PathBuf::shrink_to_fit`](https://doc.rust-lang.org/std/path/struct.PathBuf.html#method.shrink_to_fit)
* [`f32::to_int_unchecked`](https://doc.rust-lang.org/std/primitive.f32.html#method.to_int_unchecked)
* [`f64::to_int_unchecked`](https://doc.rust-lang.org/std/primitive.f64.html#method.to_int_unchecked)
* [`Layout::align_to`](https://doc.rust-lang.org/std/alloc/struct.Layout.html#method.align_to)
* [`Layout::pad_to_align`](https://doc.rust-lang.org/std/alloc/struct.Layout.html#method.pad_to_align)
* [`Layout::array`](https://doc.rust-lang.org/std/alloc/struct.Layout.html#method.array)
* [`Layout::extend`](https://doc.rust-lang.org/std/alloc/struct.Layout.html#method.extend)

[§](#cargo-52)Cargo
-------------------

* [Added the `cargo tree` command which will print a tree graph of
  your dependencies.](https://github.com/rust-lang/cargo/pull/8062/) E.g.

  ```
    mdbook v0.3.2 (/Users/src/rust/mdbook)
  ├── ammonia v3.0.0
  │   ├── html5ever v0.24.0
  │   │   ├── log v0.4.8
  │   │   │   └── cfg-if v0.1.9
  │   │   ├── mac v0.1.1
  │   │   └── markup5ever v0.9.0
  │   │       ├── log v0.4.8 (*)
  │   │       ├── phf v0.7.24
  │   │       │   └── phf_shared v0.7.24
  │   │       │       ├── siphasher v0.2.3
  │   │       │       └── unicase v1.4.2
  │   │       │           [build-dependencies]
  │   │       │           └── version_check v0.1.5
  ...
  ```

  You can also display dependencies on multiple versions of the same crate with
  `cargo tree -d` (short for `cargo tree --duplicates`).

[§](#misc-13)Misc
-----------------

* [Rustdoc now allows you to specify `--crate-version` to have rustdoc include
  the version in the sidebar.](https://github.com/rust-lang/rust/pull/69494/)

[§](#compatibility-notes-55)Compatibility Notes
-----------------------------------------------

* [Rustc now correctly generates static libraries on Windows GNU targets with
  the `.a` extension, rather than the previous `.lib`.](https://github.com/rust-lang/rust/pull/70937/)
* [Removed the `-C no_integrated_as` flag from rustc.](https://github.com/rust-lang/rust/pull/70345/)
* [The `file_name` property in JSON output of macro errors now points the actual
  source file rather than the previous format of `<NAME macros>`.](https://github.com/rust-lang/rust/pull/70969/)
  **Note:** this may not point to a file that actually exists on the user’s system.
* [The minimum required external LLVM version has been bumped to LLVM 8.](https://github.com/rust-lang/rust/pull/71147/)
* [`mem::{zeroed, uninitialised}` will now panic when used with types that do
  not allow zero initialization such as `NonZeroU8`.](https://github.com/rust-lang/rust/pull/66059/) This was
  previously a warning.
* [In 1.45.0 (the next release) converting a `f64` to `u32` using the `as`
  operator has been defined as a saturating operation.](https://github.com/rust-lang/rust/pull/71269/) This was previously
  undefined behaviour, but you can use the `{f64, f32}::to_int_unchecked` methods to
  continue using the current behaviour, which may be desirable in rare performance
  sensitive situations.

[§](#internal-only-6)Internal Only
----------------------------------

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc and
related tools.

* [dep\_graph Avoid allocating a set on when the number reads are small.](https://github.com/rust-lang/rust/pull/69778/)
* [Replace big JS dict with JSON parsing.](https://github.com/rust-lang/rust/pull/71250/)

[§](#version-1431-2020-05-07)Version 1.43.1 (2020-05-07)
========================================================

* [Updated openssl-src to 1.1.1g for CVE-2020-1967.](https://github.com/rust-lang/rust/pull/71430)
* [Fixed the stabilization of AVX-512 features.](https://github.com/rust-lang/rust/issues/71473)
* [Fixed `cargo package --list` not working with unpublished dependencies.](https://github.com/rust-lang/cargo/issues/8151)

[§](#version-1430-2020-04-23)Version 1.43.0 (2020-04-23)
========================================================

[§](#language-57)Language
-------------------------

* [Fixed using binary operations with `&{number}` (e.g. `&1.0`) not having
  the type inferred correctly.](https://github.com/rust-lang/rust/pull/68129/)
* [Attributes such as `#[cfg()]` can now be used on `if` expressions.](https://github.com/rust-lang/rust/pull/69201/)

**Syntax only changes**

* [Allow `type Foo: Ord` syntactically.](https://github.com/rust-lang/rust/pull/69361/)
* [Fuse associated and extern items up to defaultness.](https://github.com/rust-lang/rust/pull/69194/)
* [Syntactically allow `self` in all `fn` contexts.](https://github.com/rust-lang/rust/pull/68764/)
* [Merge `fn` syntax + cleanup item parsing.](https://github.com/rust-lang/rust/pull/68728/)
* [`item` macro fragments can be interpolated into `trait`s, `impl`s, and `extern` blocks.](https://github.com/rust-lang/rust/pull/69366/)
  For example, you may now write:

  ```
  macro_rules! mac_trait {
      ($i:item) => {
          trait T { $i }
      }
  }
  mac_trait! {
      fn foo() {}
  }
  ```

These are still rejected *semantically*, so you will likely receive an error but
these changes can be seen and parsed by macros and
conditional compilation.

[§](#compiler-54)Compiler
-------------------------

* [You can now pass multiple lint flags to rustc to override the previous
  flags.](https://github.com/rust-lang/rust/pull/67885/) For example; `rustc -D unused -A unused-variables` denies
  everything in the `unused` lint group except `unused-variables` which
  is explicitly allowed. However, passing `rustc -A unused-variables -D unused` denies
  everything in the `unused` lint group **including** `unused-variables` since
  the allow flag is specified before the deny flag (and therefore overridden).
* [rustc will now prefer your system MinGW libraries over its bundled libraries
  if they are available on `windows-gnu`.](https://github.com/rust-lang/rust/pull/67429/)
* [rustc now buffers errors/warnings printed in JSON.](https://github.com/rust-lang/rust/pull/69227/)

[§](#libraries-56)Libraries
---------------------------

* [`Arc<[T; N]>`, `Box<[T; N]>`, and `Rc<[T; N]>`, now implement
  `TryFrom<Arc<[T]>>`,`TryFrom<Box<[T]>>`, and `TryFrom<Rc<[T]>>`
  respectively.](https://github.com/rust-lang/rust/pull/69538/) **Note** These conversions are only available when `N`
  is `0..=32`.
* [You can now use associated constants on floats and integers directly, rather
  than having to import the module.](https://github.com/rust-lang/rust/pull/68952/) e.g. You can now write `u32::MAX` or
  `f32::NAN` with no imports.
* [`u8::is_ascii` is now `const`.](https://github.com/rust-lang/rust/pull/68984/)
* [`String` now implements `AsMut<str>`.](https://github.com/rust-lang/rust/pull/68742/)
* [Added the `primitive` module to `std` and `core`.](https://github.com/rust-lang/rust/pull/67637/) This module
  reexports Rust’s primitive types. This is mainly useful in macros
  where you want avoid these types being shadowed.
* [Relaxed some of the trait bounds on `HashMap` and `HashSet`.](https://github.com/rust-lang/rust/pull/67642/)
* [`string::FromUtf8Error` now implements `Clone + Eq`.](https://github.com/rust-lang/rust/pull/68738/)

[§](#stabilized-apis-52)Stabilized APIs
---------------------------------------

* [`Once::is_completed`](https://doc.rust-lang.org/std/sync/struct.Once.html#method.is_completed)
* [`f32::LOG10_2`](https://doc.rust-lang.org/std/f32/consts/constant.LOG10_2.html)
* [`f32::LOG2_10`](https://doc.rust-lang.org/std/f32/consts/constant.LOG2_10.html)
* [`f64::LOG10_2`](https://doc.rust-lang.org/std/f64/consts/constant.LOG10_2.html)
* [`f64::LOG2_10`](https://doc.rust-lang.org/std/f64/consts/constant.LOG2_10.html)
* [`iter::once_with`](https://doc.rust-lang.org/std/iter/fn.once_with.html)

[§](#cargo-53)Cargo
-------------------

* [You can now set config `[profile]`s in your `.cargo/config`, or through
  your environment.](https://github.com/rust-lang/cargo/pull/7823)
* [Cargo will now set `CARGO_BIN_EXE_<name>` pointing to a binary’s
  executable path when running integration tests or benchmarks.](https://github.com/rust-lang/cargo/pull/7697)
  `<name>` is the name of your binary as-is e.g. If you wanted the executable
  path for a binary named `my-program`you would use `env!("CARGO_BIN_EXE_my-program")`.

[§](#misc-14)Misc
-----------------

* [Certain checks in the `const_err` lint were deemed unrelated to const
  evaluation](https://github.com/rust-lang/rust/pull/69185/), and have been moved to the `unconditional_panic` and
  `arithmetic_overflow` lints.

[§](#compatibility-notes-56)Compatibility Notes
-----------------------------------------------

* [Having trailing syntax in the `assert!` macro is now a hard error.](https://github.com/rust-lang/rust/pull/69548/) This
  has been a warning since 1.36.0.
* [Fixed `Self` not having the correctly inferred type.](https://github.com/rust-lang/rust/pull/69340) This incorrectly
  led to some instances being accepted, and now correctly emits a hard error.

[§](#internal-only-7)Internal Only
----------------------------------

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of `rustc` and
related tools.

* [All components are now built with `opt-level=3` instead of `2`.](https://github.com/rust-lang/rust/pull/67878/)
* [Improved how rustc generates drop code.](https://github.com/rust-lang/rust/pull/67332/)
* [Improved performance from `#[inline]`-ing certain hot functions.](https://github.com/rust-lang/rust/pull/69256/)
* [traits: preallocate 2 Vecs of known initial size](https://github.com/rust-lang/rust/pull/69022/)
* [Avoid exponential behaviour when relating types](https://github.com/rust-lang/rust/pull/68772/)
* [Skip `Drop` terminators for enum variants without drop glue](https://github.com/rust-lang/rust/pull/68943/)
* [Improve performance of coherence checks](https://github.com/rust-lang/rust/pull/68966/)
* [Deduplicate types in the generator witness](https://github.com/rust-lang/rust/pull/68672/)
* [Invert control in struct\_lint\_level.](https://github.com/rust-lang/rust/pull/68725/)

[§](#version-1420-2020-03-12)Version 1.42.0 (2020-03-12)
========================================================

[§](#language-58)Language
-------------------------

* [You can now use the slice pattern syntax with subslices.](https://github.com/rust-lang/rust/pull/67712/) e.g.

  ```
  fn foo(words: &[&str]) {
      match words {
          ["Hello", "World", "!", ..] => println!("Hello World!"),
          ["Foo", "Bar", ..] => println!("Baz"),
          rest => println!("{:?}", rest),
      }
  }
  ```
* [You can now use `#[repr(transparent)]` on univariant `enum`s.](https://github.com/rust-lang/rust/pull/68122/) Meaning
  that you can create an enum that has the exact layout and ABI of the type
  it contains.
* [You can now use outer attribute procedural macros on inline modules.](https://github.com/rust-lang/rust/pull/64273/)
* [There are some *syntax-only* changes:](https://github.com/rust-lang/rust/pull/67131/)

  + `default` is syntactically allowed before items in `trait` definitions.
  + Items in `impl`s (i.e. `const`s, `type`s, and `fn`s) may syntactically
    leave out their bodies in favor of `;`.
  + Bounds on associated types in `impl`s are now syntactically allowed
    (e.g. `type Foo: Ord;`).
  + `...` (the C-variadic type) may occur syntactically directly as the type of
    any function parameter.

  These are still rejected *semantically*, so you will likely receive an error
  but these changes can be seen and parsed by procedural macros and
  conditional compilation.

[§](#compiler-55)Compiler
-------------------------

* [Added tier 2\* support for `armv7a-none-eabi`.](https://github.com/rust-lang/rust/pull/68253/)
* [Added tier 2 support for `riscv64gc-unknown-linux-gnu`.](https://github.com/rust-lang/rust/pull/68339/)
* [`Option::{expect,unwrap}` and
  `Result::{expect, expect_err, unwrap, unwrap_err}` now produce panic messages
  pointing to the location where they were called, rather than
  `core`’s internals.](https://github.com/rust-lang/rust/pull/67887/)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-57)Libraries
---------------------------

* [`iter::Empty<T>` now implements `Send` and `Sync` for any `T`.](https://github.com/rust-lang/rust/pull/68348/)
* [`Pin::{map_unchecked, map_unchecked_mut}` no longer require the return type
  to implement `Sized`.](https://github.com/rust-lang/rust/pull/67935/)
* [`io::Cursor` now derives `PartialEq` and `Eq`.](https://github.com/rust-lang/rust/pull/67233/)
* [`Layout::new` is now `const`.](https://github.com/rust-lang/rust/pull/66254/)
* [Added Standard Library support for `riscv64gc-unknown-linux-gnu`.](https://github.com/rust-lang/rust/pull/66899/)

[§](#stabilized-apis-53)Stabilized APIs
---------------------------------------

* [`CondVar::wait_while`](https://doc.rust-lang.org/stable/std/sync/struct.Condvar.html#method.wait_while)
* [`CondVar::wait_timeout_while`](https://doc.rust-lang.org/stable/std/sync/struct.Condvar.html#method.wait_timeout_while)
* [`DebugMap::key`](https://doc.rust-lang.org/stable/std/fmt/struct.DebugMap.html#method.key)
* [`DebugMap::value`](https://doc.rust-lang.org/stable/std/fmt/struct.DebugMap.html#method.value)
* [`ManuallyDrop::take`](https://doc.rust-lang.org/stable/std/mem/struct.ManuallyDrop.html#method.take)
* [`matches!`](https://doc.rust-lang.org/stable/std/macro.matches.html)
* [`ptr::slice_from_raw_parts_mut`](https://doc.rust-lang.org/stable/std/ptr/fn.slice_from_raw_parts_mut.html)
* [`ptr::slice_from_raw_parts`](https://doc.rust-lang.org/stable/std/ptr/fn.slice_from_raw_parts.html)

[§](#cargo-54)Cargo
-------------------

* [You no longer need to include `extern crate proc_macro;` to be able to
  `use proc_macro;` in the `2018` edition.](https://github.com/rust-lang/cargo/pull/7700)

[§](#compatibility-notes-57)Compatibility Notes
-----------------------------------------------

* [`Error::description` has been deprecated, and its use will now produce a
  warning.](https://github.com/rust-lang/rust/pull/66919/) It’s recommended to use `Display`/`to_string` instead.

[§](#version-1411-2020-02-27)Version 1.41.1 (2020-02-27)
========================================================

* [Always check types of static items](https://github.com/rust-lang/rust/pull/69145)
* [Always check lifetime bounds of `Copy` impls](https://github.com/rust-lang/rust/pull/69145)
* [Fix miscompilation in callers of `Layout::repeat`](https://github.com/rust-lang/rust/issues/69225)
* [Rust 1.41.0 was announced as the last Rust release with tier 1 or tier 2 support for 32-bit Apple targets](https://blog.rust-lang.org/2020/01/03/reducing-support-for-32-bit-apple-targets.html).
  That announcement did not expect a patch release. 1.41.1 also includes release binaries for these targets.

[§](#version-1410-2020-01-30)Version 1.41.0 (2020-01-30)
========================================================

[§](#language-59)Language
-------------------------

* [You can now pass type parameters to foreign items when implementing
  traits.](https://github.com/rust-lang/rust/pull/65879/) E.g. You can now write `impl<T> From<Foo> for Vec<T> {}`.
* [You can now arbitrarily nest receiver types in the `self` position.](https://github.com/rust-lang/rust/pull/64325/) E.g. you can
  now write `fn foo(self: Box<Box<Self>>) {}`. Previously only `Self`, `&Self`,
  `&mut Self`, `Arc<Self>`, `Rc<Self>`, and `Box<Self>` were allowed.
* [You can now use any valid identifier in a `format_args` macro.](https://github.com/rust-lang/rust/pull/66847/)
  Previously identifiers starting with an underscore were not allowed.
* [Visibility modifiers (e.g. `pub`) are now syntactically allowed on trait items and
  enum variants.](https://github.com/rust-lang/rust/pull/66183/) These are still rejected semantically, but
  can be seen and parsed by procedural macros and conditional compilation.
* [You can now define a Rust `extern "C"` function with `Box<T>` and use `T*` as the corresponding
  type on the C side.](https://github.com/rust-lang/rust/pull/62514/) Please see [the documentation](https://doc.rust-lang.org/std/boxed/index.html#memory-layout) for more information,
  including the important caveat about preferring to avoid `Box<T>` in Rust signatures for functions defined in C.

[§](#compiler-56)Compiler
-------------------------

* [Rustc will now warn if you have unused loop `'label`s.](https://github.com/rust-lang/rust/pull/66325/)
* [Removed support for the `i686-unknown-dragonfly` target.](https://github.com/rust-lang/rust/pull/67255/)
* [Added tier 3 support\* for the `riscv64gc-unknown-linux-gnu` target.](https://github.com/rust-lang/rust/pull/66661/)
* [You can now pass an arguments file passing the `@path` syntax
  to rustc.](https://github.com/rust-lang/rust/pull/66172/) Note that the format differs somewhat from what is
  found in other tooling; please see [the documentation](https://doc.rust-lang.org/nightly/rustc/command-line-arguments.html#path-load-command-line-flags-from-a-path) for
  more information.
* [You can now provide `--extern` flag without a path, indicating that it is
  available from the search path or specified with an `-L` flag.](https://github.com/rust-lang/rust/pull/64882/)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-58)Libraries
---------------------------

* [The `core::panic` module is now stable.](https://github.com/rust-lang/rust/pull/66771/) It was already stable
  through `std`.
* [`NonZero*` numerics now implement `From<NonZero*>` if it’s a smaller integer
  width.](https://github.com/rust-lang/rust/pull/66277/) E.g. `NonZeroU16` now implements `From<NonZeroU8>`.
* [`MaybeUninit<T>` now implements `fmt::Debug`.](https://github.com/rust-lang/rust/pull/65013/)

[§](#stabilized-apis-54)Stabilized APIs
---------------------------------------

* [`Result::map_or`](https://doc.rust-lang.org/std/result/enum.Result.html#method.map_or)
* [`Result::map_or_else`](https://doc.rust-lang.org/std/result/enum.Result.html#method.map_or_else)
* [`std::rc::Weak::weak_count`](https://doc.rust-lang.org/std/rc/struct.Weak.html#method.weak_count)
* [`std::rc::Weak::strong_count`](https://doc.rust-lang.org/std/rc/struct.Weak.html#method.strong_count)
* [`std::sync::Weak::weak_count`](https://doc.rust-lang.org/std/sync/struct.Weak.html#method.weak_count)
* [`std::sync::Weak::strong_count`](https://doc.rust-lang.org/std/sync/struct.Weak.html#method.strong_count)

[§](#cargo-55)Cargo
-------------------

* [Cargo will now document all the private items for binary crates
  by default.](https://github.com/rust-lang/cargo/pull/7593/)
* [`cargo-install` will now reinstall the package if it detects that it is out
  of date.](https://github.com/rust-lang/cargo/pull/7560/)
* [Cargo.lock now uses a more git friendly format that should help to reduce
  merge conflicts.](https://github.com/rust-lang/cargo/pull/7579/)
* [You can now override specific dependencies’s build settings](https://github.com/rust-lang/cargo/pull/7591/) E.g.
  `[profile.dev.package.image] opt-level = 2` sets the `image` crate’s
  optimisation level to `2` for debug builds. You can also use
  `[profile.<profile>.build-override]` to override build scripts and
  their dependencies.

[§](#misc-15)Misc
-----------------

* [You can now specify `edition` in documentation code blocks to compile the block
  for that edition.](https://github.com/rust-lang/rust/pull/66238/) E.g. `edition2018` tells rustdoc that the code sample
  should be compiled the 2018 edition of Rust.
* [You can now provide custom themes to rustdoc with `--theme`, and check the
  current theme with `--check-theme`.](https://github.com/rust-lang/rust/pull/54733/)
* [You can use `#[cfg(doc)]` to compile an item when building documentation.](https://github.com/rust-lang/rust/pull/61351/)

[§](#compatibility-notes-58)Compatibility Notes
-----------------------------------------------

* [As previously announced 1.41 will be the last tier 1 release for 32-bit
  Apple targets.](https://blog.rust-lang.org/2020/01/03/reducing-support-for-32-bit-apple-targets.html) This means that the source code is still
  available to build, but the targets are no longer being tested and release
  binaries for those platforms will no longer be distributed by the Rust project.
  Please refer to the linked blog post for more information.

[§](#version-1400-2019-12-19)Version 1.40.0 (2019-12-19)
========================================================

[§](#language-60)Language
-------------------------

* [You can now use tuple `struct`s and tuple `enum` variant’s constructors in
  `const` contexts.](https://github.com/rust-lang/rust/pull/65188/) e.g.

  ```
  pub struct Point(i32, i32);

  const ORIGIN: Point = {
      let constructor = Point;

      constructor(0, 0)
  };
  ```
* [You can now mark `struct`s, `enum`s, and `enum` variants with the `#[non_exhaustive]` attribute to
  indicate that there may be variants or fields added in the future.](https://github.com/rust-lang/rust/pull/64639/)
  For example this requires adding a wild-card branch (`_ => {}`) to any match
  statements on a non-exhaustive `enum`. [(RFC 2008)](https://rust-lang.github.io/rfcs/2008-non-exhaustive.html)
* [You can now use function-like procedural macros in `extern` blocks and in
  type positions.](https://github.com/rust-lang/rust/pull/63931/) e.g. `type Generated = macro!();`
* [Function-like and attribute procedural macros can now emit
  `macro_rules!` items, so you can now have your macros generate macros.](https://github.com/rust-lang/rust/pull/64035/)
* [The `meta` pattern matcher in `macro_rules!` now correctly matches the modern
  attribute syntax.](https://github.com/rust-lang/rust/pull/63674/) For example `(#[$m:meta])` now matches `#[attr]`,
  `#[attr{tokens}]`, `#[attr[tokens]]`, and `#[attr(tokens)]`.

[§](#compiler-57)Compiler
-------------------------

* [Added tier 3 support\* for the
  `thumbv7neon-unknown-linux-musleabihf` target.](https://github.com/rust-lang/rust/pull/66103/)
* [Added tier 3 support for the
  `aarch64-unknown-none-softfloat` target.](https://github.com/rust-lang/rust/pull/64589/)
* [Added tier 3 support for the `mips64-unknown-linux-muslabi64`, and
  `mips64el-unknown-linux-muslabi64` targets.](https://github.com/rust-lang/rust/pull/65843/)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-59)Libraries
---------------------------

* [The `is_power_of_two` method on unsigned numeric types is now a `const` function.](https://github.com/rust-lang/rust/pull/65092/)

[§](#stabilized-apis-55)Stabilized APIs
---------------------------------------

* [`BTreeMap::get_key_value`](https://doc.rust-lang.org/std/collections/struct.BTreeMap.html#method.get_key_value)
* [`HashMap::get_key_value`](https://doc.rust-lang.org/std/collections/struct.HashMap.html#method.get_key_value)
* [`Option::as_deref_mut`](https://doc.rust-lang.org/std/option/enum.Option.html#method.as_deref_mut)
* [`Option::as_deref`](https://doc.rust-lang.org/std/option/enum.Option.html#method.as_deref)
* [`Option::flatten`](https://doc.rust-lang.org/std/option/enum.Option.html#method.flatten)
* [`UdpSocket::peer_addr`](https://doc.rust-lang.org/std/net/struct.UdpSocket.html#method.peer_addr)
* [`f32::to_be_bytes`](https://doc.rust-lang.org/std/primitive.f32.html#method.to_be_bytes)
* [`f32::to_le_bytes`](https://doc.rust-lang.org/std/primitive.f32.html#method.to_le_bytes)
* [`f32::to_ne_bytes`](https://doc.rust-lang.org/std/primitive.f32.html#method.to_ne_bytes)
* [`f64::to_be_bytes`](https://doc.rust-lang.org/std/primitive.f64.html#method.to_be_bytes)
* [`f64::to_le_bytes`](https://doc.rust-lang.org/std/primitive.f64.html#method.to_le_bytes)
* [`f64::to_ne_bytes`](https://doc.rust-lang.org/std/primitive.f64.html#method.to_ne_bytes)
* [`f32::from_be_bytes`](https://doc.rust-lang.org/std/primitive.f32.html#method.from_be_bytes)
* [`f32::from_le_bytes`](https://doc.rust-lang.org/std/primitive.f32.html#method.from_le_bytes)
* [`f32::from_ne_bytes`](https://doc.rust-lang.org/std/primitive.f32.html#method.from_ne_bytes)
* [`f64::from_be_bytes`](https://doc.rust-lang.org/std/primitive.f64.html#method.from_be_bytes)
* [`f64::from_le_bytes`](https://doc.rust-lang.org/std/primitive.f64.html#method.from_le_bytes)
* [`f64::from_ne_bytes`](https://doc.rust-lang.org/std/primitive.f64.html#method.from_ne_bytes)
* [`mem::take`](https://doc.rust-lang.org/std/mem/fn.take.html)
* [`slice::repeat`](https://doc.rust-lang.org/std/primitive.slice.html#method.repeat)
* [`todo!`](https://doc.rust-lang.org/std/macro.todo.html)

[§](#cargo-56)Cargo
-------------------

* [Cargo will now always display warnings, rather than only on
  fresh builds.](https://github.com/rust-lang/cargo/pull/7450/)
* [Feature flags (except `--all-features`) passed to a virtual workspace will
  now produce an error.](https://github.com/rust-lang/cargo/pull/7507/) Previously these flags were ignored.
* [You can now publish `dev-dependencies` without including
  a `version`.](https://github.com/rust-lang/cargo/pull/7333/)

[§](#misc-16)Misc
-----------------

* [You can now specify the `#[cfg(doctest)]` attribute to include an item only
  when running documentation tests with `rustdoc`.](https://github.com/rust-lang/rust/pull/63803/)

[§](#compatibility-notes-59)Compatibility Notes
-----------------------------------------------

* [As previously announced, any previous NLL warnings in the 2015 edition are
  now hard errors.](https://github.com/rust-lang/rust/pull/64221/)
* [The `include!` macro will now warn if it failed to include the
  entire file.](https://github.com/rust-lang/rust/pull/64284/) The `include!` macro unintentionally only includes the
  first *expression* in a file, and this can be unintuitive. This will become
  either a hard error in a future release, or the behavior may be fixed to include all expressions as expected.
* [Using `#[inline]` on function prototypes and consts now emits a warning under
  `unused_attribute` lint.](https://github.com/rust-lang/rust/pull/65294/) Using `#[inline]` anywhere else inside traits
  or `extern` blocks now correctly emits a hard error.

[§](#version-1390-2019-11-07)Version 1.39.0 (2019-11-07)
========================================================

[§](#language-61)Language
-------------------------

* [You can now create `async` functions and blocks with `async fn`, `async move {}`, and
  `async {}` respectively, and you can now call `.await` on async expressions.](https://github.com/rust-lang/rust/pull/63209/)
* [You can now use certain attributes on function, closure, and function pointer
  parameters.](https://github.com/rust-lang/rust/pull/64010/) These attributes include `cfg`, `cfg_attr`, `allow`, `warn`,
  `deny`, `forbid` as well as inert helper attributes used by procedural macro
  attributes applied to items. e.g.

  ```
  fn len(
      #[cfg(windows)] slice: &[u16],
      #[cfg(not(windows))] slice: &[u8],
  ) -> usize {
      slice.len()
  }
  ```
* [You can now take shared references to bind-by-move patterns in the `if` guards
  of `match` arms.](https://github.com/rust-lang/rust/pull/63118/) e.g.

  ```
  fn main() {
      let array: Box<[u8; 4]> = Box::new([1, 2, 3, 4]);

      match array {
          nums
  //      ---- `nums` is bound by move.
              if nums.iter().sum::<u8>() == 10
  //                 ^------ `.iter()` implicitly takes a reference to `nums`.
          => {
              drop(nums);
  //          ----------- Legal as `nums` was bound by move and so we have ownership.
          }
          _ => unreachable!(),
      }
  }
  ```

[§](#compiler-58)Compiler
-------------------------

* [Added tier 3\* support for the `i686-unknown-uefi` target.](https://github.com/rust-lang/rust/pull/64334/)
* [Added tier 3 support for the `sparc64-unknown-openbsd` target.](https://github.com/rust-lang/rust/pull/63595/)
* [rustc will now trim code snippets in diagnostics to fit in your terminal.](https://github.com/rust-lang/rust/pull/63402/)
  **Note** Cargo currently doesn’t use this feature. Refer to
  [cargo#7315](https://github.com/rust-lang/cargo/pull/7315/) to track this feature’s progress.
* [You can now pass `--show-output` argument to test binaries to print the
  output of successful tests.](https://github.com/rust-lang/rust/pull/62600/)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-60)Libraries
---------------------------

* [`Vec::new` and `String::new` are now `const` functions.](https://github.com/rust-lang/rust/pull/64028/)
* [`LinkedList::new` is now a `const` function.](https://github.com/rust-lang/rust/pull/63684/)
* [`str::len`, `[T]::len` and `str::as_bytes` are now `const` functions.](https://github.com/rust-lang/rust/pull/63770/)
* [The `abs`, `wrapping_abs`, and `overflowing_abs` numeric functions are
  now `const`.](https://github.com/rust-lang/rust/pull/63786/)

[§](#stabilized-apis-56)Stabilized APIs
---------------------------------------

* [`Pin::into_inner`](https://doc.rust-lang.org/std/pin/struct.Pin.html#method.into_inner)
* [`Instant::checked_duration_since`](https://doc.rust-lang.org/std/time/struct.Instant.html#method.checked_duration_since)
* [`Instant::saturating_duration_since`](https://doc.rust-lang.org/std/time/struct.Instant.html#method.saturating_duration_since)

[§](#cargo-57)Cargo
-------------------

* [You can now publish git dependencies if supplied with a `version`.](https://github.com/rust-lang/cargo/pull/7237/)
* [The `--all` flag has been renamed to `--workspace`.](https://github.com/rust-lang/cargo/pull/7241/) Using
  `--all` is now deprecated.

[§](#misc-17)Misc
-----------------

* [You can now pass `-Clinker` to rustdoc to control the linker used
  for compiling doctests.](https://github.com/rust-lang/rust/pull/63834/)

[§](#compatibility-notes-60)Compatibility Notes
-----------------------------------------------

* [Code that was previously accepted by the old borrow checker, but rejected by
  the NLL borrow checker is now a hard error in Rust 2018.](https://github.com/rust-lang/rust/pull/63565/) This was
  previously a warning, and will also become a hard error in the Rust 2015
  edition in the 1.40.0 release.
* [`rustdoc` now requires `rustc` to be installed and in the same directory to
  run tests.](https://github.com/rust-lang/rust/pull/63827/) This should improve performance when running a large
  amount of doctests.
* [The `try!` macro will now issue a deprecation warning.](https://github.com/rust-lang/rust/pull/62672/) It is
  recommended to use the `?` operator instead.
* [`asinh(-0.0)` now correctly returns `-0.0`.](https://github.com/rust-lang/rust/pull/63698/) Previously this
  returned `0.0`.

[§](#version-1380-2019-09-26)Version 1.38.0 (2019-09-26)
========================================================

[§](#language-62)Language
-------------------------

* [The `#[global_allocator]` attribute can now be used in submodules.](https://github.com/rust-lang/rust/pull/62735/)
* [The `#[deprecated]` attribute can now be used on macros.](https://github.com/rust-lang/rust/pull/62042/)

[§](#compiler-59)Compiler
-------------------------

* [Added pipelined compilation support to `rustc`.](https://github.com/rust-lang/rust/pull/62766/) This will
  improve compilation times in some cases. For further information please refer
  to the [*“Evaluating pipelined rustc compilation”*](https://internals.rust-lang.org/t/evaluating-pipelined-rustc-compilation/10199) thread.
* [Added tier 3\* support for the `aarch64-uwp-windows-msvc`, `i686-uwp-windows-gnu`,
  `i686-uwp-windows-msvc`, `x86_64-uwp-windows-gnu`, and
  `x86_64-uwp-windows-msvc` targets.](https://github.com/rust-lang/rust/pull/60260/)
* [Added tier 3 support for the `armv7-unknown-linux-gnueabi` and
  `armv7-unknown-linux-musleabi` targets.](https://github.com/rust-lang/rust/pull/63107/)
* [Added tier 3 support for the `hexagon-unknown-linux-musl` target.](https://github.com/rust-lang/rust/pull/62814/)
* [Added tier 3 support for the `riscv32i-unknown-none-elf` target.](https://github.com/rust-lang/rust/pull/62784/)
* [Upgraded to LLVM 9.](https://github.com/rust-lang/rust/pull/62592/)

\* Refer to Rust’s [platform support page](https://doc.rust-lang.org/rustc/platform-support.html) for more
information on Rust’s tiered platform support.

[§](#libraries-61)Libraries
---------------------------

* [`ascii::EscapeDefault` now implements `Clone` and `Display`.](https://github.com/rust-lang/rust/pull/63421/)
* [Derive macros for prelude traits (e.g. `Clone`, `Debug`, `Hash`) are now
  available at the same path as the trait.](https://github.com/rust-lang/rust/pull/63056/) (e.g. The `Clone` derive macro
  is available at `std::clone::Clone`). This also makes all built-in macros
  available in `std`/`core` root. e.g. `std::include_bytes!`.
* [`str::Chars` now implements `Debug`.](https://github.com/rust-lang/rust/pull/63000/)
* [`slice::{concat, connect, join}` now accepts `&[T]` in addition to `&T`.](https://github.com/rust-lang/rust/pull/62528/)
* [`*const T` and `*mut T` now implement `marker::Unpin`.](https://github.com/rust-lang/rust/pull/62583/)
* [`Arc<[T]>` and `Rc<[T]>` now implement `FromIterator<T>`.](https://github.com/rust-lang/rust/pull/61953/)
* [Added euclidean remainder and division operations (`div_euclid`,
  `rem_euclid`) to all numeric primitives.](https://github.com/rust-lang/rust/pull/61884/) Additionally `checked`,
  `overflowing`, and `wrapping` versions are available for all
  integer primitives.
* [`thread::AccessError` now implements `Clone`, `Copy`, `Eq`, `Error`, and
  `PartialEq`.](https://github.com/rust-lang/rust/pull/61491/)
* [`iter::{StepBy, Peekable, Take}` now implement `DoubleEndedIterator`.](https://github.com/rust-lang/rust/pull/61457/)

[§](#stabilized-apis-57)Stabilized APIs
---------------------------------------

* [`<*const T>::cast`](https://doc.rust-lang.org/std/primitive.pointer.html#method.cast)
* [`<*mut T>::cast`](https://doc.rust-lang.org/std/primitive.pointer.html#method.cast)
* [`Duration::as_secs_f32`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.as_secs_f32)
* [`Duration::as_secs_f64`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.as_secs_f64)
* [`Duration::div_f32`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.div_f32)
* [`Duration::div_f64`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.div_f64)
* [`Duration::from_secs_f32`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.from_secs_f32)
* [`Duration::from_secs_f64`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.from_secs_f64)
* [`Duration::mul_f32`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.mul_f32)
* [`Duration::mul_f64`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.mul_f64)
* [`any::type_name`](https://doc.rust-lang.org/std/any/fn.type_name.html)

[§](#cargo-58)Cargo
-------------------

* [Added pipelined compilation support to `cargo`.](https://github.com/rust-lang/cargo/pull/7143/)
* [You can now pass the `--features` option multiple times to enable
  multiple features.](https://github.com/rust-lang/cargo/pull/7084/)

[§](#rustdoc-31)Rustdoc
-----------------------

* [Documentation on `pub use` statements is prepended to the documentation of the re-exported item](https://github.com/rust-lang/rust/pull/63048)

[§](#misc-18)Misc
-----------------

* [`rustc` will now warn about some incorrect uses of
  `mem::{uninitialized, zeroed}` that are known to cause undefined behaviour.](https://github.com/rust-lang/rust/pull/63346/)

[§](#compatibility-notes-61)Compatibility Notes
-----------------------------------------------

* The [`x86_64-unknown-uefi` platform can not be built](https://github.com/rust-lang/rust/issues/62785/) with rustc
  1.38.0.
* The [`armv7-unknown-linux-gnueabihf` platform is known to have
  issues](https://github.com/rust-lang/rust/issues/62896/) with certain crates such as libc.

[§](#version-1370-2019-08-15)Version 1.37.0 (2019-08-15)
========================================================

[§](#language-63)Language
-------------------------

* `#[must_use]` will now warn if the type is contained in a [tuple](https://github.com/rust-lang/rust/pull/61100/),
  [`Box`](https://github.com/rust-lang/rust/pull/62228/), or an [array](https://github.com/rust-lang/rust/pull/62235/) and unused.
* [You can now use the `cfg` and `cfg_attr` attributes on
  generic parameters.](https://github.com/rust-lang/rust/pull/61547/)
* [You can now use enum variants through type alias.](https://github.com/rust-lang/rust/pull/61682/) e.g. You can
  write the following:

  ```
  type MyOption = Option<u8>;

  fn increment_or_zero(x: MyOption) -> u8 {
      match x {
          MyOption::Some(y) => y + 1,
          MyOption::None => 0,
      }
  }
  ```
* [You can now use `_` as an identifier for consts.](https://github.com/rust-lang/rust/pull/61347/) e.g. You can write
  `const _: u32 = 5;`.
* [You can now use `#[repr(align(X)]` on enums.](https://github.com/rust-lang/rust/pull/61229/)
* [The `?` Kleene macro operator is now available in the
  2015 edition.](https://github.com/rust-lang/rust/pull/60932/)

[§](#compiler-60)Compiler
-------------------------

* [You can now enable Profile-Guided Optimization with the `-C profile-generate`
  and `-C profile-use` flags.](https://github.com/rust-lang/rust/pull/61268/) For more information on how to use profile
  guided optimization, please refer to the [rustc book](https://doc.rust-lang.org/rustc/profile-guided-optimization.html).
* [The `rust-lldb` wrapper script should now work again.](https://github.com/rust-lang/rust/pull/61827/)

[§](#libraries-62)Libraries
---------------------------

* [`mem::MaybeUninit<T>` is now ABI-compatible with `T`.](https://github.com/rust-lang/rust/pull/61802/)

[§](#stabilized-apis-58)Stabilized APIs
---------------------------------------

* [`BufReader::buffer`](https://doc.rust-lang.org/std/io/struct.BufReader.html#method.buffer)
* [`BufWriter::buffer`](https://doc.rust-lang.org/std/io/struct.BufWriter.html#method.buffer)
* [`Cell::from_mut`](https://doc.rust-lang.org/std/cell/struct.Cell.html#method.from_mut)
* [`Cell<[T]>::as_slice_of_cells`](https://doc.rust-lang.org/std/cell/struct.Cell.html#method.as_slice_of_cells)
* [`DoubleEndedIterator::nth_back`](https://doc.rust-lang.org/std/iter/trait.DoubleEndedIterator.html#method.nth_back)
* [`Option::xor`](https://doc.rust-lang.org/std/option/enum.Option.html#method.xor)
* [`Wrapping::reverse_bits`](https://doc.rust-lang.org/std/num/struct.Wrapping.html#method.reverse_bits)
* [`i128::reverse_bits`](https://doc.rust-lang.org/std/primitive.i128.html#method.reverse_bits)
* [`i16::reverse_bits`](https://doc.rust-lang.org/std/primitive.i16.html#method.reverse_bits)
* [`i32::reverse_bits`](https://doc.rust-lang.org/std/primitive.i32.html#method.reverse_bits)
* [`i64::reverse_bits`](https://doc.rust-lang.org/std/primitive.i64.html#method.reverse_bits)
* [`i8::reverse_bits`](https://doc.rust-lang.org/std/primitive.i8.html#method.reverse_bits)
* [`isize::reverse_bits`](https://doc.rust-lang.org/std/primitive.isize.html#method.reverse_bits)
* [`slice::copy_within`](https://doc.rust-lang.org/std/primitive.slice.html#method.copy_within)
* [`u128::reverse_bits`](https://doc.rust-lang.org/std/primitive.u128.html#method.reverse_bits)
* [`u16::reverse_bits`](https://doc.rust-lang.org/std/primitive.u16.html#method.reverse_bits)
* [`u32::reverse_bits`](https://doc.rust-lang.org/std/primitive.u32.html#method.reverse_bits)
* [`u64::reverse_bits`](https://doc.rust-lang.org/std/primitive.u64.html#method.reverse_bits)
* [`u8::reverse_bits`](https://doc.rust-lang.org/std/primitive.u8.html#method.reverse_bits)
* [`usize::reverse_bits`](https://doc.rust-lang.org/std/primitive.usize.html#method.reverse_bits)

[§](#cargo-59)Cargo
-------------------

* [`Cargo.lock` files are now included by default when publishing executable crates
  with executables.](https://github.com/rust-lang/cargo/pull/7026/)
* [You can now specify `default-run="foo"` in `[package]` to specify the
  default executable to use for `cargo run`.](https://github.com/rust-lang/cargo/pull/7056/)

[§](#misc-19)Misc
-----------------

[§](#compatibility-notes-62)Compatibility Notes
-----------------------------------------------

* [Using `...` for inclusive range patterns will now warn by default.](https://github.com/rust-lang/rust/pull/61342/)
  Please transition your code to using the `..=` syntax for inclusive
  ranges instead.
* [Using a trait object without the `dyn` will now warn by default.](https://github.com/rust-lang/rust/pull/61203/)
  Please transition your code to use `dyn Trait` for trait objects instead.

[§](#version-1360-2019-07-04)Version 1.36.0 (2019-07-04)
========================================================

[§](#language-64)Language
-------------------------

* [Non-Lexical Lifetimes are now enabled on the 2015 edition.](https://github.com/rust-lang/rust/pull/59114/)
* [The order of traits in trait objects no longer affects the semantics of that
  object.](https://github.com/rust-lang/rust/pull/59445/) e.g. `dyn Send + fmt::Debug` is now equivalent to
  `dyn fmt::Debug + Send`, where this was previously not the case.

[§](#libraries-63)Libraries
---------------------------

* [`HashMap`’s implementation has been replaced with `hashbrown::HashMap` implementation.](https://github.com/rust-lang/rust/pull/58623/)
* [`TryFromSliceError` now implements `From<Infallible>`.](https://github.com/rust-lang/rust/pull/60318/)
* [`mem::needs_drop` is now available as a const fn.](https://github.com/rust-lang/rust/pull/60364/)
* [`alloc::Layout::from_size_align_unchecked` is now available as a const fn.](https://github.com/rust-lang/rust/pull/60370/)
* [`String` now implements `BorrowMut<str>`.](https://github.com/rust-lang/rust/pull/60404/)
* [`io::Cursor` now implements `Default`.](https://github.com/rust-lang/rust/pull/60234/)
* [Both `NonNull::{dangling, cast}` are now const fns.](https://github.com/rust-lang/rust/pull/60244/)
* [The `alloc` crate is now stable.](https://github.com/rust-lang/rust/pull/59675/) `alloc` allows you to use a subset
  of `std` (e.g. `Vec`, `Box`, `Arc`) in `#![no_std]` environments if the
  environment has access to heap memory allocation.
* [`String` now implements `From<&String>`.](https://github.com/rust-lang/rust/pull/59825/)
* [You can now pass multiple arguments to the `dbg!` macro.](https://github.com/rust-lang/rust/pull/59826/) `dbg!` will
  return a tuple of each argument when there is multiple arguments.
* [`Result::{is_err, is_ok}` are now `#[must_use]` and will produce a warning if
  not used.](https://github.com/rust-lang/rust/pull/59648/)

[§](#stabilized-apis-59)Stabilized APIs
---------------------------------------

* [`VecDeque::rotate_left`](https://doc.rust-lang.org/std/collections/struct.VecDeque.html#method.rotate_left)
* [`VecDeque::rotate_right`](https://doc.rust-lang.org/std/collections/struct.VecDeque.html#method.rotate_right)
* [`Iterator::copied`](https://doc.rust-lang.org/std/iter/trait.Iterator.html#tymethod.copied)
* [`io::IoSlice`](https://doc.rust-lang.org/std/io/struct.IoSlice.html)
* [`io::IoSliceMut`](https://doc.rust-lang.org/std/io/struct.IoSliceMut.html)
* [`Read::read_vectored`](https://doc.rust-lang.org/std/io/trait.Read.html#method.read_vectored)
* [`Write::write_vectored`](https://doc.rust-lang.org/std/io/trait.Write.html#method.write_vectored)
* [`str::as_mut_ptr`](https://doc.rust-lang.org/std/primitive.str.html#method.as_mut_ptr)
* [`mem::MaybeUninit`](https://doc.rust-lang.org/std/mem/union.MaybeUninit.html)
* [`pointer::align_offset`](https://doc.rust-lang.org/std/primitive.pointer.html#method.align_offset)
* [`future::Future`](https://doc.rust-lang.org/std/future/trait.Future.html)
* [`task::Context`](https://doc.rust-lang.org/beta/std/task/struct.Context.html)
* [`task::RawWaker`](https://doc.rust-lang.org/beta/std/task/struct.RawWaker.html)
* [`task::RawWakerVTable`](https://doc.rust-lang.org/beta/std/task/struct.RawWakerVTable.html)
* [`task::Waker`](https://doc.rust-lang.org/beta/std/task/struct.Waker.html)
* [`task::Poll`](https://doc.rust-lang.org/beta/std/task/enum.Poll.html)

[§](#cargo-60)Cargo
-------------------

* [Cargo will now produce an error if you attempt to use the name of a required dependency as a feature.](https://github.com/rust-lang/cargo/pull/6860/)
* [You can now pass the `--offline` flag to run cargo without accessing the network.](https://github.com/rust-lang/cargo/pull/6934/)

You can find further change’s in [Cargo’s 1.36.0 release notes](https://github.com/rust-lang/cargo/blob/master/CHANGELOG.md#cargo-136-2019-07-04).

[§](#clippy-1)Clippy
--------------------

There have been numerous additions and fixes to clippy, see [Clippy’s 1.36.0 release notes](https://github.com/rust-lang/rust-clippy/blob/master/CHANGELOG.md#rust-136) for more details.

[§](#misc-20)Misc
-----------------

[§](#compatibility-notes-63)Compatibility Notes
-----------------------------------------------

* With the stabilisation of `mem::MaybeUninit`, `mem::uninitialized` use is no
  longer recommended, and will be deprecated in 1.39.0.

[§](#version-1350-2019-05-23)Version 1.35.0 (2019-05-23)
========================================================

[§](#language-65)Language
-------------------------

* [`FnOnce`, `FnMut`, and the `Fn` traits are now implemented for `Box<FnOnce>`,
  `Box<FnMut>`, and `Box<Fn>` respectively.](https://github.com/rust-lang/rust/pull/59500/)
* [You can now coerce closures into unsafe function pointers.](https://github.com/rust-lang/rust/pull/59580/) e.g.

  ```
  unsafe fn call_unsafe(func: unsafe fn()) {
      func()
  }

  pub fn main() {
      unsafe { call_unsafe(|| {}); }
  }
  ```

[§](#compiler-61)Compiler
-------------------------

* [Added the `armv6-unknown-freebsd-gnueabihf` and
  `armv7-unknown-freebsd-gnueabihf` targets.](https://github.com/rust-lang/rust/pull/58080/)
* [Added the `wasm32-unknown-wasi` target.](https://github.com/rust-lang/rust/pull/59464/)

[§](#libraries-64)Libraries
---------------------------

* [`Thread` will now show its ID in `Debug` output.](https://github.com/rust-lang/rust/pull/59460/)
* [`StdinLock`, `StdoutLock`, and `StderrLock` now implement `AsRawFd`.](https://github.com/rust-lang/rust/pull/59512/)
* [`alloc::System` now implements `Default`.](https://github.com/rust-lang/rust/pull/59451/)
* [Expanded `Debug` output (`{:#?}`) for structs now has a trailing comma on the
  last field.](https://github.com/rust-lang/rust/pull/59076/)
* [`char::{ToLowercase, ToUppercase}` now
  implement `ExactSizeIterator`.](https://github.com/rust-lang/rust/pull/58778/)
* [All `NonZero` numeric types now implement `FromStr`.](https://github.com/rust-lang/rust/pull/58717/)
* [Removed the `Read` trait bounds
  on the `BufReader::{get_ref, get_mut, into_inner}` methods.](https://github.com/rust-lang/rust/pull/58423/)
* [You can now call the `dbg!` macro without any parameters to print the file
  and line where it is called.](https://github.com/rust-lang/rust/pull/57847/)
* [In place ASCII case conversions are now up to 4× faster.](https://github.com/rust-lang/rust/pull/59283/)
  e.g. `str::make_ascii_lowercase`
* [`hash_map::{OccupiedEntry, VacantEntry}` now implement `Sync`
  and `Send`.](https://github.com/rust-lang/rust/pull/58369/)

[§](#stabilized-apis-60)Stabilized APIs
---------------------------------------

* [`f32::copysign`](https://doc.rust-lang.org/stable/std/primitive.f32.html#method.copysign)
* [`f64::copysign`](https://doc.rust-lang.org/stable/std/primitive.f64.html#method.copysign)
* [`RefCell::replace_with`](https://doc.rust-lang.org/stable/std/cell/struct.RefCell.html#method.replace_with)
* [`RefCell::map_split`](https://doc.rust-lang.org/stable/std/cell/struct.RefCell.html#method.map_split)
* [`ptr::hash`](https://doc.rust-lang.org/stable/std/ptr/fn.hash.html)
* [`Range::contains`](https://doc.rust-lang.org/std/ops/struct.Range.html#method.contains)
* [`RangeFrom::contains`](https://doc.rust-lang.org/std/ops/struct.RangeFrom.html#method.contains)
* [`RangeTo::contains`](https://doc.rust-lang.org/std/ops/struct.RangeTo.html#method.contains)
* [`RangeInclusive::contains`](https://doc.rust-lang.org/std/ops/struct.RangeInclusive.html#method.contains)
* [`RangeToInclusive::contains`](https://doc.rust-lang.org/std/ops/struct.RangeToInclusive.html#method.contains)
* [`Option::copied`](https://doc.rust-lang.org/std/option/enum.Option.html#method.copied)

[§](#cargo-61)Cargo
-------------------

* [You can now set `cargo:rustc-cdylib-link-arg` at build time to pass custom
  linker arguments when building a `cdylib`.](https://github.com/rust-lang/cargo/pull/6298/) Its usage is highly
  platform specific.

[§](#misc-21)Misc
-----------------

* [The Rust toolchain is now available natively for musl based distros.](https://github.com/rust-lang/rust/pull/58575)

[§](#version-1342-2019-05-14)Version 1.34.2 (2019-05-14)
========================================================

* [Destabilize the `Error::type_id` function due to a security
  vulnerability](https://github.com/rust-lang/rust/pull/60785) ([CVE-2019-12083](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2019-12083))

[§](#version-1341-2019-04-25)Version 1.34.1 (2019-04-25)
========================================================

* [Fix false positives for the `redundant_closure` Clippy lint](https://github.com/rust-lang/rust-clippy/pull/3821)
* [Fix false positives for the `missing_const_for_fn` Clippy lint](https://github.com/rust-lang/rust-clippy/pull/3844)
* [Fix Clippy panic when checking some macros](https://github.com/rust-lang/rust-clippy/pull/3805)

[§](#version-1340-2019-04-11)Version 1.34.0 (2019-04-11)
========================================================

[§](#language-66)Language
-------------------------

* [You can now use `#[deprecated = "reason"]`](https://github.com/rust-lang/rust/pull/58166/) as a shorthand for
  `#[deprecated(note = "reason")]`. This was previously allowed by mistake
  but had no effect.
* [You can now accept token streams in `#[attr()]`,`#[attr[]]`, and
  `#[attr{}]` procedural macros.](https://github.com/rust-lang/rust/pull/57367/)
* [You can now write `extern crate self as foo;`](https://github.com/rust-lang/rust/pull/57407/) to import your
  crate’s root into the extern prelude.

[§](#compiler-62)Compiler
-------------------------

* [You can now target `riscv64imac-unknown-none-elf` and
  `riscv64gc-unknown-none-elf`.](https://github.com/rust-lang/rust/pull/58406/)
* [You can now enable linker plugin LTO optimisations with
  `-C linker-plugin-lto`.](https://github.com/rust-lang/rust/pull/58057/) This allows rustc to compile your Rust code
  into LLVM bitcode allowing LLVM to perform LTO optimisations across C/C++ FFI
  boundaries.
* [You can now target `powerpc64-unknown-freebsd`.](https://github.com/rust-lang/rust/pull/57809/)

[§](#libraries-65)Libraries
---------------------------

* [The trait bounds have been removed on some of `HashMap<K, V, S>`’s and
  `HashSet<T, S>`’s basic methods.](https://github.com/rust-lang/rust/pull/58370/) Most notably you no longer require
  the `Hash` trait to create an iterator.
* [The `Ord` trait bounds have been removed on some of `BinaryHeap<T>`’s basic
  methods.](https://github.com/rust-lang/rust/pull/58421/) Most notably you no longer require the `Ord` trait to create
  an iterator.
* [The methods `overflowing_neg` and `wrapping_neg` are now `const` functions
  for all numeric types.](https://github.com/rust-lang/rust/pull/58044/)
* [Indexing a `str` is now generic over all types that
  implement `SliceIndex<str>`.](https://github.com/rust-lang/rust/pull/57604/)
* [`str::trim`, `str::trim_matches`, `str::trim_{start, end}`, and
  `str::trim_{start, end}_matches` are now `#[must_use]`](https://github.com/rust-lang/rust/pull/57106/) and will
  produce a warning if their returning type is unused.
* [The methods `checked_pow`, `saturating_pow`, `wrapping_pow`, and
  `overflowing_pow` are now available for all numeric types.](https://github.com/rust-lang/rust/pull/57873/) These are
  equivalent to methods such as `wrapping_add` for the `pow` operation.

[§](#stabilized-apis-61)Stabilized APIs
---------------------------------------

#### [§](#std--core)std & core

* [`Any::type_id`](https://doc.rust-lang.org/std/any/trait.Any.html#tymethod.type_id)
* [`Error::type_id`](https://doc.rust-lang.org/std/error/trait.Error.html#method.type_id)
* [`atomic::AtomicI16`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicI16.html)
* [`atomic::AtomicI32`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicI32.html)
* [`atomic::AtomicI64`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicI64.html)
* [`atomic::AtomicI8`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicI8.html)
* [`atomic::AtomicU16`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicU16.html)
* [`atomic::AtomicU32`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicU32.html)
* [`atomic::AtomicU64`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicU64.html)
* [`atomic::AtomicU8`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicU8.html)
* [`convert::Infallible`](https://doc.rust-lang.org/std/convert/enum.Infallible.html)
* [`convert::TryFrom`](https://doc.rust-lang.org/std/convert/trait.TryFrom.html)
* [`convert::TryInto`](https://doc.rust-lang.org/std/convert/trait.TryInto.html)
* [`iter::from_fn`](https://doc.rust-lang.org/std/iter/fn.from_fn.html)
* [`iter::successors`](https://doc.rust-lang.org/std/iter/fn.successors.html)
* [`num::NonZeroI128`](https://doc.rust-lang.org/std/num/struct.NonZeroI128.html)
* [`num::NonZeroI16`](https://doc.rust-lang.org/std/num/struct.NonZeroI16.html)
* [`num::NonZeroI32`](https://doc.rust-lang.org/std/num/struct.NonZeroI32.html)
* [`num::NonZeroI64`](https://doc.rust-lang.org/std/num/struct.NonZeroI64.html)
* [`num::NonZeroI8`](https://doc.rust-lang.org/std/num/struct.NonZeroI8.html)
* [`num::NonZeroIsize`](https://doc.rust-lang.org/std/num/struct.NonZeroIsize.html)
* [`slice::sort_by_cached_key`](https://doc.rust-lang.org/std/primitive.slice.html#method.sort_by_cached_key)
* [`str::escape_debug`](https://doc.rust-lang.org/std/primitive.str.html#method.escape_debug)
* [`str::escape_default`](https://doc.rust-lang.org/std/primitive.str.html#method.escape_default)
* [`str::escape_unicode`](https://doc.rust-lang.org/std/primitive.str.html#method.escape_unicode)
* [`str::split_ascii_whitespace`](https://doc.rust-lang.org/std/primitive.str.html#method.split_ascii_whitespace)

#### [§](#std)std

* [`Instant::checked_add`](https://doc.rust-lang.org/std/time/struct.Instant.html#method.checked_add)
* [`Instant::checked_sub`](https://doc.rust-lang.org/std/time/struct.Instant.html#method.checked_sub)
* [`SystemTime::checked_add`](https://doc.rust-lang.org/std/time/struct.SystemTime.html#method.checked_add)
* [`SystemTime::checked_sub`](https://doc.rust-lang.org/std/time/struct.SystemTime.html#method.checked_sub)

[§](#cargo-62)Cargo
-------------------

* [You can now use alternative registries to crates.io.](https://github.com/rust-lang/cargo/pull/6654/)

[§](#misc-22)Misc
-----------------

* [You can now use the `?` operator in your documentation tests without manually
  adding `fn main() -> Result<(), _> {}`.](https://github.com/rust-lang/rust/pull/56470/)

[§](#compatibility-notes-64)Compatibility Notes
-----------------------------------------------

* [`Command::before_exec` is being replaced by the unsafe method
  `Command::pre_exec`](https://github.com/rust-lang/rust/pull/58059/) and will be deprecated with Rust 1.37.0.
* [Use of `ATOMIC_{BOOL, ISIZE, USIZE}_INIT` is now deprecated](https://github.com/rust-lang/rust/pull/57425/) as you
  can now use `const` functions in `static` variables.

[§](#version-1330-2019-02-28)Version 1.33.0 (2019-02-28)
========================================================

[§](#language-67)Language
-------------------------

* [You can now use the `cfg(target_vendor)` attribute.](https://github.com/rust-lang/rust/pull/57465/) E.g.
  `#[cfg(target_vendor="apple")] fn main() { println!("Hello Apple!"); }`
* [Integer patterns such as in a match expression can now be exhaustive.](https://github.com/rust-lang/rust/pull/56362)
  E.g. You can have match statement on a `u8` that covers `0..=255` and
  you would no longer be required to have a `_ => unreachable!()` case.
* [You can now have multiple patterns in `if let` and `while let`
  expressions.](https://github.com/rust-lang/rust/pull/57532/) You can do this with the same syntax as a `match`
  expression. E.g.

  ```
  enum Creature {
      Crab(String),
      Lobster(String),
      Person(String),
  }

  fn main() {
      let state = Creature::Crab("Ferris");

      if let Creature::Crab(name) | Creature::Person(name) = state {
          println!("This creature's name is: {}", name);
      }
  }
  ```
* [You can now have irrefutable `if let` and `while let` patterns.](https://github.com/rust-lang/rust/pull/57535/) Using
  this feature will by default produce a warning as this behaviour can be
  unintuitive. E.g. `if let _ = 5 {}`
* [You can now use `let` bindings, assignments, expression statements,
  and irrefutable pattern destructuring in const functions.](https://github.com/rust-lang/rust/pull/57175/)
* [You can now call unsafe const functions.](https://github.com/rust-lang/rust/pull/57067/) E.g.

  ```
  const unsafe fn foo() -> i32 { 5 }
  const fn bar() -> i32 {
      unsafe { foo() }
  }
  ```
* [You can now specify multiple attributes in a `cfg_attr` attribute.](https://github.com/rust-lang/rust/pull/57332/)
  E.g. `#[cfg_attr(all(), must_use, optimize)]`
* [You can now specify a specific alignment with the `#[repr(packed)]`
  attribute.](https://github.com/rust-lang/rust/pull/57049/) E.g. `#[repr(packed(2))] struct Foo(i16, i32);` is a struct
  with an alignment of 2 bytes and a size of 6 bytes.
* [You can now import an item from a module as an `_`.](https://github.com/rust-lang/rust/pull/56303/) This allows you to
  import a trait’s impls, and not have the name in the namespace. E.g.

  ```
  use std::io::Read as _;

  // Allowed as there is only one `Read` in the module.
  pub trait Read {}
  ```
* [You may now use `Rc`, `Arc`, and `Pin` as method receivers](https://github.com/rust-lang/rust/pull/56805).

[§](#compiler-63)Compiler
-------------------------

* [You can now set a linker flavor for `rustc` with the `-Clinker-flavor`
  command line argument.](https://github.com/rust-lang/rust/pull/56351/)
* [The minimum required LLVM version has been bumped to 6.0.](https://github.com/rust-lang/rust/pull/56642/)
* [Added support for the PowerPC64 architecture on FreeBSD.](https://github.com/rust-lang/rust/pull/57615/)
* [The `x86_64-fortanix-unknown-sgx` target support has been upgraded to
  tier 2 support.](https://github.com/rust-lang/rust/pull/57130/) Visit the [platform support](https://forge.rust-lang.org/platform-support.html) page for
  information on Rust’s platform support.
* [Added support for the `thumbv7neon-linux-androideabi` and
  `thumbv7neon-unknown-linux-gnueabihf` targets.](https://github.com/rust-lang/rust/pull/56947/)
* [Added support for the `x86_64-unknown-uefi` target.](https://github.com/rust-lang/rust/pull/56769/)

[§](#libraries-66)Libraries
---------------------------

* [The methods `overflowing_{add, sub, mul, shl, shr}` are now `const`
  functions for all numeric types.](https://github.com/rust-lang/rust/pull/57566/)
* [The methods `rotate_left`, `rotate_right`, and `wrapping_{add, sub, mul, shl, shr}`
  are now `const` functions for all numeric types.](https://github.com/rust-lang/rust/pull/57105)
* [The methods `is_positive` and `is_negative` are now `const` functions for
  all signed numeric types.](https://github.com/rust-lang/rust/pull/57105)
* [The `get` method for all `NonZero` types is now `const`.](https://github.com/rust-lang/rust/pull/57167/)
* [The methods `count_ones`, `count_zeros`, `leading_zeros`, `trailing_zeros`,
  `swap_bytes`, `from_be`, `from_le`, `to_be`, `to_le` are now `const` for all
  numeric types.](https://github.com/rust-lang/rust/pull/57234/)
* [`Ipv4Addr::new` is now a `const` function](https://github.com/rust-lang/rust/pull/57234/)

[§](#stabilized-apis-62)Stabilized APIs
---------------------------------------

* [`unix::FileExt::read_exact_at`](https://doc.rust-lang.org/std/os/unix/fs/trait.FileExt.html#method.read_exact_at)
* [`unix::FileExt::write_all_at`](https://doc.rust-lang.org/std/os/unix/fs/trait.FileExt.html#method.write_all_at)
* [`Option::transpose`](https://doc.rust-lang.org/std/option/enum.Option.html#method.transpose)
* [`Result::transpose`](https://doc.rust-lang.org/std/result/enum.Result.html#method.transpose)
* [`convert::identity`](https://doc.rust-lang.org/std/convert/fn.identity.html)
* [`pin::Pin`](https://doc.rust-lang.org/std/pin/struct.Pin.html)
* [`marker::Unpin`](https://doc.rust-lang.org/stable/std/marker/trait.Unpin.html)
* [`marker::PhantomPinned`](https://doc.rust-lang.org/nightly/std/marker/struct.PhantomPinned.html)
* [`Vec::resize_with`](https://doc.rust-lang.org/std/vec/struct.Vec.html#method.resize_with)
* [`VecDeque::resize_with`](https://doc.rust-lang.org/std/collections/struct.VecDeque.html#method.resize_with)
* [`Duration::as_millis`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.as_millis)
* [`Duration::as_micros`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.as_micros)
* [`Duration::as_nanos`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.as_nanos)

[§](#cargo-63)Cargo
-------------------

* [You can now publish crates that require a feature flag to compile with
  `cargo publish --features` or `cargo publish --all-features`.](https://github.com/rust-lang/cargo/pull/6453/)
* [Cargo should now rebuild a crate if a file was modified during the initial
  build.](https://github.com/rust-lang/cargo/pull/6484/)

[§](#compatibility-notes-65)Compatibility Notes
-----------------------------------------------

* The methods `str::{trim_left, trim_right, trim_left_matches, trim_right_matches}`
  are now deprecated in the standard library, and their usage will now produce a warning.
  Please use the `str::{trim_start, trim_end, trim_start_matches, trim_end_matches}`
  methods instead.
* The `Error::cause` method has been deprecated in favor of `Error::source` which supports
  downcasting.
* [Libtest no longer creates a new thread for each test when
  `--test-threads=1`. It also runs the tests in deterministic order](https://github.com/rust-lang/rust/pull/56243)

[§](#version-1320-2019-01-17)Version 1.32.0 (2019-01-17)
========================================================

[§](#language-68)Language
-------------------------

#### [§](#2018-edition)2018 edition

* [You can now use the `?` operator in macro definitions.](https://github.com/rust-lang/rust/pull/56245/) The `?`
  operator allows you to specify zero or one repetitions similar to the `*` and
  `+` operators.
* [Module paths with no leading keyword like `super`, `self`, or `crate`, will
  now always resolve to the item (`enum`, `struct`, etc.) available in the
  module if present, before resolving to a external crate or an item the prelude.](https://github.com/rust-lang/rust/pull/56759/)
  E.g.

  ```
  enum Color { Red, Green, Blue }

  use Color::*;
  ```

#### [§](#all-editions)All editions

* [You can now match against `PhantomData<T>` types.](https://github.com/rust-lang/rust/pull/55837/)
* [You can now match against literals in macros with the `literal`
  specifier.](https://github.com/rust-lang/rust/pull/56072/) This will match against a literal of any type.
  E.g. `1`, `'A'`, `"Hello World"`
* [Self can now be used as a constructor and pattern for unit and tuple structs.](https://github.com/rust-lang/rust/pull/56365/) E.g.

  ```
  struct Point(i32, i32);

  impl Point {
      pub fn new(x: i32, y: i32) -> Self {
          Self(x, y)
      }

      pub fn is_origin(&self) -> bool {
          match self {
              Self(0, 0) => true,
              _ => false,
          }
      }
  }
  ```
* [Self can also now be used in type definitions.](https://github.com/rust-lang/rust/pull/56366/) E.g.

  ```
  enum List<T>
  where
      Self: PartialOrd<Self> // can write `Self` instead of `List<T>`
  {
      Nil,
      Cons(T, Box<Self>) // likewise here
  }
  ```
* [You can now mark traits with `#[must_use]`.](https://github.com/rust-lang/rust/pull/55663/) This provides a warning if
  a `impl Trait` or `dyn Trait` is returned and unused in the program.

[§](#compiler-64)Compiler
-------------------------

* [The default allocator has changed from jemalloc to the default allocator on
  your system.](https://github.com/rust-lang/rust/pull/55238/) The compiler itself on Linux & macOS will still use
  jemalloc, but programs compiled with it will use the system allocator.
* [Added the `aarch64-pc-windows-msvc` target.](https://github.com/rust-lang/rust/pull/55702/)

[§](#libraries-67)Libraries
---------------------------

* [`PathBuf` now implements `FromStr`.](https://github.com/rust-lang/rust/pull/55148/)
* [`Box<[T]>` now implements `FromIterator<T>`.](https://github.com/rust-lang/rust/pull/55843/)
* [The `dbg!` macro has been stabilized.](https://github.com/rust-lang/rust/pull/56395/) This macro enables you to
  easily debug expressions in your rust program. E.g.

  ```
  let a = 2;
  let b = dbg!(a * 2) + 1;
  //      ^-- prints: [src/main.rs:4] a * 2 = 4
  assert_eq!(b, 5);
  ```

The following APIs are now `const` functions and can be used in a
`const` context.

* [`Cell::as_ptr`](https://doc.rust-lang.org/std/cell/struct.Cell.html#method.as_ptr)
* [`UnsafeCell::get`](https://doc.rust-lang.org/std/cell/struct.UnsafeCell.html#method.get)
* [`char::is_ascii`](https://doc.rust-lang.org/std/primitive.char.html#method.is_ascii)
* [`iter::empty`](https://doc.rust-lang.org/std/iter/fn.empty.html)
* [`ManuallyDrop::new`](https://doc.rust-lang.org/std/mem/struct.ManuallyDrop.html#method.new)
* [`ManuallyDrop::into_inner`](https://doc.rust-lang.org/std/mem/struct.ManuallyDrop.html#method.into_inner)
* [`RangeInclusive::start`](https://doc.rust-lang.org/std/ops/struct.RangeInclusive.html#method.start)
* [`RangeInclusive::end`](https://doc.rust-lang.org/std/ops/struct.RangeInclusive.html#method.end)
* [`NonNull::as_ptr`](https://doc.rust-lang.org/std/ptr/struct.NonNull.html#method.as_ptr)
* [`slice::as_ptr`](https://doc.rust-lang.org/std/primitive.slice.html#method.as_ptr)
* [`str::as_ptr`](https://doc.rust-lang.org/std/primitive.str.html#method.as_ptr)
* [`Duration::as_secs`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.as_secs)
* [`Duration::subsec_millis`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.subsec_millis)
* [`Duration::subsec_micros`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.subsec_micros)
* [`Duration::subsec_nanos`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.subsec_nanos)
* [`CStr::as_ptr`](https://doc.rust-lang.org/std/ffi/struct.CStr.html#method.as_ptr)
* [`Ipv4Addr::is_unspecified`](https://doc.rust-lang.org/std/net/struct.Ipv4Addr.html#method.is_unspecified)
* [`Ipv6Addr::new`](https://doc.rust-lang.org/std/net/struct.Ipv6Addr.html#method.new)
* [`Ipv6Addr::octets`](https://doc.rust-lang.org/std/net/struct.Ipv6Addr.html#method.octets)

[§](#stabilized-apis-63)Stabilized APIs
---------------------------------------

* [`i8::to_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.i8.html#method.to_be_bytes)
* [`i8::to_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.i8.html#method.to_le_bytes)
* [`i8::to_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.i8.html#method.to_ne_bytes)
* [`i8::from_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.i8.html#method.from_be_bytes)
* [`i8::from_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.i8.html#method.from_le_bytes)
* [`i8::from_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.i8.html#method.from_ne_bytes)
* [`i16::to_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.i16.html#method.to_be_bytes)
* [`i16::to_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.i16.html#method.to_le_bytes)
* [`i16::to_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.i16.html#method.to_ne_bytes)
* [`i16::from_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.i16.html#method.from_be_bytes)
* [`i16::from_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.i16.html#method.from_le_bytes)
* [`i16::from_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.i16.html#method.from_ne_bytes)
* [`i32::to_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.to_be_bytes)
* [`i32::to_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.to_le_bytes)
* [`i32::to_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.to_ne_bytes)
* [`i32::from_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.from_be_bytes)
* [`i32::from_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.from_le_bytes)
* [`i32::from_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.i32.html#method.from_ne_bytes)
* [`i64::to_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.i64.html#method.to_be_bytes)
* [`i64::to_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.i64.html#method.to_le_bytes)
* [`i64::to_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.i64.html#method.to_ne_bytes)
* [`i64::from_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.i64.html#method.from_be_bytes)
* [`i64::from_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.i64.html#method.from_le_bytes)
* [`i64::from_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.i64.html#method.from_ne_bytes)
* [`i128::to_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.i128.html#method.to_be_bytes)
* [`i128::to_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.i128.html#method.to_le_bytes)
* [`i128::to_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.i128.html#method.to_ne_bytes)
* [`i128::from_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.i128.html#method.from_be_bytes)
* [`i128::from_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.i128.html#method.from_le_bytes)
* [`i128::from_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.i128.html#method.from_ne_bytes)
* [`isize::to_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.isize.html#method.to_be_bytes)
* [`isize::to_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.isize.html#method.to_le_bytes)
* [`isize::to_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.isize.html#method.to_ne_bytes)
* [`isize::from_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.isize.html#method.from_be_bytes)
* [`isize::from_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.isize.html#method.from_le_bytes)
* [`isize::from_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.isize.html#method.from_ne_bytes)
* [`u8::to_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.u8.html#method.to_be_bytes)
* [`u8::to_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.u8.html#method.to_le_bytes)
* [`u8::to_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.u8.html#method.to_ne_bytes)
* [`u8::from_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.u8.html#method.from_be_bytes)
* [`u8::from_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.u8.html#method.from_le_bytes)
* [`u8::from_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.u8.html#method.from_ne_bytes)
* [`u16::to_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.u16.html#method.to_be_bytes)
* [`u16::to_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.u16.html#method.to_le_bytes)
* [`u16::to_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.u16.html#method.to_ne_bytes)
* [`u16::from_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.u16.html#method.from_be_bytes)
* [`u16::from_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.u16.html#method.from_le_bytes)
* [`u16::from_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.u16.html#method.from_ne_bytes)
* [`u32::to_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.to_be_bytes)
* [`u32::to_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.to_le_bytes)
* [`u32::to_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.to_ne_bytes)
* [`u32::from_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.from_be_bytes)
* [`u32::from_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.from_le_bytes)
* [`u32::from_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.u32.html#method.from_ne_bytes)
* [`u64::to_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.u64.html#method.to_be_bytes)
* [`u64::to_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.u64.html#method.to_le_bytes)
* [`u64::to_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.u64.html#method.to_ne_bytes)
* [`u64::from_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.u64.html#method.from_be_bytes)
* [`u64::from_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.u64.html#method.from_le_bytes)
* [`u64::from_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.u64.html#method.from_ne_bytes)
* [`u128::to_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.u128.html#method.to_be_bytes)
* [`u128::to_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.u128.html#method.to_le_bytes)
* [`u128::to_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.u128.html#method.to_ne_bytes)
* [`u128::from_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.u128.html#method.from_be_bytes)
* [`u128::from_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.u128.html#method.from_le_bytes)
* [`u128::from_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.u128.html#method.from_ne_bytes)
* [`usize::to_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.usize.html#method.to_be_bytes)
* [`usize::to_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.usize.html#method.to_le_bytes)
* [`usize::to_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.usize.html#method.to_ne_bytes)
* [`usize::from_be_bytes`](https://doc.rust-lang.org/stable/std/primitive.usize.html#method.from_be_bytes)
* [`usize::from_le_bytes`](https://doc.rust-lang.org/stable/std/primitive.usize.html#method.from_le_bytes)
* [`usize::from_ne_bytes`](https://doc.rust-lang.org/stable/std/primitive.usize.html#method.from_ne_bytes)

[§](#cargo-64)Cargo
-------------------

* [You can now run `cargo c` as an alias for `cargo check`.](https://github.com/rust-lang/cargo/pull/6218/)
* [Usernames are now allowed in alt registry URLs.](https://github.com/rust-lang/cargo/pull/6242/)

[§](#misc-23)Misc
-----------------

* [`libproc_macro` has been added to the `rust-src` distribution.](https://github.com/rust-lang/rust/pull/55280/)

[§](#compatibility-notes-66)Compatibility Notes
-----------------------------------------------

* [The argument types for AVX’s
  `_mm256_stream_si256`, `_mm256_stream_pd`, `_mm256_stream_ps`](https://github.com/rust-lang/rust/pull/55610/) have
  been changed from `*const` to `*mut` as the previous implementation
  was unsound.

[§](#version-1311-2018-12-20)Version 1.31.1 (2018-12-20)
========================================================

* [Fix Rust failing to build on `powerpc-unknown-netbsd`](https://github.com/rust-lang/rust/pull/56562)
* [Fix broken go-to-definition in RLS](https://github.com/rust-lang/rls/issues/1171)
* [Fix infinite loop on hover in RLS](https://github.com/rust-lang/rls/pull/1170)

[§](#version-1310-2018-12-06)Version 1.31.0 (2018-12-06)
========================================================

[§](#language-69)Language
-------------------------

* 🎉 [This version marks the release of the 2018 edition of Rust.](https://github.com/rust-lang/rust/pull/54057/) 🎉
* [New lifetime elision rules now allow for eliding lifetimes in functions and
  impl headers.](https://github.com/rust-lang/rust/pull/54778/) E.g. `impl<'a> Reader for BufReader<'a> {}` can now be
  `impl Reader for BufReader<'_> {}`. Lifetimes are still required to be defined
  in structs.
* [You can now define and use `const` functions.](https://github.com/rust-lang/rust/pull/54835/) These are currently
  a strict minimal subset of the [const fn RFC](https://github.com/rust-lang/rfcs/pull/911). Refer to the
  [language reference](https://doc.rust-lang.org/reference/items/functions.html#const-functions) for what exactly is available.
* [You can now use tool lints, which allow you to scope lints from external
  tools using attributes.](https://github.com/rust-lang/rust/pull/54870/) E.g. `#[allow(clippy::filter_map)]`.
* [`#[no_mangle]` and `#[export_name]` attributes can now be located anywhere in
  a crate, not just in exported functions.](https://github.com/rust-lang/rust/pull/54451/)
* [You can now use parentheses in pattern matches.](https://github.com/rust-lang/rust/pull/54497/)

[§](#compiler-65)Compiler
-------------------------

* [Updated musl to 1.1.20](https://github.com/rust-lang/rust/pull/54430/)

[§](#libraries-68)Libraries
---------------------------

* [You can now convert `num::NonZero*` types to their raw equivalents using the
  `From` trait.](https://github.com/rust-lang/rust/pull/54240/) E.g. `u8` now implements `From<NonZeroU8>`.
* [You can now convert a `&Option<T>` into `Option<&T>` and `&mut Option<T>`
  into `Option<&mut T>` using the `From` trait.](https://github.com/rust-lang/rust/pull/53218/)
* [You can now multiply (`*`) a `time::Duration` by a `u32`.](https://github.com/rust-lang/rust/pull/52813/)

[§](#stabilized-apis-64)Stabilized APIs
---------------------------------------

* [`slice::align_to`](https://doc.rust-lang.org/std/primitive.slice.html#method.align_to)
* [`slice::align_to_mut`](https://doc.rust-lang.org/std/primitive.slice.html#method.align_to_mut)
* [`slice::chunks_exact`](https://doc.rust-lang.org/std/primitive.slice.html#method.chunks_exact)
* [`slice::chunks_exact_mut`](https://doc.rust-lang.org/std/primitive.slice.html#method.chunks_exact_mut)
* [`slice::rchunks`](https://doc.rust-lang.org/std/primitive.slice.html#method.rchunks)
* [`slice::rchunks_mut`](https://doc.rust-lang.org/std/primitive.slice.html#method.rchunks_mut)
* [`slice::rchunks_exact`](https://doc.rust-lang.org/std/primitive.slice.html#method.rchunks_exact)
* [`slice::rchunks_exact_mut`](https://doc.rust-lang.org/std/primitive.slice.html#method.rchunks_mut)
* [`Option::replace`](https://doc.rust-lang.org/std/option/enum.Option.html#method.replace)

[§](#cargo-65)Cargo
-------------------

* [Cargo will now download crates in parallel using HTTP/2.](https://github.com/rust-lang/cargo/pull/6005/)
* [You can now rename packages in your Cargo.toml](https://github.com/rust-lang/cargo/pull/6319/) We have a guide
  on [how to use the `package` key in your dependencies.](https://doc.rust-lang.org/cargo/reference/specifying-dependencies.html#renaming-dependencies-in-cargotoml)

[§](#version-1301-2018-11-08)Version 1.30.1 (2018-11-08)
========================================================

* [Fixed overflow ICE in rustdoc](https://github.com/rust-lang/rust/pull/54199)
* [Cap Cargo progress bar width at 60 in MSYS terminals](https://github.com/rust-lang/cargo/pull/6122)

[§](#version-1300-2018-10-25)Version 1.30.0 (2018-10-25)
========================================================

[§](#language-70)Language
-------------------------

* [Procedural macros are now available.](https://github.com/rust-lang/rust/pull/52081/) These kinds of macros allow for
  more powerful code generation. There is a [new chapter available](https://doc.rust-lang.org/nightly/book/2018-edition/ch19-06-macros.html)
  in the Rust Programming Language book that goes further in depth.
* [You can now use keywords as identifiers using the raw identifiers
  syntax (`r#`),](https://github.com/rust-lang/rust/pull/53236/) e.g. `let r#for = true;`
* [Using anonymous parameters in traits is now deprecated with a warning and
  will be a hard error in the 2018 edition.](https://github.com/rust-lang/rust/pull/53272/)
* [You can now use `crate` in paths.](https://github.com/rust-lang/rust/pull/54404/) This allows you to refer to the
  crate root in the path, e.g. `use crate::foo;` refers to `foo` in `src/lib.rs`.
* [Using a external crate no longer requires being prefixed with `::`.](https://github.com/rust-lang/rust/pull/54404/)
  Previously, using a external crate in a module without a use statement
  required `let json = ::serde_json::from_str(foo);` but can now be written
  as `let json = serde_json::from_str(foo);`.
* [You can now apply the `#[used]` attribute to static items to prevent the
  compiler from optimising them away, even if they appear to be unused,](https://github.com/rust-lang/rust/pull/51363/)
  e.g. `#[used] static FOO: u32 = 1;`
* [You can now import and reexport macros from other crates with the `use`
  syntax.](https://github.com/rust-lang/rust/pull/50911/) Macros exported with `#[macro_export]` are now placed into
  the root module of the crate. If your macro relies on calling other local
  macros, it is recommended to export with the
  `#[macro_export(local_inner_macros)]` attribute so users won’t have to import
  those macros.
* [You can now catch visibility keywords (e.g. `pub`, `pub(crate)`) in macros
  using the `vis` specifier.](https://github.com/rust-lang/rust/pull/53370/)
* [Non-macro attributes now allow all forms of literals, not just
  strings.](https://github.com/rust-lang/rust/pull/53044/) Previously, you would write `#[attr("true")]`, and you can now
  write `#[attr(true)]`.
* [You can now specify a function to handle a panic in the Rust runtime with the
  `#[panic_handler]` attribute.](https://github.com/rust-lang/rust/pull/51366/)

[§](#compiler-66)Compiler
-------------------------

* [Added the `riscv32imc-unknown-none-elf` target.](https://github.com/rust-lang/rust/pull/53822/)
* [Added the `aarch64-unknown-netbsd` target](https://github.com/rust-lang/rust/pull/53165/)
* [Upgraded to LLVM 8.](https://github.com/rust-lang/rust/pull/53611/)

[§](#libraries-69)Libraries
---------------------------

* [`ManuallyDrop` now allows the inner type to be unsized.](https://github.com/rust-lang/rust/pull/53033/)

[§](#stabilized-apis-65)Stabilized APIs
---------------------------------------

* [`Ipv4Addr::BROADCAST`](https://doc.rust-lang.org/nightly/std/net/struct.Ipv4Addr.html#associatedconstant.BROADCAST)
* [`Ipv4Addr::LOCALHOST`](https://doc.rust-lang.org/nightly/std/net/struct.Ipv4Addr.html#associatedconstant.LOCALHOST)
* [`Ipv4Addr::UNSPECIFIED`](https://doc.rust-lang.org/nightly/std/net/struct.Ipv4Addr.html#associatedconstant.UNSPECIFIED)
* [`Ipv6Addr::LOCALHOST`](https://doc.rust-lang.org/nightly/std/net/struct.Ipv6Addr.html#associatedconstant.LOCALHOST)
* [`Ipv6Addr::UNSPECIFIED`](https://doc.rust-lang.org/nightly/std/net/struct.Ipv6Addr.html#associatedconstant.UNSPECIFIED)
* [`Iterator::find_map`](https://doc.rust-lang.org/std/iter/trait.Iterator.html#method.find_map)

  The following methods are replacement methods for `trim_left`, `trim_right`,
  `trim_left_matches`, and `trim_right_matches`, which will be deprecated
  in 1.33.0:
* [`str::trim_end_matches`](https://doc.rust-lang.org/nightly/std/primitive.str.html#method.trim_end_matches)
* [`str::trim_end`](https://doc.rust-lang.org/nightly/std/primitive.str.html#method.trim_end)
* [`str::trim_start_matches`](https://doc.rust-lang.org/nightly/std/primitive.str.html#method.trim_start_matches)
* [`str::trim_start`](https://doc.rust-lang.org/nightly/std/primitive.str.html#method.trim_start)

[§](#cargo-66)Cargo
-------------------

* [`cargo run` doesn’t require specifying a package in workspaces.](https://github.com/rust-lang/cargo/pull/5877/)
* [`cargo doc` now supports `--message-format=json`.](https://github.com/rust-lang/cargo/pull/5878/) This is
  equivalent to calling `rustdoc --error-format=json`.
* [Cargo will now provide a progress bar for builds.](https://github.com/rust-lang/cargo/pull/5995/)

[§](#misc-24)Misc
-----------------

* [`rustdoc` allows you to specify what edition to treat your code as with the
  `--edition` option.](https://github.com/rust-lang/rust/pull/54057/)
* [`rustdoc` now has the `--color` (specify whether to output color) and
  `--error-format` (specify error format, e.g. `json`) options.](https://github.com/rust-lang/rust/pull/53003/)
* [We now distribute a `rust-gdbgui` script that invokes `gdbgui` with Rust
  debug symbols.](https://github.com/rust-lang/rust/pull/53774/)
* [Attributes from Rust tools such as `rustfmt` or `clippy` are now
  available,](https://github.com/rust-lang/rust/pull/53459/) e.g. `#[rustfmt::skip]` will skip formatting the next item.

[§](#version-1292-2018-10-11)Version 1.29.2 (2018-10-11)
========================================================

* [Workaround for an aliasing-related LLVM bug, which caused miscompilation.](https://github.com/rust-lang/rust/pull/54639)
* The `rls-preview` component on the windows-gnu targets has been restored.

[§](#version-1291-2018-09-25)Version 1.29.1 (2018-09-25)
========================================================

[§](#security-notes)Security Notes
----------------------------------

* The standard library’s `str::repeat` function contained an out of bounds write
  caused by an integer overflow. This has been fixed by deterministically
  panicking when an overflow happens.

  Thank you to Scott McMurray for responsibly disclosing this vulnerability to
  us.

[§](#version-1290-2018-09-13)Version 1.29.0 (2018-09-13)
========================================================

[§](#compiler-67)Compiler
-------------------------

* [Bumped minimum LLVM version to 5.0.](https://github.com/rust-lang/rust/pull/51899/)
* [Added `powerpc64le-unknown-linux-musl` target.](https://github.com/rust-lang/rust/pull/51619/)
* [Added `aarch64-unknown-hermit` and `x86_64-unknown-hermit` targets.](https://github.com/rust-lang/rust/pull/52861/)
* [Upgraded to LLVM 7.](https://github.com/rust-lang/rust/pull/51966/)

[§](#libraries-70)Libraries
---------------------------

* [`Once::call_once` no longer requires `Once` to be `'static`.](https://github.com/rust-lang/rust/pull/52239/)
* [`BuildHasherDefault` now implements `PartialEq` and `Eq`.](https://github.com/rust-lang/rust/pull/52402/)
* [`Box<CStr>`, `Box<OsStr>`, and `Box<Path>` now implement `Clone`.](https://github.com/rust-lang/rust/pull/51912/)
* [Implemented `PartialEq<&str>` for `OsString` and `PartialEq<OsString>`
  for `&str`.](https://github.com/rust-lang/rust/pull/51178/)
* [`Cell<T>` now allows `T` to be unsized.](https://github.com/rust-lang/rust/pull/50494/)
* [`SocketAddr` is now stable on Redox.](https://github.com/rust-lang/rust/pull/52656/)

[§](#stabilized-apis-66)Stabilized APIs
---------------------------------------

* [`Arc::downcast`](https://doc.rust-lang.org/std/sync/struct.Arc.html#method.downcast)
* [`Iterator::flatten`](https://doc.rust-lang.org/std/iter/trait.Iterator.html#method.flatten)
* [`Rc::downcast`](https://doc.rust-lang.org/std/rc/struct.Rc.html#method.downcast)

[§](#cargo-67)Cargo
-------------------

* [Cargo can silently fix some bad lockfiles.](https://github.com/rust-lang/cargo/pull/5831/) You can use
  `--locked` to disable this behavior.
* [`cargo-install` will now allow you to cross compile an install
  using `--target`.](https://github.com/rust-lang/cargo/pull/5614/)
* [Added the `cargo-fix` subcommand to automatically move project code from
  2015 edition to 2018.](https://github.com/rust-lang/cargo/pull/5723/)
* [`cargo doc` can now optionally document private types using the
  `--document-private-items` flag.](https://github.com/rust-lang/cargo/pull/5543)

[§](#misc-25)Misc
-----------------

* [`rustdoc` now has the `--cap-lints` option which demotes all lints above
  the specified level to that level.](https://github.com/rust-lang/rust/pull/52354/) For example `--cap-lints warn`
  will demote `deny` and `forbid` lints to `warn`.
* [`rustc` and `rustdoc` will now have the exit code of `1` if compilation
  fails and `101` if there is a panic.](https://github.com/rust-lang/rust/pull/52197/)
* [A preview of clippy has been made available through rustup.](https://github.com/rust-lang/rust/pull/51122)
  You can install the preview with `rustup component add clippy-preview`.

[§](#compatibility-notes-67)Compatibility Notes
-----------------------------------------------

* [`str::{slice_unchecked, slice_unchecked_mut}` are now deprecated.](https://github.com/rust-lang/rust/pull/51807/)
  Use `str::get_unchecked(begin..end)` instead.
* [`std::env::home_dir` is now deprecated for its unintuitive behavior.](https://github.com/rust-lang/rust/pull/51656/)
  Consider using the `home_dir` function from
  https://crates.io/crates/dirs instead.
* [`rustc` will no longer silently ignore invalid data in target spec.](https://github.com/rust-lang/rust/pull/52330/)
* [`cfg` attributes and `--cfg` command line flags are now more
  strictly validated.](https://github.com/rust-lang/rust/pull/53893/)

[§](#version-1280-2018-08-02)Version 1.28.0 (2018-08-02)
========================================================

[§](#language-71)Language
-------------------------

* [The `#[repr(transparent)]` attribute is now stable.](https://github.com/rust-lang/rust/pull/51562/) This attribute
  allows a Rust newtype wrapper (`struct NewType<T>(T);`) to be represented as
  the inner type across Foreign Function Interface (FFI) boundaries.
* [The keywords `pure`, `sizeof`, `alignof`, and `offsetof` have been unreserved
  and can now be used as identifiers.](https://github.com/rust-lang/rust/pull/51196/)
* [The `GlobalAlloc` trait and `#[global_allocator]` attribute are now
  stable.](https://github.com/rust-lang/rust/pull/51241/) This will allow users to specify a global allocator for
  their program.
* [Unit test functions marked with the `#[test]` attribute can now return
  `Result<(), E: Debug>` in addition to `()`.](https://github.com/rust-lang/rust/pull/51298/)
* [The `lifetime` specifier for `macro_rules!` is now stable.](https://github.com/rust-lang/rust/pull/50385/) This
  allows macros to easily target lifetimes.

[§](#compiler-68)Compiler
-------------------------

* [The `s` and `z` optimisation levels are now stable.](https://github.com/rust-lang/rust/pull/50265/) These optimisations
  prioritise making smaller binary sizes. `z` is the same as `s` with the
  exception that it does not vectorise loops, which typically results in an even
  smaller binary.
* [The short error format is now stable.](https://github.com/rust-lang/rust/pull/49546/) Specified with
  `--error-format=short` this option will provide a more compressed output of
  rust error messages.
* [Added a lint warning when you have duplicated `macro_export`s.](https://github.com/rust-lang/rust/pull/50143/)
* [Reduced the number of allocations in the macro parser.](https://github.com/rust-lang/rust/pull/50855/) This can
  improve compile times of macro heavy crates on average by 5%.

[§](#libraries-71)Libraries
---------------------------

* [Implemented `Default` for `&mut str`.](https://github.com/rust-lang/rust/pull/51306/)
* [Implemented `From<bool>` for all integer and unsigned number types.](https://github.com/rust-lang/rust/pull/50554/)
* [Implemented `Extend` for `()`.](https://github.com/rust-lang/rust/pull/50234/)
* [The `Debug` implementation of `time::Duration` should now be more easily
  human readable.](https://github.com/rust-lang/rust/pull/50364/) Previously a `Duration` of one second would printed as
  `Duration { secs: 1, nanos: 0 }` and will now be printed as `1s`.
* [Implemented `From<&String>` for `Cow<str>`, `From<&Vec<T>>` for `Cow<[T]>`,
  `From<Cow<CStr>>` for `CString`, `From<CString>, From<CStr>, From<&CString>`
  for `Cow<CStr>`, `From<OsString>, From<OsStr>, From<&OsString>` for
  `Cow<OsStr>`, `From<&PathBuf>` for `Cow<Path>`, and `From<Cow<Path>>`
  for `PathBuf`.](https://github.com/rust-lang/rust/pull/50170/)
* [Implemented `Shl` and `Shr` for `Wrapping<u128>`
  and `Wrapping<i128>`.](https://github.com/rust-lang/rust/pull/50465/)
* [`DirEntry::metadata` now uses `fstatat` instead of `lstat` when
  possible.](https://github.com/rust-lang/rust/pull/51050/) This can provide up to a 40% speed increase.
* [Improved error messages when using `format!`.](https://github.com/rust-lang/rust/pull/50610/)

[§](#stabilized-apis-67)Stabilized APIs
---------------------------------------

* [`Iterator::step_by`](https://doc.rust-lang.org/std/iter/trait.Iterator.html#method.step_by)
* [`Path::ancestors`](https://doc.rust-lang.org/std/path/struct.Path.html#method.ancestors)
* [`SystemTime::UNIX_EPOCH`](https://doc.rust-lang.org/std/time/struct.SystemTime.html#associatedconstant.UNIX_EPOCH)
* [`alloc::GlobalAlloc`](https://doc.rust-lang.org/std/alloc/trait.GlobalAlloc.html)
* [`alloc::Layout`](https://doc.rust-lang.org/std/alloc/struct.Layout.html)
* [`alloc::LayoutErr`](https://doc.rust-lang.org/std/alloc/struct.LayoutErr.html)
* [`alloc::System`](https://doc.rust-lang.org/std/alloc/struct.System.html)
* [`alloc::alloc`](https://doc.rust-lang.org/std/alloc/fn.alloc.html)
* [`alloc::alloc_zeroed`](https://doc.rust-lang.org/std/alloc/fn.alloc_zeroed.html)
* [`alloc::dealloc`](https://doc.rust-lang.org/std/alloc/fn.dealloc.html)
* [`alloc::realloc`](https://doc.rust-lang.org/std/alloc/fn.realloc.html)
* [`alloc::handle_alloc_error`](https://doc.rust-lang.org/std/alloc/fn.handle_alloc_error.html)
* [`btree_map::Entry::or_default`](https://doc.rust-lang.org/std/collections/btree_map/enum.Entry.html#method.or_default)
* [`fmt::Alignment`](https://doc.rust-lang.org/std/fmt/enum.Alignment.html)
* [`hash_map::Entry::or_default`](https://doc.rust-lang.org/std/collections/hash_map/enum.Entry.html#method.or_default)
* [`iter::repeat_with`](https://doc.rust-lang.org/std/iter/fn.repeat_with.html)
* [`num::NonZeroUsize`](https://doc.rust-lang.org/std/num/struct.NonZeroUsize.html)
* [`num::NonZeroU128`](https://doc.rust-lang.org/std/num/struct.NonZeroU128.html)
* [`num::NonZeroU16`](https://doc.rust-lang.org/std/num/struct.NonZeroU16.html)
* [`num::NonZeroU32`](https://doc.rust-lang.org/std/num/struct.NonZeroU32.html)
* [`num::NonZeroU64`](https://doc.rust-lang.org/std/num/struct.NonZeroU64.html)
* [`num::NonZeroU8`](https://doc.rust-lang.org/std/num/struct.NonZeroU8.html)
* [`ops::RangeBounds`](https://doc.rust-lang.org/std/ops/trait.RangeBounds.html)
* [`slice::SliceIndex`](https://doc.rust-lang.org/std/slice/trait.SliceIndex.html)
* [`slice::from_mut`](https://doc.rust-lang.org/std/slice/fn.from_mut.html)
* [`slice::from_ref`](https://doc.rust-lang.org/stable/std/slice/fn.from_ref.html)
* [`{Any + Send + Sync}::downcast_mut`](https://doc.rust-lang.org/std/any/trait.Any.html#method.downcast_mut-2)
* [`{Any + Send + Sync}::downcast_ref`](https://doc.rust-lang.org/std/any/trait.Any.html#method.downcast_ref-2)
* [`{Any + Send + Sync}::is`](https://doc.rust-lang.org/std/any/trait.Any.html#method.is-2)

[§](#cargo-68)Cargo
-------------------

* [Cargo will now no longer allow you to publish crates with build scripts that
  modify the `src` directory.](https://github.com/rust-lang/cargo/pull/5584/) The `src` directory in a crate should be
  considered to be immutable.

[§](#misc-26)Misc
-----------------

* [The `suggestion_applicability` field in `rustc`’s json output is now
  stable.](https://github.com/rust-lang/rust/pull/50486/) This will allow dev tools to check whether a code suggestion
  would apply to them.

[§](#compatibility-notes-68)Compatibility Notes
-----------------------------------------------

* [Rust will consider trait objects with duplicated constraints to be the same
  type as without the duplicated constraint.](https://github.com/rust-lang/rust/pull/51276/) For example the below code will
  now fail to compile.

  ```
  trait Trait {}

  impl Trait + Send {
      fn test(&self) { println!("one"); } //~ ERROR duplicate definitions with name `test`
  }

  impl Trait + Send + Send {
      fn test(&self) { println!("two"); }
  }
  ```

[§](#version-1272-2018-07-20)Version 1.27.2 (2018-07-20)
========================================================

[§](#compatibility-notes-69)Compatibility Notes
-----------------------------------------------

* The borrow checker was fixed to avoid potential unsoundness when using
  match ergonomics: [#52213](https://github.com/rust-lang/rust/issues/52213).

[§](#version-1271-2018-07-10)Version 1.27.1 (2018-07-10)
========================================================

[§](#security-notes-1)Security Notes
------------------------------------

* rustdoc would execute plugins in the /tmp/rustdoc/plugins directory
  when running, which enabled executing code as some other user on a
  given machine. This release fixes that vulnerability; you can read
  more about this on the [blog](https://blog.rust-lang.org/2018/07/06/security-advisory-for-rustdoc.html). The associated CVE is [CVE-2018-1000622](https://cve.mitre.org/cgi-bin/cvename.cgi?name=%20CVE-2018-1000622).

  Thank you to Red Hat for responsibly disclosing this vulnerability to us.

[§](#compatibility-notes-70)Compatibility Notes
-----------------------------------------------

* The borrow checker was fixed to avoid an additional potential unsoundness when using
  match ergonomics: [#51415](https://github.com/rust-lang/rust/issues/51415), [#49534](https://github.com/rust-lang/rust/issues/49534).

[§](#version-1270-2018-06-21)Version 1.27.0 (2018-06-21)
========================================================

[§](#language-72)Language
-------------------------

* [Removed ‘proc’ from the reserved keywords list.](https://github.com/rust-lang/rust/pull/49699/) This allows `proc` to
  be used as an identifier.
* [The dyn syntax is now available.](https://github.com/rust-lang/rust/pull/49968/) This syntax is equivalent to the
  bare `Trait` syntax, and should make it clearer when being used in tandem with
  `impl Trait` because it is equivalent to the following syntax:
  `&Trait == &dyn Trait`, `&mut Trait == &mut dyn Trait`, and
  `Box<Trait> == Box<dyn Trait>`.
* [Attributes on generic parameters such as types and lifetimes are
  now stable.](https://github.com/rust-lang/rust/pull/48851/) e.g.
  `fn foo<#[lifetime_attr] 'a, #[type_attr] T: 'a>() {}`
* [The `#[must_use]` attribute can now also be used on functions as well as
  types.](https://github.com/rust-lang/rust/pull/48925/) It provides a lint that by default warns users when the
  value returned by a function has not been used.

[§](#compiler-69)Compiler
-------------------------

* [Added the `armv5te-unknown-linux-musleabi` target.](https://github.com/rust-lang/rust/pull/50423/)

[§](#libraries-72)Libraries
---------------------------

* [SIMD (Single Instruction Multiple Data) on x86/x86\_64 is now stable.](https://github.com/rust-lang/rust/pull/49664/)
  This includes [`arch::x86`](https://doc.rust-lang.org/std/arch/x86/index.html) & [`arch::x86_64`](https://doc.rust-lang.org/std/arch/x86_64/index.html) modules which contain
  SIMD intrinsics, a new macro called `is_x86_feature_detected!`, the
  `#[target_feature(enable="")]` attribute, and adding `target_feature = ""` to
  the `cfg` attribute.
* [A lot of methods for `[u8]`, `f32`, and `f64` previously only available in
  std are now available in core.](https://github.com/rust-lang/rust/pull/49896/)
* [The generic `Rhs` type parameter on `ops::{Shl, ShlAssign, Shr}` now defaults
  to `Self`.](https://github.com/rust-lang/rust/pull/49630/)
* [`std::str::replace` now has the `#[must_use]` attribute](https://github.com/rust-lang/rust/pull/50177/) to clarify
  that the operation isn’t done in place.
* [`Clone::clone`, `Iterator::collect`, and `ToOwned::to_owned` now have
  the `#[must_use]` attribute](https://github.com/rust-lang/rust/pull/49533/) to warn about unused potentially
  expensive allocations.

[§](#stabilized-apis-68)Stabilized APIs
---------------------------------------

* [`DoubleEndedIterator::rfind`](https://doc.rust-lang.org/std/iter/trait.DoubleEndedIterator.html#method.rfind)
* [`DoubleEndedIterator::rfold`](https://doc.rust-lang.org/std/iter/trait.DoubleEndedIterator.html#method.rfold)
* [`DoubleEndedIterator::try_rfold`](https://doc.rust-lang.org/std/iter/trait.DoubleEndedIterator.html#method.try_rfold)
* [`Duration::from_micros`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.from_micros)
* [`Duration::from_nanos`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.from_nanos)
* [`Duration::subsec_micros`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.subsec_micros)
* [`Duration::subsec_millis`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.subsec_millis)
* [`HashMap::remove_entry`](https://doc.rust-lang.org/std/collections/struct.HashMap.html#method.remove_entry)
* [`Iterator::try_fold`](https://doc.rust-lang.org/std/iter/trait.Iterator.html#method.try_fold)
* [`Iterator::try_for_each`](https://doc.rust-lang.org/std/iter/trait.Iterator.html#method.try_for_each)
* [`NonNull::cast`](https://doc.rust-lang.org/std/ptr/struct.NonNull.html#method.cast)
* [`Option::filter`](https://doc.rust-lang.org/std/option/enum.Option.html#method.filter)
* [`String::replace_range`](https://doc.rust-lang.org/std/string/struct.String.html#method.replace_range)
* [`Take::set_limit`](https://doc.rust-lang.org/std/io/struct.Take.html#method.set_limit)
* [`hint::unreachable_unchecked`](https://doc.rust-lang.org/std/hint/fn.unreachable_unchecked.html)
* [`os::unix::process::parent_id`](https://doc.rust-lang.org/std/os/unix/process/fn.parent_id.html)
* [`ptr::swap_nonoverlapping`](https://doc.rust-lang.org/std/ptr/fn.swap_nonoverlapping.html)
* [`slice::rsplit_mut`](https://doc.rust-lang.org/std/primitive.slice.html#method.rsplit_mut)
* [`slice::rsplit`](https://doc.rust-lang.org/std/primitive.slice.html#method.rsplit)
* [`slice::swap_with_slice`](https://doc.rust-lang.org/std/primitive.slice.html#method.swap_with_slice)

[§](#cargo-69)Cargo
-------------------

* [`cargo-metadata` now includes `authors`, `categories`, `keywords`,
  `readme`, and `repository` fields.](https://github.com/rust-lang/cargo/pull/5386/)
* [`cargo-metadata` now includes a package’s `metadata` table.](https://github.com/rust-lang/cargo/pull/5360/)
* [Added the `--target-dir` optional argument.](https://github.com/rust-lang/cargo/pull/5393/) This allows you to specify
  a different directory than `target` for placing compilation artifacts.
* [Cargo will be adding automatic target inference for binaries, benchmarks,
  examples, and tests in the Rust 2018 edition.](https://github.com/rust-lang/cargo/pull/5335/) If your project specifies
  specific targets, e.g. using `[[bin]]`, and have other binaries in locations
  where cargo would infer a binary, Cargo will produce a warning. You can
  disable this feature ahead of time by setting any of the following to false:
  `autobins`, `autobenches`, `autoexamples`, `autotests`.
* [Cargo will now cache compiler information.](https://github.com/rust-lang/cargo/pull/5359/) This can be disabled by
  setting `CARGO_CACHE_RUSTC_INFO=0` in your environment.

[§](#misc-27)Misc
-----------------

* [Added “The Rustc book” into the official documentation.](https://github.com/rust-lang/rust/pull/49707/)
  [“The Rustc book”](https://doc.rust-lang.org/rustc) documents and teaches how to use the rustc compiler.
* [All books available on `doc.rust-lang.org` are now searchable.](https://github.com/rust-lang/rust/pull/49623/)

[§](#compatibility-notes-71)Compatibility Notes
-----------------------------------------------

* [Calling a `CharExt` or `StrExt` method directly on core will no longer
  work.](https://github.com/rust-lang/rust/pull/49896/) e.g. `::core::prelude::v1::StrExt::is_empty("")` will not
  compile, `"".is_empty()` will still compile.
* [`Debug` output on `atomic::{AtomicBool, AtomicIsize, AtomicPtr, AtomicUsize}`
  will only print the inner type.](https://github.com/rust-lang/rust/pull/48553/) E.g.
  `print!("{:?}", AtomicBool::new(true))` will print `true`,
  not `AtomicBool(true)`.
* [The maximum number for `repr(align(N))` is now 2²⁹.](https://github.com/rust-lang/rust/pull/50378/) Previously you
  could enter higher numbers but they were not supported by LLVM. Up to 512MB
  alignment should cover all use cases.
* The `.description()` method on the `std::error::Error` trait
  [has been soft-deprecated](https://github.com/rust-lang/rust/pull/50163). It is no longer required to implement it.

[§](#version-1262-2018-06-05)Version 1.26.2 (2018-06-05)
========================================================

[§](#compatibility-notes-72)Compatibility Notes
-----------------------------------------------

* [The borrow checker was fixed to avoid unsoundness when using match ergonomics.](https://github.com/rust-lang/rust/issues/51117)

[§](#version-1261-2018-05-29)Version 1.26.1 (2018-05-29)
========================================================

[§](#tools)Tools
----------------

* [RLS now works on Windows.](https://github.com/rust-lang/rust/issues/50646)
* [Rustfmt stopped badly formatting text in some cases.](https://github.com/rust-lang-nursery/rustfmt/issues/2695)

[§](#compatibility-notes-73)Compatibility Notes
-----------------------------------------------

* [`fn main() -> impl Trait` no longer works for non-Termination
  trait.](https://github.com/rust-lang/rust/pull/50656)
  This reverts an accidental stabilization.
* [`NaN > NaN` no longer returns true in const-fn contexts.](https://github.com/rust-lang/rust/pull/50812)
* [Prohibit using turbofish for `impl Trait` in method arguments.](https://github.com/rust-lang/rust/issues/50950)

[§](#version-1260-2018-05-10)Version 1.26.0 (2018-05-10)
========================================================

[§](#language-73)Language
-------------------------

* [Closures now implement `Copy` and/or `Clone` if all captured variables
  implement either or both traits.](https://github.com/rust-lang/rust/pull/49299)
* [The inclusive range syntax e.g. `for x in 0..=10` is now stable.](https://github.com/rust-lang/rust/pull/47813)
* [The `'_` lifetime is now stable. The underscore lifetime can be used anywhere a
  lifetime can be elided.](https://github.com/rust-lang/rust/pull/49458)
* [`impl Trait` is now stable allowing you to have abstract types in returns
  or in function parameters.](https://github.com/rust-lang/rust/pull/49255) E.g. `fn foo() -> impl Iterator<Item=u8>` or
  `fn open(path: impl AsRef<Path>)`.
* [Pattern matching will now automatically apply dereferences.](https://github.com/rust-lang/rust/pull/49394)
* [128-bit integers in the form of `u128` and `i128` are now stable.](https://github.com/rust-lang/rust/pull/49101)
* [`main` can now return `Result<(), E: Debug>`](https://github.com/rust-lang/rust/pull/49162) in addition to `()`.
* [A lot of operations are now available in a const context.](https://github.com/rust-lang/rust/pull/46882) E.g. You
  can now index into constant arrays, reference and dereference into constants,
  and use tuple struct constructors.
* [Fixed entry slice patterns are now stable.](https://github.com/rust-lang/rust/pull/48516) E.g.

  ```
  let points = [1, 2, 3, 4];
  match points {
      [1, 2, 3, 4] => println!("All points were sequential."),
      _ => println!("Not all points were sequential."),
  }
  ```

[§](#compiler-70)Compiler
-------------------------

* [LLD is now used as the default linker for `wasm32-unknown-unknown`.](https://github.com/rust-lang/rust/pull/48125)
* [Fixed exponential projection complexity on nested types.](https://github.com/rust-lang/rust/pull/48296)
  This can provide up to a ~12% reduction in compile times for certain crates.
* [Added the `--remap-path-prefix` option to rustc.](https://github.com/rust-lang/rust/pull/48359) Allowing you
  to remap path prefixes outputted by the compiler.
* [Added `powerpc-unknown-netbsd` target.](https://github.com/rust-lang/rust/pull/48281)

[§](#libraries-73)Libraries
---------------------------

* [Implemented `From<u16> for usize` & `From<{u8, i16}> for isize`.](https://github.com/rust-lang/rust/pull/49305)
* [Added hexadecimal formatting for integers with fmt::Debug](https://github.com/rust-lang/rust/pull/48978)
  e.g. `assert!(format!("{:02x?}", b"Foo\0") == "[46, 6f, 6f, 00]")`
* [Implemented `Default, Hash` for `cmp::Reverse`.](https://github.com/rust-lang/rust/pull/48628)
* [Optimized `str::repeat` being 8x faster in large cases.](https://github.com/rust-lang/rust/pull/48657)
* [`ascii::escape_default` is now available in libcore.](https://github.com/rust-lang/rust/pull/48735)
* [Trailing commas are now supported in std and core macros.](https://github.com/rust-lang/rust/pull/48056)
* [Implemented `Copy, Clone` for `cmp::Reverse`](https://github.com/rust-lang/rust/pull/47379)
* [Implemented `Clone` for `char::{ToLowercase, ToUppercase}`.](https://github.com/rust-lang/rust/pull/48629)

[§](#stabilized-apis-69)Stabilized APIs
---------------------------------------

* [`*const T::add`](https://doc.rust-lang.org/std/primitive.pointer.html#method.add)
* [`*const T::copy_to_nonoverlapping`](https://doc.rust-lang.org/std/primitive.pointer.html#method.copy_to_nonoverlapping)
* [`*const T::copy_to`](https://doc.rust-lang.org/std/primitive.pointer.html#method.copy_to)
* [`*const T::read_unaligned`](https://doc.rust-lang.org/std/primitive.pointer.html#method.read_unaligned)
* [`*const T::read_volatile`](https://doc.rust-lang.org/std/primitive.pointer.html#method.read_volatile)
* [`*const T::read`](https://doc.rust-lang.org/std/primitive.pointer.html#method.read)
* [`*const T::sub`](https://doc.rust-lang.org/std/primitive.pointer.html#method.sub)
* [`*const T::wrapping_add`](https://doc.rust-lang.org/std/primitive.pointer.html#method.wrapping_add)
* [`*const T::wrapping_sub`](https://doc.rust-lang.org/std/primitive.pointer.html#method.wrapping_sub)
* [`*mut T::add`](https://doc.rust-lang.org/std/primitive.pointer.html#method.add-1)
* [`*mut T::copy_to_nonoverlapping`](https://doc.rust-lang.org/std/primitive.pointer.html#method.copy_to_nonoverlapping-1)
* [`*mut T::copy_to`](https://doc.rust-lang.org/std/primitive.pointer.html#method.copy_to-1)
* [`*mut T::read_unaligned`](https://doc.rust-lang.org/std/primitive.pointer.html#method.read_unaligned-1)
* [`*mut T::read_volatile`](https://doc.rust-lang.org/std/primitive.pointer.html#method.read_volatile-1)
* [`*mut T::read`](https://doc.rust-lang.org/std/primitive.pointer.html#method.read-1)
* [`*mut T::replace`](https://doc.rust-lang.org/std/primitive.pointer.html#method.replace)
* [`*mut T::sub`](https://doc.rust-lang.org/std/primitive.pointer.html#method.sub-1)
* [`*mut T::swap`](https://doc.rust-lang.org/std/primitive.pointer.html#method.swap)
* [`*mut T::wrapping_add`](https://doc.rust-lang.org/std/primitive.pointer.html#method.wrapping_add-1)
* [`*mut T::wrapping_sub`](https://doc.rust-lang.org/std/primitive.pointer.html#method.wrapping_sub-1)
* [`*mut T::write_bytes`](https://doc.rust-lang.org/std/primitive.pointer.html#method.write_bytes)
* [`*mut T::write_unaligned`](https://doc.rust-lang.org/std/primitive.pointer.html#method.write_unaligned)
* [`*mut T::write_volatile`](https://doc.rust-lang.org/std/primitive.pointer.html#method.write_volatile)
* [`*mut T::write`](https://doc.rust-lang.org/std/primitive.pointer.html#method.write)
* [`Box::leak`](https://doc.rust-lang.org/std/boxed/struct.Box.html#method.leak)
* [`FromUtf8Error::as_bytes`](https://doc.rust-lang.org/std/string/struct.FromUtf8Error.html#method.as_bytes)
* [`LocalKey::try_with`](https://doc.rust-lang.org/std/thread/struct.LocalKey.html#method.try_with)
* [`Option::cloned`](https://doc.rust-lang.org/std/option/enum.Option.html#method.cloned)
* [`btree_map::Entry::and_modify`](https://doc.rust-lang.org/std/collections/btree_map/enum.Entry.html#method.and_modify)
* [`fs::read_to_string`](https://doc.rust-lang.org/std/fs/fn.read_to_string.html)
* [`fs::read`](https://doc.rust-lang.org/std/fs/fn.read.html)
* [`fs::write`](https://doc.rust-lang.org/std/fs/fn.write.html)
* [`hash_map::Entry::and_modify`](https://doc.rust-lang.org/std/collections/hash_map/enum.Entry.html#method.and_modify)
* [`iter::FusedIterator`](https://doc.rust-lang.org/std/iter/trait.FusedIterator.html)
* [`ops::RangeInclusive`](https://doc.rust-lang.org/std/ops/struct.RangeInclusive.html)
* [`ops::RangeToInclusive`](https://doc.rust-lang.org/std/ops/struct.RangeToInclusive.html)
* [`process::id`](https://doc.rust-lang.org/std/process/fn.id.html)
* [`slice::rotate_left`](https://doc.rust-lang.org/std/primitive.slice.html#method.rotate_left)
* [`slice::rotate_right`](https://doc.rust-lang.org/std/primitive.slice.html#method.rotate_right)
* [`String::retain`](https://doc.rust-lang.org/std/string/struct.String.html#method.retain)

[§](#cargo-70)Cargo
-------------------

* [Cargo will now output path to custom commands when `-v` is
  passed with `--list`](https://github.com/rust-lang/cargo/pull/5041)
* [The Cargo binary version is now the same as the Rust version](https://github.com/rust-lang/cargo/pull/5083)

[§](#misc-28)Misc
-----------------

* [The second edition of “The Rust Programming Language” book is now recommended
  over the first.](https://github.com/rust-lang/rust/pull/48404)

[§](#compatibility-notes-74)Compatibility Notes
-----------------------------------------------

* [aliasing a `Fn` trait as `dyn` no longer works.](https://github.com/rust-lang/rust/pull/48481) E.g. the following
  syntax is now invalid.

  ```
  use std::ops::Fn as dyn;
  fn g(_: Box<dyn(std::fmt::Debug)>) {}
  ```
* [The result of dereferences are no longer promoted to `'static`.](https://github.com/rust-lang/rust/pull/47408)
  e.g.

  ```
  fn main() {
      const PAIR: &(i32, i32) = &(0, 1);
      let _reversed_pair: &'static _ = &(PAIR.1, PAIR.0); // Doesn't work
  }
  ```
* [Deprecate `AsciiExt` trait in favor of inherent methods.](https://github.com/rust-lang/rust/pull/49109)
* [`".e0"` will now no longer parse as `0.0` and will instead cause
  an error.](https://github.com/rust-lang/rust/pull/48235)
* [Removed hoedown from rustdoc.](https://github.com/rust-lang/rust/pull/48274)
* [Bounds on higher-kinded lifetimes a hard error.](https://github.com/rust-lang/rust/pull/48326)

[§](#version-1250-2018-03-29)Version 1.25.0 (2018-03-29)
========================================================

[§](#language-74)Language
-------------------------

* [The `#[repr(align(x))]` attribute is now stable.](https://github.com/rust-lang/rust/pull/47006) [RFC 1358](https://github.com/rust-lang/rfcs/pull/1358)
* [You can now use nested groups of imports.](https://github.com/rust-lang/rust/pull/47948)
  e.g. `use std::{fs::File, io::Read, path::{Path, PathBuf}};`
* [You can now have `|` at the start of a match arm.](https://github.com/rust-lang/rust/pull/47947) e.g.

```
enum Foo { A, B, C }

fn main() {
    let x = Foo::A;
    match x {
        | Foo::A
        | Foo::B => println!("AB"),
        | Foo::C => println!("C"),
    }
}
```

[§](#compiler-71)Compiler
-------------------------

* [Upgraded to LLVM 6.](https://github.com/rust-lang/rust/pull/47828)
* [Added `-C lto=val` option.](https://github.com/rust-lang/rust/pull/47521)
* [Added `i586-unknown-linux-musl` target](https://github.com/rust-lang/rust/pull/47282)

[§](#libraries-74)Libraries
---------------------------

* [Impl Send for `process::Command` on Unix.](https://github.com/rust-lang/rust/pull/47760)
* [Impl PartialEq and Eq for `ParseCharError`.](https://github.com/rust-lang/rust/pull/47790)
* [`UnsafeCell::into_inner` is now safe.](https://github.com/rust-lang/rust/pull/47204)
* [Implement libstd for CloudABI.](https://github.com/rust-lang/rust/pull/47268)
* [`Float::{from_bits, to_bits}` is now available in libcore.](https://github.com/rust-lang/rust/pull/46931)
* [Implement `AsRef<Path>` for Component](https://github.com/rust-lang/rust/pull/46985)
* [Implemented `Write` for `Cursor<&mut Vec<u8>>`](https://github.com/rust-lang/rust/pull/46830)
* [Moved `Duration` to libcore.](https://github.com/rust-lang/rust/pull/46666)

[§](#stabilized-apis-70)Stabilized APIs
---------------------------------------

* [`Location::column`](https://doc.rust-lang.org/std/panic/struct.Location.html#method.column)
* [`ptr::NonNull`](https://doc.rust-lang.org/std/ptr/struct.NonNull.html)

The following functions can now be used in a constant expression.
eg. `static MINUTE: Duration = Duration::from_secs(60);`

* [`Duration::new`](https://github.com/rust-lang/rust/pull/47300)
* [`Duration::from_secs`](https://github.com/rust-lang/rust/pull/47300)
* [`Duration::from_millis`](https://github.com/rust-lang/rust/pull/47300)

[§](#cargo-71)Cargo
-------------------

* [`cargo new` no longer removes `rust` or `rs` prefixes/suffixes.](https://github.com/rust-lang/cargo/pull/5013)
* [`cargo new` now defaults to creating a binary crate, instead of a
  library crate.](https://github.com/rust-lang/cargo/pull/5029)

[§](#misc-29)Misc
-----------------

* [Rust by example is now shipped with new releases](https://github.com/rust-lang/rust/pull/46196)

[§](#compatibility-notes-75)Compatibility Notes
-----------------------------------------------

* [Deprecated `net::lookup_host`.](https://github.com/rust-lang/rust/pull/47510)
* [`rustdoc` has switched to pulldown as the default markdown renderer.](https://github.com/rust-lang/rust/pull/47398)
* The borrow checker was sometimes incorrectly permitting overlapping borrows
  around indexing operations (see [#47349](https://github.com/rust-lang/rust/pull/47349)). This has been fixed (which also
  enabled some correct code that used to cause errors (e.g. [#33903](https://github.com/rust-lang/rust/pull/33903) and [#46095](https://github.com/rust-lang/rust/pull/46095)).
* [Removed deprecated unstable attribute `#[simd]`.](https://github.com/rust-lang/rust/pull/47251)

[§](#version-1241-2018-03-01)Version 1.24.1 (2018-03-01)
========================================================

* [Do not abort when unwinding through FFI](https://github.com/rust-lang/rust/issues/48251)
* [Emit UTF-16 files for linker arguments on Windows](https://github.com/rust-lang/rust/issues/48318)
* [Make the error index generator work again](https://github.com/rust-lang/rust/issues/48308)
* [Cargo will warn on Windows 7 if an update is needed](https://github.com/rust-lang/cargo/pull/5069).

[§](#version-1240-2018-02-15)Version 1.24.0 (2018-02-15)
========================================================

[§](#language-75)Language
-------------------------

* [External `sysv64` ffi is now available.](https://github.com/rust-lang/rust/pull/46528)
  eg. `extern "sysv64" fn foo () {}`

[§](#compiler-72)Compiler
-------------------------

* [rustc now uses 16 codegen units by default for release builds.](https://github.com/rust-lang/rust/pull/46910)
  For the fastest builds, utilize `codegen-units=1`.
* [Added `armv4t-unknown-linux-gnueabi` target.](https://github.com/rust-lang/rust/pull/47018)
* [Add `aarch64-unknown-openbsd` support](https://github.com/rust-lang/rust/pull/46760)

[§](#libraries-75)Libraries
---------------------------

* [`str::find::<char>` now uses memchr.](https://github.com/rust-lang/rust/pull/46735) This should lead to a 10x
  improvement in performance in the majority of cases.
* [`OsStr`’s `Debug` implementation is now lossless and consistent
  with Windows.](https://github.com/rust-lang/rust/pull/46798)
* [`time::{SystemTime, Instant}` now implement `Hash`.](https://github.com/rust-lang/rust/pull/46828)
* [impl `From<bool>` for `AtomicBool`](https://github.com/rust-lang/rust/pull/46293)
* [impl `From<{CString, &CStr}>` for `{Arc<CStr>, Rc<CStr>}`](https://github.com/rust-lang/rust/pull/45990)
* [impl `From<{OsString, &OsStr}>` for `{Arc<OsStr>, Rc<OsStr>}`](https://github.com/rust-lang/rust/pull/45990)
* [impl `From<{PathBuf, &Path}>` for `{Arc<Path>, Rc<Path>}`](https://github.com/rust-lang/rust/pull/45990)
* [float::from\_bits now just uses transmute.](https://github.com/rust-lang/rust/pull/46012) This provides
  some optimisations from LLVM.
* [Copied `AsciiExt` methods onto `char`](https://github.com/rust-lang/rust/pull/46077)
* [Remove `T: Sized` requirement on `ptr::is_null()`](https://github.com/rust-lang/rust/pull/46094)
* [impl `From<RecvError>` for `{TryRecvError, RecvTimeoutError}`](https://github.com/rust-lang/rust/pull/45506)
* [Optimised `f32::{min, max}` to generate more efficient x86 assembly](https://github.com/rust-lang/rust/pull/47080)
* [`[u8]::contains` now uses memchr which provides a 3x speed improvement](https://github.com/rust-lang/rust/pull/46713)

[§](#stabilized-apis-71)Stabilized APIs
---------------------------------------

* [`RefCell::replace`](https://doc.rust-lang.org/std/cell/struct.RefCell.html#method.replace)
* [`RefCell::swap`](https://doc.rust-lang.org/std/cell/struct.RefCell.html#method.swap)
* [`atomic::spin_loop_hint`](https://doc.rust-lang.org/std/sync/atomic/fn.spin_loop_hint.html)

The following functions can now be used in a constant expression.
eg. `let buffer: [u8; size_of::<usize>()];`, `static COUNTER: AtomicUsize = AtomicUsize::new(1);`

* [`AtomicBool::new`](https://github.com/rust-lang/rust/pull/46287)
* [`AtomicUsize::new`](https://github.com/rust-lang/rust/pull/46287)
* [`AtomicIsize::new`](https://github.com/rust-lang/rust/pull/46287)
* [`AtomicPtr::new`](https://github.com/rust-lang/rust/pull/46287)
* [`Cell::new`](https://github.com/rust-lang/rust/pull/46287)
* [`{integer}::min_value`](https://github.com/rust-lang/rust/pull/46287)
* [`{integer}::max_value`](https://github.com/rust-lang/rust/pull/46287)
* [`mem::size_of`](https://github.com/rust-lang/rust/pull/46287)
* [`mem::align_of`](https://github.com/rust-lang/rust/pull/46287)
* [`ptr::null`](https://github.com/rust-lang/rust/pull/46287)
* [`ptr::null_mut`](https://github.com/rust-lang/rust/pull/46287)
* [`RefCell::new`](https://github.com/rust-lang/rust/pull/46287)
* [`UnsafeCell::new`](https://github.com/rust-lang/rust/pull/46287)

[§](#cargo-72)Cargo
-------------------

* [Added a `workspace.default-members` config that
  overrides implied `--all` in virtual workspaces.](https://github.com/rust-lang/cargo/pull/4743)
* [Enable incremental by default on development builds.](https://github.com/rust-lang/cargo/pull/4817) Also added
  configuration keys to `Cargo.toml` and `.cargo/config` to disable on a
  per-project or global basis respectively.

[§](#misc-30)Misc
-----------------

[§](#compatibility-notes-76)Compatibility Notes
-----------------------------------------------

* [Floating point types `Debug` impl now always prints a decimal point.](https://github.com/rust-lang/rust/pull/46831)
* [`Ipv6Addr` now rejects superfluous `::`’s in IPv6 addresses](https://github.com/rust-lang/rust/pull/46671) This is
  in accordance with IETF RFC 4291 §2.2.
* [Unwinding will no longer go past FFI boundaries, and will instead abort.](https://github.com/rust-lang/rust/pull/46833)
* [`Formatter::flags` method is now deprecated.](https://github.com/rust-lang/rust/pull/46284) The `sign_plus`,
  `sign_minus`, `alternate`, and `sign_aware_zero_pad` should be used instead.
* [Leading zeros in tuple struct members is now an error](https://github.com/rust-lang/rust/pull/47084)
* [`column!()` macro is one-based instead of zero-based](https://github.com/rust-lang/rust/pull/46977)
* [`fmt::Arguments` can no longer be shared across threads](https://github.com/rust-lang/rust/pull/45198)
* [Access to `#[repr(packed)]` struct fields is now unsafe](https://github.com/rust-lang/rust/pull/44884)
* [Cargo sets a different working directory for the compiler](https://github.com/rust-lang/cargo/pull/4788)

[§](#version-1230-2018-01-04)Version 1.23.0 (2018-01-04)
========================================================

[§](#language-76)Language
-------------------------

* [Arbitrary `auto` traits are now permitted in trait objects.](https://github.com/rust-lang/rust/pull/45772)
* [rustc now uses subtyping on the left hand side of binary operations.](https://github.com/rust-lang/rust/pull/45435)
  Which should fix some confusing errors in some operations.

[§](#compiler-73)Compiler
-------------------------

* [Enabled `TrapUnreachable` in LLVM which should mitigate the impact of
  undefined behavior.](https://github.com/rust-lang/rust/pull/45920)
* [rustc now suggests renaming import if names clash.](https://github.com/rust-lang/rust/pull/45660)
* [Display errors/warnings correctly when there are zero-width or
  wide characters.](https://github.com/rust-lang/rust/pull/45711)
* [rustc now avoids unnecessary copies of arguments that are
  simple bindings](https://github.com/rust-lang/rust/pull/45380) This should improve memory usage on average by 5-10%.
* [Updated musl used to build musl rustc to 1.1.17](https://github.com/rust-lang/rust/pull/45393)

[§](#libraries-76)Libraries
---------------------------

* [Allow a trailing comma in `assert_eq/ne` macro](https://github.com/rust-lang/rust/pull/45887)
* [Implement Hash for raw pointers to unsized types](https://github.com/rust-lang/rust/pull/45483)
* [impl `From<*mut T>` for `AtomicPtr<T>`](https://github.com/rust-lang/rust/pull/45610)
* [impl `From<usize/isize>` for `AtomicUsize/AtomicIsize`.](https://github.com/rust-lang/rust/pull/45610)
* [Removed the `T: Sync` requirement for `RwLock<T>: Send`](https://github.com/rust-lang/rust/pull/45267)
* [Removed `T: Sized` requirement for `{<*const T>, <*mut T>}::as_ref`
  and `<*mut T>::as_mut`](https://github.com/rust-lang/rust/pull/44932)
* [Optimized `Thread::{park, unpark}` implementation](https://github.com/rust-lang/rust/pull/45524)
* [Improved `SliceExt::binary_search` performance.](https://github.com/rust-lang/rust/pull/45333)
* [impl `FromIterator<()>` for `()`](https://github.com/rust-lang/rust/pull/45379)
* [Copied `AsciiExt` trait methods to primitive types.](https://github.com/rust-lang/rust/pull/44042) Use of `AsciiExt`
  is now deprecated.

[§](#stabilized-apis-72)Stabilized APIs
---------------------------------------

[§](#cargo-73)Cargo
-------------------

* [Cargo now supports uninstallation of multiple packages](https://github.com/rust-lang/cargo/pull/4561)
  eg. `cargo uninstall foo bar` uninstalls `foo` and `bar`.
* [Added unit test checking to `cargo check`](https://github.com/rust-lang/cargo/pull/4592)
* [Cargo now lets you install a specific version
  using `cargo install --version`](https://github.com/rust-lang/cargo/pull/4637)

[§](#misc-31)Misc
-----------------

* [Releases now ship with the Cargo book documentation.](https://github.com/rust-lang/rust/pull/45692)
* [rustdoc now prints rendering warnings on every run.](https://github.com/rust-lang/rust/pull/45324)

[§](#compatibility-notes-77)Compatibility Notes
-----------------------------------------------

* [Changes have been made to type equality to make it more correct,
  in rare cases this could break some code.](https://github.com/rust-lang/rust/pull/45853) [Tracking issue for
  further information](https://github.com/rust-lang/rust/issues/45852)
* [`char::escape_debug` now uses Unicode 10 over 9.](https://github.com/rust-lang/rust/pull/45571)
* [Upgraded Android SDK to 27, and NDK to r15c.](https://github.com/rust-lang/rust/pull/45580) This drops support for
  Android 9, the minimum supported version is Android 14.
* [Bumped the minimum LLVM to 3.9](https://github.com/rust-lang/rust/pull/45326)

[§](#version-1221-2017-11-22)Version 1.22.1 (2017-11-22)
========================================================

* [Update Cargo to fix an issue with macOS 10.13 “High Sierra”](https://github.com/rust-lang/rust/pull/46183)

[§](#version-1220-2017-11-22)Version 1.22.0 (2017-11-22)
========================================================

[§](#language-77)Language
-------------------------

* [`non_snake_case` lint now allows extern no-mangle functions](https://github.com/rust-lang/rust/pull/44966)
* [Now accepts underscores in unicode escapes](https://github.com/rust-lang/rust/pull/43716)
* [`T op= &T` now works for numeric types.](https://github.com/rust-lang/rust/pull/44287) eg. `let mut x = 2; x += &8;`
* [types that impl `Drop` are now allowed in `const` and `static` types](https://github.com/rust-lang/rust/pull/44456)

[§](#compiler-74)Compiler
-------------------------

* [rustc now defaults to having 16 codegen units at debug on supported platforms.](https://github.com/rust-lang/rust/pull/45064)
* [rustc will no longer inline in codegen units when compiling for debug](https://github.com/rust-lang/rust/pull/45075)
  This should decrease compile times for debug builds.
* [strict memory alignment now enabled on ARMv6](https://github.com/rust-lang/rust/pull/45094)
* [Remove support for the PNaCl target `le32-unknown-nacl`](https://github.com/rust-lang/rust/pull/45041)

[§](#libraries-77)Libraries
---------------------------

* [Allow atomic operations up to 32 bits
  on `armv5te_unknown_linux_gnueabi`](https://github.com/rust-lang/rust/pull/44978)
* [`Box<Error>` now impls `From<Cow<str>>`](https://github.com/rust-lang/rust/pull/44466)
* [`std::mem::Discriminant` is now guaranteed to be `Send + Sync`](https://github.com/rust-lang/rust/pull/45095)
* [`fs::copy` now returns the length of the main stream on NTFS.](https://github.com/rust-lang/rust/pull/44895)
* [Properly detect overflow in `Instant += Duration`.](https://github.com/rust-lang/rust/pull/44220)
* [impl `Hasher` for `{&mut Hasher, Box<Hasher>}`](https://github.com/rust-lang/rust/pull/44015)
* [impl `fmt::Debug` for `SplitWhitespace`.](https://github.com/rust-lang/rust/pull/44303)
* [`Option<T>` now impls `Try`](https://github.com/rust-lang/rust/pull/42526) This allows for using `?` with `Option` types.

[§](#stabilized-apis-73)Stabilized APIs
---------------------------------------

[§](#cargo-74)Cargo
-------------------

* [Cargo will now build multi file examples in subdirectories of the `examples`
  folder that have a `main.rs` file.](https://github.com/rust-lang/cargo/pull/4496)
* [Changed `[root]` to `[package]` in `Cargo.lock`](https://github.com/rust-lang/cargo/pull/4571) Packages with
  the old format will continue to work and can be updated with `cargo update`.
* [Now supports vendoring git repositories](https://github.com/rust-lang/cargo/pull/3992)

[§](#misc-32)Misc
-----------------

* [`libbacktrace` is now available on Apple platforms.](https://github.com/rust-lang/rust/pull/44251)
* [Stabilised the `compile_fail` attribute for code fences in doc-comments.](https://github.com/rust-lang/rust/pull/43949)
  This now lets you specify that a given code example will fail to compile.

[§](#compatibility-notes-78)Compatibility Notes
-----------------------------------------------

* [The minimum Android version that rustc can build for has been bumped
  to `4.0` from `2.3`](https://github.com/rust-lang/rust/pull/45656)
* [Allowing `T op= &T` for numeric types has broken some type
  inference cases](https://github.com/rust-lang/rust/issues/45480)

[§](#version-1210-2017-10-12)Version 1.21.0 (2017-10-12)
========================================================

[§](#language-78)Language
-------------------------

* [You can now use static references for literals.](https://github.com/rust-lang/rust/pull/43838)
  Example:

  ```
  fn main() {
      let x: &'static u32 = &0;
  }
  ```
* [Relaxed path syntax. Optional `::` before `<` is now allowed in all contexts.](https://github.com/rust-lang/rust/pull/43540)
  Example:

  ```
  my_macro!(Vec<i32>::new); // Always worked
  my_macro!(Vec::<i32>::new); // Now works
  ```

[§](#compiler-75)Compiler
-------------------------

* [Upgraded jemalloc to 4.5.0](https://github.com/rust-lang/rust/pull/43911)
* [Enabled unwinding panics on Redox](https://github.com/rust-lang/rust/pull/43917)
* [Now runs LLVM in parallel during translation phase.](https://github.com/rust-lang/rust/pull/43506)
  This should reduce peak memory usage.

[§](#libraries-78)Libraries
---------------------------

* [Generate builtin impls for `Clone` for all arrays and tuples that
  are `T: Clone`](https://github.com/rust-lang/rust/pull/43690)
* [`Stdin`, `Stdout`, and `Stderr` now implement `AsRawFd`.](https://github.com/rust-lang/rust/pull/43459)
* [`Rc` and `Arc` now implement `From<&[T]> where T: Clone`, `From<str>`,
  `From<String>`, `From<Box<T>> where T: ?Sized`, and `From<Vec<T>>`.](https://github.com/rust-lang/rust/pull/42565)

[§](#stabilized-apis-74)Stabilized APIs
---------------------------------------

[`std::mem::discriminant`](https://doc.rust-lang.org/std/mem/fn.discriminant.html)

[§](#cargo-75)Cargo
-------------------

* [You can now call `cargo install` with multiple package names](https://github.com/rust-lang/cargo/pull/4216)
* [Cargo commands inside a virtual workspace will now implicitly
  pass `--all`](https://github.com/rust-lang/cargo/pull/4335)
* [Added a `[patch]` section to `Cargo.toml` to handle
  prepublication dependencies](https://github.com/rust-lang/cargo/pull/4123) [RFC 1969](https://github.com/rust-lang/rfcs/pull/1969)
* [`include` & `exclude` fields in `Cargo.toml` now accept gitignore
  like patterns](https://github.com/rust-lang/cargo/pull/4270)
* [Added the `--all-targets` option](https://github.com/rust-lang/cargo/pull/4400)
* [Using required dependencies as a feature is now deprecated and emits
  a warning](https://github.com/rust-lang/cargo/pull/4364)

[§](#misc-33)Misc
-----------------

* [Cargo docs are moving](https://github.com/rust-lang/rust/pull/43916)
  to [doc.rust-lang.org/cargo](https://doc.rust-lang.org/cargo)
* [The rustdoc book is now available](https://github.com/rust-lang/rust/pull/43863)
  at [doc.rust-lang.org/rustdoc](https://doc.rust-lang.org/rustdoc)
* [Added a preview of RLS has been made available through rustup](https://github.com/rust-lang/rust/pull/44204)
  Install with `rustup component add rls-preview`
* [`std::os` documentation for Unix, Linux, and Windows now appears on doc.rust-lang.org](https://github.com/rust-lang/rust/pull/43348)
  Previously only showed `std::os::unix`.

[§](#compatibility-notes-79)Compatibility Notes
-----------------------------------------------

* [Changes in method matching against higher-ranked types](https://github.com/rust-lang/rust/pull/43880) This may cause
  breakage in subtyping corner cases. [A more in-depth explanation is available.](https://github.com/rust-lang/rust/issues/44224#issuecomment-330058902)
* [rustc’s JSON error output’s byte position start at top of file.](https://github.com/rust-lang/rust/pull/42973)
  Was previously relative to the rustc’s internal `CodeMap` struct which
  required the unstable library `libsyntax` to correctly use.
* [`unused_results` lint no longer ignores booleans](https://github.com/rust-lang/rust/pull/43728)

[§](#version-1200-2017-08-31)Version 1.20.0 (2017-08-31)
========================================================

[§](#language-79)Language
-------------------------

* [Associated constants are now stabilised.](https://github.com/rust-lang/rust/pull/42809)
* [A lot of macro bugs are now fixed.](https://github.com/rust-lang/rust/pull/42913)

[§](#compiler-76)Compiler
-------------------------

* [Struct fields are now properly coerced to the expected field type.](https://github.com/rust-lang/rust/pull/42807)
* [Enabled wasm LLVM backend](https://github.com/rust-lang/rust/pull/42571) WASM can now be built with the
  `wasm32-experimental-emscripten` target.
* [Changed some of the error messages to be more helpful.](https://github.com/rust-lang/rust/pull/42033)
* [Add support for RELRO(RELocation Read-Only) for platforms that support
  it.](https://github.com/rust-lang/rust/pull/43170)
* [rustc now reports the total number of errors on compilation failure](https://github.com/rust-lang/rust/pull/43015)
  previously this was only the number of errors in the pass that failed.
* [Expansion in rustc has been sped up 29x.](https://github.com/rust-lang/rust/pull/42533)
* [added `msp430-none-elf` target.](https://github.com/rust-lang/rust/pull/43099)
* [rustc will now suggest one-argument enum variant to fix type mismatch when
  applicable](https://github.com/rust-lang/rust/pull/43178)
* [Fixes backtraces on Redox](https://github.com/rust-lang/rust/pull/43228)
* [rustc now identifies different versions of same crate when absolute paths of
  different types match in an error message.](https://github.com/rust-lang/rust/pull/42826)

[§](#libraries-79)Libraries
---------------------------

* [Relaxed Debug constraints on `{HashMap,BTreeMap}::{Keys,Values}`.](https://github.com/rust-lang/rust/pull/42854)
* [Impl `PartialEq`, `Eq`, `PartialOrd`, `Ord`, `Debug`, `Hash` for unsized
  tuples.](https://github.com/rust-lang/rust/pull/43011)
* [Impl `fmt::{Display, Debug}` for `Ref`, `RefMut`, `MutexGuard`,
  `RwLockReadGuard`, `RwLockWriteGuard`](https://github.com/rust-lang/rust/pull/42822)
* [Impl `Clone` for `DefaultHasher`.](https://github.com/rust-lang/rust/pull/42799)
* [Impl `Sync` for `SyncSender`.](https://github.com/rust-lang/rust/pull/42397)
* [Impl `FromStr` for `char`](https://github.com/rust-lang/rust/pull/42271)
* [Fixed how `{f32, f64}::{is_sign_negative, is_sign_positive}` handles
  NaN.](https://github.com/rust-lang/rust/pull/42431)
* [allow messages in the `unimplemented!()` macro.](https://github.com/rust-lang/rust/pull/42155)
  ie. `unimplemented!("Waiting for 1.21 to be stable")`
* [`pub(restricted)` is now supported in the `thread_local!` macro.](https://github.com/rust-lang/rust/pull/43185)
* [Upgrade to Unicode 10.0.0](https://github.com/rust-lang/rust/pull/42999)
* [Reimplemented `{f32, f64}::{min, max}` in Rust instead of using CMath.](https://github.com/rust-lang/rust/pull/42430)
* [Skip the main thread’s manual stack guard on Linux](https://github.com/rust-lang/rust/pull/43072)
* [Iterator::nth for `ops::{Range, RangeFrom}` is now done in *O*(1) time](https://github.com/rust-lang/rust/pull/43077)
* [`#[repr(align(N))]` attribute max number is now 2^31 - 1.](https://github.com/rust-lang/rust/pull/43097) This was
  previously 2^15.
* [`{OsStr, Path}::Display` now avoids allocations where possible](https://github.com/rust-lang/rust/pull/42613)

[§](#stabilized-apis-75)Stabilized APIs
---------------------------------------

* [`CStr::into_c_string`](https://doc.rust-lang.org/std/ffi/struct.CStr.html#method.into_c_string)
* [`CString::as_c_str`](https://doc.rust-lang.org/std/ffi/struct.CString.html#method.as_c_str)
* [`CString::into_boxed_c_str`](https://doc.rust-lang.org/std/ffi/struct.CString.html#method.into_boxed_c_str)
* [`Chain::get_mut`](https://doc.rust-lang.org/std/io/struct.Chain.html#method.get_mut)
* [`Chain::get_ref`](https://doc.rust-lang.org/std/io/struct.Chain.html#method.get_ref)
* [`Chain::into_inner`](https://doc.rust-lang.org/std/io/struct.Chain.html#method.into_inner)
* [`Option::get_or_insert_with`](https://doc.rust-lang.org/std/option/enum.Option.html#method.get_or_insert_with)
* [`Option::get_or_insert`](https://doc.rust-lang.org/std/option/enum.Option.html#method.get_or_insert)
* [`OsStr::into_os_string`](https://doc.rust-lang.org/std/ffi/struct.OsStr.html#method.into_os_string)
* [`OsString::into_boxed_os_str`](https://doc.rust-lang.org/std/ffi/struct.OsString.html#method.into_boxed_os_str)
* [`Take::get_mut`](https://doc.rust-lang.org/std/io/struct.Take.html#method.get_mut)
* [`Take::get_ref`](https://doc.rust-lang.org/std/io/struct.Take.html#method.get_ref)
* [`Utf8Error::error_len`](https://doc.rust-lang.org/stable/std/str/struct.Utf8Error.html#method.error_len)
* [`char::EscapeDebug`](https://doc.rust-lang.org/std/char/struct.EscapeDebug.html)
* [`char::escape_debug`](https://doc.rust-lang.org/std/primitive.char.html#method.escape_debug)
* [`compile_error!`](https://doc.rust-lang.org/std/macro.compile_error.html)
* [`f32::from_bits`](https://doc.rust-lang.org/std/primitive.f32.html#method.from_bits)
* [`f32::to_bits`](https://doc.rust-lang.org/std/primitive.f32.html#method.to_bits)
* [`f64::from_bits`](https://doc.rust-lang.org/std/primitive.f64.html#method.from_bits)
* [`f64::to_bits`](https://doc.rust-lang.org/std/primitive.f64.html#method.to_bits)
* [`mem::ManuallyDrop`](https://doc.rust-lang.org/std/mem/union.ManuallyDrop.html)
* [`slice::sort_unstable_by_key`](https://doc.rust-lang.org/std/primitive.slice.html#method.sort_unstable_by_key)
* [`slice::sort_unstable_by`](https://doc.rust-lang.org/std/primitive.slice.html#method.sort_unstable_by)
* [`slice::sort_unstable`](https://doc.rust-lang.org/std/primitive.slice.html#method.sort_unstable)
* [`str::from_boxed_utf8_unchecked`](https://doc.rust-lang.org/std/str/fn.from_boxed_utf8_unchecked.html)
* [`str::as_bytes_mut`](https://doc.rust-lang.org/std/primitive.str.html#method.as_bytes_mut)
* [`str::as_bytes_mut`](https://doc.rust-lang.org/std/primitive.str.html#method.as_bytes_mut)
* [`str::from_utf8_mut`](https://doc.rust-lang.org/std/str/fn.from_utf8_mut.html)
* [`str::from_utf8_unchecked_mut`](https://doc.rust-lang.org/std/str/fn.from_utf8_unchecked_mut.html)
* [`str::get_mut`](https://doc.rust-lang.org/std/primitive.str.html#method.get_mut)
* [`str::get_unchecked_mut`](https://doc.rust-lang.org/std/primitive.str.html#method.get_unchecked_mut)
* [`str::get_unchecked`](https://doc.rust-lang.org/std/primitive.str.html#method.get_unchecked)
* [`str::get`](https://doc.rust-lang.org/std/primitive.str.html#method.get)
* [`str::into_boxed_bytes`](https://doc.rust-lang.org/std/primitive.str.html#method.into_boxed_bytes)

[§](#cargo-76)Cargo
-------------------

* [Cargo API token location moved from `~/.cargo/config` to
  `~/.cargo/credentials`.](https://github.com/rust-lang/cargo/pull/3978)
* [Cargo will now build `main.rs` binaries that are in sub-directories of
  `src/bin`.](https://github.com/rust-lang/cargo/pull/4214) ie. Having `src/bin/server/main.rs` and
  `src/bin/client/main.rs` generates `target/debug/server` and `target/debug/client`
* [You can now specify version of a binary when installed through
  `cargo install` using `--vers`.](https://github.com/rust-lang/cargo/pull/4229)
* [Added `--no-fail-fast` flag to cargo to run all benchmarks regardless of
  failure.](https://github.com/rust-lang/cargo/pull/4248)
* [Changed the convention around which file is the crate root.](https://github.com/rust-lang/cargo/pull/4259)

[§](#compatibility-notes-80)Compatibility Notes
-----------------------------------------------

* [Functions with `'static` in their return types will now not be as usable as
  if they were using lifetime parameters instead.](https://github.com/rust-lang/rust/pull/42417)
* [The reimplementation of `{f32, f64}::is_sign_{negative, positive}` now
  takes the sign of NaN into account where previously didn’t.](https://github.com/rust-lang/rust/pull/42430)

[§](#version-1190-2017-07-20)Version 1.19.0 (2017-07-20)
========================================================

[§](#language-80)Language
-------------------------

* [Numeric fields can now be used for creating tuple structs.](https://github.com/rust-lang/rust/pull/41145) [RFC 1506](https://github.com/rust-lang/rfcs/pull/1506)
  For example `struct Point(u32, u32); let x = Point { 0: 7, 1: 0 };`.
* [Macro recursion limit increased to 1024 from 64.](https://github.com/rust-lang/rust/pull/41676)
* [Added lint for detecting unused macros.](https://github.com/rust-lang/rust/pull/41907)
* [`loop` can now return a value with `break`.](https://github.com/rust-lang/rust/pull/42016) [RFC 1624](https://github.com/rust-lang/rfcs/pull/1624)
  For example: `let x = loop { break 7; };`
* [C compatible `union`s are now available.](https://github.com/rust-lang/rust/pull/42068) [RFC 1444](https://github.com/rust-lang/rfcs/pull/1444) They can only
  contain `Copy` types and cannot have a `Drop` implementation.
  Example: `union Foo { bar: u8, baz: usize }`
* [Non capturing closures can now be coerced into `fn`s,](https://github.com/rust-lang/rust/pull/42162) [RFC 1558](https://github.com/rust-lang/rfcs/pull/1558)
  Example: `let foo: fn(u8) -> u8 = |v: u8| { v };`

[§](#compiler-77)Compiler
-------------------------

* [Add support for bootstrapping the Rust compiler toolchain on Android.](https://github.com/rust-lang/rust/pull/41370)
* [Change `arm-linux-androideabi` to correspond to the `armeabi`
  official ABI.](https://github.com/rust-lang/rust/pull/41656) If you wish to continue targeting the `armeabi-v7a` ABI
  you should use `--target armv7-linux-androideabi`.
* [Fixed ICE when removing a source file between compilation sessions.](https://github.com/rust-lang/rust/pull/41873)
* [Minor optimisation of string operations.](https://github.com/rust-lang/rust/pull/42037)
* [Compiler error message is now `aborting due to previous error(s)` instead of
  `aborting due to N previous errors`](https://github.com/rust-lang/rust/pull/42150) This was previously inaccurate and
  would only count certain kinds of errors.
* [The compiler now supports Visual Studio 2017](https://github.com/rust-lang/rust/pull/42225)
* [The compiler is now built against LLVM 4.0.1 by default](https://github.com/rust-lang/rust/pull/42948)
* [Added a lot](https://github.com/rust-lang/rust/pull/42264) of [new error codes](https://github.com/rust-lang/rust/pull/42302)
* [Added `target-feature=+crt-static` option](https://github.com/rust-lang/rust/issues/37406) [RFC 1721](https://github.com/rust-lang/rfcs/pull/1721) Which allows
  libraries with C Run-time Libraries(CRT) to be statically linked.
* [Fixed various ARM codegen bugs](https://github.com/rust-lang/rust/pull/42740)

[§](#libraries-80)Libraries
---------------------------

* [`String` now implements `FromIterator<Cow<'a, str>>` and
  `Extend<Cow<'a, str>>`](https://github.com/rust-lang/rust/pull/41449)
* [`Vec` now implements `From<&mut [T]>`](https://github.com/rust-lang/rust/pull/41530)
* [`Box<[u8]>` now implements `From<Box<str>>`](https://github.com/rust-lang/rust/pull/41258)
* [`SplitWhitespace` now implements `Clone`](https://github.com/rust-lang/rust/pull/41659)
* [`[u8]::reverse` is now 5x faster and `[u16]::reverse` is now
  1.5x faster](https://github.com/rust-lang/rust/pull/41764)
* [`eprint!` and `eprintln!` macros added to prelude.](https://github.com/rust-lang/rust/pull/41192) Same as the `print!`
  macros, but for printing to stderr.

[§](#stabilized-apis-76)Stabilized APIs
---------------------------------------

* [`OsString::shrink_to_fit`](https://doc.rust-lang.org/std/ffi/struct.OsString.html#method.shrink_to_fit)
* [`cmp::Reverse`](https://doc.rust-lang.org/std/cmp/struct.Reverse.html)
* [`Command::envs`](https://doc.rust-lang.org/std/process/struct.Command.html#method.envs)
* [`thread::ThreadId`](https://doc.rust-lang.org/std/thread/struct.ThreadId.html)

[§](#cargo-77)Cargo
-------------------

* [Build scripts can now add environment variables to the environment
  the crate is being compiled in.
  Example: `println!("cargo:rustc-env=FOO=bar");`](https://github.com/rust-lang/cargo/pull/3929)
* [Subcommands now replace the current process rather than spawning a new
  child process](https://github.com/rust-lang/cargo/pull/3970)
* [Workspace members can now accept glob file patterns](https://github.com/rust-lang/cargo/pull/3979)
* [Added `--all` flag to the `cargo bench` subcommand to run benchmarks of all
  the members in a given workspace.](https://github.com/rust-lang/cargo/pull/3988)
* [Updated `libssh2-sys` to 0.2.6](https://github.com/rust-lang/cargo/pull/4008)
* [Target directory path is now in the cargo metadata](https://github.com/rust-lang/cargo/pull/4022)
* [Cargo no longer checks out a local working directory for the
  crates.io index](https://github.com/rust-lang/cargo/pull/4026) This should provide smaller file size for the
  registry, and improve cloning times, especially on Windows machines.
* [Added an `--exclude` option for excluding certain packages when using the
  `--all` option](https://github.com/rust-lang/cargo/pull/4031)
* [Cargo will now automatically retry when receiving a 5xx error
  from crates.io](https://github.com/rust-lang/cargo/pull/4032)
* [The `--features` option now accepts multiple comma or space
  delimited values.](https://github.com/rust-lang/cargo/pull/4084)
* [Added support for custom target specific runners](https://github.com/rust-lang/cargo/pull/3954)

[§](#misc-34)Misc
-----------------

* [Added `rust-windbg.cmd`](https://github.com/rust-lang/rust/pull/39983) for loading rust `.natvis` files in the
  Windows Debugger.
* [Rust will now release XZ compressed packages](https://github.com/rust-lang/rust-installer/pull/57)
* [rustup will now prefer to download rust packages with
  XZ compression](https://github.com/rust-lang-nursery/rustup.rs/pull/1100) over GZip packages.
* [Added the ability to escape `#` in rust documentation](https://github.com/rust-lang/rust/pull/41785) By adding
  additional `#`’s ie. `##` is now `#`

[§](#compatibility-notes-81)Compatibility Notes
-----------------------------------------------

* [`MutexGuard<T>` may only be `Sync` if `T` is `Sync`.](https://github.com/rust-lang/rust/pull/41624)
* [`-Z` flags are now no longer allowed to be used on the stable
  compiler.](https://github.com/rust-lang/rust/pull/41751) This has been a warning for a year previous to this.
* [As a result of the `-Z` flag change, the `cargo-check` plugin no
  longer works](https://github.com/rust-lang/rust/issues/42844). Users should migrate to the built-in `check`
  command, which has been available since 1.16.
* [Ending a float literal with `._` is now a hard error.
  Example: `42._` .](https://github.com/rust-lang/rust/pull/41946)
* [Any use of a private `extern crate` outside of its module is now a
  hard error.](https://github.com/rust-lang/rust/issues/36886) This was previously a warning.
* [`use ::self::foo;` is now a hard error.](https://github.com/rust-lang/rust/issues/36888) `self` paths are always
  relative while the `::` prefix makes a path absolute, but was ignored and the
  path was relative regardless.
* [Floating point constants in match patterns is now a hard error](https://github.com/rust-lang/rust/issues/36890)
  This was previously a warning.
* [Struct or enum constants that don’t derive `PartialEq` & `Eq` used
  match patterns is now a hard error](https://github.com/rust-lang/rust/issues/36891) This was previously a warning.
* [Lifetimes named `'_` are no longer allowed.](https://github.com/rust-lang/rust/issues/36892) This was previously
  a warning.
* [From the pound escape, lines consisting of multiple `#`s are
  now visible](https://github.com/rust-lang/rust/pull/41785)
* [It is an error to re-export private enum variants](https://github.com/rust-lang/rust/issues/42460). This is
  known to break a number of crates that depend on an older version of
  mustache.
* [On Windows, if `VCINSTALLDIR` is set incorrectly, `rustc` will try
  to use it to find the linker, and the build will fail where it did
  not previously](https://github.com/rust-lang/rust/issues/42607)

[§](#version-1180-2017-06-08)Version 1.18.0 (2017-06-08)
========================================================

[§](#language-81)Language
-------------------------

* [Stabilize pub(restricted)](https://github.com/rust-lang/rust/pull/40556) `pub` can now accept a module path to
  make the item visible to just that module tree. Also accepts the keyword
  `crate` to make something public to the whole crate but not users of the
  library. Example: `pub(crate) mod utils;`. [RFC 1422](https://github.com/rust-lang/rfcs/blob/master/text/1422-pub-restricted.md).
* [Stabilize `#![windows_subsystem]` attribute](https://github.com/rust-lang/rust/pull/40870) conservative exposure of the
  `/SUBSYSTEM` linker flag on Windows platforms. [RFC 1665](https://github.com/rust-lang/rfcs/blob/master/text/1665-windows-subsystem.md).
* [Refactor of trait object type parsing](https://github.com/rust-lang/rust/pull/40043) Now `ty` in macros can accept
  types like `Write + Send`, trailing `+` are now supported in trait objects,
  and better error reporting for trait objects starting with `?Sized`.
* [0e+10 is now a valid floating point literal](https://github.com/rust-lang/rust/pull/40589)
* [Now warns if you bind a lifetime parameter to ’static](https://github.com/rust-lang/rust/pull/40734)
* [Tuples, Enum variant fields, and structs with no `repr` attribute or with
  `#[repr(Rust)]` are reordered to minimize padding and produce a smaller
  representation in some cases.](https://github.com/rust-lang/rust/pull/40377)

[§](#compiler-78)Compiler
-------------------------

* [rustc can now emit mir with `--emit mir`](https://github.com/rust-lang/rust/pull/39891)
* [Improved LLVM IR for trivial functions](https://github.com/rust-lang/rust/pull/40367)
* [Added explanation for E0090(Wrong number of lifetimes are supplied)](https://github.com/rust-lang/rust/pull/40723)
* [rustc compilation is now 15%-20% faster](https://github.com/rust-lang/rust/pull/41469) Thanks to optimisation
  opportunities found through profiling
* [Improved backtrace formatting when panicking](https://github.com/rust-lang/rust/pull/38165)

[§](#libraries-81)Libraries
---------------------------

* [Specialized `Vec::from_iter` being passed `vec::IntoIter`](https://github.com/rust-lang/rust/pull/40731) if the
  iterator hasn’t been advanced the original `Vec` is reassembled with no actual
  iteration or reallocation.
* [Simplified HashMap Bucket interface](https://github.com/rust-lang/rust/pull/40561) provides performance
  improvements for iterating and cloning.
* [Specialize Vec::from\_elem to use calloc](https://github.com/rust-lang/rust/pull/40409)
* [Fixed Race condition in fs::create\_dir\_all](https://github.com/rust-lang/rust/pull/39799)
* [No longer caching stdio on Windows](https://github.com/rust-lang/rust/pull/40516)
* [Optimized insertion sort in slice](https://github.com/rust-lang/rust/pull/40807) insertion sort in some cases
  2.50%~ faster and in one case now 12.50% faster.
* [Optimized `AtomicBool::fetch_nand`](https://github.com/rust-lang/rust/pull/41143)

[§](#stabilized-apis-77)Stabilized APIs
---------------------------------------

* [`Child::try_wait`](https://doc.rust-lang.org/std/process/struct.Child.html#method.try_wait)
* [`HashMap::retain`](https://doc.rust-lang.org/std/collections/struct.HashMap.html#method.retain)
* [`HashSet::retain`](https://doc.rust-lang.org/std/collections/struct.HashSet.html#method.retain)
* [`PeekMut::pop`](https://doc.rust-lang.org/std/collections/binary_heap/struct.PeekMut.html#method.pop)
* [`TcpStream::peek`](https://doc.rust-lang.org/std/net/struct.TcpStream.html#method.peek)
* [`UdpSocket::peek`](https://doc.rust-lang.org/std/net/struct.UdpSocket.html#method.peek)
* [`UdpSocket::peek_from`](https://doc.rust-lang.org/std/net/struct.UdpSocket.html#method.peek_from)

[§](#cargo-78)Cargo
-------------------

* [Added partial Pijul support](https://github.com/rust-lang/cargo/pull/3842) Pijul is a version control system in Rust.
  You can now create new cargo projects with Pijul using `cargo new --vcs pijul`
* [Now always emits build script warnings for crates that fail to build](https://github.com/rust-lang/cargo/pull/3847)
* [Added Android build support](https://github.com/rust-lang/cargo/pull/3885)
* [Added `--bins` and `--tests` flags](https://github.com/rust-lang/cargo/pull/3901) now you can build all programs
  of a certain type, for example `cargo build --bins` will build all
  binaries.
* [Added support for haiku](https://github.com/rust-lang/cargo/pull/3952)

[§](#misc-35)Misc
-----------------

* [rustdoc can now use pulldown-cmark with the `--enable-commonmark` flag](https://github.com/rust-lang/rust/pull/40338)
* [Rust now uses the official cross compiler for NetBSD](https://github.com/rust-lang/rust/pull/40612)
* [rustdoc now accepts `#` at the start of files](https://github.com/rust-lang/rust/pull/40828)
* [Fixed jemalloc support for musl](https://github.com/rust-lang/rust/pull/41168)

[§](#compatibility-notes-82)Compatibility Notes
-----------------------------------------------

* [Changes to how the `0` flag works in format!](https://github.com/rust-lang/rust/pull/40241) Padding zeroes are now
  always placed after the sign if it exists and before the digits. With the `#`
  flag the zeroes are placed after the prefix and before the digits.
* [Due to the struct field optimisation](https://github.com/rust-lang/rust/pull/40377), using `transmute` on structs
  that have no `repr` attribute or `#[repr(Rust)]` will no longer work. This has
  always been undefined behavior, but is now more likely to break in practice.
* [The refactor of trait object type parsing](https://github.com/rust-lang/rust/pull/40043) fixed a bug where `+` was
  receiving the wrong priority parsing things like `&for<'a> Tr<'a> + Send` as
  `&(for<'a> Tr<'a> + Send)` instead of `(&for<'a> Tr<'a>) + Send`
* [Overlapping inherent `impl`s are now a hard error](https://github.com/rust-lang/rust/pull/40728)
* [`PartialOrd` and `Ord` must agree on the ordering.](https://github.com/rust-lang/rust/issues/41270)
* [`rustc main.rs -o out --emit=asm,llvm-ir`](https://github.com/rust-lang/rust/pull/41085) Now will output
  `out.asm` and `out.ll` instead of only one of the filetypes.
* [calling a function that returns `Self` will no longer work](https://github.com/rust-lang/rust/issues/41805) when
  the size of `Self` cannot be statically determined.
* [rustc now builds with a “pthreads” flavour of MinGW for Windows GNU](https://github.com/rust-lang/rust/pull/40805)
  this has caused a few regressions namely:

  + Changed the link order of local static/dynamic libraries (respecting the
    order on given rather than having the compiler reorder).
  + Changed how MinGW is linked, native code linked to dynamic libraries
    may require manually linking to the gcc support library (for the native
    code itself)

[§](#version-1170-2017-04-27)Version 1.17.0 (2017-04-27)
========================================================

[§](#language-82)Language
-------------------------

* [The lifetime of statics and consts defaults to `'static`](https://github.com/rust-lang/rust/pull/39265). [RFC 1623](https://github.com/rust-lang/rfcs/blob/master/text/1623-static.md)
* [Fields of structs may be initialized without duplicating the field/variable
  names](https://github.com/rust-lang/rust/pull/39761). [RFC 1682](https://github.com/rust-lang/rfcs/blob/master/text/1682-field-init-shorthand.md)
* [`Self` may be included in the `where` clause of `impls`](https://github.com/rust-lang/rust/issues/38864). [RFC 1647](https://github.com/rust-lang/rfcs/blob/master/text/1647-allow-self-in-where-clauses.md)
* [When coercing to an unsized type lifetimes must be equal](https://github.com/rust-lang/rust/pull/40319). That is,
  there is no subtyping between `T` and `U` when `T: Unsize<U>`. For example,
  coercing `&mut [&'a X; N]` to `&mut [&'b X]` requires `'a` be equal to
  `'b`. Soundness fix.
* [Values passed to the indexing operator, `[]`, automatically coerce](https://github.com/rust-lang/rust/pull/40166)
* [Static variables may contain references to other statics](https://github.com/rust-lang/rust/pull/40027)

[§](#compiler-79)Compiler
-------------------------

* [Exit quickly on only `--emit dep-info`](https://github.com/rust-lang/rust/pull/40336)
* [Make `-C relocation-model` more correctly determine whether the linker
  creates a position-independent executable](https://github.com/rust-lang/rust/pull/40245)
* [Add `-C overflow-checks` to directly control whether integer overflow
  panics](https://github.com/rust-lang/rust/pull/40037)
* [The rustc type checker now checks items on demand instead of in a single
  in-order pass](https://github.com/rust-lang/rust/pull/40008). This is mostly an internal refactoring in support of
  future work, including incremental type checking, but also resolves [RFC
  1647](https://github.com/rust-lang/rfcs/blob/master/text/1647-allow-self-in-where-clauses.md), allowing `Self` to appear in `impl` `where` clauses.
* [Optimize vtable loads](https://github.com/rust-lang/rust/pull/39995)
* [Turn off vectorization for Emscripten targets](https://github.com/rust-lang/rust/pull/39990)
* [Provide suggestions for unknown macros imported with `use`](https://github.com/rust-lang/rust/pull/39953)
* [Fix ICEs in path resolution](https://github.com/rust-lang/rust/pull/39939)
* [Strip exception handling code on Emscripten when `panic=abort`](https://github.com/rust-lang/rust/pull/39193)
* [Add clearer error message using `&str + &str`](https://github.com/rust-lang/rust/pull/39116)

[§](#stabilized-apis-78)Stabilized APIs
---------------------------------------

* [`Arc::into_raw`](https://doc.rust-lang.org/std/sync/struct.Arc.html#method.into_raw)
* [`Arc::from_raw`](https://doc.rust-lang.org/std/sync/struct.Arc.html#method.from_raw)
* [`Arc::ptr_eq`](https://doc.rust-lang.org/std/sync/struct.Arc.html#method.ptr_eq)
* [`Rc::into_raw`](https://doc.rust-lang.org/std/rc/struct.Rc.html#method.into_raw)
* [`Rc::from_raw`](https://doc.rust-lang.org/std/rc/struct.Rc.html#method.from_raw)
* [`Rc::ptr_eq`](https://doc.rust-lang.org/std/rc/struct.Rc.html#method.ptr_eq)
* [`Ordering::then`](https://doc.rust-lang.org/std/cmp/enum.Ordering.html#method.then)
* [`Ordering::then_with`](https://doc.rust-lang.org/std/cmp/enum.Ordering.html#method.then_with)
* [`BTreeMap::range`](https://doc.rust-lang.org/std/collections/btree_map/struct.BTreeMap.html#method.range)
* [`BTreeMap::range_mut`](https://doc.rust-lang.org/std/collections/btree_map/struct.BTreeMap.html#method.range_mut)
* [`collections::Bound`](https://doc.rust-lang.org/std/collections/enum.Bound.html)
* [`process::abort`](https://doc.rust-lang.org/std/process/fn.abort.html)
* [`ptr::read_unaligned`](https://doc.rust-lang.org/std/ptr/fn.read_unaligned.html)
* [`ptr::write_unaligned`](https://doc.rust-lang.org/std/ptr/fn.write_unaligned.html)
* [`Result::expect_err`](https://doc.rust-lang.org/std/result/enum.Result.html#method.expect_err)
* [`Cell::swap`](https://doc.rust-lang.org/std/cell/struct.Cell.html#method.swap)
* [`Cell::replace`](https://doc.rust-lang.org/std/cell/struct.Cell.html#method.replace)
* [`Cell::into_inner`](https://doc.rust-lang.org/std/cell/struct.Cell.html#method.into_inner)
* [`Cell::take`](https://doc.rust-lang.org/std/cell/struct.Cell.html#method.take)

[§](#libraries-82)Libraries
---------------------------

* [`BTreeMap` and `BTreeSet` can iterate over ranges](https://github.com/rust-lang/rust/issues/27787)
* [`Cell` can store non-`Copy` types](https://github.com/rust-lang/rust/pull/39793). [RFC 1651](https://github.com/rust-lang/rfcs/blob/master/text/1651-movecell.md)
* [`String` implements `FromIterator<&char>`](https://github.com/rust-lang/rust/pull/40028)
* `Box` [implements](https://github.com/rust-lang/rust/pull/40009) a number of new conversions:
  `From<Box<str>> for String`,
  `From<Box<[T]>> for Vec<T>`,
  `From<Box<CStr>> for CString`,
  `From<Box<OsStr>> for OsString`,
  `From<Box<Path>> for PathBuf`,
  `Into<Box<str>> for String`,
  `Into<Box<[T]>> for Vec<T>`,
  `Into<Box<CStr>> for CString`,
  `Into<Box<OsStr>> for OsString`,
  `Into<Box<Path>> for PathBuf`,
  `Default for Box<str>`,
  `Default for Box<CStr>`,
  `Default for Box<OsStr>`,
  `From<&CStr> for Box<CStr>`,
  `From<&OsStr> for Box<OsStr>`,
  `From<&Path> for Box<Path>`
* [`ffi::FromBytesWithNulError` implements `Error` and `Display`](https://github.com/rust-lang/rust/pull/39960)
* [Specialize `PartialOrd<A> for [A] where A: Ord`](https://github.com/rust-lang/rust/pull/39642)
* [Slightly optimize `slice::sort`](https://github.com/rust-lang/rust/pull/39538)
* [Add `ToString` trait specialization for `Cow<'a, str>` and `String`](https://github.com/rust-lang/rust/pull/39440)
* [`Box<[T]>` implements `From<&[T]> where T: Copy`,
  `Box<str>` implements `From<&str>`](https://github.com/rust-lang/rust/pull/39438)
* [`IpAddr` implements `From` for various arrays. `SocketAddr` implements
  `From<(I, u16)> where I: Into<IpAddr>`](https://github.com/rust-lang/rust/pull/39372)
* [`format!` estimates the needed capacity before writing a string](https://github.com/rust-lang/rust/pull/39356)
* [Support unprivileged symlink creation in Windows](https://github.com/rust-lang/rust/pull/38921)
* [`PathBuf` implements `Default`](https://github.com/rust-lang/rust/pull/38764)
* [Implement `PartialEq<[A]>` for `VecDeque<A>`](https://github.com/rust-lang/rust/pull/38661)
* [`HashMap` resizes adaptively](https://github.com/rust-lang/rust/pull/38368) to guard against DOS attacks
  and poor hash functions.

[§](#cargo-79)Cargo
-------------------

* [Add `cargo check --all`](https://github.com/rust-lang/cargo/pull/3731)
* [Add an option to ignore SSL revocation checking](https://github.com/rust-lang/cargo/pull/3699)
* [Add `cargo run --package`](https://github.com/rust-lang/cargo/pull/3691)
* [Add `required_features`](https://github.com/rust-lang/cargo/pull/3667)
* [Assume `build.rs` is a build script](https://github.com/rust-lang/cargo/pull/3664)
* [Find workspace via `workspace_root` link in containing member](https://github.com/rust-lang/cargo/pull/3562)

[§](#misc-36)Misc
-----------------

* [Documentation is rendered with mdbook instead of the obsolete, in-tree
  `rustbook`](https://github.com/rust-lang/rust/pull/39633)
* [The “Unstable Book” documents nightly-only features](https://doc.rust-lang.org/unstable-book/)
* [Improve the style of the sidebar in rustdoc output](https://github.com/rust-lang/rust/pull/40265)
* [Configure build correctly on 64-bit CPU’s with the armhf ABI](https://github.com/rust-lang/rust/pull/40261)
* [Fix MSP430 breakage due to `i128`](https://github.com/rust-lang/rust/pull/40257)
* [Preliminary Solaris/SPARCv9 support](https://github.com/rust-lang/rust/pull/39903)
* [`rustc` is linked statically on Windows MSVC targets](https://github.com/rust-lang/rust/pull/39837), allowing it to
  run without installing the MSVC runtime.
* [`rustdoc --test` includes file names in test names](https://github.com/rust-lang/rust/pull/39788)
* This release includes builds of `std` for `sparc64-unknown-linux-gnu`,
  `aarch64-unknown-linux-fuchsia`, and `x86_64-unknown-linux-fuchsia`.
* [Initial support for `aarch64-unknown-freebsd`](https://github.com/rust-lang/rust/pull/39491)
* [Initial support for `i686-unknown-netbsd`](https://github.com/rust-lang/rust/pull/39426)
* [This release no longer includes the old makefile build system](https://github.com/rust-lang/rust/pull/39431). Rust
  is built with a custom build system, written in Rust, and with Cargo.
* [Add Debug implementations for libcollection structs](https://github.com/rust-lang/rust/pull/39002)
* [`TypeId` implements `PartialOrd` and `Ord`](https://github.com/rust-lang/rust/pull/38981)
* [`--test-threads=0` produces an error](https://github.com/rust-lang/rust/pull/38945)
* [`rustup` installs documentation by default](https://github.com/rust-lang/rust/pull/40526)
* [The Rust source includes NatVis visualizations](https://github.com/rust-lang/rust/pull/39843). These can be used by
  WinDbg and Visual Studio to improve the debugging experience.

[§](#compatibility-notes-83)Compatibility Notes
-----------------------------------------------

* [Rust 1.17 does not correctly detect the MSVC 2017 linker](https://github.com/rust-lang/rust/issues/38584). As a
  workaround, either use MSVC 2015 or run vcvars.bat.
* [When coercing to an unsized type lifetimes must be equal](https://github.com/rust-lang/rust/pull/40319). That is,
  disallow subtyping between `T` and `U` when `T: Unsize<U>`, e.g. coercing
  `&mut [&'a X; N]` to `&mut [&'b X]` requires `'a` be equal to `'b`. Soundness
  fix.
* [`format!` and `Display::to_string` panic if an underlying formatting
  implementation returns an error](https://github.com/rust-lang/rust/pull/40117). Previously the error was silently
  ignored. It is incorrect for `write_fmt` to return an error when writing
  to a string.
* [In-tree crates are verified to be unstable](https://github.com/rust-lang/rust/pull/39851). Previously, some minor
  crates were marked stable and could be accessed from the stable toolchain.
* [Rust git source no longer includes vendored crates](https://github.com/rust-lang/rust/pull/39728). Those that need
  to build with vendored crates should build from release tarballs.
* [Fix inert attributes from `proc_macro_derives`](https://github.com/rust-lang/rust/pull/39572)
* [During crate resolution, rustc prefers a crate in the sysroot if two crates
  are otherwise identical](https://github.com/rust-lang/rust/pull/39518). Unlikely to be encountered outside the Rust
  build system.
* [Fixed bugs around how type inference interacts with dead-code](https://github.com/rust-lang/rust/pull/39485). The
  existing code generally ignores the type of dead-code unless a type-hint is
  provided; this can cause surprising inference interactions particularly around
  defaulting. The new code uniformly ignores the result type of dead-code.
* [Tuple-struct constructors with private fields are no longer visible](https://github.com/rust-lang/rust/pull/38932)
* [Lifetime parameters that do not appear in the arguments are now considered
  early-bound](https://github.com/rust-lang/rust/pull/38897), resolving a soundness bug (#[32330](https://github.com/rust-lang/rust/issues/32330)). The
  `hr_lifetime_in_assoc_type` future-compatibility lint has been in effect since
  April of 2016.
* [rustdoc: fix doctests with non-feature crate attributes](https://github.com/rust-lang/rust/pull/38161)
* [Make transmuting from fn item types to pointer-sized types a hard
  error](https://github.com/rust-lang/rust/pull/34198)

[§](#version-1160-2017-03-16)Version 1.16.0 (2017-03-16)
========================================================

[§](#language-83)Language
-------------------------

* [The compiler’s `dead_code` lint now accounts for type aliases](https://github.com/rust-lang/rust/pull/38051).
* [Uninhabitable enums (those without any variants) no longer permit wildcard
  match patterns](https://github.com/rust-lang/rust/pull/38069)
* [Clean up semantics of `self` in an import list](https://github.com/rust-lang/rust/pull/38313)
* [`Self` may appear in `impl` headers](https://github.com/rust-lang/rust/pull/38920)
* [`Self` may appear in struct expressions](https://github.com/rust-lang/rust/pull/39282)

[§](#compiler-80)Compiler
-------------------------

* [`rustc` now supports `--emit=metadata`, which causes rustc to emit
  a `.rmeta` file containing only crate metadata](https://github.com/rust-lang/rust/pull/38571). This can be
  used by tools like the Rust Language Service to perform
  metadata-only builds.
* [Levenshtein based typo suggestions now work in most places, while
  previously they worked only for fields and sometimes for local
  variables](https://github.com/rust-lang/rust/pull/38927). Together with the overhaul of “no
  resolution”/“unexpected resolution” errors (#[38154](https://github.com/rust-lang/rust/pull/38154)) they result in
  large and systematic improvement in resolution diagnostics.
* [Fix `transmute::<T, U>` where `T` requires a bigger alignment than
  `U`](https://github.com/rust-lang/rust/pull/38670)
* [rustc: use -Xlinker when specifying an rpath with ‘,’ in it](https://github.com/rust-lang/rust/pull/38798)
* [`rustc` no longer attempts to provide “consider using an explicit
  lifetime” suggestions](https://github.com/rust-lang/rust/pull/37057). They were inaccurate.

[§](#stabilized-apis-79)Stabilized APIs
---------------------------------------

* [`VecDeque::truncate`](https://doc.rust-lang.org/std/collections/vec_deque/struct.VecDeque.html#method.truncate)
* [`VecDeque::resize`](https://doc.rust-lang.org/std/collections/vec_deque/struct.VecDeque.html#method.resize)
* [`String::insert_str`](https://doc.rust-lang.org/std/string/struct.String.html#method.insert_str)
* [`Duration::checked_add`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.checked_add)
* [`Duration::checked_sub`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.checked_sub)
* [`Duration::checked_div`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.checked_div)
* [`Duration::checked_mul`](https://doc.rust-lang.org/std/time/struct.Duration.html#method.checked_mul)
* [`str::replacen`](https://doc.rust-lang.org/std/primitive.str.html#method.replacen)
* [`str::repeat`](https://doc.rust-lang.org/std/primitive.str.html#method.repeat)
* [`SocketAddr::is_ipv4`](https://doc.rust-lang.org/std/net/enum.SocketAddr.html#method.is_ipv4)
* [`SocketAddr::is_ipv6`](https://doc.rust-lang.org/std/net/enum.SocketAddr.html#method.is_ipv6)
* [`IpAddr::is_ipv4`](https://doc.rust-lang.org/stable/std/net/enum.IpAddr.html#method.is_ipv4)
* [`IpAddr::is_ipv6`](https://doc.rust-lang.org/stable/std/net/enum.IpAddr.html#method.is_ipv6)
* [`Vec::dedup_by`](https://doc.rust-lang.org/std/vec/struct.Vec.html#method.dedup_by)
* [`Vec::dedup_by_key`](https://doc.rust-lang.org/std/vec/struct.Vec.html#method.dedup_by_key)
* [`Result::unwrap_or_default`](https://doc.rust-lang.org/std/result/enum.Result.html#method.unwrap_or_default)
* [`<*const T>::wrapping_offset`](https://doc.rust-lang.org/std/primitive.pointer.html#method.wrapping_offset)
* [`<*mut T>::wrapping_offset`](https://doc.rust-lang.org/std/primitive.pointer.html#method.wrapping_offset-1)
* `CommandExt::creation_flags`
* [`File::set_permissions`](https://doc.rust-lang.org/std/fs/struct.File.html#method.set_permissions)
* [`String::split_off`](https://doc.rust-lang.org/std/string/struct.String.html#method.split_off)

[§](#libraries-83)Libraries
---------------------------

* [`[T]::binary_search` and `[T]::binary_search_by_key` now take
  their argument by `Borrow` parameter](https://github.com/rust-lang/rust/pull/37761)
* [All public types in std implement `Debug`](https://github.com/rust-lang/rust/pull/38006)
* [`IpAddr` implements `From<Ipv4Addr>` and `From<Ipv6Addr>`](https://github.com/rust-lang/rust/pull/38327)
* [`Ipv6Addr` implements `From<[u16; 8]>`](https://github.com/rust-lang/rust/pull/38131)
* [Ctrl-Z returns from `Stdin.read()` when reading from the console on
  Windows](https://github.com/rust-lang/rust/pull/38274)
* [std: Fix partial writes in `LineWriter`](https://github.com/rust-lang/rust/pull/38062)
* [std: Clamp max read/write sizes on Unix](https://github.com/rust-lang/rust/pull/38622)
* [Use more specific panic message for `&str` slicing errors](https://github.com/rust-lang/rust/pull/38066)
* [`TcpListener::set_only_v6` is deprecated](https://github.com/rust-lang/rust/pull/38304). This
  functionality cannot be achieved in std currently.
* [`writeln!`, like `println!`, now accepts a form with no string
  or formatting arguments, to just print a newline](https://github.com/rust-lang/rust/pull/38469)
* [Implement `iter::Sum` and `iter::Product` for `Result`](https://github.com/rust-lang/rust/pull/38580)
* [Reduce the size of static data in `std_unicode::tables`](https://github.com/rust-lang/rust/pull/38781)
* [`char::EscapeDebug`, `EscapeDefault`, `EscapeUnicode`,
  `CaseMappingIter`, `ToLowercase`, `ToUppercase`, implement
  `Display`](https://github.com/rust-lang/rust/pull/38909)
* [`Duration` implements `Sum`](https://github.com/rust-lang/rust/pull/38712)
* [`String` implements `ToSocketAddrs`](https://github.com/rust-lang/rust/pull/39048)

[§](#cargo-80)Cargo
-------------------

* [The `cargo check` command does a type check of a project without
  building it](https://github.com/rust-lang/cargo/pull/3296)
* [crates.io will display CI badges from Travis and AppVeyor, if
  specified in Cargo.toml](https://github.com/rust-lang/cargo/pull/3546)
* [crates.io will display categories listed in Cargo.toml](https://github.com/rust-lang/cargo/pull/3301)
* [Compilation profiles accept integer values for `debug`, in addition
  to `true` and `false`. These are passed to `rustc` as the value to
  `-C debuginfo`](https://github.com/rust-lang/cargo/pull/3534)
* [Implement `cargo --version --verbose`](https://github.com/rust-lang/cargo/pull/3604)
* [All builds now output ‘dep-info’ build dependencies compatible with
  make and ninja](https://github.com/rust-lang/cargo/pull/3557)
* [Build all workspace members with `build --all`](https://github.com/rust-lang/cargo/pull/3511)
* [Document all workspace members with `doc --all`](https://github.com/rust-lang/cargo/pull/3515)
* [Path deps outside workspace are not members](https://github.com/rust-lang/cargo/pull/3443)

[§](#misc-37)Misc
-----------------

* [`rustdoc` has a `--sysroot` argument that, like `rustc`, specifies
  the path to the Rust implementation](https://github.com/rust-lang/rust/pull/38589)
* [The `armv7-linux-androideabi` target no longer enables NEON
  extensions, per Google’s ABI guide](https://github.com/rust-lang/rust/pull/38413)
* [The stock standard library can be compiled for Redox OS](https://github.com/rust-lang/rust/pull/38401)
* [Rust has initial SPARC support](https://github.com/rust-lang/rust/pull/38726). Tier 3. No builds
  available.
* [Rust has experimental support for Nvidia PTX](https://github.com/rust-lang/rust/pull/38559). Tier 3. No
  builds available.
* [Fix backtraces on i686-pc-windows-gnu by disabling FPO](https://github.com/rust-lang/rust/pull/39379)

[§](#compatibility-notes-84)Compatibility Notes
-----------------------------------------------

* [Uninhabitable enums (those without any variants) no longer permit wildcard
  match patterns](https://github.com/rust-lang/rust/pull/38069)
* In this release, references to uninhabited types can not be
  pattern-matched. This was accidentally allowed in 1.15.
* [The compiler’s `dead_code` lint now accounts for type aliases](https://github.com/rust-lang/rust/pull/38051).
* [Ctrl-Z returns from `Stdin.read()` when reading from the console on
  Windows](https://github.com/rust-lang/rust/pull/38274)
* [Clean up semantics of `self` in an import list](https://github.com/rust-lang/rust/pull/38313)
* Reimplemented lifetime elision. This change was almost entirely compatible
  with existing code, but it did close a number of small bugs and loopholes,
  as well as being more accepting in some other [cases](https://github.com/rust-lang/rust/issues/41105).

[§](#version-1151-2017-02-09)Version 1.15.1 (2017-02-09)
========================================================

* [Fix IntoIter::as\_mut\_slice’s signature](https://github.com/rust-lang/rust/pull/39466)
* [Compile compiler builtins with `-fPIC` on 32-bit platforms](https://github.com/rust-lang/rust/pull/39523)

[§](#version-1150-2017-02-02)Version 1.15.0 (2017-02-02)
========================================================

[§](#language-84)Language
-------------------------

* Basic procedural macros allowing custom `#[derive]`, aka “macros 1.1”, are
  stable. This allows popular code-generating crates like Serde and Diesel to
  work ergonomically. [RFC 1681](https://github.com/rust-lang/rfcs/blob/master/text/1681-macros-1.1.md).
* [Tuple structs may be empty. Unary and empty tuple structs may be instantiated
  with curly braces](https://github.com/rust-lang/rust/pull/36868). Part of [RFC 1506](https://github.com/rust-lang/rfcs/pull/1506).
* [A number of minor changes to name resolution have been activated](https://github.com/rust-lang/rust/pull/37127).
  They add up to more consistent semantics, allowing for future evolution of
  Rust macros. Specified in [RFC 1560](https://github.com/rust-lang/rfcs/blob/master/text/1560-name-resolution.md), see its section on [“changes”](https://github.com/rust-lang/rfcs/blob/master/text/1560-name-resolution.md#changes-to-name-resolution-rules) for
  details of what is different. The breaking changes here have been transitioned
  through the [`legacy_imports`](https://github.com/rust-lang/rust/pull/38271) lint since 1.14, with no known regressions.
* [In `macro_rules`, `path` fragments can now be parsed as type parameter
  bounds](https://github.com/rust-lang/rust/pull/38279)
* [`?Sized` can be used in `where` clauses](https://github.com/rust-lang/rust/pull/37791)
* [There is now a limit on the size of monomorphized types and it can be
  modified with the `#![type_size_limit]` crate attribute, similarly to
  the `#![recursion_limit]` attribute](https://github.com/rust-lang/rust/pull/37789)

[§](#compiler-81)Compiler
-------------------------

* [On Windows, the compiler will apply dllimport attributes when linking to
  extern functions](https://github.com/rust-lang/rust/pull/37973). Additional attributes and flags can control which
  library kind is linked and its name. [RFC 1717](https://github.com/rust-lang/rfcs/blob/master/text/1717-dllimport.md).
* [Rust-ABI symbols are no longer exported from cdylibs](https://github.com/rust-lang/rust/pull/38117)
* [The `--test` flag works with procedural macro crates](https://github.com/rust-lang/rust/pull/38107)
* [Fix `extern "aapcs" fn` ABI](https://github.com/rust-lang/rust/pull/37814)
* [The `-C no-stack-check` flag is deprecated](https://github.com/rust-lang/rust/pull/37636). It does nothing.
* [The `format!` expander recognizes incorrect `printf` and shell-style
  formatting directives and suggests the correct format](https://github.com/rust-lang/rust/pull/37613).
* [Only report one error for all unused imports in an import list](https://github.com/rust-lang/rust/pull/37456)

[§](#compiler-performance)Compiler Performance
----------------------------------------------

* [Avoid unnecessary `mk_ty` calls in `Ty::super_fold_with`](https://github.com/rust-lang/rust/pull/37705)
* [Avoid more unnecessary `mk_ty` calls in `Ty::super_fold_with`](https://github.com/rust-lang/rust/pull/37979)
* [Don’t clone in `UnificationTable::probe`](https://github.com/rust-lang/rust/pull/37848)
* [Remove `scope_auxiliary` to cut RSS by 10%](https://github.com/rust-lang/rust/pull/37764)
* [Use small vectors in type walker](https://github.com/rust-lang/rust/pull/37760)
* [Macro expansion performance was improved](https://github.com/rust-lang/rust/pull/37701)
* [Change `HirVec<P<T>>` to `HirVec<T>` in `hir::Expr`](https://github.com/rust-lang/rust/pull/37642)
* [Replace FNV with a faster hash function](https://github.com/rust-lang/rust/pull/37229)

[§](#stabilized-apis-80)Stabilized APIs
---------------------------------------

* [`std::iter::Iterator::min_by`](https://doc.rust-lang.org/std/iter/trait.Iterator.html#method.min_by)
* [`std::iter::Iterator::max_by`](https://doc.rust-lang.org/std/iter/trait.Iterator.html#method.max_by)
* [`std::os::*::fs::FileExt`](https://doc.rust-lang.org/std/os/unix/fs/trait.FileExt.html)
* [`std::sync::atomic::Atomic*::get_mut`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicU8.html#method.get_mut)
* [`std::sync::atomic::Atomic*::into_inner`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicU8.html#method.into_inner)
* [`std::vec::IntoIter::as_slice`](https://doc.rust-lang.org/std/vec/struct.IntoIter.html#method.as_slice)
* [`std::vec::IntoIter::as_mut_slice`](https://doc.rust-lang.org/std/vec/struct.IntoIter.html#method.as_mut_slice)
* [`std::sync::mpsc::Receiver::try_iter`](https://doc.rust-lang.org/std/sync/mpsc/struct.Receiver.html#method.try_iter)
* [`std::os::unix::process::CommandExt::before_exec`](https://doc.rust-lang.org/std/os/unix/process/trait.CommandExt.html#tymethod.before_exec)
* [`std::rc::Rc::strong_count`](https://doc.rust-lang.org/std/rc/struct.Rc.html#method.strong_count)
* [`std::rc::Rc::weak_count`](https://doc.rust-lang.org/std/rc/struct.Rc.html#method.weak_count)
* [`std::sync::Arc::strong_count`](https://doc.rust-lang.org/std/sync/struct.Arc.html#method.strong_count)
* [`std::sync::Arc::weak_count`](https://doc.rust-lang.org/std/sync/struct.Arc.html#method.weak_count)
* [`std::char::encode_utf8`](https://doc.rust-lang.org/std/primitive.char.html#method.encode_utf8)
* [`std::char::encode_utf16`](https://doc.rust-lang.org/std/primitive.char.html#method.encode_utf16)
* [`std::cell::Ref::clone`](https://doc.rust-lang.org/std/cell/struct.Ref.html#method.clone)
* [`std::io::Take::into_inner`](https://doc.rust-lang.org/std/io/struct.Take.html#method.into_inner)

[§](#libraries-84)Libraries
---------------------------

* [The standard sorting algorithm has been rewritten for dramatic performance
  improvements](https://github.com/rust-lang/rust/pull/38192). It is a hybrid merge sort, drawing influences from
  Timsort. Previously it was a naive merge sort.
* [`Iterator::nth` no longer has a `Sized` bound](https://github.com/rust-lang/rust/pull/38134)
* [`Extend<&T>` is specialized for `Vec` where `T: Copy`](https://github.com/rust-lang/rust/pull/38182) to improve
  performance.
* [`chars().count()` is much faster](https://github.com/rust-lang/rust/pull/37888) and so are [`chars().last()`
  and `char_indices().last()`](https://github.com/rust-lang/rust/pull/37882)
* [Fix ARM Objective-C ABI in `std::env::args`](https://github.com/rust-lang/rust/pull/38146)
* [Chinese characters display correctly in `fmt::Debug`](https://github.com/rust-lang/rust/pull/37855)
* [Derive `Default` for `Duration`](https://github.com/rust-lang/rust/pull/37699)
* [Support creation of anonymous pipes on WinXP/2k](https://github.com/rust-lang/rust/pull/37677)
* [`mpsc::RecvTimeoutError` implements `Error`](https://github.com/rust-lang/rust/pull/37527)
* [Don’t pass overlapped handles to processes](https://github.com/rust-lang/rust/pull/38835)

[§](#cargo-81)Cargo
-------------------

* [In this release, Cargo build scripts no longer have access to the `OUT_DIR`
  environment variable at build time via `env!("OUT_DIR")`](https://github.com/rust-lang/cargo/issues/3368). They
  should instead check the variable at runtime with `std::env`. That the value
  was set at build time was a bug, and incorrect when cross-compiling. This
  change is known to cause breakage.
* [Add `--all` flag to `cargo test`](https://github.com/rust-lang/cargo/pull/3221)
* [Compile statically against the MSVC CRT](https://github.com/rust-lang/cargo/pull/3363)
* [Mix feature flags into fingerprint/metadata shorthash](https://github.com/rust-lang/cargo/pull/3102)
* [Link OpenSSL statically on OSX](https://github.com/rust-lang/cargo/pull/3311)
* [Apply new fingerprinting to build dir outputs](https://github.com/rust-lang/cargo/pull/3310)
* [Test for bad path overrides with summaries](https://github.com/rust-lang/cargo/pull/3336)
* [Require `cargo install --vers` to take a semver version](https://github.com/rust-lang/cargo/pull/3338)
* [Fix retrying crate downloads for network errors](https://github.com/rust-lang/cargo/pull/3348)
* [Implement string lookup for `build.rustflags` config key](https://github.com/rust-lang/cargo/pull/3356)
* [Emit more info on –message-format=json](https://github.com/rust-lang/cargo/pull/3319)
* [Assume `build.rs` in the same directory as `Cargo.toml` is a build script](https://github.com/rust-lang/cargo/pull/3361)
* [Don’t ignore errors in workspace manifest](https://github.com/rust-lang/cargo/pull/3409)
* [Fix `--message-format JSON` when rustc emits non-JSON warnings](https://github.com/rust-lang/cargo/pull/3410)

[§](#tooling)Tooling
--------------------

* [Test runners (binaries built with `--test`) now support a `--list` argument
  that lists the tests it contains](https://github.com/rust-lang/rust/pull/38185)
* [Test runners now support a `--exact` argument that makes the test filter
  match exactly, instead of matching only a substring of the test name](https://github.com/rust-lang/rust/pull/38181)
* [rustdoc supports a `--playground-url` flag](https://github.com/rust-lang/rust/pull/37763)
* [rustdoc provides more details about `#[should_panic]` errors](https://github.com/rust-lang/rust/pull/37749)

[§](#misc-38)Misc
-----------------

* [The Rust build system is now written in Rust](https://github.com/rust-lang/rust/pull/37817). The Makefiles may
  continue to be used in this release by passing `--disable-rustbuild` to the
  configure script, but they will be deleted soon. Note that the new build
  system uses a different on-disk layout that will likely affect any scripts
  building Rust.
* [Rust supports i686-unknown-openbsd](https://github.com/rust-lang/rust/pull/38086). Tier 3 support. No testing or
  releases.
* [Rust supports the MSP430](https://github.com/rust-lang/rust/pull/37627). Tier 3 support. No testing or releases.
* [Rust supports the ARMv5TE architecture](https://github.com/rust-lang/rust/pull/37615). Tier 3 support. No testing or
  releases.

[§](#compatibility-notes-85)Compatibility Notes
-----------------------------------------------

* [A number of minor changes to name resolution have been activated](https://github.com/rust-lang/rust/pull/37127).
  They add up to more consistent semantics, allowing for future evolution of
  Rust macros. Specified in [RFC 1560](https://github.com/rust-lang/rfcs/blob/master/text/1560-name-resolution.md), see its section on [“changes”](https://github.com/rust-lang/rfcs/blob/master/text/1560-name-resolution.md#changes-to-name-resolution-rules) for
  details of what is different. The breaking changes here have been transitioned
  through the [`legacy_imports`](https://github.com/rust-lang/rust/pull/38271) lint since 1.14, with no known regressions.
* [In this release, Cargo build scripts no longer have access to the `OUT_DIR`
  environment variable at build time via `env!("OUT_DIR")`](https://github.com/rust-lang/cargo/issues/3368). They
  should instead check the variable at runtime with `std::env`. That the value
  was set at build time was a bug, and incorrect when cross-compiling. This
  change is known to cause breakage.
* [Higher-ranked lifetimes are no longer allowed to appear *only* in associated
  types](https://github.com/rust-lang/rust/issues/33685). The [`hr_lifetime_in_assoc_type` lint](https://github.com/rust-lang/rust/issues/33685) has been a warning since
  1.10 and is now an error by default. It will become a hard error in the near
  future.
* [The semantics relating modules to file system directories are changing in
  minor ways](https://github.com/rust-lang/rust/pull/37602). This is captured in the new `legacy_directory_ownership`
  lint, which is a warning in this release, and will become a hard error in the
  future.
* [Rust-ABI symbols are no longer exported from cdylibs](https://github.com/rust-lang/rust/pull/38117)
* [Once `Peekable` peeks a `None` it will return that `None` without re-querying
  the underlying iterator](https://github.com/rust-lang/rust/pull/37834)

[§](#version-1140-2016-12-22)Version 1.14.0 (2016-12-22)
========================================================

[§](#language-85)Language
-------------------------

* [`..` matches multiple tuple fields in enum variants, structs
  and tuples](https://github.com/rust-lang/rust/pull/36843). [RFC 1492](https://github.com/rust-lang/rfcs/blob/master/text/1492-dotdot-in-patterns.md).
* [Safe `fn` items can be coerced to `unsafe fn` pointers](https://github.com/rust-lang/rust/pull/37389)
* [`use *` and `use ::*` both glob-import from the crate root](https://github.com/rust-lang/rust/pull/37367)
* [It’s now possible to call a `Vec<Box<Fn()>>` without explicit
  dereferencing](https://github.com/rust-lang/rust/pull/36822)

[§](#compiler-82)Compiler
-------------------------

* [Mark enums with non-zero discriminant as non-zero](https://github.com/rust-lang/rust/pull/37224)
* [Lower-case `static mut` names are linted like other
  statics and consts](https://github.com/rust-lang/rust/pull/37162)
* [Fix ICE on some macros in const integer positions
  (e.g. `[u8; m!()]`)](https://github.com/rust-lang/rust/pull/36819)
* [Improve error message and snippet for “did you mean `x`”](https://github.com/rust-lang/rust/pull/36798)
* [Add a panic-strategy field to the target specification](https://github.com/rust-lang/rust/pull/36794)
* [Include LLVM version in `--version --verbose`](https://github.com/rust-lang/rust/pull/37200)

[§](#compile-time-optimizations)Compile-time Optimizations
----------------------------------------------------------

* [Improve macro expansion performance](https://github.com/rust-lang/rust/pull/37569)
* [Shrink `Expr_::ExprInlineAsm`](https://github.com/rust-lang/rust/pull/37445)
* [Replace all uses of SHA-256 with BLAKE2b](https://github.com/rust-lang/rust/pull/37439)
* [Reduce the number of bytes hashed by `IchHasher`](https://github.com/rust-lang/rust/pull/37427)
* [Avoid more allocations when compiling html5ever](https://github.com/rust-lang/rust/pull/37373)
* [Use `SmallVector` in `CombineFields::instantiate`](https://github.com/rust-lang/rust/pull/37322)
* [Avoid some allocations in the macro parser](https://github.com/rust-lang/rust/pull/37318)
* [Use a faster deflate setting](https://github.com/rust-lang/rust/pull/37298)
* [Add `ArrayVec` and `AccumulateVec` to reduce heap allocations
  during interning of slices](https://github.com/rust-lang/rust/pull/37270)
* [Optimize `write_metadata`](https://github.com/rust-lang/rust/pull/37267)
* [Don’t process obligation forest cycles when stalled](https://github.com/rust-lang/rust/pull/37231)
* [Avoid many `CrateConfig` clones](https://github.com/rust-lang/rust/pull/37161)
* [Optimize `Substs::super_fold_with`](https://github.com/rust-lang/rust/pull/37108)
* [Optimize `ObligationForest`’s `NodeState` handling](https://github.com/rust-lang/rust/pull/36993)
* [Speed up `plug_leaks`](https://github.com/rust-lang/rust/pull/36917)

[§](#libraries-85)Libraries
---------------------------

* [`println!()`, with no arguments, prints newline](https://github.com/rust-lang/rust/pull/36825).
  Previously, an empty string was required to achieve the same.
* [`Wrapping` impls standard binary and unary operators, as well as
  the `Sum` and `Product` iterators](https://github.com/rust-lang/rust/pull/37356)
* [Implement `From<Cow<str>> for String` and `From<Cow<[T]>> for Vec<T>`](https://github.com/rust-lang/rust/pull/37326)
* [Improve `fold` performance for `chain`, `cloned`, `map`, and
  `VecDeque` iterators](https://github.com/rust-lang/rust/pull/37315)
* [Improve `SipHasher` performance on small values](https://github.com/rust-lang/rust/pull/37312)
* [Add Iterator trait TrustedLen to enable better FromIterator /
  Extend](https://github.com/rust-lang/rust/pull/37306)
* [Expand `.zip()` specialization to `.map()` and `.cloned()`](https://github.com/rust-lang/rust/pull/37230)
* [`ReadDir` implements `Debug`](https://github.com/rust-lang/rust/pull/37221)
* [Implement `RefUnwindSafe` for atomic types](https://github.com/rust-lang/rust/pull/37178)
* [Specialize `Vec::extend` to `Vec::extend_from_slice`](https://github.com/rust-lang/rust/pull/37094)
* [Avoid allocations in `Decoder::read_str`](https://github.com/rust-lang/rust/pull/37064)
* [`io::Error` implements `From<io::ErrorKind>`](https://github.com/rust-lang/rust/pull/37037)
* [Impl `Debug` for raw pointers to unsized data](https://github.com/rust-lang/rust/pull/36880)
* [Don’t reuse `HashMap` random seeds](https://github.com/rust-lang/rust/pull/37470)
* [The internal memory layout of `HashMap` is more cache-friendly, for
  significant improvements in some operations](https://github.com/rust-lang/rust/pull/36692)
* [`HashMap` uses less memory on 32-bit architectures](https://github.com/rust-lang/rust/pull/36595)
* [Impl `Add<{str, Cow<str>}>` for `Cow<str>`](https://github.com/rust-lang/rust/pull/36430)

[§](#cargo-82)Cargo
-------------------

* [Expose rustc cfg values to build scripts](https://github.com/rust-lang/cargo/pull/3243)
* [Allow cargo to work with read-only `CARGO_HOME`](https://github.com/rust-lang/cargo/pull/3259)
* [Fix passing –features when testing multiple packages](https://github.com/rust-lang/cargo/pull/3280)
* [Use a single profile set per workspace](https://github.com/rust-lang/cargo/pull/3249)
* [Load `replace` sections from lock files](https://github.com/rust-lang/cargo/pull/3220)
* [Ignore `panic` configuration for test/bench profiles](https://github.com/rust-lang/cargo/pull/3175)

[§](#tooling-1)Tooling
----------------------

* [rustup is the recommended Rust installation method](https://internals.rust-lang.org/t/beta-testing-rustup-rs/3316/204)
* This release includes host (rustc) builds for Linux on MIPS, PowerPC, and
  S390x. These are [tier 2](https://forge.rust-lang.org/platform-support.html) platforms and may have major defects. Follow the
  instructions on the website to install, or add the targets to an existing
  installation with `rustup target add`. The new target triples are:
  + `mips-unknown-linux-gnu`
  + `mipsel-unknown-linux-gnu`
  + `mips64-unknown-linux-gnuabi64`
  + `mips64el-unknown-linux-gnuabi64`
  + `powerpc-unknown-linux-gnu`
  + `powerpc64-unknown-linux-gnu`
  + `powerpc64le-unknown-linux-gnu`
  + `s390x-unknown-linux-gnu`
* This release includes target (std) builds for ARM Linux running MUSL
  libc. These are [tier 2](https://forge.rust-lang.org/platform-support.html) platforms and may have major defects. Add the
  following triples to an existing rustup installation with `rustup target add`:
  + `arm-unknown-linux-musleabi`
  + `arm-unknown-linux-musleabihf`
  + `armv7-unknown-linux-musleabihf`
* This release includes [experimental support for WebAssembly](https://users.rust-lang.org/t/compiling-to-the-web-with-rust-and-emscripten/7627), via
  the `wasm32-unknown-emscripten` target. This target is known to have major
  defects. Please test, report, and fix.
* rustup no longer installs documentation by default. Run `rustup component add rust-docs` to install.
* [Fix line stepping in debugger](https://github.com/rust-lang/rust/pull/37310)
* [Enable line number debuginfo in releases](https://github.com/rust-lang/rust/pull/37280)

[§](#misc-39)Misc
-----------------

* [Disable jemalloc on aarch64/powerpc/mips](https://github.com/rust-lang/rust/pull/37392)
* [Add support for Fuchsia OS](https://github.com/rust-lang/rust/pull/37313)
* [Detect local-rebuild by only MAJOR.MINOR version](https://github.com/rust-lang/rust/pull/37273)

[§](#compatibility-notes-86)Compatibility Notes
-----------------------------------------------

* [A number of forward-compatibility lints used by the compiler
  to gradually introduce language changes have been converted
  to deny by default](https://github.com/rust-lang/rust/pull/36894):
  + [“use of inaccessible extern crate erroneously allowed”](https://github.com/rust-lang/rust/issues/36886)
  + [“type parameter default erroneously allowed in invalid location”](https://github.com/rust-lang/rust/issues/36887)
  + [“detects super or self keywords at the beginning of global path”](https://github.com/rust-lang/rust/issues/36888)
  + [“two overlapping inherent impls define an item with the same name
    were erroneously allowed”](https://github.com/rust-lang/rust/issues/36889)
  + [“floating-point constants cannot be used in patterns”](https://github.com/rust-lang/rust/issues/36890)
  + [“constants of struct or enum type can only be used in a pattern if
    the struct or enum has `#[derive(PartialEq, Eq)]`”](https://github.com/rust-lang/rust/issues/36891)
  + [“lifetimes or labels named `'_` were erroneously allowed”](https://github.com/rust-lang/rust/issues/36892)
* [Prohibit patterns in trait methods without bodies](https://github.com/rust-lang/rust/pull/37378)
* [The atomic `Ordering` enum may not be matched exhaustively](https://github.com/rust-lang/rust/pull/37351)
* [Future-proofing `#[no_link]` breaks some obscure cases](https://github.com/rust-lang/rust/pull/37247)
* [The `$crate` macro variable is accepted in fewer locations](https://github.com/rust-lang/rust/pull/37213)
* [Impls specifying extra region requirements beyond the trait
  they implement are rejected](https://github.com/rust-lang/rust/pull/37167)
* [Enums may not be unsized](https://github.com/rust-lang/rust/pull/37111). Unsized enums are intended to
  work but never have. For now they are forbidden.
* [Enforce the shadowing restrictions from RFC 1560 for today’s macros](https://github.com/rust-lang/rust/pull/36767)

[§](#version-1130-2016-11-10)Version 1.13.0 (2016-11-10)
========================================================

[§](#language-86)Language
-------------------------

* [Stabilize the `?` operator](https://github.com/rust-lang/rust/pull/36995). `?` is a simple way to propagate
  errors, like the `try!` macro, described in [RFC 0243](https://github.com/rust-lang/rfcs/blob/master/text/0243-trait-based-exception-handling.md).
* [Stabilize macros in type position](https://github.com/rust-lang/rust/pull/36014). Described in [RFC 873](https://github.com/rust-lang/rfcs/blob/master/text/0873-type-macros.md).
* [Stabilize attributes on statements](https://github.com/rust-lang/rust/pull/36995). Described in [RFC 0016](https://github.com/rust-lang/rfcs/blob/master/text/0016-more-attributes.md).
* [Fix `#[derive]` for empty tuple structs/variants](https://github.com/rust-lang/rust/pull/35728)
* [Fix lifetime rules for ‘if’ conditions](https://github.com/rust-lang/rust/pull/36029)
* [Avoid loading and parsing unconfigured non-inline modules](https://github.com/rust-lang/rust/pull/36482)

[§](#compiler-83)Compiler
-------------------------

* [Add the `-C link-arg` argument](https://github.com/rust-lang/rust/pull/36574)
* [Remove the old AST-based backend from rustc\_trans](https://github.com/rust-lang/rust/pull/35764)
* [Don’t enable NEON by default on armv7 Linux](https://github.com/rust-lang/rust/pull/35814)
* [Fix debug line number info for macro expansions](https://github.com/rust-lang/rust/pull/35238)
* [Do not emit “class method” debuginfo for types that are not
  DICompositeType](https://github.com/rust-lang/rust/pull/36008)
* [Warn about multiple conflicting #[repr] hints](https://github.com/rust-lang/rust/pull/34623)
* [When sizing DST, don’t double-count nested struct prefixes](https://github.com/rust-lang/rust/pull/36351)
* [Default RUST\_MIN\_STACK to 16MiB for now](https://github.com/rust-lang/rust/pull/36505)
* [Improve rlib metadata format](https://github.com/rust-lang/rust/pull/36551). Reduces rlib size significantly.
* [Reject macros with empty repetitions to avoid infinite loop](https://github.com/rust-lang/rust/pull/36721)
* [Expand macros without recursing to avoid stack overflows](https://github.com/rust-lang/rust/pull/36214)

[§](#diagnostics)Diagnostics
----------------------------

* [Replace macro backtraces with labeled local uses](https://github.com/rust-lang/rust/pull/35702)
* [Improve error message for misplaced doc comments](https://github.com/rust-lang/rust/pull/33922)
* [Buffer unix and lock windows to prevent message interleaving](https://github.com/rust-lang/rust/pull/35975)
* [Update lifetime errors to specifically note temporaries](https://github.com/rust-lang/rust/pull/36171)
* [Special case a few colors for Windows](https://github.com/rust-lang/rust/pull/36178)
* [Suggest `use self` when such an import resolves](https://github.com/rust-lang/rust/pull/36289)
* [Be more specific when type parameter shadows primitive type](https://github.com/rust-lang/rust/pull/36338)
* Many minor improvements

[§](#compile-time-optimizations-1)Compile-time Optimizations
------------------------------------------------------------

* [Compute and cache HIR hashes at beginning](https://github.com/rust-lang/rust/pull/35854)
* [Don’t hash types in loan paths](https://github.com/rust-lang/rust/pull/36004)
* [Cache projections in trans](https://github.com/rust-lang/rust/pull/35761)
* [Optimize the parser’s last token handling](https://github.com/rust-lang/rust/pull/36527)
* [Only instantiate #[inline] functions in codegen units referencing
  them](https://github.com/rust-lang/rust/pull/36524). This leads to big improvements in cases where crates export
  define many inline functions without using them directly.
* [Lazily allocate TypedArena’s first chunk](https://github.com/rust-lang/rust/pull/36592)
* [Don’t allocate during default HashSet creation](https://github.com/rust-lang/rust/pull/36734)

[§](#stabilized-apis-81)Stabilized APIs
---------------------------------------

* [`checked_abs`](https://doc.rust-lang.org/std/primitive.i32.html#method.checked_abs)
* [`wrapping_abs`](https://doc.rust-lang.org/std/primitive.i32.html#method.wrapping_abs)
* [`overflowing_abs`](https://doc.rust-lang.org/std/primitive.i32.html#method.overflowing_abs)
* [`RefCell::try_borrow`](https://doc.rust-lang.org/std/cell/struct.RefCell.html#method.try_borrow)
* [`RefCell::try_borrow_mut`](https://doc.rust-lang.org/std/cell/struct.RefCell.html#method.try_borrow_mut)

[§](#libraries-86)Libraries
---------------------------

* [Add `assert_ne!` and `debug_assert_ne!`](https://github.com/rust-lang/rust/pull/35074)
* [Make `vec_deque::Drain`, `hash_map::Drain`, and `hash_set::Drain`
  covariant](https://github.com/rust-lang/rust/pull/35354)
* [Implement `AsRef<[T]>` for `std::slice::Iter`](https://github.com/rust-lang/rust/pull/35559)
* [Implement `Debug` for `std::vec::IntoIter`](https://github.com/rust-lang/rust/pull/35707)
* [`CString`: avoid excessive growth just to 0-terminate](https://github.com/rust-lang/rust/pull/35871)
* [Implement `CoerceUnsized` for `{Cell, RefCell, UnsafeCell}`](https://github.com/rust-lang/rust/pull/35627)
* [Use arc4rand on FreeBSD](https://github.com/rust-lang/rust/pull/35884)
* [memrchr: Correct aligned offset computation](https://github.com/rust-lang/rust/pull/35969)
* [Improve Demangling of Rust Symbols](https://github.com/rust-lang/rust/pull/36059)
* [Use monotonic time in condition variables](https://github.com/rust-lang/rust/pull/35048)
* [Implement `Debug` for `std::path::{Components,Iter}`](https://github.com/rust-lang/rust/pull/36101)
* [Implement conversion traits for `char`](https://github.com/rust-lang/rust/pull/35755)
* [Fix illegal instruction caused by overflow in channel cloning](https://github.com/rust-lang/rust/pull/36104)
* [Zero first byte of CString on drop](https://github.com/rust-lang/rust/pull/36264)
* [Inherit overflow checks for sum and product](https://github.com/rust-lang/rust/pull/36372)
* [Add missing Eq implementations](https://github.com/rust-lang/rust/pull/36423)
* [Implement `Debug` for `DirEntry`](https://github.com/rust-lang/rust/pull/36631)
* [When `getaddrinfo` returns `EAI_SYSTEM` retrieve actual error from
  `errno`](https://github.com/rust-lang/rust/pull/36754)
* [`SipHasher`](https://doc.rust-lang.org/std/hash/struct.SipHasher.html) is deprecated. Use [`DefaultHasher`](https://doc.rust-lang.org/std/collections/hash_map/struct.DefaultHasher.html).
* [Implement more traits for `std::io::ErrorKind`](https://github.com/rust-lang/rust/pull/35911)
* [Optimize BinaryHeap bounds checking](https://github.com/rust-lang/rust/pull/36072)
* [Work around pointer aliasing issue in `Vec::extend_from_slice`,
  `extend_with_element`](https://github.com/rust-lang/rust/pull/36355)
* [Fix overflow checking in unsigned pow()](https://github.com/rust-lang/rust/pull/34942)

[§](#cargo-83)Cargo
-------------------

* This release includes security fixes to both curl and OpenSSL.
* [Fix transitive doctests when panic=abort](https://github.com/rust-lang/cargo/pull/3021)
* [Add –all-features flag to cargo](https://github.com/rust-lang/cargo/pull/3038)
* [Reject path-based dependencies in `cargo package`](https://github.com/rust-lang/cargo/pull/3060)
* [Don’t parse the home directory more than once](https://github.com/rust-lang/cargo/pull/3078)
* [Don’t try to generate Cargo.lock on empty workspaces](https://github.com/rust-lang/cargo/pull/3092)
* [Update OpenSSL to 1.0.2j](https://github.com/rust-lang/cargo/pull/3121)
* [Add license and license\_file to cargo metadata output](https://github.com/rust-lang/cargo/pull/3110)
* [Make crates-io registry URL optional in config; ignore all changes to
  source.crates-io](https://github.com/rust-lang/cargo/pull/3089)
* [Don’t download dependencies from other platforms](https://github.com/rust-lang/cargo/pull/3123)
* [Build transitive dev-dependencies when needed](https://github.com/rust-lang/cargo/pull/3125)
* [Add support for per-target rustflags in .cargo/config](https://github.com/rust-lang/cargo/pull/3157)
* [Avoid updating registry when adding existing deps](https://github.com/rust-lang/cargo/pull/3144)
* [Warn about path overrides that won’t work](https://github.com/rust-lang/cargo/pull/3136)
* [Use workspaces during `cargo install`](https://github.com/rust-lang/cargo/pull/3146)
* [Leak mspdbsrv.exe processes on Windows](https://github.com/rust-lang/cargo/pull/3162)
* [Add –message-format flag](https://github.com/rust-lang/cargo/pull/3000)
* [Pass target environment for rustdoc](https://github.com/rust-lang/cargo/pull/3205)
* [Use `CommandExt::exec` for `cargo run` on Unix](https://github.com/rust-lang/cargo/pull/2818)
* [Update curl and curl-sys](https://github.com/rust-lang/cargo/pull/3241)
* [Call rustdoc test with the correct cfg flags of a package](https://github.com/rust-lang/cargo/pull/3242)

[§](#tooling-2)Tooling
----------------------

* [rustdoc: Add the `--sysroot` argument](https://github.com/rust-lang/rust/pull/36586)
* [rustdoc: Fix a couple of issues with the search results](https://github.com/rust-lang/rust/pull/35655)
* [rustdoc: remove the `!` from macro URLs and titles](https://github.com/rust-lang/rust/pull/35234)
* [gdb: Fix pretty-printing special-cased Rust types](https://github.com/rust-lang/rust/pull/35585)
* [rustdoc: Filter more incorrect methods inherited through Deref](https://github.com/rust-lang/rust/pull/36266)

[§](#misc-40)Misc
-----------------

* [Remove unmaintained style guide](https://github.com/rust-lang/rust/pull/35124)
* [Add s390x support](https://github.com/rust-lang/rust/pull/36369)
* [Initial work at Haiku OS support](https://github.com/rust-lang/rust/pull/36727)
* [Add mips-uclibc targets](https://github.com/rust-lang/rust/pull/35734)
* [Crate-ify compiler-rt into compiler-builtins](https://github.com/rust-lang/rust/pull/35021)
* [Add rustc version info (git hash + date) to dist tarball](https://github.com/rust-lang/rust/pull/36213)
* Many documentation improvements

[§](#compatibility-notes-87)Compatibility Notes
-----------------------------------------------

* [`SipHasher`](https://doc.rust-lang.org/std/hash/struct.SipHasher.html) is deprecated. Use [`DefaultHasher`](https://doc.rust-lang.org/std/collections/hash_map/struct.DefaultHasher.html).
* [Deny (by default) transmuting from fn item types to pointer-sized
  types](https://github.com/rust-lang/rust/pull/34923). Continuing the long transition to zero-sized fn items,
  per [RFC 401](https://github.com/rust-lang/rfcs/blob/master/text/0401-coercions.md).
* [Fix `#[derive]` for empty tuple structs/variants](https://github.com/rust-lang/rust/pull/35728).
  Part of [RFC 1506](https://github.com/rust-lang/rfcs/pull/1506).
* [Issue deprecation warnings for safe accesses to extern statics](https://github.com/rust-lang/rust/pull/36173)
* [Fix lifetime rules for ‘if’ conditions](https://github.com/rust-lang/rust/pull/36029).
* [Inherit overflow checks for sum and product](https://github.com/rust-lang/rust/pull/36372).
* [Forbid user-defined macros named “macro\_rules”](https://github.com/rust-lang/rust/pull/36730).

[§](#version-1121-2016-10-20)Version 1.12.1 (2016-10-20)
========================================================

[§](#regression-fixes)Regression Fixes
--------------------------------------

* [ICE: ‘rustc’ panicked at ‘assertion failed: concrete\_substs.is\_normalized\_for\_trans()’ #36381](https://github.com/rust-lang/rust/issues/36381)
* [Confusion with double negation and booleans](https://github.com/rust-lang/rust/issues/36856)
* [rustc 1.12.0 fails with SIGSEGV in release mode (syn crate 0.8.0)](https://github.com/rust-lang/rust/issues/36875)
* [Rustc 1.12.0 Windows build of `ethcore` crate fails with LLVM error](https://github.com/rust-lang/rust/issues/36924)
* [1.12.0: High memory usage when linking in release mode with debug info](https://github.com/rust-lang/rust/issues/36926)
* [Corrupted memory after updated to 1.12](https://github.com/rust-lang/rust/issues/36936)
* [“Let NullaryConstructor = something;” causes internal compiler error: “tried to overwrite interned AdtDef”](https://github.com/rust-lang/rust/issues/37026)
* [Fix ICE: inject bitcast if types mismatch for invokes/calls/stores](https://github.com/rust-lang/rust/issues/37112)
* [debuginfo: Handle spread\_arg case in MIR-trans in a more stable way.](https://github.com/rust-lang/rust/issues/37153)

[§](#version-1120-2016-09-29)Version 1.12.0 (2016-09-29)
========================================================

[§](#highlights)Highlights
--------------------------

* [`rustc` translates code to LLVM IR via its own “middle” IR (MIR)](https://github.com/rust-lang/rust/pull/34096).
  This translation pass is far simpler than the previous AST->LLVM pass, and
  creates opportunities to perform new optimizations directly on the MIR. It
  was previously described [on the Rust blog](https://blog.rust-lang.org/2016/04/19/MIR.html).
* [`rustc` presents a new, more readable error format, along with
  machine-readable JSON error output for use by IDEs](https://github.com/rust-lang/rust/pull/35401).
  Most common editors supporting Rust have been updated to work with it. It was
  previously described [on the Rust blog](https://blog.rust-lang.org/2016/08/10/Shape-of-errors-to-come.html).

[§](#compiler-84)Compiler
-------------------------

* [`rustc` translates code to LLVM IR via its own “middle” IR (MIR)](https://github.com/rust-lang/rust/pull/34096).
  This translation pass is far simpler than the previous AST->LLVM pass, and
  creates opportunities to perform new optimizations directly on the MIR. It
  was previously described [on the Rust blog](https://blog.rust-lang.org/2016/04/19/MIR.html).
* [Print the Rust target name, not the LLVM target name, with
  `--print target-list`](https://github.com/rust-lang/rust/pull/35489)
* [The computation of `TypeId` is correct in some cases where it was previously
  producing inconsistent results](https://github.com/rust-lang/rust/pull/35267)
* [The `mips-unknown-linux-gnu` target uses hardware floating point by default](https://github.com/rust-lang/rust/pull/34910)
* [The `rustc` arguments, `--print target-cpus`, `--print target-features`,
  `--print relocation-models`, and `--print code-models` print the available
  options to the `-C target-cpu`, `-C target-feature`, `-C relocation-model` and
  `-C code-model` code generation arguments](https://github.com/rust-lang/rust/pull/34845)
* [`rustc` supports three new MUSL targets on ARM: `arm-unknown-linux-musleabi`,
  `arm-unknown-linux-musleabihf`, and `armv7-unknown-linux-musleabihf`](https://github.com/rust-lang/rust/pull/35060).
  These targets produce statically-linked binaries. There are no binary release
  builds yet though.

[§](#diagnostics-1)Diagnostics
------------------------------

* [`rustc` presents a new, more readable error format, along with
  machine-readable JSON error output for use by IDEs](https://github.com/rust-lang/rust/pull/35401).
  Most common editors supporting Rust have been updated to work with it. It was
  previously described [on the Rust blog](https://blog.rust-lang.org/2016/08/10/Shape-of-errors-to-come.html).
* [In error descriptions, references are now described in plain English,
  instead of as “&-ptr”](https://github.com/rust-lang/rust/pull/35611)
* [In error type descriptions, unknown numeric types are named `{integer}` or
  `{float}` instead of `_`](https://github.com/rust-lang/rust/pull/35080)
* [`rustc` emits a clearer error when inner attributes follow a doc comment](https://github.com/rust-lang/rust/pull/34676)

[§](#language-87)Language
-------------------------

* [`macro_rules!` invocations can be made within `macro_rules!` invocations](https://github.com/rust-lang/rust/pull/34925)
* [`macro_rules!` meta-variables are hygienic](https://github.com/rust-lang/rust/pull/35453)
* [`macro_rules!` `tt` matchers can be reparsed correctly, making them much more
  useful](https://github.com/rust-lang/rust/pull/34908)
* [`macro_rules!` `stmt` matchers correctly consume the entire contents when
  inside non-braces invocations](https://github.com/rust-lang/rust/pull/34886)
* [Semicolons are properly required as statement delimiters inside
  `macro_rules!` invocations](https://github.com/rust-lang/rust/pull/34660)
* [`cfg_attr` works on `path` attributes](https://github.com/rust-lang/rust/pull/34546)

[§](#stabilized-apis-82)Stabilized APIs
---------------------------------------

* [`Cell::as_ptr`](https://doc.rust-lang.org/std/cell/struct.Cell.html#method.as_ptr)
* [`RefCell::as_ptr`](https://doc.rust-lang.org/std/cell/struct.RefCell.html#method.as_ptr)
* [`IpAddr::is_unspecified`](https://doc.rust-lang.org/std/net/enum.IpAddr.html#method.is_unspecified)
* [`IpAddr::is_loopback`](https://doc.rust-lang.org/std/net/enum.IpAddr.html#method.is_loopback)
* [`IpAddr::is_multicast`](https://doc.rust-lang.org/std/net/enum.IpAddr.html#method.is_multicast)
* [`Ipv4Addr::is_unspecified`](https://doc.rust-lang.org/std/net/struct.Ipv4Addr.html#method.is_unspecified)
* [`Ipv6Addr::octets`](https://doc.rust-lang.org/std/net/struct.Ipv6Addr.html#method.octets)
* [`LinkedList::contains`](https://doc.rust-lang.org/std/collections/linked_list/struct.LinkedList.html#method.contains)
* [`VecDeque::contains`](https://doc.rust-lang.org/std/collections/vec_deque/struct.VecDeque.html#method.contains)
* [`ExitStatusExt::from_raw`](https://doc.rust-lang.org/std/os/unix/process/trait.ExitStatusExt.html#tymethod.from_raw).
  Both on Unix and Windows.
* [`Receiver::recv_timeout`](https://doc.rust-lang.org/std/sync/mpsc/struct.Receiver.html#method.recv_timeout)
* [`RecvTimeoutError`](https://doc.rust-lang.org/std/sync/mpsc/enum.RecvTimeoutError.html)
* [`BinaryHeap::peek_mut`](https://doc.rust-lang.org/std/collections/binary_heap/struct.BinaryHeap.html#method.peek_mut)
* [`PeekMut`](https://doc.rust-lang.org/std/collections/binary_heap/struct.PeekMut.html)
* [`iter::Product`](https://doc.rust-lang.org/std/iter/trait.Product.html)
* [`iter::Sum`](https://doc.rust-lang.org/std/iter/trait.Sum.html)
* [`OccupiedEntry::remove_entry`](https://doc.rust-lang.org/std/collections/btree_map/struct.OccupiedEntry.html#method.remove_entry)
* [`VacantEntry::into_key`](https://doc.rust-lang.org/std/collections/btree_map/struct.VacantEntry.html#method.into_key)

[§](#libraries-87)Libraries
---------------------------

* [The `format!` macro and friends now allow a single argument to be formatted
  in multiple styles](https://github.com/rust-lang/rust/pull/33642)
* [The lifetime bounds on `[T]::binary_search_by` and
  `[T]::binary_search_by_key` have been adjusted to be more flexible](https://github.com/rust-lang/rust/pull/34762)
* [`Option` implements `From` for its contained type](https://github.com/rust-lang/rust/pull/34828)
* [`Cell`, `RefCell` and `UnsafeCell` implement `From` for their contained type](https://github.com/rust-lang/rust/pull/35392)
* [`RwLock` panics if the reader count overflows](https://github.com/rust-lang/rust/pull/35378)
* [`vec_deque::Drain`, `hash_map::Drain` and `hash_set::Drain` are covariant](https://github.com/rust-lang/rust/pull/35354)
* [`vec::Drain` and `binary_heap::Drain` are covariant](https://github.com/rust-lang/rust/pull/34951)
* [`Cow<str>` implements `FromIterator` for `char`, `&str` and `String`](https://github.com/rust-lang/rust/pull/35064)
* [Sockets on Linux are correctly closed in subprocesses via `SOCK_CLOEXEC`](https://github.com/rust-lang/rust/pull/34946)
* [`hash_map::Entry`, `hash_map::VacantEntry` and `hash_map::OccupiedEntry`
  implement `Debug`](https://github.com/rust-lang/rust/pull/34937)
* [`btree_map::Entry`, `btree_map::VacantEntry` and `btree_map::OccupiedEntry`
  implement `Debug`](https://github.com/rust-lang/rust/pull/34885)
* [`String` implements `AddAssign`](https://github.com/rust-lang/rust/pull/34890)
* [Variadic `extern fn` pointers implement the `Clone`, `PartialEq`, `Eq`,
  `PartialOrd`, `Ord`, `Hash`, `fmt::Pointer`, and `fmt::Debug` traits](https://github.com/rust-lang/rust/pull/34879)
* [`FileType` implements `Debug`](https://github.com/rust-lang/rust/pull/34757)
* [References to `Mutex` and `RwLock` are unwind-safe](https://github.com/rust-lang/rust/pull/34756)
* [`mpsc::sync_channel` `Receiver`s return any available message before
  reporting a disconnect](https://github.com/rust-lang/rust/pull/34731)
* [Unicode definitions have been updated to 9.0](https://github.com/rust-lang/rust/pull/34599)
* [`env` iterators implement `DoubleEndedIterator`](https://github.com/rust-lang/rust/pull/33312)

[§](#cargo-84)Cargo
-------------------

* [Support local mirrors of registries](https://github.com/rust-lang/cargo/pull/2857)
* [Add support for command aliases](https://github.com/rust-lang/cargo/pull/2679)
* [Allow `opt-level="s"` / `opt-level="z"` in profile overrides](https://github.com/rust-lang/cargo/pull/3007)
* [Make `cargo doc --open --target` work as expected](https://github.com/rust-lang/cargo/pull/2988)
* [Speed up noop registry updates](https://github.com/rust-lang/cargo/pull/2974)
* [Update OpenSSL](https://github.com/rust-lang/cargo/pull/2971)
* [Fix `--panic=abort` with plugins](https://github.com/rust-lang/cargo/pull/2954)
* [Always pass `-C metadata` to the compiler](https://github.com/rust-lang/cargo/pull/2946)
* [Fix depending on git repos with workspaces](https://github.com/rust-lang/cargo/pull/2938)
* [Add a `--lib` flag to `cargo new`](https://github.com/rust-lang/cargo/pull/2921)
* [Add `http.cainfo` for custom certs](https://github.com/rust-lang/cargo/pull/2917)
* [Indicate the compilation profile after compiling](https://github.com/rust-lang/cargo/pull/2909)
* [Allow enabling features for dependencies with `--features`](https://github.com/rust-lang/cargo/pull/2876)
* [Add `--jobs` flag to `cargo package`](https://github.com/rust-lang/cargo/pull/2867)
* [Add `--dry-run` to `cargo publish`](https://github.com/rust-lang/cargo/pull/2849)
* [Add support for `RUSTDOCFLAGS`](https://github.com/rust-lang/cargo/pull/2794)

[§](#performance)Performance
----------------------------

* [`panic::catch_unwind` is more optimized](https://github.com/rust-lang/rust/pull/35444)
* [`panic::catch_unwind` no longer accesses thread-local storage on entry](https://github.com/rust-lang/rust/pull/34866)

[§](#tooling-3)Tooling
----------------------

* [Test binaries now support a `--test-threads` argument to specify the number
  of threads used to run tests, and which acts the same as the
  `RUST_TEST_THREADS` environment variable](https://github.com/rust-lang/rust/pull/35414)
* [The test runner now emits a warning when tests run over 60 seconds](https://github.com/rust-lang/rust/pull/35405)
* [rustdoc: Fix methods in search results](https://github.com/rust-lang/rust/pull/34752)
* [`rust-lldb` warns about unsupported versions of LLDB](https://github.com/rust-lang/rust/pull/34646)
* [Rust releases now come with source packages that can be installed by rustup
  via `rustup component add rust-src`](https://github.com/rust-lang/rust/pull/34366).
  The resulting source code can be used by tools and IDES, located in the
  sysroot under `lib/rustlib/src`.

[§](#misc-41)Misc
-----------------

* [The compiler can now be built against LLVM 3.9](https://github.com/rust-lang/rust/pull/35594)
* Many minor improvements to the documentation.
* [The Rust exception handling “personality” routine is now written in Rust](https://github.com/rust-lang/rust/pull/34832)

[§](#compatibility-notes-88)Compatibility Notes
-----------------------------------------------

* [When printing Windows `OsStr`s, unpaired surrogate codepoints are escaped
  with the lowercase format instead of the uppercase](https://github.com/rust-lang/rust/pull/35084)
* [When formatting strings, if “precision” is specified, the “fill”,
  “align” and “width” specifiers are no longer ignored](https://github.com/rust-lang/rust/pull/34544)
* [The `Debug` impl for strings no longer escapes all non-ASCII characters](https://github.com/rust-lang/rust/pull/34485)

[§](#version-1110-2016-08-18)Version 1.11.0 (2016-08-18)
========================================================

[§](#language-88)Language
-------------------------

* [Support nested `cfg_attr` attributes](https://github.com/rust-lang/rust/pull/34216)
* [Allow statement-generating braced macro invocations at the end of blocks](https://github.com/rust-lang/rust/pull/34436)
* [Macros can be expanded inside of trait definitions](https://github.com/rust-lang/rust/pull/34213)
* [`#[macro_use]` works properly when it is itself expanded from a macro](https://github.com/rust-lang/rust/pull/34032)

[§](#stabilized-apis-83)Stabilized APIs
---------------------------------------

* [`BinaryHeap::append`](https://doc.rust-lang.org/std/collections/binary_heap/struct.BinaryHeap.html#method.append)
* [`BTreeMap::append`](https://doc.rust-lang.org/std/collections/btree_map/struct.BTreeMap.html#method.append)
* [`BTreeMap::split_off`](https://doc.rust-lang.org/std/collections/btree_map/struct.BTreeMap.html#method.split_off)
* [`BTreeSet::append`](https://doc.rust-lang.org/std/collections/btree_set/struct.BTreeSet.html#method.append)
* [`BTreeSet::split_off`](https://doc.rust-lang.org/std/collections/btree_set/struct.BTreeSet.html#method.split_off)
* [`f32::to_degrees`](https://doc.rust-lang.org/std/primitive.f32.html#method.to_degrees)
  (in libcore - previously stabilized in libstd)
* [`f32::to_radians`](https://doc.rust-lang.org/std/primitive.f32.html#method.to_radians)
  (in libcore - previously stabilized in libstd)
* [`f64::to_degrees`](https://doc.rust-lang.org/std/primitive.f64.html#method.to_degrees)
  (in libcore - previously stabilized in libstd)
* [`f64::to_radians`](https://doc.rust-lang.org/std/primitive.f64.html#method.to_radians)
  (in libcore - previously stabilized in libstd)
* [`Iterator::sum`](https://doc.rust-lang.org/std/iter/trait.Iterator.html#method.sum)
* [`Iterator::product`](https://doc.rust-lang.org/std/iter/trait.Iterator.html#method.product)
* [`Cell::get_mut`](https://doc.rust-lang.org/std/cell/struct.Cell.html#method.get_mut)
* [`RefCell::get_mut`](https://doc.rust-lang.org/std/cell/struct.RefCell.html#method.get_mut)

[§](#libraries-88)Libraries
---------------------------

* [The `thread_local!` macro supports multiple definitions in a single
  invocation, and can apply attributes](https://github.com/rust-lang/rust/pull/34077)
* [`Cow` implements `Default`](https://github.com/rust-lang/rust/pull/34305)
* [`Wrapping` implements binary, octal, lower-hex and upper-hex
  `Display` formatting](https://github.com/rust-lang/rust/pull/34190)
* [The range types implement `Hash`](https://github.com/rust-lang/rust/pull/34180)
* [`lookup_host` ignores unknown address types](https://github.com/rust-lang/rust/pull/34067)
* [`assert_eq!` accepts a custom error message, like `assert!` does](https://github.com/rust-lang/rust/pull/33976)
* [The main thread is now called “main” instead of “<main>”](https://github.com/rust-lang/rust/pull/33803)

[§](#cargo-85)Cargo
-------------------

* [Disallow specifying features of transitive deps](https://github.com/rust-lang/cargo/pull/2821)
* [Add color support for Windows consoles](https://github.com/rust-lang/cargo/pull/2804)
* [Fix `harness = false` on `[lib]` sections](https://github.com/rust-lang/cargo/pull/2795)
* [Don’t panic when `links` contains a ‘.’](https://github.com/rust-lang/cargo/pull/2787)
* [Build scripts can emit warnings](https://github.com/rust-lang/cargo/pull/2630),
  and `-vv` prints warnings for all crates.
* [Ignore file locks on OS X NFS mounts](https://github.com/rust-lang/cargo/pull/2720)
* [Don’t warn about `package.metadata` keys](https://github.com/rust-lang/cargo/pull/2668).
  This provides room for expansion by arbitrary tools.
* [Add support for cdylib crate types](https://github.com/rust-lang/cargo/pull/2741)
* [Prevent publishing crates when files are dirty](https://github.com/rust-lang/cargo/pull/2781)
* [Don’t fetch all crates on clean](https://github.com/rust-lang/cargo/pull/2704)
* [Propagate –color option to rustc](https://github.com/rust-lang/cargo/pull/2779)
* [Fix `cargo doc --open` on Windows](https://github.com/rust-lang/cargo/pull/2780)
* [Improve autocompletion](https://github.com/rust-lang/cargo/pull/2772)
* [Configure colors of stderr as well as stdout](https://github.com/rust-lang/cargo/pull/2739)

[§](#performance-1)Performance
------------------------------

* [Caching projections speeds up type check dramatically for some
  workloads](https://github.com/rust-lang/rust/pull/33816)
* [The default `HashMap` hasher is SipHash 1-3 instead of SipHash 2-4](https://github.com/rust-lang/rust/pull/33940)
  This hasher is faster, but is believed to provide sufficient
  protection from collision attacks.
* [Comparison of `Ipv4Addr` is 10x faster](https://github.com/rust-lang/rust/pull/33891)

[§](#rustdoc-32)Rustdoc
-----------------------

* [Fix empty implementation section on some module pages](https://github.com/rust-lang/rust/pull/34536)
* [Fix inlined renamed re-exports in import lists](https://github.com/rust-lang/rust/pull/34479)
* [Fix search result layout for enum variants and struct fields](https://github.com/rust-lang/rust/pull/34477)
* [Fix issues with source links to external crates](https://github.com/rust-lang/rust/pull/34387)
* [Fix redirect pages for renamed re-exports](https://github.com/rust-lang/rust/pull/34245)

[§](#tooling-4)Tooling
----------------------

* [rustc is better at finding the MSVC toolchain](https://github.com/rust-lang/rust/pull/34492)
* [When emitting debug info, rustc emits frame pointers for closures,
  shims and glue, as it does for all other functions](https://github.com/rust-lang/rust/pull/33909)
* [rust-lldb warns about unsupported versions of LLDB](https://github.com/rust-lang/rust/pull/34646)
* Many more errors have been given error codes and extended
  explanations
* API documentation continues to be improved, with many new examples

[§](#misc-42)Misc
-----------------

* [rustc no longer hangs when dependencies recursively re-export
  submodules](https://github.com/rust-lang/rust/pull/34542)
* [rustc requires LLVM 3.7+](https://github.com/rust-lang/rust/pull/34104)
* [The ‘How Safe and Unsafe Interact’ chapter of The Rustonomicon was
  rewritten](https://github.com/rust-lang/rust/pull/33895)
* [rustc support 16-bit pointer sizes](https://github.com/rust-lang/rust/pull/33460).
  No targets use this yet, but it works toward AVR support.

[§](#compatibility-notes-89)Compatibility Notes
-----------------------------------------------

* [`const`s and `static`s may not have unsized types](https://github.com/rust-lang/rust/pull/34443)
* [The new follow-set rules that place restrictions on `macro_rules!`
  in order to ensure syntax forward-compatibility have been enabled](https://github.com/rust-lang/rust/pull/33982)
  This was an [amendment to RFC 550](https://github.com/rust-lang/rfcs/pull/1384),
  and has been a warning since 1.10.
* [`cfg` attribute process has been refactored to fix various bugs](https://github.com/rust-lang/rust/pull/33706).
  This causes breakage in some corner cases.

[§](#version-1100-2016-07-07)Version 1.10.0 (2016-07-07)
========================================================

[§](#language-89)Language
-------------------------

* [`Copy` types are required to have a trivial implementation of `Clone`](https://github.com/rust-lang/rust/pull/33420).
  [RFC 1521](https://github.com/rust-lang/rfcs/blob/master/text/1521-copy-clone-semantics.md).
* [Single-variant enums support the `#[repr(..)]` attribute](https://github.com/rust-lang/rust/pull/33355).
* [Fix `#[derive(RustcEncodable)]` in the presence of other `encode` methods](https://github.com/rust-lang/rust/pull/32908).
* [`panic!` can be converted to a runtime abort with the
  `-C panic=abort` flag](https://github.com/rust-lang/rust/pull/32900).
  [RFC 1513](https://github.com/rust-lang/rfcs/blob/master/text/1513-less-unwinding.md).
* [Add a new crate type, ‘cdylib’](https://github.com/rust-lang/rust/pull/33553).
  cdylibs are dynamic libraries suitable for loading by non-Rust hosts.
  [RFC 1510](https://github.com/rust-lang/rfcs/blob/master/text/1510-cdylib.md).
  Note that Cargo does not yet directly support cdylibs.

[§](#stabilized-apis-84)Stabilized APIs
---------------------------------------

* `os::windows::fs::OpenOptionsExt::access_mode`
* `os::windows::fs::OpenOptionsExt::share_mode`
* `os::windows::fs::OpenOptionsExt::custom_flags`
* `os::windows::fs::OpenOptionsExt::attributes`
* `os::windows::fs::OpenOptionsExt::security_qos_flags`
* `os::unix::fs::OpenOptionsExt::custom_flags`
* [`sync::Weak::new`](http://doc.rust-lang.org/alloc/arc/struct.Weak.html#method.new)
* `Default for sync::Weak`
* [`panic::set_hook`](http://doc.rust-lang.org/std/panic/fn.set_hook.html)
* [`panic::take_hook`](http://doc.rust-lang.org/std/panic/fn.take_hook.html)
* [`panic::PanicInfo`](http://doc.rust-lang.org/std/panic/struct.PanicInfo.html)
* [`panic::PanicInfo::payload`](http://doc.rust-lang.org/std/panic/struct.PanicInfo.html#method.payload)
* [`panic::PanicInfo::location`](http://doc.rust-lang.org/std/panic/struct.PanicInfo.html#method.location)
* [`panic::Location`](http://doc.rust-lang.org/std/panic/struct.Location.html)
* [`panic::Location::file`](http://doc.rust-lang.org/std/panic/struct.Location.html#method.file)
* [`panic::Location::line`](http://doc.rust-lang.org/std/panic/struct.Location.html#method.line)
* [`ffi::CStr::from_bytes_with_nul`](http://doc.rust-lang.org/std/ffi/struct.CStr.html#method.from_bytes_with_nul)
* [`ffi::CStr::from_bytes_with_nul_unchecked`](http://doc.rust-lang.org/std/ffi/struct.CStr.html#method.from_bytes_with_nul_unchecked)
* [`ffi::FromBytesWithNulError`](http://doc.rust-lang.org/std/ffi/struct.FromBytesWithNulError.html)
* [`fs::Metadata::modified`](http://doc.rust-lang.org/std/fs/struct.Metadata.html#method.modified)
* [`fs::Metadata::accessed`](http://doc.rust-lang.org/std/fs/struct.Metadata.html#method.accessed)
* [`fs::Metadata::created`](http://doc.rust-lang.org/std/fs/struct.Metadata.html#method.created)
* `sync::atomic::Atomic{Usize,Isize,Bool,Ptr}::compare_exchange`
* `sync::atomic::Atomic{Usize,Isize,Bool,Ptr}::compare_exchange_weak`
* `collections::{btree,hash}_map::{Occupied,Vacant,}Entry::key`
* `os::unix::net::{UnixStream, UnixListener, UnixDatagram, SocketAddr}`
* [`SocketAddr::is_unnamed`](http://doc.rust-lang.org/std/os/unix/net/struct.SocketAddr.html#method.is_unnamed)
* [`SocketAddr::as_pathname`](http://doc.rust-lang.org/std/os/unix/net/struct.SocketAddr.html#method.as_pathname)
* [`UnixStream::connect`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixStream.html#method.connect)
* [`UnixStream::pair`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixStream.html#method.pair)
* [`UnixStream::try_clone`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixStream.html#method.try_clone)
* [`UnixStream::local_addr`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixStream.html#method.local_addr)
* [`UnixStream::peer_addr`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixStream.html#method.peer_addr)
* [`UnixStream::set_read_timeout`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixStream.html#method.read_timeout)
* [`UnixStream::set_write_timeout`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixStream.html#method.write_timeout)
* [`UnixStream::read_timeout`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixStream.html#method.read_timeout)
* [`UnixStream::write_timeout`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixStream.html#method.write_timeout)
* [`UnixStream::set_nonblocking`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixStream.html#method.set_nonblocking)
* [`UnixStream::take_error`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixStream.html#method.take_error)
* [`UnixStream::shutdown`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixStream.html#method.shutdown)
* Read/Write/RawFd impls for `UnixStream`
* [`UnixListener::bind`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixListener.html#method.bind)
* [`UnixListener::accept`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixListener.html#method.accept)
* [`UnixListener::try_clone`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixListener.html#method.try_clone)
* [`UnixListener::local_addr`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixListener.html#method.local_addr)
* [`UnixListener::set_nonblocking`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixListener.html#method.set_nonblocking)
* [`UnixListener::take_error`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixListener.html#method.take_error)
* [`UnixListener::incoming`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixListener.html#method.incoming)
* RawFd impls for `UnixListener`
* [`UnixDatagram::bind`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.bind)
* [`UnixDatagram::unbound`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.unbound)
* [`UnixDatagram::pair`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.pair)
* [`UnixDatagram::connect`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.connect)
* [`UnixDatagram::try_clone`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.try_clone)
* [`UnixDatagram::local_addr`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.local_addr)
* [`UnixDatagram::peer_addr`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.peer_addr)
* [`UnixDatagram::recv_from`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.recv_from)
* [`UnixDatagram::recv`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.recv)
* [`UnixDatagram::send_to`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.send_to)
* [`UnixDatagram::send`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.send)
* [`UnixDatagram::set_read_timeout`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.set_read_timeout)
* [`UnixDatagram::set_write_timeout`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.set_write_timeout)
* [`UnixDatagram::read_timeout`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.read_timeout)
* [`UnixDatagram::write_timeout`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.write_timeout)
* [`UnixDatagram::set_nonblocking`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.set_nonblocking)
* [`UnixDatagram::take_error`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.take_error)
* [`UnixDatagram::shutdown`](http://doc.rust-lang.org/std/os/unix/net/struct.UnixDatagram.html#method.shutdown)
* RawFd impls for `UnixDatagram`
* `{BTree,Hash}Map::values_mut`
* [`<[_]>::binary_search_by_key`](http://doc.rust-lang.org/std/primitive.slice.html#method.binary_search_by_key)

[§](#libraries-89)Libraries
---------------------------

* [The `abs_sub` method of floats is deprecated](https://github.com/rust-lang/rust/pull/33664).
  The semantics of this minor method are subtle and probably not what
  most people want.
* [Add implementation of Ord for Cell and RefCell where T: Ord](https://github.com/rust-lang/rust/pull/33306).
* [On Linux, if `HashMap`s can’t be initialized with `getrandom` they
  will fall back to `/dev/urandom` temporarily to avoid blocking
  during early boot](https://github.com/rust-lang/rust/pull/33086).
* [Implemented negation for wrapping numerals](https://github.com/rust-lang/rust/pull/33067).
* [Implement `Clone` for `binary_heap::IntoIter`](https://github.com/rust-lang/rust/pull/33050).
* [Implement `Display` and `Hash` for `std::num::Wrapping`](https://github.com/rust-lang/rust/pull/33023).
* [Add `Default` implementation for `&CStr`, `CString`](https://github.com/rust-lang/rust/pull/32990).
* [Implement `From<Vec<T>>` and `Into<Vec<T>>` for `VecDeque<T>`](https://github.com/rust-lang/rust/pull/32866).
* [Implement `Default` for `UnsafeCell`, `fmt::Error`, `Condvar`,
  `Mutex`, `RwLock`](https://github.com/rust-lang/rust/pull/32785).

[§](#cargo-86)Cargo
-------------------

* [Cargo.toml supports the `profile.*.panic` option](https://github.com/rust-lang/cargo/pull/2687).
  This controls the runtime behavior of the `panic!` macro
  and can be either “unwind” (the default), or “abort”.
  [RFC 1513](https://github.com/rust-lang/rfcs/blob/master/text/1513-less-unwinding.md).
* [Don’t throw away errors with `-p` arguments](https://github.com/rust-lang/cargo/pull/2723).
* [Report status to stderr instead of stdout](https://github.com/rust-lang/cargo/pull/2693).
* [Build scripts are passed a `CARGO_MANIFEST_LINKS` environment
  variable that corresponds to the `links` field of the manifest](https://github.com/rust-lang/cargo/pull/2710).
* [Ban keywords from crate names](https://github.com/rust-lang/cargo/pull/2707).
* [Canonicalize `CARGO_HOME` on Windows](https://github.com/rust-lang/cargo/pull/2604).
* [Retry network requests](https://github.com/rust-lang/cargo/pull/2396).
  By default they are retried twice, which can be customized with the
  `net.retry` value in `.cargo/config`.
* [Don’t print extra error info for failing subcommands](https://github.com/rust-lang/cargo/pull/2674).
* [Add `--force` flag to `cargo install`](https://github.com/rust-lang/cargo/pull/2405).
* [Don’t use `flock` on NFS mounts](https://github.com/rust-lang/cargo/pull/2623).
* [Prefer building `cargo install` artifacts in temporary directories](https://github.com/rust-lang/cargo/pull/2610).
  Makes it possible to install multiple crates in parallel.
* [Add `cargo test --doc`](https://github.com/rust-lang/cargo/pull/2578).
* [Add `cargo --explain`](https://github.com/rust-lang/cargo/pull/2551).
* [Don’t print warnings when `-q` is passed](https://github.com/rust-lang/cargo/pull/2576).
* [Add `cargo doc --lib` and `--bin`](https://github.com/rust-lang/cargo/pull/2577).
* [Don’t require build script output to be UTF-8](https://github.com/rust-lang/cargo/pull/2560).
* [Correctly attempt multiple git usernames](https://github.com/rust-lang/cargo/pull/2584).

[§](#performance-2)Performance
------------------------------

* [rustc memory usage was reduced by refactoring the context used for
  type checking](https://github.com/rust-lang/rust/pull/33425).
* [Speed up creation of `HashMap`s by caching the random keys used
  to initialize the hash state](https://github.com/rust-lang/rust/pull/33318).
* [The `find` implementation for `Chain` iterators is 2x faster](https://github.com/rust-lang/rust/pull/33289).
* [Trait selection optimizations speed up type checking by 15%](https://github.com/rust-lang/rust/pull/33138).
* [Efficient trie lookup for boolean Unicode properties](https://github.com/rust-lang/rust/pull/33098).
  10x faster than the previous lookup tables.
* [Special case `#[derive(Copy, Clone)]` to avoid bloat](https://github.com/rust-lang/rust/pull/31414).

[§](#usability)Usability
------------------------

* Many incremental improvements to documentation and rustdoc.
* [rustdoc: List blanket trait impls](https://github.com/rust-lang/rust/pull/33514).
* [rustdoc: Clean up ABI rendering](https://github.com/rust-lang/rust/pull/33151).
* [Indexing with the wrong type produces a more informative error](https://github.com/rust-lang/rust/pull/33401).
* [Improve diagnostics for constants being used in irrefutable patterns](https://github.com/rust-lang/rust/pull/33406).
* [When many method candidates are in scope limit the suggestions to 10](https://github.com/rust-lang/rust/pull/33338).
* [Remove confusing suggestion when calling a `fn` type](https://github.com/rust-lang/rust/pull/33325).
* [Do not suggest changing `&mut self` to `&mut mut self`](https://github.com/rust-lang/rust/pull/33319).

[§](#misc-43)Misc
-----------------

* [Update i686-linux-android features to match Android ABI](https://github.com/rust-lang/rust/pull/33651).
* [Update aarch64-linux-android features to match Android ABI](https://github.com/rust-lang/rust/pull/33500).
* [`std` no longer prints backtraces on platforms where the running
  module must be loaded with `env::current_exe`, which can’t be relied
  on](https://github.com/rust-lang/rust/pull/33554).
* This release includes std binaries for the i586-unknown-linux-gnu,
  i686-unknown-linux-musl, and armv7-linux-androideabi targets. The
  i586 target is for old x86 hardware without SSE2, and the armv7
  target is for Android running on modern ARM architectures.
* [The `rust-gdb` and `rust-lldb` scripts are distributed on all
  Unix platforms](https://github.com/rust-lang/rust/pull/32835).
* [On Unix the runtime aborts by calling `libc::abort` instead of
  generating an illegal instruction](https://github.com/rust-lang/rust/pull/31457).
* [Rust is now bootstrapped from the previous release of Rust,
  instead of a snapshot from an arbitrary commit](https://github.com/rust-lang/rust/pull/32942).

[§](#compatibility-notes-90)Compatibility Notes
-----------------------------------------------

* [`AtomicBool` is now bool-sized, not word-sized](https://github.com/rust-lang/rust/pull/33579).
* [`target_env` for Linux ARM targets is just `gnu`, not
  `gnueabihf`, `gnueabi`, etc](https://github.com/rust-lang/rust/pull/33403).
* [Consistently panic on overflow in `Duration::new`](https://github.com/rust-lang/rust/pull/33072).
* [Change `String::truncate` to panic less](https://github.com/rust-lang/rust/pull/32977).
* [Add `:block` to the follow set for `:ty` and `:path`](https://github.com/rust-lang/rust/pull/32945).
  Affects how macros are parsed.
* [Fix macro hygiene bug](https://github.com/rust-lang/rust/pull/32923).
* [Feature-gated attributes on macro-generated macro invocations are
  now rejected](https://github.com/rust-lang/rust/pull/32791).
* [Suppress fallback and ambiguity errors during type inference](https://github.com/rust-lang/rust/pull/32258).
  This caused some minor changes to type inference.

[§](#version-190-2016-05-26)Version 1.9.0 (2016-05-26)
======================================================

[§](#language-90)Language
-------------------------

* The `#[deprecated]` attribute when applied to an API will generate
  warnings when used. The warnings may be suppressed with
  `#[allow(deprecated)]`. [RFC 1270](https://github.com/rust-lang/rfcs/blob/master/text/1270-deprecation.md).
* [`fn` item types are zero sized, and each `fn` names a unique
  type](https://github.com/rust-lang/rust/pull/31710). This will break code that transmutes `fn`s, so calling
  `transmute` on a `fn` type will generate a warning for a few cycles,
  then will be converted to an error.
* [Field and method resolution understand visibility, so private
  fields and methods cannot prevent the proper use of public fields
  and methods](https://github.com/rust-lang/rust/pull/31938).
* [The parser considers unicode codepoints in the
  `PATTERN_WHITE_SPACE` category to be whitespace](https://github.com/rust-lang/rust/pull/29734).

[§](#stabilized-apis-85)Stabilized APIs
---------------------------------------

* [`std::panic`](http://doc.rust-lang.org/nightly/std/panic/index.html)
* [`std::panic::catch_unwind`](http://doc.rust-lang.org/nightly/std/panic/fn.catch_unwind.html) (renamed from `recover`)
* [`std::panic::resume_unwind`](http://doc.rust-lang.org/nightly/std/panic/fn.resume_unwind.html) (renamed from `propagate`)
* [`std::panic::AssertUnwindSafe`](http://doc.rust-lang.org/nightly/std/panic/struct.AssertUnwindSafe.html) (renamed from `AssertRecoverSafe`)
* [`std::panic::UnwindSafe`](http://doc.rust-lang.org/nightly/std/panic/trait.UnwindSafe.html) (renamed from `RecoverSafe`)
* [`str::is_char_boundary`](http://doc.rust-lang.org/nightly/std/primitive.str.html#method.is_char_boundary)
* [`<*const T>::as_ref`](http://doc.rust-lang.org/nightly/std/primitive.pointer.html#method.as_ref)
* [`<*mut T>::as_ref`](http://doc.rust-lang.org/nightly/std/primitive.pointer.html#method.as_ref)
* [`<*mut T>::as_mut`](http://doc.rust-lang.org/nightly/std/primitive.pointer.html#method.as_mut)
* [`AsciiExt::make_ascii_uppercase`](http://doc.rust-lang.org/nightly/std/ascii/trait.AsciiExt.html#tymethod.make_ascii_uppercase)
* [`AsciiExt::make_ascii_lowercase`](http://doc.rust-lang.org/nightly/std/ascii/trait.AsciiExt.html#tymethod.make_ascii_lowercase)
* [`char::decode_utf16`](https://doc.rust-lang.org/std/primitive.char.html#method.decode_utf16)
* [`char::DecodeUtf16`](http://doc.rust-lang.org/nightly/std/char/struct.DecodeUtf16.html)
* [`char::DecodeUtf16Error`](http://doc.rust-lang.org/nightly/std/char/struct.DecodeUtf16Error.html)
* [`char::DecodeUtf16Error::unpaired_surrogate`](http://doc.rust-lang.org/nightly/std/char/struct.DecodeUtf16Error.html#method.unpaired_surrogate)
* [`BTreeSet::take`](http://doc.rust-lang.org/nightly/collections/btree/set/struct.BTreeSet.html#method.take)
* [`BTreeSet::replace`](http://doc.rust-lang.org/nightly/collections/btree/set/struct.BTreeSet.html#method.replace)
* [`BTreeSet::get`](http://doc.rust-lang.org/nightly/collections/btree/set/struct.BTreeSet.html#method.get)
* [`HashSet::take`](http://doc.rust-lang.org/nightly/std/collections/struct.HashSet.html#method.take)
* [`HashSet::replace`](http://doc.rust-lang.org/nightly/std/collections/struct.HashSet.html#method.replace)
* [`HashSet::get`](http://doc.rust-lang.org/nightly/std/collections/struct.HashSet.html#method.get)
* [`OsString::with_capacity`](http://doc.rust-lang.org/nightly/std/ffi/struct.OsString.html#method.with_capacity)
* [`OsString::clear`](http://doc.rust-lang.org/nightly/std/ffi/struct.OsString.html#method.clear)
* [`OsString::capacity`](http://doc.rust-lang.org/nightly/std/ffi/struct.OsString.html#method.capacity)
* [`OsString::reserve`](http://doc.rust-lang.org/nightly/std/ffi/struct.OsString.html#method.reserve)
* [`OsString::reserve_exact`](http://doc.rust-lang.org/nightly/std/ffi/struct.OsString.html#method.reserve_exact)
* [`OsStr::is_empty`](http://doc.rust-lang.org/nightly/std/ffi/struct.OsStr.html#method.is_empty)
* [`OsStr::len`](http://doc.rust-lang.org/nightly/std/ffi/struct.OsStr.html#method.len)
* [`std::os::unix::thread`](http://doc.rust-lang.org/nightly/std/os/unix/thread/index.html)
* [`RawPthread`](http://doc.rust-lang.org/nightly/std/os/unix/thread/type.RawPthread.html)
* [`JoinHandleExt`](http://doc.rust-lang.org/nightly/std/os/unix/thread/trait.JoinHandleExt.html)
* [`JoinHandleExt::as_pthread_t`](http://doc.rust-lang.org/nightly/std/os/unix/thread/trait.JoinHandleExt.html#tymethod.as_pthread_t)
* [`JoinHandleExt::into_pthread_t`](http://doc.rust-lang.org/nightly/std/os/unix/thread/trait.JoinHandleExt.html#tymethod.into_pthread_t)
* [`HashSet::hasher`](http://doc.rust-lang.org/nightly/std/collections/struct.HashSet.html#method.hasher)
* [`HashMap::hasher`](http://doc.rust-lang.org/nightly/std/collections/struct.HashMap.html#method.hasher)
* [`CommandExt::exec`](http://doc.rust-lang.org/nightly/std/os/unix/process/trait.CommandExt.html#tymethod.exec)
* [`File::try_clone`](http://doc.rust-lang.org/nightly/std/fs/struct.File.html#method.try_clone)
* [`SocketAddr::set_ip`](http://doc.rust-lang.org/nightly/std/net/enum.SocketAddr.html#method.set_ip)
* [`SocketAddr::set_port`](http://doc.rust-lang.org/nightly/std/net/enum.SocketAddr.html#method.set_port)
* [`SocketAddrV4::set_ip`](http://doc.rust-lang.org/nightly/std/net/struct.SocketAddrV4.html#method.set_ip)
* [`SocketAddrV4::set_port`](http://doc.rust-lang.org/nightly/std/net/struct.SocketAddrV4.html#method.set_port)
* [`SocketAddrV6::set_ip`](http://doc.rust-lang.org/nightly/std/net/struct.SocketAddrV6.html#method.set_ip)
* [`SocketAddrV6::set_port`](http://doc.rust-lang.org/nightly/std/net/struct.SocketAddrV6.html#method.set_port)
* [`SocketAddrV6::set_flowinfo`](http://doc.rust-lang.org/nightly/std/net/struct.SocketAddrV6.html#method.set_flowinfo)
* [`SocketAddrV6::set_scope_id`](http://doc.rust-lang.org/nightly/std/net/struct.SocketAddrV6.html#method.set_scope_id)
* [`slice::copy_from_slice`](http://doc.rust-lang.org/nightly/std/primitive.slice.html#method.copy_from_slice)
* [`ptr::read_volatile`](http://doc.rust-lang.org/nightly/std/ptr/fn.read_volatile.html)
* [`ptr::write_volatile`](http://doc.rust-lang.org/nightly/std/ptr/fn.write_volatile.html)
* [`OpenOptions::create_new`](http://doc.rust-lang.org/nightly/std/fs/struct.OpenOptions.html#method.create_new)
* [`TcpStream::set_nodelay`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.set_nodelay)
* [`TcpStream::nodelay`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.nodelay)
* [`TcpStream::set_ttl`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.set_ttl)
* [`TcpStream::ttl`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.ttl)
* [`TcpStream::set_only_v6`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.set_only_v6)
* [`TcpStream::only_v6`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.only_v6)
* [`TcpStream::take_error`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.take_error)
* [`TcpStream::set_nonblocking`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.set_nonblocking)
* [`TcpListener::set_ttl`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.set_ttl)
* [`TcpListener::ttl`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.ttl)
* [`TcpListener::set_only_v6`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.set_only_v6)
* [`TcpListener::only_v6`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.only_v6)
* [`TcpListener::take_error`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.take_error)
* [`TcpListener::set_nonblocking`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.set_nonblocking)
* [`UdpSocket::set_broadcast`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.set_broadcast)
* [`UdpSocket::broadcast`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.broadcast)
* [`UdpSocket::set_multicast_loop_v4`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.set_multicast_loop_v4)
* [`UdpSocket::multicast_loop_v4`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.multicast_loop_v4)
* [`UdpSocket::set_multicast_ttl_v4`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.set_multicast_ttl_v4)
* [`UdpSocket::multicast_ttl_v4`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.multicast_ttl_v4)
* [`UdpSocket::set_multicast_loop_v6`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.set_multicast_loop_v6)
* [`UdpSocket::multicast_loop_v6`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.multicast_loop_v6)
* [`UdpSocket::set_multicast_ttl_v6`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.set_multicast_ttl_v6)
* [`UdpSocket::multicast_ttl_v6`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.multicast_ttl_v6)
* [`UdpSocket::set_ttl`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.set_ttl)
* [`UdpSocket::ttl`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.ttl)
* [`UdpSocket::set_only_v6`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.set_only_v6)
* [`UdpSocket::only_v6`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.only_v6)
* [`UdpSocket::join_multicast_v4`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.join_multicast_v4)
* [`UdpSocket::join_multicast_v6`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.join_multicast_v6)
* [`UdpSocket::leave_multicast_v4`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.leave_multicast_v4)
* [`UdpSocket::leave_multicast_v6`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.leave_multicast_v6)
* [`UdpSocket::take_error`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.take_error)
* [`UdpSocket::connect`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.connect)
* [`UdpSocket::send`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.send)
* [`UdpSocket::recv`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.recv)
* [`UdpSocket::set_nonblocking`](http://doc.rust-lang.org/nightly/std/net/struct.UdpSocket.html#method.set_nonblocking)

[§](#libraries-90)Libraries
---------------------------

* [`std::sync::Once` is poisoned if its initialization function
  fails](https://github.com/rust-lang/rust/pull/32325).
* [`cell::Ref` and `cell::RefMut` can contain unsized types](https://github.com/rust-lang/rust/pull/32652).
* [Most types implement `fmt::Debug`](https://github.com/rust-lang/rust/pull/32054).
* [The default buffer size used by `BufReader` and `BufWriter` was
  reduced to 8K, from 64K](https://github.com/rust-lang/rust/pull/32695). This is in line with the buffer size
  used by other languages.
* [`Instant`, `SystemTime` and `Duration` implement `+=` and `-=`.
  `Duration` additionally implements `*=` and `/=`](https://github.com/rust-lang/rust/pull/32448).
* [`Skip` is a `DoubleEndedIterator`](https://github.com/rust-lang/rust/pull/31700).
* [`From<[u8; 4]>` is implemented for `Ipv4Addr`](https://github.com/rust-lang/rust/pull/32050).
* [`Chain` implements `BufRead`](https://github.com/rust-lang/rust/pull/32541).
* [`HashMap`, `HashSet` and iterators are covariant](https://github.com/rust-lang/rust/pull/32635).

[§](#cargo-87)Cargo
-------------------

* [Cargo can now run concurrently](https://github.com/rust-lang/cargo/pull/2486).
* [Top-level overrides allow specific revisions of crates to be
  overridden through the entire crate graph](https://github.com/rust-lang/cargo/pull/2385). This is intended
  to make upgrades easier for large projects, by allowing crates to be
  forked temporarily until they’ve been upgraded and republished.
* [Cargo exports a `CARGO_PKG_AUTHORS` environment variable](https://github.com/rust-lang/cargo/pull/2465).
* [Cargo will pass the contents of the `RUSTFLAGS` variable to `rustc`
  on the commandline](https://github.com/rust-lang/cargo/pull/2241). `rustc` arguments can also be specified
  in the `build.rustflags` configuration key.

[§](#performance-3)Performance
------------------------------

* [The time complexity of comparing variables for equivalence during type
  unification is reduced from *O*(*n*!) to *O*(*n*)](https://github.com/rust-lang/rust/pull/32062). This leads
  to major compilation time improvement in some scenarios.
* [`ToString` is specialized for `str`, giving it the same performance
  as `to_owned`](https://github.com/rust-lang/rust/pull/32586).
* [Spawning processes with `Command::output` no longer creates extra
  threads](https://github.com/rust-lang/rust/pull/31618).
* [`#[derive(PartialEq)]` and `#[derive(PartialOrd)]` emit less code
  for C-like enums](https://github.com/rust-lang/rust/pull/31977).

[§](#misc-44)Misc
-----------------

* [Passing the `--quiet` flag to a test runner will produce
  much-abbreviated output](https://github.com/rust-lang/rust/pull/31887).
* The Rust Project now publishes std binaries for the
  `mips-unknown-linux-musl`, `mipsel-unknown-linux-musl`, and
  `i586-pc-windows-msvc` targets.

[§](#compatibility-notes-91)Compatibility Notes
-----------------------------------------------

* [`std::sync::Once` is poisoned if its initialization function
  fails](https://github.com/rust-lang/rust/pull/32325).
* [It is illegal to define methods with the same name in overlapping
  inherent `impl` blocks](https://github.com/rust-lang/rust/pull/31925).
* [`fn` item types are zero sized, and each `fn` names a unique
  type](https://github.com/rust-lang/rust/pull/31710). This will break code that transmutes `fn`s, so calling
  `transmute` on a `fn` type will generate a warning for a few cycles,
  then will be converted to an error.
* [Improvements to const evaluation may trigger new errors when integer
  literals are out of range](https://github.com/rust-lang/rust/pull/30587).

[§](#version-180-2016-04-14)Version 1.8.0 (2016-04-14)
======================================================

[§](#language-91)Language
-------------------------

* Rust supports overloading of compound assignment statements like
  `+=` by implementing the [`AddAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.AddAssign.html), [`SubAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.SubAssign.html),
  [`MulAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.MulAssign.html), [`DivAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.DivAssign.html), [`RemAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.RemAssign.html), [`BitAndAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.BitAndAssign.html),
  [`BitOrAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.BitOrAssign.html), [`BitXorAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.BitXorAssign.html), [`ShlAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.ShlAssign.html), or [`ShrAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.ShrAssign.html)
  traits. [RFC 953](https://github.com/rust-lang/rfcs/blob/master/text/0953-op-assign.md).
* Empty structs can be defined with braces, as in `struct Foo { }`, in
  addition to the non-braced form, `struct Foo;`. [RFC 218](https://github.com/rust-lang/rfcs/blob/master/text/0218-empty-struct-with-braces.md).

[§](#libraries-91)Libraries
---------------------------

* Stabilized APIs:
  + [`str::encode_utf16`](http://doc.rust-lang.org/nightly/std/primitive.str.html#method.encode_utf16) (renamed from `utf16_units`)
  + [`str::EncodeUtf16`](http://doc.rust-lang.org/nightly/std/str/struct.EncodeUtf16.html) (renamed from `Utf16Units`)
  + [`Ref::map`](http://doc.rust-lang.org/nightly/std/cell/struct.Ref.html#method.map)
  + [`RefMut::map`](http://doc.rust-lang.org/nightly/std/cell/struct.RefMut.html#method.map)
  + [`ptr::drop_in_place`](http://doc.rust-lang.org/nightly/std/ptr/fn.drop_in_place.html)
  + [`time::Instant`](http://doc.rust-lang.org/nightly/std/time/struct.Instant.html)
  + [`time::SystemTime`](http://doc.rust-lang.org/nightly/std/time/struct.SystemTime.html)
  + [`Instant::now`](http://doc.rust-lang.org/nightly/std/time/struct.Instant.html#method.now)
  + [`Instant::duration_since`](http://doc.rust-lang.org/nightly/std/time/struct.Instant.html#method.duration_since) (renamed from `duration_from_earlier`)
  + [`Instant::elapsed`](http://doc.rust-lang.org/nightly/std/time/struct.Instant.html#method.elapsed)
  + [`SystemTime::now`](http://doc.rust-lang.org/nightly/std/time/struct.SystemTime.html#method.now)
  + [`SystemTime::duration_since`](http://doc.rust-lang.org/nightly/std/time/struct.SystemTime.html#method.duration_since) (renamed from `duration_from_earlier`)
  + [`SystemTime::elapsed`](http://doc.rust-lang.org/nightly/std/time/struct.SystemTime.html#method.elapsed)
  + Various `Add`/`Sub` impls for `Time` and `SystemTime`
  + [`SystemTimeError`](http://doc.rust-lang.org/nightly/std/time/struct.SystemTimeError.html)
  + [`SystemTimeError::duration`](http://doc.rust-lang.org/nightly/std/time/struct.SystemTimeError.html#method.duration)
  + Various impls for `SystemTimeError`
  + [`UNIX_EPOCH`](http://doc.rust-lang.org/nightly/std/time/constant.UNIX_EPOCH.html)
  + [`AddAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.AddAssign.html), [`SubAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.SubAssign.html), [`MulAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.MulAssign.html), [`DivAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.DivAssign.html),
    [`RemAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.RemAssign.html), [`BitAndAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.BitAndAssign.html), [`BitOrAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.BitOrAssign.html),
    [`BitXorAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.BitXorAssign.html), [`ShlAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.ShlAssign.html), [`ShrAssign`](http://doc.rust-lang.org/nightly/std/ops/trait.ShrAssign.html).
* [The `write!` and `writeln!` macros correctly emit errors if any of
  their arguments can’t be formatted](https://github.com/rust-lang/rust/pull/31904).
* [Various I/O functions support large files on 32-bit Linux](https://github.com/rust-lang/rust/pull/31668).
* [The Unix-specific `raw` modules, which contain a number of
  redefined C types are deprecated](https://github.com/rust-lang/rust/pull/31551), including `os::raw::unix`,
  `os::raw::macos`, and `os::raw::linux`. These modules defined types
  such as `ino_t` and `dev_t`. The inconsistency of these definitions
  across platforms was making it difficult to implement `std`
  correctly. Those that need these definitions should use the `libc`
  crate. [RFC 1415](https://github.com/rust-lang/rfcs/blob/master/text/1415-trim-std-os.md).
* The Unix-specific `MetadataExt` traits, including
  `os::unix::fs::MetadataExt`, which expose values such as inode
  numbers [no longer return platform-specific types](https://github.com/rust-lang/rust/pull/31551), but
  instead return widened integers. [RFC 1415](https://github.com/rust-lang/rfcs/blob/master/text/1415-trim-std-os.md).
* [`btree_set::{IntoIter, Iter, Range}` are covariant](https://github.com/rust-lang/rust/pull/30998).
* [Atomic loads and stores are not volatile](https://github.com/rust-lang/rust/pull/30962).
* [All types in `sync::mpsc` implement `fmt::Debug`](https://github.com/rust-lang/rust/pull/30894).

[§](#performance-4)Performance
------------------------------

* [Inlining hash functions lead to a 3% compile-time improvement in
  some workloads](https://github.com/rust-lang/rust/pull/31460).
* When using jemalloc, its symbols are [unprefixed so that it
  overrides the libc malloc implementation](https://github.com/rust-lang/rust/pull/31460). This means that for
  rustc, LLVM is now using jemalloc, which results in a 6%
  compile-time improvement on a specific workload.
* [Avoid quadratic growth in function size due to cleanups](https://github.com/rust-lang/rust/pull/31390).

[§](#misc-45)Misc
-----------------

* [32-bit MSVC builds finally implement unwinding](https://github.com/rust-lang/rust/pull/30448).
  i686-pc-windows-msvc is now considered a tier-1 platform.
* [The `--print targets` flag prints a list of supported targets](https://github.com/rust-lang/rust/pull/31358).
* [The `--print cfg` flag prints the `cfg`s defined for the current
  target](https://github.com/rust-lang/rust/pull/31278).
* [`rustc` can be built with an new Cargo-based build system, written
  in Rust](https://github.com/rust-lang/rust/pull/31123). It will eventually replace Rust’s Makefile-based
  build system. To enable it configure with `configure --rustbuild`.
* [Errors for non-exhaustive `match` patterns now list up to 3 missing
  variants while also indicating the total number of missing variants
  if more than 3](https://github.com/rust-lang/rust/pull/31020).
* [Executable stacks are disabled on Linux and BSD](https://github.com/rust-lang/rust/pull/30859).
* The Rust Project now publishes binary releases of the standard
  library for a number of tier-2 targets:
  `armv7-unknown-linux-gnueabihf`, `powerpc-unknown-linux-gnu`,
  `powerpc64-unknown-linux-gnu`, `powerpc64le-unknown-linux-gnu`
  `x86_64-rumprun-netbsd`. These can be installed with
  tools such as [multirust](https://users.rust-lang.org/t/multirust-0-8-with-cross-std-installation/4901).

[§](#cargo-88)Cargo
-------------------

* [`cargo init` creates a new Cargo project in the current
  directory](https://github.com/rust-lang/cargo/pull/2081). It is otherwise like `cargo new`.
* [Cargo has configuration keys for `-v` and
  `--color`](https://github.com/rust-lang/cargo/pull/2397). `verbose` and `color`, respectively, go in the
  `[term]` section of `.cargo/config`.
* [Configuration keys that evaluate to strings or integers can be set
  via environment variables](https://github.com/rust-lang/cargo/pull/2398). For example the `build.jobs` key
  can be set via `CARGO_BUILD_JOBS`. Environment variables take
  precedence over config files.
* [Target-specific dependencies support Rust `cfg` syntax for
  describing targets](https://github.com/rust-lang/cargo/pull/2328) so that dependencies for multiple
  targets can be specified together. [RFC 1361](https://github.com/rust-lang/rfcs/blob/master/text/1361-cargo-cfg-dependencies.md).
* [The environment variables `CARGO_TARGET_ROOT`, `RUSTC`, and
  `RUSTDOC` take precedence over the `build.target-dir`,
  `build.rustc`, and `build.rustdoc` configuration values](https://github.com/rust-lang/cargo/issues/2365).
* [The child process tree is killed on Windows when Cargo is
  killed](https://github.com/rust-lang/cargo/pull/2370).
* [The `build.target` configuration value sets the target platform,
  like `--target`](https://github.com/rust-lang/cargo/pull/2335).

[§](#compatibility-notes-92)Compatibility Notes
-----------------------------------------------

* [Unstable compiler flags have been further restricted](https://github.com/rust-lang/rust/pull/31793). Since
  1.0 `-Z` flags have been considered unstable, and other flags that
  were considered unstable additionally required passing `-Z unstable-options` to access. Unlike unstable language and library
  features though, these options have been accessible on the stable
  release channel. Going forward, *new unstable flags will not be
  available on the stable release channel*, and old unstable flags
  will warn about their usage. In the future, all unstable flags will
  be unavailable on the stable release channel.
* [It is no longer possible to `match` on empty enum variants using
  the `Variant(..)` syntax](https://github.com/rust-lang/rust/pull/31757). This has been a warning since 1.6.
* The Unix-specific `MetadataExt` traits, including
  `os::unix::fs::MetadataExt`, which expose values such as inode
  numbers [no longer return platform-specific types](https://github.com/rust-lang/rust/pull/31551), but
  instead return widened integers. [RFC 1415](https://github.com/rust-lang/rfcs/blob/master/text/1415-trim-std-os.md).
* [Modules sourced from the filesystem cannot appear within arbitrary
  blocks, but only within other modules](https://github.com/rust-lang/rust/pull/31534).
* [`--cfg` compiler flags are parsed strictly as identifiers](https://github.com/rust-lang/rust/pull/31530).
* On Unix, [stack overflow triggers a runtime abort instead of a
  SIGSEGV](https://github.com/rust-lang/rust/pull/31333).
* [`Command::spawn` and its equivalents return an error if any of
  its command-line arguments contain interior `NUL`s](https://github.com/rust-lang/rust/pull/31056).
* [Tuple and unit enum variants from other crates are in the type
  namespace](https://github.com/rust-lang/rust/pull/30882).
* [On Windows `rustc` emits `.lib` files for the `staticlib` library
  type instead of `.a` files](https://github.com/rust-lang/rust/pull/29520). Additionally, for the MSVC
  toolchain, `rustc` emits import libraries named `foo.dll.lib`
  instead of `foo.lib`.

[§](#version-170-2016-03-03)Version 1.7.0 (2016-03-03)
======================================================

[§](#libraries-92)Libraries
---------------------------

* Stabilized APIs
  + `Path`
    - [`Path::strip_prefix`](http://doc.rust-lang.org/nightly/std/path/struct.Path.html#method.strip_prefix) (renamed from relative\_from)
    - [`path::StripPrefixError`](http://doc.rust-lang.org/nightly/std/path/struct.StripPrefixError.html) (new error type returned from strip\_prefix)
  + `Ipv4Addr`
    - [`Ipv4Addr::is_loopback`](https://doc.rust-lang.org/stable/std/net/struct.Ipv4Addr.html#method.is_loopback)
    - [`Ipv4Addr::is_private`](https://doc.rust-lang.org/stable/std/net/struct.Ipv4Addr.html#method.is_private)
    - [`Ipv4Addr::is_link_local`](https://doc.rust-lang.org/stable/std/net/struct.Ipv4Addr.html#method.is_link_local)
    - [`Ipv4Addr::is_multicast`](https://doc.rust-lang.org/stable/std/net/struct.Ipv4Addr.html#method.is_multicast)
    - [`Ipv4Addr::is_broadcast`](https://doc.rust-lang.org/stable/std/net/struct.Ipv4Addr.html#method.is_broadcast)
    - [`Ipv4Addr::is_documentation`](https://doc.rust-lang.org/stable/std/net/struct.Ipv4Addr.html#method.is_documentation)
  + `Ipv6Addr`
    - [`Ipv6Addr::is_unspecified`](https://doc.rust-lang.org/stable/std/net/struct.Ipv6Addr.html#method.is_unspecified)
    - [`Ipv6Addr::is_loopback`](https://doc.rust-lang.org/stable/std/net/struct.Ipv6Addr.html#method.is_loopback)
    - [`Ipv6Addr::is_multicast`](https://doc.rust-lang.org/stable/std/net/struct.Ipv6Addr.html#method.is_multicast)
  + `Vec`
    - [`Vec::as_slice`](http://doc.rust-lang.org/nightly/std/vec/struct.Vec.html#method.as_slice)
    - [`Vec::as_mut_slice`](http://doc.rust-lang.org/nightly/std/vec/struct.Vec.html#method.as_mut_slice)
  + `String`
    - [`String::as_str`](http://doc.rust-lang.org/nightly/std/string/struct.String.html#method.as_str)
    - [`String::as_mut_str`](http://doc.rust-lang.org/nightly/std/string/struct.String.html#method.as_mut_str)
  + Slices
    - `<[T]>::`[`clone_from_slice`](http://doc.rust-lang.org/nightly/std/primitive.slice.html#method.clone_from_slice), which now requires the two slices to
      be the same length
    - `<[T]>::`[`sort_by_key`](http://doc.rust-lang.org/nightly/std/primitive.slice.html#method.sort_by_key)
  + checked, saturated, and overflowing operations
    - [`i32::checked_rem`](http://doc.rust-lang.org/nightly/std/primitive.i32.html#method.checked_rem), [`i32::checked_neg`](http://doc.rust-lang.org/nightly/std/primitive.i32.html#method.checked_neg), [`i32::checked_shl`](http://doc.rust-lang.org/nightly/std/primitive.i32.html#method.checked_shl), [`i32::checked_shr`](http://doc.rust-lang.org/nightly/std/primitive.i32.html#method.checked_shr)
    - [`i32::saturating_mul`](http://doc.rust-lang.org/nightly/std/primitive.i32.html#method.saturating_mul)
    - [`i32::overflowing_add`](http://doc.rust-lang.org/nightly/std/primitive.i32.html#method.overflowing_add), [`i32::overflowing_sub`](http://doc.rust-lang.org/nightly/std/primitive.i32.html#method.overflowing_sub), [`i32::overflowing_mul`](http://doc.rust-lang.org/nightly/std/primitive.i32.html#method.overflowing_mul), [`i32::overflowing_div`](http://doc.rust-lang.org/nightly/std/primitive.i32.html#method.overflowing_div)
    - [`i32::overflowing_rem`](http://doc.rust-lang.org/nightly/std/primitive.i32.html#method.overflowing_rem), [`i32::overflowing_neg`](http://doc.rust-lang.org/nightly/std/primitive.i32.html#method.overflowing_neg), [`i32::overflowing_shl`](http://doc.rust-lang.org/nightly/std/primitive.i32.html#method.overflowing_shl), [`i32::overflowing_shr`](http://doc.rust-lang.org/nightly/std/primitive.i32.html#method.overflowing_shr)
    - [`u32::checked_rem`](http://doc.rust-lang.org/nightly/std/primitive.u32.html#method.checked_rem), [`u32::checked_neg`](http://doc.rust-lang.org/nightly/std/primitive.u32.html#method.checked_neg), [`u32::checked_shl`](http://doc.rust-lang.org/nightly/std/primitive.u32.html#method.checked_shl), [`u32::checked_shl`](http://doc.rust-lang.org/nightly/std/primitive.u32.html#method.checked_shl)
    - [`u32::saturating_mul`](http://doc.rust-lang.org/nightly/std/primitive.u32.html#method.saturating_mul)
    - [`u32::overflowing_add`](http://doc.rust-lang.org/nightly/std/primitive.u32.html#method.overflowing_add), [`u32::overflowing_sub`](http://doc.rust-lang.org/nightly/std/primitive.u32.html#method.overflowing_sub), [`u32::overflowing_mul`](http://doc.rust-lang.org/nightly/std/primitive.u32.html#method.overflowing_mul), [`u32::overflowing_div`](http://doc.rust-lang.org/nightly/std/primitive.u32.html#method.overflowing_div)
    - [`u32::overflowing_rem`](http://doc.rust-lang.org/nightly/std/primitive.u32.html#method.overflowing_rem), [`u32::overflowing_neg`](http://doc.rust-lang.org/nightly/std/primitive.u32.html#method.overflowing_neg), [`u32::overflowing_shl`](http://doc.rust-lang.org/nightly/std/primitive.u32.html#method.overflowing_shl), [`u32::overflowing_shr`](http://doc.rust-lang.org/nightly/std/primitive.u32.html#method.overflowing_shr)
    - and checked, saturated, and overflowing operations for other primitive types
  + FFI
    - [`ffi::IntoStringError`](http://doc.rust-lang.org/nightly/std/ffi/struct.IntoStringError.html)
    - [`CString::into_string`](http://doc.rust-lang.org/nightly/std/ffi/struct.CString.html#method.into_string)
    - [`CString::into_bytes`](http://doc.rust-lang.org/nightly/std/ffi/struct.CString.html#method.into_bytes)
    - [`CString::into_bytes_with_nul`](http://doc.rust-lang.org/nightly/std/ffi/struct.CString.html#method.into_bytes_with_nul)
    - `From<CString> for Vec<u8>`
  + `IntoStringError`
    - [`IntoStringError::into_cstring`](http://doc.rust-lang.org/nightly/std/ffi/struct.IntoStringError.html#method.into_cstring)
    - [`IntoStringError::utf8_error`](http://doc.rust-lang.org/nightly/std/ffi/struct.IntoStringError.html#method.utf8_error)
    - `Error for IntoStringError`
  + Hashing
    - [`std::hash::BuildHasher`](http://doc.rust-lang.org/nightly/std/hash/trait.BuildHasher.html)
    - [`BuildHasher::Hasher`](http://doc.rust-lang.org/nightly/std/hash/trait.Hasher.html)
    - [`BuildHasher::build_hasher`](http://doc.rust-lang.org/nightly/std/hash/trait.BuildHasher.html#tymethod.build_hasher)
    - [`std::hash::BuildHasherDefault`](http://doc.rust-lang.org/nightly/std/hash/struct.BuildHasherDefault.html)
    - [`HashMap::with_hasher`](http://doc.rust-lang.org/nightly/std/collections/struct.HashMap.html#method.with_hasher)
    - [`HashMap::with_capacity_and_hasher`](http://doc.rust-lang.org/nightly/std/collections/struct.HashMap.html#method.with_capacity_and_hasher)
    - [`HashSet::with_hasher`](http://doc.rust-lang.org/nightly/std/collections/struct.HashSet.html#method.with_hasher)
    - [`HashSet::with_capacity_and_hasher`](http://doc.rust-lang.org/nightly/std/collections/struct.HashSet.html#method.with_capacity_and_hasher)
    - [`std::collections::hash_map::RandomState`](http://doc.rust-lang.org/nightly/std/collections/hash_map/struct.RandomState.html)
    - [`RandomState::new`](http://doc.rust-lang.org/nightly/std/collections/hash_map/struct.RandomState.html#method.new)
* [Validating UTF-8 is faster by a factor of between 7 and 14x for
  ASCII input](https://github.com/rust-lang/rust/pull/30740). This means that creating `String`s and `str`s
  from bytes is faster.
* [The performance of `LineWriter` (and thus `io::stdout`) was
  improved by using `memchr` to search for newlines](https://github.com/rust-lang/rust/pull/30381).
* [`f32::to_degrees` and `f32::to_radians` are stable](https://github.com/rust-lang/rust/pull/30672). The
  `f64` variants were stabilized previously.
* [`BTreeMap` was rewritten to use less memory and improve the performance
  of insertion and iteration, the latter by as much as 5x](https://github.com/rust-lang/rust/pull/30426).
* [`BTreeSet` and its iterators, `Iter`, `IntoIter`, and `Range` are
  covariant over their contained type](https://github.com/rust-lang/rust/pull/30998).
* [`LinkedList` and its iterators, `Iter` and `IntoIter` are covariant
  over their contained type](https://github.com/rust-lang/rust/pull/30663).
* [`str::replace` now accepts a `Pattern`](https://github.com/rust-lang/rust/pull/29498), like other string
  searching methods.
* [`Any` is implemented for unsized types](https://github.com/rust-lang/rust/pull/30928).
* [`Hash` is implemented for `Duration`](https://github.com/rust-lang/rust/pull/30818).

[§](#misc-46)Misc
-----------------

* [When running tests with `--test`, rustdoc will pass `--cfg`
  arguments to the compiler](https://github.com/rust-lang/rust/pull/30372).
* [The compiler is built with RPATH information by default](https://github.com/rust-lang/rust/pull/30353).
  This means that it will be possible to run `rustc` when installed in
  unusual configurations without configuring the dynamic linker search
  path explicitly.
* [`rustc` passes `--enable-new-dtags` to GNU ld](https://github.com/rust-lang/rust/pull/30394). This makes
  any RPATH entries (emitted with `-C rpath`) *not* take precedence
  over `LD_LIBRARY_PATH`.

[§](#cargo-89)Cargo
-------------------

* [`cargo rustc` accepts a `--profile` flag that runs `rustc` under
  any of the compilation profiles, ‘dev’, ‘bench’, or ‘test’](https://github.com/rust-lang/cargo/pull/2224).
* [The `rerun-if-changed` build script directive no longer causes the
  build script to incorrectly run twice in certain scenarios](https://github.com/rust-lang/cargo/pull/2279).

[§](#compatibility-notes-93)Compatibility Notes
-----------------------------------------------

* Soundness fixes to the interactions between associated types and
  lifetimes, specified in [RFC 1214](https://github.com/rust-lang/rfcs/blob/master/text/1214-projections-lifetimes-and-wf.md), [now generate errors](https://github.com/rust-lang/rust/pull/30389) for
  code that violates the new rules. This is a significant change that
  is known to break existing code, so it has emitted warnings for the
  new error cases since 1.4 to give crate authors time to adapt. The
  details of what is changing are subtle; read the RFC for more.
* [Several bugs in the compiler’s visibility calculations were
  fixed](https://github.com/rust-lang/rust/pull/29973). Since this was found to break significant amounts of
  code, the new errors will be emitted as warnings for several release
  cycles, under the `private_in_public` lint.
* Defaulted type parameters were accidentally accepted in positions
  that were not intended. In this release, [defaulted type parameters
  appearing outside of type definitions will generate a
  warning](https://github.com/rust-lang/rust/pull/30724), which will become an error in future releases.
* [Parsing “.” as a float results in an error instead of 0](https://github.com/rust-lang/rust/pull/30681).
  That is, `".".parse::<f32>()` returns `Err`, not `Ok(0.0)`.
* [Borrows of closure parameters may not outlive the closure](https://github.com/rust-lang/rust/pull/30341).

[§](#version-160-2016-01-21)Version 1.6.0 (2016-01-21)
======================================================

[§](#language-92)Language
-------------------------

* The `#![no_std]` attribute causes a crate to not be linked to the
  standard library, but only the [core library](http://doc.rust-lang.org/core/index.html), as described
  in [RFC 1184](https://github.com/rust-lang/rfcs/blob/master/text/1184-stabilize-no_std.md). The core library defines common types and traits but
  has no platform dependencies whatsoever, and is the basis for Rust
  software in environments that cannot support a full port of the
  standard library, such as operating systems. Most of the core
  library is now stable.

[§](#libraries-93)Libraries
---------------------------

* Stabilized APIs:
  [`Read::read_exact`](http://doc.rust-lang.org/nightly/std/io/trait.Read.html#method.read_exact),
  [`ErrorKind::UnexpectedEof`](http://doc.rust-lang.org/nightly/std/io/enum.ErrorKind.html#variant.UnexpectedEof) (renamed from `UnexpectedEOF`),
  [`fs::DirBuilder`](http://doc.rust-lang.org/nightly/std/fs/struct.DirBuilder.html), [`fs::DirBuilder::new`](http://doc.rust-lang.org/nightly/std/fs/struct.DirBuilder.html#method.new),
  [`fs::DirBuilder::recursive`](http://doc.rust-lang.org/nightly/std/fs/struct.DirBuilder.html#method.recursive), [`fs::DirBuilder::create`](http://doc.rust-lang.org/nightly/std/fs/struct.DirBuilder.html#method.create),
  [`os::unix::fs::DirBuilderExt`](http://doc.rust-lang.org/nightly/std/os/unix/fs/trait.DirBuilderExt.html),
  [`os::unix::fs::DirBuilderExt::mode`](http://doc.rust-lang.org/nightly/std/os/unix/fs/trait.DirBuilderExt.html#tymethod.mode), [`vec::Drain`](http://doc.rust-lang.org/nightly/std/vec/struct.Drain.html),
  [`vec::Vec::drain`](http://doc.rust-lang.org/nightly/std/vec/struct.Vec.html#method.drain), [`string::Drain`](http://doc.rust-lang.org/nightly/std/string/struct.Drain.html), [`string::String::drain`](http://doc.rust-lang.org/nightly/std/string/struct.String.html#method.drain),
  [`vec_deque::Drain`](http://doc.rust-lang.org/nightly/std/collections/vec_deque/struct.Drain.html), [`vec_deque::VecDeque::drain`](http://doc.rust-lang.org/nightly/std/collections/vec_deque/struct.VecDeque.html#method.drain),
  [`collections::hash_map::Drain`](http://doc.rust-lang.org/nightly/std/collections/hash_map/struct.Drain.html),
  [`collections::hash_map::HashMap::drain`](http://doc.rust-lang.org/nightly/std/collections/hash_map/struct.HashMap.html#method.drain),
  [`collections::hash_set::Drain`](http://doc.rust-lang.org/nightly/std/collections/hash_set/struct.Drain.html),
  [`collections::hash_set::HashSet::drain`](http://doc.rust-lang.org/nightly/std/collections/hash_set/struct.HashSet.html#method.drain),
  [`collections::binary_heap::Drain`](http://doc.rust-lang.org/nightly/std/collections/binary_heap/struct.Drain.html),
  [`collections::binary_heap::BinaryHeap::drain`](http://doc.rust-lang.org/nightly/std/collections/binary_heap/struct.BinaryHeap.html#method.drain),
  [`Vec::extend_from_slice`](http://doc.rust-lang.org/nightly/collections/vec/struct.Vec.html#method.extend_from_slice) (renamed from `push_all`),
  [`Mutex::get_mut`](http://doc.rust-lang.org/nightly/std/sync/struct.Mutex.html#method.get_mut), [`Mutex::into_inner`](http://doc.rust-lang.org/nightly/std/sync/struct.Mutex.html#method.into_inner), [`RwLock::get_mut`](http://doc.rust-lang.org/nightly/std/sync/struct.RwLock.html#method.get_mut),
  [`RwLock::into_inner`](http://doc.rust-lang.org/nightly/std/sync/struct.RwLock.html#method.into_inner),
  [`Iterator::min_by_key`](http://doc.rust-lang.org/nightly/std/iter/trait.Iterator.html#method.min_by_key) (renamed from `min_by`),
  [`Iterator::max_by_key`](http://doc.rust-lang.org/nightly/std/iter/trait.Iterator.html#method.max_by_key) (renamed from `max_by`).
* The [core library](http://doc.rust-lang.org/core/index.html) is stable, as are most of its APIs.
* [The `assert_eq!` macro supports arguments that don’t implement
  `Sized`](https://github.com/rust-lang/rust/pull/29770), such as arrays. In this way it behaves more like
  `assert!`.
* Several timer functions that take duration in milliseconds [are
  deprecated in favor of those that take `Duration`](https://github.com/rust-lang/rust/pull/29604). These
  include `Condvar::wait_timeout_ms`, `thread::sleep_ms`, and
  `thread::park_timeout_ms`.
* The algorithm by which `Vec` reserves additional elements was
  [tweaked to not allocate excessive space](https://github.com/rust-lang/rust/pull/29454) while still growing
  exponentially.
* `From` conversions are [implemented from integers to floats](https://github.com/rust-lang/rust/pull/29129)
  in cases where the conversion is lossless. Thus they are not
  implemented for 32-bit ints to `f32`, nor for 64-bit ints to `f32`
  or `f64`. They are also not implemented for `isize` and `usize`
  because the implementations would be platform-specific. `From` is
  also implemented from `f32` to `f64`.
* `From<&Path>` and `From<PathBuf>` are implemented for `Cow<Path>`.
* `From<T>` is implemented for `Box<T>`, `Rc<T>` and `Arc<T>`.
* `IntoIterator` is implemented for `&PathBuf` and `&Path`.
* [`BinaryHeap` was refactored](https://github.com/rust-lang/rust/pull/29811) for modest performance
  improvements.
* Sorting slices that are already sorted [is 50% faster in some
  cases](https://github.com/rust-lang/rust/pull/29675).

[§](#cargo-90)Cargo
-------------------

* Cargo will look in `$CARGO_HOME/bin` for subcommands [by default](https://github.com/rust-lang/cargo/pull/2192).
* Cargo build scripts can specify their dependencies by emitting the
  [`rerun-if-changed`](https://github.com/rust-lang/cargo/pull/2134) key.
* crates.io will reject publication of crates with dependencies that
  have a wildcard version constraint. Crates with wildcard
  dependencies were seen to cause a variety of problems, as described
  in [RFC 1241](https://github.com/rust-lang/rfcs/blob/master/text/1241-no-wildcard-deps.md). Since 1.5 publication of such crates has emitted a
  warning.
* `cargo clean` [accepts a `--release` flag](https://github.com/rust-lang/cargo/pull/2131) to clean the
  release folder. A variety of artifacts that Cargo failed to clean
  are now correctly deleted.

[§](#misc-47)Misc
-----------------

* The `unreachable_code` lint [warns when a function call’s argument
  diverges](https://github.com/rust-lang/rust/pull/30000).
* The parser indicates [failures that may be caused by
  confusingly-similar Unicode characters](https://github.com/rust-lang/rust/pull/29837)
* Certain macro errors [are reported at definition time](https://github.com/rust-lang/rust/pull/29828), not
  expansion.

[§](#compatibility-notes-94)Compatibility Notes
-----------------------------------------------

* The compiler no longer makes use of the [`RUST_PATH`](https://github.com/rust-lang/rust/pull/30034)
  environment variable when locating crates. This was a pre-cargo
  feature for integrating with the package manager that was
  accidentally never removed.
* [A number of bugs were fixed in the privacy checker](https://github.com/rust-lang/rust/pull/29726) that
  could cause previously-accepted code to break.
* [Modules and unit/tuple structs may not share the same name](https://github.com/rust-lang/rust/issues/21546).
* [Bugs in pattern matching unit structs were fixed](https://github.com/rust-lang/rust/pull/29383). The tuple
  struct pattern syntax (`Foo(..)`) can no longer be used to match
  unit structs. This is a warning now, but will become an error in
  future releases. Patterns that share the same name as a const are
  now an error.
* A bug was fixed that causes [rustc not to apply default type
  parameters](https://github.com/rust-lang/rust/issues/30123) when resolving certain method implementations of
  traits defined in other crates.

[§](#version-150-2015-12-10)Version 1.5.0 (2015-12-10)
======================================================

* ~700 changes, numerous bugfixes

[§](#highlights-1)Highlights
----------------------------

* Stabilized APIs:
  [`BinaryHeap::from`](http://doc.rust-lang.org/nightly/std/convert/trait.From.html#method.from), [`BinaryHeap::into_sorted_vec`](http://doc.rust-lang.org/nightly/std/collections/struct.BinaryHeap.html#method.into_sorted_vec),
  [`BinaryHeap::into_vec`](http://doc.rust-lang.org/nightly/std/collections/struct.BinaryHeap.html#method.into_vec), [`Condvar::wait_timeout`](http://doc.rust-lang.org/nightly/std/sync/struct.Condvar.html#method.wait_timeout),
  [`FileTypeExt::is_block_device`](http://doc.rust-lang.org/nightly/std/os/unix/fs/trait.FileTypeExt.html#tymethod.is_block_device), [`FileTypeExt::is_char_device`](http://doc.rust-lang.org/nightly/std/os/unix/fs/trait.FileTypeExt.html#tymethod.is_char_device),
  [`FileTypeExt::is_fifo`](http://doc.rust-lang.org/nightly/std/os/unix/fs/trait.FileTypeExt.html#tymethod.is_fifo), [`FileTypeExt::is_socket`](http://doc.rust-lang.org/nightly/std/os/unix/fs/trait.FileTypeExt.html#tymethod.is_socket),
  [`FileTypeExt`](http://doc.rust-lang.org/nightly/std/os/unix/fs/trait.FileTypeExt.html), [`Formatter::alternate`](http://doc.rust-lang.org/nightly/core/fmt/struct.Formatter.html#method.alternate), [`Formatter::fill`](http://doc.rust-lang.org/nightly/core/fmt/struct.Formatter.html#method.fill),
  [`Formatter::precision`](http://doc.rust-lang.org/nightly/core/fmt/struct.Formatter.html#method.precision), [`Formatter::sign_aware_zero_pad`](http://doc.rust-lang.org/nightly/core/fmt/struct.Formatter.html#method.sign_aware_zero_pad),
  [`Formatter::sign_minus`](http://doc.rust-lang.org/nightly/core/fmt/struct.Formatter.html#method.sign_minus), [`Formatter::sign_plus`](http://doc.rust-lang.org/nightly/core/fmt/struct.Formatter.html#method.sign_plus),
  [`Formatter::width`](http://doc.rust-lang.org/nightly/core/fmt/struct.Formatter.html#method.width), [`Iterator::cmp`](http://doc.rust-lang.org/nightly/core/iter/trait.Iterator.html#method.cmp), [`Iterator::eq`](http://doc.rust-lang.org/nightly/core/iter/trait.Iterator.html#method.eq),
  [`Iterator::ge`](http://doc.rust-lang.org/nightly/core/iter/trait.Iterator.html#method.ge), [`Iterator::gt`](http://doc.rust-lang.org/nightly/core/iter/trait.Iterator.html#method.gt), [`Iterator::le`](http://doc.rust-lang.org/nightly/core/iter/trait.Iterator.html#method.le),
  [`Iterator::lt`](http://doc.rust-lang.org/nightly/core/iter/trait.Iterator.html#method.lt), [`Iterator::ne`](http://doc.rust-lang.org/nightly/core/iter/trait.Iterator.html#method.ne), [`Iterator::partial_cmp`](http://doc.rust-lang.org/nightly/core/iter/trait.Iterator.html#method.partial_cmp),
  [`Path::canonicalize`](http://doc.rust-lang.org/nightly/std/path/struct.Path.html#method.canonicalize), [`Path::exists`](http://doc.rust-lang.org/nightly/std/path/struct.Path.html#method.exists), [`Path::is_dir`](http://doc.rust-lang.org/nightly/std/path/struct.Path.html#method.is_dir),
  [`Path::is_file`](http://doc.rust-lang.org/nightly/std/path/struct.Path.html#method.is_file), [`Path::metadata`](http://doc.rust-lang.org/nightly/std/path/struct.Path.html#method.metadata), [`Path::read_dir`](http://doc.rust-lang.org/nightly/std/path/struct.Path.html#method.read_dir),
  [`Path::read_link`](http://doc.rust-lang.org/nightly/std/path/struct.Path.html#method.read_link), [`Path::symlink_metadata`](http://doc.rust-lang.org/nightly/std/path/struct.Path.html#method.symlink_metadata),
  [`Utf8Error::valid_up_to`](https://doc.rust-lang.org/stable/std/str/struct.Utf8Error.html#method.valid_up_to), [`Vec::resize`](http://doc.rust-lang.org/nightly/std/vec/struct.Vec.html#method.resize),
  [`VecDeque::as_mut_slices`](http://doc.rust-lang.org/nightly/std/collections/struct.VecDeque.html#method.as_mut_slices), [`VecDeque::as_slices`](http://doc.rust-lang.org/nightly/std/collections/struct.VecDeque.html#method.as_slices),
  [`VecDeque::insert`](http://doc.rust-lang.org/nightly/std/collections/struct.VecDeque.html#method.insert), [`VecDeque::shrink_to_fit`](http://doc.rust-lang.org/nightly/std/collections/struct.VecDeque.html#method.shrink_to_fit),
  [`VecDeque::swap_remove_back`](http://doc.rust-lang.org/nightly/std/collections/struct.VecDeque.html#method.swap_remove_back), [`VecDeque::swap_remove_front`](http://doc.rust-lang.org/nightly/std/collections/struct.VecDeque.html#method.swap_remove_front),
  [`slice::split_first_mut`](http://doc.rust-lang.org/nightly/std/primitive.slice.html#method.split_first_mut), [`slice::split_first`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.split_first),
  [`slice::split_last_mut`](http://doc.rust-lang.org/nightly/std/primitive.slice.html#method.split_last_mut), [`slice::split_last`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.split_last),
  [`char::from_u32_unchecked`](https://doc.rust-lang.org/std/primitive.char.html#method.from_u32_unchecked), [`fs::canonicalize`](http://doc.rust-lang.org/nightly/std/fs/fn.canonicalize.html),
  [`str::MatchIndices`](http://doc.rust-lang.org/nightly/std/str/struct.MatchIndices.html), [`str::RMatchIndices`](http://doc.rust-lang.org/nightly/std/str/struct.RMatchIndices.html),
  [`str::match_indices`](http://doc.rust-lang.org/nightly/std/primitive.str.html#method.match_indices), [`str::rmatch_indices`](http://doc.rust-lang.org/nightly/std/primitive.str.html#method.rmatch_indices),
  [`str::slice_mut_unchecked`](http://doc.rust-lang.org/nightly/std/primitive.str.html#method.slice_mut_unchecked), [`string::ParseError`](http://doc.rust-lang.org/nightly/std/string/enum.ParseError.html).
* Rust applications hosted on crates.io can be installed locally to
  `~/.cargo/bin` with the [`cargo install`](https://github.com/rust-lang/rfcs/blob/master/text/1200-cargo-install.md) command. Among other
  things this makes it easier to augment Cargo with new subcommands:
  when a binary named e.g. `cargo-foo` is found in `$PATH` it can be
  invoked as `cargo foo`.
* Crates with wildcard (`*`) dependencies will [emit warnings when
  published](https://github.com/rust-lang/rfcs/blob/master/text/1241-no-wildcard-deps.md). In 1.6 it will no longer be possible to publish
  crates with wildcard dependencies.

[§](#breaking-changes)Breaking Changes
--------------------------------------

* The rules determining when a particular lifetime must outlive
  a particular value (known as ‘[dropck](https://doc.rust-lang.org/nightly/nomicon/dropck.html)’) have been [modified
  to not rely on parametricity](https://github.com/rust-lang/rfcs/blob/master/text/1238-nonparametric-dropck.md).
* [Implementations of `AsRef` and `AsMut` were added to `Box`, `Rc`,
  and `Arc`](https://github.com/rust-lang/rust/pull/28811). Because these smart pointer types implement
  `Deref`, this causes breakage in cases where the interior type
  contains methods of the same name.
* [Correct a bug in Rc/Arc](https://github.com/rust-lang/rust/pull/29110) that caused [dropck](https://doc.rust-lang.org/nightly/nomicon/dropck.html) to be unaware
  that they could drop their content. Soundness fix.
* All method invocations are [properly checked](https://github.com/rust-lang/rust/pull/28669) for
  [well-formedness](https://github.com/rust-lang/rfcs/blob/master/text/1214-projections-lifetimes-and-wf.md). Soundness fix.
* Traits whose supertraits contain `Self` are [not object
  safe](https://github.com/rust-lang/rust/pull/29259). Soundness fix.
* Target specifications support a [`no_default_libraries`](https://github.com/rust-lang/rust/pull/28578)
  setting that controls whether `-nodefaultlibs` is passed to the
  linker, and in turn the `is_like_windows` setting no longer affects
  the `-nodefaultlibs` flag.
* `#[derive(Show)]`, long-deprecated, [has been removed](https://github.com/rust-lang/rust/pull/29148).
* The `#[inline]` and `#[repr]` attributes [can only appear
  in valid locations](https://github.com/rust-lang/rust/pull/28650).
* Native libraries linked from the local crate are [passed to
  the linker before native libraries from upstream crates](https://github.com/rust-lang/rust/pull/28605).
* Two rarely-used attributes, `#[no_debug]` and
  `#[omit_gdb_pretty_printer_section]` [are feature gated](https://github.com/rust-lang/rust/pull/28522).
* Negation of unsigned integers, which has been a warning for
  several releases, [is now behind a feature gate and will
  generate errors](https://github.com/rust-lang/rust/pull/28468).
* The parser accidentally accepted visibility modifiers on
  enum variants, a bug [which has been fixed](https://github.com/rust-lang/rust/pull/28442).
* [A bug was fixed that allowed `use` statements to import unstable
  features](https://github.com/rust-lang/rust/pull/28364).

[§](#language-93)Language
-------------------------

* When evaluating expressions at compile-time that are not
  compile-time constants (const-evaluating expressions in non-const
  contexts), incorrect code such as overlong bitshifts and arithmetic
  overflow will [generate a warning instead of an error](https://github.com/rust-lang/rfcs/blob/master/text/1229-compile-time-asserts.md),
  delaying the error until runtime. This will allow the
  const-evaluator to be expanded in the future backwards-compatibly.
* The `improper_ctypes` lint [no longer warns about using `isize` and
  `usize` in FFI](https://github.com/rust-lang/rust/pull/28779).

[§](#libraries-94)Libraries
---------------------------

* `Arc<T>` and `Rc<T>` are [covariant with respect to `T` instead of
  invariant](https://github.com/rust-lang/rust/pull/29110).
* `Default` is [implemented for mutable slices](https://github.com/rust-lang/rust/pull/29245).
* `FromStr` is [implemented for `SockAddrV4` and `SockAddrV6`](https://github.com/rust-lang/rust/pull/29190).
* There are now `From` conversions [between floating point
  types](https://github.com/rust-lang/rust/pull/29129) where the conversions are lossless.
* There are now `From` conversions [between integer types](https://github.com/rust-lang/rust/pull/28921) where
  the conversions are lossless.
* [`fs::Metadata` implements `Clone`](https://github.com/rust-lang/rust/pull/29021).
* The `parse` method [accepts a leading “+” when parsing
  integers](https://github.com/rust-lang/rust/pull/28826).
* [`AsMut` is implemented for `Vec`](https://github.com/rust-lang/rust/pull/28663).
* The `clone_from` implementations for `String` and `BinaryHeap` [have
  been optimized](https://github.com/rust-lang/rust/pull/28602) and no longer rely on the default impl.
* The `extern "Rust"`, `extern "C"`, `unsafe extern "Rust"` and
  `unsafe extern "C"` function types now [implement `Clone`,
  `PartialEq`, `Eq`, `PartialOrd`, `Ord`, `Hash`, `fmt::Pointer`, and
  `fmt::Debug` for up to 12 arguments](https://github.com/rust-lang/rust/pull/28560).
* [Dropping `Vec`s is much faster in unoptimized builds when the
  element types don’t implement `Drop`](https://github.com/rust-lang/rust/pull/28531).
* A bug that caused in incorrect behavior when [combining `VecDeque`
  with zero-sized types](https://github.com/rust-lang/rust/pull/28494) was resolved.
* [`PartialOrd` for slices is faster](https://github.com/rust-lang/rust/pull/28436).

[§](#miscellaneous)Miscellaneous
--------------------------------

* [Crate metadata size was reduced by 20%](https://github.com/rust-lang/rust/pull/28521).
* [Improvements to code generation reduced the size of libcore by 3.3
  MB and rustc’s memory usage by 18MB](https://github.com/rust-lang/rust/pull/28778).
* [Improvements to deref translation increased performance in
  unoptimized builds](https://github.com/rust-lang/rust/pull/28491).
* Various errors in trait resolution [are deduplicated to only be
  reported once](https://github.com/rust-lang/rust/pull/28645).
* Rust has preliminary [support for rumprun kernels](https://github.com/rust-lang/rust/pull/28593).
* Rust has preliminary [support for NetBSD on amd64](https://github.com/rust-lang/rust/pull/28543).

[§](#version-140-2015-10-29)Version 1.4.0 (2015-10-29)
======================================================

* ~1200 changes, numerous bugfixes

[§](#highlights-2)Highlights
----------------------------

* Windows builds targeting the 64-bit MSVC ABI and linker (instead of
  GNU) are now supported and recommended for use.

[§](#breaking-changes-1)Breaking Changes
----------------------------------------

* [Several changes have been made to fix type soundness and improve
  the behavior of associated types](https://github.com/rust-lang/rust/pull/27641). See [RFC 1214](https://github.com/rust-lang/rfcs/blob/master/text/1214-projections-lifetimes-and-wf.md). Although
  we have mostly introduced these changes as warnings this release, to
  become errors next release, there are still some scenarios that will
  see immediate breakage.
* [The `str::lines` and `BufRead::lines` iterators treat `\r\n` as
  line breaks in addition to `\n`](https://github.com/rust-lang/rust/pull/28034).
* [Loans of `'static` lifetime extend to the end of a function](https://github.com/rust-lang/rust/pull/28321).
* [`str::parse` no longer introduces avoidable rounding error when
  parsing floating point numbers. Together with earlier changes to
  float formatting/output, “round trips” like f.to\_string().parse()
  now preserve the value of f exactly. Additionally, leading plus
  signs are now accepted](https://github.com/rust-lang/rust/pull/27307).

[§](#language-94)Language
-------------------------

* `use` statements that import multiple items [can now rename
  them](https://github.com/rust-lang/rust/pull/27451), as in `use foo::{bar as kitten, baz as puppy}`.
* [Binops work correctly on fat pointers](https://github.com/rust-lang/rust/pull/28270).
* `pub extern crate`, which does not behave as expected, [issues a
  warning](https://github.com/rust-lang/rust/pull/28486) until a better solution is found.

[§](#libraries-95)Libraries
---------------------------

* [Many APIs were stabilized](https://github.com/rust-lang/rust/pull/28339): `<Box<str>>::into_string`,
  [`Arc::downgrade`](http://doc.rust-lang.org/nightly/alloc/arc/struct.Arc.html#method.downgrade), [`Arc::get_mut`](http://doc.rust-lang.org/nightly/alloc/arc/struct.Arc.html#method.get_mut), [`Arc::make_mut`](http://doc.rust-lang.org/nightly/alloc/arc/struct.Arc.html#method.make_mut),
  [`Arc::try_unwrap`](http://doc.rust-lang.org/nightly/alloc/arc/struct.Arc.html#method.try_unwrap), [`Box::from_raw`](http://doc.rust-lang.org/nightly/alloc/boxed/struct.Box.html#method.from_raw), [`Box::into_raw`](http://doc.rust-lang.org/nightly/alloc/boxed/struct.Box.html#method.into_raw), [`CStr::to_str`](http://doc.rust-lang.org/nightly/std/ffi/struct.CStr.html#method.to_str),
  [`CStr::to_string_lossy`](http://doc.rust-lang.org/nightly/std/ffi/struct.CStr.html#method.to_string_lossy), [`CString::from_raw`](http://doc.rust-lang.org/nightly/std/ffi/struct.CString.html#method.from_raw), [`CString::into_raw`](http://doc.rust-lang.org/nightly/std/ffi/struct.CString.html#method.into_raw),
  [`IntoRawFd::into_raw_fd`](http://doc.rust-lang.org/nightly/std/os/unix/io/trait.IntoRawFd.html#tymethod.into_raw_fd), [`IntoRawFd`](http://doc.rust-lang.org/nightly/std/os/unix/io/trait.IntoRawFd.html),
  `IntoRawHandle::into_raw_handle`, `IntoRawHandle`,
  `IntoRawSocket::into_raw_socket`, `IntoRawSocket`, [`Rc::downgrade`](http://doc.rust-lang.org/nightly/alloc/rc/struct.Rc.html#method.downgrade),
  [`Rc::get_mut`](http://doc.rust-lang.org/nightly/alloc/rc/struct.Rc.html#method.get_mut), [`Rc::make_mut`](http://doc.rust-lang.org/nightly/alloc/rc/struct.Rc.html#method.make_mut), [`Rc::try_unwrap`](http://doc.rust-lang.org/nightly/alloc/rc/struct.Rc.html#method.try_unwrap), [`Result::expect`](http://doc.rust-lang.org/nightly/core/result/enum.Result.html#method.expect),
  [`String::into_boxed_str`](http://doc.rust-lang.org/nightly/collections/string/struct.String.html#method.into_boxed_str), [`TcpStream::read_timeout`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.read_timeout),
  [`TcpStream::set_read_timeout`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.set_read_timeout), [`TcpStream::set_write_timeout`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.set_write_timeout),
  [`TcpStream::write_timeout`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.write_timeout), [`UdpSocket::read_timeout`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.read_timeout),
  [`UdpSocket::set_read_timeout`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.set_read_timeout), [`UdpSocket::set_write_timeout`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.set_write_timeout),
  [`UdpSocket::write_timeout`](http://doc.rust-lang.org/nightly/std/net/struct.TcpStream.html#method.write_timeout), `Vec::append`, `Vec::split_off`,
  [`VecDeque::append`](http://doc.rust-lang.org/nightly/std/collections/struct.VecDeque.html#method.append), [`VecDeque::retain`](http://doc.rust-lang.org/nightly/std/collections/struct.VecDeque.html#method.retain), [`VecDeque::split_off`](http://doc.rust-lang.org/nightly/std/collections/struct.VecDeque.html#method.split_off),
  [`rc::Weak::upgrade`](http://doc.rust-lang.org/nightly/std/rc/struct.Weak.html#method.upgrade), [`rc::Weak`](http://doc.rust-lang.org/nightly/std/rc/struct.Weak.html), [`slice::Iter::as_slice`](http://doc.rust-lang.org/nightly/std/slice/struct.Iter.html#method.as_slice),
  [`slice::IterMut::into_slice`](http://doc.rust-lang.org/nightly/std/slice/struct.IterMut.html#method.into_slice), [`str::CharIndices::as_str`](http://doc.rust-lang.org/nightly/std/str/struct.CharIndices.html#method.as_str),
  [`str::Chars::as_str`](http://doc.rust-lang.org/nightly/std/str/struct.Chars.html#method.as_str), [`str::split_at_mut`](http://doc.rust-lang.org/nightly/std/primitive.str.html#method.split_at_mut), [`str::split_at`](http://doc.rust-lang.org/nightly/std/primitive.str.html#method.split_at),
  [`sync::Weak::upgrade`](http://doc.rust-lang.org/nightly/std/sync/struct.Weak.html#method.upgrade), [`sync::Weak`](http://doc.rust-lang.org/nightly/std/sync/struct.Weak.html), [`thread::park_timeout`](http://doc.rust-lang.org/nightly/std/thread/fn.park_timeout.html),
  [`thread::sleep`](http://doc.rust-lang.org/nightly/std/thread/fn.sleep.html).
* [Some APIs were deprecated](https://github.com/rust-lang/rust/pull/28339): `BTreeMap::with_b`,
  `BTreeSet::with_b`, `Option::as_mut_slice`, `Option::as_slice`,
  `Result::as_mut_slice`, `Result::as_slice`, `f32::from_str_radix`,
  `f64::from_str_radix`.
* [Reverse-searching strings is faster with the ‘two-way’
  algorithm](https://github.com/rust-lang/rust/pull/27474).
* [`std::io::copy` allows `?Sized` arguments](https://github.com/rust-lang/rust/pull/27531).
* The `Windows`, `Chunks`, and `ChunksMut` iterators over slices all
  [override `count`, `nth` and `last` with an *O*(1)
  implementation](https://github.com/rust-lang/rust/pull/27652).
* [`Default` is implemented for arrays up to `[T; 32]`](https://github.com/rust-lang/rust/pull/27825).
* [`IntoRawFd` has been added to the Unix-specific prelude,
  `IntoRawSocket` and `IntoRawHandle` to the Windows-specific
  prelude](https://github.com/rust-lang/rust/pull/27896).
* [`Extend<String>` and `FromIterator<String` are both implemented for
  `String`](https://github.com/rust-lang/rust/pull/27956).
* [`IntoIterator` is implemented for references to `Option` and
  `Result`](https://github.com/rust-lang/rust/pull/28039).
* [`HashMap` and `HashSet` implement `Extend<&T>` where `T: Copy`](https://github.com/rust-lang/rust/pull/28094) as part of [RFC 839](https://github.com/rust-lang/rfcs/blob/master/text/0839-embrace-extend-extinguish.md). This will cause type inference
  breakage in rare situations.
* [`BinaryHeap` implements `Debug`](https://github.com/rust-lang/rust/pull/28156).
* [`Borrow` and `BorrowMut` are implemented for fixed-size
  arrays](https://github.com/rust-lang/rust/pull/28197).
* [`extern fn`s with the “Rust” and “C” ABIs implement common
  traits including `Eq`, `Ord`, `Debug`, `Hash`](https://github.com/rust-lang/rust/pull/28268).
* [String comparison is faster](https://github.com/rust-lang/rust/pull/28338).
* `&mut T` where `T: std::fmt::Write` [also implements
  `std::fmt::Write`](https://github.com/rust-lang/rust/pull/28368).
* [A stable regression in `VecDeque::push_back` and other
  capacity-altering methods that caused panics for zero-sized types
  was fixed](https://github.com/rust-lang/rust/pull/28494).
* [Function pointers implement traits for up to 12 parameters](https://github.com/rust-lang/rust/pull/28560).

[§](#miscellaneous-1)Miscellaneous
----------------------------------

* The compiler [no longer uses the ‘morestack’ feature to prevent
  stack overflow](https://github.com/rust-lang/rust/pull/27338). Instead it uses guard pages and stack
  probes (though stack probes are not yet implemented on any platform
  but Windows).
* [The compiler matches traits faster when projections are involved](https://github.com/rust-lang/rust/pull/27866).
* The ‘improper\_ctypes’ lint [no longer warns about use of `isize` and
  `usize`](https://github.com/rust-lang/rust/pull/28779).
* [Cargo now displays useful information about what its doing during
  `cargo update`](https://github.com/rust-lang/cargo/pull/1931).

[§](#version-130-2015-09-17)Version 1.3.0 (2015-09-17)
======================================================

* ~900 changes, numerous bugfixes

[§](#highlights-3)Highlights
----------------------------

* The [new object lifetime defaults](https://github.com/rust-lang/rfcs/blob/master/text/1156-adjust-default-object-bounds.md) have been [turned
  on](https://github.com/rust-lang/rust/pull/27045) after a cycle of warnings about the change. Now types
  like `&'a Box<Trait>` (or `&'a Rc<Trait>`, etc) will change from
  being interpreted as `&'a Box<Trait+'a>` to `&'a Box<Trait+'static>`.
* [The Rustonomicon](http://doc.rust-lang.org/nightly/nomicon/) is a new book in the official documentation
  that dives into writing unsafe Rust.
* The [`Duration`](http://doc.rust-lang.org/nightly/std/time/struct.Duration.html) API, [has been stabilized](https://github.com/rust-lang/rust/pull/26818). This basic unit of
  timekeeping is employed by other std APIs, as well as out-of-tree
  time crates.

[§](#breaking-changes-2)Breaking Changes
----------------------------------------

* The [new object lifetime defaults](https://github.com/rust-lang/rfcs/blob/master/text/1156-adjust-default-object-bounds.md) have been [turned
  on](https://github.com/rust-lang/rust/pull/27045) after a cycle of warnings about the change.
* There is a known [regression](https://github.com/rust-lang/rust/issues/27248) in how object lifetime elision is
  interpreted, the proper solution for which is undetermined.
* The `#[prelude_import]` attribute, an internal implementation
  detail, was accidentally stabilized previously. [It has been put
  behind the `prelude_import` feature gate](https://github.com/rust-lang/rust/pull/26699). This change is
  believed to break no existing code.
* The behavior of [`size_of_val`](http://doc.rust-lang.org/nightly/std/mem/fn.size_of_val.html) and [`align_of_val`](http://doc.rust-lang.org/nightly/std/mem/fn.align_of_val.html) is
  [more sane for dynamically sized types](https://github.com/rust-lang/rust/pull/27351). Code that relied on
  the previous behavior is thought to be broken.
* The `dropck` rules, which checks that destructors can’t access
  destroyed values, [have been updated](https://doc.rust-lang.org/nightly/nomicon/dropck.html) to match the
  [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0769-sound-generic-drop.md). This fixes some soundness holes, and as such will
  cause some previously-compiling code to no longer build.

[§](#language-95)Language
-------------------------

* The [new object lifetime defaults](https://github.com/rust-lang/rfcs/blob/master/text/1156-adjust-default-object-bounds.md) have been [turned
  on](https://github.com/rust-lang/rust/pull/27045) after a cycle of warnings about the change.
* Semicolons may [now follow types and paths in
  macros](https://github.com/rust-lang/rust/pull/27000).
* The behavior of [`size_of_val`](http://doc.rust-lang.org/nightly/std/mem/fn.size_of_val.html) and [`align_of_val`](http://doc.rust-lang.org/nightly/std/mem/fn.align_of_val.html) is
  [more sane for dynamically sized types](https://github.com/rust-lang/rust/pull/27351). Code that relied on
  the previous behavior is not known to exist, and suspected to be
  broken.
* `'static` variables [may now be recursive](https://github.com/rust-lang/rust/pull/26630).
* `ref` bindings choose between [`Deref`](http://doc.rust-lang.org/nightly/std/ops/trait.Deref.html) and [`DerefMut`](http://doc.rust-lang.org/nightly/std/ops/trait.DerefMut.html)
  implementations correctly.
* The `dropck` rules, which checks that destructors can’t access
  destroyed values, [have been updated](https://doc.rust-lang.org/nightly/nomicon/dropck.html) to match the
  [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0769-sound-generic-drop.md).

[§](#libraries-96)Libraries
---------------------------

* The [`Duration`](http://doc.rust-lang.org/nightly/std/time/struct.Duration.html) API, [has been stabilized](https://github.com/rust-lang/rust/pull/26818), as well as the
  `std::time` module, which presently contains only `Duration`.
* `Box<str>` and `Box<[T]>` both implement `Clone`.
* The owned C string, [`CString`](http://doc.rust-lang.org/nightly/std/ffi/struct.CString.html), implements [`Borrow`](http://doc.rust-lang.org/nightly/std/borrow/trait.Borrow.html) and the
  borrowed C string, [`CStr`](http://doc.rust-lang.org/nightly/std/ffi/struct.CStr.html), implements [`ToOwned`](http://doc.rust-lang.org/nightly/std/borrow/trait.ToOwned.html). The two of
  these allow C strings to be borrowed and cloned in generic code.
* [`CStr`](http://doc.rust-lang.org/nightly/std/ffi/struct.CStr.html) implements [`Debug`](http://doc.rust-lang.org/nightly/std/fmt/trait.Debug.html).
* [`AtomicPtr`](http://doc.rust-lang.org/nightly/std/sync/atomic/struct.AtomicPtr.html) implements [`Debug`](http://doc.rust-lang.org/nightly/std/fmt/trait.Debug.html).
* [`Error`](http://doc.rust-lang.org/nightly/std/error/trait.Error.html) trait objects [can be downcast to their concrete types](https://github.com/rust-lang/rust/pull/24793)
  in many common configurations, using the [`is`](http://doc.rust-lang.org/nightly/std/error/trait.Error.html#method.is), [`downcast`](http://doc.rust-lang.org/nightly/std/error/trait.Error.html#method.downcast),
  [`downcast_ref`](http://doc.rust-lang.org/nightly/std/error/trait.Error.html#method.downcast_ref) and [`downcast_mut`](http://doc.rust-lang.org/nightly/std/error/trait.Error.html#method.downcast_mut) methods, similarly to the
  [`Any`](http://doc.rust-lang.org/nightly/std/any/trait.Any.html) trait.
* Searching for substrings now [employs the two-way algorithm](https://github.com/rust-lang/rust/pull/26327)
  instead of doing a naive search. This gives major speedups to a
  number of methods, including [`contains`](http://doc.rust-lang.org/nightly/std/primitive.str.html#method.contains), [`find`](http://doc.rust-lang.org/nightly/std/primitive.str.html#method.find),
  [`rfind`](http://doc.rust-lang.org/nightly/std/primitive.str.html#method.rfind), [`split`](http://doc.rust-lang.org/nightly/std/primitive.str.html#method.split). [`starts_with`](http://doc.rust-lang.org/nightly/std/primitive.str.html#method.starts_with) and
  [`ends_with`](http://doc.rust-lang.org/nightly/std/primitive.str.html#method.ends_with) are also faster.
* The performance of `PartialEq` for slices is [much faster](https://github.com/rust-lang/rust/pull/26884).
* The [`Hash`](http://doc.rust-lang.org/nightly/std/hash/trait.Hash.html) trait offers the default method, [`hash_slice`](http://doc.rust-lang.org/nightly/std/hash/trait.Hash.html#method.hash_slice), which
  is overridden and optimized by the implementations for scalars.
* The [`Hasher`](http://doc.rust-lang.org/nightly/std/hash/trait.Hasher.html) trait now has a number of specialized `write_*`
  methods for primitive types, for efficiency.
* The I/O-specific error type, [`std::io::Error`](http://doc.rust-lang.org/nightly/std/io/struct.Error.html), gained a set of
  methods for accessing the ‘inner error’, if any: [`get_ref`](http://doc.rust-lang.org/nightly/std/io/struct.Error.html#method.get_ref),
  [`get_mut`](http://doc.rust-lang.org/nightly/std/io/struct.Error.html#method.get_mut), [`into_inner`](http://doc.rust-lang.org/nightly/std/io/struct.Error.html#method.into_inner). As well, the implementation
  of [`std::error::Error::cause`](http://doc.rust-lang.org/nightly/std/io/struct.Error.html#method.cause) also delegates to the inner
  error.
* [`process::Child`](http://doc.rust-lang.org/nightly/std/process/struct.Child.html) gained the [`id`](http://doc.rust-lang.org/nightly/std/process/struct.Child.html#method.id) method, which returns a
  `u32` representing the platform-specific process identifier.
* The [`connect`](http://doc.rust-lang.org/nightly/std/slice/trait.SliceConcatExt.html#method.connect) method on slices is deprecated, replaced by the new
  [`join`](http://doc.rust-lang.org/nightly/std/slice/trait.SliceConcatExt.html#method.join) method (note that both of these are on the *unstable*
  [`SliceConcatExt`](http://doc.rust-lang.org/nightly/std/slice/trait.SliceConcatExt.html) trait, but through the magic of the prelude are
  available to stable code anyway).
* The [`Div`](http://doc.rust-lang.org/nightly/std/ops/trait.Div.html) operator is implemented for [`Wrapping`](http://doc.rust-lang.org/nightly/std/num/struct.Wrapping.html) types.
* [`DerefMut` is implemented for `String`](https://github.com/rust-lang/rust/pull/26241).
* Performance of SipHash (the default hasher for `HashMap`) is
  [better for long data](https://github.com/rust-lang/rust/pull/27280).
* [`AtomicPtr`](http://doc.rust-lang.org/nightly/std/sync/atomic/struct.AtomicPtr.html) implements [`Send`](http://doc.rust-lang.org/nightly/std/marker/trait.Send.html).
* The [`read_to_end`](http://doc.rust-lang.org/nightly/std/io/trait.Read.html#method.read_to_end) implementations for [`Stdin`](http://doc.rust-lang.org/nightly/std/io/struct.Stdin.html) and [`File`](http://doc.rust-lang.org/nightly/std/fs/struct.File.html)
  are now [specialized to use uninitialized buffers for increased
  performance](https://github.com/rust-lang/rust/pull/26950).
* Lifetime parameters of foreign functions [are now resolved
  properly](https://github.com/rust-lang/rust/pull/26588).

[§](#misc-48)Misc
-----------------

* Rust can now, with some coercion, [produce programs that run on
  Windows XP](https://github.com/rust-lang/rust/pull/26569), though XP is not considered a supported platform.
* Porting Rust on Windows from the GNU toolchain to MSVC continues
  ([1](https://github.com/rust-lang/rust/pull/26569), [2](https://github.com/rust-lang/rust/pull/26741), [3](https://github.com/rust-lang/rust/pull/26741), [4](https://github.com/rust-lang/rust/pull/27210)). It is still not
  recommended for use in 1.3, though should be fully-functional
  in the [64-bit 1.4 beta](https://static.rust-lang.org/dist/rust-beta-x86_64-pc-windows-msvc.msi).
* On Fedora-based systems installation will [properly configure the
  dynamic linker](https://github.com/rust-lang/rust-installer/pull/41).
* The compiler gained many new extended error descriptions, which can
  be accessed with the `--explain` flag.
* The `dropck` pass, which checks that destructors can’t access
  destroyed values, [has been rewritten](https://github.com/rust-lang/rust/pull/27261). This fixes some
  soundness holes, and as such will cause some previously-compiling
  code to no longer build.
* `rustc` now uses [LLVM to write archive files where possible](https://github.com/rust-lang/rust/pull/26926).
  Eventually this will eliminate the compiler’s dependency on the ar
  utility.
* Rust has [preliminary support for i686 FreeBSD](https://github.com/rust-lang/rust/pull/26959) (it has long
  supported FreeBSD on x86\_64).
* The [`unused_mut`](https://github.com/rust-lang/rust/pull/26378), [`unconditional_recursion`](https://github.com/rust-lang/rust/pull/26783),
  [`improper_ctypes`](https://github.com/rust-lang/rust/pull/26583), and [`negate_unsigned`](https://github.com/rust-lang/rust/pull/27026) lints are
  more strict.
* If landing pads are disabled (with `-Z no-landing-pads`), [`panic!`
  will kill the process instead of leaking](https://github.com/rust-lang/rust/pull/27176).

[§](#version-120-2015-08-07)Version 1.2.0 (2015-08-07)
======================================================

* ~1200 changes, numerous bugfixes

[§](#highlights-4)Highlights
----------------------------

* [Dynamically-sized-type coercions](https://github.com/rust-lang/rfcs/blob/master/text/0982-dst-coercion.md) allow smart pointer types
  like `Rc` to contain types without a fixed size, arrays and trait
  objects, finally enabling use of `Rc<[T]>` and completing the
  implementation of DST.
* [Parallel codegen](https://github.com/rust-lang/rust/pull/26018) is now working again, which can
  substantially speed up large builds in debug mode; It also gets
  another ~33% speedup when bootstrapping on a 4 core machine (using 8
  jobs). It’s not enabled by default, but will be “in the near
  future”. It can be activated with the `-C codegen-units=N` flag to
  `rustc`.
* This is the first release with [experimental support for linking
  with the MSVC linker and lib C on Windows (instead of using the GNU
  variants via MinGW)](https://github.com/rust-lang/rust/pull/25350). It is yet recommended only for the most
  intrepid Rustaceans.
* Benchmark compilations are showing a 30% improvement in
  bootstrapping over 1.1.

[§](#breaking-changes-3)Breaking Changes
----------------------------------------

* The [`to_uppercase`](https://doc.rust-lang.org/nightly/std/primitive.char.html#method.to_uppercase) and [`to_lowercase`](https://doc.rust-lang.org/nightly/std/primitive.char.html#method.to_lowercase) methods on `char` now do
  unicode case mapping, which is a previously-planned change in
  behavior and considered a bugfix.
* [`mem::align_of`](https://doc.rust-lang.org/nightly/std/mem/fn.align_of.html) now specifies [the *minimum alignment* for
  T](https://github.com/rust-lang/rust/pull/25646), which is usually the alignment programs are interested
  in, and the same value reported by clang’s
  `alignof`. [`mem::min_align_of`](https://doc.rust-lang.org/nightly/std/mem/fn.min_align_of.html) is deprecated. This is not known to
  break real code.
* [The `#[packed]` attribute is no longer silently accepted by the
  compiler](https://github.com/rust-lang/rust/pull/25541). This attribute did nothing and code that
  mentioned it likely did not work as intended.
* Associated type defaults are [now behind the
  `associated_type_defaults` feature gate](https://github.com/rust-lang/rust/pull/27382). In 1.1 associated type
  defaults *did not work*, but could be mentioned syntactically. As
  such this breakage has minimal impact.

[§](#language-96)Language
-------------------------

* Patterns with `ref mut` now correctly invoke [`DerefMut`](http://doc.rust-lang.org/nightly/std/ops/trait.DerefMut.html) when
  matching against dereferenceable values.

[§](#libraries-97)Libraries
---------------------------

* The [`Extend`](https://doc.rust-lang.org/nightly/std/iter/trait.Extend.html) trait, which grows a collection from an iterator, is
  implemented over iterators of references, for `String`, `Vec`,
  `LinkedList`, `VecDeque`, `EnumSet`, `BinaryHeap`, `VecMap`,
  `BTreeSet` and `BTreeMap`. [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0839-embrace-extend-extinguish.md).
* The [`iter::once`](https://doc.rust-lang.org/nightly/std/iter/fn.once.html) function returns an iterator that yields a single
  element, and [`iter::empty`](https://doc.rust-lang.org/std/iter/fn.empty.html) returns an iterator that yields no
  elements.
* The [`matches`](https://doc.rust-lang.org/nightly/std/primitive.str.html#method.matches) and [`rmatches`](https://doc.rust-lang.org/nightly/std/primitive.str.html#method.rmatches) methods on `str` return iterators
  over substring matches.
* [`Cell`](https://doc.rust-lang.org/nightly/std/cell/struct.Cell.html) and [`RefCell`](https://doc.rust-lang.org/nightly/std/cell/struct.RefCell.html) both implement `Eq`.
* A number of methods for wrapping arithmetic are added to the
  integral types, [`wrapping_div`](https://doc.rust-lang.org/nightly/std/primitive.i8.html#method.wrapping_div), [`wrapping_rem`](https://doc.rust-lang.org/nightly/std/primitive.i8.html#method.wrapping_rem),
  [`wrapping_neg`](https://doc.rust-lang.org/nightly/std/primitive.i8.html#method.wrapping_neg), [`wrapping_shl`](https://doc.rust-lang.org/nightly/std/primitive.i8.html#method.wrapping_shl), [`wrapping_shr`](https://doc.rust-lang.org/nightly/std/primitive.i8.html#method.wrapping_shr). These are in
  addition to the existing [`wrapping_add`](https://doc.rust-lang.org/nightly/std/primitive.i8.html#method.wrapping_add), [`wrapping_sub`](https://doc.rust-lang.org/nightly/std/primitive.i8.html#method.wrapping_sub), and
  [`wrapping_mul`](https://doc.rust-lang.org/nightly/std/primitive.i8.html#method.wrapping_mul) methods, and alternatives to the [`Wrapping`](http://doc.rust-lang.org/nightly/std/num/struct.Wrapping.html)
  type.. It is illegal for the default arithmetic operations in Rust
  to overflow; the desire to wrap must be explicit.
* The `{:#?}` formatting specifier [displays the alternate,
  pretty-printed](https://www.reddit.com/r/rust/comments/3ceaui/psa_produces_prettyprinted_debug_output/) form of the `Debug` formatter. This
  feature was actually introduced prior to 1.0 with little
  fanfare.
* [`fmt::Formatter`](https://doc.rust-lang.org/nightly/std/fmt/struct.Formatter.html) implements [`fmt::Write`](https://doc.rust-lang.org/nightly/std/fmt/trait.Write.html), a `fmt`-specific trait
  for writing data to formatted strings, similar to [`io::Write`](https://doc.rust-lang.org/nightly/std/io/trait.Write.html).
* [`fmt::Formatter`](https://doc.rust-lang.org/nightly/std/fmt/struct.Formatter.html) adds ‘debug builder’ methods, [`debug_struct`](https://doc.rust-lang.org/nightly/core/fmt/struct.Formatter.html#method.debug_struct),
  [`debug_tuple`](https://doc.rust-lang.org/nightly/core/fmt/struct.Formatter.html#method.debug_tuple), [`debug_list`](https://doc.rust-lang.org/nightly/core/fmt/struct.Formatter.html#method.debug_list), [`debug_set`](https://doc.rust-lang.org/nightly/core/fmt/struct.Formatter.html#method.debug_set), [`debug_map`](https://doc.rust-lang.org/nightly/core/fmt/struct.Formatter.html#method.debug_map). These
  are used by code generators to emit implementations of [`Debug`](http://doc.rust-lang.org/nightly/std/fmt/trait.Debug.html).
* `str` has new [`to_uppercase`](https://doc.rust-lang.org/nightly/std/primitive.str.html#method.to_uppercase) and [`to_lowercase`](https://doc.rust-lang.org/nightly/std/primitive.str.html#method.to_lowercase)
  methods that convert case, following Unicode case mapping.
* It is now easier to handle poisoned locks. The [`PoisonError`](https://doc.rust-lang.org/nightly/std/sync/struct.PoisonError.html)
  type, returned by failing lock operations, exposes `into_inner`,
  `get_ref`, and `get_mut`, which all give access to the inner lock
  guard, and allow the poisoned lock to continue to operate. The
  `is_poisoned` method of [`RwLock`](https://doc.rust-lang.org/nightly/std/sync/struct.RwLock.html) and [`Mutex`](https://doc.rust-lang.org/nightly/std/sync/struct.Mutex.html) can poll for a
  poisoned lock without attempting to take the lock.
* On Unix the [`FromRawFd`](https://doc.rust-lang.org/nightly/std/os/unix/io/trait.FromRawFd.html) trait is implemented for [`Stdio`](https://doc.rust-lang.org/nightly/std/process/struct.Stdio.html), and
  [`AsRawFd`](https://doc.rust-lang.org/nightly/std/os/unix/io/trait.AsRawFd.html) for [`ChildStdin`](https://doc.rust-lang.org/nightly/std/process/struct.ChildStdin.html), [`ChildStdout`](https://doc.rust-lang.org/nightly/std/process/struct.ChildStdout.html), [`ChildStderr`](https://doc.rust-lang.org/nightly/std/process/struct.ChildStderr.html).
  On Windows the `FromRawHandle` trait is implemented for `Stdio`,
  and `AsRawHandle` for `ChildStdin`, `ChildStdout`,
  `ChildStderr`.
* [`io::ErrorKind`](https://doc.rust-lang.org/nightly/std/io/enum.ErrorKind.html) has a new variant, `InvalidData`, which indicates
  malformed input.

[§](#misc-49)Misc
-----------------

* `rustc` employs smarter heuristics for guessing at [typos](https://github.com/rust-lang/rust/pull/26087).
* `rustc` emits more efficient code for [no-op conversions between
  unsafe pointers](https://github.com/rust-lang/rust/pull/26336).
* Fat pointers are now [passed in pairs of immediate arguments](https://github.com/rust-lang/rust/pull/26411),
  resulting in faster compile times and smaller code.

[§](#version-110-2015-06-25)Version 1.1.0 (2015-06-25)
======================================================

* ~850 changes, numerous bugfixes

[§](#highlights-5)Highlights
----------------------------

* The [`std::fs` module has been expanded](https://github.com/rust-lang/rfcs/blob/master/text/1044-io-fs-2.1.md) to expand the set of
  functionality exposed:
  + `DirEntry` now supports optimizations like `file_type` and `metadata` which
    don’t incur a syscall on some platforms.
  + A `symlink_metadata` function has been added.
  + The `fs::Metadata` structure now lowers to its OS counterpart, providing
    access to all underlying information.
* The compiler now contains extended explanations of many errors. When an error
  with an explanation occurs the compiler suggests using the `--explain` flag
  to read the explanation. Error explanations are also [available online](https://doc.rust-lang.org/error-index.html).
* Thanks to multiple [improvements](https://github.com/rust-lang/rust/pull/24615) to [type checking](https://github.com/rust-lang/rust/pull/25323), as
  well as other work, the time to bootstrap the compiler decreased by
  32%.

[§](#libraries-98)Libraries
---------------------------

* The [`str::split_whitespace`](https://doc.rust-lang.org/nightly/std/primitive.str.html#method.split_whitespace) method splits a string on unicode
  whitespace boundaries.
* On both Windows and Unix, new extension traits provide conversion of
  I/O types to and from the underlying system handles. On Unix, these
  traits are [`FromRawFd`](https://doc.rust-lang.org/nightly/std/os/unix/io/trait.FromRawFd.html) and [`AsRawFd`](https://doc.rust-lang.org/nightly/std/os/unix/io/trait.AsRawFd.html), on Windows `FromRawHandle`
  and `AsRawHandle`. These are implemented for `File`, `TcpStream`,
  `TcpListener`, and `UpdSocket`. Further implementations for
  `std::process` will be stabilized later.
* On Unix, [`std::os::unix::symlink`](https://doc.rust-lang.org/nightly/std/os/unix/fs/fn.symlink.html) creates symlinks. On
  Windows, symlinks can be created with
  `std::os::windows::symlink_dir` and
  `std::os::windows::symlink_file`.
* The `mpsc::Receiver` type can now be converted into an iterator with
  `into_iter` on the [`IntoIterator`](https://doc.rust-lang.org/nightly/std/iter/trait.IntoIterator.html) trait.
* `Ipv4Addr` can be created from `u32` with the `From<u32>`
  implementation of the [`From`](https://doc.rust-lang.org/nightly/std/convert/trait.From.html) trait.
* The `Debug` implementation for `RangeFull` [creates output that is
  more consistent with other implementations](https://github.com/rust-lang/rust/pull/24491).
* [`Debug` is implemented for `File`](https://github.com/rust-lang/rust/pull/24598).
* The `Default` implementation for `Arc` [no longer requires `Sync + Send`](https://github.com/rust-lang/rust/pull/24695).
* [The `Iterator` methods `count`, `nth`, and `last` have been
  overridden for slices to have *O*(1) performance instead of *O*(*n*)](https://github.com/rust-lang/rust/pull/24701).
* Incorrect handling of paths on Windows has been improved in both the
  compiler and the standard library.
* [`AtomicPtr` gained a `Default` implementation](https://github.com/rust-lang/rust/pull/24834).
* In accordance with Rust’s policy on arithmetic overflow `abs` now
  [panics on overflow when debug assertions are enabled](https://github.com/rust-lang/rust/pull/25441).
* The [`Cloned`](https://doc.rust-lang.org/nightly/std/iter/struct.Cloned.html) iterator, which was accidentally left unstable for
  1.0 [has been stabilized](https://github.com/rust-lang/rust/pull/25496).
* The [`Incoming`](https://doc.rust-lang.org/nightly/std/net/struct.Incoming.html) iterator, which iterates over incoming TCP
  connections, and which was accidentally unnamable in 1.0, [is now
  properly exported](https://github.com/rust-lang/rust/pull/25522).
* [`BinaryHeap`](https://doc.rust-lang.org/nightly/std/collections/struct.BinaryHeap.html) no longer corrupts itself [when functions called by
  `sift_up` or `sift_down` panic](https://github.com/rust-lang/rust/pull/25856).
* The [`split_off`](https://doc.rust-lang.org/nightly/collections/linked_list/struct.LinkedList.html#method.split_off) method of `LinkedList` [no longer corrupts
  the list in certain scenarios](https://github.com/rust-lang/rust/pull/26022).

[§](#misc-50)Misc
-----------------

* Type checking performance [has improved notably](https://github.com/rust-lang/rust/pull/24615) with
  [multiple improvements](https://github.com/rust-lang/rust/pull/25323).
* The compiler [suggests code changes](https://github.com/rust-lang/rust/pull/24683) for more errors.
* rustc and it’s build system have experimental support for [building
  toolchains against MUSL](https://github.com/rust-lang/rust/pull/24777) instead of glibc on Linux.
* The compiler defines the `target_env` cfg value, which is used for
  distinguishing toolchains that are otherwise for the same
  platform. Presently this is set to `gnu` for common GNU Linux
  targets and for MinGW targets, and `musl` for MUSL Linux targets.
* The [`cargo rustc`](https://github.com/rust-lang/cargo/pull/1568) command invokes a build with custom flags
  to rustc.
* [Android executables are always position independent](https://github.com/rust-lang/rust/pull/24953).
* [The `drop_with_repr_extern` lint warns about mixing `repr(C)`
  with `Drop`](https://github.com/rust-lang/rust/pull/24935).

[§](#version-100-2015-05-15)Version 1.0.0 (2015-05-15)
======================================================

* ~1500 changes, numerous bugfixes

[§](#highlights-6)Highlights
----------------------------

* The vast majority of the standard library is now `#[stable]`. It is
  no longer possible to use unstable features with a stable build of
  the compiler.
* Many popular crates on [crates.io](http://crates.io) now work on the stable release
  channel.
* Arithmetic on basic integer types now [checks for overflow in debug
  builds](https://github.com/rust-lang/rfcs/blob/master/text/0560-integer-overflow.md).

[§](#language-97)Language
-------------------------

* Several [restrictions have been added to trait coherence](https://github.com/rust-lang/rfcs/blob/master/text/1023-rebalancing-coherence.md) in
  order to make it easier for upstream authors to change traits
  without breaking downstream code.
* Digits of binary and octal literals are [lexed more eagerly](https://github.com/rust-lang/rfcs/blob/master/text/0879-small-base-lexing.md) to
  improve error messages and macro behavior. For example, `0b1234` is
  now lexed as `0b1234` instead of two tokens, `0b1` and `234`.
* Trait bounds [are always invariant](https://github.com/rust-lang/rust/pull/23938), eliminating the need for
  the `PhantomFn` and `MarkerTrait` lang items, which have been
  removed.
* [“-” is no longer a valid character in crate names](https://github.com/rust-lang/rust/pull/23419), the `extern crate "foo" as bar` syntax has been replaced with `extern crate foo as bar`, and Cargo now automatically translates “-” in *package* names
  to underscore for the crate name.
* [Lifetime shadowing is an error](https://github.com/rust-lang/rust/pull/24057).
* [`Send` no longer implies `'static`](https://github.com/rust-lang/rfcs/blob/master/text/0458-send-improvements.md).
* [UFCS now supports trait-less associated paths](https://github.com/rust-lang/rust/pull/22172) like
  `MyType::default()`.
* Primitive types [now have inherent methods](https://github.com/rust-lang/rust/pull/23104),
  obviating the need for extension traits like `SliceExt`.
* Methods with `Self: Sized` in their `where` clause are [considered
  object-safe](https://github.com/rust-lang/rust/pull/22301), allowing many extension traits like
  `IteratorExt` to be merged into the traits they extended.
* You can now [refer to associated types](https://github.com/rust-lang/rust/pull/22512) whose
  corresponding trait bounds appear only in a `where` clause.
* The final bits of [OIBIT landed](https://github.com/rust-lang/rust/pull/21689), meaning that traits
  like `Send` and `Sync` are now library-defined.
* A [Reflect trait](https://github.com/rust-lang/rust/pull/23712) was introduced, which means that
  downcasting via the `Any` trait is effectively limited to concrete
  types. This helps retain the potentially-important “parametricity”
  property: generic code cannot behave differently for different type
  arguments except in minor ways.
* The `unsafe_destructor` feature is now deprecated in favor of the
  [new `dropck`](https://github.com/rust-lang/rfcs/pull/769). This change is a major reduction in unsafe
  code.

[§](#libraries-99)Libraries
---------------------------

* The `thread_local` module [has been renamed to `std::thread`](https://github.com/rust-lang/rfcs/blob/master/text/0909-move-thread-local-to-std-thread.md).
* The methods of `IteratorExt` [have been moved to the `Iterator`
  trait itself](https://github.com/rust-lang/rust/pull/23300).
* Several traits that implement Rust’s conventions for type
  conversions, `AsMut`, `AsRef`, `From`, and `Into` have been
  [centralized in the `std::convert` module](https://github.com/rust-lang/rust/pull/23875).
* The `FromError` trait [was removed in favor of `From`](https://github.com/rust-lang/rust/pull/23879).
* The basic sleep function [has moved to
  `std::thread::sleep_ms`](https://github.com/rust-lang/rust/pull/23949).
* The `splitn` function now takes an `n` parameter that represents the
  number of items yielded by the returned iterator [instead of the
  number of ‘splits’](https://github.com/rust-lang/rfcs/blob/master/text/0979-align-splitn-with-other-languages.md).
* [On Unix, all file descriptors are `CLOEXEC` by default](https://github.com/rust-lang/rust/pull/24034).
* [Derived implementations of `PartialOrd` now order enums according
  to their explicitly-assigned discriminants](https://github.com/rust-lang/rust/pull/24270).
* [Methods for searching strings are generic over `Pattern`s](https://github.com/rust-lang/rfcs/blob/master/text/0528-string-patterns.md),
  implemented presently by `&char`, `&str`, `FnMut(char) -> bool` and
  some others.
* [In method resolution, object methods are resolved before inherent
  methods](https://github.com/rust-lang/rust/pull/24056).
* [`String::from_str` has been deprecated in favor of the `From` impl,
  `String::from`](https://github.com/rust-lang/rust/pull/24517).
* [`io::Error` implements `Sync`](https://github.com/rust-lang/rust/pull/24133).
* [The `words` method on `&str` has been replaced with
  `split_whitespace`](https://github.com/rust-lang/rfcs/blob/master/text/1054-str-words.md), to avoid answering the tricky question, ‘what is
  a word?’
* The new path and IO modules are complete and `#[stable]`. This
  was the major library focus for this cycle.
* The path API was [revised](https://github.com/rust-lang/rust/pull/23229) to normalize `.`,
  adjusting the tradeoffs in favor of the most common usage.
* A large number of remaining APIs in `std` were also stabilized
  during this cycle; about 75% of the non-deprecated API surface
  is now stable.
* The new [string pattern API](https://github.com/rust-lang/rust/pull/22466) landed, which makes
  the string slice API much more internally consistent and flexible.
* A new set of [generic conversion traits](https://github.com/rust-lang/rfcs/pull/529) replaced
  many existing ad hoc traits.
* Generic numeric traits were [completely removed](https://github.com/rust-lang/rust/pull/23549). This
  was made possible thanks to inherent methods for primitive types,
  and the removal gives maximal flexibility for designing a numeric
  hierarchy in the future.
* The `Fn` traits are now related via [inheritance](https://github.com/rust-lang/rust/pull/23282)
  and provide ergonomic [blanket implementations](https://github.com/rust-lang/rust/pull/23895).
* The `Index` and `IndexMut` traits were changed to
  [take the index by value](https://github.com/rust-lang/rust/pull/23601), enabling code like
  `hash_map["string"]` to work.
* `Copy` now [inherits](https://github.com/rust-lang/rust/pull/23860) from `Clone`, meaning that all
  `Copy` data is known to be `Clone` as well.

[§](#misc-51)Misc
-----------------

* Many errors now have extended explanations that can be accessed with
  the `--explain` flag to `rustc`.
* Many new examples have been added to the standard library
  documentation.
* rustdoc has received a number of improvements focused on completion
  and polish.
* Metadata was tuned, shrinking binaries [by 27%](https://github.com/rust-lang/rust/pull/22971).
* Much headway was made on ecosystem-wide CI, making it possible
  to [compare builds for breakage](https://gist.github.com/brson/a30a77836fbec057cbee).

[§](#version-100-alpha2-2015-02-20)Version 1.0.0-alpha.2 (2015-02-20)
=====================================================================

* ~1300 changes, numerous bugfixes
* Highlights

  + The various I/O modules were [overhauled](https://github.com/rust-lang/rfcs/blob/master/text/0517-io-os-reform.md) to reduce
    unnecessary abstractions and provide better interoperation with
    the underlying platform. The old `io` module remains temporarily
    at `std::old_io`.
  + The standard library now [participates in feature gating](https://github.com/rust-lang/rust/pull/21248),
    so use of unstable libraries now requires a `#![feature(...)]`
    attribute. The impact of this change is [described on the
    forum](https://users.rust-lang.org/t/psa-important-info-about-rustcs-new-feature-staging/82/5). [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0507-release-channels.md).
* Language

  + `for` loops [now operate on the `IntoIterator` trait](https://github.com/rust-lang/rust/pull/20790),
    which eliminates the need to call `.iter()`, etc. to iterate
    over collections. There are some new subtleties to remember
    though regarding what sort of iterators various types yield, in
    particular that `for foo in bar { }` yields values from a move
    iterator, destroying the original collection. [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0235-collections-conventions.md#intoiterator-and-iterable).
  + Objects now have [default lifetime bounds](https://github.com/rust-lang/rust/pull/22230), so you don’t
    have to write `Box<Trait+'static>` when you don’t care about
    storing references. [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0599-default-object-bound.md).
  + In types that implement `Drop`, [lifetimes must outlive the
    value](https://github.com/rust-lang/rust/pull/21972). This will soon make it possible to safely
    implement `Drop` for types where `#[unsafe_destructor]` is now
    required. Read the [gorgeous RFC](https://github.com/rust-lang/rfcs/blob/master/text/0769-sound-generic-drop.md) for details.
  + The fully qualified ::X syntax lets you set the Self
    type for a trait method or associated type. [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0132-ufcs.md).
  + References to types that implement `Deref<U>` now [automatically
    coerce to references](https://github.com/rust-lang/rust/pull/21351) to the dereferenced type `U`,
    e.g. `&T where T: Deref<U>` automatically coerces to `&U`. This
    should eliminate many unsightly uses of `&*`, as when converting
    from references to vectors into references to
    slices. [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0241-deref-conversions.md).
  + The explicit [closure kind syntax](https://github.com/rust-lang/rust/pull/21843) (`|&:|`, `|&mut:|`,
    `|:|`) is obsolete and closure kind is inferred from context.
  + [`Self` is a keyword](https://github.com/rust-lang/rust/pull/22158).
* Libraries

  + The `Show` and `String` formatting traits [have been
    renamed](https://github.com/rust-lang/rust/pull/21457) to `Debug` and `Display` to more clearly reflect
    their related purposes. Automatically getting a string
    conversion to use with `format!("{:?}", something_to_debug)` is
    now written `#[derive(Debug)]`.
  + Abstract [OS-specific string types](https://github.com/rust-lang/rust/pull/21488), `std::ff::{OsString, OsStr}`, provide strings in platform-specific encodings for easier
    interop with system APIs. [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0517-io-os-reform.md).
  + The `boxed::into_raw` and `Box::from_raw` functions [convert
    between `Box<T>` and `*mut T`](https://github.com/rust-lang/rust/pull/21318), a common pattern for
    creating raw pointers.
* Tooling

  + Certain long error messages of the form ‘expected foo found bar’
    are now [split neatly across multiple
    lines](https://github.com/rust-lang/rust/pull/19870). Examples in the PR.
  + On Unix Rust can be [uninstalled](https://github.com/rust-lang/rust/pull/22256) by running
    `/usr/local/lib/rustlib/uninstall.sh`.
  + The `#[rustc_on_unimplemented]` attribute, requiring the
    ‘on\_unimplemented’ feature, lets rustc [display custom error
    messages when a trait is expected to be implemented for a type
    but is not](https://github.com/rust-lang/rust/pull/20889).
* Misc

  + Rust is tested against a [LALR grammar](https://github.com/rust-lang/rust/pull/21452), which parses
    almost all the Rust files that rustc does.

[§](#version-100-alpha-2015-01-09)Version 1.0.0-alpha (2015-01-09)
==================================================================

* ~2400 changes, numerous bugfixes
* Highlights

  + The language itself is considered feature complete for 1.0,
    though there will be many usability improvements and bugfixes
    before the final release.
  + Nearly 50% of the public API surface of the standard library has
    been declared ‘stable’. Those interfaces are unlikely to change
    before 1.0.
  + The long-running debate over integer types has been
    [settled](https://github.com/rust-lang/rfcs/pull/544#issuecomment-68760871): Rust will ship with types named `isize` and
    `usize`, rather than `int` and `uint`, for pointer-sized
    integers. Guidelines will be rolled out during the alpha cycle.
  + Most crates that are not `std` have been moved out of the Rust
    distribution into the Cargo ecosystem so they can evolve
    separately and don’t need to be stabilized as quickly, including
    ‘time’, ‘getopts’, ‘num’, ‘regex’, and ‘term’.
  + Documentation continues to be expanded with more API coverage, more
    examples, and more in-depth explanations. The guides have been
    consolidated into [The Rust Programming Language](https://doc.rust-lang.org/book/index.html).
  + “[Rust By Example](http://rustbyexample.com/)” is now maintained by the Rust team.
  + All official Rust binary installers now come with [Cargo](https://crates.io), the
    Rust package manager.
* Language

  + Closures have been [completely redesigned](http://smallcultfollowing.com/babysteps/blog/2014/11/26/purging-proc/) to be
    implemented in terms of traits, can now be used as generic type
    bounds and thus monomorphized and inlined, or via an opaque
    pointer (boxed) as in the old system. The new system is often
    referred to as ‘unboxed’ closures.
  + Traits now support [associated types](https://github.com/rust-lang/rfcs/blob/master/text/0195-associated-items.md), allowing families
    of related types to be defined together and used generically in
    powerful ways.
  + Enum variants are [namespaced by their type names](https://github.com/rust-lang/rfcs/blob/master/text/0390-enum-namespacing.md).
  + [`where` clauses](https://github.com/rust-lang/rfcs/blob/master/text/0135-where.md) provide a more versatile and attractive
    syntax for specifying generic bounds, though the previous syntax
    remains valid.
  + Rust again picks a [fallback](https://github.com/rust-lang/rfcs/blob/master/text/0212-restore-int-fallback.md) (either i32 or f64) for uninferred
    numeric types.
  + Rust [no longer has a runtime](https://github.com/rust-lang/rfcs/blob/master/text/0230-remove-runtime.md) of any description, and only
    supports OS threads, not green threads.
  + At long last, Rust has been overhauled for ‘dynamically-sized
    types’ ([DST](https://github.com/rust-lang/rfcs/blob/master/text/0982-dst-coercion.md)), which integrates ‘fat pointers’ (object types,
    arrays, and `str`) more deeply into the type system, making it
    more consistent.
  + Rust now has a general [range syntax](https://github.com/rust-lang/rfcs/blob/master/text/0439-cmp-ops-reform.md#indexing-and-slicing), `i..j`, `i..`, and
    `..j` that produce range types and which, when combined with the
    `Index` operator and multidispatch, leads to a convenient slice
    notation, `[i..j]`.
  + The new range syntax revealed an ambiguity in the fixed-length
    array syntax, so now fixed length arrays [are written `[T; N]`](https://github.com/rust-lang/rfcs/blob/master/text/0520-new-array-repeat-syntax.md).
  + The `Copy` trait is no longer implemented automatically. Unsafe
    pointers no longer implement `Sync` and `Send` so types
    containing them don’t automatically either. `Sync` and `Send`
    are now ‘unsafe traits’ so one can “forcibly” implement them via
    `unsafe impl` if a type confirms to the requirements for them
    even though the internals do not (e.g. structs containing unsafe
    pointers like `Arc`). These changes are intended to prevent some
    footguns and are collectively known as [opt-in built-in
    traits](https://github.com/rust-lang/rfcs/blob/master/text/0019-opt-in-builtin-traits.md) (though `Sync` and `Send` will soon become pure
    library types unknown to the compiler).
  + Operator traits now take their operands [by value](https://github.com/rust-lang/rfcs/blob/master/text/0439-cmp-ops-reform.md), and
    comparison traits can use multidispatch to compare one type
    against multiple other types, allowing e.g. `String` to be
    compared with `&str`.
  + `if let` and `while let` are no longer feature-gated.
  + Rust has adopted a more [uniform syntax for escaping unicode
    characters](https://github.com/rust-lang/rfcs/blob/master/text/0446-es6-unicode-escapes.md).
  + `macro_rules!` [has been declared stable](https://github.com/rust-lang/rfcs/blob/master/text/0453-macro-reform.md). Though it is a
    flawed system it is sufficiently popular that it must be usable
    for 1.0. Effort has gone into [future-proofing](https://github.com/rust-lang/rfcs/pull/550) it
    in ways that will allow other macro systems to be developed in
    parallel, and won’t otherwise impact the evolution of the
    language.
  + The prelude has been [pared back significantly](https://github.com/rust-lang/rfcs/blob/master/text/0503-prelude-stabilization.md) such
    that it is the minimum necessary to support the most pervasive
    code patterns, and through [generalized where clauses](https://github.com/rust-lang/rfcs/blob/master/text/0135-where.md)
    many of the prelude extension traits have been consolidated.
  + Rust’s rudimentary reflection [has been removed](https://github.com/rust-lang/rfcs/blob/master/text/0379-remove-reflection.md), as it
    incurred too much code generation for little benefit.
  + [Struct variants](https://github.com/rust-lang/rfcs/blob/master/text/0418-struct-variants.md) are no longer feature-gated.
  + Trait bounds can be [polymorphic over lifetimes](https://github.com/rust-lang/rfcs/blob/master/text/0387-higher-ranked-trait-bounds.md). Also
    known as ‘higher-ranked trait bounds’, this crucially allows
    unboxed closures to work.
  + Macros invocations surrounded by parens or square brackets and
    not terminated by a semicolon are [parsed as
    expressions](https://github.com/rust-lang/rfcs/blob/master/text/0378-expr-macros.md), which makes expressions like `vec![1i32, 2, 3].len()` work as expected.
  + Trait objects now implement their traits automatically, and
    traits that can be coerced to objects now must be [object
    safe](https://github.com/rust-lang/rfcs/blob/master/text/0255-object-safety.md).
  + Automatically deriving traits is now done with `#[derive(...)]`
    not `#[deriving(...)]` for [consistency with other naming
    conventions](https://github.com/rust-lang/rfcs/blob/master/text/0534-deriving2derive.md).
  + Importing the containing module or enum at the same time as
    items or variants they contain is [now done with `self` instead
    of `mod`](https://github.com/rust-lang/rust/pull/22158), as in use `foo::{self, bar}`
  + Glob imports are no longer feature-gated.
  + The `box` operator and `box` patterns have been feature-gated
    pending a redesign. For now unique boxes should be allocated
    like other containers, with `Box::new`.
* Libraries

  + A [series](https://github.com/rust-lang/rfcs/blob/master/text/0235-collections-conventions.md) of [efforts](https://github.com/rust-lang/rfcs/blob/master/text/0509-collections-reform-part-2.md) to establish
    [conventions](https://github.com/rust-lang/rfcs/blob/master/text/0216-collection-views.md) for collections types has resulted in API
    improvements throughout the standard library.
  + New [APIs for error handling](https://github.com/rust-lang/rfcs/blob/master/text/0201-error-chaining.md) provide ergonomic interop
    between error types, and [new conventions](https://github.com/rust-lang/rfcs/blob/master/text/0236-error-conventions.md) describe
    more clearly the recommended error handling strategies in Rust.
  + The `fail!` macro has been renamed to [`panic!`](https://github.com/rust-lang/rfcs/blob/master/text/0221-panic.md) so that
    it is easier to discuss failure in the context of error handling
    without making clarifications as to whether you are referring to
    the ‘fail’ macro or failure more generally.
  + On Linux, `OsRng` prefers the new, more reliable `getrandom`
    syscall when available.
  + The ‘serialize’ crate has been renamed ‘rustc-serialize’ and
    moved out of the distribution to Cargo. Although it is widely
    used now, it is expected to be superseded in the near future.
  + The `Show` formatter, typically implemented with
    `#[derive(Show)]` is [now requested with the `{:?}`
    specifier](https://github.com/rust-lang/rfcs/blob/master/text/0504-show-stabilization.md) and is intended for use by all types, for uses
    such as `println!` debugging. The new `String` formatter must be
    implemented by hand, uses the `{}` specifier, and is intended
    for full-fidelity conversions of things that can logically be
    represented as strings.
* Tooling

  + [Flexible target specification](https://github.com/rust-lang/rfcs/blob/master/text/0131-target-specification.md) allows rustc’s code
    generation to be configured to support otherwise-unsupported
    platforms.
  + Rust comes with rust-gdb and rust-lldb scripts that launch their
    respective debuggers with Rust-appropriate pretty-printing.
  + The Windows installation of Rust is distributed with the
    MinGW components currently required to link binaries on that
    platform.
* Misc

  + Nullable enum optimizations have been extended to more types so
    that e.g. `Option<Vec<T>>` and `Option<String>` take up no more
    space than the inner types themselves.
  + Work has begun on supporting AArch64.

[§](#version-0120-2014-10-09)Version 0.12.0 (2014-10-09)
========================================================

* ~1900 changes, numerous bugfixes
* Highlights

  + The introductory documentation (now called The Rust Guide) has
    been completely rewritten, as have a number of supplementary
    guides.
  + Rust’s package manager, Cargo, continues to improve and is
    sometimes considered to be quite awesome.
  + Many API’s in `std` have been reviewed and updated for
    consistency with the in-development Rust coding
    guidelines. The standard library documentation tracks
    stabilization progress.
  + Minor libraries have been moved out-of-tree to the rust-lang org
    on GitHub: uuid, semver, glob, num, hexfloat, fourcc. They can
    be installed with Cargo.
  + Lifetime elision allows lifetime annotations to be left off of
    function declarations in many common scenarios.
  + Rust now works on 64-bit Windows.
* Language

  + Indexing can be overloaded with the `Index` and `IndexMut`
    traits.
  + The `if let` construct takes a branch only if the `let` pattern
    matches, currently behind the ‘if\_let’ feature gate.
  + ‘where clauses’, a more flexible syntax for specifying trait
    bounds that is more aesthetic, have been added for traits and
    free functions. Where clauses will in the future make it
    possible to constrain associated types, which would be
    impossible with the existing syntax.
  + A new slicing syntax (e.g. `[0..4]`) has been introduced behind
    the ‘slicing\_syntax’ feature gate, and can be overloaded with
    the `Slice` or `SliceMut` traits.
  + The syntax for matching of sub-slices has been changed to use a
    postfix `..` instead of prefix (.e.g. `[a, b, c..]`), for
    consistency with other uses of `..` and to future-proof
    potential additional uses of the syntax.
  + The syntax for matching inclusive ranges in patterns has changed
    from `0..3` to `0...4` to be consistent with the exclusive range
    syntax for slicing.
  + Matching of sub-slices in non-tail positions (e.g. `[a.., b, c]`) has been put behind the ‘advanced\_slice\_patterns’ feature
    gate and may be removed in the future.
  + Components of tuples and tuple structs can be extracted using
    the `value.0` syntax, currently behind the `tuple_indexing`
    feature gate.
  + The `#[crate_id]` attribute is no longer supported; versioning
    is handled by the package manager.
  + Renaming crate imports are now written `extern crate foo as bar`
    instead of `extern crate bar = foo`.
  + Renaming use statements are now written `use foo as bar` instead
    of `use bar = foo`.
  + `let` and `match` bindings and argument names in macros are now
    hygienic.
  + The new, more efficient, closure types (‘unboxed closures’) have
    been added under a feature gate, ‘unboxed\_closures’. These will
    soon replace the existing closure types, once higher-ranked
    trait lifetimes are added to the language.
  + `move` has been added as a keyword, for indicating closures
    that capture by value.
  + Mutation and assignment is no longer allowed in pattern guards.
  + Generic structs and enums can now have trait bounds.
  + The `Share` trait is now called `Sync` to free up the term
    ‘shared’ to refer to ‘shared reference’ (the default reference
    type.
  + Dynamically-sized types have been mostly implemented,
    unifying the behavior of fat-pointer types with the rest of the
    type system.
  + As part of dynamically-sized types, the `Sized` trait has been
    introduced, which qualifying types implement by default, and
    which type parameters expect by default. To specify that a type
    parameter does not need to be sized, write `<Sized? T>`. Most
    types are `Sized`, notable exceptions being unsized arrays
    (`[T]`) and trait types.
  + Closures can return `!`, as in `|| -> !` or `proc() -> !`.
  + Lifetime bounds can now be applied to type parameters and object
    types.
  + The old, reference counted GC type, `Gc<T>` which was once
    denoted by the `@` sigil, has finally been removed. GC will be
    revisited in the future.
* Libraries

  + Library documentation has been improved for a number of modules.
  + Bit-vectors, collections::bitv has been modernized.
  + The url crate is deprecated in favor of
    http://github.com/servo/rust-url, which can be installed with
    Cargo.
  + Most I/O stream types can be cloned and subsequently closed from
    a different thread.
  + A `std::time::Duration` type has been added for use in I/O
    methods that rely on timers, as well as in the ‘time’ crate’s
    `Timespec` arithmetic.
  + The runtime I/O abstraction layer that enabled the green thread
    scheduler to do non-thread-blocking I/O has been removed, along
    with the libuv-based implementation employed by the green thread
    scheduler. This will greatly simplify the future I/O work.
  + `collections::btree` has been rewritten to have a more
    idiomatic and efficient design.
* Tooling

  + rustdoc output now indicates the stability levels of API’s.
  + The `--crate-name` flag can specify the name of the crate
    being compiled, like `#[crate_name]`.
  + The `-C metadata` specifies additional metadata to hash into
    symbol names, and `-C extra-filename` specifies additional
    information to put into the output filename, for use by the
    package manager for versioning.
  + debug info generation has continued to improve and should be
    more reliable under both gdb and lldb.
  + rustc has experimental support for compiling in parallel
    using the `-C codegen-units` flag.
  + rustc no longer encodes rpath information into binaries by
    default.
* Misc

  + Stack usage has been optimized with LLVM lifetime annotations.
  + Official Rust binaries on Linux are more compatible with older
    kernels and distributions, built on CentOS 5.10.

[§](#version-0110-2014-07-02)Version 0.11.0 (2014-07-02)
========================================================

* ~1700 changes, numerous bugfixes
* Language

  + ~[T] has been removed from the language. This type is superseded by
    the Vec type.
  + ~str has been removed from the language. This type is superseded by
    the String type.
  + ~T has been removed from the language. This type is superseded by the
    Box type.
  + @T has been removed from the language. This type is superseded by the
    standard library’s std::gc::Gc type.
  + Struct fields are now all private by default.
  + Vector indices and shift amounts are both required to be a `uint`
    instead of any integral type.
  + Byte character, byte string, and raw byte string literals are now all
    supported by prefixing the normal literal with a `b`.
  + Multiple ABIs are no longer allowed in an ABI string
  + The syntax for lifetimes on closures/procedures has been tweaked
    slightly: `<'a>|A, B|: 'b + K -> T`
  + Floating point modulus has been removed from the language; however it
    is still provided by a library implementation.
  + Private enum variants are now disallowed.
  + The `priv` keyword has been removed from the language.
  + A closure can no longer be invoked through a &-pointer.
  + The `use foo, bar, baz;` syntax has been removed from the language.
  + The transmute intrinsic no longer works on type parameters.
  + Statics now allow blocks/items in their definition.
  + Trait bounds are separated from objects with + instead of : now.
  + Objects can no longer be read while they are mutably borrowed.
  + The address of a static is now marked as insignificant unless the
    #[inline(never)] attribute is placed it.
  + The #[unsafe\_destructor] attribute is now behind a feature gate.
  + Struct literals are no longer allowed in ambiguous positions such as
    if, while, match, and for..in.
  + Declaration of lang items and intrinsics are now feature-gated by
    default.
  + Integral literals no longer default to `int`, and floating point
    literals no longer default to `f64`. Literals must be suffixed with an
    appropriate type if inference cannot determine the type of the
    literal.
  + The Box type is no longer implicitly borrowed to &mut T.
  + Procedures are now required to not capture borrowed references.
* Libraries

  + The standard library is now a “facade” over a number of underlying
    libraries. This means that development on the standard library should
    be speedier due to smaller crates, as well as a clearer line between
    all dependencies.
  + A new library, libcore, lives under the standard library’s facade
    which is Rust’s “0-assumption” library, suitable for embedded and
    kernel development for example.
  + A regex crate has been added to the standard distribution. This crate
    includes statically compiled regular expressions.
  + The unwrap/unwrap\_err methods on Result require a Show bound for
    better error messages.
  + The return types of the std::comm primitives have been centralized
    around the Result type.
  + A number of I/O primitives have gained the ability to time out their
    operations.
  + A number of I/O primitives have gained the ability to close their
    reading/writing halves to cancel pending operations.
  + Reverse iterator methods have been removed in favor of `rev()` on
    their forward-iteration counterparts.
  + A bitflags! macro has been added to enable easy interop with C and
    management of bit flags.
  + A debug\_assert! macro is now provided which is disabled when
    `--cfg ndebug` is passed to the compiler.
  + A graphviz crate has been added for creating .dot files.
  + The std::cast module has been migrated into std::mem.
  + The std::local\_data api has been migrated from freestanding functions
    to being based on methods.
  + The Pod trait has been renamed to Copy.
  + jemalloc has been added as the default allocator for types.
  + The API for allocating memory has been changed to use proper alignment
    and sized deallocation
  + Connecting a TcpStream or binding a TcpListener is now based on a
    string address and a u16 port. This allows connecting to a hostname as
    opposed to an IP.
  + The Reader trait now contains a core method, read\_at\_least(), which
    correctly handles many repeated 0-length reads.
  + The process-spawning API is now centered around a builder-style
    Command struct.
  + The :? printing qualifier has been moved from the standard library to
    an external libdebug crate.
  + Eq/Ord have been renamed to PartialEq/PartialOrd. TotalEq/TotalOrd
    have been renamed to Eq/Ord.
  + The select/plural methods have been removed from format!. The escapes
    for { and } have also changed from { and } to {{ and }},
    respectively.
  + The TaskBuilder API has been re-worked to be a true builder, and
    extension traits for spawning native/green tasks have been added.
* Tooling

  + All breaking changes to the language or libraries now have their
    commit message annotated with `[breaking-change]` to allow for easy
    discovery of breaking changes.
  + The compiler will now try to suggest how to annotate lifetimes if a
    lifetime-related error occurs.
  + Debug info continues to be improved greatly with general bug fixes and
    better support for situations like link time optimization (LTO).
  + Usage of syntax extensions when cross-compiling has been fixed.
  + Functionality equivalent to GCC & Clang’s -ffunction-sections,
    -fdata-sections and –gc-sections has been enabled by default
  + The compiler is now stricter about where it will load module files
    from when a module is declared via `mod foo;`.
  + The #[phase(syntax)] attribute has been renamed to #[phase(plugin)].
    Syntax extensions are now discovered via a “plugin registrar” type
    which will be extended in the future to other various plugins.
  + Lints have been restructured to allow for dynamically loadable lints.
  + A number of rustdoc improvements:
    - The HTML output has been visually redesigned.
    - Markdown is now powered by hoedown instead of sundown.
    - Searching heuristics have been greatly improved.
    - The search index has been reduced in size by a great amount.
    - Cross-crate documentation via `pub use` has been greatly improved.
    - Primitive types are now hyperlinked and documented.
  + Documentation has been moved from static.rust-lang.org/doc to
    doc.rust-lang.org
  + A new sandbox, play.rust-lang.org, is available for running and
    sharing rust code examples on-line.
  + Unused attributes are now more robustly warned about.
  + The dead\_code lint now warns about unused struct fields.
  + Cross-compiling to iOS is now supported.
  + Cross-compiling to mipsel is now supported.
  + Stability attributes are now inherited by default and no longer apply
    to intra-crate usage, only inter-crate usage.
  + Error message related to non-exhaustive match expressions have been
    greatly improved.

[§](#version-010-2014-04-03)Version 0.10 (2014-04-03)
=====================================================

* ~1500 changes, numerous bugfixes
* Language

  + A new RFC process is now in place for modifying the language.
  + Patterns with `@`-pointers have been removed from the language.
  + Patterns with unique vectors (`~[T]`) have been removed from the
    language.
  + Patterns with unique strings (`~str`) have been removed from the
    language.
  + `@str` has been removed from the language.
  + `@[T]` has been removed from the language.
  + `@self` has been removed from the language.
  + `@Trait` has been removed from the language.
  + Headers on `~` allocations which contain `@` boxes inside the type for
    reference counting have been removed.
  + The semantics around the lifetimes of temporary expressions have changed,
    see #3511 and #11585 for more information.
  + Cross-crate syntax extensions are now possible, but feature gated. See
    #11151 for more information. This includes both `macro_rules!` macros as
    well as syntax extensions such as `format!`.
  + New lint modes have been added, and older ones have been turned on to be
    warn-by-default.
    - Unnecessary parentheses
    - Uppercase statics
    - Camel Case types
    - Uppercase variables
    - Publicly visible private types
    - `#[deriving]` with raw pointers
  + Unsafe functions can no longer be coerced to closures.
  + Various obscure macros such as `log_syntax!` are now behind feature gates.
  + The `#[simd]` attribute is now behind a feature gate.
  + Visibility is no longer allowed on `extern crate` statements, and
    unnecessary visibility (`priv`) is no longer allowed on `use` statements.
  + Trailing commas are now allowed in argument lists and tuple patterns.
  + The `do` keyword has been removed, it is now a reserved keyword.
  + Default type parameters have been implemented, but are feature gated.
  + Borrowed variables through captures in closures are now considered soundly.
  + `extern mod` is now `extern crate`
  + The `Freeze` trait has been removed.
  + The `Share` trait has been added for types that can be shared among
    threads.
  + Labels in macros are now hygienic.
  + Expression/statement macro invocations can be delimited with `{}` now.
  + Treatment of types allowed in `static mut` locations has been tweaked.
  + The `*` and `.` operators are now overloadable through the `Deref` and
    `DerefMut` traits.
  + `~Trait` and `proc` no longer have `Send` bounds by default.
  + Partial type hints are now supported with the `_` type marker.
  + An `Unsafe` type was introduced for interior mutability. It is now
    considered undefined to transmute from `&T` to `&mut T` without using the
    `Unsafe` type.
  + The #[linkage] attribute was implemented for extern statics/functions.
  + The inner attribute syntax has changed from `#[foo];` to `#![foo]`.
  + `Pod` was renamed to `Copy`.
* Libraries

  + The `libextra` library has been removed. It has now been decomposed into
    component libraries with smaller and more focused nuggets of
    functionality. The full list of libraries can be found on the
    documentation index page.
  + std: `std::condition` has been removed. All I/O errors are now propagated
    through the `Result` type. In order to assist with error handling, a
    `try!` macro for unwrapping errors with an early return and a lint for
    unused results has been added. See #12039 for more information.
  + std: The `vec` module has been renamed to `slice`.
  + std: A new vector type, `Vec<T>`, has been added in preparation for DST.
    This will become the only growable vector in the future.
  + std: `std::io` now has more public re-exports. Types such as `BufferedReader`
    are now found at `std::io::BufferedReader` instead of
    `std::io::buffered::BufferedReader`.
  + std: `print` and `println` are no longer in the prelude, the `print!` and
    `println!` macros are intended to be used instead.
  + std: `Rc` now has a `Weak` pointer for breaking cycles, and it no longer
    attempts to statically prevent cycles.
  + std: The standard distribution is adopting the policy of pushing failure
    to the user rather than failing in libraries. Many functions (such as
    `slice::last()`) now return `Option<T>` instead of `T` + failing.
  + std: `fmt::Default` has been renamed to `fmt::Show`, and it now has a new
    deriving mode: `#[deriving(Show)]`.
  + std: `ToStr` is now implemented for all types implementing `Show`.
  + std: The formatting trait methods now take `&self` instead of `&T`
  + std: The `invert()` method on iterators has been renamed to `rev()`
  + std: `std::num` has seen a reduction in the genericity of its traits,
    consolidating functionality into a few core traits.
  + std: Backtraces are now printed on task failure if the environment
    variable `RUST_BACKTRACE` is present.
  + std: Naming conventions for iterators have been standardized. More details
    can be found on the wiki’s style guide.
  + std: `eof()` has been removed from the `Reader` trait. Specific types may
    still implement the function.
  + std: Networking types are now cloneable to allow simultaneous reads/writes.
  + std: `assert_approx_eq!` has been removed
  + std: The `e` and `E` formatting specifiers for floats have been added to
    print them in exponential notation.
  + std: The `Times` trait has been removed
  + std: Indications of variance and opting out of builtin bounds is done
    through marker types in `std::kinds::marker` now
  + std: `hash` has been rewritten, `IterBytes` has been removed, and
    `#[deriving(Hash)]` is now possible.
  + std: `SharedChan` has been removed, `Sender` is now cloneable.
  + std: `Chan` and `Port` were renamed to `Sender` and `Receiver`.
  + std: `Chan::new` is now `channel()`.
  + std: A new synchronous channel type has been implemented.
  + std: A `select!` macro is now provided for selecting over `Receiver`s.
  + std: `hashmap` and `trie` have been moved to `libcollections`
  + std: `run` has been rolled into `io::process`
  + std: `assert_eq!` now uses `{}` instead of `{:?}`
  + std: The equality and comparison traits have seen some reorganization.
  + std: `rand` has moved to `librand`.
  + std: `to_{lower,upper}case` has been implemented for `char`.
  + std: Logging has been moved to `liblog`.
  + collections: `HashMap` has been rewritten for higher performance and less
    memory usage.
  + native: The default runtime is now `libnative`. If `libgreen` is desired,
    it can be booted manually. The runtime guide has more information and
    examples.
  + native: All I/O functionality except signals has been implemented.
  + green: Task spawning with `libgreen` has been optimized with stack caching
    and various trimming of code.
  + green: Tasks spawned by `libgreen` now have an unmapped guard page.
  + sync: The `extra::sync` module has been updated to modern rust (and moved
    to the `sync` library), tweaking and improving various interfaces while
    dropping redundant functionality.
  + sync: A new `Barrier` type has been added to the `sync` library.
  + sync: An efficient mutex for native and green tasks has been implemented.
  + serialize: The `base64` module has seen some improvement. It treats
    newlines better, has non-string error values, and has seen general
    cleanup.
  + fourcc: A `fourcc!` macro was introduced
  + hexfloat: A `hexfloat!` macro was implemented for specifying floats via a
    hexadecimal literal.
* Tooling

  + `rustpkg` has been deprecated and removed from the main repository. Its
    replacement, `cargo`, is under development.
  + Nightly builds of rust are now available
  + The memory usage of rustc has been improved many times throughout this
    release cycle.
  + The build process supports disabling rpath support for the rustc binary
    itself.
  + Code generation has improved in some cases, giving more information to the
    LLVM optimization passes to enable more extensive optimizations.
  + Debuginfo compatibility with lldb on OSX has been restored.
  + The master branch is now gated on an android bot, making building for
    android much more reliable.
  + Output flags have been centralized into one `--emit` flag.
  + Crate type flags have been centralized into one `--crate-type` flag.
  + Codegen flags have been consolidated behind a `-C` flag.
  + Linking against outdated crates now has improved error messages.
  + Error messages with lifetimes will often suggest how to annotate the
    function to fix the error.
  + Many more types are documented in the standard library, and new guides
    were written.
  + Many `rustdoc` improvements:
    - code blocks are syntax highlighted.
    - render standalone markdown files.
    - the –test flag tests all code blocks by default.
    - exported macros are displayed.
    - re-exported types have their documentation inlined at the location of the
      first re-export.
    - search works across crates that have been rendered to the same output
      directory.

[§](#version-09-2014-01-09)Version 0.9 (2014-01-09)
===================================================

* ~1800 changes, numerous bugfixes
* Language

  + The `float` type has been removed. Use `f32` or `f64` instead.
  + A new facility for enabling experimental features (feature gating) has
    been added, using the crate-level `#[feature(foo)]` attribute.
  + Managed boxes (@) are now behind a feature gate
    (`#[feature(managed_boxes)]`) in preparation for future removal. Use the
    standard library’s `Gc` or `Rc` types instead.
  + `@mut` has been removed. Use `std::cell::{Cell, RefCell}` instead.
  + Jumping back to the top of a loop is now done with `continue` instead of
    `loop`.
  + Strings can no longer be mutated through index assignment.
  + Raw strings can be created via the basic `r"foo"` syntax or with matched
    hash delimiters, as in `r###"foo"###`.
  + `~fn` is now written `proc (args) -> retval { ... }` and may only be
    called once.
  + The `&fn` type is now written `|args| -> ret` to match the literal form.
  + `@fn`s have been removed.
  + `do` only works with procs in order to make it obvious what the cost
    of `do` is.
  + Single-element tuple-like structs can no longer be dereferenced to
    obtain the inner value. A more comprehensive solution for overloading
    the dereference operator will be provided in the future.
  + The `#[link(...)]` attribute has been replaced with
    `#[crate_id = "name#vers"]`.
  + Empty `impl`s must be terminated with empty braces and may not be
    terminated with a semicolon.
  + Keywords are no longer allowed as lifetime names; the `self` lifetime
    no longer has any special meaning.
  + The old `fmt!` string formatting macro has been removed.
  + `printf!` and `printfln!` (old-style formatting) removed in favor of
    `print!` and `println!`.
  + `mut` works in patterns now, as in `let (mut x, y) = (1, 2);`.
  + The `extern mod foo (name = "bar")` syntax has been removed. Use
    `extern mod foo = "bar"` instead.
  + New reserved keywords: `alignof`, `offsetof`, `sizeof`.
  + Macros can have attributes.
  + Macros can expand to items with attributes.
  + Macros can expand to multiple items.
  + The `asm!` macro is feature-gated (`#[feature(asm)]`).
  + Comments may be nested.
  + Values automatically coerce to trait objects they implement, without
    an explicit `as`.
  + Enum discriminants are no longer an entire word but as small as needed to
    contain all the variants. The `repr` attribute can be used to override
    the discriminant size, as in `#[repr(int)]` for integer-sized, and
    `#[repr(C)]` to match C enums.
  + Non-string literals are not allowed in attributes (they never worked).
  + The FFI now supports variadic functions.
  + Octal numeric literals, as in `0o7777`.
  + The `concat!` syntax extension performs compile-time string concatenation.
  + The `#[fixed_stack_segment]` and `#[rust_stack]` attributes have been
    removed as Rust no longer uses segmented stacks.
  + Non-ascii identifiers are feature-gated (`#[feature(non_ascii_idents)]`).
  + Ignoring all fields of an enum variant or tuple-struct is done with `..`,
    not `*`; ignoring remaining fields of a struct is also done with `..`,
    not `_`; ignoring a slice of a vector is done with `..`, not `.._`.
  + `rustc` supports the “win64” calling convention via `extern "win64"`.
  + `rustc` supports the “system” calling convention, which defaults to the
    preferred convention for the target platform, “stdcall” on 32-bit Windows,
    “C” elsewhere.
  + The `type_overflow` lint (default: warn) checks literals for overflow.
  + The `unsafe_block` lint (default: allow) checks for usage of `unsafe`.
  + The `attribute_usage` lint (default: warn) warns about unknown
    attributes.
  + The `unknown_features` lint (default: warn) warns about unknown
    feature gates.
  + The `dead_code` lint (default: warn) checks for dead code.
  + Rust libraries can be linked statically to one another
  + `#[link_args]` is behind the `link_args` feature gate.
  + Native libraries are now linked with `#[link(name = "foo")]`
  + Native libraries can be statically linked to a rust crate
    (`#[link(name = "foo", kind = "static")]`).
  + Native OS X frameworks are now officially supported
    (`#[link(name = "foo", kind = "framework")]`).
  + The `#[thread_local]` attribute creates thread-local (not task-local)
    variables. Currently behind the `thread_local` feature gate.
  + The `return` keyword may be used in closures.
  + Types that can be copied via a memcpy implement the `Pod` kind.
  + The `cfg` attribute can now be used on struct fields and enum variants.
* Libraries

  + std: The `option` and `result` API’s have been overhauled to make them
    simpler, more consistent, and more composable.
  + std: The entire `std::io` module has been replaced with one that is
    more comprehensive and that properly interfaces with the underlying
    scheduler. File, TCP, UDP, Unix sockets, pipes, and timers are all
    implemented.
  + std: `io::util` contains a number of useful implementations of
    `Reader` and `Writer`, including `NullReader`, `NullWriter`,
    `ZeroReader`, `TeeReader`.
  + std: The reference counted pointer type `extra::rc` moved into std.
  + std: The `Gc` type in the `gc` module will replace `@` (it is currently
    just a wrapper around it).
  + std: The `Either` type has been removed.
  + std: `fmt::Default` can be implemented for any type to provide default
    formatting to the `format!` macro, as in `format!("{}", myfoo)`.
  + std: The `rand` API continues to be tweaked.
  + std: The `rust_begin_unwind` function, useful for inserting breakpoints
    on failure in gdb, is now named `rust_fail`.
  + std: The `each_key` and `each_value` methods on `HashMap` have been
    replaced by the `keys` and `values` iterators.
  + std: Functions dealing with type size and alignment have moved from the
    `sys` module to the `mem` module.
  + std: The `path` module was written and API changed.
  + std: `str::from_utf8` has been changed to cast instead of allocate.
  + std: `starts_with` and `ends_with` methods added to vectors via the
    `ImmutableEqVector` trait, which is in the prelude.
  + std: Vectors can be indexed with the `get_opt` method, which returns `None`
    if the index is out of bounds.
  + std: Task failure no longer propagates between tasks, as the model was
    complex, expensive, and incompatible with thread-based tasks.
  + std: The `Any` type can be used for dynamic typing.
  + std: `~Any` can be passed to the `fail!` macro and retrieved via
    `task::try`.
  + std: Methods that produce iterators generally do not have an `_iter`
    suffix now.
  + std: `cell::Cell` and `cell::RefCell` can be used to introduce mutability
    roots (mutable fields, etc.). Use instead of e.g. `@mut`.
  + std: `util::ignore` renamed to `prelude::drop`.
  + std: Slices have `sort` and `sort_by` methods via the `MutableVector`
    trait.
  + std: `vec::raw` has seen a lot of cleanup and API changes.
  + std: The standard library no longer includes any C++ code, and very
    minimal C, eliminating the dependency on libstdc++.
  + std: Runtime scheduling and I/O functionality has been factored out into
    extensible interfaces and is now implemented by two different crates:
    libnative, for native threading and I/O; and libgreen, for green threading
    and I/O. This paves the way for using the standard library in more limited
    embedded environments.
  + std: The `comm` module has been rewritten to be much faster, have a
    simpler, more consistent API, and to work for both native and green
    threading.
  + std: All libuv dependencies have been moved into the rustuv crate.
  + native: New implementations of runtime scheduling on top of OS threads.
  + native: New native implementations of TCP, UDP, file I/O, process spawning,
    and other I/O.
  + green: The green thread scheduler and message passing types are almost
    entirely lock-free.
  + extra: The `flatpipes` module had bitrotted and was removed.
  + extra: All crypto functions have been removed and Rust now has a policy of
    not reimplementing crypto in the standard library. In the future crypto
    will be provided by external crates with bindings to established libraries.
  + extra: `c_vec` has been modernized.
  + extra: The `sort` module has been removed. Use the `sort` method on
    mutable slices.
* Tooling

  + The `rust` and `rusti` commands have been removed, due to lack of
    maintenance.
  + `rustdoc` was completely rewritten.
  + `rustdoc` can test code examples in documentation.
  + `rustpkg` can test packages with the argument, ‘test’.
  + `rustpkg` supports arbitrary dependencies, including C libraries.
  + `rustc`’s support for generating debug info is improved again.
  + `rustc` has better error reporting for unbalanced delimiters.
  + `rustc`’s JIT support was removed due to bitrot.
  + Executables and static libraries can be built with LTO (-Z lto)
  + `rustc` adds a `--dep-info` flag for communicating dependencies to
    build tools.

[§](#version-08-2013-09-26)Version 0.8 (2013-09-26)
===================================================

* ~2200 changes, numerous bugfixes
* Language

  + The `for` loop syntax has changed to work with the `Iterator` trait.
  + At long last, unwinding works on Windows.
  + Default methods are ready for use.
  + Many trait inheritance bugs fixed.
  + Owned and borrowed trait objects work more reliably.
  + `copy` is no longer a keyword. It has been replaced by the `Clone` trait.
  + rustc can omit emission of code for the `debug!` macro if it is passed
    `--cfg ndebug`
  + mod.rs is now “blessed”. When loading `mod foo;`, rustc will now look
    for foo.rs, then foo/mod.rs, and will generate an error when both are
    present.
  + Strings no longer contain trailing nulls. The new `std::c_str` module
    provides new mechanisms for converting to C strings.
  + The type of foreign functions is now `extern "C" fn` instead of `\*u8’.
  + The FFI has been overhauled such that foreign functions are called directly,
    instead of through a stack-switching wrapper.
  + Calling a foreign function must be done through a Rust function with the
    `#[fixed_stack_segment]` attribute.
  + The `externfn!` macro can be used to declare both a foreign function and
    a `#[fixed_stack_segment]` wrapper at once.
  + `pub` and `priv` modifiers on `extern` blocks are no longer parsed.
  + `unsafe` is no longer allowed on extern fns - they are all unsafe.
  + `priv` is disallowed everywhere except for struct fields and enum variants.
  + `&T` (besides `&'static T`) is no longer allowed in `@T`.
  + `ref` bindings in irrefutable patterns work correctly now.
  + `char` is now prevented from containing invalid code points.
  + Casting to `bool` is no longer allowed.
  + `\0` is now accepted as an escape in chars and strings.
  + `yield` is a reserved keyword.
  + `typeof` is a reserved keyword.
  + Crates may be imported by URL with `extern mod foo = "url";`.
  + Explicit enum discriminants may be given as uints as in `enum E { V = 0u }`
  + Static vectors can be initialized with repeating elements,
    e.g. `static foo: [u8, .. 100]: [0, .. 100];`.
  + Static structs can be initialized with functional record update,
    e.g. `static foo: Foo = Foo { a: 5, .. bar };`.
  + `cfg!` can be used to conditionally execute code based on the crate
    configuration, similarly to `#[cfg(...)]`.
  + The `unnecessary_qualification` lint detects unneeded module
    prefixes (default: allow).
  + Arithmetic operations have been implemented on the SIMD types in
    `std::unstable::simd`.
  + Exchange allocation headers were removed, reducing memory usage.
  + `format!` implements a completely new, extensible, and higher-performance
    string formatting system. It will replace `fmt!`.
  + `print!` and `println!` write formatted strings (using the `format!`
    extension) to stdout.
  + `write!` and `writeln!` write formatted strings (using the `format!`
    extension) to the new Writers in `std::rt::io`.
  + The library section in which a function or static is placed may
    be specified with `#[link_section = "..."]`.
  + The `proto!` syntax extension for defining bounded message protocols
    was removed.
  + `macro_rules!` is hygienic for `let` declarations.
  + The `#[export_name]` attribute specifies the name of a symbol.
  + `unreachable!` can be used to indicate unreachable code, and fails
    if executed.
* Libraries

  + std: Transitioned to the new runtime, written in Rust.
  + std: Added an experimental I/O library, `rt::io`, based on the new
    runtime.
  + std: A new generic `range` function was added to the prelude, replacing
    `uint::range` and friends.
  + std: `range_rev` no longer exists. Since range is an iterator it can be
    reversed with `range(lo, hi).invert()`.
  + std: The `chain` method on option renamed to `and_then`; `unwrap_or_default`
    renamed to `unwrap_or`.
  + std: The `iterator` module was renamed to `iter`.
  + std: Integral types now support the `checked_add`, `checked_sub`, and
    `checked_mul` operations for detecting overflow.
  + std: Many methods in `str`, `vec`, `option,` result` were renamed for
    consistency.
  + std: Methods are standardizing on conventions for casting methods:
    `to_foo` for copying, `into_foo` for moving, `as_foo` for temporary
    and cheap casts.
  + std: The `CString` type in `c_str` provides new ways to convert to and
    from C strings.
  + std: `DoubleEndedIterator` can yield elements in two directions.
  + std: The `mut_split` method on vectors partitions an `&mut [T]` into
    two splices.
  + std: `str::from_bytes` renamed to `str::from_utf8`.
  + std: `pop_opt` and `shift_opt` methods added to vectors.
  + std: The task-local data interface no longer uses @, and keys are
    no longer function pointers.
  + std: The `swap_unwrap` method of `Option` renamed to `take_unwrap`.
  + std: Added `SharedPort` to `comm`.
  + std: `Eq` has a default method for `ne`; only `eq` is required
    in implementations.
  + std: `Ord` has default methods for `le`, `gt` and `ge`; only `lt`
    is required in implementations.
  + std: `is_utf8` performance is improved, impacting many string functions.
  + std: `os::MemoryMap` provides cross-platform mmap.
  + std: `ptr::offset` is now unsafe, but also more optimized. Offsets that
    are not ‘in-bounds’ are considered undefined.
  + std: Many freestanding functions in `vec` removed in favor of methods.
  + std: Many freestanding functions on scalar types removed in favor of
    methods.
  + std: Many options to task builders were removed since they don’t make
    sense in the new scheduler design.
  + std: More containers implement `FromIterator` so can be created by the
    `collect` method.
  + std: More complete atomic types in `unstable::atomics`.
  + std: `comm::PortSet` removed.
  + std: Mutating methods in the `Set` and `Map` traits have been moved into
    the `MutableSet` and `MutableMap` traits. `Container::is_empty`,
    `Map::contains_key`, `MutableMap::insert`, and `MutableMap::remove` have
    default implementations.
  + std: Various `from_str` functions were removed in favor of a generic
    `from_str` which is available in the prelude.
  + std: `util::unreachable` removed in favor of the `unreachable!` macro.
  + extra: `dlist`, the doubly-linked list was modernized.
  + extra: Added a `hex` module with `ToHex` and `FromHex` traits.
  + extra: Added `glob` module, replacing `std::os::glob`.
  + extra: `rope` was removed.
  + extra: `deque` was renamed to `ringbuf`. `RingBuf` implements `Deque`.
  + extra: `net`, and `timer` were removed. The experimental replacements
    are `std::rt::io::net` and `std::rt::io::timer`.
  + extra: Iterators implemented for `SmallIntMap`.
  + extra: Iterators implemented for `Bitv` and `BitvSet`.
  + extra: `SmallIntSet` removed. Use `BitvSet`.
  + extra: Performance of JSON parsing greatly improved.
  + extra: `semver` updated to SemVer 2.0.0.
  + extra: `term` handles more terminals correctly.
  + extra: `dbg` module removed.
  + extra: `par` module removed.
  + extra: `future` was cleaned up, with some method renames.
  + extra: Most free functions in `getopts` were converted to methods.
* Other

  + rustc’s debug info generation (`-Z debug-info`) is greatly improved.
  + rustc accepts `--target-cpu` to compile to a specific CPU architecture,
    similarly to gcc’s `--march` flag.
  + rustc’s performance compiling small crates is much better.
  + rustpkg has received many improvements.
  + rustpkg supports git tags as package IDs.
  + rustpkg builds into target-specific directories so it can be used for
    cross-compiling.
  + The number of concurrent test tasks is controlled by the environment
    variable RUST\_TEST\_TASKS.
  + The test harness can now report metrics for benchmarks.
  + All tools have man pages.
  + Programs compiled with `--test` now support the `-h` and `--help` flags.
  + The runtime uses jemalloc for allocations.
  + Segmented stacks are temporarily disabled as part of the transition to
    the new runtime. Stack overflows are possible!
  + A new documentation backend, rustdoc\_ng, is available for use. It is
    still invoked through the normal `rustdoc` command.

[§](#version-07-2013-07-03)Version 0.7 (2013-07-03)
===================================================

* ~2000 changes, numerous bugfixes
* Language

  + `impl`s no longer accept a visibility qualifier. Put them on methods
    instead.
  + The borrow checker has been rewritten with flow-sensitivity, fixing
    many bugs and inconveniences.
  + The `self` parameter no longer implicitly means `&'self self`,
    and can be explicitly marked with a lifetime.
  + Overloadable compound operators (`+=`, etc.) have been temporarily
    removed due to bugs.
  + The `for` loop protocol now requires `for`-iterators to return `bool`
    so they compose better.
  + The `Durable` trait is replaced with the `'static` bounds.
  + Trait default methods work more often.
  + Structs with the `#[packed]` attribute have byte alignment and
    no padding between fields.
  + Type parameters bound by `Copy` must now be copied explicitly with
    the `copy` keyword.
  + It is now illegal to move out of a dereferenced unsafe pointer.
  + `Option<~T>` is now represented as a nullable pointer.
  + `@mut` does dynamic borrow checks correctly.
  + The `main` function is only detected at the topmost level of the crate.
    The `#[main]` attribute is still valid anywhere.
  + Struct fields may no longer be mutable. Use inherited mutability.
  + The `#[no_send]` attribute makes a type that would otherwise be
    `Send`, not.
  + The `#[no_freeze]` attribute makes a type that would otherwise be
    `Freeze`, not.
  + Unbounded recursion will abort the process after reaching the limit
    specified by the `RUST_MAX_STACK` environment variable (default: 1GB).
  + The `vecs_implicitly_copyable` lint mode has been removed. Vectors
    are never implicitly copyable.
  + `#[static_assert]` makes compile-time assertions about static bools.
  + At long last, ‘argument modes’ no longer exist.
  + The rarely used `use mod` statement no longer exists.
* Syntax extensions

  + `fail!` and `assert!` accept `~str`, `&'static str` or `fmt!`-style
    argument list.
  + `Encodable`, `Decodable`, `Ord`, `TotalOrd`, `TotalEq`, `DeepClone`,
    `Rand`, `Zero` and `ToStr` can all be automatically derived with
    `#[deriving(...)]`.
  + The `bytes!` macro returns a vector of bytes for string, u8, char,
    and unsuffixed integer literals.
* Libraries

  + The `core` crate was renamed to `std`.
  + The `std` crate was renamed to `extra`.
  + More and improved documentation.
  + std: `iterator` module for external iterator objects.
  + Many old-style (internal, higher-order function) iterators replaced by
    implementations of `Iterator`.
  + std: Many old internal vector and string iterators,
    incl. `any`, `all`. removed.
  + std: The `finalize` method of `Drop` renamed to `drop`.
  + std: The `drop` method now takes `&mut self` instead of `&self`.
  + std: The prelude no longer re-exports any modules, only types and traits.
  + std: Prelude additions: `print`, `println`, `FromStr`, `ApproxEq`, `Equiv`,
    `Iterator`, `IteratorUtil`, many numeric traits, many tuple traits.
  + std: New numeric traits: `Fractional`, `Real`, `RealExt`, `Integer`, `Ratio`,
    `Algebraic`, `Trigonometric`, `Exponential`, `Primitive`.
  + std: Tuple traits and accessors defined for up to 12-tuples, e.g.
    `(0, 1, 2).n2()` or `(0, 1, 2).n2_ref()`.
  + std: Many types implement `Clone`.
  + std: `path` type renamed to `Path`.
  + std: `mut` module and `Mut` type removed.
  + std: Many standalone functions removed in favor of methods and iterators
    in `vec`, `str`. In the future methods will also work as functions.
  + std: `reinterpret_cast` removed. Use `transmute`.
  + std: ascii string handling in `std::ascii`.
  + std: `Rand` is implemented for ~/@.
  + std: `run` module for spawning processes overhauled.
  + std: Various atomic types added to `unstable::atomic`.
  + std: Various types implement `Zero`.
  + std: `LinearMap` and `LinearSet` renamed to `HashMap` and `HashSet`.
  + std: Borrowed pointer functions moved from `ptr` to `borrow`.
  + std: Added `os::mkdir_recursive`.
  + std: Added `os::glob` function performs filesystems globs.
  + std: `FuzzyEq` renamed to `ApproxEq`.
  + std: `Map` now defines `pop` and `swap` methods.
  + std: `Cell` constructors converted to static methods.
  + extra: `rc` module adds the reference counted pointers, `Rc` and `RcMut`.
  + extra: `flate` module moved from `std` to `extra`.
  + extra: `fileinput` module for iterating over a series of files.
  + extra: `Complex` number type and `complex` module.
  + extra: `Rational` number type and `rational` module.
  + extra: `BigInt`, `BigUint` implement numeric and comparison traits.
  + extra: `term` uses terminfo now, is more correct.
  + extra: `arc` functions converted to methods.
  + extra: Implementation of fixed output size variations of SHA-2.
* Tooling

  + `unused_variables` lint mode for unused variables (default: warn).
  + `unused_unsafe` lint mode for detecting unnecessary `unsafe` blocks
    (default: warn).
  + `unused_mut` lint mode for identifying unused `mut` qualifiers
    (default: warn).
  + `dead_assignment` lint mode for unread variables (default: warn).
  + `unnecessary_allocation` lint mode detects some heap allocations that are
    immediately borrowed so could be written without allocating (default: warn).
  + `missing_doc` lint mode (default: allow).
  + `unreachable_code` lint mode (default: warn).
  + The `rusti` command has been rewritten and a number of bugs addressed.
  + rustc outputs in color on more terminals.
  + rustc accepts a `--link-args` flag to pass arguments to the linker.
  + rustc accepts a `-Z print-link-args` flag for debugging linkage.
  + Compiling with `-g` will make the binary record information about
    dynamic borrowcheck failures for debugging.
  + rustdoc has a nicer stylesheet.
  + Various improvements to rustdoc.
  + Improvements to rustpkg (see the detailed release notes).

[§](#version-06-2013-04-03)Version 0.6 (2013-04-03)
===================================================

* ~2100 changes, numerous bugfixes
* Syntax changes

  + The self type parameter in traits is now spelled `Self`
  + The `self` parameter in trait and impl methods must now be explicitly
    named (for example: `fn f(&self) { }`). Implicit self is deprecated.
  + Static methods no longer require the `static` keyword and instead
    are distinguished by the lack of a `self` parameter
  + Replaced the `Durable` trait with the `'static` lifetime
  + The old closure type syntax with the trailing sigil has been
    removed in favor of the more consistent leading sigil
  + `super` is a keyword, and may be prefixed to paths
  + Trait bounds are separated with `+` instead of whitespace
  + Traits are implemented with `impl Trait for Type`
    instead of `impl Type: Trait`
  + Lifetime syntax is now `&'l foo` instead of `&l/foo`
  + The `export` keyword has finally been removed
  + The `move` keyword has been removed (see “Semantic changes”)
  + The interior mutability qualifier on vectors, `[mut T]`, has been
    removed. Use `&mut [T]`, etc.
  + `mut` is no longer valid in `~mut T`. Use inherited mutability
  + `fail` is no longer a keyword. Use `fail!()`
  + `assert` is no longer a keyword. Use `assert!()`
  + `log` is no longer a keyword. use `debug!`, etc.
  + 1-tuples may be represented as `(T,)`
  + Struct fields may no longer be `mut`. Use inherited mutability,
    `@mut T`, `core::mut` or `core::cell`
  + `extern mod { ... }` is no longer valid syntax for foreign
    function modules. Use extern blocks: `extern { ... }`
  + Newtype enums removed. Use tuple-structs.
  + Trait implementations no longer support visibility modifiers
  + Pattern matching over vectors improved and expanded
  + `const` renamed to `static` to correspond to lifetime name,
    and make room for future `static mut` unsafe mutable globals.
  + Replaced `#[deriving_eq]` with `#[deriving(Eq)]`, etc.
  + `Clone` implementations can be automatically generated with
    `#[deriving(Clone)]`
  + Casts to traits must use a pointer sigil, e.g. `@foo as @Bar`
    instead of `foo as Bar`.
  + Fixed length vector types are now written as `[int, .. 3]`
    instead of `[int * 3]`.
  + Fixed length vector types can express the length as a constant
    expression. (ex: `[int, .. GL_BUFFER_SIZE - 2]`)
* Semantic changes

  + Types with owned pointers or custom destructors move by default,
    eliminating the `move` keyword
  + All foreign functions are considered unsafe
  + &mut is now unaliasable
  + Writes to borrowed @mut pointers are prevented dynamically
  + () has size 0
  + The name of the main function can be customized using #[main]
  + The default type of an inferred closure is &fn instead of @fn
  + `use` statements may no longer be “chained” - they cannot import
    identifiers imported by previous `use` statements
  + `use` statements are crate relative, importing from the “top”
    of the crate by default. Paths may be prefixed with `super::`
    or `self::` to change the search behavior.
  + Method visibility is inherited from the implementation declaration
  + Structural records have been removed
  + Many more types can be used in static items, including enums
    ’static-lifetime pointers and vectors
  + Pattern matching over vectors improved and expanded
  + Typechecking of closure types has been overhauled to
    improve inference and eliminate unsoundness
  + Macros leave scope at the end of modules, unless that module is
    tagged with #[macro\_escape]
* Libraries

  + Added big integers to `std::bigint`
  + Removed `core::oldcomm` module
  + Added pipe-based `core::comm` module
  + Numeric traits have been reorganized under `core::num`
  + `vec::slice` finally returns a slice
  + `debug!` and friends don’t require a format string, e.g. `debug!(Foo)`
  + Containers reorganized around traits in `core::container`
  + `core::dvec` removed, `~[T]` is a drop-in replacement
  + `core::send_map` renamed to `core::hashmap`
  + `std::map` removed; replaced with `core::hashmap`
  + `std::treemap` reimplemented as an owned balanced tree
  + `std::deque` and `std::smallintmap` reimplemented as owned containers
  + `core::trie` added as a fast ordered map for integer keys
  + Set types added to `core::hashmap`, `core::trie` and `std::treemap`
  + `Ord` split into `Ord` and `TotalOrd`. `Ord` is still used to
    overload the comparison operators, whereas `TotalOrd` is used
    by certain container types
* Other

  + Replaced the ‘cargo’ package manager with ‘rustpkg’
  + Added all-purpose ‘rust’ tool
  + `rustc --test` now supports benchmarks with the `#[bench]` attribute
  + rustc now *attempts* to offer spelling suggestions
  + Improved support for ARM and Android
  + Preliminary MIPS backend
  + Improved foreign function ABI implementation for x86, x86\_64
  + Various memory usage improvements
  + Rust code may be embedded in foreign code under limited circumstances
  + Inline assembler supported by new asm!() syntax extension.

[§](#version-05-2012-12-21)Version 0.5 (2012-12-21)
===================================================

* ~900 changes, numerous bugfixes
* Syntax changes

  + Removed `<-` move operator
  + Completed the transition from the `#fmt` extension syntax to `fmt!`
  + Removed old fixed length vector syntax - `[T]/N`
  + New token-based quasi-quoters, `quote_tokens!`, `quote_expr!`, etc.
  + Macros may now expand to items and statements
  + `a.b()` is always parsed as a method call, never as a field projection
  + `Eq` and `IterBytes` implementations can be automatically generated
    with `#[deriving_eq]` and `#[deriving_iter_bytes]` respectively
  + Removed the special crate language for `.rc` files
  + Function arguments may consist of any irrefutable pattern
* Semantic changes

  + `&` and `~` pointers may point to objects
  + Tuple structs - `struct Foo(Bar, Baz)`. Will replace newtype enums.
  + Enum variants may be structs
  + Destructors can be added to all nominal types with the Drop trait
  + Structs and nullary enum variants may be constants
  + Values that cannot be implicitly copied are now automatically moved
    without writing `move` explicitly
  + `&T` may now be coerced to `*T`
  + Coercions happen in `let` statements as well as function calls
  + `use` statements now take crate-relative paths
  + The module and type namespaces have been merged so that static
    method names can be resolved under the trait in which they are
    declared
* Improved support for language features

  + Trait inheritance works in many scenarios
  + More support for explicit self arguments in methods - `self`, `&self`
    `@self`, and `~self` all generally work as expected
  + Static methods work in more situations
  + Experimental: Traits may declare default methods for the implementations
    to use
* Libraries

  + New condition handling system in `core::condition`
  + Timsort added to `std::sort`
  + New priority queue, `std::priority_queue`
  + Pipes for serializable types, `std::flatpipes’
  + Serialization overhauled to be trait-based
  + Expanded `getopts` definitions
  + Moved futures to `std`
  + More functions are pure now
  + `core::comm` renamed to `oldcomm`. Still deprecated
  + `rustdoc` and `cargo` are libraries now
* Misc

  + Added a preliminary REPL, `rusti`
  + License changed from MIT to dual MIT/APL2

[§](#version-04-2012-10-15)Version 0.4 (2012-10-15)
===================================================

* ~2000 changes, numerous bugfixes
* Syntax

  + All keywords are now strict and may not be used as identifiers anywhere
  + Keyword removal: ‘again’, ‘import’, ‘check’, ‘new’, ‘owned’, ‘send’,
    ‘of’, ‘with’, ‘to’, ‘class’.
  + Classes are replaced with simpler structs
  + Explicit method self types
  + `ret` became `return` and `alt` became `match`
  + `import` is now `use`; `use is now` extern mod`
  + `extern mod { ... }` is now `extern { ... }`
  + `use mod` is the recommended way to import modules
  + `pub` and `priv` replace deprecated export lists
  + The syntax of `match` pattern arms now uses fat arrow (=>)
  + `main` no longer accepts an args vector; use `os::args` instead
* Semantics

  + Trait implementations are now coherent, ala Haskell typeclasses
  + Trait methods may be static
  + Argument modes are deprecated
  + Borrowed pointers are much more mature and recommended for use
  + Strings and vectors in the static region are stored in constant memory
  + Typestate was removed
  + Resolution rewritten to be more reliable
  + Support for ‘dual-mode’ data structures (freezing and thawing)
* Libraries

  + Most binary operators can now be overloaded via the traits in
    `core::ops’
  + `std::net::url` for representing URLs
  + Sendable hash maps in `core::send_map`
  + `core::task’ gained a (currently unsafe) task-local storage API
* Concurrency

  + An efficient new intertask communication primitive called the pipe,
    along with a number of higher-level channel types, in `core::pipes`
  + `std::arc`, an atomically reference counted, immutable, shared memory
    type
  + `std::sync`, various exotic synchronization tools based on arcs and pipes
  + Futures are now based on pipes and sendable
  + More robust linked task failure
  + Improved task builder API
* Other

  + Improved error reporting
  + Preliminary JIT support
  + Preliminary work on precise GC
  + Extensive architectural improvements to rustc
  + Begun a transition away from buggy C++-based reflection (shape) code to
    Rust-based (visitor) code
  + All hash functions and tables converted to secure, randomized SipHash

[§](#version-03--2012-07-12)Version 0.3 (2012-07-12)
====================================================

* ~1900 changes, numerous bugfixes
* New coding conveniences

  + Integer-literal suffix inference
  + Per-item control over warnings, errors
  + #[cfg(windows)] and #[cfg(unix)] attributes
  + Documentation comments
  + More compact closure syntax
  + ‘do’ expressions for treating higher-order functions as
    control structures
  + \*-patterns (wildcard extended to all constructor fields)
* Semantic cleanup

  + Name resolution pass and exhaustiveness checker rewritten
  + Region pointers and borrow checking supersede alias
    analysis
  + Init-ness checking is now provided by a region-based liveness
    pass instead of the typestate pass; same for last-use analysis
  + Extensive work on region pointers
* Experimental new language features

  + Slices and fixed-size, interior-allocated vectors
  + #!-comments for lang versioning, shell execution
  + Destructors and iface implementation for classes;
    type-parameterized classes and class methods
  + ‘const’ type kind for types that can be used to implement
    shared-memory concurrency patterns
* Type reflection
* Removal of various obsolete features

  + Keywords: ‘be’, ‘prove’, ‘syntax’, ‘note’, ‘mutable’, ‘bind’,
    ‘crust’, ‘native’ (now ‘extern’), ‘cont’ (now ‘again’)
  + Constructs: do-while loops (‘do’ repurposed), fn binding,
    resources (replaced by destructors)
* Compiler reorganization

  + Syntax-layer of compiler split into separate crate
  + Clang (from LLVM project) integrated into build
  + Typechecker split into sub-modules
* New library code

  + New time functions
  + Extension methods for many built-in types
  + Arc: atomic-refcount read-only / exclusive-use shared cells
  + Par: parallel map and search routines
  + Extensive work on libuv interface
  + Much vector code moved to libraries
  + Syntax extensions: #line, #col, #file, #mod, #stringify,
    #include, #include\_str, #include\_bin
* Tool improvements

  + Cargo automatically resolves dependencies

[§](#version-02--2012-03-29)Version 0.2 (2012-03-29)
====================================================

* > 1500 changes, numerous bugfixes
* New docs and doc tooling
* New port: FreeBSD x86\_64
* Compilation model enhancements

  + Generics now specialized, multiply instantiated
  + Functions now inlined across separate crates
* Scheduling, stack and threading fixes

  + Noticeably improved message-passing performance
  + Explicit schedulers
  + Callbacks from C
  + Helgrind clean
* Experimental new language features

  + Operator overloading
  + Region pointers
  + Classes
* Various language extensions

  + C-callback function types: ‘crust fn …’
  + Infinite-loop construct: ‘loop { … }’
  + Shorten ‘mutable’ to ‘mut’
  + Required mutable-local qualifier: ‘let mut …’
  + Basic glob-exporting: ‘export foo::\*;’
  + Alt now exhaustive, ‘alt check’ for runtime-checked
  + Block-function form of ‘for’ loop, with ‘break’ and ‘ret’.
* New library code

  + AST quasi-quote syntax extension
  + Revived libuv interface
  + New modules: core::{future, iter}, std::arena
  + Merged per-platform std::{os\*, fs\*} to core::{libc, os}
  + Extensive cleanup, regularization in libstd, libcore

[§](#version-01--2012-01-20)Version 0.1 (2012-01-20)
====================================================

* Most language features work, including:

  + Unique pointers, unique closures, move semantics
  + Interface-constrained generics
  + Static interface dispatch
  + Stack growth
  + Multithread task scheduling
  + Typestate predicates
  + Failure unwinding, destructors
  + Pattern matching and destructuring assignment
  + Lightweight block-lambda syntax
  + Preliminary macro-by-example
* Compiler works with the following configurations:

  + Linux: x86 and x86\_64 hosts and targets
  + macOS: x86 and x86\_64 hosts and targets
  + Windows: x86 hosts and targets
* Cross compilation / multi-target configuration supported.
* Preliminary API-documentation and package-management tools included.

Known issues:

* Documentation is incomplete.
* Performance is below intended target.
* Standard library APIs are subject to extensive change, reorganization.
* Language-level versioning is not yet operational - future code will
  break unexpectedly.

---

1. https://doc.rust-lang.org/nightly/rustc/check-cfg.html [↩](#fnref1)

Copyright © 2011 The Rust Project Developers. Licensed under the
[Apache License, Version 2.0](http://www.apache.org/licenses/LICENSE-2.0)
or the [MIT license](https://opensource.org/licenses/MIT), at your option.

This file may not be copied, modified, or distributed except according to those terms.