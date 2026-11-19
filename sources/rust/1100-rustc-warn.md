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

The rustc book
==============

[Warn-by-default Lints](#warn-by-default-lints)
===============================================

These lints are all set to the ‘warn’ level by default.

* [`ambiguous_derive_helpers`](#ambiguous-derive-helpers)
* [`ambiguous_glob_imported_traits`](#ambiguous-glob-imported-traits)
* [`ambiguous_glob_reexports`](#ambiguous-glob-reexports)
* [`ambiguous_import_visibilities`](#ambiguous-import-visibilities)
* [`ambiguous_panic_imports`](#ambiguous-panic-imports)
* [`ambiguous_wide_pointer_comparisons`](#ambiguous-wide-pointer-comparisons)
* [`anonymous_parameters`](#anonymous-parameters)
* [`array_into_iter`](#array-into-iter)
* [`asm_sub_register`](#asm-sub-register)
* [`async_fn_in_trait`](#async-fn-in-trait)
* [`bad_asm_style`](#bad-asm-style)
* [`bare-trait-object`](#bare-trait-object)
* [`bare_trait_objects`](#bare-trait-objects)
* [`boxed_slice_into_iter`](#boxed-slice-into-iter)
* [`break_with_label_and_loop`](#break-with-label-and-loop)
* [`c_void_returns`](#c-void-returns)
* [`clashing_extern_declarations`](#clashing-extern-declarations)
* [`coherence_leak_check`](#coherence-leak-check)
* [`confusable_idents`](#confusable-idents)
* [`const_evaluatable_unchecked`](#const-evaluatable-unchecked)
* [`const_item_interior_mutations`](#const-item-interior-mutations)
* [`const_item_mutation`](#const-item-mutation)
* [`dangling_pointers_from_locals`](#dangling-pointers-from-locals)
* [`dangling_pointers_from_temporaries`](#dangling-pointers-from-temporaries)
* [`dead_code`](#dead-code)
* [`deprecated`](#deprecated)
* [`deprecated_where_clause_location`](#deprecated-where-clause-location)
* [`double_negations`](#double-negations)
* [`drop_bounds`](#drop-bounds)
* [`dropping_copy_types`](#dropping-copy-types)
* [`dropping_references`](#dropping-references)
* [`duplicate_macro_attributes`](#duplicate-macro-attributes)
* [`dyn_drop`](#dyn-drop)
* [`ellipsis_inclusive_range_patterns`](#ellipsis-inclusive-range-patterns)
* [`exported_private_dependencies`](#exported-private-dependencies)
* [`float_literal_f32_fallback`](#float-literal-f32-fallback)
* [`for_loops_over_fallibles`](#for-loops-over-fallibles)
* [`forbidden_lint_groups`](#forbidden-lint-groups)
* [`forgetting_copy_types`](#forgetting-copy-types)
* [`forgetting_references`](#forgetting-references)
* [`function_casts_as_integer`](#function-casts-as-integer)
* [`function_item_references`](#function-item-references)
* [`hidden_glob_reexports`](#hidden-glob-reexports)
* [`improper_ctypes`](#improper-ctypes)
* [`improper_ctypes_definitions`](#improper-ctypes-definitions)
* [`improper_gpu_kernel_arg`](#improper-gpu-kernel-arg)
* [`incomplete_features`](#incomplete-features)
* [`inline_no_sanitize`](#inline-no-sanitize)
* [`integer_to_ptr_transmutes`](#integer-to-ptr-transmutes)
* [`internal_eq_trait_method_impls`](#internal-eq-trait-method-impls)
* [`internal_features`](#internal-features)
* [`invalid_doc_attributes`](#invalid-doc-attributes)
* [`invalid_from_utf8`](#invalid-from-utf8)
* [`invalid_nan_comparisons`](#invalid-nan-comparisons)
* [`invalid_value`](#invalid-value)
* [`irrefutable_let_patterns`](#irrefutable-let-patterns)
* [`large_assignments`](#large-assignments)
* [`late_bound_lifetime_arguments`](#late-bound-lifetime-arguments)
* [`linker_messages`](#linker-messages)
* [`malformed_diagnostic_attributes`](#malformed-diagnostic-attributes)
* [`malformed_diagnostic_filters`](#malformed-diagnostic-filters)
* [`malformed_diagnostic_format_literals`](#malformed-diagnostic-format-literals)
* [`map_unit_fn`](#map-unit-fn)
* [`method_call_on_diverging_infer_var`](#method-call-on-diverging-infer-var)
* [`mismatched_lifetime_syntaxes`](#mismatched-lifetime-syntaxes)
* [`misplaced_diagnostic_attributes`](#misplaced-diagnostic-attributes)
* [`missing_abi`](#missing-abi)
* [`missing_gpu_kernel_export_name`](#missing-gpu-kernel-export-name)
* [`mixed_script_confusables`](#mixed-script-confusables)
* [`named_arguments_used_positionally`](#named-arguments-used-positionally)
* [`non-fmt-panic`](#non-fmt-panic)
* [`non_camel_case_types`](#non-camel-case-types)
* [`non_contiguous_range_endpoints`](#non-contiguous-range-endpoints)
* [`non_fmt_panics`](#non-fmt-panics)
* [`non_local_definitions`](#non-local-definitions)
* [`non_shorthand_field_patterns`](#non-shorthand-field-patterns)
* [`non_snake_case`](#non-snake-case)
* [`non_upper_case_globals`](#non-upper-case-globals)
* [`noop_method_call`](#noop-method-call)
* [`opaque_hidden_inferred_bound`](#opaque-hidden-inferred-bound)
* [`overlapping-patterns`](#overlapping-patterns)
* [`overlapping_range_endpoints`](#overlapping-range-endpoints)
* [`path_statements`](#path-statements)
* [`private_bounds`](#private-bounds)
* [`private_interfaces`](#private-interfaces)
* [`ptr_to_integer_transmute_in_consts`](#ptr-to-integer-transmute-in-consts)
* [`recursion_depth_exceeding_limit`](#recursion-depth-exceeding-limit)
* [`redundant-semicolon`](#redundant-semicolon)
* [`redundant_semicolons`](#redundant-semicolons)
* [`refining_impl_trait_internal`](#refining-impl-trait-internal)
* [`refining_impl_trait_reachable`](#refining-impl-trait-reachable)
* [`renamed_and_removed_lints`](#renamed-and-removed-lints)
* [`repeated_reprs`](#repeated-reprs)
* [`repr_c_enums_larger_than_int`](#repr-c-enums-larger-than-int)
* [`rtsan_nonblocking_async`](#rtsan-nonblocking-async)
* [`self_constructor_from_outer_item`](#self-constructor-from-outer-item)
* [`semicolon_in_expressions_from_non_local_macros`](#semicolon-in-expressions-from-non-local-macros)
* [`special_module_name`](#special-module-name)
* [`stable_features`](#stable-features)
* [`static-mut-ref`](#static-mut-ref)
* [`static_mut_refs`](#static-mut-refs)
* [`suspicious_double_ref_op`](#suspicious-double-ref-op)
* [`suspicious_runtime_symbol_definitions`](#suspicious-runtime-symbol-definitions)
* [`tail_call_track_caller`](#tail-call-track-caller)
* [`trivial_bounds`](#trivial-bounds)
* [`type_alias_bounds`](#type-alias-bounds)
* [`tyvar_behind_raw_pointer`](#tyvar-behind-raw-pointer)
* [`uncommon_codepoints`](#uncommon-codepoints)
* [`unconditional_recursion`](#unconditional-recursion)
* [`uncovered_param_in_projection`](#uncovered-param-in-projection)
* [`unexpected_cfgs`](#unexpected-cfgs)
* [`unfulfilled_lint_expectations`](#unfulfilled-lint-expectations)
* [`ungated_async_fn_track_caller`](#ungated-async-fn-track-caller)
* [`unknown_diagnostic_attributes`](#unknown-diagnostic-attributes)
* [`unknown_lints`](#unknown-lints)
* [`unnameable_test_items`](#unnameable-test-items)
* [`unnecessary_transmutes`](#unnecessary-transmutes)
* [`unpredictable_function_pointer_comparisons`](#unpredictable-function-pointer-comparisons)
* [`unreachable_cfg_select_predicates`](#unreachable-cfg-select-predicates)
* [`unreachable_code`](#unreachable-code)
* [`unreachable_patterns`](#unreachable-patterns)
* [`unstable-name-collision`](#unstable-name-collision)
* [`unstable_name_collisions`](#unstable-name-collisions)
* [`unstable_syntax_pre_expansion`](#unstable-syntax-pre-expansion)
* [`unsupported_calling_conventions`](#unsupported-calling-conventions)
* [`unsupported_fn_ptr_calling_conventions`](#unsupported-fn-ptr-calling-conventions)
* [`unused-doc-comment`](#unused-doc-comment)
* [`unused-tuple-struct-fields`](#unused-tuple-struct-fields)
* [`unused_allocation`](#unused-allocation)
* [`unused_assignments`](#unused-assignments)
* [`unused_associated_type_bounds`](#unused-associated-type-bounds)
* [`unused_attributes`](#unused-attributes)
* [`unused_braces`](#unused-braces)
* [`unused_comparisons`](#unused-comparisons)
* [`unused_doc_comments`](#unused-doc-comments)
* [`unused_features`](#unused-features)
* [`unused_imports`](#unused-imports)
* [`unused_labels`](#unused-labels)
* [`unused_macros`](#unused-macros)
* [`unused_must_use`](#unused-must-use)
* [`unused_mut`](#unused-mut)
* [`unused_parens`](#unused-parens)
* [`unused_unsafe`](#unused-unsafe)
* [`unused_variables`](#unused-variables)
* [`unused_visibilities`](#unused-visibilities)
* [`useless_ptr_null_checks`](#useless-ptr-null-checks)
* [`uses_power_alignment`](#uses-power-alignment)
* [`warnings`](#warnings)
* [`while_true`](#while-true)

[ambiguous-derive-helpers](#ambiguous-derive-helpers)
-----------------------------------------------------

The `ambiguous_derive_helpers` lint detects cases where a derive macro’s helper attribute
is the same name as that of a built-in attribute.

### [Example](#example)

```
#![crate_type = "proc-macro"]
#![deny(ambiguous_derive_helpers)]

use proc_macro::TokenStream;

#[proc_macro_derive(Trait, attributes(ignore))]
pub fn example(input: TokenStream) -> TokenStream {
    TokenStream::new()
}
```

Produces:

```
warning: there exists a built-in attribute with the same name
  --> file.rs:5:39
   |
 5 | #[proc_macro_derive(Trait, attributes(ignore))]
   |                                       ^^^^^^
   |
   = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
   = note: for more information, see issue #151152 <https://github.com/rust-lang/rust/issues/151152>
   = note: `#[deny(ambiguous_derive_helpers)]` (part of `#[deny(future_incompatible)]`) on by default
```

### [Explanation](#explanation)

Attempting to use this helper attribute will throw an error:

```
#[derive(Trait)]
struct Example {
    #[ignore]
    fields: ()
}
```

Produces:

```
error[E0659]: `ignore` is ambiguous
 --> src/lib.rs:5:7
  |
5 |     #[ignore]
  |       ^^^^^^ ambiguous name
  |
  = note: ambiguous because of a name conflict with a builtin attribute
  = note: `ignore` could refer to a built-in attribute
note: `ignore` could also refer to the derive helper attribute defined here
 --> src/lib.rs:3:10
  |
3 | #[derive(Trait)]
  |          ^^^^^
```

[ambiguous-glob-imported-traits](#ambiguous-glob-imported-traits)
-----------------------------------------------------------------

The `ambiguous_glob_imported_traits` lint reports uses of traits that are
imported ambiguously via glob imports. Previously, this was not enforced
due to a bug in rustc.

### [Example](#example-1)

```
#![deny(ambiguous_glob_imported_traits)]
mod m1 {
   pub trait Foo {
       fn method1(&self) {}
   }
   impl Foo for u8 {}
}
mod m2 {
    pub trait Foo {
        fn method2(&self) {}
    }
    impl Foo for u8 {}
}

mod m3{
    pub struct Foo;
}

fn trait_and_trait() {
    use m1::*;
    use m2::*;
    0u8.method1();
    0u8.method2();
}

fn trait_and_non_trait(){
    use m1::*;
    use m3::*;
    0u8.method1();
}
```

This will produce:

```
error: use of ambiguously glob imported trait `Foo`
  --> lint_example.rs:23:9
   |
21 |     use m1::*;
   |         -- `Foo` imported ambiguously here
22 |     use m2::*;
23 |     0u8.method1();
   |         ^^^^^^^
   |
   = help: import `Foo` explicitly
   = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
   = note: for more information, see issue #152822 <https://github.com/rust-lang/rust/issues/152822>
note: the lint level is defined here
  --> lint_example.rs:1:9
   |
 1 | #![deny(ambiguous_glob_imported_traits)]
   |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


error: use of ambiguously glob imported trait `Foo`
  --> lint_example.rs:30:9
   |
28 |     use m1::*;
   |         -- `Foo` imported ambiguously here
29 |     use m3::*;
30 |     0u8.method1();
   |         ^^^^^^^
   |
   = help: import `Foo` explicitly
   = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
   = note: for more information, see issue #152822 <https://github.com/rust-lang/rust/issues/152822>
```

### [Explanation](#explanation-1)

Glob imports can bring multiple items with the same name into scope, creating an ambiguity
that name resolution has to resolve somehow. This lint reports two different situations
where that happens:

When two or more traits with the same name are glob imported (as in `trait_and_trait`),
one of them becomes the “primary” trait, while the others are shadowed. Methods from
the primary trait (e.g. `method1`) still resolve, but methods from the shadowed trait
(e.g. `method2`) become inaccessible. Ideally none of the ambiguous traits would be
usable at all, but this is allowed for backwards compatibility (for now).

When a trait and a non-trait item with the same name are both glob imported (as in
`trait_and_non_trait`), the trait is currently recovered from the ambiguity and treated
as in scope, specifically so that this lint can still be reported; method resolution is
therefore not affected today. This is only possible because the ambiguity is a lint and
not a hard error. Once it becomes one, the trait will no longer be placed into scope.

This is a [future-incompatible](../index.html#future-incompatible-lints) lint to transition this to a
hard error in the future.

[ambiguous-glob-reexports](#ambiguous-glob-reexports)
-----------------------------------------------------

The `ambiguous_glob_reexports` lint detects cases where names re-exported via globs
collide. Downstream users trying to use the same name re-exported from multiple globs
will receive a warning pointing out redefinition of the same name.

### [Example](#example-2)

```
#![deny(ambiguous_glob_reexports)]
pub mod foo {
    pub type X = u8;
}

pub mod bar {
    pub type Y = u8;
    pub type X = u8;
}

pub use foo::*;
pub use bar::*;


pub fn main() {}
```

This will produce:

```
error: ambiguous glob re-exports
  --> lint_example.rs:11:9
   |
11 | pub use foo::*;
   |         ^^^^^^ the name `X` in the type namespace is first re-exported here
12 | pub use bar::*;
   |         ------ but the name `X` in the type namespace is also re-exported here
   |
note: the lint level is defined here
  --> lint_example.rs:1:9
   |
 1 | #![deny(ambiguous_glob_reexports)]
   |         ^^^^^^^^^^^^^^^^^^^^^^^^
```

### [Explanation](#explanation-2)

This was previously accepted but it could silently break a crate’s downstream users code.
For example, if `foo::*` and `bar::*` were re-exported before `bar::X` was added to the
re-exports, down stream users could use `this_crate::X` without problems. However, adding
`bar::X` would cause compilation errors in downstream crates because `X` is defined
multiple times in the same namespace of `this_crate`.

[ambiguous-import-visibilities](#ambiguous-import-visibilities)
---------------------------------------------------------------

The `ambiguous_import_visibilities` lint detects imports that should report ambiguity
errors, but previously didn’t do that due to rustc bugs.

### [Example](#example-3)

```
#![deny(unknown_lints)]
#![deny(ambiguous_import_visibilities)]
mod reexport {
    mod m {
        pub struct S {}
    }

    macro_rules! mac {
        () => { use m::S; }
    }

    pub use m::*;
    mac!();

    pub use S as Z; // ambiguous visibility
}

fn main() {
    reexport::Z {};
}
```

This will produce:

```
error: ambiguous import visibility: pub or pub(in crate::reexport)
  --> lint_example.rs:15:13
   |
 8 |     macro_rules! mac {
...
15 |     pub use S as Z; // ambiguous visibility
   |             ^
   |
   = note: ambiguous because of a conflict between a macro-expanded name and a less macro-expanded name from outer scope during import or macro resolution
note: `S` could refer to the struct imported here
  --> lint_example.rs:9:21
   |
 9 |         () => { use m::S; }
   |                     ^^^^
...
13 |     mac!();
   |     ------ in this macro invocation
   = help: use `self::S` to refer to this struct unambiguously
note: `S` could also refer to the struct imported here
  --> lint_example.rs:12:13
   |
12 |     pub use m::*;
   |             ^^^^
   = help: use `self::S` to refer to this struct unambiguously
   = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
   = note: for more information, see issue #149145 <https://github.com/rust-lang/rust/issues/149145>
note: the lint level is defined here
  --> lint_example.rs:2:9
   |
 2 | #![deny(ambiguous_import_visibilities)]
   |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

### [Explanation](#explanation-3)

Previous versions of Rust compile it successfully because it
fetched the glob import’s visibility for `pub use S as Z` import, and ignored the private
`use m::S` import that appeared later.

This is a [future-incompatible](../index.html#future-incompatible-lints) lint to transition this to a
hard error in the future.

[ambiguous-panic-imports](#ambiguous-panic-imports)
---------------------------------------------------

The `ambiguous_panic_imports` lint detects ambiguous core and std panic imports, but
previously didn’t do that due to `#[macro_use]` prelude macro import.

### [Example](#example-4)

```
#![deny(ambiguous_panic_imports)]
#![no_std]

extern crate std;
use std::prelude::v1::*;

fn xx() {
    panic!(); // resolves to core::panic
}
```

This will produce:

```
error: `panic` is ambiguous
  --> lint_example.rs:9:5
   |
 9 |     panic!(); // resolves to core::panic
   |     ^^^^^ ambiguous name
   |
   = note: ambiguous because of a conflict between a name from a glob import and an outer scope during import or macro resolution
note: `panic` could refer to the macro imported here
  --> lint_example.rs:6:5
   |
 6 | use std::prelude::v1::*;
   |     ^^^^^^^^^^^^^^^^^^^
   = help: consider adding an explicit import of `panic` to disambiguate
note: `panic` could also refer to the macro defined here
  --> /checkout/library/core/src/prelude/mod.rs:59:13
   |
59 |     pub use super::v1::*;
   |             ^^^^^^^^^
   = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
   = note: for more information, see issue #147319 <https://github.com/rust-lang/rust/issues/147319>
note: the lint level is defined here
  --> lint_example.rs:1:9
   |
 1 | #![deny(ambiguous_panic_imports)]
   |         ^^^^^^^^^^^^^^^^^^^^^^^
```

### [Explanation](#explanation-4)

Future versions of Rust will no longer accept the ambiguous resolution.

This is a [future-incompatible](../index.html#future-incompatible-lints) lint to transition this to a hard error in the future.

[ambiguous-wide-pointer-comparisons](#ambiguous-wide-pointer-comparisons)
-------------------------------------------------------------------------

The `ambiguous_wide_pointer_comparisons` lint checks comparison
of `*const/*mut ?Sized` as the operands.

### [Example](#example-5)

```
struct A;
struct B;

trait T {}
impl T for A {}
impl T for B {}

let ab = (A, B);
let a = &ab.0 as *const dyn T;
let b = &ab.1 as *const dyn T;

let _ = a == b;
```

This will produce:

```
warning: ambiguous wide pointer comparison, the comparison includes metadata which may not be expected
  --> lint_example.rs:13:9
   |
13 | let _ = a == b;
   |         ^^^^^^
   |
   = note: `#[warn(ambiguous_wide_pointer_comparisons)]` on by default
help: use `std::ptr::addr_eq` or untyped pointers to only compare their addresses
   |
13 - let _ = a == b;
13 + let _ = std::ptr::addr_eq(a, b);
   |
```

### [Explanation](#explanation-5)

The comparison includes metadata which may not be expected.

[anonymous-parameters](#anonymous-parameters)
---------------------------------------------

The `anonymous_parameters` lint detects anonymous parameters in trait
definitions.

### [Example](#example-6)

```
#![deny(anonymous_parameters)]
// edition 2015
pub trait Foo {
    fn foo(usize);
}
fn main() {}
```

This will produce:

```
error: anonymous parameters are deprecated and will be removed in the next edition
 --> lint_example.rs:4:12
  |
4 |     fn foo(usize);
  |            ^^^^^ help: try naming the parameter or explicitly ignoring it: `_: usize`
  |
  = warning: this is accepted in the current edition (Rust 2015) but is a hard error in Rust 2018!
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2018/trait-fn-parameters.html>
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(anonymous_parameters)]
  |         ^^^^^^^^^^^^^^^^^^^^
```

### [Explanation](#explanation-6)

This syntax is mostly a historical accident, and can be worked around
quite easily by adding an `_` pattern or a descriptive identifier:

```
trait Foo {
    fn foo(_: usize);
}
```

This syntax is now a hard error in the 2018 edition. In the 2015
edition, this lint is “warn” by default. This lint
enables the [`cargo fix`](https://doc.rust-lang.org/cargo/commands/cargo-fix.html) tool with the `--edition` flag to
automatically transition old code from the 2015 edition to 2018. The
tool will run this lint and automatically apply the
suggested fix from the compiler (which is to add `_` to each
parameter). This provides a completely automated way to update old
code for a new edition. See [issue #41686](https://github.com/rust-lang/rust/issues/41686) for more details.

[array-into-iter](#array-into-iter)
-----------------------------------

The `array_into_iter` lint detects calling `into_iter` on arrays.

### [Example](#example-7)

```
#![allow(unused)]
[1, 2, 3].into_iter().for_each(|n| { *n; });
```

This will produce:

```
warning: this method call resolves to `<&[T; N] as IntoIterator>::into_iter` (due to backwards compatibility), but will resolve to `<[T; N] as IntoIterator>::into_iter` in Rust 2021
 --> lint_example.rs:3:11
  |
3 | [1, 2, 3].into_iter().for_each(|n| { *n; });
  |           ^^^^^^^^^
  |
  = warning: this changes meaning in Rust 2021
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2021/IntoIterator-for-arrays.html>
  = note: `#[warn(array_into_iter)]` (part of `#[warn(rust_2021_compatibility)]`) on by default
help: use `.iter()` instead of `.into_iter()` to avoid ambiguity
  |
3 - [1, 2, 3].into_iter().for_each(|n| { *n; });
3 + [1, 2, 3].iter().for_each(|n| { *n; });
  |
help: or use `IntoIterator::into_iter(..)` instead of `.into_iter()` to explicitly iterate by value
  |
3 - [1, 2, 3].into_iter().for_each(|n| { *n; });
3 + IntoIterator::into_iter([1, 2, 3]).for_each(|n| { *n; });
  |
```

### [Explanation](#explanation-7)

Since Rust 1.53, arrays implement `IntoIterator`. However, to avoid
breakage, `array.into_iter()` in Rust 2015 and 2018 code will still
behave as `(&array).into_iter()`, returning an iterator over
references, just like in Rust 1.52 and earlier.
This only applies to the method call syntax `array.into_iter()`, not to
any other syntax such as `for _ in array` or `IntoIterator::into_iter(array)`.

[asm-sub-register](#asm-sub-register)
-------------------------------------

The `asm_sub_register` lint detects using only a subset of a register
for inline asm inputs.

### [Example](#example-8)

```
#[cfg(target_arch="x86_64")]
use std::arch::asm;

fn main() {
    #[cfg(target_arch="x86_64")]
    unsafe {
        asm!("mov {0}, {0}", in(reg) 0i16);
    }
}
```

This will produce:

```
warning: formatting may not be suitable for sub-register argument
 --> src/main.rs:7:19
  |
7 |         asm!("mov {0}, {0}", in(reg) 0i16);
  |                   ^^^  ^^^           ---- for this argument
  |
  = note: `#[warn(asm_sub_register)]` on by default
  = help: use the `x` modifier to have the register formatted as `ax`
  = help: or use the `r` modifier to keep the default formatting of `rax`
```

### [Explanation](#explanation-8)

Registers on some architectures can use different names to refer to a
subset of the register. By default, the compiler will use the name for
the full register size. To explicitly use a subset of the register,
you can override the default by using a modifier on the template
string operand to specify when subregister to use. This lint is issued
if you pass in a value with a smaller data type than the default
register size, to alert you of possibly using the incorrect width. To
fix this, add the suggested modifier to the template, or cast the
value to the correct size.

See [register template modifiers](https://doc.rust-lang.org/nightly/reference/inline-assembly.html#template-modifiers) in the reference for more details.

[async-fn-in-trait](#async-fn-in-trait)
---------------------------------------

The `async_fn_in_trait` lint detects use of `async fn` in the
definition of a publicly-reachable trait.

### [Example](#example-9)

```
pub trait Trait {
    async fn method(&self);
}
fn main() {}
```

This will produce:

```
warning: use of `async fn` in public traits is discouraged as auto trait bounds cannot be specified
 --> lint_example.rs:2:5
  |
2 |     async fn method(&self);
  |     ^^^^^
  |
  = note: you can suppress this lint if you plan to use the trait only in your own code, or do not care about auto traits like `Send` on the `Future`
  = note: `#[warn(async_fn_in_trait)]` on by default
help: you can alternatively desugar to a normal `fn` that returns `impl Future` and add any desired bounds such as `Send`, but these cannot be relaxed without a breaking API change
  |
2 -     async fn method(&self);
2 +     fn method(&self) -> impl std::future::Future<Output = ()> + Send;
  |
```

### [Explanation](#explanation-9)

When `async fn` is used in a trait definition, the trait does not
promise that the opaque [`Future`](https://doc.rust-lang.org/core/future/trait.Future.html) returned by the associated function
or method will implement any [auto traits](https://doc.rust-lang.org/reference/special-types-and-traits.html#auto-traits) such as [`Send`](https://doc.rust-lang.org/core/marker/trait.Send.html). This may
be surprising and may make the associated functions or methods on the
trait less useful than intended. On traits exposed publicly from a
crate, this may affect downstream crates whose authors cannot alter
the trait definition.

For example, this code is invalid:

```
pub trait Trait {
    async fn method(&self) {}
}

fn test<T: Trait>(x: T) {
    fn spawn<T: Send>(_: T) {}
    spawn(x.method()); // Not OK.
}
```

This lint exists to warn authors of publicly-reachable traits that
they may want to consider desugaring the `async fn` to a normal `fn`
that returns an opaque `impl Future<..> + Send` type.

For example, instead of:

```
pub trait Trait {
    async fn method(&self) {}
}
```

The author of the trait may want to write:

```
use core::future::Future;
pub trait Trait {
    fn method(&self) -> impl Future<Output = ()> + Send { async {} }
}
```

This still allows the use of `async fn` within impls of the trait.
However, it also means that the trait will never be compatible with
impls where the returned [`Future`](https://doc.rust-lang.org/core/future/trait.Future.html) of the method does not implement
`Send`.

Conversely, if the trait is used only locally, if it is never used in
generic functions, or if it is only used in single-threaded contexts
that do not care whether the returned [`Future`](https://doc.rust-lang.org/core/future/trait.Future.html) implements [`Send`](https://doc.rust-lang.org/core/marker/trait.Send.html),
then the lint may be suppressed.

[bad-asm-style](#bad-asm-style)
-------------------------------

The `bad_asm_style` lint detects the use of the `.intel_syntax` and
`.att_syntax` directives.

### [Example](#example-10)

```
#[cfg(target_arch="x86_64")]
use std::arch::asm;

fn main() {
    #[cfg(target_arch="x86_64")]
    unsafe {
        asm!(
            ".att_syntax",
            "movq %{0}, %{0}", in(reg) 0usize
        );
    }
}
```

This will produce:

```
warning: avoid using `.att_syntax`, prefer using `options(att_syntax)` instead
 --> src/main.rs:8:14
  |
8 |             ".att_syntax",
  |              ^^^^^^^^^^^
  |
  = note: `#[warn(bad_asm_style)]` on by default
```

### [Explanation](#explanation-10)

On x86, `asm!` uses the intel assembly syntax by default. While this
can be switched using assembler directives like `.att_syntax`, using the
`att_syntax` option is recommended instead because it will also properly
prefix register placeholders with `%` as required by AT&T syntax.

[bare-trait-object](#bare-trait-object)
---------------------------------------

The lint `bare-trait-object` has been renamed to [`bare-trait-objects`](#bare-trait-objects).

[bare-trait-objects](#bare-trait-objects)
-----------------------------------------

The `bare_trait_objects` lint suggests using `dyn Trait` for trait
objects.

### [Example](#example-11)

```
trait Trait { }

fn takes_trait_object(_: Box<Trait>) {
}
```

This will produce:

```
warning: trait objects without an explicit `dyn` are deprecated
 --> lint_example.rs:4:30
  |
4 | fn takes_trait_object(_: Box<Trait>) {
  |                              ^^^^^
  |
  = warning: this is accepted in the current edition (Rust 2018) but is a hard error in Rust 2021!
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2021/warnings-promoted-to-error.html>
  = note: `#[warn(bare_trait_objects)]` (part of `#[warn(rust_2021_compatibility)]`) on by default
help: if this is a dyn-compatible trait, use `dyn`
  |
4 | fn takes_trait_object(_: Box<dyn Trait>) {
  |                              +++
```

### [Explanation](#explanation-11)

Without the `dyn` indicator, it can be ambiguous or confusing when
reading code as to whether or not you are looking at a trait object.
The `dyn` keyword makes it explicit, and adds a symmetry to contrast
with [`impl Trait`](https://doc.rust-lang.org/book/ch10-02-traits.html#traits-as-parameters).

[boxed-slice-into-iter](#boxed-slice-into-iter)
-----------------------------------------------

The `boxed_slice_into_iter` lint detects calling `into_iter` on boxed slices.

### [Example](#example-12)

```
#![allow(unused)]
vec![1, 2, 3].into_boxed_slice().into_iter().for_each(|n| { *n; });
```

This will produce:

```
warning: this method call resolves to `<&Box<[T]> as IntoIterator>::into_iter` (due to backwards compatibility), but will resolve to `<Box<[T]> as IntoIterator>::into_iter` in Rust 2024
 --> lint_example.rs:3:34
  |
3 | vec![1, 2, 3].into_boxed_slice().into_iter().for_each(|n| { *n; });
  |                                  ^^^^^^^^^
  |
  = warning: this changes meaning in Rust 2024
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/intoiterator-box-slice.html>
  = note: `#[warn(boxed_slice_into_iter)]` (part of `#[warn(rust_2024_compatibility)]`) on by default
help: use `.iter()` instead of `.into_iter()` to avoid ambiguity
  |
3 - vec![1, 2, 3].into_boxed_slice().into_iter().for_each(|n| { *n; });
3 + vec![1, 2, 3].into_boxed_slice().iter().for_each(|n| { *n; });
  |
help: or use `IntoIterator::into_iter(..)` instead of `.into_iter()` to explicitly iterate by value
  |
3 - vec![1, 2, 3].into_boxed_slice().into_iter().for_each(|n| { *n; });
3 + IntoIterator::into_iter(vec![1, 2, 3].into_boxed_slice()).for_each(|n| { *n; });
  |
```

### [Explanation](#explanation-12)

Since Rust 1.80.0, boxed slices implement `IntoIterator`. However, to avoid
breakage, `boxed_slice.into_iter()` in Rust 2015, 2018, and 2021 code will still
behave as `(&boxed_slice).into_iter()`, returning an iterator over
references, just like in Rust 1.79.0 and earlier.
This only applies to the method call syntax `boxed_slice.into_iter()`, not to
any other syntax such as `for _ in boxed_slice` or `IntoIterator::into_iter(boxed_slice)`.

[break-with-label-and-loop](#break-with-label-and-loop)
-------------------------------------------------------

The `break_with_label_and_loop` lint detects labeled `break` expressions with
an unlabeled loop as their value expression.

### [Example](#example-13)

```
'label: loop {
    break 'label loop { break 42; };
};
```

This will produce:

```
warning: this labeled break expression is easy to confuse with an unlabeled break with a labeled value expression
 --> lint_example.rs:3:5
  |
3 |     break 'label loop { break 42; };
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: `#[warn(break_with_label_and_loop)]` on by default
help: wrap this expression in parentheses
  |
3 |     break 'label (loop { break 42; });
  |                  +                  +
```

### [Explanation](#explanation-13)

In Rust, loops can have a label, and `break` expressions can refer to that label to
break out of specific loops (and not necessarily the innermost one). `break` expressions
can also carry a value expression, which can be another loop. A labeled `break` with an
unlabeled loop as its value expression is easy to confuse with an unlabeled break with
a labeled loop and is thus discouraged (but allowed for compatibility); use parentheses
around the loop expression to silence this warning. Unlabeled `break` expressions with
labeled loops yield a hard error, which can also be silenced by wrapping the expression
in parentheses.

[c-void-returns](#c-void-returns)
---------------------------------

The `c_void_returns` lint detects the use of [`core::ffi::c_void`](https://doc.rust-lang.org/core/ffi/enum.c_void.html) as a return type.

### [Example](#example-14)

```
use std::ffi::c_void;

unsafe extern "C" {
    fn foo() -> c_void;
}
```

This will produce:

```
warning: declarations returning `c_void` are not compatible with C functions returning `void`
 --> lint_example.rs:5:17
  |
5 |     fn foo() -> c_void;
  |             ----^^^^^^
  |             |
  |             help: remove the return type to implicitly return `()`
  |
  = help: returning `()` in Rust is equivalent to returning `void` in C
  = note: `c_void` is only used through raw pointers for compatibility with `void` pointers
  = note: `#[warn(c_void_returns)]` on by default
```

### [Explanation](#explanation-14)

`c_void` is designed for use through a [`pointer`](https://doc.rust-lang.org/core/primitive.pointer.html), equivalent to C’s `void*` type. It is a
mistake to use it directly as a return type, and calling `extern` functions declared as such
may result in undefined behavior. C functions that return `void` must be declared to return
[`()`](https://doc.rust-lang.org/core/primitive.unit.html) in Rust (omitting the return type implicitly returns `()`).

[clashing-extern-declarations](#clashing-extern-declarations)
-------------------------------------------------------------

The `clashing_extern_declarations` lint detects when an `extern fn`
has been declared with the same name but different types.

### [Example](#example-15)

```
mod m {
    unsafe extern "C" {
        fn foo();
    }
}

unsafe extern "C" {
    fn foo(_: u32);
}
```

This will produce:

```
warning: `foo` redeclared with a different signature
 --> lint_example.rs:9:5
  |
4 |         fn foo();
  |         --------- `foo` previously declared here
...
9 |     fn foo(_: u32);
  |     ^^^^^^^^^^^^^^^ this signature doesn't match the previous declaration
  |
  = note: expected `unsafe extern "C" fn()`
             found `unsafe extern "C" fn(u32)`
  = note: `#[warn(clashing_extern_declarations)]` on by default
```

### [Explanation](#explanation-15)

Because two symbols of the same name cannot be resolved to two
different functions at link time, and one function cannot possibly
have two types, a clashing extern declaration is almost certainly a
mistake. Check to make sure that the `extern` definitions are correct
and equivalent, and possibly consider unifying them in one location.

This lint does not run between crates because a project may have
dependencies which both rely on the same extern function, but declare
it in a different (but valid) way. For example, they may both declare
an opaque type for one or more of the arguments (which would end up
distinct types), or use types that are valid conversions in the
language the `extern fn` is defined in. In these cases, the compiler
can’t say that the clashing declaration is incorrect.

[coherence-leak-check](#coherence-leak-check)
---------------------------------------------

The `coherence_leak_check` lint detects conflicting implementations of
a trait that are only distinguished by the old leak-check code.

### [Example](#example-16)

```
trait SomeTrait { }
impl SomeTrait for for<'a> fn(&'a u8) { }
impl<'a> SomeTrait for fn(&'a u8) { }
```

This will produce:

```
warning: conflicting implementations of trait `SomeTrait` for type `for<'a> fn(&'a u8)`
 --> lint_example.rs:4:1
  |
3 | impl SomeTrait for for<'a> fn(&'a u8) { }
  | ------------------------------------- first implementation here
4 | impl<'a> SomeTrait for fn(&'a u8) { }
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ conflicting implementation for `for<'a> fn(&'a u8)`
  |
  = note: this behavior recently changed as a result of a bug fix; see rust-lang/rust#56105 for details
  = warning: the behavior may change in a future release
  = note: for more information, see issue #56105 <https://github.com/rust-lang/rust/issues/56105>
  = note: `#[warn(coherence_leak_check)]` (part of `#[warn(future_incompatible)]`) on by default
```

### [Explanation](#explanation-16)

In the past, the compiler would accept trait implementations for
identical functions that differed only in where the lifetime binder
appeared. Due to a change in the borrow checker implementation to fix
several bugs, this is no longer allowed. However, since this affects
existing code, this is a [future-incompatible](../index.html#future-incompatible-lints) lint to transition this
to a hard error in the future.

Code relying on this pattern should introduce “[newtypes](https://doc.rust-lang.org/book/ch19-04-advanced-types.html#using-the-newtype-pattern-for-type-safety-and-abstraction)”,
like `struct Foo(for<'a> fn(&'a u8))`.

See [issue #56105](https://github.com/rust-lang/rust/issues/56105) for more details.

[confusable-idents](#confusable-idents)
---------------------------------------

The `confusable_idents` lint detects visually confusable pairs between
identifiers.

### [Example](#example-17)

```
// Latin Capital Letter E With Caron
pub const Ě: i32 = 1;
// Latin Capital Letter E With Breve
pub const Ĕ: i32 = 2;
```

This will produce:

```
warning: found both `Ě` and `Ĕ` as identifiers, which look alike
 --> lint_example.rs:5:11
  |
3 | pub const Ě: i32 = 1;
  |           - other identifier used here
4 | // Latin Capital Letter E With Breve
5 | pub const Ĕ: i32 = 2;
  |           ^ this identifier can be confused with `Ě`
  |
  = note: `#[warn(confusable_idents)]` on by default
```

### [Explanation](#explanation-17)

This lint warns when different identifiers may appear visually similar,
which can cause confusion.

The confusable detection algorithm is based on [Unicode® Technical
Standard #39 Unicode Security Mechanisms Section 4 Confusable
Detection](https://www.unicode.org/reports/tr39/#Confusable_Detection). For every distinct identifier X execute
the function `skeleton(X)`. If there exist two distinct identifiers X
and Y in the same crate where `skeleton(X) = skeleton(Y)` report it.
The compiler uses the same mechanism to check if an identifier is too
similar to a keyword.

Note that the set of confusable characters may change over time.
Beware that if you “forbid” this lint that existing code may fail in
the future.

[const-evaluatable-unchecked](#const-evaluatable-unchecked)
-----------------------------------------------------------

The `const_evaluatable_unchecked` lint detects a generic constant used
in a type.

### [Example](#example-18)

```
const fn foo<T>() -> usize {
    if size_of::<*mut T>() < 8 { // size of *mut T does not depend on T
        4
    } else {
        8
    }
}

fn test<T>() {
    let _ = [0; foo::<T>()];
}
```

This will produce:

```
warning: cannot use constants which depend on generic parameters in types
  --> lint_example.rs:11:17
   |
11 |     let _ = [0; foo::<T>()];
   |                 ^^^^^^^^^^
   |
   = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
   = note: for more information, see issue #76200 <https://github.com/rust-lang/rust/issues/76200>
   = note: `#[warn(const_evaluatable_unchecked)]` (part of `#[warn(future_incompatible)]`) on by default
```

### [Explanation](#explanation-18)

In the 1.43 release, some uses of generic parameters in array repeat
expressions were accidentally allowed. This is a [future-incompatible](../index.html#future-incompatible-lints)
lint to transition this to a hard error in the future. See [issue
#76200](https://github.com/rust-lang/rust/issues/76200) for a more detailed description and possible fixes.

[const-item-interior-mutations](#const-item-interior-mutations)
---------------------------------------------------------------

The `const_item_interior_mutations` lint checks for calls which
mutates an interior mutable const-item.

### [Example](#example-19)

```
use std::sync::Once;

const INIT: Once = Once::new(); // using `INIT` will always create a temporary and
                                // never modify it-self on use, should be a `static`
                                // instead for shared use

fn init() {
    INIT.call_once(|| {
        println!("Once::call_once first call");
    });
    INIT.call_once(|| {                          // this second will also print
        println!("Once::call_once second call"); // as each call to `INIT` creates
    });                                          // new temporary
}
```

This will produce:

```
warning: mutation of an interior mutable `const` item with call to `call_once`
  --> lint_example.rs:9:5
   |
 9 |       INIT.call_once(|| {
   |       ^---
   |       |
   |  _____`INIT` is a interior mutable `const` item of type `std::sync::Once`
   | |
10 | |         println!("Once::call_once first call");
11 | |     });
   | |______^
   |
   = note: each usage of a `const` item creates a new temporary
   = note: only the temporaries and never the original `const INIT` will be modified
   = help: for more details on interior mutability see <https://doc.rust-lang.org/reference/interior-mutability.html>
   = note: `#[warn(const_item_interior_mutations)]` on by default
help: for a shared instance of `INIT`, consider making it a `static` item instead
   |
 4 - const INIT: Once = Once::new(); // using `INIT` will always create a temporary and
 4 + static INIT: Once = Once::new(); // using `INIT` will always create a temporary and
   |


warning: mutation of an interior mutable `const` item with call to `call_once`
  --> lint_example.rs:12:5
   |
12 |       INIT.call_once(|| {                          // this second will also print
   |       ^---
   |       |
   |  _____`INIT` is a interior mutable `const` item of type `std::sync::Once`
   | |
13 | |         println!("Once::call_once second call"); // as each call to `INIT` creates
14 | |     });                                          // new temporary
   | |______^
   |
   = note: each usage of a `const` item creates a new temporary
   = note: only the temporaries and never the original `const INIT` will be modified
   = help: for more details on interior mutability see <https://doc.rust-lang.org/reference/interior-mutability.html>
help: for a shared instance of `INIT`, consider making it a `static` item instead
   |
 4 - const INIT: Once = Once::new(); // using `INIT` will always create a temporary and
 4 + static INIT: Once = Once::new(); // using `INIT` will always create a temporary and
   |
```

### [Explanation](#explanation-19)

Calling a method which mutates an interior mutable type has no effect as const-item
are essentially inlined wherever they are used, meaning that they are copied
directly into the relevant context when used rendering modification through
interior mutability ineffective across usage of that const-item.

The current implementation of this lint only warns on significant `std` and
`core` interior mutable types, like `Once`, `AtomicI32`, … this is done out
of prudence to avoid false-positive and may be extended in the future.

[const-item-mutation](#const-item-mutation)
-------------------------------------------

The `const_item_mutation` lint detects attempts to mutate a `const`
item.

### [Example](#example-20)

```
const FOO: [i32; 1] = [0];

fn main() {
    FOO[0] = 1;
    // This will print "[0]".
    println!("{:?}", FOO);
}
```

This will produce:

```
warning: attempting to modify a `const` item
 --> lint_example.rs:4:5
  |
4 |     FOO[0] = 1;
  |     ^^^^^^^^^^
  |
  = note: each usage of a `const` item creates a new temporary; the original `const` item will not be modified
note: `const` item defined here
 --> lint_example.rs:1:1
  |
1 | const FOO: [i32; 1] = [0];
  | ^^^^^^^^^^^^^^^^^^^
  = note: `#[warn(const_item_mutation)]` on by default
```

### [Explanation](#explanation-20)

Trying to directly mutate a `const` item is almost always a mistake.
What is happening in the example above is that a temporary copy of the
`const` is mutated, but the original `const` is not. Each time you
refer to the `const` by name (such as `FOO` in the example above), a
separate copy of the value is inlined at that location.

This lint checks for writing directly to a field (`FOO.field = some_value`) or array entry (`FOO[0] = val`), or taking a mutable
reference to the const item (`&mut FOO`), including through an
autoderef (`FOO.some_mut_self_method()`).

There are various alternatives depending on what you are trying to
accomplish:

* First, always reconsider using mutable globals, as they can be
  difficult to use correctly, and can make the code more difficult to
  use or understand.
* If you are trying to perform a one-time initialization of a global:
  + If the value can be computed at compile-time, consider using
    const-compatible values (see [Constant Evaluation](https://doc.rust-lang.org/reference/const_eval.html)).
  + For more complex single-initialization cases, consider using
    [`std::sync::LazyLock`](https://doc.rust-lang.org/stable/std/sync/struct.LazyLock.html).
* If you truly need a mutable global, consider using a [`static`](https://doc.rust-lang.org/reference/items/static-items.html),
  which has a variety of options:
  + Simple data types can be directly defined and mutated with an
    [`atomic`](https://doc.rust-lang.org/std/sync/atomic/index.html) type.
  + More complex types can be placed in a synchronization primitive
    like a [`Mutex`](https://doc.rust-lang.org/std/sync/struct.Mutex.html), which can be initialized with one of the options
    listed above.
  + A [mutable `static`](https://doc.rust-lang.org/reference/items/static-items.html#mutable-statics) is a low-level primitive, requiring unsafe.
    Typically This should be avoided in preference of something
    higher-level like one of the above.

[dangling-pointers-from-locals](#dangling-pointers-from-locals)
---------------------------------------------------------------

The `dangling_pointers_from_locals` lint detects getting a pointer to data
of a local that will be dropped at the end of the function.

### [Example](#example-21)

```
fn f() -> *const u8 {
    let x = 0;
    &x // returns a dangling ptr to `x`
}
```

This will produce:

```
warning: function returns a dangling pointer to dropped local variable `x`
 --> lint_example.rs:4:5
  |
2 | fn f() -> *const u8 {
  |           --------- return type is `*const u8`
3 |     let x = 0;
  |         - local variable `x` is dropped at the end of the function
4 |     &x // returns a dangling ptr to `x`
  |     ^^
  |
  = note: a dangling pointer is safe, but dereferencing one is undefined behavior
  = note: for more information, see <https://doc.rust-lang.org/reference/destructors.html>
  = note: `#[warn(dangling_pointers_from_locals)]` on by default
```

### [Explanation](#explanation-21)

Returning a pointer from a local value will not prolong its lifetime,
which means that the value can be dropped and the allocation freed
while the pointer still exists, making the pointer dangling.
This is not an error (as far as the type system is concerned)
but probably is not what the user intended either.

If you need stronger guarantees, consider using references instead,
as they are statically verified by the borrow-checker to never dangle.

[dangling-pointers-from-temporaries](#dangling-pointers-from-temporaries)
-------------------------------------------------------------------------

The `dangling_pointers_from_temporaries` lint detects getting a pointer to data
of a temporary that will immediately get dropped.

### [Example](#example-22)

```
#![allow(unused)]
unsafe fn use_data(ptr: *const u8) { }
fn gather_and_use(bytes: impl Iterator<Item = u8>) {
    let x: *const u8 = bytes.collect::<Vec<u8>>().as_ptr();
    unsafe { use_data(x) }
}
```

This will produce:

```
warning: this creates a dangling pointer because temporary `Vec<u8>` is dropped at end of statement
 --> lint_example.rs:5:51
  |
5 |     let x: *const u8 = bytes.collect::<Vec<u8>>().as_ptr();
  |                        -------------------------- ^^^^^^ pointer created here
  |                        |
  |                        this `Vec<u8>` is dropped at end of statement
  |
  = help: bind the `Vec<u8>` to a variable such that it outlives the pointer returned by `as_ptr`
  = note: a dangling pointer is safe, but dereferencing one is undefined behavior
  = note: returning a pointer to a local variable will always result in a dangling pointer
  = note: for more information, see <https://doc.rust-lang.org/reference/destructors.html>
  = note: `#[warn(dangling_pointers_from_temporaries)]` on by default
```

### [Explanation](#explanation-22)

Getting a pointer from a temporary value will not prolong its lifetime,
which means that the value can be dropped and the allocation freed
while the pointer still exists, making the pointer dangling.
This is not an error (as far as the type system is concerned)
but probably is not what the user intended either.

If you need stronger guarantees, consider using references instead,
as they are statically verified by the borrow-checker to never dangle.

[dead-code](#dead-code)
-----------------------

The `dead_code` lint detects unused, unexported items.

### [Example](#example-23)

```
fn foo() {}
```

This will produce:

```
warning: function `foo` is never used
 --> lint_example.rs:2:4
  |
2 | fn foo() {}
  |    ^^^
  |
  = note: `#[warn(dead_code)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-23)

Dead code may signal a mistake or unfinished code. To silence the
warning for individual items, prefix the name with an underscore such
as `_foo`. If it was intended to expose the item outside of the crate,
consider adding a visibility modifier like `pub`.

To preserve the numbering of tuple structs with unused fields,
change the unused fields to have unit type or use
`PhantomData`.

Otherwise consider removing the unused code.

### [Limitations](#limitations)

Removing fields that are only used for side-effects and never
read will result in behavioral changes. Examples of this
include:

* If a field’s value performs an action when it is dropped.
* If a field’s type does not implement an auto trait
  (e.g. `Send`, `Sync`, `Unpin`).

For side-effects from dropping field values, this lint should
be allowed on those fields. For side-effects from containing
field types, `PhantomData` should be used.

[deprecated](#deprecated)
-------------------------

The `deprecated` lint detects use of deprecated items.

### [Example](#example-24)

```
#[deprecated]
fn foo() {}

fn bar() {
    foo();
}
```

This will produce:

```
warning: use of deprecated function `main::foo`
 --> lint_example.rs:6:5
  |
6 |     foo();
  |     ^^^
  |
  = note: `#[warn(deprecated)]` on by default
```

### [Explanation](#explanation-24)

Items may be marked “deprecated” with the [`deprecated` attribute](https://doc.rust-lang.org/reference/attributes/diagnostics.html#the-deprecated-attribute) to
indicate that they should no longer be used. Usually the attribute
should include a note on what to use instead, or check the
documentation.

[deprecated-where-clause-location](#deprecated-where-clause-location)
---------------------------------------------------------------------

The `deprecated_where_clause_location` lint detects when a where clause in front of the equals
in an associated type.

### [Example](#example-25)

```
trait Trait {
  type Assoc<'a> where Self: 'a;
}

impl Trait for () {
  type Assoc<'a> where Self: 'a = ();
}
```

This will produce:

```
warning: where clause not allowed here
 --> lint_example.rs:7:18
  |
7 |   type Assoc<'a> where Self: 'a = ();
  |                  ^^^^^^^^^^^^^^
  |
  = note: see issue #89122 <https://github.com/rust-lang/rust/issues/89122> for more information
  = note: `#[warn(deprecated_where_clause_location)]` on by default
help: move it to the end of the type declaration
  |
7 -   type Assoc<'a> where Self: 'a = ();
7 +   type Assoc<'a> = () where Self: 'a;
  |
```

### [Explanation](#explanation-25)

The preferred location for where clauses on associated types
is after the type. However, for most of generic associated types development,
it was only accepted before the equals. To provide a transition period and
further evaluate this change, both are currently accepted. At some point in
the future, this may be disallowed at an edition boundary; but, that is
undecided currently.

[double-negations](#double-negations)
-------------------------------------

The `double_negations` lint detects expressions of the form `--x`.

### [Example](#example-26)

```
fn main() {
    let x = 1;
    let _b = --x;
}
```

This will produce:

```
warning: use of a double negation
 --> lint_example.rs:3:14
  |
3 |     let _b = --x;
  |              ^^^
  |
  = note: the prefix `--` could be misinterpreted as a decrement operator which exists in other languages
  = note: use `-= 1` if you meant to decrement the value
  = note: `#[warn(double_negations)]` on by default
help: add parentheses for clarity
  |
3 |     let _b = -(-x);
  |               +  +
```

### [Explanation](#explanation-26)

Negating something twice is usually the same as not negating it at all.
However, a double negation in Rust can easily be confused with the
prefix decrement operator that exists in many languages derived from C.
Use `-(-x)` if you really wanted to negate the value twice.

To decrement a value, use `x -= 1` instead.

[drop-bounds](#drop-bounds)
---------------------------

The `drop_bounds` lint checks for generics with `std::ops::Drop` as
bounds.

### [Example](#example-27)

```
fn foo<T: Drop>() {}
```

This will produce:

```
warning: bounds on `T: Drop` are most likely incorrect, consider instead using `std::mem::needs_drop` to detect whether a type can be trivially dropped
 --> lint_example.rs:2:11
  |
2 | fn foo<T: Drop>() {}
  |           ^^^^
  |
  = note: `#[warn(drop_bounds)]` on by default
```

### [Explanation](#explanation-27)

A generic trait bound of the form `T: Drop` is most likely misleading
and not what the programmer intended (they probably should have used
`std::mem::needs_drop` instead).

`Drop` bounds do not actually indicate whether a type can be trivially
dropped or not, because a composite type containing `Drop` types does
not necessarily implement `Drop` itself. Naïvely, one might be tempted
to write an implementation that assumes that a type can be trivially
dropped while also supplying a specialization for `T: Drop` that
actually calls the destructor. However, this breaks down e.g. when `T`
is `String`, which does not implement `Drop` itself but contains a
`Vec`, which does implement `Drop`, so assuming `T` can be trivially
dropped would lead to a memory leak here.

Furthermore, the `Drop` trait only contains one method, `Drop::drop`,
which may not be called explicitly in user code (`E0040`), so there is
really no use case for using `Drop` in trait bounds, save perhaps for
some obscure corner cases, which can use `#[allow(drop_bounds)]`.

[dropping-copy-types](#dropping-copy-types)
-------------------------------------------

The `dropping_copy_types` lint checks for calls to `std::mem::drop`
and `std::ptr::drop_in_place` where the dropped value implements the `Copy` trait.

### [Example](#example-28)

```
let x: i32 = 42; // i32 implements Copy
std::mem::drop(x); // A copy of x is passed to the function, leaving the
                   // original unaffected
```

This will produce:

```
warning: calls to `std::mem::drop` with a value that implements `Copy` does nothing
 --> lint_example.rs:3:1
  |
3 | std::mem::drop(x); // A copy of x is passed to the function, leaving the
  | ^^^^^^^^^^^^^^^-^
  |                |
  |                argument has type `i32`
  |
  = note: `#[warn(dropping_copy_types)]` on by default
help: use `let _ = ...` to ignore the expression or result
  |
3 - std::mem::drop(x); // A copy of x is passed to the function, leaving the
3 + let _ = x; // A copy of x is passed to the function, leaving the
  |
```

### [Explanation](#explanation-28)

Calling `std::mem::drop` [does nothing for types that
implement Copy](https://doc.rust-lang.org/std/mem/fn.drop.html), since the
value will be copied and moved into the function on invocation.

[dropping-references](#dropping-references)
-------------------------------------------

The `dropping_references` lint checks for calls to `std::mem::drop`
and `std::ptr::drop_in_place` where the dropped type is a reference instead of
an owned value.

### [Example](#example-29)

```
fn operation_that_requires_mutex_to_be_unlocked() {} // just to make it compile
let mutex = std::sync::Mutex::new(1); // just to make it compile
let mut lock_guard = mutex.lock();
std::mem::drop(&lock_guard); // Should have been drop(lock_guard), mutex
// still locked
operation_that_requires_mutex_to_be_unlocked();
```

This will produce:

```
warning: calls to `std::mem::drop` with a reference instead of an owned value does nothing
 --> lint_example.rs:5:1
  |
5 | std::mem::drop(&lock_guard); // Should have been drop(lock_guard), mutex
  | ^^^^^^^^^^^^^^^-----------^
  |                |
  |                argument has type `&Result<std::sync::MutexGuard<'_, i32>, PoisonError<std::sync::MutexGuard<'_, i32>>>`
  |
  = note: `#[warn(dropping_references)]` on by default
help: use `let _ = ...` to ignore the expression or result
  |
5 - std::mem::drop(&lock_guard); // Should have been drop(lock_guard), mutex
5 + let _ = &lock_guard; // Should have been drop(lock_guard), mutex
  |
```

### [Explanation](#explanation-29)

Calling `drop` on a reference will only drop the
reference itself, which is a no-op. It will not call the `drop` method (from
the `Drop` trait implementation) on the underlying referenced value, which
is likely what was intended.

[duplicate-macro-attributes](#duplicate-macro-attributes)
---------------------------------------------------------

The `duplicate_macro_attributes` lint detects when a `#[test]`-like built-in macro
attribute is duplicated on an item. This lint may trigger on `bench`, `cfg_eval`, `test`
and `test_case`.

### [Example](#example-30)

```
#[test]
#[test]
fn foo() {}
```

This will produce:

```
warning: duplicated attribute
 --> src/lib.rs:2:1
  |
2 | #[test]
  | ^^^^^^^
  |
  = note: `#[warn(duplicate_macro_attributes)]` on by default
```

### [Explanation](#explanation-30)

A duplicated attribute may erroneously originate from a copy-paste and the effect of it
being duplicated may not be obvious or desirable.

For instance, doubling the `#[test]` attributes registers the test to be run twice with no
change to its environment.

[dyn-drop](#dyn-drop)
---------------------

The `dyn_drop` lint checks for trait objects with `std::ops::Drop`.

### [Example](#example-31)

```
fn foo(_x: Box<dyn Drop>) {}
```

This will produce:

```
warning: types that do not implement `Drop` can still have drop glue, consider instead using `std::mem::needs_drop` to detect whether a type is trivially dropped
 --> lint_example.rs:2:20
  |
2 | fn foo(_x: Box<dyn Drop>) {}
  |                    ^^^^
  |
  = note: `#[warn(dyn_drop)]` on by default
```

### [Explanation](#explanation-31)

A trait object bound of the form `dyn Drop` is most likely misleading
and not what the programmer intended.

`Drop` bounds do not actually indicate whether a type can be trivially
dropped or not, because a composite type containing `Drop` types does
not necessarily implement `Drop` itself. Naïvely, one might be tempted
to write a deferred drop system, to pull cleaning up memory out of a
latency-sensitive code path, using `dyn Drop` trait objects. However,
this breaks down e.g. when `T` is `String`, which does not implement
`Drop`, but should probably be accepted.

To write a trait object bound that accepts anything, use a placeholder
trait with a blanket implementation.

```
trait Placeholder {}
impl<T> Placeholder for T {}
fn foo(_x: Box<dyn Placeholder>) {}
```

[ellipsis-inclusive-range-patterns](#ellipsis-inclusive-range-patterns)
-----------------------------------------------------------------------

The `ellipsis_inclusive_range_patterns` lint detects the [`...` range
pattern](https://doc.rust-lang.org/reference/patterns.html#range-patterns), which is deprecated.

### [Example](#example-32)

```
let x = 123;
match x {
    0...100 => {}
    _ => {}
}
```

This will produce:

```
warning: `...` range patterns are deprecated
 --> lint_example.rs:4:6
  |
4 |     0...100 => {}
  |      ^^^ help: use `..=` for an inclusive range
  |
  = warning: this is accepted in the current edition (Rust 2018) but is a hard error in Rust 2021!
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2021/warnings-promoted-to-error.html>
  = note: `#[warn(ellipsis_inclusive_range_patterns)]` (part of `#[warn(rust_2021_compatibility)]`) on by default
```

### [Explanation](#explanation-32)

The `...` range pattern syntax was changed to `..=` to avoid potential
confusion with the [`..` range expression](https://doc.rust-lang.org/reference/expressions/range-expr.html). Use the new form instead.

[exported-private-dependencies](#exported-private-dependencies)
---------------------------------------------------------------

The `exported_private_dependencies` lint detects private dependencies
that are exposed in a public interface.

### [Example](#example-33)

```
pub fn foo() -> Option<some_private_dependency::Thing> {
    None
}
```

This will produce:

```
warning: type `bar::Thing` from private dependency 'bar' in public interface
 --> src/lib.rs:3:1
  |
3 | pub fn foo() -> Option<bar::Thing> {
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: `#[warn(exported_private_dependencies)]` on by default
```

### [Explanation](#explanation-33)

Dependencies can be marked as “private” to indicate that they are not
exposed in the public interface of a crate. This can be used by Cargo
to independently resolve those dependencies because it can assume it
does not need to unify them with other packages using that same
dependency. This lint is an indication of a violation of that
contract.

To fix this, avoid exposing the dependency in your public interface.
Or, switch the dependency to a public dependency.

Note that support for this is only available on the nightly channel.
See [RFC 1977](https://rust-lang.github.io/rfcs/1977-public-private-dependencies.html) for more details, as well as the [Cargo documentation](https://doc.rust-lang.org/nightly/cargo/reference/unstable.html#public-dependency).

[float-literal-f32-fallback](#float-literal-f32-fallback)
---------------------------------------------------------

The `float_literal_f32_fallback` lint detects situations where the type of an unsuffixed
float literal falls back to `f32` instead of `f64` to avoid a compilation error. This occurs
when there is a trait bound `f32: From<T>` (or equivalent, such as `T: Into<f32>`) and the
literal is inferred to have the same type as `T`.

### [Example](#example-34)

```
fn foo(x: impl Into<f32>) -> f32 {
    x.into()
}

fn main() {
    dbg!(foo(2.5));
}
```

This will produce:

```
warning: falling back to `f32` as the trait bound `f32: From<f64>` is not satisfied
 --> lint_example.rs:6:14
  |
6 |     dbg!(foo(2.5));
  |              ^^^ help: explicitly specify the type as `f32`: `2.5_f32`
  |
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #154024 <https://github.com/rust-lang/rust/issues/154024>
  = note: `#[warn(float_literal_f32_fallback)]` (part of `#[warn(future_incompatible)]`) on by default
```

### [Explanation](#explanation-34)

Rust allows traits that are only implemented for a single floating point type to guide type
inference for floating point literals. This used to apply in the case of `f32: From<T>`
(where `T` was inferred to be the same type as a floating point literal), as the only
floating point type impl was `f32: From<f32>`. However, as Rust is in the process of adding
support for `f16`, there are now two implementations for floating point types:
`f32: From<f16>` and `f32: From<f32>`. This means that the trait bound `f32: From<T>` can no
longer guide inference for the type of the floating point literal. The default fallback for
unsuffixed floating point literals is `f64`. As `f32` does not implement `From<f64>`,
falling back to `f64` would cause a compilation error; therefore, the float type fallback
has been tempoarily adjusted to fallback to `f32` in this scenario.

The lint will automatically provide a machine-applicable suggestion to add a `_f32` suffix
to the literal, which will fix the problem.

This is a [future-incompatible](../index.html#future-incompatible-lints) lint to transition this to a hard error in the future. See
[issue #154024](https://github.com/rust-lang/rust/issues/154024) for more details.

[for-loops-over-fallibles](#for-loops-over-fallibles)
-----------------------------------------------------

The `for_loops_over_fallibles` lint checks for `for` loops over `Option` or `Result` values.

### [Example](#example-35)

```
let opt = Some(1);
for x in opt { /* ... */}
```

This will produce:

```
warning: for loop over an `Option`. This is more readably written as an `if let` statement
 --> lint_example.rs:3:10
  |
3 | for x in opt { /* ... */}
  |          ^^^
  |
  = note: `#[warn(for_loops_over_fallibles)]` on by default
help: to check pattern in a loop use `while let`
  |
3 - for x in opt { /* ... */}
3 + while let Some(x) = opt { /* ... */}
  |
help: consider using `if let` to clear intent
  |
3 - for x in opt { /* ... */}
3 + if let Some(x) = opt { /* ... */}
  |
```

### [Explanation](#explanation-35)

Both `Option` and `Result` implement `IntoIterator` trait, which allows using them in a `for` loop.
`for` loop over `Option` or `Result` will iterate either 0 (if the value is `None`/`Err(_)`)
or 1 time (if the value is `Some(_)`/`Ok(_)`). This is not very useful and is more clearly expressed
via `if let`.

`for` loop can also be accidentally written with the intention to call a function multiple times,
while the function returns `Some(_)`, in these cases `while let` loop should be used instead.

The “intended” use of `IntoIterator` implementations for `Option` and `Result` is passing them to
generic code that expects something implementing `IntoIterator`. For example using `.chain(option)`
to optionally add a value to an iterator.

[forbidden-lint-groups](#forbidden-lint-groups)
-----------------------------------------------

The `forbidden_lint_groups` lint detects violations of
`forbid` applied to a lint group. Due to a bug in the compiler,
these used to be overlooked entirely. They now generate a warning.

### [Example](#example-36)

```
#![forbid(warnings)]
#![warn(bad_style)]

fn main() {}
```

This will produce:

```
warning: warn(bad_style) incompatible with previous forbid
 --> lint_example.rs:2:9
  |
1 | #![forbid(warnings)]
  |           -------- `forbid` level set here
2 | #![warn(bad_style)]
  |         ^^^^^^^^^ overruled by previous forbid
  |
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #81670 <https://github.com/rust-lang/rust/issues/81670>
  = note: `#[warn(forbidden_lint_groups)]` (part of `#[warn(future_incompatible)]`) on by default
```

### [Recommended fix](#recommended-fix)

If your crate is using `#![forbid(warnings)]`,
we recommend that you change to `#![deny(warnings)]`.

### [Explanation](#explanation-36)

Due to a compiler bug, applying `forbid` to lint groups
previously had no effect. The bug is now fixed but instead of
enforcing `forbid` we issue this future-compatibility warning
to avoid breaking existing crates.

[forgetting-copy-types](#forgetting-copy-types)
-----------------------------------------------

The `forgetting_copy_types` lint checks for calls to `std::mem::forget` with a value
that derives the Copy trait.

### [Example](#example-37)

```
let x: i32 = 42; // i32 implements Copy
std::mem::forget(x); // A copy of x is passed to the function, leaving the
                     // original unaffected
```

This will produce:

```
warning: calls to `std::mem::forget` with a value that implements `Copy` does nothing
 --> lint_example.rs:3:1
  |
3 | std::mem::forget(x); // A copy of x is passed to the function, leaving the
  | ^^^^^^^^^^^^^^^^^-^
  |                  |
  |                  argument has type `i32`
  |
  = note: `#[warn(forgetting_copy_types)]` on by default
help: use `let _ = ...` to ignore the expression or result
  |
3 - std::mem::forget(x); // A copy of x is passed to the function, leaving the
3 + let _ = x; // A copy of x is passed to the function, leaving the
  |
```

### [Explanation](#explanation-37)

Calling `std::mem::forget` [does nothing for types that
implement Copy](https://doc.rust-lang.org/std/mem/fn.drop.html) since the
value will be copied and moved into the function on invocation.

An alternative, but also valid, explanation is that Copy types do not
implement the Drop trait, which means they have no destructors. Without a
destructor, there is nothing for `std::mem::forget` to ignore.

[forgetting-references](#forgetting-references)
-----------------------------------------------

The `forgetting_references` lint checks for calls to `std::mem::forget` with a reference
instead of an owned value.

### [Example](#example-38)

```
let x = Box::new(1);
std::mem::forget(&x); // Should have been forget(x), x will still be dropped
```

This will produce:

```
warning: calls to `std::mem::forget` with a reference instead of an owned value does nothing
 --> lint_example.rs:3:1
  |
3 | std::mem::forget(&x); // Should have been forget(x), x will still be dropped
  | ^^^^^^^^^^^^^^^^^--^
  |                  |
  |                  argument has type `&Box<i32>`
  |
  = note: `#[warn(forgetting_references)]` on by default
help: use `let _ = ...` to ignore the expression or result
  |
3 - std::mem::forget(&x); // Should have been forget(x), x will still be dropped
3 + let _ = &x; // Should have been forget(x), x will still be dropped
  |
```

### [Explanation](#explanation-38)

Calling `forget` on a reference will only forget the
reference itself, which is a no-op. It will not forget the underlying
referenced value, which is likely what was intended.

[function-casts-as-integer](#function-casts-as-integer)
-------------------------------------------------------

The `function_casts_as_integer` lint detects cases where a function item is cast
to an integer.

### [Example](#example-39)

```
fn foo() {}
let x = foo as usize;
```

This will produce:

```
warning: direct cast of function item into an integer
 --> lint_example.rs:3:13
  |
3 | let x = foo as usize;
  |             ^^^^^^^^
  |
  = note: `#[warn(function_casts_as_integer)]` on by default
help: first cast to a pointer `as *const ()`
  |
3 | let x = foo as *const () as usize;
  |             ++++++++++++
```

### [Explanation](#explanation-39)

When casting a function item to an integer, it implicitly creates a
function pointer that will in turn be cast to an integer. By making
it explicit, it improves readability of the code and prevents bugs.

[function-item-references](#function-item-references)
-----------------------------------------------------

The `function_item_references` lint detects function references that are
formatted with [`fmt::Pointer`](https://doc.rust-lang.org/std/fmt/trait.Pointer.html) or transmuted.

### [Example](#example-40)

```
fn foo() { }

fn main() {
    println!("{:p}", &foo);
}
```

This will produce:

```
warning: taking a reference to a function item does not give a function pointer
 --> lint_example.rs:4:22
  |
4 |     println!("{:p}", &foo);
  |                      ^^^^ help: cast `foo` to obtain a function pointer: `foo as fn()`
  |
  = note: `#[warn(function_item_references)]` on by default
```

### [Explanation](#explanation-40)

Taking a reference to a function may be mistaken as a way to obtain a
pointer to that function. This can give unexpected results when
formatting the reference as a pointer or transmuting it. This lint is
issued when function references are formatted as pointers, passed as
arguments bound by [`fmt::Pointer`](https://doc.rust-lang.org/std/fmt/trait.Pointer.html) or transmuted.

[hidden-glob-reexports](#hidden-glob-reexports)
-----------------------------------------------

The `hidden_glob_reexports` lint detects cases where glob re-export items are shadowed by
private items.

### [Example](#example-41)

```
#![deny(hidden_glob_reexports)]

pub mod upstream {
    mod inner { pub struct Foo {}; pub struct Bar {}; }
    pub use self::inner::*;
    struct Foo {} // private item shadows `inner::Foo`
}

// mod downstream {
//     fn test() {
//         let _ = crate::upstream::Foo; // inaccessible
//     }
// }

pub fn main() {}
```

This will produce:

```
error: private item shadows public glob re-export
 --> lint_example.rs:6:5
  |
6 |     struct Foo {} // private item shadows `inner::Foo`
  |     ^^^^^^^^^^^^^
  |
note: the name `Foo` in the type namespace is supposed to be publicly re-exported here
 --> lint_example.rs:5:13
  |
5 |     pub use self::inner::*;
  |             ^^^^^^^^^^^^^^
note: but the private item here shadows it
 --> lint_example.rs:6:5
  |
6 |     struct Foo {} // private item shadows `inner::Foo`
  |     ^^^^^^^^^^^^^
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(hidden_glob_reexports)]
  |         ^^^^^^^^^^^^^^^^^^^^^
```

### [Explanation](#explanation-41)

This was previously accepted without any errors or warnings but it could silently break a
crate’s downstream user code. If the `struct Foo` was added, `dep::inner::Foo` would
silently become inaccessible and trigger a “`struct` Foo `is private`” visibility error at
the downstream use site.

[improper-ctypes](#improper-ctypes)
-----------------------------------

The `improper_ctypes` lint detects incorrect use of types in foreign
modules.

### [Example](#example-42)

```
unsafe extern "C" {
    static STATIC: String;
}
```

This will produce:

```
warning: `extern` block uses type `String`, which is not FFI-safe
 --> lint_example.rs:3:20
  |
3 |     static STATIC: String;
  |                    ^^^^^^ not FFI-safe
  |
  = help: consider adding a `#[repr(C)]` or `#[repr(transparent)]` attribute to this struct
  = note: this struct has unspecified layout
  = note: `#[warn(improper_ctypes)]` on by default
```

### [Explanation](#explanation-42)

The compiler has several checks to verify that types used in `extern`
blocks are safe and follow certain rules to ensure proper
compatibility with the foreign interfaces. This lint is issued when it
detects a probable mistake in a definition. The lint usually should
provide a description of the issue, along with possibly a hint on how
to resolve it.

[improper-ctypes-definitions](#improper-ctypes-definitions)
-----------------------------------------------------------

The `improper_ctypes_definitions` lint detects incorrect use of
[`extern` function](https://doc.rust-lang.org/reference/items/functions.html#extern-function-qualifier) definitions.

### [Example](#example-43)

```
#![allow(unused)]
pub extern "C" fn str_type(p: &str) { }
```

This will produce:

```
warning: `extern` fn uses type `str`, which is not FFI-safe
 --> lint_example.rs:3:31
  |
3 | pub extern "C" fn str_type(p: &str) { }
  |                               ^^^^ not FFI-safe
  |
  = help: consider using `*const u8` and a length instead
  = note: string slices have no C equivalent
  = note: `#[warn(improper_ctypes_definitions)]` on by default
```

### [Explanation](#explanation-43)

There are many parameter and return types that may be specified in an
`extern` function that are not compatible with the given ABI. This
lint is an alert that these types should not be used. The lint usually
should provide a description of the issue, along with possibly a hint
on how to resolve it.

[improper-gpu-kernel-arg](#improper-gpu-kernel-arg)
---------------------------------------------------

The `improper_gpu_kernel_arg` lint detects incorrect use of types in `gpu-kernel`
arguments.

### [Example](#example-44)

```
#[unsafe(no_mangle)]
extern "gpu-kernel" fn kernel(_: [i32; 10]) {}
```

This will produce:

```
warning: passing type `[i32; 10]` to a function with "gpu-kernel" ABI may have unexpected behavior
 --> t.rs:2:34
  |
2 | extern "gpu-kernel" fn kernel(_: [i32; 10]) {}
  |                                  ^^^^^^^^^
  |
  = help: use primitive types and raw pointers to get reliable behavior
  = note: `#[warn(improper_gpu_kernel_arg)]` on by default
```

### [Explanation](#explanation-44)

The compiler has several checks to verify that types used as arguments in `gpu-kernel`
functions follow certain rules to ensure proper compatibility with the foreign interfaces.
This lint is issued when it detects a probable mistake in a signature.

[incomplete-features](#incomplete-features)
-------------------------------------------

The `incomplete_features` lint detects unstable features enabled with
the [`feature` attribute](https://doc.rust-lang.org/nightly/unstable-book/) that may function improperly in some or all
cases.

### [Example](#example-45)

```
#![feature(generic_const_exprs)]
```

This will produce:

```
warning: the feature `generic_const_exprs` is incomplete and may not be safe to use and/or cause compiler crashes
 --> lint_example.rs:1:12
  |
1 | #![feature(generic_const_exprs)]
  |            ^^^^^^^^^^^^^^^^^^^
  |
  = note: see issue #76560 <https://github.com/rust-lang/rust/issues/76560> for more information
  = note: `#[warn(incomplete_features)]` on by default
```

### [Explanation](#explanation-45)

Although it is encouraged for people to experiment with unstable
features, some of them are known to be incomplete or faulty. This lint
is a signal that the feature has not yet been finished, and you may
experience problems with it.

[inline-no-sanitize](#inline-no-sanitize)
-----------------------------------------

The `inline_no_sanitize` lint detects incompatible use of
[`#[inline(always)]`](https://doc.rust-lang.org/reference/attributes/codegen.html#the-inline-attribute) and [`#[sanitize(xyz = "off")]`](https://doc.rust-lang.org/nightly/unstable-book/language-features/no-sanitize.html).

### [Example](#example-46)

```
#![feature(sanitize)]

#[inline(always)]
#[sanitize(address = "off")]
fn x() {}

fn main() {
    x()
}
```

This will produce:

```
warning: non-default `sanitize` will have no effect after inlining
 --> lint_example.rs:4:1
  |
4 | #[sanitize(address = "off")]
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
note: inlining requested here
 --> lint_example.rs:3:1
  |
3 | #[inline(always)]
  | ^^^^^^^^^^^^^^^^^
  = note: `#[warn(inline_no_sanitize)]` on by default
```

### [Explanation](#explanation-46)

The use of the [`#[inline(always)]`](https://doc.rust-lang.org/reference/attributes/codegen.html#the-inline-attribute) attribute prevents the
the [`#[sanitize(xyz = "off")]`](https://doc.rust-lang.org/nightly/unstable-book/language-features/no-sanitize.html) attribute from working.
Consider temporarily removing `inline` attribute.

[integer-to-ptr-transmutes](#integer-to-ptr-transmutes)
-------------------------------------------------------

The `integer_to_ptr_transmutes` lint detects integer to pointer
transmutes where the resulting pointers are undefined behavior to dereference.

### [Example](#example-47)

```
fn foo(a: usize) -> *const u8 {
   unsafe {
       std::mem::transmute::<usize, *const u8>(a)
   }
}
```

This will produce:

```
warning: transmuting an integer to a pointer creates a pointer without provenance
 --> lint_example.rs:4:8
  |
4 |        std::mem::transmute::<usize, *const u8>(a)
  |        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: this is dangerous because dereferencing the resulting pointer is undefined behavior
  = note: exposed provenance semantics can be used to create a pointer based on some previously exposed provenance
  = help: for more information about transmute, see <https://doc.rust-lang.org/std/mem/fn.transmute.html#transmutation-between-pointers-and-integers>
  = help: for more information about exposed provenance, see <https://doc.rust-lang.org/std/ptr/index.html#exposed-provenance>
  = help: if you truly mean to create a pointer without provenance, use `std::ptr::without_provenance_mut`
  = note: `#[warn(integer_to_ptr_transmutes)]` on by default
help: use `std::ptr::with_exposed_provenance` instead to use a previously exposed provenance
  |
4 -        std::mem::transmute::<usize, *const u8>(a)
4 +        std::ptr::with_exposed_provenance::<u8>(a)
  |
```

### [Explanation](#explanation-47)

Any attempt to use the resulting pointers are undefined behavior as the resulting
pointers won’t have any provenance.

Alternatively, [`std::ptr::with_exposed_provenance`](https://doc.rust-lang.org/std/ptr/fn.with_exposed_provenance.html) should be used, as they do not
carry the provenance requirement. If wanting to create pointers without provenance
[`std::ptr::without_provenance`](https://doc.rust-lang.org/std/ptr/fn.without_provenance.html) should be used instead.

See [`std::mem::transmute`](https://doc.rust-lang.org/std/mem/fn.transmute.html) in the reference for more details.

[internal-eq-trait-method-impls](#internal-eq-trait-method-impls)
-----------------------------------------------------------------

The `internal_eq_trait_method_impls` lint detects manual
implementations of `Eq::assert_receiver_is_total_eq`.

### [Example](#example-48)

```
#[derive(PartialEq)]
pub struct Foo;

impl Eq for Foo {
    fn assert_receiver_is_total_eq(&self) {}
}
```

This will produce:

```
warning: `Eq::assert_receiver_is_total_eq` should never be implemented by hand
 --> lint_example.rs:6:5
  |
6 |     fn assert_receiver_is_total_eq(&self) {}
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: this method was used to add checks to the `Eq` derive macro
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #152336 <https://github.com/rust-lang/rust/issues/152336>
  = note: `#[warn(internal_eq_trait_method_impls)]` (part of `#[warn(future_incompatible)]`) on by default
```

### [Explanation](#explanation-48)

This method existed so that `#[derive(Eq)]` could check that all
fields of a type implement `Eq`. Other users were never supposed
to implement it and it was hidden from documentation.

Unfortunately, it was not explicitly marked as unstable and some
people have now mistakenly assumed they had to implement this method.

As the method is never called by the standard library, you can safely
remove any implementations of the method and just write `impl Eq for Foo {}`.

This is a [future-incompatible](../index.html#future-incompatible-lints) lint to transition this to a hard
error in the future. See [issue #152336](https://github.com/rust-lang/rust/issues/152336) for more details.

[internal-features](#internal-features)
---------------------------------------

The `internal_features` lint detects unstable features enabled with
the [`feature` attribute](https://doc.rust-lang.org/nightly/unstable-book/) that are internal to the compiler or standard
library.

### [Example](#example-49)

```
#![feature(rustc_attrs)]
```

This will produce:

```
warning: the feature `rustc_attrs` is internal to the compiler or standard library
 --> lint_example.rs:1:12
  |
1 | #![feature(rustc_attrs)]
  |            ^^^^^^^^^^^
  |
  = note: using it is strongly discouraged
  = note: `#[warn(internal_features)]` on by default
```

### [Explanation](#explanation-49)

These features are an implementation detail of the compiler and standard
library and are not supposed to be used in user code.

[invalid-doc-attributes](#invalid-doc-attributes)
-------------------------------------------------

The `invalid_doc_attributes` lint detects when the `#[doc(...)]` is
misused.

### [Example](#example-50)

```
#![deny(warnings)]

pub mod submodule {
    #![doc(test(no_crate_inject))]
}
```

This will produce:

```
error: this attribute can only be applied at the crate level
 --> lint_example.rs:5:17
  |
5 |     #![doc(test(no_crate_inject))]
  |                 ^^^^^^^^^^^^^^^
  |
  = note: read <https://doc.rust-lang.org/nightly/rustdoc/the-doc-attribute.html#at-the-crate-level> for more information
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(warnings)]
  |         ^^^^^^^^
  = note: `#[deny(invalid_doc_attributes)]` implied by `#[deny(warnings)]`
```

### [Explanation](#explanation-50)

Previously, incorrect usage of the `#[doc(..)]` attribute was not
being validated. Usually these should be rejected as a hard error,
but this lint was introduced to avoid breaking any existing
crates which included them.

[invalid-from-utf8](#invalid-from-utf8)
---------------------------------------

The `invalid_from_utf8` lint checks for calls to
`std::str::from_utf8` and `std::str::from_utf8_mut`
with a known invalid UTF-8 value.

### [Example](#example-51)

```
#[allow(unused)]
std::str::from_utf8(b"Ru\x82st");
```

This will produce:

```
warning: calls to `std::str::from_utf8` with an invalid literal always return an error
 --> lint_example.rs:3:1
  |
3 | std::str::from_utf8(b"Ru\x82st");
  | ^^^^^^^^^^^^^^^^^^^^-----------^
  |                     |
  |                     the literal was valid UTF-8 up to the 2 bytes
  |
  = note: `#[warn(invalid_from_utf8)]` on by default
```

### [Explanation](#explanation-51)

Trying to create such a `str` would always return an error as per documentation
for `std::str::from_utf8` and `std::str::from_utf8_mut`.

[invalid-nan-comparisons](#invalid-nan-comparisons)
---------------------------------------------------

The `invalid_nan_comparisons` lint checks comparison with `f32::NAN` or `f64::NAN`
as one of the operand.

### [Example](#example-52)

```
let a = 2.3f32;
if a == f32::NAN {}
```

This will produce:

```
warning: incorrect NaN comparison, NaN cannot be directly compared to itself
 --> lint_example.rs:3:4
  |
3 | if a == f32::NAN {}
  |    ^^^^^^^^^^^^^
  |
  = note: `#[warn(invalid_nan_comparisons)]` on by default
help: use `f32::is_nan()` or `f64::is_nan()` instead
  |
3 - if a == f32::NAN {}
3 + if a.is_nan() {}
  |
```

### [Explanation](#explanation-52)

NaN does not compare meaningfully to anything – not
even itself – so those comparisons are always false.

[invalid-value](#invalid-value)
-------------------------------

The `invalid_value` lint detects creating a value that is not valid,
such as a null reference.

### [Example](#example-53)

```
#![allow(unused)]
unsafe {
    let x: &'static i32 = std::mem::zeroed();
}
```

This will produce:

```
warning: the type `&i32` does not permit zero-initialization
 --> lint_example.rs:4:27
  |
4 |     let x: &'static i32 = std::mem::zeroed();
  |                           ^^^^^^^^^^^^^^^^^^
  |                           |
  |                           this code causes undefined behavior when executed
  |                           help: use `MaybeUninit<T>` instead, and only call `assume_init` after initialization is done
  |
  = note: references must be non-null
  = note: `#[warn(invalid_value)]` on by default
```

### [Explanation](#explanation-53)

In some situations the compiler can detect that the code is creating
an invalid value, which should be avoided.

In particular, this lint will check for improper use of
[`mem::zeroed`](https://doc.rust-lang.org/std/mem/fn.zeroed.html), [`mem::uninitialized`](https://doc.rust-lang.org/std/mem/fn.uninitialized.html), [`mem::transmute`](https://doc.rust-lang.org/std/mem/fn.transmute.html), and
[`MaybeUninit::assume_init`](https://doc.rust-lang.org/std/mem/union.MaybeUninit.html#method.assume_init) that can cause [undefined behavior](https://doc.rust-lang.org/reference/behavior-considered-undefined.html). The
lint should provide extra information to indicate what the problem is
and a possible solution.

[irrefutable-let-patterns](#irrefutable-let-patterns)
-----------------------------------------------------

The `irrefutable_let_patterns` lint detects [irrefutable patterns](https://doc.rust-lang.org/reference/patterns.html#refutability)
in [`if let`](https://doc.rust-lang.org/reference/expressions/if-expr.html#if-let-expressions)s, [`while let`](https://doc.rust-lang.org/reference/expressions/loop-expr.html#predicate-pattern-loops)s, and `if let` guards.

### [Example](#example-54)

```
if let _ = 123 {
    println!("always runs!");
}
```

This will produce:

```
warning: irrefutable `if let` pattern
 --> lint_example.rs:2:4
  |
2 | if let _ = 123 {
  |    ^^^^^^^^^^^
  |
  = note: this pattern will always match, so the `if let` is useless
  = help: consider replacing the `if let` with a `let`
  = note: `#[warn(irrefutable_let_patterns)]` on by default
```

### [Explanation](#explanation-54)

There usually isn’t a reason to have an irrefutable pattern in an
`if let` or `while let` statement, because the pattern will always match
successfully. A [`let`](https://doc.rust-lang.org/reference/statements.html#let-statements) or [`loop`](https://doc.rust-lang.org/reference/expressions/loop-expr.html#infinite-loops) statement will suffice. However,
when generating code with a macro, forbidding irrefutable patterns
would require awkward workarounds in situations where the macro
doesn’t know if the pattern is refutable or not. This lint allows
macros to accept this form, while alerting for a possibly incorrect
use in normal code.

See [RFC 2086](https://rust-lang.github.io/rfcs/2086-allow-if-let-irrefutables.html) for more details.

[large-assignments](#large-assignments)
---------------------------------------

The `large_assignments` lint detects when objects of large
types are being moved around.

### [Example](#example-55)

```
let x = [0; 50000];
let y = x;
```

produces:

```
warning: moving a large value
  --> $DIR/move-large.rs:1:3
  let y = x;
          - Copied large value here
```

### [Explanation](#explanation-55)

When using a large type in a plain assignment or in a function
argument, idiomatic code can be inefficient.
Ideally appropriate optimizations would resolve this, but such
optimizations are only done in a best-effort manner.
This lint will trigger on all sites of large moves and thus allow the
user to resolve them in code.

[late-bound-lifetime-arguments](#late-bound-lifetime-arguments)
---------------------------------------------------------------

The `late_bound_lifetime_arguments` lint detects generic lifetime
arguments in path segments with late bound lifetime parameters.

### [Example](#example-56)

```
struct S;

impl S {
    fn late(self, _: &u8, _: &u8) {}
}

fn main() {
    S.late::<'static>(&0, &0);
}
```

This will produce:

```
warning: cannot specify lifetime arguments explicitly if late bound lifetime parameters are present
 --> lint_example.rs:8:14
  |
4 |     fn late(self, _: &u8, _: &u8) {}
  |                      - the late bound lifetime parameter is introduced here
...
8 |     S.late::<'static>(&0, &0);
  |              ^^^^^^^
  |
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #42868 <https://github.com/rust-lang/rust/issues/42868>
  = note: `#[warn(late_bound_lifetime_arguments)]` (part of `#[warn(future_incompatible)]`) on by default
```

### [Explanation](#explanation-56)

It is not clear how to provide arguments for early-bound lifetime
parameters if they are intermixed with late-bound parameters in the
same list. For now, providing any explicit arguments will trigger this
lint if late-bound parameters are present, so in the future a solution
can be adopted without hitting backward compatibility issues. This is
a [future-incompatible](../index.html#future-incompatible-lints) lint to transition this to a hard error in the
future. See [issue #42868](https://github.com/rust-lang/rust/issues/42868) for more details, along with a description
of the difference between early and late-bound parameters.

[linker-messages](#linker-messages)
-----------------------------------

The `linker_messages` lint forwards warnings from the linker.

### [Example](#example-57)

```
#![warn(linker_messages)]

unsafe extern "C" {
  fn foo();
}
fn main () { unsafe { foo(); } }
```

On Linux, using `gcc -Wl,--warn-unresolved-symbols` as a linker, this will produce

```
warning: linker stderr: rust-lld: undefined symbol: foo
         >>> referenced by rust_out.69edbd30df4ae57d-cgu.0
         >>>               rust_out.rust_out.69edbd30df4ae57d-cgu.0.rcgu.o:(rust_out::main::h3a90094b06757803)
  |
note: the lint level is defined here
 --> warn.rs:1:9
  |
1 | #![warn(linker_messages)]
  |         ^^^^^^^^^^^^^^^
warning: 1 warning emitted
```

### [Explanation](#explanation-57)

Linkers emit platform-specific and program-specific warnings that cannot be predicted in
advance by the Rust compiler. Such messages are ignored by default for now. While linker
warnings could be very useful they have been ignored for many years by essentially all
users, so we need to do a bit more work than just surfacing their text to produce a clear
and actionable warning of similar quality to our other diagnostics. See this tracking
issue for more details: <https://github.com/rust-lang/rust/issues/136096>.

[malformed-diagnostic-attributes](#malformed-diagnostic-attributes)
-------------------------------------------------------------------

The `malformed_diagnostic_attributes` lint detects malformed diagnostic attributes.

### [Example](#example-58)

```
#[diagnostic::do_not_recommend(message = "message")]
trait Trait {}
```

This will produce:

```
warning: `#[diagnostic::do_not_recommend]` does not expect any arguments
 --> lint_example.rs:2:1
  |
2 | #[diagnostic::do_not_recommend(message = "message")]
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: `#[warn(malformed_diagnostic_attributes)]` (part of `#[warn(unknown_or_malformed_diagnostic_attributes)]`) on by default
```

### [Explanation](#explanation-58)

It is usually a mistake to use options or syntax that is not supported. Check the spelling,
and check the diagnostic attribute listing for the correct name and syntax. Also consider if
you are using an old version of the compiler; perhaps the option or syntax is only available
in a newer version. See the [reference](https://doc.rust-lang.org/nightly/reference/attributes/diagnostics.html#the-diagnostic-tool-attribute-namespace) for a list of diagnostic attributes and the syntax
of each.

[malformed-diagnostic-filters](#malformed-diagnostic-filters)
-------------------------------------------------------------

The `malformed_diagnostic_filters` lint detects malformed filters in diagnostic
attributes.

### [Example](#example-59)

```
#![feature(rustc_attrs)]
#![allow(internal_features)]

#[rustc_on_unimplemented(on(invalid, message = "unused"))]
trait Trait {}
```

This will produce:

```
warning: invalid flag in `on`-clause
 --> lint_example.rs:5:29
  |
5 | #[rustc_on_unimplemented(on(invalid, message = "unused"))]
  |                             ^^^^^^^ expected one of the `crate_local`, `direct` or `from_desugaring` flags, not `invalid`
  |
  = note: `#[warn(malformed_diagnostic_filters)]` on by default
```

### [Explanation](#explanation-59)

A `rustc_on_unimplemented` filter must use a supported flag, a name-value predicate,
or the `all`, `any`, and `not` predicate operators. Invalid filters are ignored.

[malformed-diagnostic-format-literals](#malformed-diagnostic-format-literals)
-----------------------------------------------------------------------------

The `malformed_diagnostic_format_literals` lint detects malformed diagnostic format
literals.

### [Example](#example-60)

```
#[diagnostic::on_unimplemented(message = "{Self}} does not implement `Trait`")]
trait Trait {}
```

This will produce:

```
warning: unmatched `}` found
 --> lint_example.rs:2:42
  |
2 | #[diagnostic::on_unimplemented(message = "{Self}} does not implement `Trait`")]
  |                                          ^^^^^^^-^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |                                                 |
  |                                                 unmatched `}`
  |
  = note: `#[warn(malformed_diagnostic_format_literals)]` (part of `#[warn(unknown_or_malformed_diagnostic_attributes)]`) on by default
```

### [Explanation](#explanation-60)

The `#[diagnostic::on_unimplemented]` attribute accepts string literal values that are
similar to `format!`’s string literal. See the [reference](https://doc.rust-lang.org/nightly/reference/attributes/diagnostics.html#the-diagnostic-tool-attribute-namespace) for details on what is permitted
in this string literal.

[map-unit-fn](#map-unit-fn)
---------------------------

The `map_unit_fn` lint checks for `Iterator::map` receive
a callable that returns `()`.

### [Example](#example-61)

```
fn foo(items: &mut Vec<u8>) {
    items.sort();
}

fn main() {
    let mut x: Vec<Vec<u8>> = vec![
        vec![0, 2, 1],
        vec![5, 4, 3],
    ];
    x.iter_mut().map(foo);
}
```

This will produce:

```
warning: `Iterator::map` call that discard the iterator's values
  --> lint_example.rs:10:18
   |
 1 | fn foo(items: &mut Vec<u8>) {
   | --------------------------- this function returns `()`, which is likely not what you wanted
...
10 |     x.iter_mut().map(foo);
   |                  ^^^^---^
   |                  |   |
   |                  |   called `Iterator::map` with callable that returns `()`
   |                  after this call to map, the resulting iterator is `impl Iterator<Item = ()>`, which means the only information carried by the iterator is the number of items
   |
   = note: `Iterator::map`, like many of the methods on `Iterator`, gets executed lazily, meaning that its effects won't be visible until it is iterated
   = note: `#[warn(map_unit_fn)]` (part of `#[warn(unused)]`) on by default
help: you might have meant to use `Iterator::for_each`
   |
10 -     x.iter_mut().map(foo);
10 +     x.iter_mut().for_each(foo);
   |
```

### [Explanation](#explanation-61)

Mapping to `()` is almost always a mistake.

[method-call-on-diverging-infer-var](#method-call-on-diverging-infer-var)
-------------------------------------------------------------------------

The `method_call_on_diverging_infer_var` lint detects situations in which a method is called on a value resulting from a never-to-any coercion,
without necessary information to infer a type for it.

### [Example](#example-62)

```
fn main() {
    let x = panic!();
    x.clone();
}
```

This will produce:

```
warning: method call on a diverging inference variable
 --> lint_example.rs:3:7
  |
3 |     x.clone();
  |       ^^^^^
  |
  = help: consider providing a type annotation
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #156047 <https://github.com/rust-lang/rust/issues/156047>
  = note: `#[warn(method_call_on_diverging_infer_var)]` (part of `#[warn(future_incompatible)]`) on by default
```

### [Explanation](#explanation-62)

Rust does not generally allow calling methods on values which do not have a known type,
such a result of a never-to-any coercion with no type specified.

To aid with transition of code calling methods on `Infallible` after changing `Infallible` to be an alias for `!`, rustc *temporarily* allows such calls.
This will (once again) become an error in the future.

Thanks to never-to-any coercion you can replace method calls on `!` with the use of the `!` variable, or an `as` cast to an explicit type:

```
- x.clone()
+ x
```

```
- result.map(|x| x.convert_error())?;
+ result.map(|x| x as ErrorType)?;
```

[mismatched-lifetime-syntaxes](#mismatched-lifetime-syntaxes)
-------------------------------------------------------------

The `mismatched_lifetime_syntaxes` lint detects when the same
lifetime is referred to by different syntaxes between function
arguments and return values.

The three kinds of syntaxes are:

1. Named lifetimes. These are references (`&'a str`) or paths
   (`Person<'a>`) that use a lifetime with a name, such as
   `'static` or `'a`.
2. Elided lifetimes. These are references with no explicit
   lifetime (`&str`), references using the anonymous lifetime
   (`&'_ str`), and paths using the anonymous lifetime
   (`Person<'_>`).
3. Hidden lifetimes. These are paths that do not contain any
   visual indication that it contains a lifetime (`Person`).

### [Example](#example-63)

```
#![deny(mismatched_lifetime_syntaxes)]

pub fn mixing_named_with_elided(v: &'static u8) -> &u8 {
    v
}

struct Person<'a> {
    name: &'a str,
}

pub fn mixing_hidden_with_elided(v: Person) -> Person<'_> {
    v
}

struct Foo;

impl Foo {
    // Lifetime elision results in the output lifetime becoming
    // `'static`, which is not what was intended.
    pub fn get_mut(&'static self, x: &mut u8) -> &mut u8 {
        unsafe { &mut *(x as *mut _) }
    }
}
```

This will produce:

```
error: eliding a lifetime that's named elsewhere is confusing
 --> lint_example.rs:4:52
  |
4 | pub fn mixing_named_with_elided(v: &'static u8) -> &u8 {
  |                                     -------        ^^^ the same lifetime is elided here
  |                                     |
  |                                     the lifetime is named here
  |
  = help: the same lifetime is referred to in inconsistent ways, making the signature confusing
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(mismatched_lifetime_syntaxes)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: consistently use `'static`
  |
4 | pub fn mixing_named_with_elided(v: &'static u8) -> &'static u8 {
  |                                                     +++++++


error: hiding a lifetime that's elided elsewhere is confusing
  --> lint_example.rs:12:37
   |
12 | pub fn mixing_hidden_with_elided(v: Person) -> Person<'_> {
   |                                     ^^^^^^            ^^ the same lifetime is elided here
   |                                     |
   |                                     the lifetime is hidden here
   |
   = help: the same lifetime is referred to in inconsistent ways, making the signature confusing
help: consistently use `'_`
   |
12 | pub fn mixing_hidden_with_elided(v: Person<'_>) -> Person<'_> {
   |                                           ++++


error: eliding a lifetime that's named elsewhere is confusing
  --> lint_example.rs:21:50
   |
21 |     pub fn get_mut(&'static self, x: &mut u8) -> &mut u8 {
   |                     -------                      ^^^^^^^ the same lifetime is elided here
   |                     |
   |                     the lifetime is named here
   |
   = help: the same lifetime is referred to in inconsistent ways, making the signature confusing
help: consistently use `'static`
   |
21 |     pub fn get_mut(&'static self, x: &mut u8) -> &'static mut u8 {
   |                                                   +++++++
```

### [Explanation](#explanation-63)

Lifetime elision is useful because it frees you from having to
give each lifetime its own name and show the relation of input
and output lifetimes for common cases. However, a lifetime
that uses inconsistent syntax between related arguments and
return values is more confusing.

In certain `unsafe` code, lifetime elision combined with
inconsistent lifetime syntax may result in unsound code.

[misplaced-diagnostic-attributes](#misplaced-diagnostic-attributes)
-------------------------------------------------------------------

The `misplaced_diagnostic_attributes` lint detects wrongly placed diagnostic attributes.

### [Example](#example-64)

```
#[diagnostic::do_not_recommend]
struct NotUserFacing;
```

This will produce:

```
warning: the `diagnostic::do_not_recommend` attribute cannot be used on structs
 --> lint_example.rs:2:3
  |
2 | #[diagnostic::do_not_recommend]
  |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = help: the `diagnostic::do_not_recommend` attribute can only be applied to trait impl blocks
  = note: `#[warn(misplaced_diagnostic_attributes)]` (part of `#[warn(unknown_or_malformed_diagnostic_attributes)]`) on by default
```

### [Explanation](#explanation-64)

It is usually a mistake to specify a diagnostic attribute on an item it is not meant for.
For example, `#[diagnostic::do_not_recommend]` can only be placed on trait implementations,
and does nothing if placed elsewhere. See the [reference](https://doc.rust-lang.org/nightly/reference/attributes/diagnostics.html#the-diagnostic-tool-attribute-namespace) for a list of diagnostic
attributes and their correct positions.

[missing-abi](#missing-abi)
---------------------------

The `missing_abi` lint detects cases where the ABI is omitted from
`extern` declarations.

### [Example](#example-65)

```
#![deny(missing_abi)]

extern fn foo() {}
```

This will produce:

```
error: `extern` declarations without an explicit ABI are deprecated
 --> lint_example.rs:4:1
  |
4 | extern fn foo() {}
  | ^^^^^^ help: explicitly specify the "C" ABI: `extern "C"`
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(missing_abi)]
  |         ^^^^^^^^^^^
```

### [Explanation](#explanation-65)

For historic reasons, Rust implicitly selects `C` as the default ABI for
`extern` declarations. [Other ABIs](https://doc.rust-lang.org/reference/items/external-blocks.html#abi) like `C-unwind` and `system` have
been added since then, and especially with their addition seeing the ABI
easily makes code review easier.

[missing-gpu-kernel-export-name](#missing-gpu-kernel-export-name)
-----------------------------------------------------------------

The `missing_gpu_kernel_export_name` lint detects `gpu-kernel` functions that have a mangled name.

### [Example](#example-66)

```
extern "gpu-kernel" fn kernel() { }
```

This will produce:

```
warning: function with the "gpu-kernel" ABI has a mangled name
 --> t.rs:1:1
  |
1 | extern "gpu-kernel" fn kernel() {}
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = help: use `unsafe(no_mangle)` or `unsafe(export_name = "<name>")`
  = note: mangled names make it hard to find the kernel, this is usually not intended
  = note: `#[warn(missing_gpu_kernel_export_name)]` on by default
```

### [Explanation](#explanation-66)

`gpu-kernel` functions are usually searched by name in the compiled file.
A mangled name is usually unintentional as it would need to be searched by the mangled name.

To use an unmangled name for the kernel, either `no_mangle` or `export_name` can be used.

```
// Can be found by the name "kernel"
#[unsafe(no_mangle)]
extern "gpu-kernel" fn kernel() { }

// Can be found by the name "new_name"
#[unsafe(export_name = "new_name")]
extern "gpu-kernel" fn other_kernel() { }
```

[mixed-script-confusables](#mixed-script-confusables)
-----------------------------------------------------

The `mixed_script_confusables` lint detects visually confusable
characters in identifiers between different [scripts](https://en.wikipedia.org/wiki/Script_(Unicode)).

### [Example](#example-67)

```
// The Japanese katakana character エ can be confused with the Han character 工.
const エ: &'static str = "アイウ";
```

This will produce:

```
warning: the usage of Script Group `Japanese, Katakana` in this crate consists solely of mixed script confusables
 --> lint_example.rs:3:7
  |
3 | const エ: &'static str = "アイウ";
  |       ^^
  |
  = note: the usage includes 'エ' (U+30A8)
  = note: please recheck to make sure their usages are indeed what you want
  = note: `#[warn(mixed_script_confusables)]` on by default
```

### [Explanation](#explanation-67)

This lint warns when characters between different scripts may appear
visually similar, which can cause confusion.

If the crate contains other identifiers in the same script that have
non-confusable characters, then this lint will *not* be issued. For
example, if the example given above has another identifier with
katakana characters (such as `let カタカナ = 123;`), then this indicates
that you are intentionally using katakana, and it will not warn about
it.

Note that the set of confusable characters may change over time.
Beware that if you “forbid” this lint that existing code may fail in
the future.

[named-arguments-used-positionally](#named-arguments-used-positionally)
-----------------------------------------------------------------------

The `named_arguments_used_positionally` lint detects cases where named arguments are only
used positionally in format strings. This usage is valid but potentially very confusing.

### [Example](#example-68)

```
#![deny(named_arguments_used_positionally)]
fn main() {
    let _x = 5;
    println!("{}", _x = 1); // Prints 1, will trigger lint

    println!("{}", _x); // Prints 5, no lint emitted
    println!("{_x}", _x = _x); // Prints 5, no lint emitted
}
```

This will produce:

```
error: named argument `_x` is not used by name
 --> lint_example.rs:4:20
  |
4 |     println!("{}", _x = 1); // Prints 1, will trigger lint
  |               --   ^^ this named argument is referred to by position in formatting string
  |               |
  |               this formatting argument uses named argument `_x` by position
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(named_arguments_used_positionally)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: use the named argument by name to avoid ambiguity
  |
4 |     println!("{_x}", _x = 1); // Prints 1, will trigger lint
  |                ++
```

### [Explanation](#explanation-68)

Rust formatting strings can refer to named arguments by their position, but this usage is
potentially confusing. In particular, readers can incorrectly assume that the declaration
of named arguments is an assignment (which would produce the unit type).
For backwards compatibility, this is not a hard error.

[non-fmt-panic](#non-fmt-panic)
-------------------------------

The lint `non-fmt-panic` has been renamed to [`non-fmt-panics`](#non-fmt-panics).

[non-camel-case-types](#non-camel-case-types)
---------------------------------------------

The `non_camel_case_types` lint detects types, variants, traits and
type parameters that don’t have camel case names.

### [Example](#example-69)

```
struct my_struct;
```

This will produce:

```
warning: type `my_struct` should have an upper camel case name
 --> lint_example.rs:2:8
  |
2 | struct my_struct;
  |        ^^^^^^^^^ help: convert the identifier to upper camel case: `MyStruct`
  |
  = note: `#[warn(non_camel_case_types)]` (part of `#[warn(nonstandard_style)]`) on by default
```

### [Explanation](#explanation-69)

The preferred style for these identifiers is to use “camel case”, such
as `MyStruct`, where the first letter should not be lowercase, and
should not use underscores between letters. Underscores are allowed at
the beginning and end of the identifier, as well as between
non-letters (such as `X86_64`).

[non-contiguous-range-endpoints](#non-contiguous-range-endpoints)
-----------------------------------------------------------------

The `non_contiguous_range_endpoints` lint detects likely off-by-one errors when using
exclusive [range patterns](https://doc.rust-lang.org/nightly/reference/patterns.html#range-patterns).

### [Example](#example-70)

```
let x = 123u32;
match x {
    0..100 => { println!("small"); }
    101..1000 => { println!("large"); }
    _ => { println!("larger"); }
}
```

This will produce:

```
warning: multiple ranges are one apart
 --> lint_example.rs:4:5
  |
4 |     0..100 => { println!("small"); }
  |     ^^^^^^
  |     |
  |     this range doesn't match `100_u32` because `..` is an exclusive range
  |     help: use an inclusive range instead: `0_u32..=100_u32`
5 |     101..1000 => { println!("large"); }
  |     --------- this could appear to continue range `0_u32..100_u32`, but `100_u32` isn't matched by either of them
  |
  = note: `#[warn(non_contiguous_range_endpoints)]` on by default
```

### [Explanation](#explanation-70)

It is likely a mistake to have range patterns in a match expression that miss out a single
number. Check that the beginning and end values are what you expect, and keep in mind that
with `..=` the right bound is inclusive, and with `..` it is exclusive.

[non-fmt-panics](#non-fmt-panics)
---------------------------------

The `non_fmt_panics` lint detects `panic!(..)` invocations where the first
argument is not a formatting string.

### [Example](#example-71)

```
panic!("{}");
panic!(123);
```

This will produce:

```
warning: panic message contains an unused formatting placeholder
 --> lint_example.rs:2:9
  |
2 | panic!("{}");
  |         ^^
  |
  = note: this message is not used as a format string when given without arguments, but will be in Rust 2021
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2021/panic-macro-consistency.html>
  = note: `#[warn(non_fmt_panics)]` (part of `#[warn(rust_2021_compatibility)]`) on by default
help: add the missing argument
  |
2 | panic!("{}", ...);
  |            +++++
help: or add a "{}" format string to use the message literally
  |
2 | panic!("{}", "{}");
  |        +++++


warning: panic message is not a string literal
 --> lint_example.rs:3:8
  |
3 | panic!(123);
  |        ^^^
  |
  = note: this usage of `panic!()` is deprecated; it will be a hard error in Rust 2021
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2021/panic-macro-consistency.html>
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2021/panic-macro-consistency.html>
help: add a "{}" format string to `Display` the message
  |
3 | panic!("{}", 123);
  |        +++++
help: or use std::panic::panic_any instead
  |
3 - panic!(123);
3 + std::panic::panic_any(123);
  |
```

### [Explanation](#explanation-71)

In Rust 2018 and earlier, `panic!(x)` directly uses `x` as the message.
That means that `panic!("{}")` panics with the message `"{}"` instead
of using it as a formatting string, and `panic!(123)` will panic with
an `i32` as message.

Rust 2021 always interprets the first argument as format string.

[non-local-definitions](#non-local-definitions)
-----------------------------------------------

The `non_local_definitions` lint checks for `impl` blocks and `#[macro_export]`
macro inside bodies (functions, enum discriminant, …).

### [Example](#example-72)

```
#![warn(non_local_definitions)]
trait MyTrait {}
struct MyStruct;

fn foo() {
    impl MyTrait for MyStruct {}
}
```

This will produce:

```
warning: non-local `impl` definition, `impl` blocks should be written at the same level as their item
 --> lint_example.rs:7:5
  |
6 | fn foo() {
  | -------- move the `impl` block outside of this function `foo` and up 2 bodies
7 |     impl MyTrait for MyStruct {}
  |     ^^^^^-------^^^^^--------
  |          |           |
  |          |           `MyStruct` is not local
  |          `MyTrait` is not local
  |
  = note: an `impl` is never scoped, even when it is nested inside an item, as it may impact type checking outside of that item, which can be the case if neither the trait or the self type are at the same nesting level as the `impl`
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![warn(non_local_definitions)]
  |         ^^^^^^^^^^^^^^^^^^^^^
```

### [Explanation](#explanation-72)

Creating non-local definitions go against expectation and can create discrepancies
in tooling. It should be avoided. It may become deny-by-default in edition 2024
and higher, see the tracking issue <https://github.com/rust-lang/rust/issues/120363>.

An `impl` definition is non-local if it is nested inside an item and neither
the type nor the trait are at the same nesting level as the `impl` block.

All nested bodies (functions, enum discriminant, array length, consts) (expect for
`const _: Ty = { ... }` in top-level module, which is still undecided) are checked.

[non-shorthand-field-patterns](#non-shorthand-field-patterns)
-------------------------------------------------------------

The `non_shorthand_field_patterns` lint detects using `Struct { x: x }`
instead of `Struct { x }` in a pattern.

### [Example](#example-73)

```
struct Point {
    x: i32,
    y: i32,
}


fn main() {
    let p = Point {
        x: 5,
        y: 5,
    };

    match p {
        Point { x: x, y: y } => (),
    }
}
```

This will produce:

```
warning: the `x:` in this pattern is redundant
  --> lint_example.rs:14:17
   |
14 |         Point { x: x, y: y } => (),
   |                 ^^^^ help: use shorthand field pattern: `x`
   |
   = note: `#[warn(non_shorthand_field_patterns)]` on by default


warning: the `y:` in this pattern is redundant
  --> lint_example.rs:14:23
   |
14 |         Point { x: x, y: y } => (),
   |                       ^^^^ help: use shorthand field pattern: `y`
```

### [Explanation](#explanation-73)

The preferred style is to avoid the repetition of specifying both the
field name and the binding name if both identifiers are the same.

[non-snake-case](#non-snake-case)
---------------------------------

The `non_snake_case` lint detects variables, methods, functions,
lifetime parameters, named fields and modules that don’t have snake case names.

### [Example](#example-74)

```
let MY_VALUE = 5;
```

This will produce:

```
warning: variable `MY_VALUE` should have a snake case name
 --> lint_example.rs:2:5
  |
2 | let MY_VALUE = 5;
  |     ^^^^^^^^ help: convert the identifier to snake case: `my_value`
  |
  = note: `#[warn(non_snake_case)]` (part of `#[warn(nonstandard_style)]`) on by default
```

### [Explanation](#explanation-74)

The preferred style for these identifiers is to use “snake case”,
where all the characters are in lowercase, with words separated with a
single underscore, such as `my_value`.

[non-upper-case-globals](#non-upper-case-globals)
-------------------------------------------------

The `non_upper_case_globals` lint detects static items that don’t have
uppercase identifiers.

### [Example](#example-75)

```
static max_points: i32 = 5;
```

This will produce:

```
warning: static variable `max_points` should have an upper case name
 --> lint_example.rs:2:8
  |
2 | static max_points: i32 = 5;
  |        ^^^^^^^^^^ help: convert the identifier to upper case: `MAX_POINTS`
  |
  = note: `#[warn(non_upper_case_globals)]` (part of `#[warn(nonstandard_style)]`) on by default
```

### [Explanation](#explanation-75)

The preferred style is for static item names to use all uppercase
letters such as `MAX_POINTS`.

[noop-method-call](#noop-method-call)
-------------------------------------

The `noop_method_call` lint detects specific calls to noop methods
such as a calling `<&T as Clone>::clone` where `T: !Clone`.

### [Example](#example-76)

```
#![allow(unused)]
struct Foo;
let foo = &Foo;
let clone: &Foo = foo.clone();
```

This will produce:

```
warning: call to `.clone()` on a reference in this situation does nothing
 --> lint_example.rs:5:22
  |
5 | let clone: &Foo = foo.clone();
  |                      ^^^^^^^^
  |
  = note: the type `Foo` does not implement `Clone`, so calling `clone` on `&Foo` copies the reference, which does not do anything and can be removed
  = note: `#[warn(noop_method_call)]` on by default
help: remove this redundant call
  |
5 - let clone: &Foo = foo.clone();
5 + let clone: &Foo = foo;
  |
help: if you meant to clone `Foo`, implement `Clone` for it
  |
3 + #[derive(Clone)]
4 | struct Foo;
  |
```

### [Explanation](#explanation-76)

Some method calls are noops meaning that they do nothing. Usually such methods
are the result of blanket implementations that happen to create some method invocations
that end up not doing anything. For instance, `Clone` is implemented on all `&T`, but
calling `clone` on a `&T` where `T` does not implement clone, actually doesn’t do anything
as references are copy. This lint detects these calls and warns the user about them.

[opaque-hidden-inferred-bound](#opaque-hidden-inferred-bound)
-------------------------------------------------------------

The `opaque_hidden_inferred_bound` lint detects cases in which nested
`impl Trait` in associated type bounds are not written generally enough
to satisfy the bounds of the associated type.

### [Explanation](#explanation-77)

This functionality was removed in #97346, but then rolled back in #99860
because it caused regressions.

We plan on reintroducing this as a hard error, but in the meantime,
this lint serves to warn and suggest fixes for any use-cases which rely
on this behavior.

### [Example](#example-77)

```
#![feature(type_alias_impl_trait)]

trait Duh {}

impl Duh for i32 {}

trait Trait {
    type Assoc: Duh;
}

impl<F: Duh> Trait for F {
    type Assoc = F;
}

type Tait = impl Sized;

#[define_opaque(Tait)]
fn test() -> impl Trait<Assoc = Tait> {
    42
}

fn main() {}
```

This will produce:

```
warning: opaque type `impl Trait<Assoc = Tait>` does not satisfy its associated type bounds
  --> lint_example.rs:18:25
   |
 8 |     type Assoc: Duh;
   |                 --- this associated type bound is unsatisfied for `Tait`
...
18 | fn test() -> impl Trait<Assoc = Tait> {
   |                         ^^^^^^^^^^^^
   |
   = note: `#[warn(opaque_hidden_inferred_bound)]` on by default
```

In this example, `test` declares that the associated type `Assoc` for
`impl Trait` is `impl Sized`, which does not satisfy the bound `Duh`
on the associated type.

Although the hidden type, `i32` does satisfy this bound, we do not
consider the return type to be well-formed with this lint. It can be
fixed by changing `Tait = impl Sized` into `Tait = impl Sized + Duh`.

[overlapping-patterns](#overlapping-patterns)
---------------------------------------------

The lint `overlapping-patterns` has been renamed to [`overlapping-range-endpoints`](#overlapping-range-endpoints).

[overlapping-range-endpoints](#overlapping-range-endpoints)
-----------------------------------------------------------

The `overlapping_range_endpoints` lint detects `match` arms that have [range patterns](https://doc.rust-lang.org/nightly/reference/patterns.html#range-patterns) that
overlap on their endpoints.

### [Example](#example-78)

```
let x = 123u8;
match x {
    0..=100 => { println!("small"); }
    100..=255 => { println!("large"); }
}
```

This will produce:

```
warning: multiple patterns overlap on their endpoints
 --> lint_example.rs:5:5
  |
4 |     0..=100 => { println!("small"); }
  |     ------- this range overlaps on `100_u8`...
5 |     100..=255 => { println!("large"); }
  |     ^^^^^^^^^ ... with this range
  |
  = note: you likely meant to write mutually exclusive ranges
  = note: `#[warn(overlapping_range_endpoints)]` on by default
```

### [Explanation](#explanation-78)

It is likely a mistake to have range patterns in a match expression that overlap in this
way. Check that the beginning and end values are what you expect, and keep in mind that
with `..=` the left and right bounds are inclusive.

[path-statements](#path-statements)
-----------------------------------

The `path_statements` lint detects path statements with no effect.

### [Example](#example-79)

```
let x = 42;

x;
```

This will produce:

```
warning: path statement with no effect
 --> lint_example.rs:4:1
  |
4 | x;
  | ^^
  |
  = note: `#[warn(path_statements)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-79)

It is usually a mistake to have a statement that has no effect.

[private-bounds](#private-bounds)
---------------------------------

The `private_bounds` lint detects types in a secondary interface of an item,
that are more private than the item itself. Secondary interface of an item consists of
bounds on generic parameters and where clauses, including supertraits for trait items.

### [Example](#example-80)

```
#![allow(unused)]
#![deny(private_bounds)]

struct PrivTy;
pub struct S
    where PrivTy:
{}
fn main() {}
```

This will produce:

```
error: type `PrivTy` is more private than the item `S`
 --> lint_example.rs:5:1
  |
5 | pub struct S
  | ^^^^^^^^^^^^ struct `S` is reachable at visibility `pub`
  |
note: but type `PrivTy` is only usable at visibility `pub(crate)`
 --> lint_example.rs:4:1
  |
4 | struct PrivTy;
  | ^^^^^^^^^^^^^
note: the lint level is defined here
 --> lint_example.rs:2:9
  |
2 | #![deny(private_bounds)]
  |         ^^^^^^^^^^^^^^
```

### [Explanation](#explanation-80)

Having private types or traits in item bounds makes it less clear what interface
the item actually provides.

[private-interfaces](#private-interfaces)
-----------------------------------------

The `private_interfaces` lint detects types in a primary interface of an item,
that are more private than the item itself. Primary interface of an item is all
its interface except for bounds on generic parameters and where clauses.

### [Example](#example-81)

```
#![allow(unused)]
#![deny(private_interfaces)]
struct SemiPriv;

mod m1 {
    struct Priv;
    impl crate::SemiPriv {
        pub fn f(_: Priv) {}
    }
}

fn main() {}
```

This will produce:

```
error: type `Priv` is more private than the item `m1::<impl SemiPriv>::f`
 --> lint_example.rs:8:9
  |
8 |         pub fn f(_: Priv) {}
  |         ^^^^^^^^^^^^^^^^^ associated function `m1::<impl SemiPriv>::f` is reachable at visibility `pub(crate)`
  |
note: but type `Priv` is only usable at visibility `pub(self)`
 --> lint_example.rs:6:5
  |
6 |     struct Priv;
  |     ^^^^^^^^^^^
note: the lint level is defined here
 --> lint_example.rs:2:9
  |
2 | #![deny(private_interfaces)]
  |         ^^^^^^^^^^^^^^^^^^
```

### [Explanation](#explanation-81)

Having something private in primary interface guarantees that
the item will be unusable from outer modules due to type privacy.

[ptr-to-integer-transmute-in-consts](#ptr-to-integer-transmute-in-consts)
-------------------------------------------------------------------------

The `ptr_to_integer_transmute_in_consts` lint detects pointer to integer
transmute in const functions and associated constants.

### [Example](#example-82)

```
const fn foo(ptr: *const u8) -> usize {
   unsafe {
       std::mem::transmute::<*const u8, usize>(ptr)
   }
}
```

This will produce:

```
warning: pointers cannot be transmuted to integers during const eval
 --> lint_example.rs:4:8
  |
4 |        std::mem::transmute::<*const u8, usize>(ptr)
  |        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: at compile-time, pointers do not have an integer value
  = note: avoiding this restriction via `union` or raw pointers leads to compile-time undefined behavior
  = help: for more information, see https://doc.rust-lang.org/std/mem/fn.transmute.html
  = note: `#[warn(ptr_to_integer_transmute_in_consts)]` on by default
```

### [Explanation](#explanation-82)

Transmuting pointers to integers in a `const` context is undefined behavior.
Any attempt to use the resulting integer will abort const-evaluation.

But sometimes the compiler might not emit an error for pointer to integer transmutes
inside const functions and associated consts because they are evaluated only when referenced.
Therefore, this lint serves as an extra layer of defense to prevent any undefined behavior
from compiling without any warnings or errors.

See [std::mem::transmute](https://doc.rust-lang.org/std/mem/fn.transmute.html) in the reference for more details.

[recursion-depth-exceeding-limit](#recursion-depth-exceeding-limit)
-------------------------------------------------------------------

The `recursion_depth_exceeding_limit` lint detects cases where the compiler does not
correctly track the recursion depth in obligation evaluation.

### [Example](#example-83)

```
rustc -Znext-solver example.rs
```

```
#![recursion_limit = "8"]
struct Foo<T> {
   t: T,
   opt_t: Option<T>,
}
fn require_sync<T: Sync>() {}
fn main() {
    require_sync::<Foo<Foo<Foo<Foo<Foo<Foo<()>>>>>>>();
}
```

This will produces:

```
error[E0275]: overflow evaluating the requirement `Foo<Foo<Foo<Foo<Foo<Foo<()>>>>>>: Sync`
 --> example.rs:12:20
  |
  |     require_sync::<Foo<Foo<Foo<Foo<Foo<Foo<()>>>>>>>();
  |                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = help: consider increasing the recursion limit by adding a `#![recursion_limit = "16"]` attribute to your crate
note: required by a bound in `require_sync`
 --> example.rs:9:20
  |
  | fn require_sync<T: Sync>() {}
  |                    ^^^^ required by this bound in `require_sync`
```

### [Explanation](#explanation-83)

The compiler uses a recursion limit in obligation evaluation to avoid hangs.

However, the old trait solver sometimes ignores the recursion depth, whereas
the new solver correctly tracks it. This reveals cases where overflow should
have occurred previously.

This is a [future-incompatible](../index.html#future-incompatible-lints) lint to transition this to a hard error in the future.

[redundant-semicolon](#redundant-semicolon)
-------------------------------------------

The lint `redundant-semicolon` has been renamed to [`redundant-semicolons`](#redundant-semicolons).

[redundant-semicolons](#redundant-semicolons)
---------------------------------------------

The `redundant_semicolons` lint detects unnecessary trailing
semicolons.

### [Example](#example-84)

```
let _ = 123;;
```

This will produce:

```
warning: unnecessary trailing semicolon
 --> lint_example.rs:2:13
  |
2 | let _ = 123;;
  |             ^ help: remove this semicolon
  |
  = note: `#[warn(redundant_semicolons)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-84)

Extra semicolons are not needed, and may be removed to avoid confusion
and visual clutter.

[refining-impl-trait-internal](#refining-impl-trait-internal)
-------------------------------------------------------------

The `refining_impl_trait_internal` lint detects `impl Trait` return
types in method signatures that are refined by a trait implementation,
meaning the implementation adds information about the return type that
is not present in the trait.

### [Example](#example-85)

```
#![deny(refining_impl_trait)]

use std::fmt::Display;

trait AsDisplay {
    fn as_display(&self) -> impl Display;
}

impl<'s> AsDisplay for &'s str {
    fn as_display(&self) -> Self {
        *self
    }
}

fn main() {
    // users can observe that the return type of
    // `<&str as AsDisplay>::as_display()` is `&str`.
    let _x: &str = "".as_display();
}
```

This will produce:

```
error: impl trait in impl method signature does not match trait method signature
  --> lint_example.rs:10:29
   |
 6 |     fn as_display(&self) -> impl Display;
   |                             ------------ return type from trait method defined here
...
10 |     fn as_display(&self) -> Self {
   |                             ^^^^
   |
   = note: add `#[allow(refining_impl_trait)]` if it is intended for this to be part of the public API of this crate
   = note: we are soliciting feedback, see issue #121718 <https://github.com/rust-lang/rust/issues/121718> for more information
note: the lint level is defined here
  --> lint_example.rs:1:9
   |
 1 | #![deny(refining_impl_trait)]
   |         ^^^^^^^^^^^^^^^^^^^
   = note: `#[deny(refining_impl_trait_internal)]` implied by `#[deny(refining_impl_trait)]`
help: replace the return type so that it matches the trait
   |
10 -     fn as_display(&self) -> Self {
10 +     fn as_display(&self) -> impl std::fmt::Display {
   |
```

### [Explanation](#explanation-85)

Callers of methods for types where the implementation is known are
able to observe the types written in the impl signature. This may be
intended behavior, but may also lead to implementation details being
revealed unintentionally. In particular, it may pose a semver hazard
for authors of libraries who do not wish to make stronger guarantees
about the types than what is written in the trait signature.

`refining_impl_trait` is a lint group composed of two lints:

* `refining_impl_trait_reachable`, for refinements that are publically
  reachable outside a crate, and
* `refining_impl_trait_internal`, for refinements that are only visible
  within a crate.

We are seeking feedback on each of these lints; see issue
[#121718](https://github.com/rust-lang/rust/issues/121718) for more
information.

[refining-impl-trait-reachable](#refining-impl-trait-reachable)
---------------------------------------------------------------

The `refining_impl_trait_reachable` lint detects `impl Trait` return
types in method signatures that are refined by a publically reachable
trait implementation, meaning the implementation adds information about
the return type that is not present in the trait.

### [Example](#example-86)

```
#![deny(refining_impl_trait)]

use std::fmt::Display;

pub trait AsDisplay {
    fn as_display(&self) -> impl Display;
}

impl<'s> AsDisplay for &'s str {
    fn as_display(&self) -> Self {
        *self
    }
}

fn main() {
    // users can observe that the return type of
    // `<&str as AsDisplay>::as_display()` is `&str`.
    let _x: &str = "".as_display();
}
```

This will produce:

```
error: impl trait in impl method signature does not match trait method signature
  --> lint_example.rs:10:29
   |
 6 |     fn as_display(&self) -> impl Display;
   |                             ------------ return type from trait method defined here
...
10 |     fn as_display(&self) -> Self {
   |                             ^^^^
   |
   = note: add `#[allow(refining_impl_trait)]` if it is intended for this to be part of the public API of this crate
   = note: we are soliciting feedback, see issue #121718 <https://github.com/rust-lang/rust/issues/121718> for more information
note: the lint level is defined here
  --> lint_example.rs:1:9
   |
 1 | #![deny(refining_impl_trait)]
   |         ^^^^^^^^^^^^^^^^^^^
   = note: `#[deny(refining_impl_trait_reachable)]` implied by `#[deny(refining_impl_trait)]`
help: replace the return type so that it matches the trait
   |
10 -     fn as_display(&self) -> Self {
10 +     fn as_display(&self) -> impl std::fmt::Display {
   |
```

### [Explanation](#explanation-86)

Callers of methods for types where the implementation is known are
able to observe the types written in the impl signature. This may be
intended behavior, but may also lead to implementation details being
revealed unintentionally. In particular, it may pose a semver hazard
for authors of libraries who do not wish to make stronger guarantees
about the types than what is written in the trait signature.

`refining_impl_trait` is a lint group composed of two lints:

* `refining_impl_trait_reachable`, for refinements that are publically
  reachable outside a crate, and
* `refining_impl_trait_internal`, for refinements that are only visible
  within a crate.

We are seeking feedback on each of these lints; see issue
[#121718](https://github.com/rust-lang/rust/issues/121718) for more
information.

[renamed-and-removed-lints](#renamed-and-removed-lints)
-------------------------------------------------------

The `renamed_and_removed_lints` lint detects lints that have been
renamed or removed.

### [Example](#example-87)

```
#![deny(raw_pointer_derive)]
```

This will produce:

```
warning: lint `raw_pointer_derive` has been removed: using derive with raw pointers is ok
 --> lint_example.rs:1:9
  |
1 | #![deny(raw_pointer_derive)]
  |         ^^^^^^^^^^^^^^^^^^
  |
  = note: `#[warn(renamed_and_removed_lints)]` on by default
```

### [Explanation](#explanation-87)

To fix this, either remove the lint or use the new name. This can help
avoid confusion about lints that are no longer valid, and help
maintain consistency for renamed lints.

[repeated-reprs](#repeated-reprs)
---------------------------------

The `repeated_reprs` lint detects when the same representation is
specified more than once in a `#[repr(..)]` attribute.

### [Example](#example-88)

```
#[repr(C)]
#[repr(C)]
enum Foo { A }
```

This will produce:

```
warning: `#[repr(..)]` attribute is specified more than once
 --> lint_example.rs:2:8
  |
2 | #[repr(C)]
  |        ^
3 | #[repr(C)]
  |        ^
  |
  = note: for consistency, only specify the representation once
  = note: `#[warn(repeated_reprs)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-88)

While some representations may be specified more than once, the compiler
will reject repeated uses of some others. For consistency, prefer to
only specify the representation once.

[repr-c-enums-larger-than-int](#repr-c-enums-larger-than-int)
-------------------------------------------------------------

The `repr_c_enums_larger_than_int` lint detects `repr(C)` enums with discriminant
values that do not fit into a C `int` or `unsigned int`.

### [Example](#example-89)

```
#[repr(C)]
enum E {
    V = 9223372036854775807, // i64::MAX
}
```

This will produce:

```
error: `repr(C)` enum discriminant does not fit into C `int` nor into C `unsigned int`
  --> $DIR/repr-c-big-discriminant1.rs:16:5
   |
LL |     A = 9223372036854775807, // i64::MAX
   |     ^
   |
   = note: `repr(C)` enums with big discriminants are non-portable, and their size in Rust might not match their size in C
   = help: use `repr($int_ty)` instead to explicitly set the size of this enum
```

### [Explanation](#explanation-89)

In C, enums with discriminants that do not all fit into an `int` or all fit into an
`unsigned int` are a portability hazard: such enums are only permitted since C23, and not
supported e.g. by MSVC.

Furthermore, Rust interprets the discriminant values of `repr(C)` enums as expressions of
type `isize`. This makes it impossible to implement the C23 behavior of enums where the enum
discriminants have no predefined type and instead the enum uses a type large enough to hold
all discriminants.

Therefore, `repr(C)` enums in Rust require that either all discriminants to fit into a C
`int` or they all fit into an `unsigned int`.

[rtsan-nonblocking-async](#rtsan-nonblocking-async)
---------------------------------------------------

The `rtsan_nonblocking_async` lint detects incompatible use of
[`#[sanitize(realtime = "nonblocking")]`](https://doc.rust-lang.org/nightly/unstable-book/language-features/no-sanitize.html) on async functions.

### [Example](#example-90)

```
#![feature(sanitize)]

#[sanitize(realtime = "nonblocking")]
async fn x() {}

fn main() {
    x();
}
```

This will produce:

```
warning: the async executor can run blocking code, without realtime sanitizer catching it
 --> lint_example.rs:3:1
  |
3 | #[sanitize(realtime = "nonblocking")]
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: `#[warn(rtsan_nonblocking_async)]` on by default
```

### [Explanation](#explanation-90)

The sanitizer only considers the async function body nonblocking. The executor, which runs on
every `.await` point can run non-realtime code, without the sanitizer catching it.

[self-constructor-from-outer-item](#self-constructor-from-outer-item)
---------------------------------------------------------------------

The `self_constructor_from_outer_item` lint detects cases where the `Self` constructor
was silently allowed due to a bug in the resolver, and which may produce surprising
and unintended behavior.

Using a `Self` type alias from an outer item was never intended, but was silently allowed.
This is deprecated – and is a hard error when the `Self` type alias references generics
that are not in scope.

### [Example](#example-91)

```
#![deny(self_constructor_from_outer_item)]

struct S0(usize);

impl S0 {
    fn foo() {
        const C: S0 = Self(0);
        fn bar() -> S0 {
            Self(0)
        }
    }
}
```

This will produce:

```
error: can't reference `Self` constructor from outer item
 --> lint_example.rs:8:23
  |
6 | impl S0 {
  | ------- the inner item doesn't inherit generics from this impl, so `Self` is invalid to reference
7 |     fn foo() {
8 |         const C: S0 = Self(0);
  |               -       ^^^^ help: replace `Self` with the actual type: `S0`
  |               |
  |               `Self` used in this inner item
  |
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #124186 <https://github.com/rust-lang/rust/issues/124186>
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(self_constructor_from_outer_item)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


error: can't reference `Self` constructor from outer item
  --> lint_example.rs:10:13
   |
 6 | impl S0 {
   | ------- the inner item doesn't inherit generics from this impl, so `Self` is invalid to reference
...
 9 |         fn bar() -> S0 {
   |            --- `Self` used in this inner item
10 |             Self(0)
   |             ^^^^ help: replace `Self` with the actual type: `S0`
   |
   = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
   = note: for more information, see issue #124186 <https://github.com/rust-lang/rust/issues/124186>
```

### [Explanation](#explanation-91)

The `Self` type alias should not be reachable because nested items are not associated with
the scope of the parameters from the parent item.

[semicolon-in-expressions-from-non-local-macros](#semicolon-in-expressions-from-non-local-macros)
-------------------------------------------------------------------------------------------------

The `semicolon_in_expressions_from_non_local_macros` lint detects trailing semicolons in
macro bodies when the macro is invoked in expression position. This was previously accepted,
but is being phased out. This is similar to the `semicolon_in_expressions_from_macros` lint,
but applies to macros expanded from a different crate.

### [Example](#example-92)

```
fn main() {
    let val = match true {
        true => false,
        _ => example_separate_crate::foo!()
    };
}
```

where the crate `example-separate-crate` contains:

```
#[macro_export]
macro_rules! foo {
    () => { true; }
}
```

produces:

```
warning: trailing semicolon in macro used in expression position
 --> src/main.rs:4:14
  |
4 |         _ => example_separate_crate::foo!()
  |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #79813 <https://github.com/rust-lang/rust/issues/79813>
  = note: `#[warn(semicolon_in_expressions_from_non_local_macros)]` (part of `#[warn(future_incompatible)]`) on by default
  = note: this warning originates in the macro `example_separate_crate::foo` (in Nightly builds, run with -Z macro-backtrace for more info)
```

### [Explanation](#explanation-92)

Previous, Rust ignored trailing semicolon in a macro
body when a macro was invoked in expression position.
However, this makes the treatment of semicolons in the language
inconsistent, and could lead to unexpected runtime behavior
in some circumstances (e.g. if the macro author expects
a value to be dropped).

This is a [future-incompatible](../index.html#future-incompatible-lints) lint to transition this
to a hard error in the future. See [issue #79813](https://github.com/rust-lang/rust/issues/79813) for more details.

[special-module-name](#special-module-name)
-------------------------------------------

The `special_module_name` lint detects module
declarations for files that have a special meaning.

### [Example](#example-93)

```
mod lib;

fn main() {
    lib::run();
}
```

This will produce:

```
warning: found module declaration for lib.rs
 --> lint_example.rs:1:1
  |
1 | mod lib;
  | ^^^^^^^^
  |
  = note: lib.rs is the root of this crate's library target
  = help: to refer to it from other targets, use the library's name as the path
  = note: `#[warn(special_module_name)]` on by default
```

### [Explanation](#explanation-93)

Cargo recognizes `lib.rs` and `main.rs` as the root of a
library or binary crate, so declaring them as modules
will lead to miscompilation of the crate unless configured
explicitly.

To access a library from a binary target within the same crate,
use `your_crate_name::` as the path instead of `lib::`:

```
// bar/src/lib.rs
fn run() {
    // ...
}

// bar/src/main.rs
fn main() {
    bar::run();
}
```

Binary targets cannot be used as libraries and so declaring
one as a module is not allowed.

[stable-features](#stable-features)
-----------------------------------

The `stable_features` lint detects a [`feature` attribute](https://doc.rust-lang.org/nightly/unstable-book/) that
has since been made stable.

### [Example](#example-94)

```
#![feature(test_accepted_feature)]
fn main() {}
```

This will produce:

```
warning: the feature `test_accepted_feature` has been stable since 1.0.0 and no longer requires an attribute to enable
 --> lint_example.rs:1:12
  |
1 | #![feature(test_accepted_feature)]
  |            ^^^^^^^^^^^^^^^^^^^^^
  |
  = note: `#[warn(stable_features)]` on by default
```

### [Explanation](#explanation-94)

When a feature is stabilized, it is no longer necessary to include a
`#![feature]` attribute for it. To fix, simply remove the
`#![feature]` attribute.

[static-mut-ref](#static-mut-ref)
---------------------------------

The lint `static-mut-ref` has been renamed to [`static-mut-refs`](#static-mut-refs).

[static-mut-refs](#static-mut-refs)
-----------------------------------

The `static_mut_refs` lint checks for shared or mutable references
of mutable static inside `unsafe` blocks and `unsafe` functions.

### [Example](#example-95)

```
fn main() {
    static mut X: i32 = 23;
    static mut Y: i32 = 24;

    unsafe {
        let y = &X;
        let ref x = X;
        let (x, y) = (&X, &Y);
        foo(&X);
    }
}

unsafe fn _foo() {
    static mut X: i32 = 23;
    static mut Y: i32 = 24;

    let y = &X;
    let ref x = X;
    let (x, y) = (&X, &Y);
    foo(&X);
}

fn foo<'a>(_x: &'a i32) {}
```

This will produce:

```
warning: creating a shared reference to mutable static
 --> lint_example.rs:6:17
  |
6 |         let y = &X;
  |                 ^^ shared reference to mutable static
  |
  = note: shared references to mutable statics are dangerous; it's undefined behavior if the static is mutated or if a mutable reference is created for it while the shared reference lives
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/static-mut-references.html>
  = note: `#[warn(static_mut_refs)]` (part of `#[warn(rust_2024_compatibility)]`) on by default
help: use `&raw const` instead to create a raw pointer
  |
6 |         let y = &raw const X;
  |                  +++++++++


warning: creating a shared reference to mutable static
 --> lint_example.rs:7:21
  |
7 |         let ref x = X;
  |                     ^ shared reference to mutable static
  |
  = note: shared references to mutable statics are dangerous; it's undefined behavior if the static is mutated or if a mutable reference is created for it while the shared reference lives
  = help: use a type that relies on "interior mutability" instead; to read more on this, visit <https://doc.rust-lang.org/reference/interior-mutability.html>
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/static-mut-references.html>


warning: creating a shared reference to mutable static
 --> lint_example.rs:8:23
  |
8 |         let (x, y) = (&X, &Y);
  |                       ^^ shared reference to mutable static
  |
  = note: shared references to mutable statics are dangerous; it's undefined behavior if the static is mutated or if a mutable reference is created for it while the shared reference lives
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/static-mut-references.html>
help: use `&raw const` instead to create a raw pointer
  |
8 |         let (x, y) = (&raw const X, &Y);
  |                        +++++++++


warning: creating a shared reference to mutable static
 --> lint_example.rs:8:27
  |
8 |         let (x, y) = (&X, &Y);
  |                           ^^ shared reference to mutable static
  |
  = note: shared references to mutable statics are dangerous; it's undefined behavior if the static is mutated or if a mutable reference is created for it while the shared reference lives
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/static-mut-references.html>
help: use `&raw const` instead to create a raw pointer
  |
8 |         let (x, y) = (&X, &raw const Y);
  |                            +++++++++


warning: creating a shared reference to mutable static
 --> lint_example.rs:9:13
  |
9 |         foo(&X);
  |             ^^ shared reference to mutable static
  |
  = note: shared references to mutable statics are dangerous; it's undefined behavior if the static is mutated or if a mutable reference is created for it while the shared reference lives
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/static-mut-references.html>
help: use `&raw const` instead to create a raw pointer
  |
9 |         foo(&raw const X);
  |              +++++++++


warning: creating a shared reference to mutable static
  --> lint_example.rs:17:13
   |
17 |     let y = &X;
   |             ^^ shared reference to mutable static
   |
   = note: shared references to mutable statics are dangerous; it's undefined behavior if the static is mutated or if a mutable reference is created for it while the shared reference lives
   = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/static-mut-references.html>
help: use `&raw const` instead to create a raw pointer
   |
17 |     let y = &raw const X;
   |              +++++++++


warning: creating a shared reference to mutable static
  --> lint_example.rs:18:17
   |
18 |     let ref x = X;
   |                 ^ shared reference to mutable static
   |
   = note: shared references to mutable statics are dangerous; it's undefined behavior if the static is mutated or if a mutable reference is created for it while the shared reference lives
   = help: use a type that relies on "interior mutability" instead; to read more on this, visit <https://doc.rust-lang.org/reference/interior-mutability.html>
   = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/static-mut-references.html>


warning: creating a shared reference to mutable static
  --> lint_example.rs:19:19
   |
19 |     let (x, y) = (&X, &Y);
   |                   ^^ shared reference to mutable static
   |
   = note: shared references to mutable statics are dangerous; it's undefined behavior if the static is mutated or if a mutable reference is created for it while the shared reference lives
   = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/static-mut-references.html>
help: use `&raw const` instead to create a raw pointer
   |
19 |     let (x, y) = (&raw const X, &Y);
   |                    +++++++++


warning: creating a shared reference to mutable static
  --> lint_example.rs:19:23
   |
19 |     let (x, y) = (&X, &Y);
   |                       ^^ shared reference to mutable static
   |
   = note: shared references to mutable statics are dangerous; it's undefined behavior if the static is mutated or if a mutable reference is created for it while the shared reference lives
   = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/static-mut-references.html>
help: use `&raw const` instead to create a raw pointer
   |
19 |     let (x, y) = (&X, &raw const Y);
   |                        +++++++++


warning: creating a shared reference to mutable static
  --> lint_example.rs:20:9
   |
20 |     foo(&X);
   |         ^^ shared reference to mutable static
   |
   = note: shared references to mutable statics are dangerous; it's undefined behavior if the static is mutated or if a mutable reference is created for it while the shared reference lives
   = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/static-mut-references.html>
help: use `&raw const` instead to create a raw pointer
   |
20 |     foo(&raw const X);
   |          +++++++++
```

### [Explanation](#explanation-95)

Shared or mutable references of mutable static are almost always a mistake and
can lead to undefined behavior and various other problems in your code.

This lint is “warn” by default on editions up to 2021, in 2024 is “deny”.

[suspicious-double-ref-op](#suspicious-double-ref-op)
-----------------------------------------------------

The `suspicious_double_ref_op` lint checks for usage of `.clone()`/`.borrow()`/`.deref()`
on an `&&T` when `T: !Deref/Borrow/Clone`, which means the call will return the inner `&T`,
instead of performing the operation on the underlying `T` and can be confusing.

### [Example](#example-96)

```
#![allow(unused)]
struct Foo;
let foo = &&Foo;
let clone: &Foo = foo.clone();
```

This will produce:

```
warning: using `.clone()` on a double reference, which returns `&Foo` instead of cloning the inner type
 --> lint_example.rs:5:22
  |
5 | let clone: &Foo = foo.clone();
  |                      ^^^^^^^^
  |
  = note: `#[warn(suspicious_double_ref_op)]` on by default
```

### [Explanation](#explanation-96)

Since `Foo` doesn’t implement `Clone`, running `.clone()` only dereferences the double
reference, instead of cloning the inner type which should be what was intended.

[suspicious-runtime-symbol-definitions](#suspicious-runtime-symbol-definitions)
-------------------------------------------------------------------------------

The `suspicious_runtime_symbol_definitions` lint checks the signature of items whose
symbol name is a runtime symbol expected by `core` or `std`.

### [Example](#example-97)

```
#[unsafe(no_mangle)]
pub extern "C" fn strlen(ptr: *mut f32) -> usize { 0 }
// suspicious definition of the `strlen` function
// `ptr` should be `*const std::ffi::c_char`
```

This will produce:

```
warning: suspicious definition of the runtime `strlen` symbol used by the standard library
 --> lint_example.rs:3:1
  |
3 | pub extern "C" fn strlen(ptr: *mut f32) -> usize { 0 }
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: expected `unsafe extern "C" fn(*const i8) -> usize` (for the current target)
          found    `extern "C" fn(*mut f32) -> usize`
  = help: either fix the signature or remove any attributes like `#[unsafe(no_mangle)]`, `#[unsafe(export_name = "strlen")]`, or `#[link_name = "strlen"]`
  = help: allow this lint if the signature is compatible
  = note: `#[warn(suspicious_runtime_symbol_definitions)]` on by default
```

### [Explanation](#explanation-97)

Up-most care is required when defining runtime symbols assumed and
used by the standard library. They must follow the C specification, not use any
standard-library facility or undefined behavior may occur.

The symbols currently checked are `memcpy`, `memmove`, `memset`, `memcmp`,
`bcmp`, `strlen`, as well as the following POSIX symbols: `open`, `read`, `write`
`close`, `malloc`, `realloc`, `free` and `exit`.

[tail-call-track-caller](#tail-call-track-caller)
-------------------------------------------------

The `tail_call_track_caller` lint detects usage of `become` attempting to tail call
a function marked with `#[track_caller]`.

### [Example](#example-98)

```
#![feature(explicit_tail_calls)]
#![expect(incomplete_features)]

#[track_caller]
fn f() {}

fn g() {
    become f();
}

g();
```

This will produce:

```
warning: tail calling a function marked with `#[track_caller]` has no special effect
 --> lint_example.rs:9:12
  |
9 |     become f();
  |            ^^^
  |
  = note: `#[warn(tail_call_track_caller)]` on by default
```

### [Explanation](#explanation-98)

Due to implementation details of tail calls and `#[track_caller]` attribute, calls to
functions marked with `#[track_caller]` cannot become tail calls. As such using `become`
is no different than a normal call (except for changes in drop order).

[trivial-bounds](#trivial-bounds)
---------------------------------

The `trivial_bounds` lint detects trait bounds that don’t depend on
any type parameters.

### [Example](#example-99)

```
#![feature(trivial_bounds)]
pub struct A where i32: Copy;
```

This will produce:

```
warning: trait bound i32: Copy does not depend on any type or lifetime parameters
 --> lint_example.rs:3:25
  |
3 | pub struct A where i32: Copy;
  |                         ^^^^
  |
  = note: `#[warn(trivial_bounds)]` on by default
```

### [Explanation](#explanation-99)

Usually you would not write a trait bound that you know is always
true, or never true. However, when using macros, the macro may not
know whether or not the constraint would hold or not at the time when
generating the code. Currently, the compiler does not alert you if the
constraint is always true, and generates an error if it is never true.
The `trivial_bounds` feature changes this to be a warning in both
cases, giving macros more freedom and flexibility to generate code,
while still providing a signal when writing non-macro code that
something is amiss.

See [RFC 2056](https://rust-lang.github.io/rfcs/2056-allow-trivial-where-clause-constraints.html) for more details. This feature is currently only
available on the nightly channel, see [tracking issue #48214](https://github.com/rust-lang/rust/issues/48214).

[type-alias-bounds](#type-alias-bounds)
---------------------------------------

The `type_alias_bounds` lint detects bounds in type aliases.

### [Example](#example-100)

```
type SendVec<T: Send> = Vec<T>;
```

This will produce:

```
warning: bounds on generic parameters in type aliases are not enforced
 --> lint_example.rs:2:17
  |
2 | type SendVec<T: Send> = Vec<T>;
  |                 ^^^^ will not be checked at usage sites of the type alias
  |
  = note: this is a known limitation of the type checker that may be lifted in a future edition.
          see issue #112792 <https://github.com/rust-lang/rust/issues/112792> for more information
  = help: add `#![feature(checked_type_aliases)]` to the crate attributes to enable the desired semantics
  = note: `#[warn(type_alias_bounds)]` on by default
help: remove this bound
  |
2 - type SendVec<T: Send> = Vec<T>;
2 + type SendVec<T> = Vec<T>;
  |
```

### [Explanation](#explanation-100)

Trait and lifetime bounds on generic parameters and in where clauses of
type aliases are not checked at usage sites of the type alias. Moreover,
they are not thoroughly checked for correctness at their definition site
either similar to the aliased type.

This is a known limitation of the type checker that may be lifted in a
future edition. Permitting such bounds in light of this was unintentional.

While these bounds may have secondary effects such as enabling the use of
“shorthand” associated type paths[1](#footnote-1) and affecting the default trait
object lifetime[2](#footnote-2) of trait object types passed to the type alias, this
should not have been allowed until the aforementioned restrictions of the
type checker have been lifted.

Using such bounds is highly discouraged as they are actively misleading.

[tyvar-behind-raw-pointer](#tyvar-behind-raw-pointer)
-----------------------------------------------------

The `tyvar_behind_raw_pointer` lint detects raw pointer to an
inference variable.

### [Example](#example-101)

```
// edition 2015
let data = std::ptr::null();
let _ = &data as *const *const ();

if data.is_null() {}
```

This will produce:

```
warning: type annotations needed
 --> lint_example.rs:6:9
  |
6 | if data.is_null() {}
  |         ^^^^^^^
  |
  = warning: this is accepted in the current edition (Rust 2015) but is a hard error in Rust 2018!
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2018/tyvar-behind-raw-pointer.html>
  = note: `#[warn(tyvar_behind_raw_pointer)]` (part of `#[warn(rust_2018_compatibility)]`) on by default
```

### [Explanation](#explanation-101)

This kind of inference was previously allowed, but with the future
arrival of [arbitrary self types](https://github.com/rust-lang/rust/issues/44874), this can introduce ambiguity. To
resolve this, use an explicit type instead of relying on type
inference.

This is a [future-incompatible](../index.html#future-incompatible-lints) lint to transition this to a hard
error in the 2018 edition. See [issue #46906](https://github.com/rust-lang/rust/issues/46906) for more details. This
is currently a hard-error on the 2018 edition, and is “warn” by
default in the 2015 edition.

[uncommon-codepoints](#uncommon-codepoints)
-------------------------------------------

The `uncommon_codepoints` lint detects uncommon Unicode codepoints in
identifiers.

### [Example](#example-102)

```
#![allow(unused)]
const µ: f64 = 0.000001;
```

This will produce:

```
warning: identifier contains a non normalized (NFKC) character: 'µ'
 --> lint_example.rs:3:7
  |
3 | const µ: f64 = 0.000001;
  |       ^
  |
  = note: this character is included in the Not_NFKC Unicode general security profile
  = note: `#[warn(uncommon_codepoints)]` on by default
```

### [Explanation](#explanation-102)

This lint warns about using characters which are not commonly used, and may
cause visual confusion.

This lint is triggered by identifiers that contain a codepoint that is
not part of the set of “Allowed” codepoints as described by [Unicode®
Technical Standard #39 Unicode Security Mechanisms Section 3.1 General
Security Profile for Identifiers](https://www.unicode.org/reports/tr39/#General_Security_Profile).

Note that the set of uncommon codepoints may change over time. Beware
that if you “forbid” this lint that existing code may fail in the
future.

[unconditional-recursion](#unconditional-recursion)
---------------------------------------------------

The `unconditional_recursion` lint detects functions that cannot
return without calling themselves.

### [Example](#example-103)

```
fn foo() {
    foo();
}
```

This will produce:

```
warning: function cannot return without recursing
 --> lint_example.rs:2:1
  |
2 | fn foo() {
  | ^^^^^^^^ cannot return without recursing
3 |     foo();
  |     ----- recursive call site
  |
  = help: a `loop` may express intention better if this is on purpose
  = note: `#[warn(unconditional_recursion)]` on by default
```

### [Explanation](#explanation-103)

It is usually a mistake to have a recursive call that does not have
some condition to cause it to terminate. If you really intend to have
an infinite loop, using a `loop` expression is recommended.

[uncovered-param-in-projection](#uncovered-param-in-projection)
---------------------------------------------------------------

The `uncovered_param_in_projection` lint detects a violation of one of Rust’s orphan rules for
foreign trait implementations that concerns the use of type parameters inside trait associated
type paths (“projections”) whose output may not be a local type that is mistakenly considered
to “cover” said parameters which is **unsound** and which may be rejected by a future version
of the compiler.

Originally reported in [#99554](https://github.com/rust-lang/rust/issues/99554).

### [Example](#example-104)

```
// dependency.rs
#![crate_type = "lib"]

pub trait Trait<T, U> {}
```

```
// dependent.rs
trait Identity {
    type Output;
}

impl<T> Identity for T {
    type Output = T;
}

struct Local;

impl<T> dependency::Trait<Local, T> for <T as Identity>::Output {}

fn main() {}
```

This will produce:

```
warning[E0210]: type parameter `T` must be covered by another type when it appears before the first local type (`Local`)
  --> dependent.rs:11:6
   |
11 | impl<T> dependency::Trait<Local, T> for <T as Identity>::Output {}
   |      ^ type parameter `T` must be covered by another type when it appears before the first local type (`Local`)
   |
   = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
   = note: for more information, see issue #124559 <https://github.com/rust-lang/rust/issues/124559>
   = note: implementing a foreign trait is only possible if at least one of the types for which it is implemented is local, and no uncovered type parameters appear before that first local type
   = note: in this case, 'before' refers to the following order: `impl<..> ForeignTrait<T1, ..., Tn> for T0`, where `T0` is the first and `Tn` is the last
   = note: `#[warn(uncovered_param_in_projection)]` on by default
```

### [Explanation](#explanation-104)

FIXME(fmease): Write explainer.

[unexpected-cfgs](#unexpected-cfgs)
-----------------------------------

The `unexpected_cfgs` lint detects unexpected conditional compilation conditions.

### [Example](#example-105)

```
rustc --check-cfg 'cfg()'
```

```
#[cfg(widnows)]
fn foo() {}
```

This will produce:

```
warning: unexpected `cfg` condition name: `widnows`
 --> lint_example.rs:1:7
  |
1 | #[cfg(widnows)]
  |       ^^^^^^^
  |
  = note: `#[warn(unexpected_cfgs)]` on by default
```

### [Explanation](#explanation-105)

This lint is only active when [`--check-cfg`](https://doc.rust-lang.org/nightly/rustc/check-cfg.html) arguments are being
passed to the compiler and triggers whenever an unexpected condition name or value is
used.

See the [Checking Conditional Configurations](https://doc.rust-lang.org/nightly/rustc/check-cfg.html) section for more
details.

See the [Cargo Specifics](https://doc.rust-lang.org/nightly/rustc/check-cfg/cargo-specifics.html#check-cfg-in-lintsrust-table) section for configuring this lint in
`Cargo.toml`.

[unfulfilled-lint-expectations](#unfulfilled-lint-expectations)
---------------------------------------------------------------

The `unfulfilled_lint_expectations` lint detects when a lint expectation is
unfulfilled.

### [Example](#example-106)

```
#[expect(unused_variables)]
let x = 10;
println!("{}", x);
```

This will produce:

```
warning: this lint expectation is unfulfilled
 --> lint_example.rs:2:10
  |
2 | #[expect(unused_variables)]
  |          ^^^^^^^^^^^^^^^^
  |
  = note: `#[warn(unfulfilled_lint_expectations)]` on by default
```

### [Explanation](#explanation-106)

The `#[expect]` attribute can be used to create a lint expectation. The
expectation is fulfilled, if a `#[warn]` attribute at the same location
would result in a lint emission. If the expectation is unfulfilled,
because no lint was emitted, this lint will be emitted on the attribute.

[ungated-async-fn-track-caller](#ungated-async-fn-track-caller)
---------------------------------------------------------------

The `ungated_async_fn_track_caller` lint warns when the
`#[track_caller]` attribute is used on an async function
without enabling the corresponding unstable feature flag.

### [Example](#example-107)

```
#[track_caller]
async fn foo() {}
```

This will produce:

```
warning: `#[track_caller]` on async functions is a no-op
 --> lint_example.rs:2:1
  |
2 | #[track_caller]
  | ^^^^^^^^^^^^^^^
3 | async fn foo() {}
  | ----------------- this function will not propagate the caller location
  |
  = note: see issue #110011 <https://github.com/rust-lang/rust/issues/110011> for more information
  = help: add `#![feature(async_fn_track_caller)]` to the crate attributes to enable
  = note: this compiler was built on 2026-11-09; consider upgrading it if it is out of date
  = note: `#[warn(ungated_async_fn_track_caller)]` on by default
```

### [Explanation](#explanation-107)

The attribute must be used in conjunction with the
[`async_fn_track_caller` feature flag](https://doc.rust-lang.org/beta/unstable-book/language-features/async-fn-track-caller.html). Otherwise, the `#[track_caller]`
annotation will function as a no-op.

[unknown-diagnostic-attributes](#unknown-diagnostic-attributes)
---------------------------------------------------------------

The `unknown_diagnostic_attributes` lint detects unknown diagnostic attributes.

### [Example](#example-108)

```
#[diagnostic::does_not_exist]
struct Thing;
```

This will produce:

```
warning: unknown diagnostic attribute
 --> lint_example.rs:2:15
  |
2 | #[diagnostic::does_not_exist]
  |               ^^^^^^^^^^^^^^
  |
  = note: `#[warn(unknown_diagnostic_attributes)]` (part of `#[warn(unknown_or_malformed_diagnostic_attributes)]`) on by default
```

### [Explanation](#explanation-108)

It is usually a mistake to specify a diagnostic attribute that does not exist. Check the
spelling, and check the diagnostic attribute listing for the correct name. Also consider if
you are using an old version of the compiler and the attribute is only available in a newer
version. See the [reference](https://doc.rust-lang.org/nightly/reference/attributes/diagnostics.html#the-diagnostic-tool-attribute-namespace) for the list of diagnostic attributes.

[unknown-lints](#unknown-lints)
-------------------------------

The `unknown_lints` lint detects unrecognized lint attributes.

### [Example](#example-109)

```
#![allow(not_a_real_lint)]
```

This will produce:

```
warning: unknown lint: `not_a_real_lint`
 --> lint_example.rs:1:10
  |
1 | #![allow(not_a_real_lint)]
  |          ^^^^^^^^^^^^^^^
  |
  = note: `#[warn(unknown_lints)]` on by default
```

### [Explanation](#explanation-109)

It is usually a mistake to specify a lint that does not exist. Check
the spelling, and check the lint listing for the correct name. Also
consider if you are using an old version of the compiler, and the lint
is only available in a newer version.

[unnameable-test-items](#unnameable-test-items)
-----------------------------------------------

The `unnameable_test_items` lint detects [`#[test]`](https://doc.rust-lang.org/reference/attributes/testing.html#the-test-attribute) functions
that are not able to be run by the test harness because they are in a
position where they are not nameable.

### [Example](#example-110)

```
fn main() {
    #[test]
    fn foo() {
        // This test will not fail because it does not run.
        assert_eq!(1, 2);
    }
}
```

This will produce:

```
warning: cannot test inner items
 --> lint_example.rs:2:5
  |
2 |     #[test]
  |     ^^^^^^^
  |
  = note: `#[warn(unnameable_test_items)]` on by default
```

### [Explanation](#explanation-110)

In order for the test harness to run a test, the test function must be
located in a position where it can be accessed from the crate root.
This generally means it must be defined in a module, and not anywhere
else such as inside another function. The compiler previously allowed
this without an error, so a lint was added as an alert that a test is
not being used. Whether or not this should be allowed has not yet been
decided, see [RFC 2471](https://github.com/rust-lang/rfcs/pull/2471#issuecomment-397414443) and [issue #36629](https://github.com/rust-lang/rust/issues/36629).

[unnecessary-transmutes](#unnecessary-transmutes)
-------------------------------------------------

The `unnecessary_transmutes` lint detects transmutations that have safer alternatives.

### [Example](#example-111)

```
fn bytes_at_home(x: [u8; 4]) -> u32 {
  unsafe { std::mem::transmute(x) }
}
```

This will produce:

```
warning: unnecessary transmute
 --> lint_example.rs:3:12
  |
3 |   unsafe { std::mem::transmute(x) }
  |            ^^^^^^^^^^^^^^^^^^^^^^
  |
  = help: there's also `from_le_bytes` and `from_be_bytes` if you expect a particular byte order
  = note: `#[warn(unnecessary_transmutes)]` on by default
help: replace this with
  |
3 -   unsafe { std::mem::transmute(x) }
3 +   unsafe { u32::from_ne_bytes(x) }
  |
```

### [Explanation](#explanation-111)

Using an explicit method is preferable over calls to
[`transmute`](https://doc.rust-lang.org/std/mem/fn.transmute.html) as
they more clearly communicate the intent, are easier to review, and
are less likely to accidentally result in unsoundness.

[unpredictable-function-pointer-comparisons](#unpredictable-function-pointer-comparisons)
-----------------------------------------------------------------------------------------

The `unpredictable_function_pointer_comparisons` lint checks comparison
of function pointer as the operands.

### [Example](#example-112)

```
fn a() {}
fn b() {}

let f: fn() = a;
let g: fn() = b;

let _ = f == g;
```

This will produce:

```
warning: function pointer comparisons do not produce meaningful results since their addresses are not guaranteed to be unique
 --> lint_example.rs:8:9
  |
8 | let _ = f == g;
  |         ^^^^^^
  |
  = note: the address of the same function can vary between different codegen units
  = note: furthermore, different functions could have the same address after being merged together
  = note: for more information visit <https://doc.rust-lang.org/nightly/core/ptr/fn.fn_addr_eq.html>
  = note: `#[warn(unpredictable_function_pointer_comparisons)]` on by default
help: refactor your code, or use `std::ptr::fn_addr_eq` to suppress the lint
  |
8 - let _ = f == g;
8 + let _ = std::ptr::fn_addr_eq(f, g);
  |
```

### [Explanation](#explanation-112)

Function pointers comparisons do not produce meaningful result since
they are never guaranteed to be unique and could vary between different
code generation units. Furthermore, different functions could have the
same address after being merged together.

[unreachable-cfg-select-predicates](#unreachable-cfg-select-predicates)
-----------------------------------------------------------------------

The `unreachable_cfg_select_predicates` lint detects unreachable configuration
predicates in the `cfg_select!` macro.

### [Example](#example-113)

```
cfg_select! {
    _ => (),
    windows => (),
}
```

This will produce:

```
warning: unreachable configuration predicate
 --> lint_example.rs:4:5
  |
3 |     _ => (),
  |     - always matches
4 |     windows => (),
  |     ^^^^^^^ this configuration predicate is never reached
  |
  = note: `#[warn(unreachable_cfg_select_predicates)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-113)

This usually indicates a mistake in how the predicates are specified or
ordered. In this example, the `_` predicate will always match, so the
`windows` is impossible to reach. Remember, arms match in order, you
probably wanted to put the `windows` case above the `_` case.

[unreachable-code](#unreachable-code)
-------------------------------------

The `unreachable_code` lint detects unreachable code paths.

### [Example](#example-114)

```
panic!("we never go past here!");

let x = 5;
```

This will produce:

```
warning: unreachable statement
 --> lint_example.rs:4:1
  |
2 | panic!("we never go past here!");
  | -------------------------------- any code following this expression is unreachable
3 |
4 | let x = 5;
  | ^^^^^^^^^^ unreachable statement
  |
  = note: `#[warn(unreachable_code)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-114)

Unreachable code may signal a mistake or unfinished code. If the code
is no longer in use, consider removing it.

[unreachable-patterns](#unreachable-patterns)
---------------------------------------------

The `unreachable_patterns` lint detects unreachable patterns.

### [Example](#example-115)

```
let x = 5;
match x {
    y => (),
    5 => (),
}
```

This will produce:

```
warning: unreachable pattern
 --> lint_example.rs:5:5
  |
4 |     y => (),
  |     - matches any value
5 |     5 => (),
  |     ^ no value can reach this
  |
  = note: `#[warn(unreachable_patterns)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-115)

This usually indicates a mistake in how the patterns are specified or
ordered. In this example, the `y` pattern will always match, so the
five is impossible to reach. Remember, match arms match in order, you
probably wanted to put the `5` case above the `y` case.

[unstable-name-collision](#unstable-name-collision)
---------------------------------------------------

The lint `unstable-name-collision` has been renamed to [`unstable-name-collisions`](#unstable-name-collisions).

[unstable-name-collisions](#unstable-name-collisions)
-----------------------------------------------------

The `unstable_name_collisions` lint detects that you have used a name
that the standard library plans to add in the future.

### [Example](#example-116)

```
trait MyIterator : Iterator {
    // is_partitioned is an unstable method that already exists on the Iterator trait
    fn is_partitioned<P>(self, predicate: P) -> bool
    where
        Self: Sized,
        P: FnMut(Self::Item) -> bool,
    {true}
}

impl<T: ?Sized> MyIterator for T where T: Iterator { }

let x = vec![1, 2, 3];
let _ = x.iter().is_partitioned(|_| true);
```

This will produce:

```
warning: a method with this name may be added to the standard library in the future
  --> lint_example.rs:14:18
   |
14 | let _ = x.iter().is_partitioned(|_| true);
   |                  ^^^^^^^^^^^^^^
   |
   = help: call with fully qualified syntax `MyIterator::is_partitioned(...)` to keep using the current method
   = warning: once this associated item is added to the standard library, the ambiguity may cause an error or change in behavior!
   = note: for more information, see issue #48919 <https://github.com/rust-lang/rust/issues/48919>
   = note: `#[warn(unstable_name_collisions)]` (part of `#[warn(future_incompatible)]`) on by default
help: add `#![feature(iter_is_partitioned)]` to the crate attributes to enable `is_partitioned`
   |
 1 + #![feature(iter_is_partitioned)]
   |
```

### [Explanation](#explanation-116)

When new methods are added to traits in the standard library, they are
usually added in an “unstable” form which is only available on the
[nightly channel](https://doc.rust-lang.org/book/appendix-07-nightly-rust.html) with a [`feature` attribute](https://doc.rust-lang.org/nightly/unstable-book/). If there is any
preexisting code which extends a trait to have a method with the same
name, then the names will collide. In the future, when the method is
stabilized, this will cause an error due to the ambiguity. This lint
is an early-warning to let you know that there may be a collision in
the future. This can be avoided by adding type annotations to
disambiguate which trait method you intend to call, such as
`MyIterator::is_partitioned(my_iter, my_predicate)` or renaming or removing the method.

[unstable-syntax-pre-expansion](#unstable-syntax-pre-expansion)
---------------------------------------------------------------

The `unstable_syntax_pre_expansion` lint detects the use of unstable
syntax that is discarded during attribute expansion.

### [Example](#example-117)

```
#[cfg(feature = "nightly")]
macro foo() {}
```

This will produce:

```
warning: `macro` is experimental
 --> lint_example.rs:3:1
  |
3 | macro foo() {}
  | ^^^^^^^^^^^^^^
  |
  = note: see issue #39412 <https://github.com/rust-lang/rust/issues/39412> for more information
  = help: add `#![feature(decl_macro)]` to the crate attributes to enable
  = note: this compiler was built on 2026-11-09; consider upgrading it if it is out of date
  = warning: unstable syntax can change at any point in the future, causing a hard error!
  = note: for more information, see issue #154045 <https://github.com/rust-lang/rust/issues/154045>
```

### [Explanation](#explanation-117)

The input to active attributes such as `#[cfg]` or procedural macro
attributes is required to be valid syntax. Previously, the compiler only
gated the use of unstable syntax features after resolving `#[cfg]` gates
and expanding procedural macros.

To avoid relying on unstable syntax, move the use of unstable syntax
into a position where the compiler does not parse the syntax, such as a
functionlike macro.

```
#![deny(unstable_syntax_pre_expansion)]

macro_rules! identity {
   ( $($tokens:tt)* ) => { $($tokens)* }
}

#[cfg(feature = "nightly")]
identity! {
   macro foo() {}
}
```

This is a [future-incompatible](../index.html#future-incompatible-lints) lint to transition this
to a hard error in the future. See [issue #154045](https://github.com/rust-lang/rust/issues/154045) for more details.

[unsupported-calling-conventions](#unsupported-calling-conventions)
-------------------------------------------------------------------

The `unsupported_calling_conventions` lint is output whenever there is a use of the
`stdcall`, `fastcall`, and `cdecl` calling conventions (or their unwind
variants) on targets that cannot meaningfully be supported for the requested target.

For example, `stdcall` does not make much sense for a x86\_64 or, more apparently, powerpc
code, because this calling convention was never specified for those targets.

Historically, MSVC toolchains have fallen back to the regular C calling convention for
targets other than x86, but Rust doesn’t really see a similar need to introduce a similar
hack across many more targets.

### [Example](#example-118)

```
extern "stdcall" fn stdcall() {}
```

This will produce:

```
warning: use of calling convention not supported on this target
  --> $DIR/unsupported.rs:39:1
   |
LL | extern "stdcall" fn stdcall() {}
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   |
   = note: `#[warn(unsupported_calling_conventions)]` on by default
   = warning: this was previously accepted by the compiler but is being phased out;
              it will become a hard error in a future release!
   = note: for more information, see issue ...
```

### [Explanation](#explanation-118)

On most of the targets, the behaviour of `stdcall` and similar calling conventions is not
defined at all, but was previously accepted due to a bug in the implementation of the
compiler.

[unsupported-fn-ptr-calling-conventions](#unsupported-fn-ptr-calling-conventions)
---------------------------------------------------------------------------------

The `unsupported_fn_ptr_calling_conventions` lint is output whenever there is a use of
a target dependent calling convention on a target that does not support this calling
convention on a function pointer.

For example `stdcall` does not make much sense for a x86\_64 or, more apparently, powerpc
code, because this calling convention was never specified for those targets.

### [Example](#example-119)

```
fn stdcall_ptr(f: extern "stdcall" fn ()) {
    f()
}
```

This will produce:

```
warning: the calling convention `"stdcall"` is not supported on this target
  --> $DIR/unsupported.rs:34:15
   |
LL | fn stdcall_ptr(f: extern "stdcall" fn()) {
   |               ^^^^^^^^^^^^^^^^^^^^^^^^
   |
   = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
   = note: for more information, see issue #130260 <https://github.com/rust-lang/rust/issues/130260>
   = note: `#[warn(unsupported_fn_ptr_calling_conventions)]` on by default
```

### [Explanation](#explanation-119)

On most of the targets the behaviour of `stdcall` and similar calling conventions is not
defined at all, but was previously accepted due to a bug in the implementation of the
compiler.

[unused-doc-comment](#unused-doc-comment)
-----------------------------------------

The lint `unused-doc-comment` has been renamed to [`unused-doc-comments`](#unused-doc-comments).

[unused-tuple-struct-fields](#unused-tuple-struct-fields)
---------------------------------------------------------

The lint `unused-tuple-struct-fields` has been renamed to [`dead-code`](#dead-code).

[unused-allocation](#unused-allocation)
---------------------------------------

The `unused_allocation` lint detects unnecessary allocations that can
be eliminated.

### [Example](#example-120)

```
fn main() {
    let a = Box::new([1, 2, 3]).len();
}
```

This will produce:

```
warning: unnecessary allocation, use `&` instead
 --> lint_example.rs:2:13
  |
2 |     let a = Box::new([1, 2, 3]).len();
  |             ^^^^^^^^^^^^^^^^^^^
  |
  = note: `#[warn(unused_allocation)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-120)

When a `box` expression is immediately coerced to a reference, then
the allocation is unnecessary, and a reference (using `&` or `&mut`)
should be used instead to avoid the allocation.

[unused-assignments](#unused-assignments)
-----------------------------------------

The `unused_assignments` lint detects assignments that will never be read.

### [Example](#example-121)

```
let mut x = 5;
x = 6;
```

This will produce:

```
warning: value assigned to `x` is never read
 --> lint_example.rs:3:1
  |
3 | x = 6;
  | ^^^^^
  |
  = help: maybe it is overwritten before being read?
  = note: `#[warn(unused_assignments)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-121)

Unused assignments may signal a mistake or unfinished code. If the
variable is never used after being assigned, then the assignment can
be removed. Variables with an underscore prefix such as `_x` will not
trigger this lint.

[unused-associated-type-bounds](#unused-associated-type-bounds)
---------------------------------------------------------------

The `unused_associated_type_bounds` lint is emitted when an
associated type bound is added to a trait object, but the associated
type has a `where Self: Sized` bound, and is thus unavailable on the
trait object anyway.

### [Example](#example-122)

```
trait Foo {
    type Bar where Self: Sized;
}
type Mop = dyn Foo<Bar = ()>;
```

This will produce:

```
warning: unnecessary associated type bound for dyn-incompatible associated type
 --> lint_example.rs:5:20
  |
5 | type Mop = dyn Foo<Bar = ()>;
  |                    ^^^^^^^^ help: remove this bound
  |
  = note: this associated type has a `where Self: Sized` bound, and while the associated type can be specified, it cannot be used because trait objects are never `Sized`
  = note: `#[warn(unused_associated_type_bounds)]` on by default
```

### [Explanation](#explanation-122)

Just like methods with `Self: Sized` bounds are unavailable on trait
objects, associated types can be removed from the trait object.

[unused-attributes](#unused-attributes)
---------------------------------------

The `unused_attributes` lint detects attributes that were not used by
the compiler.

### [Example](#example-123)

```
#![ignore]
```

This will produce:

```
warning: the `ignore` attribute cannot be used on crates
 --> lint_example.rs:1:4
  |
1 | #![ignore]
  |    ^^^^^^
  |
  = help: the `ignore` attribute can only be applied to functions
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: `#[warn(unused_attributes)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-123)

Unused [attributes](https://doc.rust-lang.org/reference/attributes.html) may indicate the attribute is placed in the wrong
position. Consider removing it, or placing it in the correct position.
Also consider if you intended to use an *inner attribute* (with a `!`
such as `#![allow(unused)]`) which applies to the item the attribute
is within, or an *outer attribute* (without a `!` such as
`#[allow(unused)]`) which applies to the item *following* the
attribute.

[unused-braces](#unused-braces)
-------------------------------

The `unused_braces` lint detects unnecessary braces around an
expression.

### [Example](#example-124)

```
if { true } {
    // ...
}
```

This will produce:

```
warning: unnecessary braces around `if` condition
 --> lint_example.rs:2:4
  |
2 | if { true } {
  |    ^^    ^^
  |
  = note: `#[warn(unused_braces)]` (part of `#[warn(unused)]`) on by default
help: remove these braces
  |
2 - if { true } {
2 + if true {
  |
```

### [Explanation](#explanation-124)

The braces are not needed, and should be removed. This is the
preferred style for writing these expressions.

[unused-comparisons](#unused-comparisons)
-----------------------------------------

The `unused_comparisons` lint detects comparisons made useless by
limits of the types involved.

### [Example](#example-125)

```
fn foo(x: u8) {
    x >= 0;
}
```

This will produce:

```
warning: comparison is useless due to type limits
 --> lint_example.rs:3:5
  |
3 |     x >= 0;
  |     ^^^^^^
  |
  = note: `#[warn(unused_comparisons)]` on by default
```

### [Explanation](#explanation-125)

A useless comparison may indicate a mistake, and should be fixed or
removed.

[unused-doc-comments](#unused-doc-comments)
-------------------------------------------

The `unused_doc_comments` lint detects doc comments that aren’t used
by `rustdoc`.

### [Example](#example-126)

```
/// docs for x
let x = 12;
```

This will produce:

```
warning: unused doc comment
 --> lint_example.rs:2:1
  |
2 | /// docs for x
  | ^^^^^^^^^^^^^^
3 | let x = 12;
  | ----------- rustdoc does not generate documentation for statements
  |
  = help: use `//` for a plain comment
  = note: `#[warn(unused_doc_comments)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-126)

`rustdoc` does not use doc comments in all positions, and so the doc
comment will be ignored. Try changing it to a normal comment with `//`
to avoid the warning.

[unused-features](#unused-features)
-----------------------------------

The `unused_features` lint detects unused or unknown features found in
crate-level [`feature` attributes](https://doc.rust-lang.org/nightly/unstable-book/).

[unused-imports](#unused-imports)
---------------------------------

The `unused_imports` lint detects imports that are never used.

### [Example](#example-127)

```
use std::collections::HashMap;
```

This will produce:

```
warning: unused import: `std::collections::HashMap`
 --> lint_example.rs:2:5
  |
2 | use std::collections::HashMap;
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: `#[warn(unused_imports)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-127)

Unused imports may signal a mistake or unfinished code, and clutter
the code, and should be removed. If you intended to re-export the item
to make it available outside of the module, add a visibility modifier
like `pub`.

[unused-labels](#unused-labels)
-------------------------------

The `unused_labels` lint detects [labels](https://doc.rust-lang.org/reference/expressions/loop-expr.html#loop-labels) that are never used.

### [Example](#example-128)

```
'unused_label: loop {}
```

This will produce:

```
warning: unused label
 --> lint_example.rs:2:1
  |
2 | 'unused_label: loop {}
  | ^^^^^^^^^^^^^
  |
  = note: `#[warn(unused_labels)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-128)

Unused labels may signal a mistake or unfinished code. To silence the
warning for the individual label, prefix it with an underscore such as
`'_my_label:`.

[unused-macros](#unused-macros)
-------------------------------

The `unused_macros` lint detects macros that were not used.

Note that this lint is distinct from the `unused_macro_rules` lint,
which checks for single rules that never match of an otherwise used
macro, and thus never expand.

### [Example](#example-129)

```
macro_rules! unused {
    () => {};
}

fn main() {
}
```

This will produce:

```
warning: unused macro definition: `unused`
 --> lint_example.rs:1:14
  |
1 | macro_rules! unused {
  |              ^^^^^^
  |
  = note: `#[warn(unused_macros)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-129)

Unused macros may signal a mistake or unfinished code. To silence the
warning for the individual macro, prefix the name with an underscore
such as `_my_macro`. If you intended to export the macro to make it
available outside of the crate, use the [`macro_export` attribute](https://doc.rust-lang.org/reference/macros-by-example.html#path-based-scope).

[unused-must-use](#unused-must-use)
-----------------------------------

The `unused_must_use` lint detects unused result of a type flagged as
`#[must_use]`.

### [Example](#example-130)

```
fn returns_result() -> Result<(), ()> {
    Ok(())
}

fn main() {
    returns_result();
}
```

This will produce:

```
warning: unused `Result` that must be used
 --> lint_example.rs:6:5
  |
6 |     returns_result();
  |     ^^^^^^^^^^^^^^^^
  |
  = note: this `Result` may be an `Err` variant, which should be handled
  = note: `#[warn(unused_must_use)]` (part of `#[warn(unused)]`) on by default
help: use `let _ = ...` to ignore the resulting value
  |
6 |     let _ = returns_result();
  |     +++++++
```

### [Explanation](#explanation-130)

The `#[must_use]` attribute is an indicator that it is a mistake to
ignore the value. See [the reference](https://doc.rust-lang.org/reference/attributes/diagnostics.html#the-must_use-attribute) for more details.

[unused-mut](#unused-mut)
-------------------------

The `unused_mut` lint detects mut variables which don’t need to be
mutable.

### [Example](#example-131)

```
let mut x = 5;
```

This will produce:

```
warning: variable does not need to be mutable
 --> lint_example.rs:2:5
  |
2 | let mut x = 5;
  |     ----^
  |     |
  |     help: remove this `mut`
  |
  = note: `#[warn(unused_mut)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-131)

The preferred style is to only mark variables as `mut` if it is
required.

[unused-parens](#unused-parens)
-------------------------------

The `unused_parens` lint detects `if`, `match`, `while` and `return`
with parentheses; they do not need them.

### [Examples](#examples)

```
if(true) {}
```

This will produce:

```
warning: unnecessary parentheses around `if` condition
 --> lint_example.rs:2:3
  |
2 | if(true) {}
  |   ^    ^
  |
  = note: `#[warn(unused_parens)]` (part of `#[warn(unused)]`) on by default
help: remove these parentheses
  |
2 - if(true) {}
2 + if true {}
  |
```

### [Explanation](#explanation-132)

The parentheses are not needed, and should be removed. This is the
preferred style for writing these expressions.

[unused-unsafe](#unused-unsafe)
-------------------------------

The `unused_unsafe` lint detects unnecessary use of an `unsafe` block.

### [Example](#example-132)

```
unsafe {}
```

This will produce:

```
warning: unnecessary `unsafe` block
 --> lint_example.rs:2:1
  |
2 | unsafe {}
  | ^^^^^^ unnecessary `unsafe` block
  |
  = note: `#[warn(unused_unsafe)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-133)

If nothing within the block requires `unsafe`, then remove the
`unsafe` marker because it is not required and may cause confusion.

[unused-variables](#unused-variables)
-------------------------------------

The `unused_variables` lint detects variables which are not used in
any way.

### [Example](#example-133)

```
let x = 5;
```

This will produce:

```
warning: unused variable: `x`
 --> lint_example.rs:2:5
  |
2 | let x = 5;
  |     ^ help: if this is intentional, prefix it with an underscore: `_x`
  |
  = note: `#[warn(unused_variables)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-134)

Unused variables may signal a mistake or unfinished code. To silence
the warning for the individual variable, prefix it with an underscore
such as `_x`.

[unused-visibilities](#unused-visibilities)
-------------------------------------------

The `unused_visibilities` lint detects visibility qualifiers (like `pub`)
on a `const _` item.

### [Example](#example-134)

```
pub const _: () = {};
```

This will produce:

```
warning: visibility qualifiers have no effect on `const _` declarations
 --> lint_example.rs:2:1
  |
2 | pub const _: () = {};
  | ^^^ help: remove the qualifier
  |
  = note: `const _` does not declare a name, so there is nothing for the qualifier to apply to
  = note: `#[warn(unused_visibilities)]` (part of `#[warn(unused)]`) on by default
```

### [Explanation](#explanation-135)

These qualifiers have no effect, as `const _` items are unnameable.

[useless-ptr-null-checks](#useless-ptr-null-checks)
---------------------------------------------------

The `useless_ptr_null_checks` lint checks for useless null checks against pointers
obtained from non-null types.

### [Example](#example-135)

```
fn test() {}
let fn_ptr: fn() = /* somehow obtained nullable function pointer */
  test;

if (fn_ptr as *const ()).is_null() { /* ... */ }
```

This will produce:

```
warning: function pointers are not nullable, so checking them for null will always return false
 --> lint_example.rs:6:4
  |
6 | if (fn_ptr as *const ()).is_null() { /* ... */ }
  |    ^------^^^^^^^^^^^^^^^^^^^^^^^^
  |     |
  |     expression has type `fn()`
  |
  = help: wrap the function pointer inside an `Option` and use `Option::is_none` to check for null pointer value
  = note: `#[warn(useless_ptr_null_checks)]` on by default
```

### [Explanation](#explanation-136)

Function pointers and references are assumed to be non-null, checking them for null
will always return false.

[uses-power-alignment](#uses-power-alignment)
---------------------------------------------

The `uses_power_alignment` lint detects specific `repr(C)`
aggregates on AIX.
In its platform C ABI, AIX uses the “power” (as in PowerPC) alignment
rule (detailed in https://www.ibm.com/docs/en/xl-c-and-cpp-aix/16.1?topic=data-using-alignment-modes#alignment),
which can also be set for XLC by `#pragma align(power)` or
`-qalign=power`. Aggregates with a floating-point type as the
recursively first field (as in “at offset 0”) modify the layout of
*subsequent* fields of the associated structs to use an alignment value
where the floating-point type is aligned on a 4-byte boundary.

Effectively, subsequent floating-point fields act as-if they are `repr(packed(4))`. This
would be unsound to do in a `repr(C)` type without all the restrictions that come with
`repr(packed)`. Rust instead chooses a layout that maintains soundness of Rust code, at the
expense of incompatibility with C code.

### [Example](#example-136)

```
#[repr(C)]
pub struct Floats {
    a: f64,
    b: u8,
    c: f64,
}
```

This will produce:

```
warning: repr(C) does not follow the power alignment rule. This may affect platform C ABI compatibility for this type
 --> <source>:5:3
  |
5 |   c: f64,
  |   ^^^^^^
  |
  = note: `#[warn(uses_power_alignment)]` on by default
```

### [Explanation](#explanation-137)

The power alignment rule specifies that the above struct has the
following alignment:

* offset\_of!(Floats, a) == 0
* offset\_of!(Floats, b) == 8
* offset\_of!(Floats, c) == 12

However, Rust currently aligns `c` at `offset_of!(Floats, c) == 16`.
Using offset 12 would be unsound since `f64` generally must be 8-aligned on this target.
Thus, a warning is produced for the above struct.

[warnings](#warnings)
---------------------

The `warnings` lint allows you to change the level of other
lints which produce warnings.

### [Example](#example-137)

```
#![deny(warnings)]
struct non_standard_name;
```

This will produce:

```
error: type `non_standard_name` should have an upper camel case name
 --> lint_example.rs:3:8
  |
3 | struct non_standard_name;
  |        ^^^^^^^^^^^^^^^^^ help: convert the identifier to upper camel case: `NonStandardName`
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(warnings)]
  |         ^^^^^^^^
  = note: `#[deny(non_camel_case_types)]` implied by `#[deny(warnings)]`


error: struct `non_standard_name` is never constructed
 --> lint_example.rs:3:8
  |
3 | struct non_standard_name;
  |        ^^^^^^^^^^^^^^^^^
  |
  = note: `#[deny(dead_code)]` implied by `#[deny(warnings)]`
```

### [Explanation](#explanation-138)

The `warnings` lint is a bit special; by changing its level, you
change every other warning that would produce a warning to whatever
value you’d like. As such, you won’t ever trigger this lint in your
code directly.

[while-true](#while-true)
-------------------------

The `while_true` lint detects `while true { }`.

### [Example](#example-138)

```
while true {

}
```

This will produce:

```
warning: denote infinite loops with `loop { ... }`
 --> lint_example.rs:2:1
  |
2 | while true {
  | ^^^^^^^^^^ help: use `loop`
  |
  = note: `#[warn(while_true)]` on by default
```

### [Explanation](#explanation-139)

`while true` should be replaced with `loop`. A `loop` expression is
the preferred way to write an infinite loop because it more directly
expresses the intent of the loop.

---

1. https://doc.rust-lang.org/core/index.html#how-to-use-the-core-library [↩](#fr-1-1)
2. <https://doc.rust-lang.org/reference/lifetime-elision.html#default-trait-object-lifetimes> [↩](#fr-2-1)