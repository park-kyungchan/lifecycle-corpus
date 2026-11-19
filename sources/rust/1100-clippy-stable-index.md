ThemeAyuCoalLightNavyRustDisable keyboard shortcuts

Clippy Lints Total number: 832
==============================

Lint levels 4 

* All
* None
* * Allow
  * Warn
  * Deny
  * None

Lint groups 9 

* All
* Default
* None
* * Cargo
  * Complexity
  * Correctness
  * Nursery
  * Pedantic
  * Perf
  * Restriction
  * Style
  * Suspicious
  * Deprecated

Version 0 

* Clear filters
* * ≥ 1..0
  * ≤ 1..0
  * = 1..0

Applicability 4 

* All
* None
* * Unspecified
  * MachineApplicable
  * MaybeIncorrect
  * HasPlaceholders

Filter:Clear

absolute\_paths
[¶](#absolute_paths) 📋 restriction allow
--------------------------------------------------------

### What it does

Checks for usage of items through absolute paths, like `std::f64::consts::PI`.

### Why restrict this?

Many codebases have their own style when it comes to importing, but one that is seldom used
is using absolute paths *everywhere*. This is generally considered unidiomatic, and you
should add a `use` statement.

The default maximum segments (2) is pretty strict, you may want to increase this in
`clippy.toml`.

Note: One exception to this is code from macro expansion - this does not lint such cases, as
using absolute paths is the proper way of referencing items in one.

### Known issues

There are currently a few cases which are not caught by this lint:

* Macro calls. e.g. `path::to::macro!()`
* Derive macros. e.g. `#[derive(path::to::macro)]`
* Attribute macros. e.g. `#[path::to::macro]`

### Example

```
let x = std::f64::consts::PI;
```

Use any of the below instead, or anything else:

```
use std::f64;
use std::f64::consts;
use std::f64::consts::PI;
let x = f64::consts::PI;
let x = consts::PI;
let x = PI;
use std::f64::consts as f64_consts;
let x = f64_consts::PI;
```

### Configuration

* `absolute-paths-allowed-crates`: Which crates to allow absolute paths from

  (default: `[]`)
* `absolute-paths-max-segments`: The maximum number of segments a path can have before being linted, anything above this will
  be linted.

  (default: `2`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+absolute_paths)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/absolute_paths.rs#L12)

absurd\_extreme\_comparisons
[¶](#absurd_extreme_comparisons) 📋 correctness deny
--------------------------------------------------------------------------------

### What it does

Checks for comparisons where one side of the relation is
either the minimum or maximum value for its type and warns if it involves a
case that is always true or always false. Only integer and boolean types are
checked.

### Why is this bad?

An expression like `min <= x` may misleadingly imply
that it is possible for `x` to be less than the minimum. Expressions like
`max < x` are probably mistakes.

### Known problems

For `usize` the size of the current compile target will
be assumed (e.g., 64 bits on 64 bit systems). This means code that uses such
a comparison to detect target pointer width will trigger this lint. One can
use `mem::sizeof` and compare its value or conditional compilation
attributes
like `#[cfg(target_pointer_width = "64")] ..` instead.

### Example

```
let vec: Vec<isize> = Vec::new();
if vec.len() <= 0 {}
if 100 > i32::MAX {}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+absurd_extreme_comparisons)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L37)

alloc\_instead\_of\_core
[¶](#alloc_instead_of_core) 📋 restriction allow
------------------------------------------------------------------------

### What it does

Finds items imported through `alloc` when available through `core`.

### Why restrict this?

Crates which have `no_std` compatibility and may optionally require alloc may wish to ensure types are
imported from core to ensure disabling `alloc` does not cause the crate to fail to compile. This lint
is also useful for crates migrating to become `no_std` compatible.

### Known problems

The lint is only partially aware of the required MSRV for items that were originally in `std` but moved
to `core`.

### Example

```
use alloc::slice::from_ref;
```

Use instead:

```
use core::slice::from_ref;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.64.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+alloc_instead_of_core)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/std_instead_of_core.rs#L14)

allow\_attributes
[¶](#allow_attributes) 📋 restriction allow
------------------------------------------------------------

### What it does

Checks for usage of the `#[allow]` attribute and suggests replacing it with
the `#[expect]` attribute (See [RFC 2383](https://rust-lang.github.io/rfcs/2383-lint-reasons.html))

This lint only warns outer attributes (`#[allow]`), as inner attributes
(`#![allow]`) are usually used to enable or disable lints on a global scale.

### Why is this bad?

`#[expect]` attributes suppress the lint emission, but emit a warning, if
the expectation is unfulfilled. This can be useful to be notified when the
lint is no longer triggered.

### Example

```
#[allow(unused_mut)]
fn foo() -> usize {
    let mut a = Vec::new();
    a.len()
}
```

Use instead:

```
#[expect(unused_mut)]
fn foo() -> usize {
    let mut a = Vec::new();
    a.len()
}
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.70.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+allow_attributes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/attrs/mod.rs#L26)

allow\_attributes\_without\_reason
[¶](#allow_attributes_without_reason) 📋 restriction allow
--------------------------------------------------------------------------------------------

### What it does

Checks for attributes that allow lints without a reason.

### Why restrict this?

Justifying each `allow` helps readers understand the reasoning,
and may allow removing `allow` attributes if their purpose is obsolete.

### Example

```
#![allow(clippy::some_lint)]
```

Use instead:

```
#![allow(clippy::some_lint, reason = "False positive rust-lang/rust-clippy#1002020")]
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.61.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+allow_attributes_without_reason)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/attrs/mod.rs#L61)

almost\_complete\_range
[¶](#almost_complete_range) 📋 suspicious warn
---------------------------------------------------------------------

### What it does

Checks for ranges which almost include the entire range of letters from ‘a’ to ‘z’
or digits from ‘0’ to ‘9’, but don’t because they’re a half open range.

### Why is this bad?

This (`'a'..'z'`) is almost certainly a typo meant to include all letters.

### Example

```
let _ = 'a'..'z';
```

Use instead:

```
let _ = 'a'..='z';
```

### Past names

* almost\_complete\_letter\_range

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.68.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+almost_complete_range)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/almost_complete_range.rs#L9)

almost\_swapped
[¶](#almost_swapped) 📋 correctness deny
-------------------------------------------------------

### What it does

Checks for `foo = bar; bar = foo` sequences.

### Why is this bad?

This looks like a failed attempt to swap.

### Example

```
a = b;
b = a;
```

If swapping is intended, use `swap()` instead:

```
std::mem::swap(&mut a, &mut b);
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+almost_swapped)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/swap.rs#L21)

approx\_constant
[¶](#approx_constant) 📋 correctness deny
---------------------------------------------------------

### What it does

Checks for floating point literals that approximate
constants which are defined in
[`std::f32::consts`](https://doc.rust-lang.org/stable/std/f32/consts/#constants)
or
[`std::f64::consts`](https://doc.rust-lang.org/stable/std/f64/consts/#constants),
respectively, suggesting to use the predefined constant.

### Why is this bad?

Usually, the definition in the standard library is more
precise than what people come up with. If you find that your definition is
actually more precise, please [file a Rust
issue](https://github.com/rust-lang/rust/issues).

### Example

```
let x = 3.14;
let y = 1_f64 / x;
```

Use instead:

```
let x = std::f32::consts::PI;
let y = std::f64::consts::FRAC_1_PI;
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+approx_constant)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/approx_const.rs#L11)

arbitrary\_source\_item\_ordering
[¶](#arbitrary_source_item_ordering) 📋 restriction allow
------------------------------------------------------------------------------------------

### What it does

Confirms that items are sorted in source files as per configuration.

### Why restrict this?

Keeping a consistent ordering throughout the codebase helps with working
as a team, and possibly improves maintainability of the codebase. The
idea is that by defining a consistent and enforceable rule for how
source files are structured, less time will be wasted during reviews on
a topic that is (under most circumstances) not relevant to the logic
implemented in the code. Sometimes this will be referred to as
“bikeshedding”.

The content of items with a representation clause attribute, such as
`#[repr(C)]` will not be checked, as the order of their fields or
variants might be dictated by an external API (application binary
interface).

### Default Ordering and Configuration

As there is no generally applicable rule, and each project may have
different requirements, the lint can be configured with high
granularity. The configuration is split into two stages:

1. Which item kinds that should have an internal order enforced.
2. Individual ordering rules per item kind.

The item kinds that can be linted are:

* Module (with customized groupings, alphabetical within - configurable)
* Trait (with customized order of associated items, alphabetical within)
* Enum, Impl, Struct (purely alphabetical)

#### Module Item Order

Due to the large variation of items within modules, the ordering can be
configured on a very granular level. Item kinds can be grouped together
arbitrarily, items within groups will be ordered alphabetically. The
following table shows the default groupings:

| Group | Item Kinds |
| --- | --- |
| `modules` | “mod”, “foreign\_mod” |
| `use` | “use” |
| `macros` | “macro” |
| `global_asm` | “global\_asm” |
| `UPPER_SNAKE_CASE` | “static”, “const” |
| `PascalCase` | “ty\_alias”, “opaque\_ty”, “enum”, “struct”, “union”, “trait”, “trait\_alias”, “impl” |
| `lower_snake_case` | “fn” |

The groups’ names are arbitrary and can be changed to suit the
conventions that should be enforced for a specific project.

All item kinds must be accounted for to create an enforceable linting
rule set. Following are some example configurations that may be useful.

Example: *module inclusions and use statements to be at the top*

```
module-item-order-groupings = [
    [ "modules", [ "extern_crate", "mod", "foreign_mod" ], ],
    [ "use", [ "use", ], ],
    [ "everything_else", [ "macro", "global_asm", "static", "const", "ty_alias", "enum", "struct", "union", "trait", "trait_alias", "impl", "fn", ], ],
]
```

Example: *only consts and statics should be alphabetically ordered*

It is also possible to configure a selection of module item groups that
should be ordered alphabetically. This may be useful if for example
statics and consts should be ordered, but the rest should be left open.

```
module-items-ordered-within-groupings = ["UPPER_SNAKE_CASE"]
```

### Known Problems

#### Performance Impact

Keep in mind, that ordering source code alphabetically can lead to
reduced performance in cases where the most commonly used enum variant
isn’t the first entry anymore, and similar optimizations that can reduce
branch misses, cache locality and such. Either don’t use this lint if
that’s relevant, or disable the lint in modules or items specifically
where it matters. Other solutions can be to use profile guided
optimization (PGO), post-link optimization (e.g. using BOLT for LLVM),
or other advanced optimization methods. A good starting point to dig
into optimization is [cargo-pgo](https://github.com/Kobzol/cargo-pgo/blob/main/README.md).

#### Lints on a Contains basis

The lint can be disabled only on a “contains” basis, but not per element
within a “container”, e.g. the lint works per-module, per-struct,
per-enum, etc. but not for “don’t order this particular enum variant”.

#### Module documentation

Module level rustdoc comments are not part of the resulting syntax tree
and as such cannot be linted from within `check_mod`. Instead, the
`rustdoc::missing_documentation` lint may be used.

#### Module Tests

This lint does not implement detection of module tests (or other feature
dependent elements for that matter). To lint the location of mod tests,
the lint `items_after_test_module` can be used instead.

### Example

```
trait TraitUnordered {
    const A: bool;
    const C: bool;
    const B: bool;

    type SomeType;

    fn a();
    fn c();
    fn b();
}
```

Use instead:

```
trait TraitOrdered {
    const A: bool;
    const B: bool;
    const C: bool;

    type SomeType;

    fn a();
    fn b();
    fn c();
}
```

### Configuration

* `module-item-order-groupings`: The named groupings of different source item kinds within modules.

  (default: `[["modules", ["extern_crate", "mod", "foreign_mod"]], ["use", ["use"]], ["macros", ["macro"]], ["global_asm", ["global_asm"]], ["UPPER_SNAKE_CASE", ["static", "const"]], ["PascalCase", ["ty_alias", "enum", "struct", "union", "trait", "trait_alias", "impl", "test_binder_constraints"]], ["lower_snake_case", ["fn"]]]`)
* `module-items-ordered-within-groupings`: Whether the items within module groups should be ordered alphabetically or not.

This option can be configured to “all”, “none”, or a list of specific grouping names that should be checked
(e.g. only “enums”).

(default: `"none"`)

* `source-item-ordering`: Which kind of elements should be ordered internally, possible values being `enum`, `impl`, `module`, `struct`, `trait`.

  (default: `["enum", "impl", "module", "struct", "trait"]`)
* `trait-assoc-item-kinds-order`: The order of associated items in traits.

  (default: `["const", "type", "fn"]`)
* `trait-impl-item-order`: The required ordering of associated items in trait impls: purely alphabetical,
  following the trait definition order, or accepting either.

Note that the trait definition order may change between versions of the
crate defining the trait without being considered a breaking change.

Examples:
When using trait definition item ordering:

```
trait-impl-item-order = "trait_item_ordering"
```

When using trait definition item ordering and alphabetical for fallbacks:

```
trait-impl-item-order = "alphabetical_or_trait_item_ordering"
```

(default: `"alphabetical"`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.84.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+arbitrary_source_item_ordering)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/arbitrary_source_item_ordering.rs#L18)

arc\_with\_non\_send\_sync
[¶](#arc_with_non_send_sync) 📋 suspicious warn
-------------------------------------------------------------------------

### What it does.

This lint warns when you use `Arc` with a type that does not implement `Send` or `Sync`.

### Why is this bad?

`Arc<T>` is a thread-safe `Rc<T>` and guarantees that updates to the reference counter
use atomic operations. To send an `Arc<T>` across thread boundaries and
share ownership between multiple threads, `T` must be [both `Send` and `Sync`](https://doc.rust-lang.org/std/sync/struct.Arc.html#thread-safety),
so either `T` should be made `Send + Sync` or an `Rc` should be used instead of an `Arc`.

### Example

```
fn main() {
    // This is fine, as `i32` implements `Send` and `Sync`.
    let a = Arc::new(42);

    // `RefCell` is `!Sync`, so either the `Arc` should be replaced with an `Rc`
    // or the `RefCell` replaced with something like a `RwLock`
    let b = Arc::new(RefCell::new(42));
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+arc_with_non_send_sync)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/arc_with_non_send_sync.rs#L12)

arithmetic\_side\_effects
[¶](#arithmetic_side_effects) 📋 restriction allow
---------------------------------------------------------------------------

### What it does

Checks any kind of arithmetic operation of any type.

Operators like `+`, `-`, `*` or `<<` are usually capable of overflowing according to the [Rust
Reference](https://doc.rust-lang.org/reference/expressions/operator-expr.html#overflow),
or can panic (`/`, `%`).

Known safe built-in types like `Wrapping` or `Saturating`, floats, operations in constant
environments, allowed types and non-constant operations that won’t overflow are ignored.

### Why restrict this?

For integers, overflow will trigger a panic in debug builds or wrap the result in
release mode; division by zero will cause a panic in either mode. As a result, it is
desirable to explicitly call checked, wrapping or saturating arithmetic methods.

#### Example

```
// `n` can be any number, including `i32::MAX`.
fn foo(n: i32) -> i32 {
    n + 1
}
```

Third-party types can also overflow or present unwanted side-effects.

#### Example

```
use rust_decimal::Decimal;
let _n = Decimal::MAX + Decimal::MAX;
```

### Past names

* integer\_arithmetic

### Configuration

* `arithmetic-side-effects-allowed`: Suppress checking of the passed type names in all types of operations.

If a specific operation is desired, consider using `arithmetic_side_effects_allowed_binary` or `arithmetic_side_effects_allowed_unary` instead.

#### Example

```
arithmetic-side-effects-allowed = ["SomeType", "AnotherType"]
```

#### Noteworthy

A type, say `SomeType`, listed in this configuration has the same behavior of
`["SomeType" , "*"], ["*", "SomeType"]` in `arithmetic_side_effects_allowed_binary`.

(default: `[]`)

* `arithmetic-side-effects-allowed-binary`: Suppress checking of the passed type pair names in binary operations like addition or
  multiplication.

Supports the “\*” wildcard to indicate that a certain type won’t trigger the lint regardless
of the involved counterpart. For example, `["SomeType", "*"]` or `["*", "AnotherType"]`.

Pairs are asymmetric, which means that `["SomeType", "AnotherType"]` is not the same as
`["AnotherType", "SomeType"]`.

#### Example

```
arithmetic-side-effects-allowed-binary = [["SomeType" , "f32"], ["AnotherType", "*"]]
```

(default: `[]`)

* `arithmetic-side-effects-allowed-unary`: Suppress checking of the passed type names in unary operations like “negation” (`-`).

#### Example

```
arithmetic-side-effects-allowed-unary = ["SomeType", "AnotherType"]
```

(default: `[]`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.64.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+arithmetic_side_effects)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L69)

as\_conversions
[¶](#as_conversions) 📋 restriction allow
--------------------------------------------------------

### What it does

Checks for usage of `as` conversions.

Note that this lint is specialized in linting *every single* use of `as`
regardless of whether good alternatives exist or not. If you want more
precise lints for `as`, please consider using these separate lints:

* `clippy::cast_lossless`
* `clippy::cast_possible_truncation`
* `clippy::cast_possible_wrap`
* `clippy::cast_precision_loss`
* `clippy::cast_sign_loss`
* `clippy::char_lit_as_u8`
* `clippy::fn_to_numeric_cast`
* `clippy::fn_to_numeric_cast_with_truncation`
* `clippy::ptr_as_ptr`
* `clippy::unnecessary_cast`
* `invalid_reference_casting`

There is a good explanation the reason why this lint should work in this
way and how it is useful [in this
issue](https://github.com/rust-lang/rust-clippy/issues/5122).

### Why restrict this?

`as` conversions will perform many kinds of
conversions, including silently lossy conversions and dangerous coercions.
There are cases when it makes sense to use `as`, so the lint is
Allow by default.

### Example

```
let a: u32;
...
f(a as u16);
```

Use instead:

```
f(a.try_into()?);

// or

f(a.try_into().expect("Unexpected u16 overflow in f"));
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.41.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+as_conversions)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/as_conversions.rs#L6)

as\_pointer\_underscore
[¶](#as_pointer_underscore) 📋 restriction allow
-----------------------------------------------------------------------

### What it does

Checks for the usage of `as *const _` or `as *mut _` conversion using inferred type.

### Why restrict this?

The conversion might include a dangerous cast that might go undetected due to the type being inferred.

### Example

```
fn as_usize<T>(t: &T) -> usize {
    // BUG: `t` is already a reference, so we will here
    // return a dangling pointer to a temporary value instead
    &t as *const _ as usize
}
```

Use instead:

```
fn as_usize<T>(t: &T) -> usize {
    t as *const T as usize
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.85.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+as_pointer_underscore)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L36)

as\_ptr\_cast\_mut
[¶](#as_ptr_cast_mut) 📋 nursery allow
--------------------------------------------------------

### What it does

Checks for the result of a `&self`-taking `as_ptr` being cast to a mutable pointer.

### Why is this bad?

Since `as_ptr` takes a `&self`, the pointer won’t have write permissions unless interior
mutability is used, making it unlikely that having it as a mutable pointer is correct.

### Example

```
let mut vec = Vec::<u8>::with_capacity(1);
let ptr = vec.as_ptr() as *mut u8;
unsafe { ptr.write(4) }; // UNDEFINED BEHAVIOUR
```

Use instead:

```
let mut vec = Vec::<u8>::with_capacity(1);
let ptr = vec.as_mut_ptr();
unsafe { ptr.write(4) };
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.66.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+as_ptr_cast_mut)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L63)

as\_underscore
[¶](#as_underscore) 📋 restriction allow
------------------------------------------------------

### What it does

Checks for the usage of `as _` conversion using inferred type.

### Why restrict this?

The conversion might include lossy conversion or a dangerous cast that might go
undetected due to the type being inferred.

The lint is allowed by default as using `_` is less wordy than always specifying the type.

### Example

```
fn foo(n: usize) {}
let n: u16 = 256;
foo(n as _);
```

Use instead:

```
fn foo(n: usize) {}
let n: u16 = 256;
foo(n as usize);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.63.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+as_underscore)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L89)

assert\_is\_empty
[¶](#assert_is_empty) 📋 pedantic allow
--------------------------------------------------------

### What it does

Checks assertions that only test whether a supported value is empty.

The lint handles `assert!` and `debug_assert!` calls on strings, slices, arrays, and `Vec`.

### Why is this bad?

A boolean assertion only reports that the emptiness check failed. It does not show what the
asserted value contained.

In CI or another remote test service, the failure output tells you that the value was
unexpectedly empty or non-empty, but not which values were present. The next step is often
to reproduce the failure locally, add temporary logging, or change the test so it exposes
the value. That extra investigation can be much slower than fixing the problem from the
original CI failure.

The emptiness check also commonly appears before a deeper contents assertion:

```
assert!(!items.is_empty());
assert_eq!(items[0], "bar");
```

If the first assertion fails, the second assertion never runs, so the failure can hide the
check that would have shown more useful context.

Instead, compare the value with an empty value using `assert_eq!`, `assert_ne!`,
`debug_assert_eq!`, or `debug_assert_ne!`. These macros print the asserted value on failure.

### Known problems

Printing the asserted value can be undesirable outside tests, especially when the value may
be very large or contain sensitive information. If the assertion failure should not reveal
the value, keep the boolean assertion and allow this lint at that assertion.

### Example

```
assert!(items.is_empty());
assert!(!items.is_empty());
```

Use instead:

```
assert_eq!(items, [] as [i32; 0]);
assert_ne!(items, [] as [i32; 0]);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.98.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+assert_is_empty)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/assert_is_empty.rs#L15)

assertions\_on\_constants
[¶](#assertions_on_constants) 📋 style warn
--------------------------------------------------------------------

### What it does

Checks for `assert!(true)` and `assert!(false)` calls.

### Why is this bad?

Will be optimized out by the compiler or should probably be replaced by a
`panic!()` or `unreachable!()`

### Example

```
assert!(false)
assert!(true)
const B: bool = false;
assert!(B)
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.34.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+assertions_on_constants)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/assertions_on_constants.rs#L13)

assertions\_on\_result\_states
[¶](#assertions_on_result_states) 📋 restriction allow
------------------------------------------------------------------------------------

### What it does

Checks for `assert!(r.is_ok())` or `assert!(r.is_err())` calls.

### Why restrict this?

This form of assertion does not show any of the information present in the `Result`
other than which variant it isn’t.

### Known problems

The suggested replacement decreases the readability of code and log output.

### Example

```
assert!(r.is_ok());
assert!(r.is_err());
```

Use instead:

```
r.unwrap();
r.unwrap_err();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.64.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+assertions_on_result_states)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/assertions_on_result_states.rs#L14)

assign\_op\_pattern
[¶](#assign_op_pattern) 📋 style warn
--------------------------------------------------------

### What it does

Checks for `a = a op b` or `a = b commutative_op a`
patterns.

### Why is this bad?

These can be written as the shorter `a op= b`.

### Known problems

While forbidden by the spec, `OpAssign` traits may have
implementations that differ from the regular `Op` impl.

### Example

```
let mut a = 5;
let b = 0;
// ...

a = a + b;
```

Use instead:

```
let mut a = 5;
let b = 0;
// ...

a += b;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+assign_op_pattern)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L106)

assign\_ops
[¶](#assign_ops) 📋 deprecated none
----------------------------------------------

### What it does

Nothing. This lint has been deprecated

### Deprecation reason

Compound operators are harmless and linting on them is not in scope for clippy.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Deprecated in: 1.30.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+assign_ops)

assigning\_clones
[¶](#assigning_clones) 📋 pedantic allow
---------------------------------------------------------

### What it does

Checks for code like `foo = bar.clone();`

### Why is this bad?

Custom `Clone::clone_from()` or `ToOwned::clone_into` implementations allow the objects
to share resources and therefore avoid allocations.

### Example

```
struct Thing;

impl Clone for Thing {
    fn clone(&self) -> Self { todo!() }
    fn clone_from(&mut self, other: &Self) { todo!() }
}

pub fn assign_to_ref(a: &mut Thing, b: Thing) {
    *a = b.clone();
}
```

Use instead:

```
struct Thing;

impl Clone for Thing {
    fn clone(&self) -> Self { todo!() }
    fn clone_from(&mut self, other: &Self) { todo!() }
}

pub fn assign_to_ref(a: &mut Thing, b: Thing) {
    a.clone_from(&b);
}
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.78.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+assigning_clones)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/assigning_clones.rs#L15)

async\_yields\_async
[¶](#async_yields_async) 📋 correctness deny
----------------------------------------------------------------

### What it does

Checks for async blocks that yield values of types
that can themselves be awaited.

### Why is this bad?

An await is likely missing.

### Example

```
async fn foo() {}

fn bar() {
  let x = async {
    foo()
  };
}
```

Use instead:

```
async fn foo() {}

fn bar() {
  let x = async {
    foo().await
  };
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.48.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+async_yields_async)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/async_yields_async.rs#L12)

await\_holding\_invalid\_type
[¶](#await_holding_invalid_type) 📋 suspicious warn
--------------------------------------------------------------------------------

### What it does

Allows users to configure types which should not be held across await
suspension points.

### Why is this bad?

There are some types which are perfectly safe to use concurrently from
a memory access perspective, but that will cause bugs at runtime if
they are held in such a way.

### Example

```
await-holding-invalid-types = [
  # You can specify a type name
  "CustomLockType",
  # You can (optionally) specify a reason
  { path = "OtherCustomLockType", reason = "Relies on a thread local" }
]
```

```
struct CustomLockType;
struct OtherCustomLockType;
async fn foo() {
  let _x = CustomLockType;
  let _y = OtherCustomLockType;
  baz().await; // Lint violation
}
```

### Configuration

* `await-holding-invalid-types`: The list of types which may not be held across an await point.

  (default: `[]`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.62.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+await_holding_invalid_type)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/await_holding_invalid.rs#L13)

await\_holding\_lock
[¶](#await_holding_lock) 📋 suspicious warn
---------------------------------------------------------------

### What it does

Checks for calls to `await` while holding a non-async-aware
`MutexGuard`.

### Why is this bad?

The Mutex types found in [`std::sync`](https://doc.rust-lang.org/stable/std/sync/) and
[`parking_lot`](https://docs.rs/parking_lot/latest/parking_lot/) are
not designed to operate in an async context across await points.

There are two potential solutions. One is to use an async-aware `Mutex`
type. Many asynchronous foundation crates provide such a `Mutex` type.
The other solution is to ensure the mutex is unlocked before calling
`await`, either by introducing a scope or an explicit call to
[`Drop::drop`](https://doc.rust-lang.org/std/ops/trait.Drop.html).

### Known problems

Will report false positive for explicitly dropped guards
([#6446](https://github.com/rust-lang/rust-clippy/issues/6446)). A
workaround for this is to wrap the `.lock()` call in a block instead of
explicitly dropping the guard.

### Example

```
async fn foo(x: &Mutex<u32>) {
  let mut guard = x.lock().unwrap();
  *guard += 1;
  baz().await;
}

async fn bar(x: &Mutex<u32>) {
  let mut guard = x.lock().unwrap();
  *guard += 1;
  drop(guard); // explicit drop
  baz().await;
}
```

Use instead:

```
async fn foo(x: &Mutex<u32>) {
  {
    let mut guard = x.lock().unwrap();
    *guard += 1;
  }
  baz().await;
}

async fn bar(x: &Mutex<u32>) {
  {
    let mut guard = x.lock().unwrap();
    *guard += 1;
  } // guard dropped here at end of scope
  baz().await;
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.45.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+await_holding_lock)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/await_holding_invalid.rs#L50)

await\_holding\_refcell\_ref
[¶](#await_holding_refcell_ref) 📋 suspicious warn
------------------------------------------------------------------------------

### What it does

Checks for calls to `await` while holding a `RefCell`, `Ref`, or `RefMut`.

### Why is this bad?

`RefCell` refs only check for exclusive mutable access
at runtime. Holding a `RefCell` ref across an await suspension point
risks panics from a mutable ref shared while other refs are outstanding.

### Known problems

Will report false positive for explicitly dropped refs
([#6353](https://github.com/rust-lang/rust-clippy/issues/6353)). A workaround for this is
to wrap the `.borrow[_mut]()` call in a block instead of explicitly dropping the ref.

### Example

```
async fn foo(x: &RefCell<u32>) {
  let mut y = x.borrow_mut();
  *y += 1;
  baz().await;
}

async fn bar(x: &RefCell<u32>) {
  let mut y = x.borrow_mut();
  *y += 1;
  drop(y); // explicit drop
  baz().await;
}
```

Use instead:

```
async fn foo(x: &RefCell<u32>) {
  {
     let mut y = x.borrow_mut();
     *y += 1;
  }
  baz().await;
}

async fn bar(x: &RefCell<u32>) {
  {
    let mut y = x.borrow_mut();
    *y += 1;
  } // y dropped here at end of scope
  baz().await;
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+await_holding_refcell_ref)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/await_holding_invalid.rs#L116)

bad\_bit\_mask
[¶](#bad_bit_mask) 📋 correctness deny
----------------------------------------------------

### What it does

Checks for incompatible bit masks in comparisons.

The formula for detecting if an expression of the type `_ <bit_op> m <cmp_op> c` (where `<bit_op>` is one of {`&`, `|`} and `<cmp_op>` is one of
{`!=`, `>=`, `>`, `!=`, `>=`, `>`}) can be determined from the following
table:

| Comparison | Bit Op | Example | is always | Formula |
| --- | --- | --- | --- | --- |
| `==` or `!=` | `&` | `x & 2 == 3` | `false` | `c & m != c` |
| `<` or `>=` | `&` | `x & 2 < 3` | `true` | `m < c` |
| `>` or `<=` | `&` | `x & 1 > 1` | `false` | `m <= c` |
| `==` or `!=` | `|` | `x | 1 == 0` | `false` | `c | m != c` |
| `<` or `>=` | `|` | `x | 1 < 1` | `false` | `m >= c` |
| `<=` or `>` | `|` | `x | 1 > 0` | `true` | `m > c` |

### Why is this bad?

If the bits that the comparison cares about are always
set to zero or one by the bit mask, the comparison is constant `true` or
`false` (depending on mask, compared value, and operators).

So the code is actively misleading, and the only reason someone would write
this intentionally is to win an underhanded Rust contest or create a
test-case for this lint.

### Example

```
if (x & 1 == 2) { }
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+bad_bit_mask)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L141)

big\_endian\_bytes
[¶](#big_endian_bytes) 📋 restriction allow
-------------------------------------------------------------

### What it does

Checks for the usage of the `to_be_bytes` method and/or the function `from_be_bytes`.

### Why restrict this?

To ensure use of little-endian or the target’s endianness rather than big-endian.

### Example

```
let _x = 2i32.to_be_bytes();
let _y = 2i64.to_be_bytes();
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+big_endian_bytes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/endian_bytes.rs#L10)

bind\_instead\_of\_map
[¶](#bind_instead_of_map) 📋 complexity warn
------------------------------------------------------------------

### What it does

Checks for usage of `_.and_then(|x| Some(y))`, `_.and_then(|x| Ok(y))`
or `_.or_else(|x| Err(y))`.

### Why is this bad?

This can be written more concisely as `_.map(|x| y)` or `_.map_err(|x| y)`.

### Example

```
let _ = opt().and_then(|s| Some(s.len()));
let _ = res().and_then(|s| if s.len() == 42 { Ok(10) } else { Ok(20) });
let _ = res().or_else(|s| if s.len() == 42 { Err(10) } else { Err(20) });
```

The correct use would be:

```
let _ = opt().map(|s| s.len());
let _ = res().map(|s| if s.len() == 42 { 10 } else { 20 });
let _ = res().map_err(|s| if s.len() == 42 { 10 } else { 20 });
```

### Past names

* option\_and\_then\_some

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.45.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+bind_instead_of_map)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L178)

blanket\_clippy\_restriction\_lints
[¶](#blanket_clippy_restriction_lints) 📋 suspicious warn
--------------------------------------------------------------------------------------------

### What it does

Checks for `warn`/`deny`/`forbid` attributes targeting the whole clippy::restriction category.

### Why is this bad?

Restriction lints sometimes are in contrast with other lints or even go against idiomatic rust.
These lints should only be enabled on a lint-by-lint basis and with careful consideration.

### Example

```
#![deny(clippy::restriction)]
```

Use instead:

```
#![deny(clippy::as_conversions)]
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.47.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+blanket_clippy_restriction_lints)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/attrs/mod.rs#L84)

block\_scrutinee
[¶](#block_scrutinee) 📋 suspicious warn
--------------------------------------------------------

### What it does

Warns when a match, if let, or while let scrutinee is wrapped in a block.
This lint only triggers on the 2021 edition and older.

### Why is this bad?

It is unusual to write `{ expr }` when you could just have written
`expr`, and it is unlikely that anyone would write that for any reason
other than wanting temporaries in `expr` to be dropped before executing
the body of the `match`/`if let`/`while` statement. However, prior to
the 2024 edition, wrapping the scrutinee in a block did not drop
temporaries before the body executes.

### Example

```
if let Some(x) = { my_function() } { .. }
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.98.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+block_scrutinee)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/block_scrutinee.rs#L8)

blocks\_in\_conditions
[¶](#blocks_in_conditions) 📋 style warn
--------------------------------------------------------------

### What it does

Checks for `if` and `match` conditions that use blocks containing an
expression, statements or conditions that use closures with blocks.

### Why is this bad?

Style, using blocks in the condition makes it hard to read.

### Examples

```
if { true } { /* ... */ }

if { let x = somefunc(); x } { /* ... */ }

match { let e = somefunc(); e } {
    // ...
}
```

Use instead:

```
if true { /* ... */ }

let res = { let x = somefunc(); x };
if res { /* ... */ }

let res = { let e = somefunc(); e };
match res {
    // ...
}
```

### Past names

* block\_in\_if\_condition\_expr
* block\_in\_if\_condition\_stmt
* blocks\_in\_if\_conditions

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.45.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+blocks_in_conditions)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/blocks_in_conditions.rs#L8)

bool\_assert\_comparison
[¶](#bool_assert_comparison) 📋 style warn
------------------------------------------------------------------

### What it does

This lint warns about boolean comparisons in assert-like macros.

### Why is this bad?

It is shorter to use the equivalent.

### Example

```
assert_eq!("a".is_empty(), false);
assert_ne!("a".is_empty(), true);
```

Use instead:

```
assert!(!"a".is_empty());
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.53.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+bool_assert_comparison)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/bool_assert_comparison.rs#L14)

bool\_comparison
[¶](#bool_comparison) 📋 complexity warn
--------------------------------------------------------

### What it does

Checks for expressions of the form `x == true`,
`x != true` and order comparisons such as `x < true` (or vice versa) and
suggest using the variable directly.

### Why is this bad?

Unnecessary code.

### Example

```
if x == true {}
if y == false {}
```

use `x` directly:

```
if x {}
if !y {}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+bool_comparison)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/bool_comparison.rs#L10)

bool\_to\_int\_with\_if
[¶](#bool_to_int_with_if) 📋 pedantic allow
------------------------------------------------------------------

### What it does

Instead of using an if statement to convert a bool to an int,
this lint suggests using a `from()` function or an `as` coercion.

### Why is this bad?

Coercion or `from()` is another way to convert bool to a number.
Both methods are guaranteed to return 1 for true, and 0 for false.

See https://doc.rust-lang.org/std/primitive.bool.html#impl-From%3Cbool%3E

### Example

```
if condition {
    1_i64
} else {
    0
};
```

Use instead:

```
i64::from(condition);
```

or

```
condition as i64;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.65.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+bool_to_int_with_if)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/bool_to_int_with_if.rs#L9)

borrow\_as\_ptr
[¶](#borrow_as_ptr) 📋 pedantic allow
----------------------------------------------------

### What it does

Checks for the usage of `&expr as *const T` or
`&mut expr as *mut T`, and suggest using `&raw const` or
`&raw mut` instead.

### Why is this bad?

This would improve readability and avoid creating a reference
that points to an uninitialized value or unaligned place.
Read the `&raw` explanation in the Reference for more information.

### Example

```
let val = 1;
let p = &val as *const i32;

let mut val_mut = 1;
let p_mut = &mut val_mut as *mut i32;
```

Use instead:

```
let val = 1;
let p = &raw const val;

let mut val_mut = 1;
let p_mut = &raw mut val_mut;
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.60.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+borrow_as_ptr)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L117)

borrow\_deref\_ref
[¶](#borrow_deref_ref) 📋 complexity warn
-----------------------------------------------------------

### What it does

Checks for `&*(&T)`.

### Why is this bad?

Dereferencing and then borrowing a reference value has no effect in most cases.

### Known problems

False negative on such code:

```
let x = &12;
let addr_x = &x as *const _ as usize;
let addr_y = &&*x as *const _ as usize; // assert ok now, and lint triggered.
                                        // But if we fix it, assert will fail.
assert_ne!(addr_x, addr_y);
```

### Example

```
let s = &String::new();

let a: &String = &* s;
```

Use instead:

```
let a: &String = s;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.63.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+borrow_deref_ref)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/borrow_deref_ref.rs#L15)

borrow\_interior\_mutable\_const
[¶](#borrow_interior_mutable_const) 📋 style warn
---------------------------------------------------------------------------------

### What it does

Checks for a borrow of a named constant with interior mutability.

### Why is this bad?

Named constants are copied at every use site which means any change to their value
will be lost after the newly created value is dropped. e.g.

```
use core::sync::atomic::{AtomicUsize, Ordering};
const ATOMIC: AtomicUsize = AtomicUsize::new(0);
fn add_one() -> usize {
    // This will always return `0` since `ATOMIC` is copied before it's borrowed
    // for use by `fetch_add`.
    ATOMIC.fetch_add(1, Ordering::AcqRel)
}
```

### Known problems

This lint does not, and cannot in general, determine if the borrow of the constant
is used in a way which causes a mutation. e.g.

```
use core::cell::Cell;
const CELL: Cell<usize> = Cell::new(0);
fn get_cell() -> Cell<usize> {
    // This is fine. It borrows a copy of `CELL`, but never mutates it through the
    // borrow.
    CELL.clone()
}
```

There also exists types which contain private fields with interior mutability, but
no way to both create a value as a constant and modify any mutable field using the
type’s public interface (e.g. `bytes::Bytes`). As there is no reasonable way to
scan a crate’s interface to see if this is the case, all such types will be linted.
If this happens use the `ignore-interior-mutability` configuration option to allow
the type.

### Example

```
use std::sync::atomic::{AtomicUsize, Ordering::SeqCst};
const CONST_ATOM: AtomicUsize = AtomicUsize::new(12);

CONST_ATOM.store(6, SeqCst); // the content of the atomic is unchanged
assert_eq!(CONST_ATOM.load(SeqCst), 12); // because the CONST_ATOM in these lines are distinct
```

Use instead:

```
use std::sync::atomic::{AtomicUsize, Ordering::SeqCst};
const CONST_ATOM: AtomicUsize = AtomicUsize::new(12);

static STATIC_ATOM: AtomicUsize = CONST_ATOM;
STATIC_ATOM.store(9, SeqCst);
assert_eq!(STATIC_ATOM.load(SeqCst), 9); // use a `static` item to refer to the same instance
```

### Configuration

* `ignore-interior-mutability`: A list of paths to types that should be treated as if they do not contain interior mutability

  (default: `["bytes::Bytes"]`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+borrow_interior_mutable_const)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/non_copy_const.rs#L43)

borrowed\_box
[¶](#borrowed_box) 📋 complexity warn
--------------------------------------------------

### What it does

Checks for usage of `&Box<T>` anywhere in the code.
Check the [Box documentation](https://doc.rust-lang.org/std/boxed/index.html) for more information.

### Why is this bad?

A `&Box<T>` parameter requires the function caller to box `T` first before passing it to a function.
Using `&T` defines a concrete type for the parameter and generalizes the function, this would also
auto-deref to `&T` at the function call site if passed a `&Box<T>`.

### Example

```
fn foo(bar: &Box<T>) { ... }
```

Better:

```
fn foo(bar: &T) { ... }
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+borrowed_box)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/types/mod.rs#L24)

box\_collection
[¶](#box_collection) 📋 perf warn
------------------------------------------------

### What it does

Checks for usage of `Box<T>` where T is a collection such as Vec anywhere in the code.
Check the [Box documentation](https://doc.rust-lang.org/std/boxed/index.html) for more information.

### Why is this bad?

Collections already keeps their contents in a separate area on
the heap. So if you `Box` them, you just add another level of indirection
without any benefit whatsoever.

### Example

```
struct X {
    values: Box<Vec<Foo>>,
}
```

Better:

```
struct X {
    values: Vec<Foo>,
}
```

### Past names

* box\_vec

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.57.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+box_collection)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/types/mod.rs#L50)

box\_default
[¶](#box_default) 📋 style warn
-------------------------------------------

### What it does

checks for `Box::new(Default::default())`, which can be written as
`Box::default()`.

### Why is this bad?

`Box::default()` is equivalent and more concise.

### Example

```
let x: Box<String> = Box::new(Default::default());
```

Use instead:

```
let x: Box<String> = Box::default();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.66.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+box_default)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/box_default.rs#L14)

boxed\_local
[¶](#boxed_local) 📋 perf warn
------------------------------------------

### What it does

Checks for usage of `Box<T>` where an unboxed `T` would
work fine.

### Why is this bad?

This is an unnecessary allocation, and bad for
performance. It is only necessary to allocate if you wish to move the box
into something.

### Example

```
fn foo(x: Box<u32>) {}
```

Use instead:

```
fn foo(x: u32) {}
```

### Configuration

* `too-large-for-stack`: The maximum size of objects (in bytes) that will be linted. Larger objects are ok on the heap

  (default: `200`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+boxed_local)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/escape.rs#L27)

branches\_sharing\_code
[¶](#branches_sharing_code) 📋 nursery allow
-------------------------------------------------------------------

### What it does

Checks if the blocks of an `if`/`else`, or the arms of a `match`, contain shared code that
can be moved out of the branches.

### Why is this bad?

Duplicate code is less maintainable.

### Example

```
let foo = if … {
    println!("Hello World");
    13
} else {
    println!("Hello World");
    42
};
```

Use instead:

```
println!("Hello World");
let foo = if … {
    13
} else {
    42
};
```

For a `match`, when every arm ends with the same expression it can be moved after the
`match`:

```
match mode {
    Mode::A => { a(); Ok(()) }
    Mode::B => { b(); Ok(()) }
}
```

Use instead:

```
match mode {
    Mode::A => { a(); }
    Mode::B => { b(); }
}
Ok(())
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.53.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+branches_sharing_code)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/ifs/mod.rs#L13)

builtin\_type\_shadow
[¶](#builtin_type_shadow) 📋 style warn
------------------------------------------------------------

### What it does

Warns if a generic shadows a built-in type.

### Why is this bad?

This gives surprising type errors.

### Example

```
impl<u32> Foo<u32> {
    fn impl_func(&self) -> u32 {
        42
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+builtin_type_shadow)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/misc_early/mod.rs#L16)

by\_ref\_peekable\_peek
[¶](#by_ref_peekable_peek) 📋 suspicious warn
--------------------------------------------------------------------

### What it does

Checks for usages of `Iterator::by_ref().peekable().peek()`.

### Why is this bad?

While it might look like this will allow peeking on the first
element of an iterator without consuming it and without consuming
the iterator itself, it will in practice consume the first element.

The implementation of `Peekable::peek()` produces the first element
of the underlying iterator, and stores it internally so that it can
be later produced. As a consequence, it advances the underlying
iterator, whose `.next()` method will now produce its second element.

### Example

```
let mut iter = [1, 2, 3].into_iter();
let x = iter.by_ref().peekable().peek();  // 1
let y = iter.by_ref().peekable().peek();  // 2
```

If this does what you intended, use the following instead, which is
shorter and clearer:

```
let mut iter = [1, 2, 3].into_iter();
let x = iter.next().as_ref();  // 1
let y = iter.next().as_ref();  // 2
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.98.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+by_ref_peekable_peek)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L210)

byte\_char\_slices
[¶](#byte_char_slices) 📋 style warn
------------------------------------------------------

### What it does

Checks for hard to read slices of byte characters, that could be more easily expressed as a
byte string.

### Why is this bad?

Potentially makes the string harder to read.

### Example

```
&[b'H', b'e', b'l', b'l', b'o'];
```

Use instead:

```
b"Hello"
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.81.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+byte_char_slices)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/byte_char_slices.rs#L13)

bytes\_count\_to\_len
[¶](#bytes_count_to_len) 📋 complexity warn
----------------------------------------------------------------

### What it does

It checks for `str::bytes().count()` and suggests replacing it with
`str::len()`.

### Why is this bad?

`str::bytes().count()` is longer and may not be as performant as using
`str::len()`.

### Example

```
"hello".bytes().count();
String::from("hello").bytes().count();
```

Use instead:

```
"hello".len();
String::from("hello").len();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.62.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+bytes_count_to_len)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L243)

bytes\_nth
[¶](#bytes_nth) 📋 style warn
---------------------------------------

### What it does

Checks for the use of `.bytes().nth()`.

### Why is this bad?

`.as_bytes().get()` is more efficient and more
readable.

### Example

```
"Hello".bytes().nth(3);
```

Use instead:

```
"Hello".as_bytes().get(3);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.52.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+bytes_nth)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L268)

cargo\_common\_metadata
[¶](#cargo_common_metadata) 📋 cargo allow
-----------------------------------------------------------------

### What it does

Checks to see if common metadata is defined in
`Cargo.toml`. See: <https://rust-lang.github.io/api-guidelines/documentation.html#cargotoml-includes-all-common-metadata-c-metadata>

### Why is this bad?

It will be more difficult for users to discover the
purpose of the crate, and key information related to it.

### Example

```
[package]
name = "clippy"
version = "0.0.212"
repository = "https://github.com/rust-lang/rust-clippy"
license = "MIT OR Apache-2.0"
keywords = ["clippy", "lint", "plugin"]
categories = ["development-tools", "development-tools::cargo-plugins"]
```

Should include a description field like:

```
[package]
name = "clippy"
version = "0.0.212"
description = "A bunch of helpful lints to avoid common pitfalls in Rust"
repository = "https://github.com/rust-lang/rust-clippy"
license = "MIT OR Apache-2.0"
keywords = ["clippy", "lint", "plugin"]
categories = ["development-tools", "development-tools::cargo-plugins"]
```

### Configuration

* `cargo-ignore-publish`: For internal testing only, ignores the current `publish` settings in the Cargo manifest.

  (default: `false`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.32.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cargo_common_metadata)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/cargo/mod.rs#L16)

case\_sensitive\_file\_extension\_comparisons
[¶](#case_sensitive_file_extension_comparisons) 📋 pedantic allow
--------------------------------------------------------------------------------------------------------------

### What it does

Checks for calls to `ends_with` with possible file extensions
and suggests to use a case-insensitive approach instead.

### Why is this bad?

`ends_with` is case-sensitive and may not detect files with a valid extension.

### Example

```
fn is_rust_file(filename: &str) -> bool {
    filename.ends_with(".rs")
}
```

Use instead:

```
fn is_rust_file(filename: &str) -> bool {
    let filename = std::path::Path::new(filename);
    filename.extension()
        .map_or(false, |ext| ext.eq_ignore_ascii_case("rs"))
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.51.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+case_sensitive_file_extension_comparisons)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L291)

cast\_abs\_to\_unsigned
[¶](#cast_abs_to_unsigned) 📋 suspicious warn
--------------------------------------------------------------------

### What it does

Checks for usage of the `abs()` method that cast the result to unsigned.

### Why is this bad?

The `unsigned_abs()` method avoids panic when called on the MIN value.

### Example

```
let x: i32 = -42;
let y: u32 = x.abs() as u32;
```

Use instead:

```
let x: i32 = -42;
let y: u32 = x.unsigned_abs();
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.62.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cast_abs_to_unsigned)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L150)

cast\_enum\_constructor
[¶](#cast_enum_constructor) 📋 suspicious warn
---------------------------------------------------------------------

### What it does

Checks for casts from an enum tuple constructor to an integer.

### Why is this bad?

The cast is easily confused with casting a c-like enum value to an integer.

### Example

```
enum E { X(i32) };
let _ = E::X as usize;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.61.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cast_enum_constructor)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L173)

cast\_enum\_truncation
[¶](#cast_enum_truncation) 📋 suspicious warn
-------------------------------------------------------------------

### What it does

Checks for casts from an enum type to an integral type that will definitely truncate the
value.

### Why is this bad?

The resulting integral value will not match the value of the variant it came from.

### Example

```
enum E { X = 256 };
let _ = E::X as u8;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.61.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cast_enum_truncation)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L191)

cast\_lossless
[¶](#cast_lossless) 📋 pedantic allow
---------------------------------------------------

### What it does

Checks for casts between numeric types that can be replaced by safe
conversion functions.

### Why is this bad?

Rust’s `as` keyword will perform many kinds of conversions, including
silently lossy conversions. Conversion functions such as `i32::from`
will only perform lossless conversions. Using the conversion functions
prevents conversions from becoming silently lossy if the input types
ever change, and makes it clear for people reading the code that the
conversion is lossless.

### Example

```
fn as_u64(x: u8) -> u64 {
    x as u64
}
```

Using `::from` would look like this:

```
fn as_u64(x: u8) -> u64 {
    u64::from(x)
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cast_lossless)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L210)

cast\_nan\_to\_int
[¶](#cast_nan_to_int) 📋 suspicious warn
----------------------------------------------------------

### What it does

Checks for a known NaN float being cast to an integer

### Why is this bad?

NaNs are cast into zero, so one could simply use this and make the
code more readable. The lint could also hint at a programmer error.

### Example

```
let _ = (0.0_f32 / 0.0) as u64;
```

Use instead:

```
let _ = 0_u64;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.66.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cast_nan_to_int)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L243)

cast\_possible\_truncation
[¶](#cast_possible_truncation) 📋 pedantic allow
--------------------------------------------------------------------------

### What it does

Checks for casts between numeric types that may
truncate large values. This is expected behavior, so the cast is `Allow` by
default. It suggests user either explicitly ignore the lint,
or use `try_from()` and handle the truncation, default, or panic explicitly.

### Why is this bad?

In some problem domains, it is good practice to avoid
truncation. This lint can be activated to help assess where additional
checks could be beneficial.

### Example

```
fn as_u8(x: u64) -> u8 {
    x as u8
}
```

Use instead:

```
fn as_u8(x: u64) -> u8 {
    if let Ok(x) = u8::try_from(x) {
        x
    } else {
        todo!();
    }
}
// Or
#[allow(clippy::cast_possible_truncation)]
fn as_u16(x: u64) -> u16 {
    x as u16
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cast_possible_truncation)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L265)

cast\_possible\_wrap
[¶](#cast_possible_wrap) 📋 pedantic allow
--------------------------------------------------------------

### What it does

Checks for casts from an unsigned type to a signed type of
the same size, or possibly smaller due to target-dependent integers.
Performing such a cast is a no-op for the compiler (that is, nothing is
changed at the bit level), and the binary representation of the value is
reinterpreted. This can cause wrapping if the value is too big
for the target signed type. However, the cast works as defined, so this lint
is `Allow` by default.

### Why is this bad?

While such a cast is not bad in itself, the results can
be surprising when this is not the intended behavior:

### Example

```
let _ = u32::MAX as i32; // will yield a value of `-1`
```

Use instead:

```
let _ = i32::try_from(u32::MAX).ok();
```

If the wrapping is intended, you can use:

```
let _ = u32::MAX.cast_signed();
let _ = (-1i32).cast_unsigned();
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cast_possible_wrap)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L304)

cast\_precision\_loss
[¶](#cast_precision_loss) 📋 pedantic allow
----------------------------------------------------------------

### What it does

Checks for casts from any numeric type to a float type where
the receiving type cannot store all values from the original type without
rounding errors. This possible rounding is to be expected, so this lint is
`Allow` by default.

Basically, this warns on casting any integer with 32 or more bits to `f32`
or any 64-bit integer to `f64`.

### Why is this bad?

It’s not bad at all. But in some applications it can be
helpful to know where precision loss can take place. This lint can help find
those places in the code.

### Example

```
let x = u64::MAX;
x as f64;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cast_precision_loss)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L340)

cast\_ptr\_alignment
[¶](#cast_ptr_alignment) 📋 pedantic allow
--------------------------------------------------------------

### What it does

Checks for casts, using `as` or `pointer::cast`, from a
less strictly aligned pointer to a more strictly aligned pointer.

### Why is this bad?

Dereferencing the resulting pointer may be undefined behavior.

### Known problems

Using [`std::ptr::read_unaligned`](https://doc.rust-lang.org/std/ptr/fn.read_unaligned.html) and [`std::ptr::write_unaligned`](https://doc.rust-lang.org/std/ptr/fn.write_unaligned.html) or
similar on the resulting pointer is fine. Is over-zealous: casts with
manual alignment checks or casts like `u64` -> `u8` -> `u16` can be
fine. Miri is able to do a more in-depth analysis.

### Example

```
let _ = (&1u8 as *const u8) as *const u16;
let _ = (&mut 1u8 as *mut u8) as *mut u16;

(&1u8 as *const u8).cast::<u16>();
(&mut 1u8 as *mut u8).cast::<u16>();
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cast_ptr_alignment)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L366)

cast\_sign\_loss
[¶](#cast_sign_loss) 📋 pedantic allow
------------------------------------------------------

### What it does

Checks for casts from a signed to an unsigned numeric
type. In this case, negative values wrap around to large positive values,
which can be quite surprising in practice. However, since the cast works as
defined, this lint is `Allow` by default.

### Why is this bad?

Possibly surprising results. You can activate this lint
as a one-time check to see where numeric wrapping can arise.

### Example

```
let y: i8 = -1;
y as u64; // will return 18446744073709551615
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cast_sign_loss)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L394)

cast\_slice\_different\_sizes
[¶](#cast_slice_different_sizes) 📋 correctness deny
---------------------------------------------------------------------------------

### What it does

Checks for `as` casts between raw pointers to slices with differently sized elements.

### Why is this bad?

The produced raw pointer to a slice does not update its length metadata. The produced
pointer will point to a different number of bytes than the original pointer because the
length metadata of a raw slice pointer is in elements rather than bytes.
Producing a slice reference from the raw pointer will either create a slice with
less data (which can be surprising) or create a slice with more data and cause Undefined Behavior.

### Example

// Missing data

```
let a = [1_i32, 2, 3, 4];
let p = &a as *const [i32] as *const [u8];
unsafe {
    println!("{:?}", &*p);
}
```

// Undefined Behavior (note: also potential alignment issues)

```
let a = [1_u8, 2, 3, 4];
let p = &a as *const [u8] as *const [u32];
unsafe {
    println!("{:?}", &*p);
}
```

Instead use `ptr::slice_from_raw_parts` to construct a slice from a data pointer and the correct length

```
let a = [1_i32, 2, 3, 4];
let old_ptr = &a as *const [i32];
// The data pointer is cast to a pointer to the target `u8` not `[u8]`
// The length comes from the known length of 4 i32s times the 4 bytes per i32
let new_ptr = core::ptr::slice_from_raw_parts(old_ptr as *const u8, 16);
unsafe {
    println!("{:?}", &*new_ptr);
}
```

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.61.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cast_slice_different_sizes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L416)

cast\_slice\_from\_raw\_parts
[¶](#cast_slice_from_raw_parts) 📋 suspicious warn
-------------------------------------------------------------------------------

### What it does

Checks for a raw slice being cast to a slice pointer

### Why is this bad?

This can result in multiple `&mut` references to the same location when only a pointer is
required.
`ptr::slice_from_raw_parts` is a safe alternative that doesn’t require
the same [safety requirements](https://doc.rust-lang.org/std/slice/fn.from_raw_parts.html#safety) to be upheld.

### Example

```
let _: *const [u8] = std::slice::from_raw_parts(ptr, len) as *const _;
let _: *mut [u8] = std::slice::from_raw_parts_mut(ptr, len) as *mut _;
```

Use instead:

```
let _: *const [u8] = std::ptr::slice_from_raw_parts(ptr, len);
let _: *mut [u8] = std::ptr::slice_from_raw_parts_mut(ptr, len);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.65.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cast_slice_from_raw_parts)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L461)

cfg\_not\_test
[¶](#cfg_not_test) 📋 restriction allow
-----------------------------------------------------

### What it does

Checks for usage of `cfg` that excludes code from `test` builds. (i.e., `#[cfg(not(test))]`)

### Why is this bad?

This may give the false impression that a codebase has 100% coverage, yet actually has untested code.
Enabling this also guards against excessive mockery as well, which is an anti-pattern.

### Example

```
#[cfg(not(test))]
important_check(); // I'm not actually tested, but not including me will falsely increase coverage!
```

Use instead:

```
important_check();
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.81.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cfg_not_test)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/cfg_not_test.rs#L7)

char\_indices\_as\_byte\_indices
[¶](#char_indices_as_byte_indices) 📋 correctness deny
--------------------------------------------------------------------------------------

### What it does

Checks for usage of a character position yielded by `.chars().enumerate()` in a context where a **byte index** is expected,
such as an argument to a specific `str` method or indexing into a `str` or `String`.

### Why is this bad?

A character (more specifically, a Unicode scalar value) that is yielded by `str::chars` can take up multiple bytes,
so a character position does not necessarily have the same byte index at which the character is stored.
Thus, using the character position where a byte index is expected can unexpectedly return wrong values
or panic when the string consists of multibyte characters.

For example, the character `a` in `äa` is stored at byte index 2 but has the character position 1.
Using the character position 1 to index into the string will lead to a panic as it is in the middle of the first character.

Instead of `.chars().enumerate()`, the correct iterator to use is `.char_indices()`, which yields byte indices.

This pattern is technically fine if the strings are known to only use the ASCII subset,
though in those cases it would be better to use `bytes()` directly to make the intent clearer,
but there is also no downside to just using `.char_indices()` directly and supporting non-ASCII strings.

You may also want to read the [chapter on strings in the Rust Book](https://doc.rust-lang.org/book/ch08-02-strings.html)
which goes into this in more detail.

### Example

```
for (idx, c) in s.chars().enumerate() {
    let _ = s[idx..]; // ⚠️ Panics for strings consisting of multibyte characters
}
```

Use instead:

```
for (idx, c) in s.char_indices() {
    let _ = s[idx..];
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.88.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+char_indices_as_byte_indices)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L38)

char\_lit\_as\_u8
[¶](#char_lit_as_u8) 📋 complexity warn
--------------------------------------------------------

### What it does

Checks for expressions where a character literal is cast
to `u8` and suggests using a byte literal instead.

### Why is this bad?

In general, casting values to smaller types is
error-prone and should be avoided where possible. In the particular case of
converting a character literal to `u8`, it is easy to avoid by just using a
byte literal instead. As an added bonus, `b'a'` is also slightly shorter
than `'a' as u8`.

### Example

```
'x' as u8
```

A better version, using the byte literal:

```
b'x'
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+char_lit_as_u8)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L488)

chars\_last\_cmp
[¶](#chars_last_cmp) 📋 style warn
--------------------------------------------------

### What it does

Checks for usage of `_.chars().last()` or
`_.chars().next_back()` on a `str` to check if it ends with a given char.

### Why is this bad?

Readability, this can be written more concisely as
`_.ends_with(_)`.

### Example

```
name.chars().last() == Some('_') || name.chars().next_back() == Some('-');
```

Use instead:

```
name.ends_with('_') || name.ends_with('-');
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+chars_last_cmp)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L319)

chars\_next\_cmp
[¶](#chars_next_cmp) 📋 style warn
--------------------------------------------------

### What it does

Checks for usage of `.chars().next()` on a `str` to check
if it starts with a given char.

### Why is this bad?

Readability, this can be written more concisely as
`_.starts_with(_)`.

### Example

```
let name = "foo";
if name.chars().next() == Some('_') {};
```

Use instead:

```
let name = "foo";
if name.starts_with('_') {};
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+chars_next_cmp)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L345)

checked\_conversions
[¶](#checked_conversions) 📋 pedantic allow
---------------------------------------------------------------

### What it does

Checks for explicit bounds checking when casting.

### Why is this bad?

Reduces the readability of statements & is error prone.

### Example

```
foo <= i32::MAX as u32;
```

Use instead:

```
i32::try_from(foo).is_ok();
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.37.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+checked_conversions)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/checked_conversions.rs#L11)

chunks\_exact\_to\_as\_chunks
[¶](#chunks_exact_to_as_chunks) 📋 style warn
--------------------------------------------------------------------------

### What it does

Checks for usage of `chunks_exact` or `chunks_exact_mut` with a constant chunk size.

### Why is this bad?

`as_chunks` provides better ergonomics and type safety by returning arrays instead of slices.
It was stabilized in Rust 1.88.

### Example

```
let slice = [1, 2, 3, 4, 5, 6];
let mut it = slice.chunks_exact(2);
for chunk in it {}
```

Use instead:

```
let slice = [1, 2, 3, 4, 5, 6];
let (chunks, remainder) = slice.as_chunks::<2>();
for chunk in chunks {}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.98.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+chunks_exact_to_as_chunks)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L371)

clear\_with\_drain
[¶](#clear_with_drain) 📋 nursery allow
---------------------------------------------------------

### What it does

Checks for usage of `.drain(..)` for the sole purpose of clearing a container.

### Why is this bad?

This creates an unnecessary iterator that is dropped immediately.

Calling `.clear()` also makes the intent clearer.

### Example

```
let mut v = vec![1, 2, 3];
v.drain(..);
```

Use instead:

```
let mut v = vec![1, 2, 3];
v.clear();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.70.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+clear_with_drain)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L397)

clone\_on\_copy
[¶](#clone_on_copy) 📋 complexity warn
-----------------------------------------------------

### What it does

Checks for usage of `.clone()` on a `Copy` type.

### Why is this bad?

The only reason `Copy` types implement `Clone` is for
generics, not for using the `clone` method on a concrete type.

### Example

```
42u64.clone();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+clone_on_copy)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L422)

clone\_on\_ref\_ptr
[¶](#clone_on_ref_ptr) 📋 restriction allow
--------------------------------------------------------------

### What it does

Checks for usage of `.clone()` on a ref-counted pointer,
(`Rc`, `Arc`, `rc::Weak`, or `sync::Weak`), and suggests calling Clone via unified
function syntax instead (e.g., `Rc::clone(foo)`).

### Why restrict this?

Calling `.clone()` on an `Rc`, `Arc`, or `Weak`
can obscure the fact that only the pointer is being cloned, not the underlying
data.

### Example

```
let x = Rc::new(1);

x.clone();
```

Use instead:

```
Rc::clone(&x);
```

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+clone_on_ref_ptr)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L440)

cloned\_instead\_of\_copied
[¶](#cloned_instead_of_copied) 📋 pedantic allow
---------------------------------------------------------------------------

### What it does

Checks for usage of `cloned()` on an `Iterator` or `Option` where
`copied()` could be used instead.

### Why is this bad?

`copied()` is better because it guarantees that the type being cloned
implements `Copy`.

### Example

```
[1, 2, 3].iter().cloned();
```

Use instead:

```
[1, 2, 3].iter().copied();
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.53.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cloned_instead_of_copied)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L471)

cloned\_ref\_to\_slice\_refs
[¶](#cloned_ref_to_slice_refs) 📋 perf warn
-----------------------------------------------------------------------

### What it does

Checks for slice references with cloned references such as `&[f.clone()]`.

### Why is this bad

A reference does not need to be owned in order to be used as a slice.

### Known problems

This lint does not know whether or not a clone implementation has side effects.

### Example

```
let data = 10;
let data_ref = &data;
take_slice(&[data_ref.clone()]);
```

Use instead:

```
use std::slice;
let data = 10;
let data_ref = &data;
take_slice(slice::from_ref(data_ref));
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.89.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cloned_ref_to_slice_refs)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/cloned_ref_to_slice_refs.rs#L21)

cmp\_null
[¶](#cmp_null) 📋 style warn
-------------------------------------

### What it does

This lint checks for equality comparisons with `ptr::null` or `ptr::null_mut`

### Why is this bad?

It’s easier and more readable to use the inherent
`.is_null()`
method instead

### Example

```
use std::ptr;

if x == ptr::null() {
    // ..
}
```

Use instead:

```
if x.is_null() {
    // ..
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cmp_null)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/ptr/mod.rs#L9)

cmp\_owned
[¶](#cmp_owned) 📋 perf warn
--------------------------------------

### What it does

Checks for conversions to owned values just for the sake
of a comparison.

### Why is this bad?

The comparison can operate on a reference, so creating
an owned value effectively throws it away directly afterwards, which is
needlessly consuming code and heap space.

### Example

```
if x.to_owned() == y {}
```

Use instead:

```
if x == y {}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cmp_owned)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L179)

coerce\_container\_to\_any
[¶](#coerce_container_to_any) 📋 nursery allow
------------------------------------------------------------------------

### What it does

Protects against unintended coercion of references to container types to `&dyn Any` when the
container type dereferences to a `dyn Any` which could be directly referenced instead.

### Why is this bad?

The intention is usually to get a reference to the `dyn Any` the value dereferences to,
rather than coercing a reference to the container itself to `&dyn Any`.

### Example

Because `Box<dyn Any>` itself implements `Any`, `&Box<dyn Any>`
can be coerced to an `&dyn Any` which refers to *the `Box` itself*, rather than the
inner `dyn Any`.

```
let x: Box<dyn Any> = Box::new(0u32);
let dyn_any_of_box: &dyn Any = &x;

// Fails as we have a &dyn Any to the Box, not the u32
assert_eq!(dyn_any_of_box.downcast_ref::<u32>(), None);
```

Use instead:

```
let x: Box<dyn Any> = Box::new(0u32);
let dyn_any_of_u32: &dyn Any = &*x;

// Succeeds since we have a &dyn Any to the inner u32!
assert_eq!(dyn_any_of_u32.downcast_ref::<u32>(), Some(&0u32));
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.89.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+coerce_container_to_any)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/coerce_container_to_any.rs#L10)

cognitive\_complexity
[¶](#cognitive_complexity) 📋 restriction allow
--------------------------------------------------------------------

### What it does

We used to think it measured how hard a method is to understand.

### Why is this bad?

Ideally, we would like to be able to measure how hard a function is
to understand given its context (what we call its Cognitive Complexity).
But that’s not what this lint does. See “Known problems”

### Known problems

The true Cognitive Complexity of a method is not something we can
calculate using modern technology. This lint has been left in
`restriction` so as to not mislead users into using this lint as a
measurement tool.

For more detailed information, see [rust-clippy#3793](https://github.com/rust-lang/rust-clippy/issues/3793)

### Lints to consider instead of this

* [`excessive_nesting`](https://rust-lang.github.io/rust-clippy/master/index.html#excessive_nesting)
* [`too_many_lines`](https://rust-lang.github.io/rust-clippy/master/index.html#too_many_lines)

### Past names

* cyclomatic\_complexity

### Configuration

* `cognitive-complexity-threshold`: The maximum cognitive complexity a function can have

  (default: `25`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.35.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+cognitive_complexity)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/cognitive_complexity.rs#L15)

collapsible\_else\_if
[¶](#collapsible_else_if) 📋 pedantic allow
----------------------------------------------------------------

### What it does

Checks for collapsible `else { if ... }` expressions
that can be collapsed to `else if ...`.

### Why is this bad?

Each `if`-statement adds one level of nesting, which
makes code look more complex than it really is.

### Example

```
if x {
    …
} else {
    if y {
        …
    }
}
```

Should be written:

```
if x {
    …
} else if y {
    …
}
```

### Configuration

* `lint-commented-code`: Whether collapsible `if` and `else if` chains are linted if they contain comments inside the parts
  that would be collapsed.

  (default: `false`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.51.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+collapsible_else_if)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/collapsible_if.rs#L13)

collapsible\_if
[¶](#collapsible_if) 📋 style warn
-------------------------------------------------

### What it does

Checks for nested `if` statements which can be collapsed
by `&&`-combining their conditions.

### Why is this bad?

Each `if`-statement adds one level of nesting, which
makes code look more complex than it really is.

### Example

```
if x {
    if y {
        // …
    }
}
```

Use instead:

```
if x && y {
    // …
}
```

### Configuration

* `lint-commented-code`: Whether collapsible `if` and `else if` chains are linted if they contain comments inside the parts
  that would be collapsed.

  (default: `false`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+collapsible_if)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/collapsible_if.rs#L49)

collapsible\_match
[¶](#collapsible_match) 📋 style warn
-------------------------------------------------------

### What it does

Finds nested `match` or `if let` expressions where the patterns may be “collapsed” together
without adding any branches.

Note that this lint is not intended to find *all* cases where nested match patterns can be merged, but only
cases where merging would most likely make the code more readable.

### Why is this bad?

It is unnecessarily verbose and complex.

### Example

```
fn func(opt: Option<Result<u64, String>>) {
    let n = match opt {
        Some(n) => match n {
            Ok(n) => n,
            _ => return,
        }
        None => return,
    };
}
```

Use instead:

```
fn func(opt: Option<Result<u64, String>>) {
    let n = match opt {
        Some(Ok(n)) => n,
        _ => return,
    };
}
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.50.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+collapsible_match)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L38)

collapsible\_str\_replace
[¶](#collapsible_str_replace) 📋 perf warn
-------------------------------------------------------------------

### What it does

Checks for consecutive calls to `str::replace` (2 or more)
that can be collapsed into a single call.

### Why is this bad?

Consecutive `str::replace` calls scan the string multiple times
with repetitive code.

### Example

```
let hello = "hesuo worpd"
    .replace('s', "l")
    .replace("u", "l")
    .replace('p', "l");
```

Use instead:

```
let hello = "hesuo worpd".replace(['s', 'u', 'p'], "l");
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.65.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+collapsible_str_replace)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L494)

collection\_is\_never\_read
[¶](#collection_is_never_read) 📋 nursery allow
--------------------------------------------------------------------------

### What it does

Checks for collections that are never queried.

### Why is this bad?

Putting effort into constructing a collection but then never querying it might indicate that
the author forgot to do whatever they intended to do with the collection. Example: Clone
a vector, sort it for iteration, but then mistakenly iterate the original vector
instead.

### Example

```
let mut sorted_samples = samples.clone();
sorted_samples.sort();
for sample in &samples { // Oops, meant to use `sorted_samples`.
    println!("{sample}");
}
```

Use instead:

```
let mut sorted_samples = samples.clone();
sorted_samples.sort();
for sample in &sorted_samples {
    println!("{sample}");
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.70.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+collection_is_never_read)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/collection_is_never_read.rs#L10)

comparison\_chain
[¶](#comparison_chain) 📋 pedantic allow
---------------------------------------------------------

### What it does

Checks comparison chains written with `if` that can be
rewritten with `match` and `cmp`.

### Why is this bad?

`if` is not guaranteed to be exhaustive and conditionals can get
repetitive

### Example

```
fn f(x: u8, y: u8) {
    if x > y {
        a()
    } else if x < y {
        b()
    } else {
        c()
    }
}
```

Use instead:

```
use std::cmp::Ordering;
fn f(x: u8, y: u8) {
     match x.cmp(&y) {
         Ordering::Greater => a(),
         Ordering::Less => b(),
         Ordering::Equal => c()
     }
}
```

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.40.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+comparison_chain)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/comparison_chain.rs#L10)

comparison\_to\_empty
[¶](#comparison_to_empty) 📋 style warn
------------------------------------------------------------

### What it does

Checks for comparing to an empty slice such as `""` or `[]`,
and suggests using `.is_empty()` where applicable.

### Why is this bad?

Some structures can answer `.is_empty()` much faster
than checking for equality. So it is good to get into the habit of using
`.is_empty()`, and having it is cheap.
Besides, it makes the intent clearer than a manual comparison in some contexts.

### Example

```
if s == "" {
    ..
}

if arr == [] {
    ..
}
```

Use instead:

```
if s.is_empty() {
    ..
}

if arr.is_empty() {
    ..
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+comparison_to_empty)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/len_zero.rs#L17)

confusing\_method\_to\_numeric\_cast
[¶](#confusing_method_to_numeric_cast) 📋 suspicious warn
---------------------------------------------------------------------------------------------

### What it does

Checks for casts of a primitive method pointer like `max`/`min` to any integer type.

### Why restrict this?

Casting a function pointer to an integer can have surprising results and can occur
accidentally if parentheses are omitted from a function call. If you aren’t doing anything
low-level with function pointers then you can opt out of casting functions to integers in
order to avoid mistakes. Alternatively, you can use this lint to audit all uses of function
pointer casts in your code.

### Example

```
let _ = u16::max as usize;
```

Use instead:

```
let _ = u16::MAX as usize;
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.89.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+confusing_method_to_numeric_cast)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L516)

const\_is\_empty
[¶](#const_is_empty) 📋 suspicious warn
-------------------------------------------------------

### What it does

It identifies calls to `.is_empty()` on constant values.

### Why is this bad?

String literals and constant values are known at compile time. Checking if they
are empty will always return the same value. This might not be the intention of
the expression.

### Example

```
let value = "";
if value.is_empty() {
    println!("the string is empty");
}
```

Use instead:

```
println!("the string is empty");
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.79.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+const_is_empty)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L520)

copy\_iterator
[¶](#copy_iterator) 📋 pedantic allow
---------------------------------------------------

### What it does

Checks for types that implement `Copy` as well as
`Iterator`.

### Why is this bad?

Implicit copies can be confusing when working with
iterator combinators.

### Example

```
#[derive(Copy, Clone)]
struct Countdown(u8);

impl Iterator for Countdown {
    // ...
}

let a: Vec<_> = my_iterator.take(1).collect();
let b: Vec<_> = my_iterator.collect();
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.30.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+copy_iterator)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/copy_iterator.rs#L7)

crate\_in\_macro\_def
[¶](#crate_in_macro_def) 📋 suspicious warn
----------------------------------------------------------------

### What it does

Checks for usage of `crate` as opposed to `$crate` in a macro definition.

### Why is this bad?

`crate` refers to the macro call’s crate, whereas `$crate` refers to the macro definition’s
crate. Rarely is the former intended. See:
https://doc.rust-lang.org/reference/macros-by-example.html#hygiene

### Example

```
#[macro_export]
macro_rules! print_message {
    () => {
        println!("{}", crate::MESSAGE);
    };
}
pub const MESSAGE: &str = "Hello!";
```

Use instead:

```
#[macro_export]
macro_rules! print_message {
    () => {
        println!("{}", $crate::MESSAGE);
    };
}
pub const MESSAGE: &str = "Hello!";
```

Note that if the use of `crate` is intentional, an `allow` attribute can be applied to the
macro definition, e.g.:

```
#[allow(clippy::crate_in_macro_def)]
macro_rules! ok { ... crate::foo ... }
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.62.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+crate_in_macro_def)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/crate_in_macro_def.rs#L10)

create\_dir
[¶](#create_dir) 📋 restriction allow
------------------------------------------------

### What it does

Checks usage of `std::fs::create_dir` and suggest using `std::fs::create_dir_all` instead.

### Why restrict this?

Sometimes `std::fs::create_dir` is mistakenly chosen over `std::fs::create_dir_all`,
resulting in failure when more than one directory needs to be created or when the directory already exists.
Crates which never need to specifically create a single directory may wish to prevent this mistake.

### Example

```
std::fs::create_dir("foo");
```

Use instead:

```
std::fs::create_dir_all("foo");
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.48.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+create_dir)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/create_dir.rs#L7)

crosspointer\_transmute
[¶](#crosspointer_transmute) 📋 suspicious warn
----------------------------------------------------------------------

### What it does

Checks for transmutes between a type `T` and `*T`.

### Why is this bad?

It’s easy to mistakenly transmute between a type and a
pointer to that type.

### Example

```
core::intrinsics::transmute(t) // where the result type is the same as
                               // `*t` or `&t`'s
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+crosspointer_transmute)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/transmute/mod.rs#L28)

dbg\_macro
[¶](#dbg_macro) 📋 restriction allow
----------------------------------------------

### What it does

Checks for usage of the [`dbg!`](https://doc.rust-lang.org/std/macro.dbg.html) macro.

### Why restrict this?

The `dbg!` macro is intended as a debugging tool. It should not be present in released
software or committed to a version control system.

### Example

```
dbg!(true)
```

Use instead:

```
true
```

### Configuration

* `allow-dbg-in-tests`: Whether `dbg!` should be allowed in test functions or `#[cfg(test)]`

  (default: `false`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.34.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+dbg_macro)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/dbg_macro.rs#L12)

debug\_assert\_with\_mut\_call
[¶](#debug_assert_with_mut_call) 📋 nursery allow
-------------------------------------------------------------------------------

### What it does

Checks for function/method calls with a mutable
parameter in `debug_assert!`, `debug_assert_eq!` and `debug_assert_ne!` macros.

### Why is this bad?

In release builds `debug_assert!` macros are optimized out by the
compiler.
Therefore mutating something in a `debug_assert!` macro results in different behavior
between a release and debug build.

### Example

```
debug_assert_eq!(vec![3].pop(), Some(3));

// or

debug_assert!(takes_a_mut_parameter(&mut x));
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.40.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+debug_assert_with_mut_call)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/mutable_debug_assertion.rs#L11)

decimal\_bitwise\_operands
[¶](#decimal_bitwise_operands) 📋 pedantic allow
--------------------------------------------------------------------------

### What it does

Checks for decimal literals used as bit masks in bitwise operations.

### Why is this bad?

Using decimal literals for bit masks can make the code less readable and obscure the intended bit pattern.
Binary, hexadecimal, or octal literals make the bit pattern more explicit and easier to understand at a glance.

### Example

```
let a = 14 & 6; // Bit pattern is not immediately clear
```

Use instead:

```
let a = 0b1110 & 0b0110;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.94.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+decimal_bitwise_operands)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L208)

decimal\_literal\_representation
[¶](#decimal_literal_representation) 📋 restriction allow
-----------------------------------------------------------------------------------------

### What it does

Warns if there is a better representation for a numeric literal.

### Why restrict this?

Especially for big powers of 2, a hexadecimal representation is usually more
readable than a decimal representation.

### Example

```
`255` => `0xFF`
`65_535` => `0xFFFF`
`4_042_322_160` => `0xF0F0_F0F0`
```

### Configuration

* `literal-representation-threshold`: The lower bound for linting decimal literals

  (default: `16384`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+decimal_literal_representation)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/literal_representation.rs#L12)

declare\_interior\_mutable\_const
[¶](#declare_interior_mutable_const) 📋 suspicious warn
----------------------------------------------------------------------------------------

### What it does

Checks for the declaration of named constant which contain interior mutability.

### Why is this bad?

Named constants are copied at every use site which means any change to their value
will be lost after the newly created value is dropped. e.g.

```
use core::sync::atomic::{AtomicUsize, Ordering};
const ATOMIC: AtomicUsize = AtomicUsize::new(0);
fn add_one() -> usize {
    // This will always return `0` since `ATOMIC` is copied before it's used.
    ATOMIC.fetch_add(1, Ordering::AcqRel)
}
```

If shared modification of the value is desired, a `static` item is needed instead.
If that is not desired, a `const fn` constructor should be used to make it obvious
at the use site that a new value is created.

### Known problems

Prior to `const fn` stabilization this was the only way to provide a value which
could initialize a `static` item (e.g. the `std::sync::ONCE_INIT` constant). In
this case the use of `const` is required and this lint should be suppressed.

There also exists types which contain private fields with interior mutability, but
no way to both create a value as a constant and modify any mutable field using the
type’s public interface (e.g. `bytes::Bytes`). As there is no reasonable way to
scan a crate’s interface to see if this is the case, all such types will be linted.
If this happens use the `ignore-interior-mutability` configuration option to allow
the type.

### Example

```
use std::sync::atomic::{AtomicUsize, Ordering::SeqCst};

const CONST_ATOM: AtomicUsize = AtomicUsize::new(12);
CONST_ATOM.store(6, SeqCst); // the content of the atomic is unchanged
assert_eq!(CONST_ATOM.load(SeqCst), 12); // because the CONST_ATOM in these lines are distinct
```

Use instead:

```
static STATIC_ATOM: AtomicUsize = AtomicUsize::new(15);
STATIC_ATOM.store(9, SeqCst);
assert_eq!(STATIC_ATOM.load(SeqCst), 9); // use a `static` item to refer to the same instance
```

### Configuration

* `ignore-interior-mutability`: A list of paths to types that should be treated as if they do not contain interior mutability

  (default: `["bytes::Bytes"]`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+declare_interior_mutable_const)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/non_copy_const.rs#L106)

default\_constructed\_unit\_structs
[¶](#default_constructed_unit_structs) 📋 complexity warn
--------------------------------------------------------------------------------------------

### What it does

Checks for construction on unit struct using `default`.

### Why is this bad?

This adds code complexity and an unnecessary function call.

### Example

```
#[derive(Default)]
struct S<T> {
    _marker: PhantomData<T>
}

let _: S<i32> = S {
    _marker: PhantomData::default()
};
```

Use instead:

```
struct S<T> {
    _marker: PhantomData<T>
}

let _: S<i32> = S {
    _marker: PhantomData
};
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.71.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+default_constructed_unit_structs)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/default_constructed_unit_structs.rs#L12)

default\_instead\_of\_iter\_empty
[¶](#default_instead_of_iter_empty) 📋 style warn
----------------------------------------------------------------------------------

### What it does

It checks for `std::iter::Empty::default()` and suggests replacing it with
`std::iter::empty()`.

### Why is this bad?

`std::iter::empty()` is the more idiomatic way.

### Example

```
let _ = std::iter::Empty::<usize>::default();
let iter: std::iter::Empty<usize> = std::iter::Empty::default();
```

Use instead:

```
let _ = std::iter::empty::<usize>();
let iter: std::iter::Empty<usize> = std::iter::empty();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.64.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+default_instead_of_iter_empty)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/default_instead_of_iter_empty.rs#L9)

default\_numeric\_fallback
[¶](#default_numeric_fallback) 📋 restriction allow
-----------------------------------------------------------------------------

### What it does

Checks for usage of unconstrained numeric literals which may cause default numeric fallback in type
inference.

Default numeric fallback means that if numeric types have not yet been bound to concrete
types at the end of type inference, then integer type is bound to `i32`, and similarly
floating type is bound to `f64`.

See [RFC0212](https://github.com/rust-lang/rfcs/blob/master/text/0212-restore-int-fallback.md) for more information about the fallback.

### Why restrict this?

To ensure that every numeric type is chosen explicitly rather than implicitly.

### Known problems

This lint is implemented using a custom algorithm independent of rustc’s inference,
which results in many false positives and false negatives.

### Example

```
let i = 10;
let f = 1.23;
```

Use instead:

```
let i = 10_i32;
let f = 1.23_f64;
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.52.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+default_numeric_fallback)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/default_numeric_fallback.rs#L15)

default\_trait\_access
[¶](#default_trait_access) 📋 pedantic allow
------------------------------------------------------------------

### What it does

Checks for literal calls to `Default::default()`.

### Why is this bad?

It’s easier for the reader if the name of the type is used, rather than the
generic `Default`.

### Example

```
let s: String = Default::default();
```

Use instead:

```
let s = String::default();
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+default_trait_access)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/default.rs#L14)

default\_union\_representation
[¶](#default_union_representation) 📋 restriction allow
-------------------------------------------------------------------------------------

### What it does

Displays a warning when a union is declared with the default representation (without a `#[repr(C)]` attribute).

### Why restrict this?

Unions in Rust have unspecified layout by default, despite many people thinking that they
lay out each field at the start of the union (like C does). That is, there are no guarantees
about the offset of the fields for unions with multiple non-ZST fields without an explicitly
specified layout. These cases may lead to undefined behavior in unsafe blocks.

### Example

```
union Foo {
    a: i32,
    b: u32,
}

fn main() {
    let _x: u32 = unsafe {
        Foo { a: 0_i32 }.b // Undefined behavior: `b` is allowed to be padding
    };
}
```

Use instead:

```
#[repr(C)]
union Foo {
    a: i32,
    b: u32,
}

fn main() {
    let _x: u32 = unsafe {
        Foo { a: 0_i32 }.b // Now defined behavior, this is just an i32 -> u32 transmute
    };
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.60.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+default_union_representation)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/default_union_representation.rs#L8)

definition\_in\_module\_root
[¶](#definition_in_module_root) 📋 restriction allow
--------------------------------------------------------------------------------

### What it does

Checks for definitions (structs, functions, traits, etc.) in `mod.rs`
files. `lib.rs` and `main.rs` are not checked.

### Why restrict this?

`mod.rs` is well-suited to acting as a table of contents — listing
submodules and re-exports while leaving definitions to named files.
Naming each file after its primary definition keeps filenames
descriptive and unique, makes editor tabs and search results easier
to scan, and makes the filesystem tree mirror the module tree, so
the file layout is uniquely determined by the module structure.

### Example

```
// stuff/mod.rs
mod bar;
pub struct Foo { /* ... */ }
impl Foo { /* ... */ }
```

Use instead:

```
// stuff/mod.rs
mod bar;
mod foo;
pub use foo::Foo;

// stuff/foo.rs
pub struct Foo { /* ... */ }
impl Foo { /* ... */ }
```

### Notes

This lint is most useful alongside `self_named_module_files`, which
requires `mod.rs` files; together they constrain `mod.rs` to
declarations only. Under `mod_module_files` (which forbids `mod.rs`
entirely) this lint has nothing to fire on.

If a definition’s name matches its parent module’s name, moving it
produces `foo/foo.rs`, which `module_inception` flags — projects
in that situation typically also `allow(module_inception)`.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.99.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+definition_in_module_root)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/definition_in_module_root.rs#L6)

deprecated\_cfg\_attr
[¶](#deprecated_cfg_attr) 📋 complexity warn
-----------------------------------------------------------------

### What it does

Checks for `#[cfg_attr(rustfmt, rustfmt_skip)]` and suggests to replace it
with `#[rustfmt::skip]`.

### Why is this bad?

Since tool\_attributes ([rust-lang/rust#44690](https://github.com/rust-lang/rust/issues/44690))
are stable now, they should be used instead of the old `cfg_attr(rustfmt)` attributes.

### Known problems

This lint doesn’t detect crate level inner attributes, because they get
processed before the PreExpansionPass lints get executed. See
[#3123](https://github.com/rust-lang/rust-clippy/pull/3123#issuecomment-422321765)

### Example

```
#[cfg_attr(rustfmt, rustfmt_skip)]
fn main() { }
```

Use instead:

```
#[rustfmt::skip]
fn main() { }
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.32.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+deprecated_cfg_attr)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/attrs/mod.rs#L107)

deprecated\_clippy\_cfg\_attr
[¶](#deprecated_clippy_cfg_attr) 📋 suspicious warn
--------------------------------------------------------------------------------

### What it does

Checks for `#[cfg_attr(feature = "cargo-clippy", ...)]` and for
`#[cfg(feature = "cargo-clippy")]` and suggests to replace it with
`#[cfg_attr(clippy, ...)]` or `#[cfg(clippy)]`.

### Why is this bad?

This feature has been deprecated for years and shouldn’t be used anymore.

### Example

```
#[cfg(feature = "cargo-clippy")]
struct Bar;
```

Use instead:

```
#[cfg(clippy)]
struct Bar;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.78.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+deprecated_clippy_cfg_attr)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/attrs/mod.rs#L138)

deprecated\_semver
[¶](#deprecated_semver) 📋 correctness deny
-------------------------------------------------------------

### What it does

Checks for `#[deprecated]` annotations with a `since`
field that is not a valid semantic version. Also allows “TBD” to signal
future deprecation.

### Why is this bad?

For checking the version of the deprecation, it must be
a valid semver. Failing that, the contained information is useless.

### Example

```
#[deprecated(since = "forever")]
fn something_else() { /* ... */ }
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+deprecated_semver)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/attrs/mod.rs#L164)

deref\_addrof
[¶](#deref_addrof) 📋 complexity warn
--------------------------------------------------

### What it does

Checks for usage of `*&` and `*&mut` in expressions.

### Why is this bad?

Immediately dereferencing a reference is no-op and
makes the code less clear.

### Known problems

Multiple dereference/addrof pairs are not handled so
the suggested fix for `x = **&&y` is `x = *&y`, which is still incorrect.

### Example

```
let a = f(*&mut b);
let c = *&d;
```

Use instead:

```
let a = f(b);
let c = d;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+deref_addrof)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/reference.rs#L9)

deref\_by\_slicing
[¶](#deref_by_slicing) 📋 restriction allow
-------------------------------------------------------------

### What it does

Checks for slicing expressions which are equivalent to dereferencing the
value.

### Why restrict this?

Some people may prefer to dereference rather than slice.

### Example

```
let vec = vec![1, 2, 3];
let slice = &vec[..];
```

Use instead:

```
let vec = vec![1, 2, 3];
let slice = &*vec;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.61.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+deref_by_slicing)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/redundant_slicing.rs#L14)

derivable\_impls
[¶](#derivable_impls) 📋 complexity warn
--------------------------------------------------------

### What it does

Detects manual `std::default::Default` implementations that are identical to a derived implementation.

### Why is this bad?

It is less concise.

### Example

```
struct Foo {
    bar: bool
}

impl Default for Foo {
    fn default() -> Self {
        Self {
            bar: false
        }
    }
}
```

Use instead:

```
#[derive(Default)]
struct Foo {
    bar: bool
}
```

### Known problems

Derive macros [sometimes use incorrect bounds](https://github.com/rust-lang/rust/issues/26925)
in generic types and the user defined `impl` may be more generalized or
specialized than what derive will produce. This lint can’t detect the manual `impl`
has exactly equal bounds, and therefore this lint is disabled for types with
generic parameters.

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.57.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+derivable_impls)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/derivable_impls.rs#L16)

derive\_ord\_xor\_partial\_ord
[¶](#derive_ord_xor_partial_ord) 📋 correctness deny
----------------------------------------------------------------------------------

### What it does

Lints against manual `PartialOrd` and `Ord` implementations for types with a derived `Ord`
or `PartialOrd` implementation.

### Why is this bad?

The implementation of these traits must agree (for
example for use with `sort`) so it’s probably a bad idea to use a
default-generated `Ord` implementation with an explicitly defined
`PartialOrd`. In particular, the following must hold for any type
implementing `Ord`:

```
k1.cmp(&k2) == k1.partial_cmp(&k2).unwrap()
```

### Example

```
#[derive(Ord, PartialEq, Eq)]
struct Foo;

impl PartialOrd for Foo {
    ...
}
```

Use instead:

```
#[derive(PartialEq, Eq)]
struct Foo;

impl PartialOrd for Foo {
    fn partial_cmp(&self, other: &Foo) -> Option<Ordering> {
       Some(self.cmp(other))
    }
}

impl Ord for Foo {
    ...
}
```

or, if you don’t need a custom ordering:

```
#[derive(Ord, PartialOrd, PartialEq, Eq)]
struct Foo;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.47.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+derive_ord_xor_partial_ord)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/derive/mod.rs#L12)

derive\_partial\_eq\_without\_eq
[¶](#derive_partial_eq_without_eq) 📋 nursery allow
-----------------------------------------------------------------------------------

### What it does

Checks for types that derive `PartialEq` and could implement `Eq`.

### Why is this bad?

If a type `T` derives `PartialEq` and all of its members implement `Eq`,
then `T` can always implement `Eq`. Implementing `Eq` allows `T` to be used
in APIs that require `Eq` types. It also allows structs containing `T` to derive
`Eq` themselves.

### Example

```
#[derive(PartialEq)]
struct Foo {
    i_am_eq: i32,
    i_am_eq_too: Vec<String>,
}
```

Use instead:

```
#[derive(PartialEq, Eq)]
struct Foo {
    i_am_eq: i32,
    i_am_eq_too: Vec<String>,
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.63.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+derive_partial_eq_without_eq)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/derive/mod.rs#L63)

derived\_hash\_with\_manual\_eq
[¶](#derived_hash_with_manual_eq) 📋 correctness deny
------------------------------------------------------------------------------------

### What it does

Lints against manual `PartialEq` implementations for types with a derived `Hash`
implementation.

### Why is this bad?

The implementation of these traits must agree (for
example for use with `HashMap`) so it’s probably a bad idea to use a
default-generated `Hash` implementation with an explicitly defined
`PartialEq`. In particular, the following must hold for any type:

```
k1 == k2 ⇒ hash(k1) == hash(k2)
```

### Example

```
#[derive(Hash)]
struct Foo;

impl PartialEq for Foo {
    ...
}
```

### Past names

* derive\_hash\_xor\_eq

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+derived_hash_with_manual_eq)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/derive/mod.rs#L95)

disallowed\_fields
[¶](#disallowed_fields) 📋 style warn
-------------------------------------------------------

### What it does

Denies the configured fields in clippy.toml

Note: Even though this lint is warn-by-default, it will only trigger if
fields are defined in the clippy.toml file.

### Why is this bad?

Some fields are undesirable in certain contexts, and it’s beneficial to
lint for them as needed.

### Example

An example clippy.toml configuration:

```
disallowed-fields = [
    # Can use a string as the path of the disallowed field.
    "std::ops::Range::start",
    # Can also use an inline table with a `path` key.
    { path = "std::ops::Range::start" },
    # When using an inline table, can add a `reason` for why the field
    # is disallowed.
    { path = "std::ops::Range::start", reason = "The start of the range is not used" },
]
```

```
use std::ops::Range;

let range = Range { start: 0, end: 1 };
println!("{}", range.start); // `start` is disallowed in the config.
```

Use instead:

```
use std::ops::Range;

let range = Range { start: 0, end: 1 };
println!("{}", range.end); // `end` is _not_ disallowed in the config.
```

### Configuration

* `disallowed-fields`: The list of disallowed fields, written as fully qualified paths.

**Fields:**

* `path` (required): the fully qualified path to the field that should be disallowed
* `reason` (optional): explanation why this field is disallowed
* `replacement` (optional): suggested alternative method
* `allow-invalid` (optional, `false` by default): when set to `true`, it will ignore this entry
  if the path doesn’t exist, instead of emitting an error

  (default: `[]`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.95.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+disallowed_fields)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/disallowed_fields.rs#L12)

disallowed\_macros
[¶](#disallowed_macros) 📋 style warn
-------------------------------------------------------

### What it does

Denies the configured macros in clippy.toml

Note: Even though this lint is warn-by-default, it will only trigger if
macros are defined in the clippy.toml file.

### Why is this bad?

Some macros are undesirable in certain contexts, and it’s beneficial to
lint for them as needed.

### Example

An example clippy.toml configuration:

```
disallowed-macros = [
    # Can use a string as the path of the disallowed macro.
    "std::print",
    # Can also use an inline table with a `path` key.
    { path = "std::println" },
    # When using an inline table, can add a `reason` for why the macro
    # is disallowed.
    { path = "serde::Serialize", reason = "no serializing" },
    # This would normally error if the path is incorrect, but with `allow-invalid` = `true`,
    # it will be silently ignored
    { path = "std::invalid_macro", reason = "use alternative instead", allow-invalid = true }
]
```

```
use serde::Serialize;

println!("warns");

// The diagnostic will contain the message "no serializing"
#[derive(Serialize)]
struct Data {
    name: String,
    value: usize,
}
```

### Configuration

* `disallowed-macros`: The list of disallowed macros, written as fully qualified paths.

**Fields:**

* `path` (required): the fully qualified path to the macro that should be disallowed
* `reason` (optional): explanation why this macro is disallowed
* `replacement` (optional): suggested alternative macro
* `allow-invalid` (optional, `false` by default): when set to `true`, it will ignore this entry
  if the path doesn’t exist, instead of emitting an error

  (default: `[]`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.66.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+disallowed_macros)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/disallowed_macros.rs#L19)

disallowed\_methods
[¶](#disallowed_methods) 📋 style warn
---------------------------------------------------------

### What it does

Denies the configured methods and functions in clippy.toml

Note: Even though this lint is warn-by-default, it will only trigger if
methods are defined in the clippy.toml file.

### Why is this bad?

Some methods are undesirable in certain contexts, and it’s beneficial to
lint for them as needed.

### Example

An example clippy.toml configuration:

```
disallowed-methods = [
    # Can use a string as the path of the disallowed method.
    "std::boxed::Box::new",
    # Can also use an inline table with a `path` key.
    { path = "std::time::Instant::now" },
    # When using an inline table, can add a `reason` for why the method
    # is disallowed.
    { path = "std::vec::Vec::leak", reason = "no leaking memory" },
    # Can also add a `replacement` that will be offered as a suggestion.
    { path = "std::sync::Mutex::new", reason = "prefer faster & simpler non-poisonable mutex", replacement = "parking_lot::Mutex::new" },
    # This would normally error if the path is incorrect, but with `allow-invalid` = `true`,
    # it will be silently ignored
    { path = "std::fs::InvalidPath", reason = "use alternative instead", allow-invalid = true },
]
```

```
let xs = vec![1, 2, 3, 4];
xs.leak(); // Vec::leak is disallowed in the config.
// The diagnostic contains the message "no leaking memory".

let _now = Instant::now(); // Instant::now is disallowed in the config.

let _box = Box::new(3); // Box::new is disallowed in the config.
```

Use instead:

```
let mut xs = Vec::new(); // Vec::new is _not_ disallowed in the config.
xs.push(123); // Vec::push is _not_ disallowed in the config.
```

### Past names

* disallowed\_method

### Configuration

* `disallowed-methods`: The list of disallowed methods, written as fully qualified paths.

**Fields:**

* `path` (required): the fully qualified path to the method that should be disallowed
* `reason` (optional): explanation why this method is disallowed
* `replacement` (optional): suggested alternative method
* `allow-invalid` (optional, `false` by default): when set to `true`, it will ignore this entry
  if the path doesn’t exist, instead of emitting an error

  (default: `[]`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+disallowed_methods)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/disallowed_methods.rs#L11)

disallowed\_names
[¶](#disallowed_names) 📋 style warn
-----------------------------------------------------

### What it does

Checks for usage of disallowed names for variables, such
as `foo`.

### Why is this bad?

These names are usually placeholder names and should be
avoided.

### Example

```
let foo = 3.14;
```

### Past names

* blacklisted\_name

### Configuration

* `disallowed-names`: The list of disallowed names to lint about. NB: `bar` is not here since it has legitimate uses. The value
  `".."` can be used as part of the list to indicate that the configured values should be appended to the
  default configuration of Clippy. By default, any configuration will replace the default value.

  (default: `["foo", "baz", "quux"]`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+disallowed_names)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/disallowed_names.rs#L9)

disallowed\_script\_idents
[¶](#disallowed_script_idents) 📋 restriction allow
-----------------------------------------------------------------------------

### What it does

Checks for usage of unicode scripts other than those explicitly allowed
by the lint config.

This lint doesn’t take into account non-text scripts such as `Unknown` and `Linear_A`.
It also ignores the `Common` script type.
While configuring, be sure to use official script name [aliases](http://www.unicode.org/reports/tr24/tr24-31.html#Script_Value_Aliases) from
[the list of supported scripts](https://www.unicode.org/iso15924/iso15924-codes.html).

See also: [`non_ascii_idents`](https://doc.rust-lang.org/rustc/lints/listing/allowed-by-default.html#non-ascii-idents).

### Why restrict this?

It may be not desired to have many different scripts for
identifiers in the codebase.

Note that if you only want to allow typical English, you might want to use
built-in [`non_ascii_idents`](https://doc.rust-lang.org/rustc/lints/listing/allowed-by-default.html#non-ascii-idents) lint instead.

### Example

```
// Assuming that `clippy.toml` contains the following line:
// allowed-scripts = ["Latin", "Cyrillic"]
let counter = 10; // OK, latin is allowed.
let счётчик = 10; // OK, cyrillic is allowed.
let zähler = 10; // OK, it's still latin.
let カウンタ = 10; // Will spawn the lint.
```

### Configuration

* `allowed-scripts`: The list of unicode scripts allowed to be used in the scope.

  (default: `["Latin"]`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.55.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+disallowed_script_idents)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/disallowed_script_idents.rs#L8)

disallowed\_types
[¶](#disallowed_types) 📋 style warn
-----------------------------------------------------

### What it does

Denies the configured types in clippy.toml.

Note: Even though this lint is warn-by-default, it will only trigger if
types are defined in the clippy.toml file.

### Why is this bad?

Some types are undesirable in certain contexts.

### Example:

An example clippy.toml configuration:

```
disallowed-types = [
    # Can use a string as the path of the disallowed type.
    "std::collections::BTreeMap",
    # Can also use an inline table with a `path` key.
    { path = "std::net::TcpListener" },
    # When using an inline table, can add a `reason` for why the type
    # is disallowed.
    { path = "std::net::Ipv4Addr", reason = "no IPv4 allowed" },
    # Can also add a `replacement` that will be offered as a suggestion.
    { path = "std::sync::Mutex", reason = "prefer faster & simpler non-poisonable mutex", replacement = "parking_lot::Mutex" },
    # This would normally error if the path is incorrect, but with `allow-invalid` = `true`,
    # it will be silently ignored
    { path = "std::invalid::Type", reason = "use alternative instead", allow-invalid = true }
]
```

```
use std::collections::BTreeMap;
// or its use
let x = std::collections::BTreeMap::new();
```

Use instead:

```
// A similar type that is allowed by the config
use std::collections::HashMap;
```

### Past names

* disallowed\_type

### Configuration

* `disallowed-types`: The list of disallowed types, written as fully qualified paths.

**Fields:**

* `path` (required): the fully qualified path to the type that should be disallowed
* `reason` (optional): explanation why this type is disallowed
* `replacement` (optional): suggested alternative type
* `allow-invalid` (optional, `false` by default): when set to `true`, it will ignore this entry
  if the path doesn’t exist, instead of emitting an error

  (default: `[]`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.55.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+disallowed_types)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/disallowed_types.rs#L13)

diverging\_sub\_expression
[¶](#diverging_sub_expression) 📋 complexity warn
---------------------------------------------------------------------------

### What it does

Checks for diverging calls that are not match arms or
statements.

### Why is this bad?

It is often confusing to read. In addition, the
sub-expression evaluation order for Rust is not well documented.

### Known problems

Someone might want to use `some_bool || panic!()` as a
shorthand.

### Example

```
let a = b() || panic!() || c();
// `c()` is dead, `panic!()` is only called if `b()` returns `false`
let x = (a, b, c, panic!());
// can simply be replaced by `panic!()`
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+diverging_sub_expression)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/mixed_read_write_in_expression.rs#L10)

doc\_broken\_link
[¶](#doc_broken_link) 📋 pedantic allow
--------------------------------------------------------

### What it does

Checks the doc comments have unbroken links, mostly caused
by bad formatted links such as broken across multiple lines.

### Why is this bad?

Because documentation generated by rustdoc will be broken
since expected links won’t be links and just text.

### Examples

This link is broken:

```
/// [example of a bad link](https://
/// github.com/rust-lang/rust-clippy/)
pub fn do_something() {}
```

It shouldn’t be broken across multiple lines to work:

```
/// [example of a good link](https://github.com/rust-lang/rust-clippy/)
pub fn do_something() {}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.90.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+doc_broken_link)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L40)

doc\_comment\_double\_space\_linebreaks
[¶](#doc_comment_double_space_linebreaks) 📋 pedantic allow
--------------------------------------------------------------------------------------------------

### What it does

Detects doc comments that use double spaces as hard line break, instead of backslash (`\`).

### Why is this bad?

Double spaces, when used as hard line break in doc comments, can be difficult to see, and may
accidentally be removed during automatic formatting or manual refactoring. The use of a backslash (`\`)
is clearer in this regard.

### Example

The two replacement dots (`··`) in this example represent a double space.

```
/// This function adds two numbers and returns the result··
/// Overflow can occur when the max value is exceeded.
fn add(l: i32, r: i32) -> i32 {
    l + r
}
```

Use instead:

```
/// This function adds two numbers and returns the result\
/// Overflow can occur when the max value is exceeded.
fn add(l: i32, r: i32) -> i32 {
    l + r
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.87.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+doc_comment_double_space_linebreaks)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L68)

doc\_include\_without\_cfg
[¶](#doc_include_without_cfg) 📋 restriction allow
----------------------------------------------------------------------------

### What it does

Checks if included files in doc comments are included only for `cfg(doc)`.

### Why restrict this?

These files are not useful for compilation but will still be included.
Also, if any of these non-source code file is updated, it will trigger a
recompilation.

### Known problems

Excluding this will currently result in the file being left out if
the item’s docs are inlined from another crate. This may be fixed in a
future version of rustdoc.

### Example

```
#![doc = include_str!("some_file.md")]
```

Use instead:

```
#![cfg_attr(doc, doc = include_str!("some_file.md"))]
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.85.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+doc_include_without_cfg)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L101)

doc\_lazy\_continuation
[¶](#doc_lazy_continuation) 📋 style warn
----------------------------------------------------------------

### What it does

In CommonMark Markdown, the language used to write doc comments, a
paragraph nested within a list or block quote does not need any line
after the first one to be indented or marked. The specification calls
this a “lazy paragraph continuation.”

### Why is this bad?

This is easy to write but hard to read. Lazy continuations makes
unintended markers hard to see, and make it harder to deduce the
document’s intended structure.

### Example

This table is probably intended to have two rows,
but it does not. It has zero rows, and is followed by
a block quote.

```
/// Range | Description
/// ----- | -----------
/// >= 1  | fully opaque
/// < 1   | partially see-through
fn set_opacity(opacity: f32) {}
```

Fix it by escaping the marker:

```
/// Range | Description
/// ----- | -----------
/// \>= 1 | fully opaque
/// < 1   | partially see-through
fn set_opacity(opacity: f32) {}
```

This example is actually intended to be a list:

```
/// * Do nothing.
/// * Then do something. Whatever it is needs done,
/// it should be done right now.
```

Fix it by indenting the list contents:

```
/// * Do nothing.
/// * Then do something. Whatever it is needs done,
///   it should be done right now.
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.80.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+doc_lazy_continuation)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L130)

doc\_link\_code
[¶](#doc_link_code) 📋 nursery allow
---------------------------------------------------

### What it does

Checks for links with code directly adjacent to code text:
`` [`MyItem`]`<`[`u32`]`>` ``.

### Why is this bad?

It can be written more simply using HTML-style `<code>` tags.

### Example

```
//! [`first`](x)`second`
```

Use instead:

```
//! <code>[first](x)second</code>
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.87.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+doc_link_code)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L187)

doc\_link\_with\_quotes
[¶](#doc_link_with_quotes) 📋 pedantic allow
-------------------------------------------------------------------

### What it does

Detects the syntax `['foo']` in documentation comments (notice quotes instead of backticks)
outside of code blocks

### Why is this bad?

It is likely a typo when defining an intra-doc link

### Example

```
/// See also: ['foo']
fn bar() {}
```

Use instead:

```
/// See also: [`foo`]
fn bar() {}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.63.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+doc_link_with_quotes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L209)

doc\_markdown
[¶](#doc_markdown) 📋 pedantic allow
-------------------------------------------------

### What it does

Checks for the presence of `_`, `::` or camel-case words
outside ticks in documentation.

### Why is this bad?

*Rustdoc* supports markdown formatting, `_`, `::` and
camel-case probably indicates some code which should be included between
ticks. `_` can also be used for emphasis in markdown, this lint tries to
consider that.

### Known problems

Lots of bad docs won’t be fixed, what the lint checks
for is limited, and there are still false positives. HTML elements and their
content are not linted.

In addition, when writing documentation comments, including `[]` brackets
inside a link text would trip the parser. Therefore, documenting link with
`[`SmallVec<[T; INLINE\_CAPACITY]>`]` and then [`SmallVec<[T; INLINE_CAPACITY]>`]: SmallVec
would fail.

### Examples

```
/// Do something with the foo_bar parameter. See also
/// that::other::module::foo.
// ^ `foo_bar` and `that::other::module::foo` should be ticked.
fn doit(foo_bar: usize) {}
```

```
// Link text with `[]` brackets should be written as following:
/// Consume the array and return the inner
/// [`SmallVec<[T; INLINE_CAPACITY]>`][SmallVec].
/// [SmallVec]: SmallVec
fn main() {}
```

### Configuration

* `doc-valid-idents`: The list of words this lint should not consider as identifiers needing ticks. The value
  `".."` can be used as part of the list to indicate that the configured values should be appended to the
  default configuration of Clippy. By default, any configuration will replace the default value. For example:

* `doc-valid-idents = ["ClipPy"]` would replace the default list with `["ClipPy"]`.
* `doc-valid-idents = ["ClipPy", ".."]` would append `ClipPy` to the default list.

  (default: `["KiB", "MiB", "GiB", "TiB", "PiB", "EiB", "MHz", "GHz", "THz", "AccessKit", "CoAP", "CoreFoundation", "CoreGraphics", "CoreText", "DevOps", "Direct2D", "Direct3D", "DirectWrite", "DirectX", "ECMAScript", "GPLv2", "GPLv3", "GitHub", "GitLab", "IPv4", "IPv6", "InfiniBand", "RoCE", "ClojureScript", "CoffeeScript", "JavaScript", "PostScript", "PureScript", "TypeScript", "PowerPC", "PowerShell", "WebAssembly", "NaN", "NaNs", "OAuth", "GraphQL", "SQLite", "MySQL", "PostgreSQL", "MariaDB", "MongoDB", "OCaml", "OpenAL", "OpenDNS", "OpenGL", "OpenMP", "OpenSSH", "OpenSSL", "OpenStreetMap", "OpenTelemetry", "OpenType", "WebAuthn", "WebGL", "WebGL2", "WebGPU", "WebRTC", "WebSocket", "WebTransport", "WebP", "OpenExr", "YCbCr", "sRGB", "TensorFlow", "TrueType", "iOS", "macOS", "FreeBSD", "NetBSD", "OpenBSD", "NixOS", "TeX", "LaTeX", "BibTeX", "BibLaTeX", "MinGW", "CamelCase"]`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+doc_markdown)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L232)

doc\_nested\_refdefs
[¶](#doc_nested_refdefs) 📋 suspicious warn
---------------------------------------------------------------

### What it does

Warns if a link reference definition appears at the start of a
list item or quote.

### Why is this bad?

This is probably intended as an intra-doc link. If it is really
supposed to be a reference definition, it can be written outside
of the list item or quote.

### Example

```
//! - [link]: description
```

Use instead:

```
//! - [link][]: description (for intra-doc link)
//!
//! [link]: destination (for link reference definition)
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.85.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+doc_nested_refdefs)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L274)

doc\_overindented\_list\_items
[¶](#doc_overindented_list_items) 📋 style warn
-----------------------------------------------------------------------------

### What it does

Detects overindented list items in doc comments where the continuation
lines are indented more than necessary.

### Why is this bad?

Overindented list items in doc comments can lead to inconsistent and
poorly formatted documentation when rendered. Excessive indentation may
cause the text to be misinterpreted as a nested list item or code block,
affecting readability and the overall structure of the documentation.

### Example

```
/// - This is the first item in a list
///      and this line is overindented.
```

Fixes this into:

```
/// - This is the first item in a list
///   and this line is overindented.
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.86.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+doc_overindented_list_items)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L300)

doc\_paragraphs\_missing\_punctuation
[¶](#doc_paragraphs_missing_punctuation) 📋 restriction allow
--------------------------------------------------------------------------------------------------

### What it does

Checks for doc comments whose paragraphs do not end with a period or another punctuation mark.
Various Markdowns constructs are taken into account to avoid false positives.

### Why is this bad?

A project may wish to enforce consistent doc comments by making sure paragraphs end with a
punctuation mark.

### Example

```
/// Returns a random number
///
/// It was chosen by a fair dice roll
```

Use instead:

```
/// Returns a random number.
///
/// It was chosen by a fair dice roll.
```

### Terminal punctuation marks

This lint treats these characters as end markers: ‘.’, ‘?’, ‘!’, ‘…’ and ‘:’.

The colon is not exactly a terminal punctuation mark, but this is required for paragraphs that
introduce a table or a list for example.

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.93.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+doc_paragraphs_missing_punctuation)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L333)

doc\_suspicious\_footnotes
[¶](#doc_suspicious_footnotes) 📋 suspicious warn
---------------------------------------------------------------------------

### What it does

Detects syntax that looks like a footnote reference.

Rustdoc footnotes are compatible with GitHub-Flavored Markdown (GFM).
GFM does not parse a footnote reference unless its definition also
exists. This lint checks for footnote references with missing
definitions, unless it thinks you’re writing a regex.

### Why is this bad?

This probably means that a footnote was meant to exist,
but was not written.

### Example

```
/// This is not a footnote[^1], because no definition exists.
fn my_fn() {}
```

Use instead:

```
/// This is a footnote[^1].
///
/// [^1]: defined here
fn my_fn() {}
```

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.89.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+doc_suspicious_footnotes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L368)

double\_comparisons
[¶](#double_comparisons) 📋 complexity warn
--------------------------------------------------------------

### What it does

Checks for double comparisons that could be simplified to a single expression.

### Why is this bad?

Readability.

### Example

```
if x == y || x < y {}
```

Use instead:

```
if x <= y {}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+double_comparisons)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L230)

double\_ended\_iterator\_last
[¶](#double_ended_iterator_last) 📋 perf warn
--------------------------------------------------------------------------

### What it does

Checks for `Iterator::last` being called on a `DoubleEndedIterator`, which can be replaced
with `DoubleEndedIterator::next_back`.

### Why is this bad?

`Iterator::last` is implemented by consuming the iterator, which is unnecessary if
the iterator is a `DoubleEndedIterator`. Since Rust traits do not allow specialization,
`Iterator::last` cannot be optimized for `DoubleEndedIterator`.

### Example

```
let last_arg = "echo hello world".split(' ').last();
```

Use instead:

```
let last_arg = "echo hello world".split(' ').next_back();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.86.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+double_ended_iterator_last)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L546)

double\_must\_use
[¶](#double_must_use) 📋 style warn
----------------------------------------------------

### What it does

Checks for a `#[must_use]` attribute without
further information on functions and methods that return a type already
considered as `#[must_use]`.

### Why is this bad?

The attribute isn’t needed. Not using the result
will already be reported. Alternatively, one can add some text to the
attribute to improve the lint message.

### Examples

```
#[must_use]
fn double_must_use() -> Result<(), ()> {
    unimplemented!();
}
```

### Note

The compiler may consider a type as being indirectly `#[must_use]`. For
example, although `Box<_>` itself is not `#[must_use]`, `Box<T>` will be
considered `#[must_use]` if `T` is.

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.40.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+double_must_use)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/functions/mod.rs#L23)

double\_parens
[¶](#double_parens) 📋 complexity warn
----------------------------------------------------

### What it does

Checks for unnecessary double parentheses.

### Why is this bad?

This makes code harder to read and might indicate a
mistake.

### Example

```
fn simple_double_parens() -> i32 {
    ((0))
}

foo((0));
```

Use instead:

```
fn simple_no_parens() -> i32 {
    (0)
}

foo(0);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+double_parens)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/double_parens.rs#L7)

drain\_collect
[¶](#drain_collect) 📋 perf warn
----------------------------------------------

### What it does

Checks for calls to `.drain()` that clear the collection, immediately followed by a call to `.collect()`.

> “Collection” in this context refers to any type with a `drain` method:
> `Vec`, `VecDeque`, `BinaryHeap`, `HashSet`,`HashMap`, `String`

### Why is this bad?

Using `mem::take` is faster as it avoids the allocation.
When using `mem::take`, the old collection is replaced with an empty one and ownership of
the old collection is returned.

### Known issues

`mem::take(&mut vec)` is almost equivalent to `vec.drain(..).collect()`, except that
it also moves the **capacity**. The user might have explicitly written it this way
to keep the capacity on the original `Vec`.

### Example

```
fn remove_all(v: &mut Vec<i32>) -> Vec<i32> {
    v.drain(..).collect()
}
```

Use instead:

```
use std::mem;
fn remove_all(v: &mut Vec<i32>) -> Vec<i32> {
    mem::take(v)
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+drain_collect)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L572)

drop\_non\_drop
[¶](#drop_non_drop) 📋 suspicious warn
-----------------------------------------------------

### What it does

Checks for calls to `std::mem::drop` with a value that does not implement `Drop`.

### Why is this bad?

Calling `std::mem::drop` is no different than dropping such a type. A different value may
have been intended.

### Example

```
struct Foo;
let x = Foo;
std::mem::drop(x);
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.62.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+drop_non_drop)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/drop_forget_ref.rs#L11)

duplicate\_mod
[¶](#duplicate_mod) 📋 suspicious warn
----------------------------------------------------

### What it does

Checks for files that are included as modules multiple times.

### Why is this bad?

Loading a file as a module more than once causes it to be compiled
multiple times, taking longer and putting duplicate content into the
module tree.

### Example

```
// lib.rs
mod a;
mod b;
```

```
// a.rs
#[path = "./b.rs"]
mod b;
```

Use instead:

```
// lib.rs
mod a;
mod b;
```

```
// a.rs
use crate::b;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.63.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+duplicate_mod)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/duplicate_mod.rs#L10)

duplicate\_underscore\_argument
[¶](#duplicate_underscore_argument) 📋 style warn
--------------------------------------------------------------------------------

### What it does

Checks for function arguments having the similar names
differing by an underscore.

### Why is this bad?

It affects code readability.

### Example

```
fn foo(a: i32, _a: i32) {}
```

Use instead:

```
fn bar(a: i32, _b: i32) {}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+duplicate_underscore_argument)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/functions/mod.rs#L53)

duplicated\_attributes
[¶](#duplicated_attributes) 📋 suspicious warn
--------------------------------------------------------------------

### What it does

Checks for attributes that appear two or more times.

### Why is this bad?

Repeating an attribute on the same item (or globally on the same crate)
is unnecessary and doesn’t have an effect.

### Example

```
#[allow(dead_code)]
#[allow(dead_code)]
fn foo() {}
```

Use instead:

```
#[allow(dead_code)]
fn foo() {}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.79.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+duplicated_attributes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/attrs/mod.rs#L185)

duration\_suboptimal\_units
[¶](#duration_suboptimal_units) 📋 pedantic allow
----------------------------------------------------------------------------

### What it does

Checks for instances where a `std::time::Duration` is constructed using a smaller time unit
when the value could be expressed more clearly using a larger unit.

For literal values that would convert to 10 or fewer of the larger unit,
this lint does not apply.

### Why is this bad?

Using a smaller unit for a duration that is evenly divisible by a larger unit reduces
readability. Readers have to mentally convert values, which can be error-prone and makes
the code less clear.

### Example

```
use std::time::Duration;

let dur = Duration::from_millis(50_000);
let dur = Duration::from_secs(1800);
let dur = Duration::from_mins(10 * 60);
```

Use instead:

```
use std::time::Duration;

let dur = Duration::from_secs(50);
let dur = Duration::from_mins(30);
let dur = Duration::from_hours(10);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.95.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+duration_suboptimal_units)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/duration_suboptimal_units.rs#L16)

duration\_subsec
[¶](#duration_subsec) 📋 complexity warn
--------------------------------------------------------

### What it does

Checks for calculation of subsecond microseconds or milliseconds
from other `Duration` methods.

### Why is this bad?

It’s more concise to call `Duration::subsec_micros()` or
`Duration::subsec_millis()` than to calculate them.

### Example

```
let micros = duration.subsec_nanos() / 1_000;
let millis = duration.subsec_nanos() / 1_000_000;
```

Use instead:

```
let micros = duration.subsec_micros();
let millis = duration.subsec_millis();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+duration_subsec)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L258)

eager\_transmute
[¶](#eager_transmute) 📋 correctness deny
---------------------------------------------------------

### What it does

Checks for integer validity checks, followed by a transmute that is (incorrectly) evaluated
eagerly (e.g. using `bool::then_some`).

### Why is this bad?

Eager evaluation means that the `transmute` call is executed regardless of whether the condition is true or false.
This can introduce unsoundness and other subtle bugs.

### Example

Consider the following function which is meant to convert an unsigned integer to its enum equivalent via transmute.

```
#[repr(u8)]
enum Opcode {
    Add = 0,
    Sub = 1,
    Mul = 2,
    Div = 3
}

fn int_to_opcode(op: u8) -> Option<Opcode> {
    (op < 4).then_some(unsafe { std::mem::transmute(op) })
}
```

This may appear fine at first given that it checks that the `u8` is within the validity range of the enum,
*however* the transmute is evaluated eagerly, meaning that it executes even if `op >= 4`!

This makes the function unsound, because it is possible for the caller to cause undefined behavior
(creating an enum with an invalid bitpattern) entirely in safe code only by passing an incorrect value,
which is normally only a bug that is possible in unsafe code.

One possible way in which this can go wrong practically is that the compiler sees it as:

```
let temp: Foo = unsafe { std::mem::transmute(op) };
(0 < 4).then_some(temp)
```

and optimizes away the `(0 < 4)` check based on the assumption that since a `Foo` was created from `op` with the validity range `0..3`,
it is **impossible** for this condition to be false.

In short, it is possible for this function to be optimized in a way that makes it [never return `None`](https://godbolt.org/z/ocrcenevq),
even if passed the value `4`.

This can be avoided by instead using lazy evaluation. For the example above, this should be written:

```
fn int_to_opcode(op: u8) -> Option<Opcode> {
    (op < 4).then(|| unsafe { std::mem::transmute(op) })
             ^^^^ ^^ `bool::then` only executes the closure if the condition is true!
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.77.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+eager_transmute)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/transmute/mod.rs#L47)

elidable\_lifetime\_names
[¶](#elidable_lifetime_names) 📋 pedantic allow
------------------------------------------------------------------------

### What it does

Checks for lifetime annotations which can be replaced with anonymous lifetimes (`'_`).

### Why is this bad?

The additional lifetimes can make the code look more complicated.

### Known problems

This lint ignores functions with `where` clauses that reference
lifetimes to prevent false positives.

### Example

```
fn f<'a>(x: &'a str) -> Chars<'a> {
    x.chars()
}
```

Use instead:

```
fn f(x: &str) -> Chars<'_> {
    x.chars()
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.87.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+elidable_lifetime_names)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/lifetimes.rs#L30)

else\_if\_without\_else
[¶](#else_if_without_else) 📋 restriction allow
----------------------------------------------------------------------

### What it does

Checks for usage of if expressions with an `else if` branch,
but without a final `else` branch.

### Why restrict this?

Some coding guidelines require this (e.g., MISRA-C:2004 Rule 14.10).

### Example

```
if x.is_positive() {
    a();
} else if x.is_negative() {
    b();
}
```

Use instead:

```
if x.is_positive() {
    a();
} else if x.is_negative() {
    b();
} else {
    // We don't care about zero.
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+else_if_without_else)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/else_if_without_else.rs#L5)

empty\_docs
[¶](#empty_docs) 📋 suspicious warn
----------------------------------------------

### What it does

Detects documentation that is empty.

### Why is this bad?

Empty docs clutter code without adding value, reducing readability and maintainability.

### Example

```
///
fn returns_true() -> bool {
    true
}
```

Use instead:

```
fn returns_true() -> bool {
    true
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.78.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+empty_docs)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L399)

empty\_drop
[¶](#empty_drop) 📋 restriction allow
------------------------------------------------

### What it does

Checks for empty `Drop` implementations.

### Why restrict this?

Empty `Drop` implementations have no effect when dropping an instance of the type. They are
most likely useless. However, an empty `Drop` implementation prevents a type from being
destructured, which might be the intention behind adding the implementation as a marker.

### Example

```
struct S;

impl Drop for S {
    fn drop(&mut self) {}
}
```

Use instead:

```
struct S;
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.62.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+empty_drop)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/empty_drop.rs#L7)

empty\_enum\_variants\_with\_brackets
[¶](#empty_enum_variants_with_brackets) 📋 restriction allow
-------------------------------------------------------------------------------------------------

### What it does

Finds enum variants without fields that are declared with empty brackets.

### Why restrict this?

Empty brackets after a enum variant declaration are redundant and can be omitted,
and it may be desirable to do so consistently for style.

However, removing the brackets also introduces a public constant named after the variant,
so this is not just a syntactic simplification but an API change, and adding them back
is a *breaking* API change.

### Example

```
enum MyEnum {
    HasData(u8),
    HasNoData(),       // redundant parentheses
    NoneHereEither {}, // redundant braces
}
```

Use instead:

```
enum MyEnum {
    HasData(u8),
    HasNoData,
    NoneHereEither,
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.77.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+empty_enum_variants_with_brackets)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/empty_with_brackets.rs#L16)

empty\_enums
[¶](#empty_enums) 📋 nursery allow
----------------------------------------------

### What it does

Checks for `enum`s with no variants, which therefore are uninhabited types
(cannot be instantiated).

### Why is this bad?

* If you only want a type which can’t be instantiated, you should use [`!`](https://doc.rust-lang.org/std/primitive.never.html)
  (the primitive type “never”), because [`!`](https://doc.rust-lang.org/std/primitive.never.html) has more extensive compiler support
  (type inference, etc.) and implementations of common traits.
* If you need to introduce a distinct type, consider using a [newtype](https://doc.rust-lang.org/book/ch19-04-advanced-types.html#using-the-newtype-pattern-for-type-safety-and-abstraction) `struct`
  containing [`!`](https://doc.rust-lang.org/std/primitive.never.html) instead (`struct MyType(pub !)`), because it is more idiomatic
  to use a `struct` rather than an `enum` when an `enum` is unnecessary.

  If you do this, note that the [visibility](https://doc.rust-lang.org/reference/visibility-and-privacy.html) of the [`!`](https://doc.rust-lang.org/std/primitive.never.html) field determines whether
  the uninhabitedness is visible in documentation, and whether it can be pattern
  matched to mark code unreachable. If the field is not visible, then the struct
  acts like any other struct with private fields.

For further information, visit
[the never type’s documentation](https://doc.rust-lang.org/std/primitive.never.html).

### Example

```
enum CannotExist {}
```

Use instead:

```
/// Use the `!` type directly...
type CannotExist = !;

/// ...or define a newtype which is distinct.
struct CannotExist2(pub !);
```

### Past names

* empty\_enum

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+empty_enums)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/empty_enums.rs#L6)

empty\_line\_after\_doc\_comments
[¶](#empty_line_after_doc_comments) 📋 suspicious warn
---------------------------------------------------------------------------------------

### What it does

Checks for empty lines after doc comments.

### Why is this bad?

The doc comment may have meant to be an inner doc comment, regular
comment or applied to some old code that is now commented out. If it was
intended to be a doc comment, then the empty line should be removed.

### Example

```
/// Some doc comment with a blank line after it.

fn f() {}

/// Docs for `old_code`
// fn old_code() {}

fn new_code() {}
```

Use instead:

```
//! Convert it to an inner doc comment

// Or a regular comment

/// Or remove the empty line
fn f() {}

// /// Docs for `old_code`
// fn old_code() {}

fn new_code() {}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.70.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+empty_line_after_doc_comments)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/empty_line_after.rs#L14)

empty\_line\_after\_outer\_attr
[¶](#empty_line_after_outer_attr) 📋 suspicious warn
-----------------------------------------------------------------------------------

### What it does

Checks for empty lines after outer attributes

### Why is this bad?

The attribute may have meant to be an inner attribute (`#![attr]`). If
it was meant to be an outer attribute (`#[attr]`) then the empty line
should be removed

### Example

```
#[allow(dead_code)]

fn not_quite_good_code() {}
```

Use instead:

```
// Good (as inner attribute)
#![allow(dead_code)]

fn this_is_fine() {}

// or

// Good (as outer attribute)
#[allow(dead_code)]
fn this_is_fine_too() {}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+empty_line_after_outer_attr)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/empty_line_after.rs#L55)

empty\_loop
[¶](#empty_loop) 📋 suspicious warn
----------------------------------------------

### What it does

Checks for empty `loop` expressions.

### Why is this bad?

These busy loops burn CPU cycles without doing
anything. It is *almost always* a better idea to `panic!` than to have
a busy loop.

If panicking isn’t possible, think of the environment and either:

* block on something
* sleep the thread for some microseconds
* yield or pause the thread

For `std` targets, this can be done with
[`std::thread::sleep`](https://doc.rust-lang.org/std/thread/fn.sleep.html)
or [`std::thread::yield_now`](https://doc.rust-lang.org/std/thread/fn.yield_now.html).

For `no_std` targets, doing this is more complicated, especially because
`#[panic_handler]`s can’t panic. To stop/pause the thread, you will
probably need to invoke some target-specific intrinsic. Examples include:

* [`x86_64::instructions::hlt`](https://docs.rs/x86_64/0.12.2/x86_64/instructions/fn.hlt.html)
* [`cortex_m::asm::wfi`](https://docs.rs/cortex-m/0.6.3/cortex_m/asm/fn.wfi.html)

### Example

```
loop {}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+empty_loop)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L81)

empty\_structs\_with\_brackets
[¶](#empty_structs_with_brackets) 📋 restriction allow
------------------------------------------------------------------------------------

### What it does

Finds structs without fields (a so-called “empty struct”) that are declared with brackets.

### Why restrict this?

Empty brackets after a struct declaration can be omitted,
and it may be desirable to do so consistently for style.

However, removing the brackets also introduces a public constant named after the struct,
so this is not just a syntactic simplification but an API change, and adding them back
is a *breaking* API change.

### Example

```
struct Cookie {}
struct Biscuit();
```

Use instead:

```
struct Cookie;
struct Biscuit;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.62.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+empty_structs_with_brackets)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/empty_with_brackets.rs#L51)

enum\_clike\_unportable\_variant
[¶](#enum_clike_unportable_variant) 📋 correctness deny
---------------------------------------------------------------------------------------

### What it does

Checks for C-like enumerations that are
`repr(isize/usize)` and have values that don’t fit into an `i32`.

### Why is this bad?

This will truncate the variant value on 32 bit
architectures, but works fine on 64 bit.

### Example

```
#[repr(usize)]
enum NonPortable {
    X = 0x1_0000_0000,
    Y = 0,
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+enum_clike_unportable_variant)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/enum_clike.rs#L8)

enum\_glob\_use
[¶](#enum_glob_use) 📋 pedantic allow
----------------------------------------------------

### What it does

Checks for `use Enum::*`.

### Why is this bad?

It is usually better style to use the prefixed name of
an enumeration variant, rather than importing variants.

### Known problems

Old-style enumerations that prefix the variants are
still around.

### Example

```
use std::cmp::Ordering::*;

foo(Less);
```

Use instead:

```
use std::cmp::Ordering;

foo(Ordering::Less)
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+enum_glob_use)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/wildcard_imports.rs#L14)

enum\_variant\_names
[¶](#enum_variant_names) 📋 style warn
----------------------------------------------------------

### What it does

Detects enumeration variants that are prefixed or suffixed
by the same characters.

### Why is this bad?

Enumeration variant names should specify their variant,
not repeat the enumeration name.

### Limitations

Characters with no casing will be considered when comparing prefixes/suffixes
This applies to numbers and non-ascii characters without casing
e.g. `Foo1` and `Foo2` is considered to have different prefixes
(the prefixes are `Foo1` and `Foo2` respectively), as also `Bar螃`, `Bar蟹`

### Example

```
enum Cake {
    BlackForestCake,
    HummingbirdCake,
    BattenbergCake,
}
```

Use instead:

```
enum Cake {
    BlackForest,
    Hummingbird,
    Battenberg,
}
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)
* `enum-variant-name-threshold`: The minimum number of enum variants for the lints about variant names to trigger

  (default: `3`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+enum_variant_names)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/item_name_repetitions.rs#L10)

eq\_op
[¶](#eq_op) 📋 correctness deny
-------------------------------------

### What it does

Checks for equal operands to comparison, logical and
bitwise, difference and division binary operators (`==`, `>`, etc., `&&`,
`||`, `&`, `|`, `^`, `-` and `/`).

### Why is this bad?

This is usually just a typo or a copy and paste error.

### Known problems

False negatives: We had some false positives regarding
calls (notably [racer](https://github.com/phildawes/racer) had one instance
of `x.pop() && x.pop()`), so we removed matching any function or method
calls. We may introduce a list of known pure functions in the future.

### Example

```
if x + 1 == x + 1 {}

// or

assert_eq!(a, a);
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+eq_op)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L288)

equatable\_if\_let
[¶](#equatable_if_let) 📋 nursery allow
---------------------------------------------------------

### What it does

Checks for pattern matchings that can be expressed using equality.

### Why is this bad?

* It reads better and has less cognitive load because equality won’t cause binding.
* It is a [Yoda condition](https://en.wikipedia.org/wiki/Yoda_conditions). Yoda conditions are widely
  criticized for increasing the cognitive load of reading the code.
* Equality is a simple bool expression and can be merged with `&&` and `||` and
  reuse if blocks

### Example

```
if let Some(2) = x {
    do_thing();
}
```

Use instead:

```
if x == Some(2) {
    do_thing();
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.57.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+equatable_if_let)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/equatable_if_let.rs#L10)

erasing\_op
[¶](#erasing_op) 📋 correctness deny
-----------------------------------------------

### What it does

Checks for erasing operations, e.g., `x * 0`.

### Why is this bad?

The whole expression can be replaced by zero.
This is most likely not the intended outcome and should probably be
corrected

### Example

```
let x = 1;
0 / x;
0 * x;
x & 0;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+erasing_op)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L320)

err\_expect
[¶](#err_expect) 📋 style warn
-----------------------------------------

### What it does

Checks for `.err().expect()` calls on the `Result` type.

### Why is this bad?

`.expect_err()` can be called directly to avoid the extra type conversion from `err()`.

### Example

```
let x: Result<u32, &str> = Ok(10);
x.err().expect("Testing err().expect()");
```

Use instead:

```
let x: Result<u32, &str> = Ok(10);
x.expect_err("Testing expect_err");
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.62.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+err_expect)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L608)

error\_impl\_error
[¶](#error_impl_error) 📋 restriction allow
-------------------------------------------------------------

### What it does

Checks for types named `Error` that implement `Error`.

### Why restrict this?

It can become confusing when a codebase has 20 types all named `Error`, requiring either
aliasing them in the `use` statement or qualifying them like `my_module::Error`. This
hinders comprehension, as it requires you to memorize every variation of importing `Error`
used across a codebase.

### Example

```
#[derive(Debug)]
pub enum Error { ... }

impl std::fmt::Display for Error { ... }

impl std::error::Error for Error { ... }
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+error_impl_error)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/error_impl_error.rs#L10)

excessive\_nesting
[¶](#excessive_nesting) 📋 complexity warn
------------------------------------------------------------

### What it does

Checks for blocks which are nested beyond a certain threshold.

Note: Even though this lint is warn-by-default, it will only trigger if a maximum nesting level is defined in the clippy.toml file.

### Why is this bad?

It can severely hinder readability.

### Example

An example clippy.toml configuration:

```
excessive-nesting-threshold = 3
```

```
// lib.rs
pub mod a {
    pub struct X;
    impl X {
        pub fn run(&self) {
            if true {
                // etc...
            }
        }
    }
}
```

Use instead:

```
// a.rs
fn private_run(x: &X) {
    if true {
        // etc...
    }
}

pub struct X;
impl X {
    pub fn run(&self) {
        private_run(self);
    }
}
```

```
// lib.rs
pub mod a;
```

### Configuration

* `excessive-nesting-threshold`: The maximum amount of nesting a block can reside in

  (default: `0`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+excessive_nesting)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/excessive_nesting.rs#L10)

excessive\_precision
[¶](#excessive_precision) 📋 style warn
-----------------------------------------------------------

### What it does

Checks for float literals with a precision greater
than that supported by the underlying type.

The lint is suppressed for literals with over `const_literal_digits_threshold` digits.

### Why is this bad?

Rust will truncate the literal silently.

### Example

```
let v: f32 = 0.123_456_789_9;
println!("{}", v); //  0.123_456_789
```

Use instead:

```
let v: f64 = 0.123_456_789_9;
println!("{}", v); //  0.123_456_789_9
```

### Configuration

* `const-literal-digits-threshold`: The minimum digits a const float literal must have to supress the `excessive_precicion` lint

  (default: `30`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+excessive_precision)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/float_literal.rs#L11)

exhaustive\_enums
[¶](#exhaustive_enums) 📋 restriction allow
------------------------------------------------------------

### What it does

Warns on any exported `enum`s that are not tagged `#[non_exhaustive]`

### Why restrict this?

Making an `enum` exhaustive is a stability commitment: adding a variant is a breaking change.
A project may wish to ensure that there are no exhaustive enums or that every exhaustive
`enum` is explicitly `#[allow]`ed.

### Example

```
enum Foo {
    Bar,
    Baz
}
```

Use instead:

```
#[non_exhaustive]
enum Foo {
    Bar,
    Baz
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.51.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+exhaustive_enums)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/exhaustive_items.rs#L8)

exhaustive\_structs
[¶](#exhaustive_structs) 📋 restriction allow
----------------------------------------------------------------

### What it does

Warns on any exported `struct`s that are not tagged `#[non_exhaustive]`

### Why restrict this?

Making a `struct` exhaustive is a stability commitment: adding a field is a breaking change.
A project may wish to ensure that there are no exhaustive structs or that every exhaustive
`struct` is explicitly `#[allow]`ed.

### Example

```
struct Foo {
    bar: u8,
    baz: String,
}
```

Use instead:

```
#[non_exhaustive]
struct Foo {
    bar: u8,
    baz: String,
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.51.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+exhaustive_structs)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/exhaustive_items.rs#L38)

exit
[¶](#exit) 📋 restriction allow
-----------------------------------

### What it does

Detects calls to the `exit()` function that are not in the `main` function. Calls to `exit()`
immediately terminate the program.

### Why restrict this?

`exit()` immediately terminates the program with no information other than an exit code.
This provides no means to troubleshoot a problem, and may be an unexpected side effect.

Codebases may use this lint to require that all exits are performed either by panicking
(which produces a message, a code location, and optionally a backtrace)
or by calling `exit()` from `main()` (which is a single place to look).

### Good example

```
fn main() {
    std::process::exit(0);
}
```

### Bad example

```
fn main() {
    other_function();
}

fn other_function() {
    std::process::exit(0);
}
```

Use instead:

```
// To provide a stacktrace and additional information
panic!("message");

// or a main method with a return
fn main() -> Result<(), i32> {
    Ok(())
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.41.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+exit)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/exit.rs#L6)

expect\_fun\_call
[¶](#expect_fun_call) 📋 perf warn
---------------------------------------------------

### What it does

Checks for calls to `.expect(&format!(...))`, `.expect(foo(..))`,
etc., and suggests to use `unwrap_or_else` instead

### Why is this bad?

The function will always be called.

### Known problems

If the function has side-effects, not calling it will
change the semantics of the program, but you shouldn’t rely on that anyway.

### Example

```
foo.expect(&format!("Err {}: {}", err_code, err_msg));

// or

foo.expect(format!("Err {}: {}", err_code, err_msg).as_str());
```

Use instead:

```
foo.unwrap_or_else(|| panic!("Err {}: {}", err_code, err_msg));
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+expect_fun_call)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L631)

expect\_used
[¶](#expect_used) 📋 restriction allow
--------------------------------------------------

### What it does

Checks for `.expect()` or `.expect_err()` calls on `Result`s and `.expect()` call on `Option`s.

### Why restrict this?

Usually it is better to handle the `None` or `Err` case.
Still, for a lot of quick-and-dirty code, `expect` is a good choice, which is why
this lint is `Allow` by default.

`result.expect()` will let the thread panic on `Err`
values. Normally, you want to implement more sophisticated error handling,
and propagate errors upwards with `?` operator.

### Examples

```
option.expect("one");
result.expect("one");
```

Use instead:

```
option?;

// or

result?;
```

### Past names

* option\_expect\_used
* result\_expect\_used

### Configuration

* `allow-expect-in-consts`: Whether `expect` should be allowed in code always evaluated at compile time

  (default: `true`)
* `allow-expect-in-tests`: Whether `expect` should be allowed in test functions or `#[cfg(test)]`

  (default: `false`)
* `allow-unwrap-types`: List of types to allow `unwrap()` and `expect()` on.

#### Example

```
allow-unwrap-types = [ "std::sync::LockResult" ]
```

(default: `[]`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.45.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+expect_used)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L669)

expl\_impl\_clone\_on\_copy
[¶](#expl_impl_clone_on_copy) 📋 pedantic allow
--------------------------------------------------------------------------

### What it does

Checks for explicit `Clone` implementations for `Copy`
types.

### Why is this bad?

To avoid surprising behavior, these traits should
agree and the behavior of `Copy` cannot be overridden. In almost all
situations a `Copy` type should have a `Clone` implementation that does
nothing more than copy the object, which is what `#[derive(Copy, Clone)]`
gets you.

### Example

```
#[derive(Copy)]
struct Foo;

impl Clone for Foo {
    // ..
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+expl_impl_clone_on_copy)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/derive/mod.rs#L125)

explicit\_auto\_deref
[¶](#explicit_auto_deref) 📋 complexity warn
-----------------------------------------------------------------

### What it does

Checks for dereferencing expressions which would be covered by auto-deref.

### Why is this bad?

This unnecessarily complicates the code.

### Example

```
let x = String::new();
let y: &str = &*x;
```

Use instead:

```
let x = String::new();
let y: &str = &x;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.64.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+explicit_auto_deref)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/dereference.rs#L26)

explicit\_counter\_loop
[¶](#explicit_counter_loop) 📋 complexity warn
---------------------------------------------------------------------

### What it does

Checks `for` loops over slices with an explicit counter
and suggests the use of `.enumerate()`.

### Why is this bad?

Using `.enumerate()` makes the intent more clear,
declutters the code and may be faster in some instances.

### Example

```
let mut i = 0;
for item in &v {
    bar(i, *item);
    i += 1;
}
```

Use instead:

```
for (i, item) in v.iter().enumerate() { bar(i, *item); }
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+explicit_counter_loop)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L115)

explicit\_deref\_methods
[¶](#explicit_deref_methods) 📋 pedantic allow
----------------------------------------------------------------------

### What it does

Checks for explicit `deref()` or `deref_mut()` method calls.

Doesn’t lint inside the implementation of the `Deref` or `DerefMut` traits.

### Why is this bad?

Dereferencing by `&*x` or `&mut *x` is clearer and more concise,
when not part of a method chain.

### Example

```
use std::ops::Deref;
let a: &mut String = &mut String::from("foo");
let b: &str = a.deref();
```

Use instead:

```
let a: &mut String = &mut String::from("foo");
let b = &*a;
```

This lint excludes all of:

```
let _ = d.unwrap().deref();
let _ = Foo::deref(&foo);
let _ = <Foo as Deref>::deref(&foo);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.44.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+explicit_deref_methods)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/dereference.rs#L49)

explicit\_into\_iter\_loop
[¶](#explicit_into_iter_loop) 📋 pedantic allow
-------------------------------------------------------------------------

### What it does

Checks for loops on `y.into_iter()` where `y` will do, and
suggests the latter.

### Why is this bad?

Readability.

### Example

```
// with `y` a `Vec` or slice:
for x in y.into_iter() {
    // ..
}
```

can be rewritten to

```
for x in y {
    // ..
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+explicit_into_iter_loop)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L147)

explicit\_iter\_loop
[¶](#explicit_iter_loop) 📋 pedantic allow
--------------------------------------------------------------

### What it does

Checks for loops on `x.iter()` where `&x` will do, and
suggests the latter.

### Why is this bad?

Readability.

### Known problems

False negatives. We currently only warn on some known
types.

### Example

```
// with `y` a `Vec` or slice:
for x in y.iter() {
    // ..
}
```

Use instead:

```
for x in &y {
    // ..
}
```

### Configuration

* `enforce-iter-loop-reborrow`: Whether to recommend using implicit into iter for reborrowed values.

#### Example

```
let mut vec = vec![1, 2, 3];
let rmvec = &mut vec;
for _ in rmvec.iter() {}
for _ in rmvec.iter_mut() {}
```

Use instead:

```
let mut vec = vec![1, 2, 3];
let rmvec = &mut vec;
for _ in &*rmvec {}
for _ in &mut *rmvec {}
```

(default: `false`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+explicit_iter_loop)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L176)

explicit\_write
[¶](#explicit_write) 📋 complexity warn
------------------------------------------------------

### What it does

Checks for usage of `write!()` / `writeln()!` which can be
replaced with `(e)print!()` / `(e)println!()`

### Why is this bad?

Using `(e)println!` is clearer and more concise

### Example

```
writeln!(&mut std::io::stderr(), "foo: {:?}", bar).unwrap();
writeln!(&mut std::io::stdout(), "foo: {:?}", bar).unwrap();
```

Use instead:

```
eprintln!("foo: {:?}", bar);
println!("foo: {:?}", bar);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+explicit_write)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/explicit_write.rs#L12)

extend\_from\_slice
[¶](#extend_from_slice) 📋 deprecated none
-------------------------------------------------------------

### What it does

Nothing. This lint has been deprecated

### Deprecation reason

`Vec::extend_from_slice` is no longer faster than `Vec::extend` due to specialization.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Deprecated in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+extend_from_slice)

extend\_with\_drain
[¶](#extend_with_drain) 📋 perf warn
-------------------------------------------------------

### What it does

Checks for occurrences where one vector gets extended instead of append

### Why is this bad?

Using `append` instead of `extend` is more concise and faster

### Example

```
let mut a = vec![1, 2, 3];
let mut b = vec![4, 5, 6];

a.extend(b.drain(..));
```

Use instead:

```
let mut a = vec![1, 2, 3];
let mut b = vec![4, 5, 6];

a.append(&mut b);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.55.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+extend_with_drain)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L706)

extra\_unused\_lifetimes
[¶](#extra_unused_lifetimes) 📋 complexity warn
-----------------------------------------------------------------------

### What it does

Checks for lifetimes in generics that are never used
anywhere else.

### Why is this bad?

The additional lifetimes make the code look more
complicated, while there is nothing out of the ordinary going on. Removing
them leads to more readable code.

### Example

```
// unnecessary lifetimes
fn unused_lifetime<'a>(x: u8) {
    // ..
}
```

Use instead:

```
fn no_lifetime(x: u8) {
    // ...
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+extra_unused_lifetimes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/lifetimes.rs#L62)

extra\_unused\_type\_parameters
[¶](#extra_unused_type_parameters) 📋 complexity warn
------------------------------------------------------------------------------------

### What it does

Checks for type parameters in generics that are never used anywhere else.

### Why is this bad?

Functions cannot infer the value of unused type parameters; therefore, calling them
requires using a turbofish, which serves no purpose but to satisfy the compiler.

### Example

```
fn unused_ty<T>(x: u8) {
    // ..
}
```

Use instead:

```
fn no_unused_ty(x: u8) {
    // ..
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.69.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+extra_unused_type_parameters)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/extra_unused_type_parameters.rs#L16)

fallible\_impl\_from
[¶](#fallible_impl_from) 📋 nursery allow
-------------------------------------------------------------

### What it does

Checks for impls of `From<..>` that contain `panic!()` or `unwrap()`

### Why is this bad?

`TryFrom` should be used if there’s a possibility of failure.

### Example

```
struct Foo(i32);

impl From<String> for Foo {
    fn from(s: String) -> Self {
        Foo(s.parse().unwrap())
    }
}
```

Use instead:

```
struct Foo(i32);

impl TryFrom<String> for Foo {
    type Error = ();
    fn try_from(s: String) -> Result<Self, Self::Error> {
        if let Ok(parsed) = s.parse() {
            Ok(Foo(parsed))
        } else {
            Err(())
        }
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+fallible_impl_from)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/fallible_impl_from.rs#L10)

field\_reassign\_with\_default
[¶](#field_reassign_with_default) 📋 style warn
-----------------------------------------------------------------------------

### What it does

Checks for immediate reassignment of fields initialized
with Default::default().

### Why is this bad?

It’s more idiomatic to use the [functional update syntax](https://doc.rust-lang.org/reference/expressions/struct-expr.html#functional-update-syntax).

### Known problems

Assignments to patterns that are of tuple type are not linted.

### Example

```
let mut a: A = Default::default();
a.i = 42;
```

Use instead:

```
let a = A {
    i: 42,
    .. Default::default()
};
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+field_reassign_with_default)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/default.rs#L37)

field\_scoped\_visibility\_modifiers
[¶](#field_scoped_visibility_modifiers) 📋 restriction allow
------------------------------------------------------------------------------------------------

### What it does

Checks for usage of scoped visibility modifiers, like `pub(crate)`, on fields. These
make a field visible within a scope between public and private.

### Why restrict this?

Scoped visibility modifiers cause a field to be accessible within some scope between
public and private, potentially within an entire crate. This allows for fields to be
non-private while upholding internal invariants, but can be a code smell. Scoped visibility
requires checking a greater area, potentially an entire crate, to verify that an invariant
is upheld, and global analysis requires a lot of effort.

### Example

```
pub mod public_module {
    struct MyStruct {
        pub(crate) first_field: bool,
        pub(super) second_field: bool
    }
}
```

Use instead:

```
pub mod public_module {
    struct MyStruct {
        first_field: bool,
        second_field: bool
    }
    impl MyStruct {
        pub(crate) fn get_first_field(&self) -> bool {
            self.first_field
        }
        pub(super) fn get_second_field(&self) -> bool {
            self.second_field
        }
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.81.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+field_scoped_visibility_modifiers)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/field_scoped_visibility_modifiers.rs#L5)

filetype\_is\_file
[¶](#filetype_is_file) 📋 restriction allow
-------------------------------------------------------------

### What it does

Checks for `FileType::is_file()`.

### Why restrict this?

When people testing a file type with `FileType::is_file`
they are testing whether a path is something they can get bytes from. But
`is_file` doesn’t cover special file types in unix-like systems, and doesn’t cover
symlink in windows. Using `!FileType::is_dir()` is a better way to that intention.

### Example

```
let metadata = std::fs::metadata("foo.txt")?;
let filetype = metadata.file_type();

if filetype.is_file() {
    // read file
}
```

should be written as:

```
let metadata = std::fs::metadata("foo.txt")?;
let filetype = metadata.file_type();

if !filetype.is_dir() {
    // read file
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.42.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+filetype_is_file)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L734)

filter\_map\_bool\_then
[¶](#filter_map_bool_then) 📋 style warn
---------------------------------------------------------------

### What it does

Checks for usage of `bool::then` in `Iterator::filter_map`.

### Why is this bad?

This can be written with `filter` then `map` instead, which would reduce nesting and
separates the filtering from the transformation phase. This comes with no cost to
performance and is just cleaner.

### Limitations

Does not lint `bool::then_some`, as it eagerly evaluates its arguments rather than lazily.
This can create differing behavior, so better safe than sorry.

### Example

```
_ = v.into_iter().filter_map(|i| (i % 2 == 0).then(|| really_expensive_fn(i)));
```

Use instead:

```
_ = v.into_iter().filter(|i| i % 2 == 0).map(|i| really_expensive_fn(i));
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+filter_map_bool_then)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L776)

filter\_map\_identity
[¶](#filter_map_identity) 📋 complexity warn
-----------------------------------------------------------------

### What it does

Checks for usage of `filter_map(|x| x)`.

### Why is this bad?

Readability, this can be written more concisely by using `flatten`.

### Example

```
iter.filter_map(|x| x);
```

Use instead:

```
iter.flatten();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.52.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+filter_map_identity)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L807)

filter\_map\_next
[¶](#filter_map_next) 📋 pedantic allow
--------------------------------------------------------

### What it does

Checks for usage of `_.filter_map(_).next()`.

### Why is this bad?

Readability, this can be written more concisely as
`_.find_map(_)`.

### Example

```
 (0..3).filter_map(|x| if x == 2 { Some(x) } else { None }).next();
```

Can be written as

```
 (0..3).find_map(|x| if x == 2 { Some(x) } else { None });
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.36.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+filter_map_next)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L830)

filter\_next
[¶](#filter_next) 📋 complexity warn
------------------------------------------------

### What it does

Checks for usage of `_.filter(_).next()`.

### Why is this bad?

Readability, this can be written more concisely as
`_.find(_)`.

### Example

```
vec.iter().filter(|x| **x == 0).next();
```

Use instead:

```
vec.iter().find(|x| **x == 0);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+filter_next)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L853)

flat\_map\_identity
[¶](#flat_map_identity) 📋 complexity warn
-------------------------------------------------------------

### What it does

Checks for usage of `flat_map(|x| x)`.

### Why is this bad?

Readability, this can be written more concisely by using `flatten`.

### Example

```
iter.flat_map(|x| x);
```

Can be written as

```
iter.flatten();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.39.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+flat_map_identity)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L878)

flat\_map\_option
[¶](#flat_map_option) 📋 pedantic allow
--------------------------------------------------------

### What it does

Checks for usage of `Iterator::flat_map()` where `filter_map()` could be
used instead.

### Why is this bad?

`filter_map()` is known to always produce 0 or 1 output items per input item,
rather than however many the inner iterator type produces.
Therefore, it maintains the upper bound in `Iterator::size_hint()`,
and communicates to the reader that the input items are not being expanded into
multiple output items without their having to notice that the mapping function
returns an `Option`.

### Example

```
let nums: Vec<i32> = ["1", "2", "whee!"].iter().flat_map(|x| x.parse().ok()).collect();
```

Use instead:

```
let nums: Vec<i32> = ["1", "2", "whee!"].iter().filter_map(|x| x.parse().ok()).collect();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.53.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+flat_map_option)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L901)

float\_arithmetic
[¶](#float_arithmetic) 📋 restriction allow
------------------------------------------------------------

### What it does

Checks for float arithmetic.

### Why restrict this?

For some embedded systems or kernel development, it
can be useful to rule out floating-point numbers.

### Example

```
a + 1.0;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+float_arithmetic)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L342)

float\_cmp
[¶](#float_cmp) 📋 pedantic allow
-------------------------------------------

### What it does

Checks for (in-)equality comparisons on floating-point
values (apart from zero), except in functions called `*eq*` (which probably
implement equality for a type involving floats).

### Why is this bad?

Floating point calculations are usually imprecise, so asking if two values are *exactly*
equal is asking for trouble because arriving at the same logical result via different
routes (e.g. calculation versus constant) may yield different values.

### Example

```
let a: f64 = 1000.1;
let b: f64 = 0.2;
let x = a + b;
let y = 1000.3; // Expected value.

// Actual value: 1000.3000000000001
println!("{x}");

let are_equal = x == y;
println!("{are_equal}"); // false
```

The correct way to compare floating point numbers is to define an allowed error margin. This
may be challenging if there is no “natural” error margin to permit. Broadly speaking, there
are two cases:

1. If your values are in a known range and you can define a threshold for “close enough to
   be equal”, it may be appropriate to define an absolute error margin. For example, if your
   data is “length of vehicle in centimeters”, you may consider 0.1 cm to be “close enough”.
2. If your code is more general and you do not know the range of values, you should use a
   relative error margin, accepting e.g. 0.1% of error regardless of specific values.

For the scenario where you can define a meaningful absolute error margin, consider using:

```
let a: f64 = 1000.1;
let b: f64 = 0.2;
let x = a + b;
let y = 1000.3; // Expected value.

const ALLOWED_ERROR_VEHICLE_LENGTH_CM: f64 = 0.1;
let within_tolerance = (x - y).abs() < ALLOWED_ERROR_VEHICLE_LENGTH_CM;
println!("{within_tolerance}"); // true
```

NOTE: Do not use `f64::EPSILON` - while the error margin is often called “epsilon”, this is
a different use of the term that is not suitable for floating point equality comparison.
Indeed, for the example above using `f64::EPSILON` as the allowed error would return `false`.

For the scenario where no meaningful absolute error can be defined, refer to
[the floating point guide](https://www.floating-point-gui.de/errors/comparison)
for a reference implementation of relative error based comparison of floating point values.
`MIN_NORMAL` in the reference implementation is equivalent to `MIN_POSITIVE` in Rust.

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+float_cmp)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L361)

float\_cmp\_const
[¶](#float_cmp_const) 📋 restriction allow
-----------------------------------------------------------

### What it does

Checks for (in-)equality comparisons on constant floating-point
values (apart from zero), except in functions called `*eq*` (which probably
implement equality for a type involving floats).

### Why restrict this?

Floating point calculations are usually imprecise, so asking if two values are *exactly*
equal is asking for trouble because arriving at the same logical result via different
routes (e.g. calculation versus constant) may yield different values.

### Example

```
let a: f64 = 1000.1;
let b: f64 = 0.2;
let x = a + b;
const Y: f64 = 1000.3; // Expected value.

// Actual value: 1000.3000000000001
println!("{x}");

let are_equal = x == Y;
println!("{are_equal}"); // false
```

The correct way to compare floating point numbers is to define an allowed error margin. This
may be challenging if there is no “natural” error margin to permit. Broadly speaking, there
are two cases:

1. If your values are in a known range and you can define a threshold for “close enough to
   be equal”, it may be appropriate to define an absolute error margin. For example, if your
   data is “length of vehicle in centimeters”, you may consider 0.1 cm to be “close enough”.
2. If your code is more general and you do not know the range of values, you should use a
   relative error margin, accepting e.g. 0.1% of error regardless of specific values.

For the scenario where you can define a meaningful absolute error margin, consider using:

```
let a: f64 = 1000.1;
let b: f64 = 0.2;
let x = a + b;
const Y: f64 = 1000.3; // Expected value.

const ALLOWED_ERROR_VEHICLE_LENGTH_CM: f64 = 0.1;
let within_tolerance = (x - Y).abs() < ALLOWED_ERROR_VEHICLE_LENGTH_CM;
println!("{within_tolerance}"); // true
```

NOTE: Do not use `f64::EPSILON` - while the error margin is often called “epsilon”, this is
a different use of the term that is not suitable for floating point equality comparison.
Indeed, for the example above using `f64::EPSILON` as the allowed error would return `false`.

For the scenario where no meaningful absolute error can be defined, refer to
[the floating point guide](https://www.floating-point-gui.de/errors/comparison)
for a reference implementation of relative error based comparison of floating point values.
`MIN_NORMAL` in the reference implementation is equivalent to `MIN_POSITIVE` in Rust.

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+float_cmp_const)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L424)

float\_equality\_without\_abs
[¶](#float_equality_without_abs) 📋 suspicious warn
--------------------------------------------------------------------------------

### What it does

Checks for statements of the form `(a - b) < f32::EPSILON` or
`(a - b) < f64::EPSILON`. Note the missing `.abs()`.

### Why is this bad?

The code without `.abs()` is more likely to have a bug.

### Known problems

If the user can ensure that b is larger than a, the `.abs()` is
technically unnecessary. However, it will make the code more robust and doesn’t have any
large performance implications. If the abs call was deliberately left out for performance
reasons, it is probably better to state this explicitly in the code, which then can be done
with an allow.

### Example

```
pub fn is_roughly_equal(a: f32, b: f32) -> bool {
    (a - b) < f32::EPSILON
}
```

Use instead:

```
pub fn is_roughly_equal(a: f32, b: f32) -> bool {
    (a - b).abs() < f32::EPSILON
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.48.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+float_equality_without_abs)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L487)

fn\_params\_excessive\_bools
[¶](#fn_params_excessive_bools) 📋 pedantic allow
-----------------------------------------------------------------------------

### What it does

Checks for excessive use of bools in function declarations.

### Why is this bad?

Boolean parameters obscure meaning at the call site. The reader has to
remember what each `true` or `false` means and which position each flag
belongs in, with no help from the type system.

The best replacement depends on what role the bool plays:

* Use a two-variant enum when one parameter selects a mode.
* Split one function into two named operations when the choices are
  distinct actions.
* Group multiple related flags into a struct or options type when they
  travel together.
* Move the setting onto `self` or an existing config/context parameter
  when it is really part of the surrounding state.

This optimizes for readability of the calling code, which future readers
encounter more often than the function declaration.

The `max-fn-params-bools` configuration accepts `0`, which lints on any
function with a bool parameter.

### Example

```
fn render_document(show_hidden: bool, is_draft: bool) { ... }
```

Use instead:

```
enum Visibility {
    ShowHidden,
    HideHidden,
}

enum DocumentKind {
    Draft,
    Final,
}

fn render_document(visibility: Visibility, kind: DocumentKind) { ... }

// or split the operation when the choices are distinct
fn render_draft() { ... }
fn render_final() { ... }
```

### Configuration

* `max-fn-params-bools`: The maximum number of bool parameters a function can have.
  Use `0` to lint on any function with a bool parameter.

  (default: `3`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.43.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+fn_params_excessive_bools)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/excessive_bools.rs#L11)

fn\_to\_numeric\_cast
[¶](#fn_to_numeric_cast) 📋 style warn
-----------------------------------------------------------

### What it does

Checks for casts of function pointers to something other than `usize`.

### Why is this bad?

Casting a function pointer to anything other than `usize`/`isize` is
not portable across architectures. If the target type is too small the
address would be truncated, and target types larger than `usize` are
unnecessary.

Casting to `isize` also doesn’t make sense, since addresses are never
signed.

### Example

```
fn fun() -> i32 { 1 }
let _ = fun as i64;
```

Use instead:

```
let _ = fun as usize;
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+fn_to_numeric_cast)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L542)

fn\_to\_numeric\_cast\_any
[¶](#fn_to_numeric_cast_any) 📋 restriction allow
---------------------------------------------------------------------------

### What it does

Checks for casts of a function pointer to any integer type.

### Why restrict this?

Casting a function pointer to an integer can have surprising results and can occur
accidentally if parentheses are omitted from a function call. If you aren’t doing anything
low-level with function pointers then you can opt out of casting functions to integers in
order to avoid mistakes. Alternatively, you can use this lint to audit all uses of function
pointer casts in your code.

### Example

```
// fn1 is cast as `usize`
fn fn1() -> u16 {
    1
};
let _ = fn1 as usize;
```

Use instead:

```
// maybe you intended to call the function?
fn fn2() -> u16 {
    1
};
let _ = fn2() as usize;

// or

// maybe you intended to cast it to a function type?
fn fn3() -> u16 {
    1
}
let _ = fn3 as fn() -> u16;
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.58.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+fn_to_numeric_cast_any)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L572)

fn\_to\_numeric\_cast\_with\_truncation
[¶](#fn_to_numeric_cast_with_truncation) 📋 style warn
---------------------------------------------------------------------------------------------

### What it does

Checks for casts of a function pointer to a numeric type not wide enough to
store an address.

### Why is this bad?

Such a cast discards some bits of the function’s address. If this is intended, it would be more
clearly expressed by casting to `usize` first, then casting the `usize` to the intended type (with
a comment) to perform the truncation.

### Example

```
fn fn1() -> i16 {
    1
};
let _ = fn1 as i32;
```

Use instead:

```
// Cast to usize first, then comment with the reason for the truncation
fn fn1() -> i16 {
    1
};
let fn_ptr = fn1 as usize;
let fn_ptr_truncated = fn_ptr as i32;
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+fn_to_numeric_cast_with_truncation)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L614)

for\_kv\_map
[¶](#for_kv_map) 📋 style warn
------------------------------------------

### What it does

Checks for iterating a map (`HashMap` or `BTreeMap`) and
ignoring either the keys or values.

### Why is this bad?

Readability. There are `keys` and `values` methods that
can be used to express that don’t need the values or keys.

### Example

```
for (k, _) in &map {
    ..
}
```

could be replaced by

```
for k in map.keys() {
    ..
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+for_kv_map)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L210)

for\_unbounded\_range
[¶](#for_unbounded_range) 📋 suspicious warn
-----------------------------------------------------------------

### What it does

Checks for unbounded for loops over char or integers.

### Why is this bad?

Using a unbounded range over char and integers will unexpectedly not handle overflows so it will lead to panics
or infinite loops.

Instead there should be a max value set, usually the `MAX` constant for a given type such as `'\0'..char::MAX`
or `250..u8::MAX`.

### Example

```
for i in 250u8.. {
  println!("{i}");
}
```

Use instead:

```
for i in 250u8..=u8::MAX {
  println!("{i}");
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.98.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+for_unbounded_range)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L239)

forget\_non\_drop
[¶](#forget_non_drop) 📋 suspicious warn
---------------------------------------------------------

### What it does

Checks for calls to `std::mem::forget` with a value that does not implement `Drop`.

### Why is this bad?

Calling `std::mem::forget` is no different than dropping such a type. A different value may
have been intended.

### Example

```
struct Foo;
let x = Foo;
std::mem::forget(x);
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.62.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+forget_non_drop)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/drop_forget_ref.rs#L31)

format\_collect
[¶](#format_collect) 📋 pedantic allow
-----------------------------------------------------

### What it does

Checks for usage of `.map(|_| format!(..)).collect::<String>()`.

### Why is this bad?

This allocates a new string for every element in the iterator.
This can be done more efficiently by creating the `String` once and appending to it in `Iterator::fold`,
using either the `write!` macro which supports exactly the same syntax as the `format!` macro,
or concatenating with `+` in case the iterator yields `&str`/`String`.

Note also that `write!`-ing into a `String` can never fail, despite the return type of `write!` being `std::fmt::Result`,
so it can be safely ignored or unwrapped.

### Example

```
fn hex_encode(bytes: &[u8]) -> String {
    bytes.iter().map(|b| format!("{b:02X}")).collect()
}
```

Use instead:

```
use std::fmt::Write;
fn hex_encode(bytes: &[u8]) -> String {
    bytes.iter().fold(String::new(), |mut output, b| {
        let _ = write!(output, "{b:02X}");
        output
    })
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+format_collect)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L928)

format\_in\_format\_args
[¶](#format_in_format_args) 📋 perf warn
----------------------------------------------------------------

### What it does

Detects `format!` within the arguments of another macro that does
formatting such as `format!` itself, `write!` or `println!`. Suggests
inlining the `format!` call.

### Why is this bad?

The recommended code is both shorter and avoids a temporary allocation.

### Example

```
println!("error: {}", format!("something failed at {}", Location::caller()));
```

Use instead:

```
println!("error: something failed at {}", Location::caller());
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.58.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+format_in_format_args)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/format_args.rs#L36)

format\_push\_string
[¶](#format_push_string) 📋 pedantic allow
--------------------------------------------------------------

### What it does

Detects cases where the result of a `format!` call is
appended to an existing `String`.

### Why is this bad?

Introduces an extra, avoidable heap allocation.

### Known problems

`format!` returns a `String` but `write!` returns a `Result`.
Thus you are forced to ignore the `Err` variant to achieve the same API.

While using `write!` in the suggested way should never fail, this isn’t necessarily clear to the programmer.

### Example

```
let mut s = String::new();
s += &format!("0x{:X}", 1024);
s.push_str(&format!("0x{:X}", 1024));
```

Use instead:

```
use std::fmt::Write as _; // import without risk of name clashing

let mut s = String::new();
let _ = write!(s, "0x{:X}", 1024);
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.62.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+format_push_string)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/format_push_string.rs#L12)

four\_forward\_slashes
[¶](#four_forward_slashes) 📋 suspicious warn
-------------------------------------------------------------------

### What it does

Checks for outer doc comments written with 4 forward slashes (`////`).

### Why is this bad?

This is (probably) a typo, and results in it not being a doc comment; just a regular
comment.

### Example

```
//// My amazing data structure
pub struct Foo {
    // ...
}
```

Use instead:

```
/// My amazing data structure
pub struct Foo {
    // ...
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+four_forward_slashes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/four_forward_slashes.rs#L11)

from\_iter\_instead\_of\_collect
[¶](#from_iter_instead_of_collect) 📋 deprecated none
-------------------------------------------------------------------------------------

### What it does

Nothing. This lint has been deprecated

### Deprecation reason

Lint has proved problematic.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Deprecated in: 1.98.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+from_iter_instead_of_collect)

from\_over\_into
[¶](#from_over_into) 📋 style warn
--------------------------------------------------

### What it does

Searches for implementations of the `Into<..>` trait and suggests to implement `From<..>` instead.

### Why is this bad?

According the std docs implementing `From<..>` is preferred since it gives you `Into<..>` for free where the reverse isn’t true.

### Example

```
struct StringWrapper(String);

impl Into<StringWrapper> for String {
    fn into(self) -> StringWrapper {
        StringWrapper(self)
    }
}
```

Use instead:

```
struct StringWrapper(String);

impl From<String> for StringWrapper {
    fn from(s: String) -> StringWrapper {
        StringWrapper(s)
    }
}
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.51.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+from_over_into)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/from_over_into.rs#L21)

from\_raw\_with\_void\_ptr
[¶](#from_raw_with_void_ptr) 📋 suspicious warn
-------------------------------------------------------------------------

### What it does

Checks if we’re passing a `c_void` raw pointer to `{Box,Rc,Arc,Weak}::from_raw(_)`

### Why is this bad?

When dealing with `c_void` raw pointers in FFI, it is easy to run into the pitfall of calling `from_raw` with the `c_void` pointer.
The type signature of `Box::from_raw` is `fn from_raw(raw: *mut T) -> Box<T>`, so if you pass a `*mut c_void` you will get a `Box<c_void>` (and similarly for `Rc`, `Arc` and `Weak`).
For this to be safe, `c_void` would need to have the same memory layout as the original type, which is often not the case.

### Example

```
let ptr = Box::into_raw(Box::new(42usize)) as *mut c_void;
let _ = unsafe { Box::from_raw(ptr) };
```

Use instead:

```
let _ = unsafe { Box::from_raw(ptr as *mut usize) };
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.67.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+from_raw_with_void_ptr)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/from_raw_with_void_ptr.rs#L10)

from\_str\_radix\_10
[¶](#from_str_radix_10) 📋 style warn
---------------------------------------------------------

### What it does

Checks for function invocations of the form `primitive::from_str_radix(s, 10)`

### Why is this bad?

This specific common use case can be rewritten as `s.parse::<primitive>()`
(and in most cases, the turbofish can be removed), which reduces code length
and complexity.

### Known problems

This lint may suggest using `(&<expression>).parse()` instead of `<expression>.parse()`
directly in some cases, which is correct but adds unnecessary complexity to the code.

### Example

```
let input: &str = get_input();
let num = u16::from_str_radix(input, 10)?;
```

Use instead:

```
let input: &str = get_input();
let num: u16 = input.parse()?;
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.52.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+from_str_radix_10)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/from_str_radix_10.rs#L11)

future\_not\_send
[¶](#future_not_send) 📋 nursery allow
-------------------------------------------------------

### What it does

This lint requires Future implementations returned from
functions and methods to implement the `Send` marker trait,
ignoring type parameters.

If a function is generic and its Future conditionally implements `Send`
based on a generic parameter then it is considered `Send` and no warning is emitted.

This can be used by library authors (public and internal) to ensure
their functions are compatible with both multi-threaded runtimes that require `Send` futures,
as well as single-threaded runtimes where callers may choose `!Send` types
for generic parameters.

### Why is this bad?

A Future implementation captures some state that it
needs to eventually produce its final value. When targeting a multithreaded
executor (which is the norm on non-embedded devices) this means that this
state may need to be transported to other threads, in other words the
whole Future needs to implement the `Send` marker trait. If it does not,
then the resulting Future cannot be submitted to a thread pool in the
end user’s code.

Especially for generic functions it can be confusing to leave the
discovery of this problem to the end user: the reported error location
will be far from its cause and can in many cases not even be fixed without
modifying the library where the offending Future implementation is
produced.

### Example

```
async fn not_send(bytes: std::rc::Rc<[u8]>) {}
```

Use instead:

```
async fn is_send(bytes: std::sync::Arc<[u8]>) {}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.44.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+future_not_send)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/future_not_send.rs#L19)

get\_first
[¶](#get_first) 📋 style warn
---------------------------------------

### What it does

Checks for usage of `x.get(0)` instead of
`x.first()` or `x.front()`.

### Why is this bad?

Using `x.first()` for `Vec`s and slices or `x.front()`
for `VecDeque`s is easier to read and has the same result.

### Example

```
let x = vec![2, 3, 5];
let first_element = x.get(0);
```

Use instead:

```
let x = vec![2, 3, 5];
let first_element = x.first();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.63.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+get_first)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L963)

get\_last\_with\_len
[¶](#get_last_with_len) 📋 complexity warn
--------------------------------------------------------------

### What it does

Checks for usage of `x.get(x.len() - 1)` instead of
`x.last()`.

### Why is this bad?

Using `x.last()` is easier to read and has the same
result.

Note that using `x[x.len() - 1]` is semantically different from
`x.last()`. Indexing into the array will panic on out-of-bounds
accesses, while `x.get()` and `x.last()` will return `None`.

There is another lint (get\_unwrap) that covers the case of using
`x.get(index).unwrap()` instead of `x[index]`.

### Example

```
let x = vec![2, 3, 5];
let last_element = x.get(x.len() - 1);
```

Use instead:

```
let x = vec![2, 3, 5];
let last_element = x.last();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.37.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+get_last_with_len)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L989)

get\_unwrap
[¶](#get_unwrap) 📋 restriction allow
------------------------------------------------

### What it does

Checks for usage of `.get().unwrap()` (or
`.get_mut().unwrap`) on a standard library type which implements `Index`

### Why restrict this?

Using the Index trait (`[]`) is more clear and more
concise.

### Known problems

Not a replacement for error handling: Using either
`.unwrap()` or the Index trait (`[]`) carries the risk of causing a `panic`
if the value being accessed is `None`. If the use of `.get().unwrap()` is a
temporary placeholder for dealing with the `Option` type, then this does
not mitigate the need for error handling. If there is a chance that `.get()`
will be `None` in your program, then it is advisable that the `None` case
is handled in a future refactor instead of using `.unwrap()` or the Index
trait.

### Example

```
let mut some_vec = vec![0, 1, 2, 3];
let last = some_vec.get(3).unwrap();
*some_vec.get_mut(0).unwrap() = 1;
```

The correct use would be:

```
let mut some_vec = vec![0, 1, 2, 3];
let last = some_vec[3];
some_vec[0] = 1;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+get_unwrap)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1022)

host\_endian\_bytes
[¶](#host_endian_bytes) 📋 restriction allow
---------------------------------------------------------------

### What it does

Checks for the usage of the `to_ne_bytes` method and/or the function `from_ne_bytes`.

### Why restrict this?

To ensure use of explicitly chosen endianness rather than the target’s endianness,
such as when implementing network protocols or file formats rather than FFI.

### Example

```
let _x = 2i32.to_ne_bytes();
let _y = 2i64.to_ne_bytes();
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+host_endian_bytes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/endian_bytes.rs#L28)

identity\_op
[¶](#identity_op) 📋 complexity warn
------------------------------------------------

### What it does

Checks for identity operations, e.g., `x + 0`.

### Why is this bad?

This code can be removed without changing the
meaning. So it just obscures what’s going on. Delete it mercilessly.

### Example

```
x / 1 + 0 * 1 - 0 | 0;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+identity_op)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L520)

if\_let\_mutex
[¶](#if_let_mutex) 📋 correctness deny
----------------------------------------------------

### What it does

Checks for `Mutex::lock` calls in `if let` expression
with lock calls in any of the else blocks.

### Disabled starting in Edition 2024

This lint is effectively disabled starting in
Edition 2024 as `if let ... else` scoping was reworked
such that this is no longer an issue. See
[Proposal: stabilize if\_let\_rescope for Edition 2024](https://github.com/rust-lang/rust/issues/131154)

### Why is this bad?

The Mutex lock remains held for the whole
`if let ... else` block and deadlocks.

### Example

```
if let Ok(thing) = mutex.lock() {
    do_thing();
} else {
    mutex.lock();
}
```

Should be written

```
let locked = mutex.lock();
if let Ok(thing) = locked {
    do_thing(thing);
} else {
    use_locked(locked);
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.45.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+if_let_mutex)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/if_let_mutex.rs#L12)

if\_not\_else
[¶](#if_not_else) 📋 pedantic allow
------------------------------------------------

### What it does

Checks for usage of `!` or `!=` in an if condition with an
else branch.

### Why is this bad?

Negations reduce the readability of statements.

### Example

```
if !v.is_empty() {
    a()
} else {
    b()
}
```

Could be written:

```
if v.is_empty() {
    b()
} else {
    a()
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+if_not_else)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/if_not_else.rs#L10)

if\_same\_then\_else
[¶](#if_same_then_else) 📋 style warn
---------------------------------------------------------

### What it does

Checks for `if/else` with the same body as the *then* part
and the *else* part.

### Why is this bad?

This is probably a copy & paste error.

### Example

```
let foo = if … {
    42
} else {
    42
};
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+if_same_then_else)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/ifs/mod.rs#L65)

if\_then\_some\_else\_none
[¶](#if_then_some_else_none) 📋 restriction allow
---------------------------------------------------------------------------

### What it does

Checks for if-else that could be written using either `bool::then` or `bool::then_some`.

### Why restrict this?

Looks a little redundant. Using `bool::then` is more concise and incurs no loss of clarity.
For simple calculations and known values, use `bool::then_some`, which is eagerly evaluated
in comparison to `bool::then`.

### Example

```
let a = if v.is_empty() {
    println!("true!");
    Some(42)
} else {
    None
};
```

Could be written:

```
let a = v.is_empty().then(|| {
    println!("true!");
    42
});
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.53.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+if_then_some_else_none)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/if_then_some_else_none.rs#L17)

ifs\_same\_cond
[¶](#ifs_same_cond) 📋 correctness deny
------------------------------------------------------

### What it does

Checks for consecutive `if`s with the same condition.

### Why is this bad?

This is probably a copy & paste error.

### Example

```
if a == b {
    …
} else if a == b {
    …
}
```

Note that this lint ignores all conditions with a function call as it could
have side effects:

```
if foo() {
    …
} else if foo() { // not linted
    …
}
```

### Configuration

* `ignore-interior-mutability`: A list of paths to types that should be treated as if they do not contain interior mutability

  (default: `["bytes::Bytes"]`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ifs_same_cond)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/ifs/mod.rs#L87)

ignore\_without\_reason
[¶](#ignore_without_reason) 📋 pedantic allow
--------------------------------------------------------------------

### What it does

Checks for ignored tests without messages.

### Why is this bad?

The reason for ignoring the test may not be obvious.

### Example

```
#[test]
#[ignore]
fn test() {}
```

Use instead:

```
#[test]
#[ignore = "Some good reason"]
fn test() {}
```

### Note

Clippy can only lint compiled code. For this lint to trigger, you must configure `cargo clippy`
to include test compilation, for instance, by using flags such as `--tests` or `--all-targets`.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.88.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ignore_without_reason)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/attrs/mod.rs#L211)

ignored\_unit\_patterns
[¶](#ignored_unit_patterns) 📋 pedantic allow
--------------------------------------------------------------------

### What it does

Checks for usage of `_` in patterns of type `()`.

### Why is this bad?

Matching with `()` explicitly instead of `_` outlines
the fact that the pattern contains no data. Also it
would detect a type change that `_` would ignore.

### Example

```
match std::fs::create_dir("tmp-work-dir") {
    Ok(_) => println!("Working directory created"),
    Err(s) => eprintln!("Could not create directory: {s}"),
}
```

Use instead:

```
match std::fs::create_dir("tmp-work-dir") {
    Ok(()) => println!("Working directory created"),
    Err(s) => eprintln!("Could not create directory: {s}"),
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ignored_unit_patterns)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/ignored_unit_patterns.rs#L7)

impl\_hash\_borrow\_with\_str\_and\_bytes
[¶](#impl_hash_borrow_with_str_and_bytes) 📋 correctness deny
------------------------------------------------------------------------------------------------------

### What it does

This lint is concerned with the semantics of `Borrow` and `Hash` for a
type that implements all three of `Hash`, `Borrow<str>` and `Borrow<[u8]>`
as it is impossible to satisfy the semantics of Borrow and `Hash` for
both `Borrow<str>` and `Borrow<[u8]>`.

### Why is this bad?

When providing implementations for `Borrow<T>`, one should consider whether the different
implementations should act as facets or representations of the underlying type. Generic code
typically uses `Borrow<T>` when it relies on the identical behavior of these additional trait
implementations. These traits will likely appear as additional trait bounds.

In particular `Eq`, `Ord` and `Hash` must be equivalent for borrowed and owned values:
`x.borrow() == y.borrow()` should give the same result as `x == y`.
It follows then that the following equivalence must hold:
`hash(x) == hash((x as Borrow<[u8]>).borrow()) == hash((x as Borrow<str>).borrow())`

Unfortunately it doesn’t hold as `hash("abc") != hash("abc".as_bytes())`.
This happens because the `Hash` impl for str passes an additional `0xFF` byte to
the hasher to avoid collisions. For example, given the tuples `("a", "bc")`, and `("ab", "c")`,
the two tuples would have the same hash value if the `0xFF` byte was not added.

### Example

```
use std::borrow::Borrow;
use std::hash::{Hash, Hasher};

struct ExampleType {
    data: String
}

impl Hash for ExampleType {
    fn hash<H: Hasher>(&self, state: &mut H) {
        self.data.hash(state);
    }
}

impl Borrow<str> for ExampleType {
    fn borrow(&self) -> &str {
        &self.data
    }
}

impl Borrow<[u8]> for ExampleType {
    fn borrow(&self) -> &[u8] {
        self.data.as_bytes()
    }
}
```

As a consequence, hashing a `&ExampleType` and hashing the result of the two
borrows will result in different values.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.76.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+impl_hash_borrow_with_str_and_bytes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/impl_hash_with_borrow_str_and_bytes.rs#L9)

impl\_trait\_in\_params
[¶](#impl_trait_in_params) 📋 restriction allow
----------------------------------------------------------------------

### What it does

Lints when `impl Trait` is being used in a function’s parameters.

### Why restrict this?

Turbofish syntax (`::<>`) cannot be used to specify the type of an `impl Trait` parameter,
making `impl Trait` less powerful. Readability may also be a factor.

### Example

```
trait MyTrait {}
fn foo(a: impl MyTrait) {
	// [...]
}
```

Use instead:

```
trait MyTrait {}
fn foo<T: MyTrait>(a: T) {
	// [...]
}
```

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.69.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+impl_trait_in_params)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/functions/mod.rs#L76)

implicit\_clone
[¶](#implicit_clone) 📋 pedantic allow
-----------------------------------------------------

### What it does

Checks for the usage of `_.to_owned()`, `vec.to_vec()`, or similar when calling `_.clone()` would be clearer.

### Why is this bad?

These methods do the same thing as `_.clone()` but may be confusing as
to why we are calling `to_vec` on something that is already a `Vec` or calling `to_owned` on something that is already owned.

### Example

```
let a = vec![1, 2, 3];
let b = a.to_vec();
let c = a.to_owned();
```

Use instead:

```
let a = vec![1, 2, 3];
let b = a.clone();
let c = a.clone();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.52.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+implicit_clone)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1059)

implicit\_hasher
[¶](#implicit_hasher) 📋 pedantic allow
-------------------------------------------------------

### What it does

Checks for public `impl` or `fn` missing generalization
over different hashers and implicitly defaulting to the default hashing
algorithm (`SipHash`).

### Why is this bad?

`HashMap` or `HashSet` with custom hashers cannot be
used with them.

### Known problems

Suggestions for replacing constructors can contain
false-positives. Also applying suggestions can require modification of other
pieces of code, possibly including external crates.

### Example

```
impl<K: Hash + Eq, V> Serialize for HashMap<K, V> { }

pub fn foo(map: &mut HashMap<i32, i32>) { }
```

could be rewritten as

```
impl<K: Hash + Eq, V, S: BuildHasher> Serialize for HashMap<K, V, S> { }

pub fn foo<S: BuildHasher>(map: &mut HashMap<i32, i32, S>) { }
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+implicit_hasher)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/implicit_hasher.rs#L18)

implicit\_return
[¶](#implicit_return) 📋 restriction allow
----------------------------------------------------------

### What it does

Checks for missing return statements at the end of a block.

### Why restrict this?

Omitting the return keyword whenever possible is idiomatic Rust code, but:

* Programmers coming from other languages might prefer the expressiveness of `return`.
* It’s possible to miss the last returning statement because the only difference is a missing `;`.
* Especially in bigger code with multiple return paths, having a `return` keyword makes it easier to find the
  corresponding statements.

### Example

```
fn foo(x: usize) -> usize {
    x
}
```

add return

```
fn foo(x: usize) -> usize {
    return x;
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.33.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+implicit_return)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/implicit_return.rs#L13)

implicit\_saturating\_add
[¶](#implicit_saturating_add) 📋 style warn
--------------------------------------------------------------------

### What it does

Checks for implicit saturating addition.

### Why is this bad?

The built-in function is more readable and may be faster.

### Example

```
let mut u:u32 = 7000;

if u != u32::MAX {
    u += 1;
}
```

Use instead:

```
let mut u:u32 = 7000;

u = u.saturating_add(1);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.66.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+implicit_saturating_add)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/implicit_saturating_add.rs#L12)

implicit\_saturating\_sub
[¶](#implicit_saturating_sub) 📋 style warn
--------------------------------------------------------------------

### What it does

Checks for implicit saturating subtraction.

### Why is this bad?

Simplicity and readability. Instead we can easily use an builtin function.

### Example

```
let mut i: u32 = end - start;

if i != 0 {
    i -= 1;
}
```

Use instead:

```
let mut i: u32 = end - start;

i = i.saturating_sub(1);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.44.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+implicit_saturating_sub)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/implicit_saturating_sub.rs#L19)

implied\_bounds\_in\_impls
[¶](#implied_bounds_in_impls) 📋 complexity warn
--------------------------------------------------------------------------

### What it does

Looks for bounds in `impl Trait` in return position that are implied by other bounds.
This can happen when a trait is specified that another trait already has as a supertrait
(e.g. `fn() -> impl Deref + DerefMut<Target = i32>` has an unnecessary `Deref` bound,
because `Deref` is a supertrait of `DerefMut`)

### Why is this bad?

Specifying more bounds than necessary adds needless complexity for the reader.

### Limitations

This lint does not check for implied bounds transitively. Meaning that
it doesn’t check for implied bounds from supertraits of supertraits
(e.g. `trait A {} trait B: A {} trait C: B {}`, then having an `fn() -> impl A + C`)

### Example

```
fn f() -> impl Deref<Target = i32> + DerefMut<Target = i32> {
//             ^^^^^^^^^^^^^^^^^^^ unnecessary bound, already implied by the `DerefMut` trait bound
    Box::new(123)
}
```

Use instead:

```
fn f() -> impl DerefMut<Target = i32> {
    Box::new(123)
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.74.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+implied_bounds_in_impls)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/implied_bounds_in_impls.rs#L14)

impossible\_comparisons
[¶](#impossible_comparisons) 📋 correctness deny
-----------------------------------------------------------------------

### What it does

Checks for double comparisons that can never succeed

### Why is this bad?

The whole expression can be replaced by `false`,
which is probably not the programmer’s intention

### Example

```
if status_code <= 400 && status_code > 500 {}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+impossible_comparisons)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L539)

imprecise\_flops
[¶](#imprecise_flops) 📋 nursery allow
------------------------------------------------------

### What it does

Looks for floating-point expressions that
can be expressed using built-in methods to improve accuracy
at the cost of performance.

### Why is this bad?

Negatively impacts accuracy.

### Example

```
let a = 3f32;
let _ = a.powf(1.0 / 3.0);
let _ = (1.0 + a).ln();
let _ = a.exp() - 1.0;
```

Use instead:

```
let a = 3f32;
let _ = a.cbrt();
let _ = a.ln_1p();
let _ = a.exp_m1();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.43.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+imprecise_flops)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/floating_point_arithmetic/mod.rs#L20)

incompatible\_msrv
[¶](#incompatible_msrv) 📋 suspicious warn
------------------------------------------------------------

### What it does

This lint checks that no function newer than the defined MSRV (minimum
supported rust version) is used in the crate.

### Why is this bad?

It would prevent the crate to be actually used with the specified MSRV.

### Example

```
// MSRV of 1.3.0
use std::thread::sleep;
use std::time::Duration;

// Sleep was defined in `1.4.0`.
sleep(Duration::new(1, 0));
```

To fix this problem, either increase your MSRV or use another item
available in your current MSRV.

You can also locally change the MSRV that should be checked by Clippy,
for example if a feature in your crate (e.g., `modern_compiler`) should
allow you to use an item:

```
//! This crate has a MSRV of 1.3.0, but we also have an optional feature
//! `sleep_well` which requires at least Rust 1.4.0.

// When the `sleep_well` feature is set, do not warn for functions available
// in Rust 1.4.0 and below.
#![cfg_attr(feature = "sleep_well", clippy::msrv = "1.4.0")]

use std::time::Duration;

#[cfg(feature = "sleep_well")]
fn sleep_for_some_time() {
    std::thread::sleep(Duration::new(1, 0)); // Will not trigger the lint
}
```

You can also increase the MSRV in tests, by using:

```
// Use a much higher MSRV for tests while keeping the main one low
#![cfg_attr(test, clippy::msrv = "1.85.0")]

#[test]
fn my_test() {
    // The tests can use items introduced in Rust 1.85.0 and lower
    // without triggering the `incompatible_msrv` lint.
}
```

### Configuration

* `check-incompatible-msrv-in-tests`: Whether to check MSRV compatibility in `#[test]` and `#[cfg(test)]` code.

  (default: `false`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.78.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+incompatible_msrv)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/incompatible_msrv.rs#L13)

inconsistent\_digit\_grouping
[¶](#inconsistent_digit_grouping) 📋 style warn
----------------------------------------------------------------------------

### What it does

Warns if an integral or floating-point constant is
grouped inconsistently with underscores.

### Why is this bad?

Readers may incorrectly interpret inconsistently
grouped digits.

### Example

```
618_64_9189_73_511
```

Use instead:

```
61_864_918_973_511
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+inconsistent_digit_grouping)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/literal_representation.rs#L32)

inconsistent\_struct\_constructor
[¶](#inconsistent_struct_constructor) 📋 pedantic allow
----------------------------------------------------------------------------------------

### What it does

Checks for struct constructors where the order of the field
init in the constructor is inconsistent with the order in the
struct definition.

### Why is this bad?

Since the order of fields in a constructor doesn’t affect the
resulted instance as the below example indicates,

```
#[derive(Debug, PartialEq, Eq)]
struct Foo {
    x: i32,
    y: i32,
}
let x = 1;
let y = 2;

// This assertion never fails:
assert_eq!(Foo { x, y }, Foo { y, x });
```

inconsistent order can be confusing and decreases readability and consistency.

### Example

```
struct Foo {
    x: i32,
    y: i32,
}
let x = 1;
let y = 2;

Foo { y, x };
```

Use instead:

```
Foo { x, y };
```

### Configuration

* `check-inconsistent-struct-field-initializers`: Whether to suggest reordering constructor fields when initializers are present.

Warnings produced by this configuration aren’t necessarily fixed by just reordering the fields. Even if the
suggested code would compile, it can change semantics if the initializer expressions have side effects. The
following example [from rust-clippy#11846](https://github.com/rust-lang/rust-clippy/issues/11846#issuecomment-1820747924) shows how the suggestion can run into borrow check errors:

```
struct MyStruct {
    vector: Vec<u32>,
    length: usize
}
fn main() {
    let vector = vec![1,2,3];
    MyStruct { length: vector.len(), vector};
}
```

(default: `false`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.52.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+inconsistent_struct_constructor)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/inconsistent_struct_constructor.rs#L13)

index\_refutable\_slice
[¶](#index_refutable_slice) 📋 pedantic allow
--------------------------------------------------------------------

### What it does

The lint checks for slice bindings in patterns that are only used to
access individual slice values.

### Why is this bad?

Accessing slice values using indices can lead to panics. Using refutable
patterns can avoid these. Binding to individual values also improves the
readability as they can be named.

### Limitations

This lint currently only checks for immutable access inside `if let`
patterns.

### Example

```
let slice: Option<&[u32]> = Some(&[1, 2, 3]);

if let Some(slice) = slice {
    println!("{}", slice[0]);
}
```

Use instead:

```
let slice: Option<&[u32]> = Some(&[1, 2, 3]);

if let Some(&[first, ..]) = slice {
    println!("{}", first);
}
```

### Configuration

* `max-suggested-slice-pattern-length`: When Clippy suggests using a slice pattern, this is the maximum number of elements allowed in
  the slice pattern that is suggested. If more elements are necessary, the lint is suppressed.
  For example, `[_, _, _, e, ..]` is a slice pattern with 4 elements.

  (default: `3`)
* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.59.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+index_refutable_slice)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/index_refutable_slice.rs#L19)

indexing\_slicing
[¶](#indexing_slicing) 📋 restriction allow
------------------------------------------------------------

### What it does

Checks for usage of indexing or slicing that may panic at runtime.

This lint does not report on indexing or slicing operations
that always panic, [out\_of\_bounds\_indexing](#out_of_bounds_indexing) already
handles those cases.

### Why restrict this?

To avoid implicit panics from indexing and slicing.

There are “checked” alternatives which do not panic, and can be used with `unwrap()` to make
an explicit panic when it is desired.

### Limitations

This lint does not check for the usage of indexing or slicing on strings. These are covered
by the more specific `string_slice` lint.

### Example

```
// Vector
let x = vec![0, 1, 2, 3];

x[2];
x[100];
&x[2..100];

// Array
let y = [0, 1, 2, 3];

let i = 10; // Could be a runtime value
let j = 20;
&y[i..j];
```

Use instead:

```
x.get(2);
x.get(100);
x.get(2..100);

let i = 10;
let j = 20;
y.get(i..j);
```

### Configuration

* `allow-indexing-slicing-in-tests`: Whether `indexing_slicing` should be allowed in test functions or `#[cfg(test)]`

  (default: `false`)
* `suppress-restriction-lint-in-const`: Whether to suppress a restriction lint in constant code. In same
  cases the restructured operation might not be unavoidable, as the
  suggested counterparts are unavailable in constant code. This
  configuration will cause restriction lints to trigger even
  if no suggestion can be made.

  (default: `false`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+indexing_slicing)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/indexing_slicing.rs#L11)

ineffective\_bit\_mask
[¶](#ineffective_bit_mask) 📋 correctness deny
--------------------------------------------------------------------

### What it does

Checks for bit masks in comparisons which can be removed
without changing the outcome. The basic structure can be seen in the
following table:

| Comparison | Bit Op | Example | equals |
| --- | --- | --- | --- |
| `>` / `<=` | `|` / `^` | `x | 2 > 3` | `x > 3` |
| `<` / `>=` | `|` / `^` | `x ^ 1 < 4` | `x < 4` |

### Why is this bad?

Not equally evil as [`bad_bit_mask`](#bad_bit_mask),
but still a bit misleading, because the bit mask is ineffective.

### Known problems

False negatives: This lint will only match instances
where we have figured out the math (which is for a power-of-two compared
value). This means things like `x | 1 >= 7` (which would be better written
as `x >= 6`) will not be reported (but bit masks like this are fairly
uncommon).

### Example

```
if (x | 1 > 3) {  }
```

Use instead:

```
if (x >= 2) {  }
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ineffective_bit_mask)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L558)

ineffective\_open\_options
[¶](#ineffective_open_options) 📋 suspicious warn
---------------------------------------------------------------------------

### What it does

Checks if both `.write(true)` and `.append(true)` methods are called
on a same `OpenOptions`.

### Why is this bad?

`.append(true)` already enables `write(true)`, making this one
superfluous.

### Example

```
let _ = OpenOptions::new()
           .write(true)
           .append(true)
           .create(true)
           .open("file.json");
```

Use instead:

```
let _ = OpenOptions::new()
           .append(true)
           .create(true)
           .open("file.json");
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.76.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ineffective_open_options)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/ineffective_open_options.rs#L10)

inefficient\_to\_string
[¶](#inefficient_to_string) 📋 pedantic allow
--------------------------------------------------------------------

### What it does

Checks for usage of `.to_string()` on an `&&T` where
`T` implements `ToString` directly (like `&&str` or `&&String`).

### Why is this bad?

In versions of the compiler before Rust 1.82.0, this bypasses the specialized
implementation of `ToString` and instead goes through the more expensive string
formatting facilities.

### Example

```
// Generic implementation for `T: Display` is used (slow)
["foo", "bar"].iter().map(|s| s.to_string());

// OK, the specialized impl is used
["foo", "bar"].iter().map(|&s| s.to_string());
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.40.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+inefficient_to_string)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1085)

infallible\_destructuring\_match
[¶](#infallible_destructuring_match) 📋 style warn
----------------------------------------------------------------------------------

### What it does

Checks for matches being used to destructure a single-variant enum
or tuple struct where a `let` will suffice.

### Why is this bad?

Just readability – `let` doesn’t nest, whereas a `match` does.

### Example

```
enum Wrapper {
    Data(i32),
}

let wrapper = Wrapper::Data(42);

let data = match wrapper {
    Wrapper::Data(i) => i,
};
```

The correct use would be:

```
enum Wrapper {
    Data(i32),
}

let wrapper = Wrapper::Data(42);
let Wrapper::Data(data) = wrapper;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+infallible_destructuring_match)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L76)

infallible\_try\_from
[¶](#infallible_try_from) 📋 suspicious warn
-----------------------------------------------------------------

### What it does

Finds manual impls of `TryFrom` with infallible error types.

### Why is this bad?

Infallible conversions should be implemented via `From` with the blanket conversion.

### Example

```
use std::convert::Infallible;
struct MyStruct(i16);
impl TryFrom<i16> for MyStruct {
    type Error = Infallible;
    fn try_from(other: i16) -> Result<Self, Infallible> {
        Ok(Self(other.into()))
    }
}
```

Use instead:

```
struct MyStruct(i16);
impl From<i16> for MyStruct {
    fn from(other: i16) -> Self {
        Self(other)
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.89.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+infallible_try_from)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/infallible_try_from.rs#L8)

infinite\_iter
[¶](#infinite_iter) 📋 correctness deny
-----------------------------------------------------

### What it does

Checks for iteration that is guaranteed to be infinite.

### Why is this bad?

While there may be places where this is acceptable
(e.g., in event streams), in most cases this is simply an error.

### Example

```
use std::iter;

iter::repeat(1_u8).collect::<Vec<_>>();
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+infinite_iter)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/infinite_iter.rs#L9)

infinite\_loop
[¶](#infinite_loop) 📋 restriction allow
------------------------------------------------------

### What it does

Checks for infinite loops in a function where the return type is not `!`
and lint accordingly.

### Why restrict this?

Making the return type `!` serves as documentation that the function does not return.
If the function is not intended to loop infinitely, then this lint may detect a bug.

### Example

```
fn run_forever() {
    loop {
        // do something
    }
}
```

If infinite loops are as intended:

```
fn run_forever() -> ! {
    loop {
        // do something
    }
}
```

Otherwise add a `break` or `return` condition:

```
fn run_forever() {
    loop {
        // do something
        if condition {
            break;
        }
    }
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.76.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+infinite_loop)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L268)

inherent\_to\_string
[¶](#inherent_to_string) 📋 style warn
----------------------------------------------------------

### What it does

Checks for the definition of inherent methods with a signature of `to_string(&self) -> String`.

### Why is this bad?

This method is also implicitly defined if a type implements the `Display` trait. As the functionality of `Display` is much more versatile, it should be preferred.

### Example

```
pub struct A;

impl A {
    pub fn to_string(&self) -> String {
        "I am A".to_string()
    }
}
```

Use instead:

```
use std::fmt;

pub struct A;

impl fmt::Display for A {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "I am A")
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.38.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+inherent_to_string)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/inherent_to_string.rs#L11)

inherent\_to\_string\_shadow\_display
[¶](#inherent_to_string_shadow_display) 📋 correctness deny
------------------------------------------------------------------------------------------------

### What it does

Checks for the definition of inherent methods with a signature of `to_string(&self) -> String` and if the type implementing this method also implements the `Display` trait.

### Why is this bad?

This method is also implicitly defined if a type implements the `Display` trait. The less versatile inherent method will then shadow the implementation introduced by `Display`.

### Example

```
use std::fmt;

pub struct A;

impl A {
    pub fn to_string(&self) -> String {
        "I am A".to_string()
    }
}

impl fmt::Display for A {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "I am A, too")
    }
}
```

Use instead:

```
use std::fmt;

pub struct A;

impl fmt::Display for A {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "I am A")
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.38.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+inherent_to_string_shadow_display)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/inherent_to_string.rs#L47)

init\_numbered\_fields
[¶](#init_numbered_fields) 📋 style warn
--------------------------------------------------------------

### What it does

Checks for tuple structs initialized with field syntax.
It will however not lint if a base initializer is present.
The lint will also ignore code in macros.

### Why is this bad?

This may be confusing to the uninitiated and adds no
benefit as opposed to tuple initializers

### Example

```
struct TupleStruct(u8, u16);

let _ = TupleStruct {
    0: 1,
    1: 23,
};

// should be written as
let base = TupleStruct(1, 23);

// This is OK however
let _ = TupleStruct { 0: 42, ..base };
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.59.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+init_numbered_fields)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/init_numbered_fields.rs#L10)

inline\_always
[¶](#inline_always) 📋 pedantic allow
---------------------------------------------------

### What it does

Checks for items annotated with `#[inline(always)]`,
unless the annotated function is empty or simply panics.

### Why is this bad?

While there are valid uses of this annotation (and once
you know when to use it, by all means `allow` this lint), it’s a common
newbie-mistake to pepper one’s code with it.

As a rule of thumb, before slapping `#[inline(always)]` on a function,
measure if that additional function call really affects your runtime profile
sufficiently to make up for the increase in compile time.

### Known problems

False positives, big time. This lint is meant to be
deactivated by everyone doing serious performance work. This means having
done the measurement.

### Example

```
#[inline(always)]
fn not_quite_hot_code(..) { ... }
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+inline_always)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/attrs/mod.rs#L240)

inline\_asm\_x86\_att\_syntax
[¶](#inline_asm_x86_att_syntax) 📋 restriction allow
---------------------------------------------------------------------------------

### What it does

Checks for usage of AT&T x86 assembly syntax.

### Why restrict this?

To enforce consistent use of Intel x86 assembly syntax.

### Example

```
asm!("lea ({}), {}", in(reg) ptr, lateout(reg) _, options(att_syntax));
```

Use instead:

```
asm!("lea {}, [{}]", lateout(reg) _, in(reg) ptr);
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+inline_asm_x86_att_syntax)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/asm_syntax.rs#L59)

inline\_asm\_x86\_intel\_syntax
[¶](#inline_asm_x86_intel_syntax) 📋 restriction allow
-------------------------------------------------------------------------------------

### What it does

Checks for usage of Intel x86 assembly syntax.

### Why restrict this?

To enforce consistent use of AT&T x86 assembly syntax.

### Example

```
asm!("lea {}, [{}]", lateout(reg) _, in(reg) ptr);
```

Use instead:

```
asm!("lea ({}), {}", in(reg) ptr, lateout(reg) _, options(att_syntax));
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+inline_asm_x86_intel_syntax)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/asm_syntax.rs#L91)

inline\_fn\_without\_body
[¶](#inline_fn_without_body) 📋 correctness deny
-------------------------------------------------------------------------

### What it does

Checks for `#[inline]` on trait methods without bodies

### Why is this bad?

Only implementations of trait methods may be inlined.
The inline attribute is ignored for trait methods without bodies.

### Example

```
trait Animal {
    #[inline]
    fn name(&self) -> &'static str;
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+inline_fn_without_body)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/inline_fn_without_body.rs#L8)

inline\_modules
[¶](#inline_modules) 📋 restriction allow
--------------------------------------------------------

### What it does

Checks that module layout does not use inline modules.
Inline test modules (anything annotated with `#[cfg(test)]`) are not linted.

### Why restrict this?

Having multiple module layout styles in a project can be confusing.

### Known problems

The lint currently doesn’t lint inline modules whose parent module is annotated
with the `#[path]` attribute.

### Example

```
// in `src/lib.rs`
mod foo {
   /* module contents */
}
```

Use instead:

```
// in `src/lib.rs`
mod foo;
// in `src/foo.rs` (or `src/foo/mod.rs`)
/* module contents */
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.97.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+inline_modules)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/module_style.rs#L11)

inline\_trait\_bounds
[¶](#inline_trait_bounds) 📋 restriction allow
-------------------------------------------------------------------

### What it does

Enforce that `where` bounds are used for all trait bounds.

### Why restrict this?

Enforce a single style throughout a codebase.
Avoid uncertainty about whether a bound should be inline
or out-of-line (i.e. a where bound).
Avoid complex inline bounds, which could make a function declaration more difficult to read.

### Known limitations

Only lints functions and method declararions. Bounds on structs, enums,
and impl blocks are not yet covered.

### Example

```
fn foo<T: Clone>() {}
```

Use instead:

```
fn foo<T>() where T: Clone {}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.97.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+inline_trait_bounds)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/inline_trait_bounds.rs#L11)

inspect\_for\_each
[¶](#inspect_for_each) 📋 complexity warn
-----------------------------------------------------------

### What it does

Checks for usage of `inspect().for_each()`.

### Why is this bad?

It is the same as performing the computation
inside `inspect` at the beginning of the closure in `for_each`.

### Example

```
[1,2,3,4,5].iter()
.inspect(|&x| println!("inspect the number: {}", x))
.for_each(|&x| {
    assert!(x >= 0);
});
```

Can be written as

```
[1,2,3,4,5].iter()
.for_each(|&x| {
    println!("inspect the number: {}", x);
    assert!(x >= 0);
});
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.51.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+inspect_for_each)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1109)

int\_plus\_one
[¶](#int_plus_one) 📋 complexity warn
---------------------------------------------------

### What it does

Checks for usage of `x >= y + 1` or `x - 1 >= y` (and `<=`) in a block

### Why is this bad?

Readability – better to use `> y` instead of `>= y + 1`.

### Example

```
if x >= y + 1 {}
```

Use instead:

```
if x > y {}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+int_plus_one)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/int_plus_one.rs#L9)

integer\_division
[¶](#integer_division) 📋 restriction allow
------------------------------------------------------------

### What it does

Checks for division of integers

### Why restrict this?

When outside of some very specific algorithms,
integer division is very often a mistake because it discards the
remainder.

### Example

```
let x = 3 / 2;
println!("{}", x);
```

Use instead:

```
let x = 3f32 / 2f32;
println!("{}", x);
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.37.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+integer_division)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L598)

integer\_division\_remainder\_used
[¶](#integer_division_remainder_used) 📋 restriction allow
--------------------------------------------------------------------------------------------

### What it does

Checks for the usage of division (`/`) and remainder (`%`) operations
when performed on any integer types using the default `Div` and `Rem` trait implementations.

### Why restrict this?

In cryptographic contexts, division can result in timing sidechannel vulnerabilities,
and needs to be replaced with constant-time code instead (e.g. Barrett reduction).

### Example

```
let my_div = 10 / 2;
```

Use instead:

```
let my_div = 10 >> 1;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.79.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+integer_division_remainder_used)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L624)

into\_iter\_on\_ref
[¶](#into_iter_on_ref) 📋 style warn
-------------------------------------------------------

### What it does

Checks for `into_iter` calls on references which should be replaced by `iter`
or `iter_mut`.

### Why is this bad?

Readability. Calling `into_iter` on a reference will not move out its
content into the resulting iterator, which is confusing. It is better just call `iter` or
`iter_mut` directly.

### Example

```
(&vec).into_iter();
```

Use instead:

```
(&vec).iter();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.32.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+into_iter_on_ref)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1139)

into\_iter\_without\_iter
[¶](#into_iter_without_iter) 📋 pedantic allow
-----------------------------------------------------------------------

### What it does

This is the opposite of the `iter_without_into_iter` lint.
It looks for `IntoIterator for (&|&mut) Type` implementations without an inherent `iter` or `iter_mut` method
on the type or on any of the types in its `Deref` chain.

### Why is this bad?

It’s not bad, but having them is idiomatic and allows the type to be used in iterator chains
by just calling `.iter()`, instead of the more awkward `<&Type>::into_iter` or `(&val).into_iter()` syntax
in case of ambiguity with another `IntoIterator` impl.

### Limitations

This lint focuses on providing an idiomatic API. Therefore, it will only
lint on types which are accessible outside of the crate. For internal types,
these methods can be added on demand if they are actually needed. Otherwise,
it would trigger the [`dead_code`](https://doc.rust-lang.org/rustc/lints/listing/warn-by-default.html#dead-code) lint for the unused method.

### Example

```
struct MySlice<'a>(&'a [u8]);
impl<'a> IntoIterator for &MySlice<'a> {
    type Item = &'a u8;
    type IntoIter = std::slice::Iter<'a, u8>;
    fn into_iter(self) -> Self::IntoIter {
        self.0.iter()
    }
}
```

Use instead:

```
struct MySlice<'a>(&'a [u8]);
impl<'a> MySlice<'a> {
    pub fn iter(&self) -> std::slice::Iter<'a, u8> {
        self.into_iter()
    }
}
impl<'a> IntoIterator for &MySlice<'a> {
    type Item = &'a u8;
    type IntoIter = std::slice::Iter<'a, u8>;
    fn into_iter(self) -> Self::IntoIter {
        self.0.iter()
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.75.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+into_iter_without_iter)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/iter_without_into_iter.rs#L11)

invalid\_regex
[¶](#invalid_regex) 📋 correctness deny
-----------------------------------------------------

### What it does

Checks [regex](https://crates.io/crates/regex) creation
(with `Regex::new`, `RegexBuilder::new`, or `RegexSet::new`) for correct
regex syntax.

### Why is this bad?

This will lead to a runtime panic.

### Example

```
Regex::new("(")
```

Use instead:

```
Regex::new("\(")
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+invalid_regex)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/regex.rs#L16)

invalid\_upcast\_comparisons
[¶](#invalid_upcast_comparisons) 📋 pedantic allow
------------------------------------------------------------------------------

### What it does

Checks for comparisons where the relation is always either
true or false, but where one side has been upcast so that the comparison is
necessary. Only integer types are checked.

### Why is this bad?

An expression like `let x : u8 = ...; (x as u32) > 300`
will mistakenly imply that it is possible for `x` to be outside the range of
`u8`.

### Example

```
let x: u8 = 1;
(x as u32) > 300;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+invalid_upcast_comparisons)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L647)

inverted\_saturating\_sub
[¶](#inverted_saturating_sub) 📋 correctness deny
--------------------------------------------------------------------------

### What it does

Checks for comparisons between integers, followed by subtracting the greater value from the
lower one.

### Why is this bad?

This could result in an underflow and is most likely not what the user wants. If this was
intended to be a saturated subtraction, consider using the `saturating_sub` method directly.

### Example

```
let a = 12u32;
let b = 13u32;

let result = if a > b { b - a } else { 0 };
```

Use instead:

```
let a = 12u32;
let b = 13u32;

let result = a.saturating_sub(b);
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.83.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+inverted_saturating_sub)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/implicit_saturating_sub.rs#L51)

invisible\_characters
[¶](#invisible_characters) 📋 correctness deny
-------------------------------------------------------------------

### What it does

Checks for invisible Unicode characters in the code.

### Why is this bad?

Having an invisible character in the code makes for all
sorts of April fools, but otherwise is very much frowned upon.

### Example

You don’t see it, but there may be a zero-width space or soft hyphen
some­where in this text.

### Past names

* zero\_width\_space

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+invisible_characters)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unicode.rs#L12)

io\_other\_error
[¶](#io_other_error) 📋 style warn
--------------------------------------------------

This lint warns on calling `io::Error::new(..)` with a kind of
`io::ErrorKind::Other`.

### Why is this bad?

Since Rust 1.74, there’s the `io::Error::other(_)` shortcut.

### Example

```
use std::io;
let _ = io::Error::new(io::ErrorKind::Other, "bad".to_string());
```

Use instead:

```
let _ = std::io::Error::other("bad".to_string());
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.87.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+io_other_error)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1166)

ip\_constant
[¶](#ip_constant) 📋 pedantic allow
-----------------------------------------------

### What it does

Checks for IP addresses that could be replaced with predefined constants such as
`Ipv4Addr::new(127, 0, 0, 1)` instead of using the appropriate constants.

### Why is this bad?

Using specific IP addresses like `127.0.0.1` or `::1` is less clear and less maintainable than using the
predefined constants `Ipv4Addr::LOCALHOST` or `Ipv6Addr::LOCALHOST`. These constants improve code
readability, make the intent explicit, and are less error-prone.

### Example

```
use std::net::{Ipv4Addr, Ipv6Addr};

// IPv4 loopback
let addr_v4 = Ipv4Addr::new(127, 0, 0, 1);

// IPv6 loopback
let addr_v6 = Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1);
```

Use instead:

```
use std::net::{Ipv4Addr, Ipv6Addr};

// IPv4 loopback
let addr_v4 = Ipv4Addr::LOCALHOST;

// IPv6 loopback
let addr_v6 = Ipv6Addr::LOCALHOST;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.89.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ip_constant)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1188)

is\_digit\_ascii\_radix
[¶](#is_digit_ascii_radix) 📋 style warn
---------------------------------------------------------------

### What it does

Finds usages of [`char::is_digit`](https://doc.rust-lang.org/stable/std/primitive.char.html#method.is_digit) that
can be replaced with [`is_ascii_digit`](https://doc.rust-lang.org/stable/std/primitive.char.html#method.is_ascii_digit) or
[`is_ascii_hexdigit`](https://doc.rust-lang.org/stable/std/primitive.char.html#method.is_ascii_hexdigit).

### Why is this bad?

`is_digit(..)` is slower and requires specifying the radix.

### Example

```
let c: char = '6';
c.is_digit(10);
c.is_digit(16);
```

Use instead:

```
let c: char = '6';
c.is_ascii_digit();
c.is_ascii_hexdigit();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.62.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+is_digit_ascii_radix)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1224)

items\_after\_statements
[¶](#items_after_statements) 📋 pedantic allow
----------------------------------------------------------------------

### What it does

Checks for items declared after some statement in a block.

### Why is this bad?

Items live for the entire scope they are declared
in. But statements are processed in order. This might cause confusion as
it’s hard to figure out which item is meant in a statement.

### Example

```
fn foo() {
    println!("cake");
}

fn main() {
    foo(); // prints "foo"
    fn foo() {
        println!("foo");
    }
    foo(); // prints "foo"
}
```

Use instead:

```
fn foo() {
    println!("cake");
}

fn main() {
    fn foo() {
        println!("foo");
    }
    foo(); // prints "foo"
    foo(); // prints "foo"
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+items_after_statements)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/items_after_statements.rs#L5)

items\_after\_test\_module
[¶](#items_after_test_module) 📋 style warn
---------------------------------------------------------------------

### What it does

Triggers if an item is declared after the testing module marked with `#[cfg(test)]`.

### Why is this bad?

Having items declared after the testing module is confusing and may lead to bad test coverage.

### Example

```
#[cfg(test)]
mod tests {
    // [...]
}

fn my_function() {
    // [...]
}
```

Use instead:

```
fn my_function() {
    // [...]
}

#[cfg(test)]
mod tests {
    // [...]
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.71.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+items_after_test_module)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/items_after_test_module.rs#L10)

iter\_cloned\_collect
[¶](#iter_cloned_collect) 📋 style warn
------------------------------------------------------------

### What it does

Checks for the use of `.cloned().collect()` on slice to
create a `Vec`.

### Why is this bad?

`.to_vec()` is clearer

### Example

```
let s = [1, 2, 3, 4, 5];
let s2: Vec<isize> = s[..].iter().cloned().collect();
```

The better use would be:

```
let s = [1, 2, 3, 4, 5];
let s2: Vec<isize> = s.to_vec();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_cloned_collect)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1251)

iter\_count
[¶](#iter_count) 📋 complexity warn
----------------------------------------------

### What it does

Checks for the use of `.iter().count()`.

### Why is this bad?

`.len()` is more efficient and more
readable.

### Example

```
let some_vec = vec![0, 1, 2, 3];

some_vec.iter().count();
&some_vec[..].iter().count();
```

Use instead:

```
let some_vec = vec![0, 1, 2, 3];

some_vec.len();
&some_vec[..].len();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.52.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_count)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1275)

iter\_filter\_is\_ok
[¶](#iter_filter_is_ok) 📋 pedantic allow
-------------------------------------------------------------

### What it does

Checks for usage of `.filter(Result::is_ok)` that may be replaced with a `.flatten()` call.
This lint will require additional changes to the follow-up calls as it affects the type.

### Why is this bad?

This pattern is often followed by manual unwrapping of `Result`. The simplification
results in more readable and succinct code without the need for manual unwrapping.

### Example

```
vec![Ok::<i32, String>(1)].into_iter().filter(Result::is_ok);
```

Use instead:

```
vec![Ok::<i32, String>(1)].into_iter().flatten();
```

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.77.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_filter_is_ok)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1304)

iter\_filter\_is\_some
[¶](#iter_filter_is_some) 📋 pedantic allow
-----------------------------------------------------------------

### What it does

Checks for usage of `.filter(Option::is_some)` that may be replaced with a `.flatten()` call.
This lint will require additional changes to the follow-up calls as it affects the type.

### Why is this bad?

This pattern is often followed by manual unwrapping of the `Option`. The simplification
results in more readable and succinct code without the need for manual unwrapping.

### Example

```
vec![Some(1)].into_iter().filter(Option::is_some);
```

Use instead:

```
vec![Some(1)].into_iter().flatten();
```

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.77.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_filter_is_some)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1328)

iter\_kv\_map
[¶](#iter_kv_map) 📋 complexity warn
-------------------------------------------------

### What it does

Checks for iterating a map (`HashMap` or `BTreeMap`) and
ignoring either the keys or values.

### Why is this bad?

Readability. There are `keys` and `values` methods that
can be used to express that we only need the keys or the values.

### Example

```
let map: HashMap<u32, u32> = HashMap::new();
let values = map.iter().map(|(_, value)| value).collect::<Vec<_>>();
```

Use instead:

```
let map: HashMap<u32, u32> = HashMap::new();
let values = map.values().collect::<Vec<_>>();
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.66.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_kv_map)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1352)

iter\_next\_loop
[¶](#iter_next_loop) 📋 correctness deny
--------------------------------------------------------

### What it does

Checks for loops on `x.next()`.

### Why is this bad?

`next()` returns either `Some(value)` if there was a
value, or `None` otherwise. The insidious thing is that `Option<_>`
implements `IntoIterator`, so that possibly one value will be iterated,
leading to some hard to find bugs. No one will want to write such code
[except to win an Underhanded Rust
Contest](https://www.reddit.com/r/rust/comments/3hb0wm/underhanded_rust_contest/cu5yuhr).

### Example

```
for x in y.next() {
    ..
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_next_loop)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L310)

iter\_next\_slice
[¶](#iter_next_slice) 📋 style warn
----------------------------------------------------

### What it does

Checks for usage of `iter().next()` or `iter_mut().next()` on a Slice or an Array

### Why is this bad?

These can be shortened into `.first()` or `.first_mut()`

### Example

```
a[2..].iter().next();
b.iter().next();
c.iter_mut().next();
```

should be written as:

```
a.get(2);
b.first();
c.first_mut();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.46.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_next_slice)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1383)

iter\_not\_returning\_iterator
[¶](#iter_not_returning_iterator) 📋 pedantic allow
---------------------------------------------------------------------------------

### What it does

Detects methods named `iter` or `iter_mut` that do not have a return type that implements `Iterator`.

### Why is this bad?

Methods named `iter` or `iter_mut` conventionally return an `Iterator`.

### Example

```
// `String` does not implement `Iterator`
struct Data {}
impl Data {
    fn iter(&self) -> String {
        todo!()
    }
}
```

Use instead:

```
use std::str::Chars;
struct Data {}
impl Data {
    fn iter(&self) -> Chars<'static> {
        todo!()
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.57.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_not_returning_iterator)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/iter_not_returning_iterator.rs#L9)

iter\_nth
[¶](#iter_nth) 📋 style warn
-------------------------------------

### What it does

Checks for usage of `.iter().nth()`/`.iter_mut().nth()` on standard library types that have
equivalent `.get()`/`.get_mut()` methods.

### Why is this bad?

`.get()` and `.get_mut()` are equivalent but more concise.

### Example

```
let some_vec = vec![0, 1, 2, 3];
let bad_vec = some_vec.iter().nth(3);
let bad_slice = &some_vec[..].iter().nth(3);
```

The correct use would be:

```
let some_vec = vec![0, 1, 2, 3];
let bad_vec = some_vec.get(3);
let bad_slice = &some_vec[..].get(3);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_nth)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1414)

iter\_nth\_zero
[¶](#iter_nth_zero) 📋 style warn
------------------------------------------------

### What it does

Checks for the use of `iter.nth(0)`.

### Why is this bad?

`iter.next()` is equivalent to
`iter.nth(0)`, as they both consume the next element,
but is more readable.

### Example

```
let x = s.iter().nth(0);
```

Use instead:

```
let x = s.iter().next();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.42.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_nth_zero)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1440)

iter\_on\_empty\_collections
[¶](#iter_on_empty_collections) 📋 nursery allow
----------------------------------------------------------------------------

### What it does

Checks for calls to `iter`, `iter_mut` or `into_iter` on empty collections

### Why is this bad?

It is simpler to use the empty function from the standard library:

### Example

```
use std::{slice, option};
let a: slice::Iter<i32> = [].iter();
let f: option::IntoIter<i32> = None.into_iter();
```

Use instead:

```
use std::iter;
let a: iter::Empty<i32> = iter::empty();
let b: iter::Empty<i32> = iter::empty();
```

### Known problems

The type of the resulting iterator might become incompatible with its usage

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.65.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_on_empty_collections)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1470)

iter\_on\_single\_items
[¶](#iter_on_single_items) 📋 nursery allow
------------------------------------------------------------------

### What it does

Checks for calls to `iter`, `iter_mut` or `into_iter` on collections containing a single item

### Why is this bad?

It is simpler to use the once function from the standard library:

### Example

```
let a = [123].iter();
let b = Some(123).into_iter();
```

Use instead:

```
use std::iter;
let a = iter::once(&123);
let b = iter::once(123);
```

### Known problems

The type of the resulting iterator might become incompatible with its usage

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.65.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_on_single_items)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1502)

iter\_out\_of\_bounds
[¶](#iter_out_of_bounds) 📋 suspicious warn
----------------------------------------------------------------

### What it does

Looks for iterator combinator calls such as `.take(x)` or `.skip(x)`
where `x` is greater than the amount of items that an iterator will produce.

### Why is this bad?

Taking or skipping more items than there are in an iterator either creates an iterator
with all items from the original iterator or an iterator with no items at all.
This is most likely not what the user intended to do.

### Example

```
for _ in [1, 2, 3].iter().take(4) {}
```

Use instead:

```
for _ in [1, 2, 3].iter() {}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.74.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_out_of_bounds)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1533)

iter\_over\_hash\_type
[¶](#iter_over_hash_type) 📋 restriction allow
--------------------------------------------------------------------

### What it does

This is a restriction lint which prevents the use of hash types (i.e., `HashSet` and `HashMap`) in for loops.

### Why restrict this?

Because hash types are unordered, when iterated through such as in a `for` loop, the values are returned in
an undefined order. As a result, on redundant systems this may cause inconsistencies and anomalies.
In addition, the unknown order of the elements may reduce readability or introduce other undesired
side effects.

### Example

```
    let my_map = std::collections::HashMap::<i32, String>::new();
    for (key, value) in my_map { /* ... */ }
```

Use instead:

```
    let my_map = std::collections::HashMap::<i32, String>::new();
    let mut keys = my_map.keys().clone().collect::<Vec<_>>();
    keys.sort();
    for key in keys {
        let value = &my_map[key];
    }
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.76.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_over_hash_type)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/iter_over_hash_type.rs#L7)

iter\_overeager\_cloned
[¶](#iter_overeager_cloned) 📋 perf warn
---------------------------------------------------------------

### What it does

Checks for usage of `_.cloned().<func>()` where call to `.cloned()` can be postponed.

### Why is this bad?

It’s often inefficient to clone all elements of an iterator, when eventually, only some
of them will be consumed.

### Known Problems

This `lint` removes the side of effect of cloning items in the iterator.
A code that relies on that side-effect could fail.

### Examples

```
vec.iter().cloned().take(10);
vec.iter().cloned().last();
```

Use instead:

```
vec.iter().take(10).cloned();
vec.iter().last().cloned();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.60.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_overeager_cloned)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1557)

iter\_skip\_next
[¶](#iter_skip_next) 📋 style warn
--------------------------------------------------

### What it does

Checks for usage of `.skip(x).next()` on iterators.

### Why is this bad?

`.nth(x)` is cleaner

### Example

```
let some_vec = vec![0, 1, 2, 3];
let bad_vec = some_vec.iter().skip(3).next();
let bad_slice = &some_vec[..].iter().skip(3).next();
```

The correct use would be:

```
let some_vec = vec![0, 1, 2, 3];
let bad_vec = some_vec.iter().nth(3);
let bad_slice = &some_vec[..].iter().nth(3);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_skip_next)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1588)

iter\_skip\_zero
[¶](#iter_skip_zero) 📋 correctness deny
--------------------------------------------------------

### What it does

Checks for usage of `.skip(0)` on iterators.

### Why is this bad?

This was likely intended to be `.skip(1)` to skip the first element, as `.skip(0)` does
nothing. If not, the call should be removed.

### Example

```
let v = vec![1, 2, 3];
let x = v.iter().skip(0).collect::<Vec<_>>();
let y = v.iter().collect::<Vec<_>>();
assert_eq!(x, y);
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_skip_zero)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1613)

iter\_with\_drain
[¶](#iter_with_drain) 📋 nursery allow
-------------------------------------------------------

### What it does

Checks for usage of `.drain(..)` on `Vec` and `VecDeque` for iteration.

### Why is this bad?

`.into_iter()` is simpler with better performance.

### Example

```
let mut foo = vec![0, 1, 2, 3];
let bar: HashSet<usize> = foo.drain(..).collect();
```

Use instead:

```
let foo = vec![0, 1, 2, 3];
let bar: HashSet<usize> = foo.into_iter().collect();
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.61.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_with_drain)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1634)

iter\_without\_into\_iter
[¶](#iter_without_into_iter) 📋 pedantic allow
-----------------------------------------------------------------------

### What it does

Looks for `iter` and `iter_mut` methods without an associated `IntoIterator for (&|&mut) Type` implementation.

### Why is this bad?

It’s not bad, but having them is idiomatic and allows the type to be used in for loops directly
(`for val in &iter {}`), without having to first call `iter()` or `iter_mut()`.

### Limitations

This lint focuses on providing an idiomatic API. Therefore, it will only
lint on types which are accessible outside of the crate. For internal types,
the `IntoIterator` trait can be implemented on demand if it is actually needed.

### Example

```
struct MySlice<'a>(&'a [u8]);
impl<'a> MySlice<'a> {
    pub fn iter(&self) -> std::slice::Iter<'a, u8> {
        self.0.iter()
    }
}
```

Use instead:

```
struct MySlice<'a>(&'a [u8]);
impl<'a> MySlice<'a> {
    pub fn iter(&self) -> std::slice::Iter<'a, u8> {
        self.0.iter()
    }
}
impl<'a> IntoIterator for &MySlice<'a> {
    type Item = &'a u8;
    type IntoIter = std::slice::Iter<'a, u8>;
    fn into_iter(self) -> Self::IntoIter {
        self.iter()
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.75.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iter_without_into_iter)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/iter_without_into_iter.rs#L63)

iterator\_step\_by\_zero
[¶](#iterator_step_by_zero) 📋 correctness deny
-----------------------------------------------------------------------

### What it does

Checks for calling `.step_by(0)` on iterators which panics.

### Why is this bad?

This very much looks like an oversight. Use `panic!()` instead if you
actually intend to panic.

### Example

```
for x in (0..100).step_by(0) {
    //..
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+iterator_step_by_zero)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1659)

join\_absolute\_paths
[¶](#join_absolute_paths) 📋 suspicious warn
-----------------------------------------------------------------

### What it does

Checks for calls to `Path::join` that start with a path separator (`\\` or `/`).

### Why is this bad?

If the argument to `Path::join` starts with a separator, it will overwrite
the original path. If this is intentional, prefer using `Path::new` instead.

Note the behavior is platform dependent. A leading `\\` will be accepted
on unix systems as part of the file name

See [`Path::join`](https://doc.rust-lang.org/std/path/struct.Path.html#method.join)

### Example

```
let path = Path::new("/bin");
let joined_path = path.join("/sh");
assert_eq!(joined_path, PathBuf::from("/sh"));
```

Use instead;

```
let path = Path::new("/bin");

// If this was unintentional, remove the leading separator
let joined_path = path.join("sh");
assert_eq!(joined_path, PathBuf::from("/bin/sh"));

// If this was intentional, create a new path instead
let new = Path::new("/sh");
assert_eq!(new, PathBuf::from("/sh"));
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.76.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+join_absolute_paths)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1679)

just\_underscores\_and\_digits
[¶](#just_underscores_and_digits) 📋 style warn
-----------------------------------------------------------------------------

### What it does

Checks if you have variables whose name consists of just
underscores and digits.

### Why is this bad?

It’s hard to memorize what a variable means without a
descriptive name.

### Example

```
let _1 = 1;
let ___1 = 1;
let __1___2 = 11;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+just_underscores_and_digits)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/non_expressive_names.rs#L12)

large\_const\_arrays
[¶](#large_const_arrays) 📋 perf warn
---------------------------------------------------------

### What it does

Checks for large `const` arrays that should
be defined as `static` instead.

### Why is this bad?

Performance: const variables are inlined upon use.
Static items result in only one instance and has a fixed location in memory.

### Example

```
pub const a = [0u32; 1_000_000];
```

Use instead:

```
pub static a = [0u32; 1_000_000];
```

### Configuration

* `array-size-threshold`: The maximum allowed size for arrays on the stack

  (default: `16384`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.44.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+large_const_arrays)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/large_const_arrays.rs#L10)

large\_digit\_groups
[¶](#large_digit_groups) 📋 pedantic allow
--------------------------------------------------------------

### What it does

Warns if the digits of an integral or floating-point
constant are grouped into groups that
are too large.

### Why is this bad?

Negatively impacts readability.

### Example

```
let x: u64 = 6186491_8973511;
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+large_digit_groups)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/literal_representation.rs#L60)

large\_enum\_variant
[¶](#large_enum_variant) 📋 perf warn
---------------------------------------------------------

### What it does

Checks for large size differences between variants on
`enum`s.

### Why is this bad?

Enum size is bounded by the largest variant. Having one
large variant can penalize the memory layout of that enum.

### Known problems

This lint obviously cannot take the distribution of
variants in your running program into account. It is possible that the
smaller variants make up less than 1% of all instances, in which case
the overhead is negligible and the boxing is counter-productive. Always
measure the change this lint suggests.

For types that implement `Copy`, the suggestion to `Box` a variant’s
data would require removing the trait impl. The types can of course
still be `Clone`, but that is worse ergonomically. Depending on the
use case it may be possible to store the large data in an auxiliary
structure (e.g. Arena or ECS).

The lint will ignore the impact of generic types to the type layout by
assuming every type parameter is zero-sized. Depending on your use case,
this may lead to a false positive.

### Example

```
enum Test {
    A(i32),
    B([i32; 8000]),
}
```

Use instead:

```
// Possibly better
enum Test2 {
    A(i32),
    B(Box<[i32; 8000]>),
}
```

### Configuration

* `enum-variant-size-threshold`: The maximum size of an enum’s variant to avoid box suggestion

  (default: `200`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+large_enum_variant)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/large_enum_variant.rs#L12)

large\_futures
[¶](#large_futures) 📋 pedantic allow
---------------------------------------------------

### What it does

It checks for the size of a `Future` created by `async fn` or `async {}`.

### Why is this bad?

Due to the current [unideal implementation](https://github.com/rust-lang/rust/issues/69826) of `Coroutine`,
large size of a `Future` may cause stack overflows.

### Example

```
async fn large_future(_x: [u8; 16 * 1024]) {}

pub async fn trigger() {
    large_future([0u8; 16 * 1024]).await;
}
```

`Box::pin` the big future instead.

```
async fn large_future(_x: [u8; 16 * 1024]) {}

pub async fn trigger() {
    Box::pin(large_future([0u8; 16 * 1024])).await;
}
```

### Configuration

* `future-size-threshold`: The maximum byte size a `Future` can have, before it triggers the `clippy::large_futures` lint

  (default: `16384`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.70.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+large_futures)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/large_futures.rs#L12)

large\_include\_file
[¶](#large_include_file) 📋 restriction allow
-----------------------------------------------------------------

### What it does

Checks for the inclusion of large files via `include_bytes!()`
or `include_str!()`.

### Why restrict this?

Including large files can undesirably increase the size of the binary produced by the compiler.
This lint may be used to catch mistakes where an unexpectedly large file is included, or
temporarily to obtain a list of all large files.

### Example

```
let included_str = include_str!("very_large_file.txt");
let included_bytes = include_bytes!("very_large_file.txt");
```

Use instead:

```
use std::fs;

// You can load the file at runtime
let string = fs::read_to_string("very_large_file.txt")?;
let bytes = fs::read("very_large_file.txt")?;
```

### Configuration

* `max-include-file-size`: The maximum size of a file included via `include_bytes!()` or `include_str!()`, in bytes

  (default: `1000000`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.62.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+large_include_file)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/large_include_file.rs#L10)

large\_stack\_arrays
[¶](#large_stack_arrays) 📋 pedantic allow
--------------------------------------------------------------

### What it does

Checks for local arrays that may be too large.

### Why is this bad?

Large local arrays may cause stack overflow.

### Example

```
let a = [0u32; 1_000_000];
```

### Configuration

* `array-size-threshold`: The maximum allowed size for arrays on the stack

  (default: `16384`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.41.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+large_stack_arrays)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/large_stack_arrays.rs#L14)

large\_stack\_frames
[¶](#large_stack_frames) 📋 nursery allow
-------------------------------------------------------------

### What it does

Checks for functions that use a lot of stack space.

This often happens when constructing a large type, such as an array with a lot of elements,
or constructing *many* smaller-but-still-large structs, or copying around a lot of large types.

This lint is a more general version of [`large_stack_arrays`](https://rust-lang.github.io/rust-clippy/master/#large_stack_arrays)
that is intended to look at functions as a whole instead of only individual array expressions inside of a function.

### Why is this bad?

The stack region of memory is very limited in size (usually *much* smaller than the heap) and attempting to
use too much will result in a stack overflow and crash the program.
To avoid this, you should consider allocating large types on the heap instead (e.g. by boxing them).

Keep in mind that the code path to construction of large types does not even need to be reachable;
it purely needs to *exist* inside of the function to contribute to the stack size.
For example, this causes a stack overflow even though the branch is unreachable:

```
fn main() {
    if false {
        let x = [0u8; 10000000]; // 10 MB stack array
        black_box(&x);
    }
}
```

### Known issues

False positives. The stack size that clippy sees is an estimated value and can be vastly different
from the actual stack usage after optimizations passes have run (especially true in release mode).
Modern compilers are very smart and are able to optimize away a lot of unnecessary stack allocations.
In debug mode however, it is usually more accurate.

This lint works by summing up the size of all variables that the user typed, variables that were
implicitly introduced by the compiler for temporaries, function arguments and the return value,
and comparing them against a (configurable, but high-by-default).

### Example

This function creates four 500 KB arrays on the stack. Quite big but just small enough to not trigger `large_stack_arrays`.
However, looking at the function as a whole, it’s clear that this uses a lot of stack space.

```
struct QuiteLargeType([u8; 500_000]);
fn foo() {
    // ... some function that uses a lot of stack space ...
    let _x1 = QuiteLargeType([0; 500_000]);
    let _x2 = QuiteLargeType([0; 500_000]);
    let _x3 = QuiteLargeType([0; 500_000]);
    let _x4 = QuiteLargeType([0; 500_000]);
}
```

Instead of doing this, allocate the arrays on the heap.
This currently requires going through a `Vec` first and then converting it to a `Box`:

```
struct NotSoLargeType(Box<[u8]>);

fn foo() {
    let _x1 = NotSoLargeType(vec![0; 500_000].into_boxed_slice());
//                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^  Now heap allocated.
//                                                                The size of `NotSoLargeType` is 16 bytes.
//  ...
}
```

### Configuration

* `allow-large-stack-frames-in-tests`: Whether functions inside `#[cfg(test)]` modules or test functions should be checked.

  (default: `true`)
* `stack-size-threshold`: The maximum allowed stack size for functions in bytes

  (default: `512000`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+large_stack_frames)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/large_stack_frames.rs#L15)

large\_types\_passed\_by\_value
[¶](#large_types_passed_by_value) 📋 pedantic allow
----------------------------------------------------------------------------------

### What it does

Checks for functions taking arguments by value, where
the argument type is `Copy` and large enough to be worth considering
passing by reference. Does not trigger if the function is being exported,
because that might induce API breakage, if the parameter is declared as mutable,
or if the argument is a `self`.

### Why is this bad?

Arguments passed by value might result in an unnecessary
shallow copy, taking up more space in the stack and requiring a call to
`memcpy`, which can be expensive.

### Example

```
#[derive(Clone, Copy)]
struct TooLarge([u8; 2048]);

fn foo(v: TooLarge) {}
```

Use instead:

```
fn foo(v: &TooLarge) {}
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)
* `pass-by-value-size-limit`: The minimum size (in bytes) to consider a type for passing by reference instead of by value.

  (default: `256`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+large_types_passed_by_value)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/pass_by_ref_or_value.rs#L23)

legacy\_numeric\_constants
[¶](#legacy_numeric_constants) 📋 style warn
----------------------------------------------------------------------

### What it does

Checks for usage of `<integer>::max_value()`, `std::<integer>::MAX`,
`std::<float>::EPSILON`, etc.

### Why is this bad?

All of these have been superseded by the associated constants on their respective types,
such as `i128::MAX`. These legacy items may be deprecated in a future version of rust.

### Example

```
let eps = std::f32::EPSILON;
```

Use instead:

```
let eps = f32::EPSILON;
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.79.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+legacy_numeric_constants)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/legacy_numeric_constants.rs#L14)

len\_without\_is\_empty
[¶](#len_without_is_empty) 📋 style warn
---------------------------------------------------------------

### What it does

Checks for items that implement `.len()` but not
`.is_empty()`.

### Why is this bad?

It is good custom to have both methods, because for
some data structures, asking about the length will be a costly operation,
whereas `.is_empty()` can usually answer in constant time. Also it used to
lead to false positives on the [`len_zero`](#len_zero) lint – currently that
lint will ignore such entities.

### Example

```
impl X {
    pub fn len(&self) -> usize {
        ..
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+len_without_is_empty)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/len_without_is_empty.rs#L17)

len\_zero
[¶](#len_zero) 📋 style warn
-------------------------------------

### What it does

Checks for getting the length of something via `.len()`
just to compare to zero, and suggests using `.is_empty()` where applicable.

### Why is this bad?

Some structures can answer `.is_empty()` much faster
than calculating their length. So it is good to get into the habit of using
`.is_empty()`, and having it is cheap.
Besides, it makes the intent clearer than a manual comparison in some contexts.

### Example

```
if x.len() == 0 {
    ..
}
if y.len() != 0 {
    ..
}
```

instead use

```
if x.is_empty() {
    ..
}
if !y.is_empty() {
    ..
}
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+len_zero)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/len_zero.rs#L55)

let\_and\_return
[¶](#let_and_return) 📋 style warn
--------------------------------------------------

### What it does

Checks for `let`-bindings, which are subsequently
returned.

### Why is this bad?

It is just extraneous code. Remove it to make your code
more rusty.

### Known problems

In the case of some temporaries, e.g. locks, eliding the variable binding could lead
to deadlocks. See [this issue](https://github.com/rust-lang/rust/issues/37612).
This could become relevant if the code is later changed to use the code that would have been
bound without first assigning it to a let-binding.

### Example

```
fn foo() -> String {
    let x = String::new();
    x
}
```

instead, use

```
fn foo() -> String {
    String::new()
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+let_and_return)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/returns/mod.rs#L11)

let\_underscore\_future
[¶](#let_underscore_future) 📋 suspicious warn
---------------------------------------------------------------------

### What it does

Checks for `let _ = <expr>` where the resulting type of expr implements `Future`

### Why is this bad?

Futures must be polled for work to be done. The original intention was most likely to await the future
and ignore the resulting value.

### Example

```
async fn foo() -> Result<(), ()> {
    Ok(())
}
let _ = foo();
```

Use instead:

```
async fn foo() -> Result<(), ()> {
    Ok(())
}
let _ = foo().await;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.67.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+let_underscore_future)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/let_underscore.rs#L9)

let\_underscore\_lock
[¶](#let_underscore_lock) 📋 correctness deny
------------------------------------------------------------------

### What it does

Checks for `let _ = sync_lock`. This supports `mutex` and `rwlock` in
`parking_lot`. For `std` locks see the `rustc` lint
[`let_underscore_lock`](https://doc.rust-lang.org/nightly/rustc/lints/listing/deny-by-default.html#let-underscore-lock)

### Why is this bad?

This statement immediately drops the lock instead of
extending its lifetime to the end of the scope, which is often not intended.
To extend lock lifetime to the end of the scope, use an underscore-prefixed
name instead (i.e. \_lock). If you want to explicitly drop the lock,
`std::mem::drop` conveys your intention better and is less error-prone.

### Example

```
let _ = mutex.lock();
```

Use instead:

```
let _lock = mutex.lock();
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.43.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+let_underscore_lock)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/let_underscore.rs#L40)

let\_underscore\_must\_use
[¶](#let_underscore_must_use) 📋 restriction allow
----------------------------------------------------------------------------

### What it does

Checks for `let _ = <expr>` where expr is `#[must_use]`

### Why restrict this?

To ensure that all `#[must_use]` types are used rather than ignored.

### Example

```
fn f() -> Result<u32, u32> {
    Ok(0)
}

let _ = f();
// is_ok() is marked #[must_use]
let _ = f().is_ok();
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.42.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+let_underscore_must_use)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/let_underscore.rs#L68)

let\_underscore\_untyped
[¶](#let_underscore_untyped) 📋 restriction allow
-------------------------------------------------------------------------

### What it does

Checks for `let _ = <expr>` without a type annotation, and suggests to either provide one,
or remove the `let` keyword altogether.

### Why restrict this?

The `let _ = <expr>` expression ignores the value of `<expr>`, but will continue to do so even
if the type were to change, thus potentially introducing subtle bugs. By supplying a type
annotation, one will be forced to re-visit the decision to ignore the value in such cases.

### Known problems

The `_ = <expr>` is not properly supported by some tools (e.g. IntelliJ) and may seem odd
to many developers. This lint also partially overlaps with the other `let_underscore_*`
lints.

### Example

```
fn foo() -> Result<u32, ()> {
    Ok(123)
}
let _ = foo();
```

Use instead:

```
fn foo() -> Result<u32, ()> {
    Ok(123)
}
// Either provide a type annotation:
let _: Result<u32, ()> = foo();
// …or drop the let keyword:
_ = foo();
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.69.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+let_underscore_untyped)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/let_underscore.rs#L91)

let\_unit\_value
[¶](#let_unit_value) 📋 style warn
--------------------------------------------------

### What it does

Checks for binding a unit value.

### Why is this bad?

A unit value cannot usefully be used anywhere. So
binding one is kind of pointless.

### Example

```
let x = {
    1;
};
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+let_unit_value)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unit_types/mod.rs#L10)

let\_with\_type\_underscore
[¶](#let_with_type_underscore) 📋 complexity warn
----------------------------------------------------------------------------

### What it does

Detects when a variable is declared with an explicit type of `_`.

### Why is this bad?

It adds noise, `: _` provides zero clarity or utility.

### Example

```
let my_number: _ = 1;
```

Use instead:

```
let my_number = 1;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.70.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+let_with_type_underscore)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/let_with_type_underscore.rs#L8)

lines\_filter\_map\_ok
[¶](#lines_filter_map_ok) 📋 suspicious warn
------------------------------------------------------------------

### What it does

Checks for usage of `lines.filter_map(Result::ok)` or `lines.flat_map(Result::ok)`
when `lines` has type `std::io::Lines`.

### Why is this bad?

`Lines` instances might produce a never-ending stream of `Err`, in which case
`filter_map(Result::ok)` will enter an infinite loop while waiting for an
`Ok` variant. Calling `next()` once is sufficient to enter the infinite loop,
even in the absence of explicit loops in the user code.

This situation can arise when working with user-provided paths. On some platforms,
`std::fs::File::open(path)` might return `Ok(fs)` even when `path` is a directory,
but any later attempt to read from `fs` will return an error.

### Known problems

This lint suggests replacing `filter_map()` or `flat_map()` applied to a `Lines`
instance in all cases. There are two cases where the suggestion might not be
appropriate or necessary:

* If the `Lines` instance can never produce any error, or if an error is produced
  only once just before terminating the iterator, using `map_while()` is not
  necessary but will not do any harm.
* If the `Lines` instance can produce intermittent errors then recover and produce
  successful results, using `map_while()` would stop at the first error.

### Example

```
let mut lines = BufReader::new(File::open("some-path")?).lines().filter_map(Result::ok);
// If "some-path" points to a directory, the next statement never terminates:
let first_line: Option<String> = lines.next();
```

Use instead:

```
let mut lines = BufReader::new(File::open("some-path")?).lines().map_while(Result::ok);
let first_line: Option<String> = lines.next();
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.70.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+lines_filter_map_ok)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1719)

linkedlist
[¶](#linkedlist) 📋 pedantic allow
--------------------------------------------

### What it does

Checks for usage of any `LinkedList`, suggesting to use a
`Vec` or a `VecDeque` (formerly called `RingBuf`).

### Why is this bad?

Gankra says:

> The TL;DR of `LinkedList` is that it’s built on a massive amount of
> pointers and indirection.
> It wastes memory, it has terrible cache locality, and is all-around slow.
> `RingBuf`, while
> “only” amortized for push/pop, should be faster in the general case for
> almost every possible
> workload, and isn’t even amortized at all if you can predict the capacity
> you need.
>
> `LinkedList`s are only really good if you’re doing a lot of merging or
> splitting of lists.
> This is because they can just mangle some pointers instead of actually
> copying the data. Even
> if you’re doing a lot of insertion in the middle of the list, `RingBuf`
> can still be better
> because of how expensive it is to seek to the middle of a `LinkedList`.

### Known problems

False positives – the instances where using a
`LinkedList` makes sense are few and far between, but they can still happen.

### Example

```
let x: LinkedList<usize> = LinkedList::new();
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+linkedlist)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/types/mod.rs#L80)

lint\_groups\_priority
[¶](#lint_groups_priority) 📋 correctness deny
--------------------------------------------------------------------

### What it does

Checks for lint groups with the same priority as lints in the `Cargo.toml`
[`[lints]` table](https://doc.rust-lang.org/cargo/reference/manifest.html#the-lints-section).

This lint will be removed once [cargo#12918](https://github.com/rust-lang/cargo/issues/12918)
is resolved.

### Why is this bad?

The order of lints in the `[lints]` is ignored, to have a lint override a group the
`priority` field needs to be used, otherwise the sort order is undefined.

### Known problems

Does not check lints inherited using `lints.workspace = true`

### Example

```
[lints.clippy]
pedantic = "warn"
similar_names = "allow"
```

Use instead:

```
[lints.clippy]
pedantic = { level = "warn", priority = -1 }
similar_names = "allow"
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.78.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+lint_groups_priority)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/cargo/mod.rs#L56)

literal\_string\_with\_formatting\_args
[¶](#literal_string_with_formatting_args) 📋 nursery allow
-------------------------------------------------------------------------------------------------

### What it does

Checks if string literals have formatting arguments outside of macros
using them (like `format!`).

### Why is this bad?

It will likely not generate the expected content.

### Example

```
let x: Option<usize> = None;
let y = "hello";
x.expect("{y:?}");
```

Use instead:

```
let x: Option<usize> = None;
let y = "hello";
x.expect(&format!("{y:?}"));
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.85.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+literal_string_with_formatting_args)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/literal_string_with_formatting_args.rs#L12)

little\_endian\_bytes
[¶](#little_endian_bytes) 📋 restriction allow
-------------------------------------------------------------------

### What it does

Checks for the usage of the `to_le_bytes` method and/or the function `from_le_bytes`.

### Why restrict this?

To ensure use of big-endian or the target’s endianness rather than little-endian.

### Example

```
let _x = 2i32.to_le_bytes();
let _y = 2i64.to_le_bytes();
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+little_endian_bytes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/endian_bytes.rs#L47)

lossy\_float\_literal
[¶](#lossy_float_literal) 📋 restriction allow
-------------------------------------------------------------------

### What it does

Checks for whole number float literals that
cannot be represented as the underlying type without loss.

### Why restrict this?

If the value was intended to be exact, it will not be.
This may be especially surprising when the lost precision is to the left of the decimal point.

### Example

```
let _: f32 = 16_777_217.0; // 16_777_216.0
```

Use instead:

```
let _: f32 = 16_777_216.0;
let _: f64 = 16_777_217.0;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.43.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+lossy_float_literal)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/float_literal.rs#L38)

macro\_metavars\_in\_unsafe
[¶](#macro_metavars_in_unsafe) 📋 suspicious warn
----------------------------------------------------------------------------

### What it does

Looks for macros that expand metavariables in an unsafe block.

### Why is this bad?

This hides an unsafe block and allows the user of the macro to write unsafe code without an explicit
unsafe block at callsite, making it possible to perform unsafe operations in seemingly safe code.

The macro should be restructured so that these metavariables are referenced outside of unsafe blocks
and that the usual unsafety checks apply to the macro argument.

This is usually done by binding it to a variable outside of the unsafe block
and then using that variable inside of the block as shown in the example, or by referencing it a second time
in a safe context, e.g. `if false { $expr }`.

### Known limitations

Due to how macros are represented in the compiler at the time Clippy runs its lints,
it’s not possible to look for metavariables in macro definitions directly.

Instead, this lint looks at expansions of macros.
This leads to false negatives for macros that are never actually invoked.

By default, this lint is rather conservative and will only emit warnings on publicly-exported
macros from the same crate, because oftentimes private internal macros are one-off macros where
this lint would just be noise (e.g. macros that generate `impl` blocks).
The default behavior should help with preventing a high number of such false positives,
however it can be configured to also emit warnings in private macros if desired.

### Example

```
/// Gets the first element of a slice
macro_rules! first {
    ($slice:expr) => {
        unsafe {
            let slice = $slice; // ⚠️ expansion inside of `unsafe {}`

            assert!(!slice.is_empty());
            // SAFETY: slice is checked to have at least one element
            slice.first().unwrap_unchecked()
        }
    }
}

assert_eq!(*first!(&[1i32]), 1);

// This will compile as a consequence (note the lack of `unsafe {}`)
assert_eq!(*first!(std::hint::unreachable_unchecked() as &[i32]), 1);
```

Use instead:

```
macro_rules! first {
    ($slice:expr) => {{
        let slice = $slice; // ✅ outside of `unsafe {}`
        unsafe {
            assert!(!slice.is_empty());
            // SAFETY: slice is checked to have at least one element
            slice.first().unwrap_unchecked()
        }
    }}
}

assert_eq!(*first!(&[1]), 1);

// This won't compile:
assert_eq!(*first!(std::hint::unreachable_unchecked() as &[i32]), 1);
```

### Configuration

* `warn-unsafe-macro-metavars-in-private-macros`: Whether to also emit warnings for unsafe blocks with metavariable expansions in **private** macros.

  (default: `false`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.80.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+macro_metavars_in_unsafe)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/macro_metavars_in_unsafe.rs#L14)

macro\_use\_imports
[¶](#macro_use_imports) 📋 pedantic allow
------------------------------------------------------------

### What it does

Checks for `#[macro_use] use...`.

### Why is this bad?

Since the Rust 2018 edition you can import
macro’s directly, this is considered idiomatic.

### Example

```
#[macro_use]
extern crate some_crate;

fn main() {
    some_macro!();
}
```

Use instead:

```
use some_crate::some_macro;

fn main() {
    some_macro!();
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.44.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+macro_use_imports)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/macro_use.rs#L13)

main\_recursion
[¶](#main_recursion) 📋 style warn
-------------------------------------------------

### What it does

Checks for recursion using the entrypoint.

### Why is this bad?

Apart from special setups (which we could detect following attributes like #![no\_std]),
recursing into main() seems like an unintuitive anti-pattern we should be able to detect.

### Example

```
fn main() {
    main();
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.38.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+main_recursion)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/main_recursion.rs#L7)

manual\_abs\_diff
[¶](#manual_abs_diff) 📋 complexity warn
---------------------------------------------------------

### What it does

Detects patterns like `if a > b { a - b } else { b - a }` and suggests using `a.abs_diff(b)`.

### Why is this bad?

Using `abs_diff` is shorter, more readable, and avoids control flow.

### Examples

```
if a > b {
    a - b
} else {
    b - a
}
```

Use instead:

```
a.abs_diff(b)
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.88.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_abs_diff)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_abs_diff.rs#L14)

manual\_assert
[¶](#manual_assert) 📋 pedantic allow
---------------------------------------------------

### What it does

Detects `if`-then-`panic!` that can be replaced with `assert!`.

### Why is this bad?

`assert!` is simpler than `if`-then-`panic!`.

### Example

```
let sad_people: Vec<&str> = vec![];
if !sad_people.is_empty() {
    panic!("there are sad people: {:?}", sad_people);
}
```

Use instead:

```
let sad_people: Vec<&str> = vec![];
assert!(sad_people.is_empty(), "there are sad people: {:?}", sad_people);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.57.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_assert)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_assert.rs#L9)

manual\_assert\_eq
[¶](#manual_assert_eq) 📋 pedantic allow
----------------------------------------------------------

### What it does

Checks for `assert!` and `debug_assert!` that consist of only an (in)equality check

### Why is this bad?

`assert_{eq,ne}!` and `debug_assert_{eq,ne}!` achieves the same goal, and provides some
additional debug information

### Known problems

This lint cannot determine how large the `Debug` output of the compared values will be.
To avoid producing excessively large assertion output, it ignores comparisons involving
byte-slice-like types. These include byte slices and types that dereference to a byte slice
or implement `AsRef<[u8]>` without also implementing `AsRef<str>`.

### Example

```
assert!(2 * 2 == 4);
assert!(2 * 2 != 5);
debug_assert!(2 * 2 == 4);
debug_assert!(2 * 2 != 5);
```

Use instead:

```
assert_eq!(2 * 2, 4);
assert_ne!(2 * 2, 5);
debug_assert_eq!(2 * 2, 4);
debug_assert_ne!(2 * 2, 5);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.97.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_assert_eq)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_assert_eq.rs#L12)

manual\_async\_fn
[¶](#manual_async_fn) 📋 style warn
----------------------------------------------------

### What it does

It checks for manual implementations of `async` functions.

### Why is this bad?

It’s more idiomatic to use the dedicated syntax.

### Example

```
use std::future::Future;

fn foo() -> impl Future<Output = i32> { async { 42 } }
```

Use instead:

```
async fn foo() -> i32 { 42 }
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.45.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_async_fn)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_async_fn.rs#L15)

manual\_bit\_width
[¶](#manual_bit_width) 📋 pedantic allow
----------------------------------------------------------

### What it does

Checks for usage of `T::BITS - x.leading_zeros()` when `x.bit_width()` is available.

### Why is this bad?

Manual reimplementations of `bit_width` increase code complexity for little benefit.

### Example

```
let x: u32 = 5;
let bit_width = u32::BITS - x.leading_zeros();
```

Use instead:

```
let x: u32 = 5;
let bit_width = x.bit_width();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.98.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_bit_width)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/bit_width.rs#L11)

manual\_bits
[¶](#manual_bits) 📋 style warn
-------------------------------------------

### What it does

Checks for usage of `size_of::<T>() * 8` when
`T::BITS` is available.

### Why is this bad?

Can be written as the shorter `T::BITS`.

### Example

```
size_of::<usize>() * 8;
```

Use instead:

```
usize::BITS as usize;
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.60.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_bits)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_bits.rs#L14)

manual\_c\_str\_literals
[¶](#manual_c_str_literals) 📋 complexity warn
----------------------------------------------------------------------

### What it does

Checks for the manual creation of C strings (a string with a `NUL` byte at the end), either
through one of the `CStr` constructor functions, or more plainly by calling `.as_ptr()`
on a (byte) string literal with a hardcoded `\0` byte at the end.

### Why is this bad?

This can be written more concisely using `c"str"` literals and is also less error-prone,
because the compiler checks for interior `NUL` bytes and the terminating `NUL` byte is inserted automatically.

### Example

```
fn needs_cstr(_: &CStr) {}

needs_cstr(CStr::from_bytes_with_nul(b"Hello\0").unwrap());
unsafe { libc::puts("World\0".as_ptr().cast()) }
```

Use instead:

```
fn needs_cstr(_: &CStr) {}

needs_cstr(c"Hello");
unsafe { libc::puts(c"World".as_ptr()) }
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.78.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_c_str_literals)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1768)

manual\_checked\_ops
[¶](#manual_checked_ops) 📋 complexity warn
---------------------------------------------------------------

### What it does

Detects manual zero checks before dividing integers, such as `if x != 0 { y / x }`.

### Why is this bad?

`checked_div` already handles the zero case and makes the intent clearer while avoiding a
panic from a manual division.

### Example

```
if b != 0 {
    let result = a / b;
    println!("{result}");
}
```

Use instead:

```
if let Some(result) = a.checked_div(b) {
    println!("{result}");
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.95.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_checked_ops)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_checked_ops.rs#L10)

manual\_clamp
[¶](#manual_clamp) 📋 complexity warn
--------------------------------------------------

### What it does

Identifies good opportunities for a clamp function from std or core, and suggests using it.

### Why is this bad?

clamp is much shorter, easier to read, and doesn’t use any control flow.

### Limitations

This lint will only trigger if max and min are known at compile time, and max is
greater than min.

### Known issue(s)

If the clamped variable is NaN this suggestion will cause the code to propagate NaN
rather than returning either `max` or `min`.

`clamp` functions will panic if `max < min`, `max.is_nan()`, or `min.is_nan()`.
Some may consider panicking in these situations to be desirable, but it also may
introduce panicking where there wasn’t any before.

See also [the discussion in the
PR](https://github.com/rust-lang/rust-clippy/pull/9484#issuecomment-1278922613).

### Examples

```
if input > max {
    max
} else if input < min {
    min
} else {
    input
}
```

```
input.max(min).min(max)
```

```
match input {
    x if x > max => max,
    x if x < min => min,
    x => x,
}
```

```
let mut x = input;
if x < min { x = min; }
if x > max { x = max; }
```

Use instead:

```
input.clamp(min, max)
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.66.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_clamp)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_clamp.rs#L21)

manual\_clear
[¶](#manual_clear) 📋 perf warn
--------------------------------------------

### What it does

Checks for `.truncate(0)` calls on standard library types where it can be replaced with `.clear()`.

Currently this includes `Vec`, `VecDeque`, `String`, and `OsString`.

### Why is this bad?

`clear()` expresses the intent better and is likely to be more efficient than `truncate(0)`.

### Example

```
let mut v = vec![1, 2, 3];
v.truncate(0);
```

Use instead:

```
let mut v = vec![1, 2, 3];
v.clear();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.97.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_clear)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1802)

manual\_contains
[¶](#manual_contains) 📋 perf warn
--------------------------------------------------

### What it does

Checks for usage of `iter().any()` on slices when it can be replaced with `contains()` and suggests doing so.

### Why is this bad?

`contains()` is more concise and idiomatic, while also being faster in some cases.

### Example

```
fn foo(values: &[u8]) -> bool {
    values.iter().any(|&v| v == 10)
}
```

Use instead:

```
fn foo(values: &[u8]) -> bool {
    values.contains(&10)
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.87.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_contains)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1827)

manual\_dangling\_ptr
[¶](#manual_dangling_ptr) 📋 style warn
------------------------------------------------------------

### What it does

Checks for casts of small constant literals or `mem::align_of` results to raw pointers.

### Why is this bad?

This creates a dangling pointer and is better expressed as
{`std`, `core`}`::ptr::`{`dangling`, `dangling_mut`}.

### Example

```
let ptr = 4 as *const u32;
let aligned = std::mem::align_of::<u32>() as *const u32;
let mut_ptr: *mut i64 = 8 as *mut _;
```

Use instead:

```
let ptr = std::ptr::dangling::<u32>();
let aligned = std::ptr::dangling::<u32>();
let mut_ptr: *mut i64 = std::ptr::dangling_mut();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.88.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_dangling_ptr)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L647)

manual\_div\_ceil
[¶](#manual_div_ceil) 📋 complexity warn
---------------------------------------------------------

### What it does

Checks for an expression like `(x + (y - 1)) / y` which is a common manual reimplementation
of `x.div_ceil(y)`.

### Why is this bad?

It’s simpler, clearer and more readable.

### Example

```
let x: i32 = 7;
let y: i32 = 4;
let div = (x + (y - 1)) / y;
```

Use instead:

```
#![feature(int_roundings)]
let x: i32 = 7;
let y: i32 = 4;
let div = x.div_ceil(y);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.83.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_div_ceil)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L669)

manual\_filter
[¶](#manual_filter) 📋 complexity warn
----------------------------------------------------

### What it does

Checks for usage of `match` which could be implemented using `filter`

### Why is this bad?

Using the `filter` method is clearer and more concise.

### Example

```
match Some(0) {
    Some(x) => if x % 2 == 0 {
                    Some(x)
               } else {
                    None
                },
    None => None,
};
```

Use instead:

```
Some(0).filter(|&x| x % 2 == 0);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.66.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_filter)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L112)

manual\_filter\_map
[¶](#manual_filter_map) 📋 complexity warn
-------------------------------------------------------------

### What it does

Checks for usage of `_.filter(_).map(_)` that can be written more simply
as `filter_map(_)`.

### Why is this bad?

Redundant code in the `filter` and `map` operations is poor style and
less performant.

### Example

```
(0_i32..10)
    .filter(|n| n.checked_add(1).is_some())
    .map(|n| n.checked_add(1).unwrap());
```

Use instead:

```
(0_i32..10).filter_map(|n| n.checked_add(1));
```

### Past names

* filter\_map

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.51.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_filter_map)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1852)

manual\_find
[¶](#manual_find) 📋 complexity warn
------------------------------------------------

### What it does

Checks for manual implementations of Iterator::find

### Why is this bad?

It doesn’t affect performance, but using `find` is shorter and easier to read.

### Example

```
fn example(arr: Vec<i32>) -> Option<i32> {
    for el in arr {
        if el == 1 {
            return Some(el);
        }
    }
    None
}
```

Use instead:

```
fn example(arr: Vec<i32>) -> Option<i32> {
    arr.into_iter().find(|&el| el == 1)
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.64.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_find)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L334)

manual\_find\_map
[¶](#manual_find_map) 📋 complexity warn
---------------------------------------------------------

### What it does

Checks for usage of `_.find(_).map(_)` that can be written more simply
as `find_map(_)`.

### Why is this bad?

Redundant code in the `find` and `map` operations is poor style and
less performant.

### Example

```
(0_i32..10)
    .find(|n| n.checked_add(1).is_some())
    .map(|n| n.checked_add(1).unwrap());
```

Use instead:

```
(0_i32..10).find_map(|n| n.checked_add(1));
```

### Past names

* find\_map

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.51.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_find_map)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1878)

manual\_flatten
[¶](#manual_flatten) 📋 complexity warn
------------------------------------------------------

### What it does

Checks for unnecessary `if let` usage in a for loop
where only the `Some` or `Ok` variant of the iterator element is used.

### Why is this bad?

It is verbose and can be simplified
by first calling the `flatten` method on the `Iterator`.

### Example

```
let x = vec![Some(1), Some(2), Some(3)];
for n in x {
    if let Some(n) = n {
        println!("{}", n);
    }
}
```

Use instead:

```
let x = vec![Some(1), Some(2), Some(3)];
for n in x.into_iter().flatten() {
    println!("{}", n);
}
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.52.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_flatten)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L365)

manual\_hash\_one
[¶](#manual_hash_one) 📋 complexity warn
---------------------------------------------------------

### What it does

Checks for cases where [`BuildHasher::hash_one`](https://doc.rust-lang.org/std/hash/trait.BuildHasher.html#method.hash_one) can be used.

### Why is this bad?

It is more concise to use the `hash_one` method.

### Example

```
use std::hash::{BuildHasher, Hash, Hasher};
use std::collections::hash_map::RandomState;

let s = RandomState::new();
let value = vec![1, 2, 3];

let mut hasher = s.build_hasher();
value.hash(&mut hasher);
let hash = hasher.finish();
```

Use instead:

```
use std::hash::BuildHasher;
use std::collections::hash_map::RandomState;

let s = RandomState::new();
let value = vec![1, 2, 3];

let hash = s.hash_one(&value);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.75.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_hash_one)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_hash_one.rs#L12)

manual\_ignore\_case\_cmp
[¶](#manual_ignore_case_cmp) 📋 perf warn
------------------------------------------------------------------

### What it does

Checks for manual case-insensitive ASCII comparison.

### Why is this bad?

The `eq_ignore_ascii_case` method is faster because it does not allocate
memory for the new strings, and it is more readable.

### Example

```
fn compare(a: &str, b: &str) -> bool {
    a.to_ascii_lowercase() == b.to_ascii_lowercase() || a.to_ascii_lowercase() == "abc"
}
```

Use instead:

```
fn compare(a: &str, b: &str) -> bool {
    a.eq_ignore_ascii_case(b) || a.eq_ignore_ascii_case("abc")
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.84.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_ignore_case_cmp)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_ignore_case_cmp.rs#L16)

manual\_ilog2
[¶](#manual_ilog2) 📋 pedantic allow
-------------------------------------------------

### What it does

Checks for expressions like `N - x.leading_zeros()` (where `N` is one less than bit width
of `x`) or `x.ilog(2)`, which are manual reimplementations of `x.ilog2()`

### Why is this bad?

Manual reimplementations of `ilog2` increase code complexity for little benefit.

### Example

```
let x: u32 = 5;
let log = 31 - x.leading_zeros();
let log = x.ilog(2);
```

Use instead:

```
let x: u32 = 5;
let log = x.ilog2();
let log = x.ilog2();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.94.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_ilog2)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_ilog2.rs#L13)

manual\_inspect
[¶](#manual_inspect) 📋 complexity warn
------------------------------------------------------

### What it does

Checks for uses of `map` which return the original item.

### Why is this bad?

`inspect` is both clearer in intent and shorter.

### Example

```
let x = Some(0).map(|x| { println!("{x}"); x });
```

Use instead:

```
let x = Some(0).inspect(|x| println!("{x}"));
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.81.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_inspect)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1904)

manual\_instant\_elapsed
[¶](#manual_instant_elapsed) 📋 pedantic allow
----------------------------------------------------------------------

### What it does

Lints subtraction between `Instant::now()` and another `Instant`.

### Why is this bad?

It is easy to accidentally write `prev_instant - Instant::now()`, which will always be 0ns
as `Instant` subtraction saturates.

`prev_instant.elapsed()` also more clearly signals intention.

### Example

```
use std::time::Instant;
let prev_instant = Instant::now();
let duration = Instant::now() - prev_instant;
```

Use instead:

```
use std::time::Instant;
let prev_instant = Instant::now();
let duration = prev_instant.elapsed();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.65.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_instant_elapsed)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/time_subtraction.rs#L16)

manual\_is\_ascii\_check
[¶](#manual_is_ascii_check) 📋 style warn
-----------------------------------------------------------------

### What it does

Suggests to use dedicated built-in methods,
`is_ascii_(lowercase|uppercase|digit|hexdigit)` for checking on corresponding
ascii range

### Why is this bad?

Using the built-in functions is more readable and makes it
clear that it’s not a specific subset of characters, but all
ASCII (lowercase|uppercase|digit|hexdigit) characters.

### Example

```
fn main() {
    assert!(matches!('x', 'a'..='z'));
    assert!(matches!(b'X', b'A'..=b'Z'));
    assert!(matches!('2', '0'..='9'));
    assert!(matches!('x', 'A'..='Z' | 'a'..='z'));
    assert!(matches!('C', '0'..='9' | 'a'..='f' | 'A'..='F'));

    ('0'..='9').contains(&'0');
    ('a'..='z').contains(&'a');
    ('A'..='Z').contains(&'A');
}
```

Use instead:

```
fn main() {
    assert!('x'.is_ascii_lowercase());
    assert!(b'X'.is_ascii_uppercase());
    assert!('2'.is_ascii_digit());
    assert!('x'.is_ascii_alphabetic());
    assert!('C'.is_ascii_hexdigit());

    '0'.is_ascii_digit();
    'a'.is_ascii_lowercase();
    'A'.is_ascii_uppercase();
}
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.67.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_is_ascii_check)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_is_ascii_check.rs#L16)

manual\_is\_finite
[¶](#manual_is_finite) 📋 style warn
------------------------------------------------------

### What it does

Checks for manual `is_finite` reimplementations
(i.e., `x != <float>::INFINITY && x != <float>::NEG_INFINITY`).

### Why is this bad?

The method `is_finite` is shorter and more readable.

### Example

```
if x != f32::INFINITY && x != f32::NEG_INFINITY {}
if x.abs() < f32::INFINITY {}
```

Use instead:

```
if x.is_finite() {}
if x.is_finite() {}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_is_finite)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_float_methods.rs#L15)

manual\_is\_infinite
[¶](#manual_is_infinite) 📋 style warn
----------------------------------------------------------

### What it does

Checks for manual `is_infinite` reimplementations
(i.e., `x == <float>::INFINITY || x == <float>::NEG_INFINITY`).

### Why is this bad?

The method `is_infinite` is shorter and more readable.

### Example

```
if x == f32::INFINITY || x == f32::NEG_INFINITY {}
```

Use instead:

```
if x.is_infinite() {}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_is_infinite)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_float_methods.rs#L41)

manual\_is\_multiple\_of
[¶](#manual_is_multiple_of) 📋 complexity warn
----------------------------------------------------------------------

### What it does

Checks for manual implementation of `.is_multiple_of()` on
unsigned integer types.

### Why is this bad?

`a.is_multiple_of(b)` is a clearer way to check for divisibility
of `a` by `b`. This expression can never panic.

### Example

```
if a % b == 0 {
    println!("{a} is divisible by {b}");
}
```

Use instead:

```
if a.is_multiple_of(b) {
    println!("{a} is divisible by {b}");
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.90.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_is_multiple_of)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L696)

manual\_is\_power\_of\_two
[¶](#manual_is_power_of_two) 📋 pedantic allow
------------------------------------------------------------------------

### What it does

Checks for expressions like `x.count_ones() == 1` or `x & (x - 1) == 0`, with x and unsigned integer, which may be manual
reimplementations of `x.is_power_of_two()`.

### Why is this bad?

Manual reimplementations of `is_power_of_two` increase code complexity for little benefit.

### Example

```
let a: u32 = 4;
let result = a.count_ones() == 1;
```

Use instead:

```
let a: u32 = 4;
let result = a.is_power_of_two();
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.83.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_is_power_of_two)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_is_power_of_two.rs#L13)

manual\_is\_variant\_and
[¶](#manual_is_variant_and) 📋 pedantic allow
---------------------------------------------------------------------

### What it does

Checks for usage of `option.map(f).unwrap_or_default()` and `result.map(f).unwrap_or_default()` where `f` is a function or closure that returns the `bool` type.

Also checks for equality comparisons like `option.map(f) == Some(true)` and `result.map(f) == Ok(true)`,
as well as `result.ok().is_some_and(f)`.

### Why is this bad?

Readability. These can be written more concisely as `option.is_some_and(f)` and `result.is_ok_and(f)`.

### Example

```
option.map(|a| a > 10).unwrap_or_default();
result.map(|a| a > 10).unwrap_or_default();

option.map(|a| a > 10) == Some(true);
result.map(|a| a > 10) == Ok(true);
option.map(|a| a > 10) != Some(true);
result.map(|a| a > 10) != Ok(true);

result.ok().is_some_and(|a| a > 10);
```

Use instead:

```
option.is_some_and(|a| a > 10);
result.is_ok_and(|a| a > 10);

option.is_some_and(|a| a > 10);
result.is_ok_and(|a| a > 10);
option.is_none_or(|a| a > 10);
!result.is_ok_and(|a| a > 10);

result.is_ok_and(|a| a > 10);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.77.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_is_variant_and)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1925)

manual\_isolate\_lowest\_one
[¶](#manual_isolate_lowest_one) 📋 complexity warn
------------------------------------------------------------------------------

### What it does

Checks for manual implementations of isolating the lowest set bit.

### Why is this bad?

The manual bit-twiddling forms are harder to read than the standard library method.
Using `-x` can also overflow for signed minimum values.

### Example

```
let x: u32 = 5;
let lsb = x & x.wrapping_neg();
```

Use instead:

```
let x: u32 = 5;
let lsb = x.isolate_lowest_one();
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.98.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_isolate_lowest_one)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L725)

manual\_let\_else
[¶](#manual_let_else) 📋 pedantic allow
--------------------------------------------------------

### What it does

Warn of cases where `let...else` could be used

### Why is this bad?

`let...else` provides a standard construct for this pattern
that people can easily recognize. It’s also more compact.

### Example

```
let v = if let Some(v) = w { v } else { return };
```

Could be written:

```
let Some(v) = w else { return };
```

### Configuration

* `matches-for-let-else`: Whether the matches should be considered by the lint, and whether there should
  be filtering for common types.

  (default: `"WellKnownTypes"`)
* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.67.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_let_else)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_let_else.rs#L20)

manual\_main\_separator\_str
[¶](#manual_main_separator_str) 📋 complexity warn
------------------------------------------------------------------------------

### What it does

Checks for references on `std::path::MAIN_SEPARATOR.to_string()` used
to build a `&str`.

### Why is this bad?

There exists a `std::path::MAIN_SEPARATOR_STR` which does not require
an extra memory allocation.

### Example

```
let s: &str = &std::path::MAIN_SEPARATOR.to_string();
```

Use instead:

```
let s: &str = std::path::MAIN_SEPARATOR_STR;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.70.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_main_separator_str)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_main_separator_str.rs#L12)

manual\_map
[¶](#manual_map) 📋 style warn
-----------------------------------------

### What it does

Checks for usage of `match` which could be implemented using `map`

### Why is this bad?

Using the `map` method is clearer and more concise.

### Example

```
match Some(0) {
    Some(x) => Some(x + 1),
    None => None,
};
```

Use instead:

```
Some(0).map(|x| x + 1);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.52.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_map)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L140)

manual\_memcpy
[¶](#manual_memcpy) 📋 perf warn
----------------------------------------------

### What it does

Checks for for-loops that manually copy items between
slices that could be optimized by having a memcpy.

### Why is this bad?

It is not as fast as a memcpy.

### Example

```
for i in 0..src.len() {
    dst[i + 64] = src[i];
}
```

Use instead:

```
dst[64..(src.len() + 64)].clone_from_slice(&src[..]);
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_memcpy)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L397)

manual\_midpoint
[¶](#manual_midpoint) 📋 pedantic allow
-------------------------------------------------------

### What it does

Checks for manual implementation of `midpoint`.

### Why is this bad?

Using `(x + y) / 2` or `(x + y) >> 1` on integer types might cause an overflow on the
intermediate addition result. The latter will only warn for unsigned integer types.
Similar for floating-point `(x + y) / 2.0` and `(x + y) * 0.5`.

### Example

```
let c = (a + 10) / 2;
let d = (a + 10) >> 1;
let b: f32 = 0.0;
let e = (b + 10.0) / 2.0;
let f = (b + 10.0) * 0.5;
```

Use instead:

```
let c = u32::midpoint(a, 10);
let d = u32::midpoint(a, 10);
let b: f32 = 0.0;
let e = f32::midpoint(b, 10.0);
let f = f32::midpoint(b, 10.0);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.87.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_midpoint)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L749)

manual\_next\_back
[¶](#manual_next_back) 📋 style warn
------------------------------------------------------

### What it does

Checks for `.rev().next()` on a `DoubleEndedIterator`

### Why is this bad?

`.next_back()` is cleaner.

### Example

```
foo.iter().rev().next();
```

Use instead:

```
foo.iter().next_back();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.71.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_next_back)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1969)

manual\_non\_exhaustive
[¶](#manual_non_exhaustive) 📋 style warn
----------------------------------------------------------------

### What it does

Checks for manual implementations of the non-exhaustive pattern.

### Why is this bad?

Using the #[non\_exhaustive] attribute expresses better the intent
and allows possible optimizations when applied to enums.

### Example

```
struct S {
    pub a: i32,
    pub b: i32,
    _c: (),
}

enum E {
    A,
    B,
    #[doc(hidden)]
    _C,
}

struct T(pub i32, pub i32, ());
```

Use instead:

```
#[non_exhaustive]
struct S {
    pub a: i32,
    pub b: i32,
}

#[non_exhaustive]
enum E {
    A,
    B,
}

#[non_exhaustive]
struct T(pub i32, pub i32);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.45.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_non_exhaustive)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_non_exhaustive.rs#L16)

manual\_noop\_waker
[¶](#manual_noop_waker) 📋 complexity warn
-------------------------------------------------------------

### What it does

Checks for manual implementations of `std::task::Wake` that are empty.

### Why is this bad?

`Waker::noop()` provides a more performant and cleaner way to create a
waker that does nothing, avoiding unnecessary `Arc` allocations and
reference count increments.

### Example

```
struct MyWaker;
impl Wake for MyWaker {
    fn wake(self: Arc<Self>) {}
    fn wake_by_ref(self: &Arc<Self>) {}
}
```

Use instead:

```
use std::task::Waker;
let waker = Waker::noop();
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.96.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_noop_waker)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_noop_waker.rs#L8)

manual\_ok\_err
[¶](#manual_ok_err) 📋 complexity warn
-----------------------------------------------------

### What it does

Checks for manual implementation of `.ok()` or `.err()`
on `Result` values.

### Why is this bad?

Using `.ok()` or `.err()` rather than a `match` or
`if let` is less complex and more readable.

### Example

```
let a = match func() {
    Ok(v) => Some(v),
    Err(_) => None,
};
let b = if let Err(v) = func() {
    Some(v)
} else {
    None
};
```

Use instead:

```
let a = func().ok();
let b = func().err();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.86.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_ok_err)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L164)

manual\_ok\_or
[¶](#manual_ok_or) 📋 style warn
----------------------------------------------

### What it does

Finds patterns that reimplement `Option::ok_or`.

### Why is this bad?

Concise code helps focusing on behavior instead of boilerplate.

### Examples

```
let foo: Option<i32> = None;
foo.map_or(Err("error"), |v| Ok(v));
```

Use instead:

```
let foo: Option<i32> = None;
foo.ok_or("error");
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_ok_or)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L1992)

manual\_option\_as\_slice
[¶](#manual_option_as_slice) 📋 complexity warn
------------------------------------------------------------------------

### What it does

This detects various manual reimplementations of `Option::as_slice`.

### Why is this bad?

Those implementations are both more complex than calling `as_slice`
and unlike that incur a branch, pessimizing performance and leading
to more generated code.

### Example

```
_ = opt.as_ref().map_or(&[][..], std::slice::from_ref);
_ = match opt.as_ref() {
    Some(f) => std::slice::from_ref(f),
    None => &[],
};
```

Use instead:

```
_ = opt.as_slice();
_ = opt.as_slice();
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.86.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_option_as_slice)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_option_as_slice.rs#L12)

manual\_option\_zip
[¶](#manual_option_zip) 📋 complexity warn
-------------------------------------------------------------

### What it does

Checks for usage of `a.and_then(|a| b.map(|b| (a, b)))` which can be
more concisely expressed as `a.zip(b)`.

### Why is this bad?

`Option::zip` is more concise and directly expresses the intent of
combining two `Option` values into a tuple.

### Example

```
let a: Option<i32> = Some(1);
let b: Option<i32> = Some(2);
let _ = a.and_then(|x| b.map(|y| (x, y)));
```

Use instead:

```
let a: Option<i32> = Some(1);
let b: Option<i32> = Some(2);
let _ = a.zip(b);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.96.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_option_zip)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2018)

manual\_pattern\_char\_comparison
[¶](#manual_pattern_char_comparison) 📋 style warn
-----------------------------------------------------------------------------------

### What it does

Checks for manual `char` comparison in string patterns

### Why is this bad?

This can be written more concisely using a `char` or an array of `char`.
This is more readable and more optimized when comparing to only one `char`.

### Example

```
"Hello World!".trim_end_matches(|c| c == '.' || c == ',' || c == '!' || c == '?');
```

Use instead:

```
"Hello World!".trim_end_matches(['.', ',', '!', '?']);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.81.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_pattern_char_comparison)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/string_patterns.rs#L20)

manual\_pop\_if
[¶](#manual_pop_if) 📋 complexity warn
-----------------------------------------------------

### What it does

Checks for code to be replaced by `pop_if` methods.

### Why is this bad?

Using `pop_if` is more concise and idiomatic.

### Known issues

When the popped value is assigned or used in an expression,
or when the `if` condition is part of an `else if` branch, the
lint will trigger but will not provide an automatic suggestion.

### Examples

```
if vec.last().is_some_and(|x| *x > 5) {
    vec.pop().unwrap();
}
if deque.back().is_some_and(|x| *x > 5) {
    deque.pop_back().unwrap();
}
if deque.front().is_some_and(|x| *x > 5) {
    deque.pop_front().unwrap();
}
```

Use instead:

```
vec.pop_if(|x| *x > 5);
deque.pop_back_if(|x| *x > 5);
deque.pop_front_if(|x| *x > 5);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.96.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_pop_if)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_pop_if.rs#L18)

manual\_range\_contains
[¶](#manual_range_contains) 📋 style warn
----------------------------------------------------------------

### What it does

Checks for expressions like `x >= 3 && x < 8` that could
be more readably expressed as `(3..8).contains(&x)`.

### Why is this bad?

`contains` expresses the intent better and has less
failure modes (such as fencepost errors or using `||` instead of `&&`).

### Example

```
// given
let x = 6;

assert!(x >= 3 && x < 8);
```

Use instead:

```
assert!((3..8).contains(&x));
```

### Limitations

Out-of-range checks on floating-point types, such as `q < 0.0 || q > 1.0`,
are not linted. For `NaN`, that expression is `false`, but
`!(0.0..=1.0).contains(&q)` is `true`, so the suggested rewrite would
change control flow.

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_range_contains)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/ranges.rs#L22)

manual\_range\_patterns
[¶](#manual_range_patterns) 📋 complexity warn
---------------------------------------------------------------------

### What it does

Looks for combined OR patterns that are all contained in a specific range,
e.g. `6 | 4 | 5 | 9 | 7 | 8` can be rewritten as `4..=9`.

### Why is this bad?

Using an explicit range is more concise and easier to read.

### Known issues

This lint intentionally does not handle numbers greater than `i128::MAX` for `u128` literals
in order to support negative numbers.

### Example

```
let x = 6;
let foo = matches!(x, 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10);
```

Use instead:

```
let x = 6;
let foo = matches!(x, 1..=10);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_range_patterns)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_range_patterns.rs#L10)

manual\_rem\_euclid
[¶](#manual_rem_euclid) 📋 complexity warn
-------------------------------------------------------------

### What it does

Checks for an expression like `((x % 4) + 4) % 4` which is a common manual reimplementation
of `x.rem_euclid(4)`.

### Why is this bad?

It’s simpler and more readable.

### Example

```
let x: i32 = 24;
let rem = ((x % 4) + 4) % 4;
```

Use instead:

```
let x: i32 = 24;
let rem = x.rem_euclid(4);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.64.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_rem_euclid)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_rem_euclid.rs#L13)

manual\_repeat\_n
[¶](#manual_repeat_n) 📋 style warn
----------------------------------------------------

### What it does

Checks for `repeat().take()` that can be replaced with `repeat_n()`.

### Why is this bad?

Using `repeat_n()` is more concise and clearer. Also, `repeat_n()` is sometimes faster than `repeat().take()` when the type of the element is non-trivial to clone because the original value can be reused for the last `.next()` call rather than always cloning.

### Example

```
let _ = std::iter::repeat(10).take(3);
```

Use instead:

```
let _ = std::iter::repeat_n(10, 3);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.86.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_repeat_n)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2046)

manual\_retain
[¶](#manual_retain) 📋 perf warn
----------------------------------------------

### What it does

Checks for code to be replaced by `.retain()`.

### Why is this bad?

`.retain()` is simpler and avoids needless allocation.

### Example

```
let mut vec = vec![0, 1, 2];
vec = vec.iter().filter(|&x| x % 2 == 0).copied().collect();
vec = vec.into_iter().filter(|x| x % 2 == 0).collect();
```

Use instead:

```
let mut vec = vec![0, 1, 2];
vec.retain(|x| x % 2 == 0);
vec.retain(|x| x % 2 == 0);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.64.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_retain)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_retain.rs#L24)

manual\_rotate
[¶](#manual_rotate) 📋 style warn
-----------------------------------------------

### What it does

It detects manual bit rotations that could be rewritten using standard
functions `rotate_left` or `rotate_right`.

### Why is this bad?

Calling the function better conveys the intent.

### Known issues

Currently, the lint only catches shifts by constant amount.

### Example

```
let x = 12345678_u32;
let _ = (x >> 8) | (x << 24);
```

Use instead:

```
let x = 12345678_u32;
let _ = x.rotate_right(8);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.81.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_rotate)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_rotate.rs#L11)

manual\_saturating\_arithmetic
[¶](#manual_saturating_arithmetic) 📋 style warn
------------------------------------------------------------------------------

### What it does

Checks for `.checked_add/sub(x).unwrap_or(MAX/MIN)`.

### Why is this bad?

These can be written simply with `saturating_add/sub` methods.

### Example

```
let add = x.checked_add(y).unwrap_or(u32::MAX);
let sub = x.checked_sub(y).unwrap_or(u32::MIN);
```

can be written using dedicated methods for saturating addition/subtraction as:

```
let add = x.saturating_add(y);
let sub = x.saturating_sub(y);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.39.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_saturating_arithmetic)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2069)

manual\_slice\_fill
[¶](#manual_slice_fill) 📋 style warn
--------------------------------------------------------

### What it does

Checks for manually filling a slice with a value.

### Why is this bad?

Using the `fill` method is more idiomatic and concise.

### Example

```
let mut some_slice = [1, 2, 3, 4, 5];
for i in 0..some_slice.len() {
    some_slice[i] = 0;
}
```

Use instead:

```
let mut some_slice = [1, 2, 3, 4, 5];
some_slice.fill(0);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.86.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_slice_fill)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L426)

manual\_slice\_size\_calculation
[¶](#manual_slice_size_calculation) 📋 complexity warn
--------------------------------------------------------------------------------------

### What it does

When `a` is `&[T]`, detect `a.len() * size_of::<T>()` and suggest `size_of_val(a)`
instead.

### Why is this better?

* Shorter to write
* Removes the need for the human and the compiler to worry about overflow in the
  multiplication
* Potentially faster at runtime as rust emits special no-wrapping flags when it
  calculates the byte length
* Less turbofishing

### Example

```
let newlen = data.len() * size_of::<i32>();
```

Use instead:

```
let newlen = size_of_val(data);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.70.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_slice_size_calculation)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_slice_size_calculation.rs#L12)

manual\_split\_once
[¶](#manual_split_once) 📋 complexity warn
-------------------------------------------------------------

### What it does

Checks for usage of `str::splitn(2, _)`

### Why is this bad?

`split_once` is both clearer in intent and slightly more efficient.

### Example

```
let s = "key=value=add";
let (key, value) = s.splitn(2, '=').next_tuple()?;
let value = s.splitn(2, '=').nth(1)?;

let mut parts = s.splitn(2, '=');
let key = parts.next()?;
let value = parts.next()?;
```

Use instead:

```
let s = "key=value=add";
let (key, value) = s.split_once('=')?;
let value = s.split_once('=')?.1;

let (key, value) = s.split_once('=')?;
```

### Limitations

The multiple statement variant currently only detects `iter.next()?`/`iter.next().unwrap()`
in two separate `let` statements that immediately follow the `splitn()`

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.57.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_split_once)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2098)

manual\_str\_repeat
[¶](#manual_str_repeat) 📋 perf warn
-------------------------------------------------------

### What it does

Checks for manual implementations of `str::repeat`

### Why is this bad?

These are both harder to read, as well as less performant.

### Example

```
let x: String = std::iter::repeat('x').take(10).collect();
```

Use instead:

```
let x: String = "x".repeat(10);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.54.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_str_repeat)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2134)

manual\_string\_new
[¶](#manual_string_new) 📋 pedantic allow
------------------------------------------------------------

### What it does

Checks for usage of `""` to create a `String`, such as `"".to_string()`, `"".to_owned()`,
`String::from("")` and others.

### Why is this bad?

Different ways of creating an empty string makes your code less standardized, which can
be confusing.

### Example

```
let a = "".to_string();
let b: String = "".into();
```

Use instead:

```
let a = String::new();
let b = String::new();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.65.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_string_new)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_string_new.rs#L10)

manual\_strip
[¶](#manual_strip) 📋 complexity warn
--------------------------------------------------

### What it does

Suggests using `strip_{prefix,suffix}` over `str::{starts,ends}_with` and slicing using
the pattern’s length.

### Why is this bad?

Using `str:strip_{prefix,suffix}` is safer and may have better performance as there is no
slicing which may panic and the compiler does not need to insert this panic code. It is
also sometimes more readable as it removes the need for duplicating or storing the pattern
used by `str::{starts,ends}_with` and in the slicing.

### Example

```
let s = "hello, world!";
if s.starts_with("hello, ") {
    assert_eq!(s["hello, ".len()..].to_uppercase(), "WORLD!");
}
```

Use instead:

```
let s = "hello, world!";
if let Some(end) = s.strip_prefix("hello, ") {
    assert_eq!(end.to_uppercase(), "WORLD!");
}
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.48.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_strip)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_strip.rs#L20)

manual\_swap
[¶](#manual_swap) 📋 complexity warn
------------------------------------------------

### What it does

Checks for manual swapping.

Note that the lint will not be emitted in const blocks, as the suggestion would not be applicable.

### Why is this bad?

The `std::mem::swap` function exposes the intent better
without deinitializing or copying either variable.

### Example

```
let mut a = 42;
let mut b = 1337;

let t = b;
b = a;
a = t;
```

Use std::mem::swap():

```
let mut a = 1;
let mut b = 2;
std::mem::swap(&mut a, &mut b);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_swap)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/swap.rs#L47)

manual\_take
[¶](#manual_take) 📋 complexity warn
------------------------------------------------

### What it does

Detects manual re-implementations of `std::mem::take`.

### Why is this bad?

Because the function call is shorter and easier to read.

### Known issues

Currently the lint only detects cases involving `bool`s.

### Example

```
let mut x = true;
let _ = if x {
    x = false;
    true
} else {
    false
};
```

Use instead:

```
let mut x = true;
let _ = std::mem::take(&mut x);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.95.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_take)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/manual_take.rs#L11)

manual\_try\_fold
[¶](#manual_try_fold) 📋 perf warn
---------------------------------------------------

### What it does

Checks for usage of `Iterator::fold` with a type that implements `Try`.

### Why is this bad?

The code should use `try_fold` instead, which short-circuits on failure, thus opening the
door for additional optimizations not possible with `fold` as rustc can guarantee the
function is never called on `None`, `Err`, etc., alleviating otherwise necessary checks. It’s
also slightly more idiomatic.

### Known issues

This lint doesn’t take into account whether a function does something on the failure case,
i.e., whether short-circuiting will affect behavior. Refactoring to `try_fold` is not
desirable in those cases.

### Example

```
vec![1, 2, 3].iter().fold(Some(0i32), |sum, i| sum?.checked_add(*i));
```

Use instead:

```
vec![1, 2, 3].iter().try_fold(0i32, |sum, i| sum.checked_add(*i));
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_try_fold)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2156)

manual\_unwrap\_or
[¶](#manual_unwrap_or) 📋 complexity warn
-----------------------------------------------------------

### What it does

Finds patterns that reimplement `Option::unwrap_or` or `Result::unwrap_or`.

### Why is this bad?

Concise code helps focusing on behavior instead of boilerplate.

### Example

```
let foo: Option<i32> = None;
match foo {
    Some(v) => v,
    None => 1,
};
```

Use instead:

```
let foo: Option<i32> = None;
foo.unwrap_or(1);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_unwrap_or)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L198)

manual\_unwrap\_or\_default
[¶](#manual_unwrap_or_default) 📋 suspicious warn
----------------------------------------------------------------------------

### What it does

Checks if a `match` or `if let` expression can be simplified using
`.unwrap_or_default()`.

### Why is this bad?

It can be done in one call with `.unwrap_or_default()`.

### Example

```
let x: Option<String> = Some(String::new());
let y: String = match x {
    Some(v) => v,
    None => String::new(),
};

let x: Option<Vec<String>> = Some(Vec::new());
let y: Vec<String> = if let Some(v) = x {
    v
} else {
    Vec::new()
};
```

Use instead:

```
let x: Option<String> = Some(String::new());
let y: String = x.unwrap_or_default();

let x: Option<Vec<String>> = Some(Vec::new());
let y: Vec<String> = x.unwrap_or_default();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.79.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_unwrap_or_default)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L225)

manual\_while\_let\_some
[¶](#manual_while_let_some) 📋 style warn
-----------------------------------------------------------------

### What it does

Looks for loops that check for emptiness of a `Vec` in the condition and pop an element
in the body as a separate operation.

### Why is this bad?

Such loops can be written in a more idiomatic way by using a while-let loop and directly
pattern matching on the return value of `Vec::pop()`.

### Example

```
let mut numbers = vec![1, 2, 3, 4, 5];
while !numbers.is_empty() {
    let number = numbers.pop().unwrap();
    // use `number`
}
```

Use instead:

```
let mut numbers = vec![1, 2, 3, 4, 5];
while let Some(number) = numbers.pop() {
    // use `number`
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.71.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+manual_while_let_some)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L451)

many\_single\_char\_names
[¶](#many_single_char_names) 📋 pedantic allow
-----------------------------------------------------------------------

### What it does

Checks for too many variables whose name consists of a
single character.

### Why is this bad?

It’s hard to memorize what a variable means without a
descriptive name.

### Example

```
let (a, b, c, d, e, f, g) = (...);
```

### Configuration

* `single-char-binding-names-threshold`: The maximum number of single char bindings a scope may have

  (default: `4`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+many_single_char_names)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/non_expressive_names.rs#L33)

map\_all\_any\_identity
[¶](#map_all_any_identity) 📋 complexity warn
--------------------------------------------------------------------

### What it does

Checks for usage of `.map(…)`, followed by `.all(identity)` or `.any(identity)`.

### Why is this bad?

The `.all(…)` or `.any(…)` methods can be called directly in place of `.map(…)`.

### Example

```
let e1 = v.iter().map(|s| s.is_empty()).all(|a| a);
let e2 = v.iter().map(|s| s.is_empty()).any(std::convert::identity);
```

Use instead:

```
let e1 = v.iter().all(|s| s.is_empty());
let e2 = v.iter().any(|s| s.is_empty());
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.84.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+map_all_any_identity)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2185)

map\_clone
[¶](#map_clone) 📋 style warn
---------------------------------------

### What it does

Checks for usage of `map(|x| x.clone())` or
dereferencing closures for `Copy` types, on `Iterator` or `Option`,
and suggests `cloned()` or `copied()` instead

### Why is this bad?

Readability, this can be written more concisely

### Example

```
let x = vec![42, 43];
let y = x.iter();
let z = y.map(|i| *i);
```

The correct use would be:

```
let x = vec![42, 43];
let y = x.iter();
let z = y.cloned();
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+map_clone)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2210)

map\_collect\_result\_unit
[¶](#map_collect_result_unit) 📋 style warn
---------------------------------------------------------------------

### What it does

Checks for usage of `_.map(_).collect::<Result<(), _>()`.

### Why is this bad?

Using `try_for_each` instead is more readable and idiomatic.

### Example

```
(0..3).map(|t| Err(t)).collect::<Result<(), _>>();
```

Use instead:

```
(0..3).try_for_each(|t| Err(t));
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+map_collect_result_unit)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2239)

map\_entry
[¶](#map_entry) 📋 perf warn
--------------------------------------

### What it does

Checks for usage of `contains_key` + `insert` on `HashMap`
or `BTreeMap`.

### Why is this bad?

Using `entry` is more efficient.

### Known problems

The suggestion may have type inference errors in some cases. e.g.

```
let mut map = std::collections::HashMap::new();
let _ = if !map.contains_key(&0) {
    map.insert(0, 0)
} else {
    None
};
```

### Example

```
if !map.contains_key(&k) {
    map.insert(k, v);
}
```

Use instead:

```
map.entry(k).or_insert(v);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+map_entry)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/entry.rs#L18)

map\_err\_ignore
[¶](#map_err_ignore) 📋 restriction allow
---------------------------------------------------------

### What it does

Checks for instances of `map_err(|_| Some::Enum)`

### Why restrict this?

This `map_err` throws away the original error rather than allowing the enum to
contain and report the cause of the error.

### Example

Before:

```
use std::fmt;

#[derive(Debug)]
enum Error {
    Indivisible,
    Remainder(u8),
}

impl fmt::Display for Error {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Error::Indivisible => write!(f, "could not divide input by three"),
            Error::Remainder(remainder) => write!(
                f,
                "input is not divisible by three, remainder = {}",
                remainder
            ),
        }
    }
}

impl std::error::Error for Error {}

fn divisible_by_3(input: &str) -> Result<(), Error> {
    input
        .parse::<i32>()
        .map_err(|_| Error::Indivisible)
        .map(|v| v % 3)
        .and_then(|remainder| {
            if remainder == 0 {
                Ok(())
            } else {
                Err(Error::Remainder(remainder as u8))
            }
        })
}
```

After:

```
use std::{fmt, num::ParseIntError};

#[derive(Debug)]
enum Error {
    Indivisible(ParseIntError),
    Remainder(u8),
}

impl fmt::Display for Error {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Error::Indivisible(_) => write!(f, "could not divide input by three"),
            Error::Remainder(remainder) => write!(
                f,
                "input is not divisible by three, remainder = {}",
                remainder
            ),
        }
    }
}

impl std::error::Error for Error {
    fn source(&self) -> Option<&(dyn std::error::Error + 'static)> {
        match self {
            Error::Indivisible(source) => Some(source),
            _ => None,
        }
    }
}

fn divisible_by_3(input: &str) -> Result<(), Error> {
    input
        .parse::<i32>()
        .map_err(Error::Indivisible)
        .map(|v| v % 3)
        .and_then(|remainder| {
            if remainder == 0 {
                Ok(())
            } else {
                Err(Error::Remainder(remainder as u8))
            }
        })
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.48.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+map_err_ignore)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2260)

map\_flatten
[¶](#map_flatten) 📋 complexity warn
------------------------------------------------

### What it does

Checks for usage of `_.map(_).flatten(_)` on `Iterator`, `Option`, and `Result`.

### Why is this bad?

Readability. This can be written more concisely with `Iterator::flat_map`, `Option::and_then`, and
`Result::and_then`.

### Example

```
let vec = vec![vec![1]];
vec.iter().map(|x| x.iter()).flatten();

let opt = Some(5);
opt.map(|x| Some(x * 2)).flatten();

let res: Result<i32, String> = Ok(5);
res.map(|x| Ok(x * 2)).flatten();
```

Use instead:

```
let vec = vec![vec![1]];
vec.iter().flat_map(|x| x.iter());

let opt = Some(5);
opt.and_then(|x| Some(x * 2));

let res: Result<i32, String> = Ok(5);
res.and_then(|x| Ok(x * 2));
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.31.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+map_flatten)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2361)

map\_identity
[¶](#map_identity) 📋 complexity warn
--------------------------------------------------

### What it does

Checks for instances of `map(f)` where `f` is the identity function.

### Why is this bad?

It can be written more concisely without the call to `map`.

### Example

```
let x = [1, 2, 3];
let y: Vec<_> = x.iter().map(|x| x).map(|x| 2*x).collect();
```

Use instead:

```
let x = [1, 2, 3];
let y: Vec<_> = x.iter().map(|x| 2*x).collect();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.47.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+map_identity)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2398)

map\_or\_identity
[¶](#map_or_identity) 📋 complexity warn
---------------------------------------------------------

### What it does

Checks the usage of `.map_or(...)` with an identity function for `Option` and `Result` types.

### Why is this bad?

This can be written more concisely by using `unwrap_or()`.

### Example

```
let opt = Some(1);
opt.map_or(42, |v| v);
```

Use instead:

```
let opt = Some(1);
opt.unwrap_or(42);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.97.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+map_or_identity)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2421)

map\_unwrap\_or
[¶](#map_unwrap_or) 📋 pedantic allow
----------------------------------------------------

### What it does

Checks the usage of `map(_).unwrap_or(_)`, `map(_).unwrap_or_default()`
or `map(_).unwrap_or_else(_)` for `Option` and `Result` types.

### Why is this bad?

Readability, these can be written more concisely (resp.) as
`map_or(_, _)`, `map_or_default(_)` or `map_or_else(_, _)`.

### Known problems

The order of the arguments is not in execution order

### Examples

```
option.map(|a| a + 1).unwrap_or(0);
option.map(|a| a > 10).unwrap_or(false);
result.map(|a| vec![a]).unwrap_or_default();
result.map(|a| a + 1).unwrap_or_else(some_function);
```

Use instead:

```
option.map_or(0, |a| a + 1);
option.is_some_and(|a| a > 10);
result.map_or_default(|a| vec![a]);
result.map_or_else(some_function, |a| a + 1);
```

### Past names

* option\_map\_unwrap\_or
* option\_map\_unwrap\_or\_else
* result\_map\_unwrap\_or\_else

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.45.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+map_unwrap_or)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2444)

map\_with\_unused\_argument\_over\_ranges
[¶](#map_with_unused_argument_over_ranges) 📋 restriction allow
--------------------------------------------------------------------------------------------------------

### What it does

Checks for `Iterator::map` over ranges without using the parameter which
could be more clearly expressed using `std::iter::repeat(...).take(...)`
or `std::iter::repeat_n`.

### Why is this bad?

It expresses the intent more clearly to `take` the correct number of times
from a generating function than to apply a closure to each number in a
range only to discard them.

### Example

```
let random_numbers : Vec<_> = (0..10).map(|_| { 3 + 1 }).collect();
```

Use instead:

```
let f : Vec<_> = std::iter::repeat( 3 + 1 ).take(10).collect();
```

### Known Issues

This lint may suggest replacing a `Map<Range>` with a `Take<RepeatWith>`.
The former implements some traits that the latter does not, such as
`DoubleEndedIterator`.

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.84.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+map_with_unused_argument_over_ranges)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2483)

match\_as\_ref
[¶](#match_as_ref) 📋 complexity warn
---------------------------------------------------

### What it does

Checks for match which is used to add a reference to an
`Option` value.

### Why is this bad?

Using `as_ref()` or `as_mut()` instead is shorter.

### Example

```
let x: Option<()> = None;

let r: Option<&()> = match x {
    None => None,
    Some(ref v) => Some(v),
};
```

Use instead:

```
let x: Option<()> = None;

let r: Option<&()> = x.as_ref();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+match_as_ref)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L262)

match\_bool
[¶](#match_bool) 📋 pedantic allow
---------------------------------------------

### What it does

Checks for matches where match expression is a `bool`. It
suggests to replace the expression with an `if...else` block.

### Why is this bad?

It makes the code less readable.

### Example

```
let condition: bool = true;
match condition {
    true => foo(),
    false => bar(),
}
```

Use if/else instead:

```
let condition: bool = true;
if condition {
    foo();
} else {
    bar();
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+match_bool)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L292)

match\_like\_matches\_macro
[¶](#match_like_matches_macro) 📋 style warn
-----------------------------------------------------------------------

### What it does

Checks for `match` or `if let` expressions producing a
`bool` that could be written using `matches!`

### Why is this bad?

Readability and needless complexity.

### Known problems

This lint falsely triggers, if there are arms with
`cfg` attributes that remove an arm evaluating to `false`.

### Example

```
let x = Some(5);

let a = match x {
    Some(0) => true,
    _ => false,
};

let a = if let Some(0) = x {
    true
} else {
    false
};
```

Use instead:

```
let x = Some(5);
let a = matches!(x, Some(0));
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.47.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+match_like_matches_macro)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L327)

match\_on\_vec\_items
[¶](#match_on_vec_items) 📋 deprecated none
----------------------------------------------------------------

### What it does

Nothing. This lint has been deprecated

### Deprecation reason

`clippy::indexing_slicing` covers indexing and slicing on `Vec<_>`.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Deprecated in: 1.88.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+match_on_vec_items)

match\_overlapping\_arm
[¶](#match_overlapping_arm) 📋 style warn
----------------------------------------------------------------

### What it does

Checks for overlapping match arms.

### Why is this bad?

It is likely to be an error and if not, makes the code
less obvious.

### Example

```
let x = 5;
match x {
    1..=10 => println!("1 ... 10"),
    5..=15 => println!("5 ... 15"),
    _ => (),
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+match_overlapping_arm)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L366)

match\_ref\_pats
[¶](#match_ref_pats) 📋 style warn
--------------------------------------------------

### What it does

Checks for matches where all arms match a reference,
suggesting to remove the reference and deref the matched expression
instead. It also checks for `if let &foo = bar` blocks.

### Why is this bad?

It just makes the code less readable. That reference
destructuring adds nothing to the code.

### Example

```
match x {
    &A(ref y) => foo(y),
    &B => bar(),
    _ => frob(&x),
}
```

Use instead:

```
match *x {
    A(ref y) => foo(y),
    B => bar(),
    _ => frob(x),
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+match_ref_pats)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L389)

match\_result\_ok
[¶](#match_result_ok) 📋 style warn
----------------------------------------------------

### What it does

Checks for unnecessary `ok()` in `while let`.

### Why is this bad?

Calling `ok()` in `while let` is unnecessary, instead match
on `Ok(pat)`

### Example

```
while let Some(value) = iter.next().ok() {
    vec.push(value)
}

if let Some(value) = iter.next().ok() {
    vec.push(value)
}
```

Use instead:

```
while let Ok(value) = iter.next() {
    vec.push(value)
}

if let Ok(value) = iter.next() {
       vec.push(value)
}
```

### Past names

* if\_let\_some\_result

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.57.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+match_result_ok)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/match_result_ok.rs#L9)

match\_same\_arms
[¶](#match_same_arms) 📋 pedantic allow
--------------------------------------------------------

### What it does

Checks for `match` with identical arm bodies.

Note: Does not lint on wildcards if the `non_exhaustive_omitted_patterns_lint` feature is
enabled and disallowed.

### Why is this bad?

This is probably a copy & paste error. If arm bodies
are the same on purpose, you can factor them
[using `|`](https://doc.rust-lang.org/book/patterns.html#multiple-patterns).

### Example

```
match foo {
    Bar => bar(),
    Quz => quz(),
    Baz => bar(), // <= oops
}
```

This should probably be

```
match foo {
    Bar => bar(),
    Quz => quz(),
    Baz => baz(), // <= fixed
}
```

or if the original code was not a typo:

```
match foo {
    Bar | Baz => bar(), // <= shows the intent better
    Quz => quz(),
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+match_same_arms)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L422)

match\_single\_binding
[¶](#match_single_binding) 📋 complexity warn
-------------------------------------------------------------------

### What it does

Checks for useless match that binds to only one value.

### Why is this bad?

Readability and needless complexity.

### Known problems

Suggested replacements may be incorrect when `match`
is actually binding temporary value, bringing a ‘dropped while borrowed’ error.

### Example

```
match (a, b) {
    (c, d) => {
        // useless match
    }
}
```

Use instead:

```
let (c, d) = (a, b);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.43.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+match_single_binding)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L465)

match\_str\_case\_mismatch
[¶](#match_str_case_mismatch) 📋 correctness deny
---------------------------------------------------------------------------

### What it does

Checks for `match` expressions modifying the case of a string with non-compliant arms

### Why is this bad?

The arm is unreachable, which is likely a mistake

### Example

```
match &*text.to_ascii_lowercase() {
    "foo" => {},
    "Bar" => {},
    _ => {},
}
```

Use instead:

```
match &*text.to_ascii_lowercase() {
    "foo" => {},
    "bar" => {},
    _ => {},
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.58.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+match_str_case_mismatch)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L499)

match\_wild\_err\_arm
[¶](#match_wild_err_arm) 📋 pedantic allow
---------------------------------------------------------------

### What it does

Checks for arm which matches all errors with `Err(_)`
and take drastic actions like `panic!`.

### Why is this bad?

It is generally a bad practice, similar to
catching all exceptions in java with `catch(Exception)`

### Example

```
let x: Result<i32, &str> = Ok(3);
match x {
    Ok(_) => println!("ok"),
    Err(_) => panic!("err"),
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+match_wild_err_arm)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L530)

match\_wildcard\_for\_single\_variants
[¶](#match_wildcard_for_single_variants) 📋 pedantic allow
------------------------------------------------------------------------------------------------

### What it does

Checks for wildcard enum matches for a single variant.

### Why is this bad?

New enum variants added by library updates can be missed.

### Known problems

Suggested replacements may not use correct path to enum
if it’s not present in the current scope.

### Example

```
match x {
    Foo::A => {},
    Foo::B => {},
    _ => {},
}
```

Use instead:

```
match x {
    Foo::A => {},
    Foo::B => {},
    Foo::C => {},
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.45.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+match_wildcard_for_single_variants)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L553)

maybe\_infinite\_iter
[¶](#maybe_infinite_iter) 📋 pedantic allow
----------------------------------------------------------------

### What it does

Checks for iteration that may be infinite.

### Why is this bad?

While there may be places where this is acceptable
(e.g., in event streams), in most cases this is simply an error.

### Known problems

The code may have a condition to stop iteration, but
this lint is not clever enough to analyze it.

### Example

```
let infinite_iter = 0..;
[0..].iter().zip(infinite_iter.take_while(|x| *x > 5));
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+maybe_infinite_iter)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/infinite_iter.rs#L29)

mem\_forget
[¶](#mem_forget) 📋 restriction allow
------------------------------------------------

### What it does

Checks for usage of `std::mem::forget(t)` where `t` is
`Drop` or has a field that implements `Drop`.

### Why restrict this?

`std::mem::forget(t)` prevents `t` from running its destructor, possibly causing leaks.
It is not possible to detect all means of creating leaks, but it may be desirable to
prohibit the simple ones.

### Example

```
mem::forget(Rc::new(55))
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mem_forget)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/drop_forget_ref.rs#L51)

mem\_replace\_option\_with\_none
[¶](#mem_replace_option_with_none) 📋 style warn
--------------------------------------------------------------------------------

### What it does

Checks for `mem::replace()` on an `Option` with
`None`.

### Why is this bad?

`Option` already has the method `take()` for
taking its current value (Some(..) or None) and replacing it with
`None`.

### Example

```
use std::mem;

let mut an_option = Some(0);
let replaced = mem::replace(&mut an_option, None);
```

Is better expressed with:

```
let mut an_option = Some(0);
let taken = an_option.take();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.31.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mem_replace_option_with_none)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/mem_replace.rs#L16)

mem\_replace\_option\_with\_some
[¶](#mem_replace_option_with_some) 📋 style warn
--------------------------------------------------------------------------------

### What it does

Checks for `mem::replace()` on an `Option` with `Some(…)`.

### Why is this bad?

`Option` already has the method `replace()` for
taking its current value (Some(…) or None) and replacing it with
`Some(…)`.

### Example

```
let mut an_option = Some(0);
let replaced = std::mem::replace(&mut an_option, Some(1));
```

Is better expressed with:

```
let mut an_option = Some(0);
let taken = an_option.replace(1);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.87.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mem_replace_option_with_some)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/mem_replace.rs#L44)

mem\_replace\_with\_default
[¶](#mem_replace_with_default) 📋 style warn
-----------------------------------------------------------------------

### What it does

Checks for `std::mem::replace` on a value of type
`T` with `T::default()`.

### Why is this bad?

`std::mem` module already has the method `take` to
take the current value and replace it with the default value of that type.

### Example

```
let mut text = String::from("foo");
let replaced = std::mem::replace(&mut text, String::default());
```

Is better expressed with:

```
let mut text = String::from("foo");
let taken = std::mem::take(&mut text);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.42.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mem_replace_with_default)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/mem_replace.rs#L69)

mem\_replace\_with\_uninit
[¶](#mem_replace_with_uninit) 📋 correctness deny
---------------------------------------------------------------------------

### What it does

Checks for `mem::replace(&mut _, mem::uninitialized())`
and `mem::replace(&mut _, mem::zeroed())`.

### Why is this bad?

This will lead to undefined behavior even if the
value is overwritten later, because the uninitialized value may be
observed in the case of a panic.

### Example

```
use std::mem;

#[allow(deprecated, invalid_value)]
fn myfunc (v: &mut Vec<i32>) {
    let taken_v = unsafe { mem::replace(v, mem::uninitialized()) };
    let new_v = may_panic(taken_v); // undefined behavior on panic
    mem::forget(mem::replace(v, new_v));
}
```

The [take\_mut](https://docs.rs/take_mut) crate offers a sound solution,
at the cost of either lazily creating a replacement value or aborting
on panic, to ensure that the uninitialized value cannot be observed.

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.39.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mem_replace_with_uninit)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/mem_replace.rs#L94)

min\_ident\_chars
[¶](#min_ident_chars) 📋 restriction allow
-----------------------------------------------------------

### What it does

Checks for identifiers which consist of a single character (or fewer than the configured threshold).

Note: This lint can be very noisy when enabled; it may be desirable to only enable it
temporarily.

### Why restrict this?

To improve readability by requiring that every variable has a name more specific than a single letter can be.

### Example

```
for m in movies {
    let title = m.t;
}
```

Use instead:

```
for movie in movies {
    let title = movie.title;
}
```

### Limitations

Trait implementations which use the same function or parameter name as the trait declaration will
not be warned about, even if the name is below the configured limit.

### Configuration

* `allowed-idents-below-min-chars`: Allowed names below the minimum allowed characters. The value `".."` can be used as part of
  the list to indicate that the configured values should be appended to the default
  configuration of Clippy. By default, any configuration will replace the default value.

  (default: `["i", "j", "x", "y", "z", "w", "n"]`)
* `min-ident-chars-lint-trait-impl`: Whether to lint idents that have too few chars even when following trait declaration.

  (default: `false`)
* `min-ident-chars-threshold`: Minimum chars an ident can have, anything below or equal to this will be linted.

  (default: `1`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+min_ident_chars)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/min_ident_chars.rs#L16)

min\_max
[¶](#min_max) 📋 correctness deny
-----------------------------------------

### What it does

Checks for expressions where `std::cmp::min` and `max` are
used to clamp values, but switched so that the result is constant.

### Why is this bad?

This is in all probability not the intended outcome. At
the least it hurts readability of the code.

### Example

```
min(0, max(100, x))

// or

x.max(100).min(0)
```

It will always be equal to `0`. Probably the author meant to clamp the value
between 0 and 100, but has erroneously swapped `min` and `max`.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+min_max)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/minmax.rs#L10)

misaligned\_transmute
[¶](#misaligned_transmute) 📋 deprecated none
------------------------------------------------------------------

### What it does

Nothing. This lint has been deprecated

### Deprecation reason

Split into `clippy::cast_ptr_alignment` and `clippy::transmute_ptr_to_ptr`.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Deprecated in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+misaligned_transmute)

mismatched\_bit\_width\_type
[¶](#mismatched_bit_width_type) 📋 suspicious warn
------------------------------------------------------------------------------

### What it does

Checks for usage of `T::BITS - x.leading_zeros()` where T and x are of different types.

### Why is this bad?

Substracting `leading_zeros` from the number of bits of another type might be
a buggy implementation of the `bit_width` method.

### Example

```
let x: u64 = 5;
let bit_width = u32::BITS - x.leading_zeros();
```

Use instead:

```
let x: u64 = 5;
let bit_width = x.bit_width();
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.98.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mismatched_bit_width_type)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/bit_width.rs#L34)

mismatching\_type\_param\_order
[¶](#mismatching_type_param_order) 📋 pedantic allow
-----------------------------------------------------------------------------------

### What it does

Checks for type parameters which are positioned inconsistently between
a type definition and impl block. Specifically, a parameter in an impl
block which has the same name as a parameter in the type def, but is in
a different place.

### Why is this bad?

Type parameters are determined by their position rather than name.
Naming type parameters inconsistently may cause you to refer to the
wrong type parameter.

### Limitations

This lint only applies to impl blocks with simple generic params, e.g.
`A`. If there is anything more complicated, such as a tuple, it will be
ignored.

### Example

```
struct Foo<A, B> {
    x: A,
    y: B,
}
// inside the impl, B refers to Foo::A
impl<B, A> Foo<B, A> {}
```

Use instead:

```
struct Foo<A, B> {
    x: A,
    y: B,
}
impl<A, B> Foo<A, B> {}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.63.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mismatching_type_param_order)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/mismatching_type_param_order.rs#L8)

misnamed\_getters
[¶](#misnamed_getters) 📋 suspicious warn
----------------------------------------------------------

### What it does

Checks for getter methods that return a field that doesn’t correspond
to the name of the method, when there is a field’s whose name matches that of the method.

### Why is this bad?

It is most likely that such a method is a bug caused by a typo or by copy-pasting.

### Example

```
struct A {
    a: String,
    b: String,
}

impl A {
    fn a(&self) -> &str{
        &self.b
    }
}
```

Use instead:

```
struct A {
    a: String,
    b: String,
}

impl A {
    fn a(&self) -> &str{
        &self.a
    }
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.67.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+misnamed_getters)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/functions/mod.rs#L104)

misrefactored\_assign\_op
[¶](#misrefactored_assign_op) 📋 suspicious warn
-------------------------------------------------------------------------

### What it does

Checks for `a op= a op b` or `a op= b op a` patterns.

### Why is this bad?

Most likely these are bugs where one meant to write `a op= b`.

### Known problems

Clippy cannot know for sure if `a op= a op b` should have
been `a = a op a op b` or `a = a op b`/`a op= b`. Therefore, it suggests both.
If `a op= a op b` is really the correct behavior it should be
written as `a = a op a op b` as it’s less confusing.

### Example

```
let mut a = 5;
let b = 2;
// ...
a += a + b;
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+misrefactored_assign_op)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L782)

missing\_assert\_message
[¶](#missing_assert_message) 📋 restriction allow
-------------------------------------------------------------------------

### What it does

Checks assertions without a custom panic message.

### Why restrict this?

Without a good custom message, it’d be hard to understand what went wrong when the assertion fails.
A good custom message should be more about why the failure of the assertion is problematic
and not what is failed because the assertion already conveys that.

Although the same reasoning applies to testing functions, this lint ignores them as they would be too noisy.
Also, in most cases understanding the test failure would be easier
compared to understanding a complex invariant distributed around the codebase.

### Known problems

This lint cannot check the quality of the custom panic messages.
Hence, you can suppress this lint simply by adding placeholder messages
like “assertion failed”. However, we recommend coming up with good messages
that provide useful information instead of placeholder messages that
don’t provide any extra information.

### Example

```
fn call(service: Service) {
    assert!(service.ready);
}
```

Use instead:

```
fn call(service: Service) {
    assert!(service.ready, "`service.poll_ready()` must be called first to ensure that service is ready to receive requests");
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.70.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+missing_assert_message)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/missing_assert_message.rs#L8)

missing\_asserts\_for\_indexing
[¶](#missing_asserts_for_indexing) 📋 restriction allow
--------------------------------------------------------------------------------------

### What it does

Checks for repeated slice indexing without asserting beforehand that the length
is greater than the largest index used to index into the slice.

### Why restrict this?

In the general case where the compiler does not have a lot of information
about the length of a slice, indexing it repeatedly will generate a bounds check
for every single index.

Asserting that the length of the slice is at least as large as the largest value
to index beforehand gives the compiler enough information to elide the bounds checks,
effectively reducing the number of bounds checks from however many times
the slice was indexed to just one (the assert).

### Drawbacks

False positives. It is, in general, very difficult to predict how well
the optimizer will be able to elide bounds checks and it very much depends on
the surrounding code. For example, indexing into the slice yielded by the
[`slice::chunks_exact`](https://doc.rust-lang.org/stable/std/primitive.slice.html#method.chunks_exact)
iterator will likely have all of the bounds checks elided even without an assert
if the `chunk_size` is a constant.

Asserts are not tracked across function calls. Asserting the length of a slice
in a different function likely gives the optimizer enough information
about the length of a slice, but this lint will not detect that.

### Example

```
fn sum(v: &[u8]) -> u8 {
    // 4 bounds checks
    v[0] + v[1] + v[2] + v[3]
}
```

Use instead:

```
fn sum(v: &[u8]) -> u8 {
    assert!(v.len() > 3);
    // no bounds checks
    v[0] + v[1] + v[2] + v[3]
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.74.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+missing_asserts_for_indexing)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/missing_asserts_for_indexing.rs#L19)

missing\_const\_for\_fn
[¶](#missing_const_for_fn) 📋 nursery allow
------------------------------------------------------------------

### What it does

Suggests the use of `const` in functions and methods where possible.

### Why is this bad?

Not having the function const prevents callers of the function from being const as well.

### Known problems

Const functions are currently still being worked on, with some features only being available
on nightly. This lint does not consider all edge cases currently and the suggestions may be
incorrect if you are using this lint on stable.

Also, the lint only runs one pass over the code. Consider these two non-const functions:

```
fn a() -> i32 {
    0
}
fn b() -> i32 {
    a()
}
```

When running Clippy, the lint will only suggest to make `a` const, because `b` at this time
can’t be const as it calls a non-const function. Making `a` const and running Clippy again,
will suggest to make `b` const, too.

If you are marking a public function with `const`, removing it again will break API compatibility.

### Example

```
fn new() -> Self {
    Self { random_number: 42 }
}
```

Could be a const fn:

```
const fn new() -> Self {
    Self { random_number: 42 }
}
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.34.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+missing_const_for_fn)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/missing_const_for_fn.rs#L18)

missing\_const\_for\_thread\_local
[¶](#missing_const_for_thread_local) 📋 perf warn
-----------------------------------------------------------------------------------

### What it does

Suggests to use `const` in `thread_local!` macro if possible.

### Why is this bad?

The `thread_local!` macro wraps static declarations and makes them thread-local.
It supports using a `const` keyword that may be used for declarations that can
be evaluated as a constant expression. This can enable a more efficient thread
local implementation that can avoid lazy initialization. For types that do not
need to be dropped, this can enable an even more efficient implementation that
does not need to track any additional state.

https://doc.rust-lang.org/std/macro.thread\_local.html

### Example

```
thread_local! {
    static BUF: String = String::new();
}
```

Use instead:

```
thread_local! {
    static BUF: String = const { String::new() };
}
```

### Past names

* thread\_local\_initializer\_can\_be\_made\_const

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.77.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+missing_const_for_thread_local)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/missing_const_for_thread_local.rs#L12)

missing\_docs\_in\_private\_items
[¶](#missing_docs_in_private_items) 📋 restriction allow
-----------------------------------------------------------------------------------------

### What it does

Warns if there is missing documentation for any private documentable item.

### Why restrict this?

Doc is good. *rustc* has a `MISSING_DOCS`
allowed-by-default lint for
public members, but has no way to enforce documentation of private items.
This lint fixes that.

### Configuration

* `missing-docs-allow-unused`: Whether to allow fields starting with an underscore to skip documentation requirements

  (default: `false`)
* `missing-docs-in-crate-items`: Whether to **only** check for missing documentation in items visible within the current
  crate. For example, `pub(crate)` items.

  (default: `false`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+missing_docs_in_private_items)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/missing_doc.rs#L16)

missing\_enforced\_import\_renames
[¶](#missing_enforced_import_renames) 📋 style warn
-------------------------------------------------------------------------------------

### What it does

Checks for imports that do not rename the item as specified
in the `enforced-import-renames` config option.

Note: Even though this lint is warn-by-default, it will only trigger if
import renames are defined in the `clippy.toml` file.

### Why is this bad?

Consistency is important; if a project has defined import renames, then they should be
followed. More practically, some item names are too vague outside of their defining scope,
in which case this can enforce a more meaningful naming.

### Example

An example clippy.toml configuration:

```
enforced-import-renames = [
    { path = "serde_json::Value", rename = "JsonValue" },
]
```

```
use serde_json::Value;
```

Use instead:

```
use serde_json::Value as JsonValue;
```

### Configuration

* `enforced-import-renames`: The list of imports to always rename, a fully qualified path followed by the rename.

  (default: `[]`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.55.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+missing_enforced_import_renames)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/missing_enforced_import_rename.rs#L13)

missing\_errors\_doc
[¶](#missing_errors_doc) 📋 pedantic allow
--------------------------------------------------------------

### What it does

Checks the doc comments of publicly visible functions that
return a `Result` type and warns if there is no `# Errors` section.

### Why is this bad?

Documenting the type of errors that can be returned from a
function can help callers write code to handle the errors appropriately.

### Examples

Since the following function returns a `Result` it has an `# Errors` section in
its doc comment:

```
/// # Errors
///
/// Will return `Err` if `filename` does not exist or the user does not have
/// permission to read it.
pub fn read(filename: String) -> io::Result<String> {
    unimplemented!();
}
```

### Configuration

* `check-private-items`: Whether to also run the listed lints on private items.

  (default: `false`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.41.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+missing_errors_doc)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L423)

missing\_fields\_in\_debug
[¶](#missing_fields_in_debug) 📋 pedantic allow
-------------------------------------------------------------------------

### What it does

Checks for manual [`core::fmt::Debug`](https://doc.rust-lang.org/core/fmt/trait.Debug.html) implementations that do not use all fields.

### Why is this bad?

A common mistake is to forget to update manual `Debug` implementations when adding a new field
to a struct or a new variant to an enum.

At the same time, it also acts as a style lint to suggest using [`core::fmt::DebugStruct::finish_non_exhaustive`](https://doc.rust-lang.org/core/fmt/struct.DebugStruct.html#method.finish_non_exhaustive)
for the times when the user intentionally wants to leave out certain fields (e.g. to hide implementation details).

### Known problems

This lint works based on the `DebugStruct` helper types provided by the `Formatter`,
so this won’t detect `Debug` impls that use the `write!` macro.
Oftentimes there is more logic to a `Debug` impl if it uses `write!` macro, so it tries
to be on the conservative side and not lint in those cases in an attempt to prevent false positives.

This lint also does not look through function calls, so calling a function does not consider fields
used inside of that function as used by the `Debug` impl.

Lastly, it also ignores tuple structs as their `DebugTuple` formatter does not have a `finish_non_exhaustive`
method, as well as enums because their exhaustiveness is already checked by the compiler when matching on the enum,
making it much less likely to accidentally forget to update the `Debug` impl when adding a new variant.

### Example

```
use std::fmt;
struct Foo {
    data: String,
    // implementation detail
    hidden_data: i32
}
impl fmt::Debug for Foo {
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        formatter
            .debug_struct("Foo")
            .field("data", &self.data)
            .finish()
    }
}
```

Use instead:

```
use std::fmt;
struct Foo {
    data: String,
    // implementation detail
    hidden_data: i32
}
impl fmt::Debug for Foo {
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        formatter
            .debug_struct("Foo")
            .field("data", &self.data)
            .finish_non_exhaustive()
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.70.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+missing_fields_in_debug)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/missing_fields_in_debug.rs#L16)

missing\_inline\_in\_public\_items
[¶](#missing_inline_in_public_items) 📋 restriction allow
-------------------------------------------------------------------------------------------

### What it does

It lints if an exported function, method, trait method with default impl,
or trait method impl is not `#[inline]`.

### Why restrict this?

When a function is not marked `#[inline]`, it is not
[a “small” candidate for automatic inlining](https://github.com/rust-lang/rust/pull/116505), and LTO is not in use, then it is not
possible for the function to be inlined into the code of any crate other than the one in
which it is defined. Depending on the role of the function and the relationship of the crates,
this could significantly reduce performance.

Certain types of crates might intend for most of the methods in their public API to be able
to be inlined across crates even when LTO is disabled.
This lint allows those crates to require all exported methods to be `#[inline]` by default, and
then opt out for specific methods where this might not make sense.

### Example

```
pub fn foo() {} // missing #[inline]
fn ok() {} // ok
#[inline] pub fn bar() {} // ok
#[inline(always)] pub fn baz() {} // ok

pub trait Bar {
  fn bar(); // ok
  fn def_bar() {} // missing #[inline]
}

struct Baz;
impl Baz {
    fn private() {} // ok
}

impl Bar for Baz {
  fn bar() {} // ok - Baz is not exported
}

pub struct PubBaz;
impl PubBaz {
    fn private() {} // ok
    pub fn not_private() {} // missing #[inline]
}

impl Bar for PubBaz {
    fn bar() {} // missing #[inline]
    fn def_bar() {} // missing #[inline]
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+missing_inline_in_public_items)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/missing_inline.rs#L8)

missing\_panics\_doc
[¶](#missing_panics_doc) 📋 pedantic allow
--------------------------------------------------------------

### What it does

Checks the doc comments of publicly visible functions that
may panic and warns if there is no `# Panics` section.

### Why is this bad?

Documenting the scenarios in which panicking occurs
can help callers who do not want to panic to avoid those situations.

### Examples

Since the following function may panic it has a `# Panics` section in
its doc comment:

```
/// # Panics
///
/// Will panic if y is 0
pub fn divide_by(x: i32, y: i32) -> i32 {
    if y == 0 {
        panic!("Cannot divide by 0")
    } else {
        x / y
    }
}
```

Individual panics within a function can be ignored with `#[expect]` or
`#[allow]`:

```
pub fn will_not_panic(x: usize) {
    #[expect(clippy::missing_panics_doc, reason = "infallible")]
    let y = NonZeroUsize::new(1).unwrap();

    // If any panics are added in the future the lint will still catch them
}
```

### Configuration

* `check-private-items`: Whether to also run the listed lints on private items.

  (default: `false`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.51.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+missing_panics_doc)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L452)

missing\_safety\_doc
[¶](#missing_safety_doc) 📋 style warn
----------------------------------------------------------

### What it does

Checks for the doc comments of publicly visible
unsafe functions and warns if there is no `# Safety` section.

### Why is this bad?

Unsafe functions should document their safety
preconditions, so that users can be sure they are using them safely.

### Examples

```
/// This function should really be documented
pub unsafe fn start_apocalypse(u: &mut Universe) {
    unimplemented!();
}
```

At least write a line about safety:

```
/// # Safety
///
/// This function should not be called before the horsemen are ready.
pub unsafe fn start_apocalypse(u: &mut Universe) {
    unimplemented!();
}
```

### Configuration

* `check-private-items`: Whether to also run the listed lints on private items.

  (default: `false`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.39.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+missing_safety_doc)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L496)

missing\_spin\_loop
[¶](#missing_spin_loop) 📋 perf warn
-------------------------------------------------------

### What it does

Checks for empty spin loops

### Why is this bad?

The loop body should have something like `thread::park()` or at least
`std::hint::spin_loop()` to avoid needlessly burning cycles and conserve
energy. Perhaps even better use an actual lock, if possible.

### Known problems

This lint doesn’t currently trigger on `while let` or
`loop { match .. { .. } }` loops, which would be considered idiomatic in
combination with e.g. `AtomicBool::compare_exchange_weak`.

### Example

```
use core::sync::atomic::{AtomicBool, Ordering};
let b = AtomicBool::new(true);
// give a ref to `b` to another thread,wait for it to become false
while b.load(Ordering::Acquire) {};
```

Use instead:

```
while b.load(Ordering::Acquire) {
    std::hint::spin_loop()
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.61.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+missing_spin_loop)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L481)

missing\_trait\_methods
[¶](#missing_trait_methods) 📋 restriction allow
-----------------------------------------------------------------------

### What it does

Checks if a provided method is used implicitly by a trait
implementation.

### Why restrict this?

To ensure that a certain implementation implements every method; for example,
a wrapper type where every method should delegate to the corresponding method of
the inner type’s implementation.

This lint should typically be enabled on a specific trait `impl` item
rather than globally.

### Example

```
trait Trait {
    fn required();

    fn provided() {}
}

#[warn(clippy::missing_trait_methods)]
impl Trait for Type {
    fn required() { /* ... */ }
}
```

Use instead:

```
trait Trait {
    fn required();

    fn provided() {}
}

#[warn(clippy::missing_trait_methods)]
impl Trait for Type {
    fn required() { /* ... */ }

    fn provided() { /* ... */ }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.66.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+missing_trait_methods)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/missing_trait_methods.rs#L11)

missing\_transmute\_annotations
[¶](#missing_transmute_annotations) 📋 suspicious warn
-------------------------------------------------------------------------------------

### What it does

Checks if transmute calls have all generics specified.

### Why is this bad?

If not, one or more unexpected types could be used during `transmute()`, potentially leading
to Undefined Behavior or other problems.

This is particularly dangerous in case a seemingly innocent/unrelated change causes type
inference to result in a different type. For example, if `transmute()` is the tail
expression of an `if`-branch, and the `else`-branch type changes, the compiler may silently
infer a different type to be returned by `transmute()`. That is because the compiler is
free to change the inference of a type as long as that inference is technically correct,
regardless of the programmer’s unknown expectation.

Both type-parameters, the input- and the output-type, to any `transmute()` should
be given explicitly: Setting the input-type explicitly avoids confusion about what the
argument’s type actually is. Setting the output-type explicitly avoids type-inference
to infer a technically correct yet unexpected type.

### Example

```
let mut x: i32 = 0;
// Avoid "naked" calls to `transmute()`!
x = std::mem::transmute([1u16, 2u16]);

// `first_answers` is intended to transmute a slice of bool to a slice of u8.
// But the programmer forgot to index the first element of the outer slice,
// so we are actually transmuting from "pointers to slices" instead of
// transmuting from "a slice of bool", causing a nonsensical result.
let the_answers: &[&[bool]] = &[&[true, false, true]];
let first_answers: &[u8] = std::mem::transmute(the_answers);
```

Use instead:

```
let x = std::mem::transmute::<[u16; 2], i32>([1u16, 2u16]);

// The explicit type parameters on `transmute()` makes the intention clear,
// and cause a type-error if the actual types don't match our expectation.
let the_answers: &[&[bool]] = &[&[true, false, true]];
let first_answers: &[u8] = std::mem::transmute::<&[bool], &[u8]>(the_answers[0]);
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.79.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+missing_transmute_annotations)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/transmute/mod.rs#L103)

mistyped\_literal\_suffixes
[¶](#mistyped_literal_suffixes) 📋 correctness deny
------------------------------------------------------------------------------

### What it does

Warns for mistyped suffix in literals

### Why is this bad?

This is most probably a typo

### Known problems

* Does not match on integers too large to fit in the corresponding unsigned type
* Does not match on `_127` since that is a valid grouping for decimal and octal numbers

### Example

```
`2_32` => `2_i32`
`250_8 => `250_u8`
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.30.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mistyped_literal_suffixes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/literal_representation.rs#L79)

mixed\_attributes\_style
[¶](#mixed_attributes_style) 📋 style warn
------------------------------------------------------------------

### What it does

Checks for items that have the same kind of attributes with mixed styles (inner/outer).

### Why is this bad?

Having both style of said attributes makes it more complicated to read code.

### Known problems

This lint currently has false-negatives when mixing same attributes
but they have different path symbols, for example:

```
#[custom_attribute]
pub fn foo() {
    #![my_crate::custom_attribute]
}
```

### Example

```
#[cfg(linux)]
pub fn foo() {
    #![cfg(windows)]
}
```

Use instead:

```
#[cfg(linux)]
#[cfg(windows)]
pub fn foo() {
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.78.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mixed_attributes_style)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/attrs/mod.rs#L270)

mixed\_case\_hex\_literals
[¶](#mixed_case_hex_literals) 📋 style warn
---------------------------------------------------------------------

### What it does

Warns on hexadecimal literals with mixed-case letter
digits.

### Why is this bad?

It looks confusing.

### Example

```
0x1a9BAcD
```

Use instead:

```
0x1A9BACD
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mixed_case_hex_literals)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/misc_early/mod.rs#L38)

mixed\_read\_write\_in\_expression
[¶](#mixed_read_write_in_expression) 📋 restriction allow
-------------------------------------------------------------------------------------------

### What it does

Checks for a read and a write to the same variable where
whether the read occurs before or after the write depends on the evaluation
order of sub-expressions.

### Why restrict this?

While [the evaluation order of sub-expressions](https://doc.rust-lang.org/reference/expressions.html?highlight=subexpression#evaluation-order-of-operands) is fully specified in Rust,
it still may be confusing to read an expression where the evaluation order
affects its behavior.

### Known problems

Code which intentionally depends on the evaluation
order, or which is correct for any evaluation order.

### Example

```
let mut x = 0;

let a = {
    x = 1;
    1
} + x;
// Unclear whether a is 1 or 2.
```

Use instead:

```
let tmp = {
    x = 1;
    1
};
let a = tmp + x;
```

### Past names

* eval\_order\_dependence

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mixed_read_write_in_expression)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/mixed_read_write_in_expression.rs#L38)

mod\_module\_files
[¶](#mod_module_files) 📋 restriction allow
-------------------------------------------------------------

### What it does

Checks that module layout uses only self named module files; bans `mod.rs` files.

### Why restrict this?

Having multiple module layout styles in a project can be confusing.

### Example

```
src/
  stuff/
    stuff_files.rs
    mod.rs
  lib.rs
```

Use instead:

```
src/
  stuff/
    stuff_files.rs
  stuff.rs
  lib.rs
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.57.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mod_module_files)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/module_style.rs#L43)

module\_inception
[¶](#module_inception) 📋 style warn
-----------------------------------------------------

### What it does

Checks for modules that have the same name as their
parent module

### Why is this bad?

A typical beginner mistake is to have `mod foo;` and
again `mod foo { .. }` in `foo.rs`.
The expectation is that items inside the inner `mod foo { .. }` are then
available
through `foo::x`, but they are only available through
`foo::foo::x`.
If this is done on purpose, it would be better to choose a more
representative module name.

### Example

```
// lib.rs
mod foo;
// foo.rs
mod foo {
    ...
}
```

### Configuration

* `allow-private-module-inception`: Whether to allow module inception if it’s not public.

  (default: `false`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+module_inception)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/item_name_repetitions.rs#L47)

module\_name\_repetitions
[¶](#module_name_repetitions) 📋 restriction allow
---------------------------------------------------------------------------

### What it does

Detects public item names that are prefixed or suffixed by the
containing public module’s name.

### Why is this bad?

It requires the user to type the module name twice in each usage,
especially if they choose to import the module rather than its contents.

Lack of such repetition is also the style used in the Rust standard library;
e.g. `io::Error` and `fmt::Error` rather than `io::IoError` and `fmt::FmtError`;
and `array::from_ref` rather than `array::array_from_ref`.

### Known issues

Glob re-exports are ignored; e.g. this will not warn even though it should:

```
pub mod foo {
    mod iteration {
        pub struct FooIter {}
    }
    pub use iteration::*; // creates the path `foo::FooIter`
}
```

### Example

```
mod cake {
    struct BlackForestCake;
}
```

Use instead:

```
mod cake {
    struct BlackForest;
}
```

### Past names

* stutter

### Configuration

* `allow-exact-repetitions`: Whether an item should be allowed to have the same name as its containing module

  (default: `true`)
* `allowed-prefixes`: List of prefixes to allow when determining whether an item’s name ends with the module’s name.
  If the rest of an item’s name is an allowed prefix (e.g. item `ToFoo` or `to_foo` in module `foo`),
  then don’t emit a warning.

#### Example

```
allowed-prefixes = [ "to", "from" ]
```

#### Noteworthy

* By default, the following prefixes are allowed: `to`, `as`, `into`, `from`, `try_into` and `try_from`
* PascalCase variant is included automatically for each snake\_case variant (e.g. if `try_into` is included,
  `TryInto` will also be included)
* Use `".."` as part of the list to indicate that the configured values should be appended to the
  default configuration of Clippy. By default, any configuration will replace the default value

  (default: `["to", "as", "into", "from", "try_into", "try_from"]`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.33.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+module_name_repetitions)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/item_name_repetitions.rs#L78)

modulo\_arithmetic
[¶](#modulo_arithmetic) 📋 restriction allow
--------------------------------------------------------------

### What it does

Checks for modulo arithmetic.

### Why restrict this?

The results of modulo (`%`) operation might differ
depending on the language, when negative numbers are involved.
If you interop with different languages it might be beneficial
to double check all places that use modulo arithmetic.

For example, in Rust `17 % -3 = 2`, but in Python `17 % -3 = -1`.

### Example

```
let x = -17 % 3;
```

### Configuration

* `allow-comparison-to-zero`: Don’t lint when comparing the result of a modulo operation to zero.

  (default: `true`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.42.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+modulo_arithmetic)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L809)

modulo\_one
[¶](#modulo_one) 📋 correctness deny
-----------------------------------------------

### What it does

Checks for getting the remainder of integer division by one or minus
one.

### Why is this bad?

The result for a divisor of one can only ever be zero; for
minus one it can cause panic/overflow (if the left operand is the minimal value of
the respective integer type) or results in zero. No one will write such code
deliberately, unless trying to win an Underhanded Rust Contest. Even for that
contest, it’s probably a bad idea. Use something more underhanded.

### Example

```
let a = x % 1;
let a = x % -1;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+modulo_one)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L831)

multi\_assignments
[¶](#multi_assignments) 📋 suspicious warn
------------------------------------------------------------

### What it does

Checks for nested assignments.

### Why is this bad?

While this is in most cases already a type mismatch,
the result of an assignment being `()` can throw off people coming from languages like python or C,
where such assignments return a copy of the assigned value.

### Example

```
a = b = 42;
```

Use instead:

```
b = 42;
a = b;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.65.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+multi_assignments)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/multi_assignments.rs#L5)

multiple\_bound\_locations
[¶](#multiple_bound_locations) 📋 style warn
----------------------------------------------------------------------

### What it does

Check if a generic is defined both in the bound predicate and in the `where` clause.

### Why is this bad?

It can be confusing for developers when seeing bounds for a generic in multiple places.

### Example

```
fn ty<F: std::fmt::Debug>(a: F)
where
    F: Sized,
{}
```

Use instead:

```
fn ty<F>(a: F)
where
    F: Sized + std::fmt::Debug,
{}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.78.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+multiple_bound_locations)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/multiple_bound_locations.rs#L10)

multiple\_crate\_versions
[¶](#multiple_crate_versions) 📋 cargo allow
---------------------------------------------------------------------

### What it does

Checks to see if multiple versions of a crate are being
used.

### Why is this bad?

This bloats the size of targets, and can lead to
confusing error messages when structs or traits are used interchangeably
between different versions of a crate.

### Known problems

Because this can be caused purely by the dependencies
themselves, it’s not always possible to fix this issue.
In those cases, you can allow that specific crate using
the `allowed-duplicate-crates` configuration option.

### Example

```
[dependencies]
ctrlc = "=3.1.0"
ansi_term = "=0.11.0"
```

### Configuration

* `allowed-duplicate-crates`: A list of crate names to allow duplicates of

  (default: `[]`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+multiple_crate_versions)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/cargo/mod.rs#L93)

multiple\_inherent\_impl
[¶](#multiple_inherent_impl) 📋 restriction allow
-------------------------------------------------------------------------

### What it does

Checks for multiple inherent implementations of a struct

The config option controls the scope in which multiple inherent `impl` blocks for the same
struct are linted, allowing values of `module` (only within the same module), `file`
(within the same file), or `crate` (anywhere in the crate, default).

### Why restrict this?

Splitting the implementation of a type makes the code harder to navigate.

### Example

```
struct X;
impl X {
    fn one() {}
}
impl X {
    fn other() {}
}
```

Could be written:

```
struct X;
impl X {
    fn one() {}
    fn other() {}
}
```

### Configuration

* `inherent-impl-lint-scope`: Sets the scope (“crate”, “file”, or “module”) in which duplicate inherent `impl` blocks for the same type are linted.

  (default: `"crate"`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+multiple_inherent_impl)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/inherent_impl.rs#L12)

multiple\_unsafe\_ops\_per\_block
[¶](#multiple_unsafe_ops_per_block) 📋 restriction allow
-----------------------------------------------------------------------------------------

### What it does

Checks for `unsafe` blocks that contain more than one unsafe operation.

### Why restrict this?

Combined with `undocumented_unsafe_blocks`,
this lint ensures that each unsafe operation must be independently justified.
Combined with `unused_unsafe`, this lint also ensures
elimination of unnecessary unsafe blocks through refactoring.

### Example

```
/// Reads a `char` from the given pointer.
///
/// # Safety
///
/// `ptr` must point to four consecutive, initialized bytes which
/// form a valid `char` when interpreted in the native byte order.
fn read_char(ptr: *const u8) -> char {
    // SAFETY: The caller has guaranteed that the value pointed
    // to by `bytes` is a valid `char`.
    unsafe { char::from_u32_unchecked(*ptr.cast::<u32>()) }
}
```

Use instead:

```
/// Reads a `char` from the given pointer.
///
/// # Safety
///
/// - `ptr` must be 4-byte aligned, point to four consecutive
///   initialized bytes, and be valid for reads of 4 bytes.
/// - The bytes pointed to by `ptr` must represent a valid
///   `char` when interpreted in the native byte order.
fn read_char(ptr: *const u8) -> char {
    // SAFETY: `ptr` is 4-byte aligned, points to four consecutive
    // initialized bytes, and is valid for reads of 4 bytes.
    let int_value = unsafe { *ptr.cast::<u32>() };

    // SAFETY: The caller has guaranteed that the four bytes
    // pointed to by `bytes` represent a valid `char`.
    unsafe { char::from_u32_unchecked(int_value) }
}
```

### Notes

* Unsafe operations only count towards the total for the innermost
  enclosing `unsafe` block.
* Each call to a macro expanding to unsafe operations count for one
  unsafe operation.
* Taking a raw pointer to a union field is always safe and will
  not be considered unsafe by this lint, even when linting code written
  with a specified Rust version of 1.91 or earlier (which required
  using an `unsafe` block).

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.69.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+multiple_unsafe_ops_per_block)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/multiple_unsafe_ops_per_block.rs#L14)

must\_use\_candidate
[¶](#must_use_candidate) 📋 pedantic allow
--------------------------------------------------------------

### What it does

Checks for public functions that have no
`#[must_use]` attribute, but return something not already marked
must-use, have no mutable arg and mutate no statics.

### Why is this bad?

Not bad at all, this lint just shows places where
you could add the attribute.

### Known problems

The lint only checks the arguments for mutable
types without looking if they are actually changed. On the other hand,
it also ignores a broad range of potentially interesting side effects,
because we cannot decide whether the programmer intends the function to
be called for the side effect or the result. Expect many false
positives. At least we don’t lint if the result type is unit or already
`#[must_use]`.

### Examples

```
// this could be annotated with `#[must_use]`.
pub fn id<T>(t: T) -> T { t }
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.40.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+must_use_candidate)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/functions/mod.rs#L146)

must\_use\_unit
[¶](#must_use_unit) 📋 style warn
------------------------------------------------

### What it does

Checks for a `#[must_use]` attribute on
unit-returning functions and methods.

### Why is this bad?

Unit values are useless. The attribute is likely
a remnant of a refactoring that removed the return type.

### Examples

```
#[must_use]
fn useless() { }
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.40.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+must_use_unit)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/functions/mod.rs#L176)

mut\_from\_ref
[¶](#mut_from_ref) 📋 correctness deny
----------------------------------------------------

### What it does

This lint checks for functions that take immutable references and return
mutable ones. This will not trigger if no unsafe code exists as there
are multiple safe functions which will do this transformation

To be on the conservative side, if there’s at least one mutable
reference with the output lifetime, this lint will not trigger.

### Why is this bad?

Creating a mutable reference which can be repeatably derived from an
immutable reference is unsound as it allows creating multiple live
mutable references to the same object.

This [error](https://github.com/rust-lang/rust/issues/39465) actually
lead to an interim Rust release 1.15.1.

### Known problems

This pattern is used by memory allocators to allow allocating multiple
objects while returning mutable references to each one. So long as
different mutable references are returned each time such a function may
be safe.

### Example

```
fn foo(&Foo) -> &mut Bar { .. }
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mut_from_ref)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/ptr/mod.rs#L39)

mut\_mut
[¶](#mut_mut) 📋 pedantic allow
---------------------------------------

### What it does

Checks for instances of `mut mut` references.

### Why is this bad?

This is usually just a typo or a misunderstanding of how references work.

### Example

```
let x = &mut &mut 1;

let mut x = &mut 1;
let y = &mut x;

fn foo(x: &mut &mut u32) {}
```

Use instead

```
let x = &mut 1;

let mut x = &mut 1;
let y = &mut *x; // reborrow

fn foo(x: &mut u32) {}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mut_mut)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/mut_mut.rs#L9)

mut\_mutex\_lock
[¶](#mut_mutex_lock) 📋 style warn
--------------------------------------------------

### What it does

Checks for `&mut Mutex::lock` calls

### Why is this bad?

`Mutex::lock` is less efficient than
calling `Mutex::get_mut`. In addition you also have a statically
guarantee that the mutex isn’t locked, instead of just a runtime
guarantee.

### Example

```
use std::sync::{Arc, Mutex};

let mut value_rc = Arc::new(Mutex::new(42_u8));
let value_mutex = Arc::get_mut(&mut value_rc).unwrap();

let mut value = value_mutex.lock().unwrap();
*value += 1;
```

Use instead:

```
use std::sync::{Arc, Mutex};

let mut value_rc = Arc::new(Mutex::new(42_u8));
let value_mutex = Arc::get_mut(&mut value_rc).unwrap();

let value = value_mutex.get_mut().unwrap();
*value += 1;
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mut_mutex_lock)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2517)

mut\_range\_bound
[¶](#mut_range_bound) 📋 suspicious warn
---------------------------------------------------------

### What it does

Checks for loops with a range bound that is a mutable variable.

### Why is this bad?

One might think that modifying the mutable variable changes the loop bounds. It doesn’t.

### Known problems

False positive when mutation is followed by a `break`, but the `break` is not immediately
after the mutation:

```
let mut x = 5;
for _ in 0..x {
    x += 1; // x is a range bound that is mutated
    ..; // some other expression
    break; // leaves the loop, so mutation is not an issue
}
```

False positive on nested loops ([#6072](https://github.com/rust-lang/rust-clippy/issues/6072))

### Example

```
let mut foo = 42;
for i in 0..foo {
    foo -= 1;
    println!("{i}"); // prints numbers from 0 to 41, not 0 to 21
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mut_range_bound)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L517)

mutable\_key\_type
[¶](#mutable_key_type) 📋 suspicious warn
-----------------------------------------------------------

### What it does

Checks for sets/maps with mutable key types.

### Why is this bad?

All of `HashMap`, `HashSet`, `BTreeMap` and
`BtreeSet` rely on either the hash or the order of keys be unchanging,
so having types with interior mutability is a bad idea.

### Known problems

#### False Positives

It’s correct to use a struct that contains interior mutability as a key when its
implementation of `Hash` or `Ord` doesn’t access any of the interior mutable types.
However, this lint is unable to recognize this, so it will often cause false positives in
these cases.

#### False Negatives

This lint does not follow raw pointers (`*const T` or `*mut T`) as `Hash` and `Ord`
apply only to the **address** of the contained value. This can cause false negatives for
custom collections that use raw pointers internally.

### Example

```
use std::cmp::{PartialEq, Eq};
use std::collections::HashSet;
use std::hash::{Hash, Hasher};
use std::sync::atomic::AtomicUsize;

struct Bad(AtomicUsize);
impl PartialEq for Bad {
    fn eq(&self, rhs: &Self) -> bool {
         ..
    }
}

impl Eq for Bad {}

impl Hash for Bad {
    fn hash<H: Hasher>(&self, h: &mut H) {
        ..
    }
}

fn main() {
    let _: HashSet<Bad> = HashSet::new();
}
```

### Configuration

* `ignore-interior-mutability`: A list of paths to types that should be treated as if they do not contain interior mutability

  (default: `["bytes::Bytes"]`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.42.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mutable_key_type)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/mut_key.rs#L13)

mutex\_atomic
[¶](#mutex_atomic) 📋 restriction allow
----------------------------------------------------

### What it does

Checks for usage of `Mutex<X>` where an atomic will do.

### Why restrict this?

Using a mutex just to make access to a plain bool or
reference sequential is shooting flies with cannons.
`std::sync::atomic::AtomicBool` and `std::sync::atomic::AtomicPtr` are leaner and
faster.

On the other hand, `Mutex`es are, in general, easier to
verify correctness. An atomic does not behave the same as
an equivalent mutex. See [this issue](https://github.com/rust-lang/rust-clippy/issues/4295)’s
commentary for more details.

### Known problems

* This lint cannot detect if the mutex is actually used
  for waiting before a critical section.
* This lint has a false positive that warns without considering the case
  where `Mutex` is used together with `Condvar`.

### Example

```
let x = Mutex::new(&y);
```

Use instead:

```
let x = AtomicBool::new(y);
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mutex_atomic)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/mutex_atomic.rs#L13)

mutex\_integer
[¶](#mutex_integer) 📋 restriction allow
------------------------------------------------------

### What it does

Checks for usage of `Mutex<X>` where `X` is an integral
type.

### Why restrict this?

Using a mutex just to make access to a plain integer
sequential is
shooting flies with cannons. `std::sync::atomic::AtomicUsize` is leaner and faster.

On the other hand, `Mutex`es are, in general, easier to
verify correctness. An atomic does not behave the same as
an equivalent mutex. See [this issue](https://github.com/rust-lang/rust-clippy/issues/4295)’s
commentary for more details.

### Known problems

* This lint cannot detect if the mutex is actually used
  for waiting before a critical section.
* This lint has a false positive that warns without considering the case
  where `Mutex` is used together with `Condvar`.
* This lint suggest using `AtomicU64` instead of `Mutex<u64>`, but
  `AtomicU64` is not available on some 32-bit platforms.

### Example

```
let x = Mutex::new(0usize);
```

Use instead:

```
let x = AtomicUsize::new(0usize);
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+mutex_integer)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/mutex_atomic.rs#L53)

naive\_bytecount
[¶](#naive_bytecount) 📋 pedantic allow
-------------------------------------------------------

### What it does

Checks for naive byte counts

### Why is this bad?

The [`bytecount`](https://crates.io/crates/bytecount)
crate has methods to count your bytes faster, especially for large slices.

### Known problems

If you have predominantly small slices, the
`bytecount::count(..)` method may actually be slower. However, if you can
ensure that less than 2³²-1 matches arise, the `naive_count_32(..)` can be
faster in those cases.

### Example

```
let count = vec.iter().filter(|x| **x == 0u8).count();
```

Use instead:

```
let count = bytecount::count(&vec, 0u8);
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+naive_bytecount)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2553)

needless\_arbitrary\_self\_type
[¶](#needless_arbitrary_self_type) 📋 complexity warn
------------------------------------------------------------------------------------

### What it does

The lint checks for `self` in fn parameters that
specify the `Self`-type explicitly

### Why is this bad?

Increases the amount and decreases the readability of code

### Example

```
enum ValType {
    I32,
    I64,
    F32,
    F64,
}

impl ValType {
    pub fn bytes(self: Self) -> usize {
        match self {
            Self::I32 | Self::F32 => 4,
            Self::I64 | Self::F64 => 8,
        }
    }
}
```

Could be rewritten as

```
enum ValType {
    I32,
    I64,
    F32,
    F64,
}

impl ValType {
    pub fn bytes(self) -> usize {
        match self {
            Self::I32 | Self::F32 => 4,
            Self::I64 | Self::F64 => 8,
        }
    }
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.47.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_arbitrary_self_type)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/needless_arbitrary_self_type.rs#L8)

needless\_as\_bytes
[¶](#needless_as_bytes) 📋 complexity warn
-------------------------------------------------------------

### What it does

It detects useless calls to `str::as_bytes()` before calling `len()` or `is_empty()`.

### Why is this bad?

The `len()` and `is_empty()` methods are also directly available on strings, and they
return identical results. In particular, `len()` on a string returns the number of
bytes.

### Example

```
let len = "some string".as_bytes().len();
let b = "some string".as_bytes().is_empty();
```

Use instead:

```
let len = "some string".len();
let b = "some string".is_empty();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.84.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_as_bytes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2584)

needless\_bitwise\_bool
[¶](#needless_bitwise_bool) 📋 pedantic allow
--------------------------------------------------------------------

### What it does

Checks for usage of bitwise and/or operators between booleans, where performance may be improved by using
a lazy and.

### Why is this bad?

The bitwise operators do not support short-circuiting, so it may hinder code performance.
Additionally, boolean logic “masked” as bitwise logic is not caught by lints like `unnecessary_fold`

### Known problems

This lint evaluates only when the right side is determined to have no side effects. At this time, that
determination is quite conservative.

### Example

```
let (x,y) = (true, false);
if x & !y {} // where both x and y are booleans
```

Use instead:

```
let (x,y) = (true, false);
if x && !y {}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.54.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_bitwise_bool)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L855)

needless\_bool
[¶](#needless_bool) 📋 complexity warn
----------------------------------------------------

### What it does

Checks for expressions of the form `if c { true } else { false }` (or vice versa) and suggests using the condition directly.

This also covers the early-return guard form, where a condition returns a
tuple-like based on it.

### Why is this bad?

Redundant code.

### Known problems

Maybe false positives: Sometimes, the two branches are
painstakingly documented (which we, of course, do not detect), so they *may*
have some value. Even then, the documentation can be rewritten to match the
shorter code.

### Example

```
if x {
    false
} else {
    true
}
```

Use instead:

```
!x
```

Or, for the early-return guard form:

```
if c {
    return Ok(true);
}
Ok(false)
```

Use instead:

```
Ok(c)
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_bool)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/needless_bool.rs#L16)

needless\_bool\_assign
[¶](#needless_bool_assign) 📋 complexity warn
-------------------------------------------------------------------

### What it does

Checks for expressions of the form `if c { x = true } else { x = false }`
(or vice versa) and suggest assigning the variable directly from the
condition.

### Why is this bad?

Redundant code.

### Example

```
if must_keep(x, y) {
    skip = false;
} else {
    skip = true;
}
```

Use instead:

```
skip = !must_keep(x, y);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.71.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_bool_assign)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/needless_bool.rs#L73)

needless\_borrow
[¶](#needless_borrow) 📋 style warn
---------------------------------------------------

### What it does

Checks for address of operations (`&`) that are going to
be dereferenced immediately by the compiler.

### Why is this bad?

Suggests that the receiver of the expression borrows
the expression.

### Known problems

The lint cannot tell when the implementation of a trait
for `&T` and `T` do different things. Removing a borrow
in such a case can change the semantics of the code.

### Example

```
fn fun(_a: &i32) {}

let x: &i32 = &&&&&&5;
fun(&x);
```

Use instead:

```
let x: &i32 = &5;
fun(x);
```

### Past names

* ref\_in\_deref

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_borrow)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/dereference.rs#L84)

needless\_borrowed\_reference
[¶](#needless_borrowed_reference) 📋 complexity warn
---------------------------------------------------------------------------------

### What it does

Checks for bindings that needlessly destructure a reference and borrow the inner
value with `&ref`.

### Why is this bad?

This pattern has no effect in almost all cases.

### Example

```
let mut v = Vec::<String>::new();
v.iter_mut().filter(|&ref a| a.is_empty());

if let &[ref first, ref second] = v.as_slice() {}
```

Use instead:

```
let mut v = Vec::<String>::new();
v.iter_mut().filter(|a| a.is_empty());

if let [first, second] = v.as_slice() {}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_borrowed_reference)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/needless_borrowed_ref.rs#L6)

needless\_borrows\_for\_generic\_args
[¶](#needless_borrows_for_generic_args) 📋 style warn
------------------------------------------------------------------------------------------

### What it does

Checks for borrow operations (`&`) that are used as a generic argument to a
function when the borrowed value could be used.

### Why is this bad?

Suggests that the receiver of the expression borrows
the expression.

### Known problems

The lint cannot tell when the implementation of a trait
for `&T` and `T` do different things. Removing a borrow
in such a case can change the semantics of the code.

### Example

```
fn f(_: impl AsRef<str>) {}

let x = "foo";
f(&x);
```

Use instead:

```
fn f(_: impl AsRef<str>) {}

let x = "foo";
f(x);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.74.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_borrows_for_generic_args)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/needless_borrows_for_generic_args.rs#L24)

needless\_character\_iteration
[¶](#needless_character_iteration) 📋 suspicious warn
-----------------------------------------------------------------------------------

### What it does

Checks if an iterator is used to check if a string is ascii.

### Why is this bad?

The `str` type already implements the `is_ascii` method.

### Example

```
"foo".chars().all(|c| c.is_ascii());
```

Use instead:

```
"foo".is_ascii();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.81.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_character_iteration)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2609)

needless\_collect
[¶](#needless_collect) 📋 nursery allow
--------------------------------------------------------

### What it does

Checks for functions collecting an iterator when collect
is not needed.

### Why is this bad?

`collect` causes the allocation of a new data structure,
when this allocation may not be needed.

### Example

```
let len = iterator.collect::<Vec<_>>().len();
```

Use instead:

```
let len = iterator.count();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.30.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_collect)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2630)

needless\_continue
[¶](#needless_continue) 📋 pedantic allow
-----------------------------------------------------------

### What it does

The lint checks for `if`-statements appearing in loops
that contain a `continue` statement in either their main blocks or their
`else`-blocks, when omitting the `else`-block possibly with some
rearrangement of code can make the code easier to understand.
The lint also checks if the last statement in the loop is a `continue`

### Why is this bad?

Having explicit `else` blocks for `if` statements
containing `continue` in their THEN branch adds unnecessary branching and
nesting to the code. Having an else block containing just `continue` can
also be better written by grouping the statements following the whole `if`
statement within the THEN block and omitting the else block completely.

### Example

```
while condition() {
    update_condition();
    if x {
        // ...
    } else {
        continue;
    }
    println!("Hello, world");
}
```

Could be rewritten as

```
while condition() {
    update_condition();
    if x {
        // ...
        println!("Hello, world");
    }
}
```

As another example, the following code

```
loop {
    if waiting() {
        continue;
    } else {
        // Do something useful
    }
    # break;
}
```

Could be rewritten as

```
loop {
    if waiting() {
        continue;
    }
    // Do something useful
    # break;
}
```

```
fn foo() -> ErrorKind { ErrorKind::NotFound }
for _ in 0..10 {
    match foo() {
        ErrorKind::NotFound => {
            eprintln!("not found");
            continue
        }
        ErrorKind::TimedOut => {
            eprintln!("timeout");
            continue
        }
        _ => {
            eprintln!("other error");
            continue
        }
    }
}
```

Could be rewritten as

```
fn foo() -> ErrorKind { ErrorKind::NotFound }
for _ in 0..10 {
    match foo() {
        ErrorKind::NotFound => {
            eprintln!("not found");
        }
        ErrorKind::TimedOut => {
            eprintln!("timeout");
        }
        _ => {
            eprintln!("other error");
        }
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_continue)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/needless_continue.rs#L10)

needless\_doctest\_main
[¶](#needless_doctest_main) 📋 style warn
----------------------------------------------------------------

### What it does

Checks for `fn main() { .. }` in doctests

### Why is this bad?

The test can be shorter (and likely more readable)
if the `fn main()` is left implicit.

### Examples

```
/// An example of a doctest with a `main()` function
///
/// # Examples
///
/// ```
/// fn main() {
///     // this needs not be in an `fn`
/// }
/// ```
fn needless_main() {
    unimplemented!();
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.40.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_doctest_main)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L531)

needless\_else
[¶](#needless_else) 📋 style warn
-----------------------------------------------

### What it does

Checks for empty `else` branches.

### Why is this bad?

An empty else branch does nothing and can be removed.

### Example

```
if check() {
    println!("Check successful!");
} else {
}
```

Use instead:

```
if check() {
    println!("Check successful!");
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_else)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/needless_else.rs#L7)

needless\_for\_each
[¶](#needless_for_each) 📋 pedantic allow
------------------------------------------------------------

### What it does

Checks for usage of `for_each` that would be more simply written as a
`for` loop.

### Why is this bad?

`for_each` may be used after applying iterator transformers like
`filter` for better readability and performance. It may also be used to fit a simple
operation on one line.
But when none of these apply, a simple `for` loop is more idiomatic.

### Example

```
let v = vec![0, 1, 2];
v.iter().for_each(|elem| {
    println!("{elem}");
})
```

Use instead:

```
let v = vec![0, 1, 2];
for elem in &v {
    println!("{elem}");
}
```

### Known Problems

When doing things such as:

```
let v = vec![0, 1, 2];
v.iter().for_each(|elem| unsafe {
    libc::printf(c"%d\n".as_ptr(), elem);
});
```

This lint will not trigger.

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.53.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_for_each)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/needless_for_each.rs#L13)

needless\_ifs
[¶](#needless_ifs) 📋 complexity warn
--------------------------------------------------

### What it does

Checks for empty `if` branches with no else branch.

### Why is this bad?

It can be entirely omitted, and often the condition too.

### Known issues

This will usually only suggest to remove the `if` statement, not the condition. Other lints
such as `no_effect` will take care of removing the condition if it’s unnecessary.

### Example

```
if really_expensive_condition(&i) {}
if really_expensive_condition_with_side_effects(&mut i) {}
```

Use instead:

```
// <omitted>
really_expensive_condition_with_side_effects(&mut i);
```

### Past names

* needless\_if

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_ifs)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/needless_ifs.rs#L9)

needless\_late\_init
[¶](#needless_late_init) 📋 style warn
----------------------------------------------------------

### What it does

Checks for late initializations that can be replaced by a `let` statement
with an initializer.

### Why is this bad?

Assigning in the `let` statement is less repetitive.

### Example

```
let a;
a = 1;

let b;
match 3 {
    0 => b = "zero",
    1 => b = "one",
    _ => b = "many",
}

let c;
if true {
    c = 1;
} else {
    c = -1;
}
```

Use instead:

```
let a = 1;

let b = match 3 {
    0 => "zero",
    1 => "one",
    _ => "many",
};

let c = if true {
    1
} else {
    -1
};
```

### Configuration

* `check-grouped-late-init`: Whether to check for grouped late initializations from multiple `let` statements.

#### Example

```
let a;
let b;
if true {
    a = 1;
    b = 2;
} else {
    a = 3;
    b = 4;
}
```

Use instead:

```
let (a, b) = if true {
    (1, 2)
} else {
    (3, 4)
};
```

(default: `true`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.59.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_late_init)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/needless_late_init.rs#L17)

needless\_lifetimes
[¶](#needless_lifetimes) 📋 complexity warn
--------------------------------------------------------------

### What it does

Checks for lifetime annotations which can be removed by
relying on lifetime elision.

### Why is this bad?

The additional lifetimes make the code look more
complicated, while there is nothing out of the ordinary going on. Removing
them leads to more readable code.

### Known problems

This lint ignores functions with `where` clauses that reference
lifetimes to prevent false positives.

### Example

```
// Unnecessary lifetime annotations
fn in_and_out<'a>(x: &'a u8, y: u8) -> &'a u8 {
    x
}
```

Use instead:

```
fn elided(x: &u8, y: u8) -> &u8 {
    x
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_lifetimes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/lifetimes.rs#L92)

needless\_match
[¶](#needless_match) 📋 complexity warn
------------------------------------------------------

### What it does

Checks for unnecessary `match` or match-like `if let` returns for `Option` and `Result`
when function signatures are the same.

### Why is this bad?

This `match` block does nothing and might not be what the coder intended.

### Example

```
fn foo() -> Result<(), i32> {
    match result {
        Ok(val) => Ok(val),
        Err(err) => Err(err),
    }
}

fn bar() -> Option<i32> {
    if let Some(val) = option {
        Some(val)
    } else {
        None
    }
}
```

Could be replaced as

```
fn foo() -> Result<(), i32> {
    result
}

fn bar() -> Option<i32> {
    option
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.61.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_match)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L591)

needless\_maybe\_sized
[¶](#needless_maybe_sized) 📋 suspicious warn
-------------------------------------------------------------------

### What it does

Lints `?Sized` bounds applied to type parameters that cannot be unsized

### Why is this bad?

The `?Sized` bound is misleading because it cannot be satisfied by an
unsized type

### Example

```
// `T` cannot be unsized because `Clone` requires it to be `Sized`
fn f<T: Clone + ?Sized>(t: &T) {}
```

Use instead:

```
fn f<T: Clone>(t: &T) {}

// or choose alternative bounds for `T` so that it can be unsized
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.81.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_maybe_sized)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/needless_maybe_sized.rs#L10)

needless\_nonzero\_get
[¶](#needless_nonzero_get) 📋 complexity warn
-------------------------------------------------------------------

### What it does

Checks for `NonZero::get` calls that are immediately followed by a method or operator
which `NonZero` provides itself, with the same return type.

### Why is this bad?

The `get` call adds nothing but noise, as the method could be called on the
`NonZero` value directly.

### Example

```
let _ = nz.get().leading_zeros();
```

Use instead:

```
let _ = nz.leading_zeros();
```

The lint also handles division and remainder operators:

```
let _ = 4 / nz.get();
```

Use instead:

```
let _ = 4 / nz;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.99.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_nonzero_get)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/needless_nonzero_get.rs#L13)

needless\_option\_as\_deref
[¶](#needless_option_as_deref) 📋 complexity warn
----------------------------------------------------------------------------

### What it does

Checks for no-op uses of `Option::{as_deref, as_deref_mut}`,
for example, `Option<&T>::as_deref()` returns the same type.

### Why is this bad?

Redundant code and improving readability.

### Example

```
let a = Some(&1);
let b = a.as_deref(); // goes from Option<&i32> to Option<&i32>
```

Use instead:

```
let a = Some(&1);
let b = a;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.57.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_option_as_deref)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2655)

needless\_option\_take
[¶](#needless_option_take) 📋 complexity warn
-------------------------------------------------------------------

### What it does

Checks for calling `take` function after `as_ref`.

### Why is this bad?

Redundant code. `take` writes `None` to its argument.
In this case the modification is useless as it’s a temporary that cannot be read from afterwards.

### Example

```
let x = Some(3);
x.as_ref().take();
```

Use instead:

```
let x = Some(3);
x.as_ref();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.62.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_option_take)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2680)

needless\_parens\_on\_range\_literals
[¶](#needless_parens_on_range_literals) 📋 style warn
------------------------------------------------------------------------------------------

### What it does

The lint checks for parenthesis on literals in range statements that are
superfluous.

### Why is this bad?

Having superfluous parenthesis makes the code less readable
overhead when reading.

### Example

```
for i in (0)..10 {
  println!("{i}");
}
```

Use instead:

```
for i in 0..10 {
  println!("{i}");
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.63.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_parens_on_range_literals)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/needless_parens_on_range_literals.rs#L10)

needless\_pass\_by\_ref\_mut
[¶](#needless_pass_by_ref_mut) 📋 nursery allow
---------------------------------------------------------------------------

### What it does

Check if a `&mut` function argument is actually used mutably.

Be careful if the function is publicly reexported as it would break compatibility with
users of this function, when the users pass this function as an argument.

### Why is this bad?

Less `mut` means less fights with the borrow checker. It can also lead to more
opportunities for parallelization.

### Example

```
fn foo(y: &mut i32) -> i32 {
    12 + *y
}
```

Use instead:

```
fn foo(y: &i32) -> i32 {
    12 + *y
}
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_pass_by_ref_mut)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/needless_pass_by_ref_mut.rs#L23)

needless\_pass\_by\_value
[¶](#needless_pass_by_value) 📋 pedantic allow
-----------------------------------------------------------------------

### What it does

Checks for functions taking arguments by value, but not
consuming them in its
body.

### Why is this bad?

Taking arguments by reference is more flexible and can
sometimes avoid
unnecessary allocations.

### Known problems

* This lint suggests taking an argument by reference,
  however sometimes it is better to let users decide the argument type
  (by using `Borrow` trait, for example), depending on how the function is used.

### Example

```
fn foo(v: Vec<i32>) {
    assert_eq!(v.len(), 42);
}
```

should be

```
fn foo(v: &[i32]) {
    assert_eq!(v.len(), 42);
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_pass_by_value)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/needless_pass_by_value.rs#L28)

needless\_pub\_self
[¶](#needless_pub_self) 📋 style warn
--------------------------------------------------------

### What it does

Checks for usage of `pub(self)` and `pub(in self)`.

### Why is this bad?

It’s unnecessary, omitting the `pub` entirely will give the same results.

### Example

```
pub(self) type OptBox<T> = Option<Box<T>>;
```

Use instead:

```
type OptBox<T> = Option<Box<T>>;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_pub_self)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/visibility.rs#L9)

needless\_question\_mark
[¶](#needless_question_mark) 📋 complexity warn
-----------------------------------------------------------------------

### What it does

Suggests replacing `Ok(x?)` or `Some(x?)` with `x` in return positions where the `?` operator
is not needed to convert the type of `x`.

### Why is this bad?

There’s no reason to use `?` to short-circuit when execution of the body will end there anyway.

### Example

```
fn f(s: &str) -> Option<usize> {
    Some(s.find('x')?)
}

fn g(s: &str) -> Result<usize, ParseIntError> {
    Ok(s.parse()?)
}
```

Use instead:

```
fn f(s: &str) -> Option<usize> {
    s.find('x')
}

fn g(s: &str) -> Result<usize, ParseIntError> {
    s.parse()
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.51.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_question_mark)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/needless_question_mark.rs#L9)

needless\_range\_loop
[¶](#needless_range_loop) 📋 style warn
------------------------------------------------------------

### What it does

Checks for looping over the range of `0..len` of some
collection just to get the values by index.

### Why is this bad?

Just iterating the collection itself makes the intent
more clear and is probably faster because it eliminates
the bounds check that is done when indexing.

### Example

```
let vec = vec!['a', 'b', 'c'];
for i in 0..vec.len() {
    println!("{}", vec[i]);
}
```

Use instead:

```
let vec = vec!['a', 'b', 'c'];
for i in vec {
    println!("{}", i);
}
```

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_range_loop)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L553)

needless\_raw\_string\_hashes
[¶](#needless_raw_string_hashes) 📋 pedantic allow
-------------------------------------------------------------------------------

### What it does

Checks for raw string literals with an unnecessary amount of hashes around them.

### Why is this bad?

It’s just unnecessary, and makes it look like there’s more escaping needed than is actually
necessary.

### Example

```
let r = r###"Hello, "world"!"###;
```

Use instead:

```
let r = r#"Hello, "world"!"#;
```

### Configuration

* `allow-one-hash-in-raw-strings`: Whether to allow `r#""#` when `r""` can be used

  (default: `false`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_raw_string_hashes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/raw_strings.rs#L12)

needless\_raw\_strings
[¶](#needless_raw_strings) 📋 restriction allow
---------------------------------------------------------------------

### What it does

Checks for raw string literals where a string literal can be used instead.

### Why restrict this?

For consistent style by using simpler string literals whenever possible.

However, there are many cases where using a raw string literal is more
idiomatic than a string literal, so it’s opt-in.

### Example

```
let r = r"Hello, world!";
```

Use instead:

```
let r = "Hello, world!";
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_raw_strings)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/raw_strings.rs#L34)

needless\_return
[¶](#needless_return) 📋 style warn
---------------------------------------------------

### What it does

Checks for return statements at the end of a block.

### Why is this bad?

Removing the `return` and semicolon will make the code
more rusty.

### Example

```
fn foo(x: usize) -> usize {
    return x;
}
```

simplify to

```
fn foo(x: usize) -> usize {
    x
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_return)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/returns/mod.rs#L45)

needless\_return\_with\_question\_mark
[¶](#needless_return_with_question_mark) 📋 style warn
--------------------------------------------------------------------------------------------

### What it does

Checks for return statements on `Err` paired with the `?` operator.

### Why is this bad?

The `return` is unnecessary.

Returns may be used to add attributes to the return expression. Return
statements with attributes are therefore be accepted by this lint.

### Example

```
fn foo(x: usize) -> Result<(), Box<dyn Error>> {
    if x == 0 {
        return Err(...)?;
    }
    Ok(())
}
```

simplify to

```
fn foo(x: usize) -> Result<(), Box<dyn Error>> {
    if x == 0 {
        Err(...)?;
    }
    Ok(())
}
```

if paired with `try_err`, use instead:

```
fn foo(x: usize) -> Result<(), Box<dyn Error>> {
    if x == 0 {
        return Err(...);
    }
    Ok(())
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_return_with_question_mark)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/returns/mod.rs#L74)

needless\_splitn
[¶](#needless_splitn) 📋 complexity warn
--------------------------------------------------------

### What it does

Checks for usage of `str::splitn` (or `str::rsplitn`) where using `str::split` would be the same.

### Why is this bad?

The function `split` is simpler and there is no performance difference in these cases, considering
that both functions return a lazy iterator.

### Example

```
let str = "key=value=add";
let _ = str.splitn(3, '=').next().unwrap();
```

Use instead:

```
let str = "key=value=add";
let _ = str.split('=').next().unwrap();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.59.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_splitn)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2704)

needless\_type\_cast
[¶](#needless_type_cast) 📋 nursery allow
-------------------------------------------------------------

### What it does

Checks for bindings (constants, statics, or let bindings) that are defined
with one numeric type but are consistently cast to a different type in all usages.

### Why is this bad?

If a binding is always cast to a different type when used, it would be clearer
and more efficient to define it with the target type from the start.

### Example

```
const SIZE: u16 = 15;
let arr: [u8; SIZE as usize] = [0; SIZE as usize];
```

Use instead:

```
const SIZE: usize = 15;
let arr: [u8; SIZE] = [0; SIZE];
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.94.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_type_cast)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L673)

needless\_update
[¶](#needless_update) 📋 complexity warn
--------------------------------------------------------

### What it does

Checks for needlessly including a base struct on update
when all fields are changed anyway.

This lint is not applied to structs marked with
[non\_exhaustive](https://doc.rust-lang.org/reference/attributes/type_system.html).

### Why is this bad?

This will cost resources (because the base has to be
somewhere), and make the code less readable.

### Example

```
Point {
    x: 1,
    y: 1,
    z: 1,
    ..zero_point
};
```

Use instead:

```
Point {
    x: 1,
    y: 1,
    z: 1
};
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+needless_update)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/needless_update.rs#L6)

neg\_cmp\_op\_on\_partial\_ord
[¶](#neg_cmp_op_on_partial_ord) 📋 complexity warn
--------------------------------------------------------------------------------

### What it does

Checks for the usage of negated comparison operators on types which only implement
`PartialOrd` (e.g., `f64`).

### Why is this bad?

These operators make it easy to forget that the underlying types actually allow not only three
potential Orderings (Less, Equal, Greater) but also a fourth one (Uncomparable). This is
especially easy to miss if the operator based comparison result is negated.

### Example

```
let a = 1.0;
let b = f64::NAN;

let not_less_or_equal = !(a <= b);
```

Use instead:

```
use std::cmp::Ordering;

let _not_less_or_equal = match a.partial_cmp(&b) {
    None | Some(Ordering::Greater) => true,
    _ => false,
};
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+neg_cmp_op_on_partial_ord)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/neg_cmp_op_on_partial_ord.rs#L7)

neg\_multiply
[¶](#neg_multiply) 📋 style warn
---------------------------------------------

### What it does

Checks for multiplication by -1 as a form of negation.

### Why is this bad?

It’s more readable to just negate.

### Example

```
let a = x * -1;
```

Use instead:

```
let a = -x;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+neg_multiply)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/neg_multiply.rs#L11)

negative\_feature\_names
[¶](#negative_feature_names) 📋 cargo allow
-------------------------------------------------------------------

### What it does

Checks for negative feature names with prefix `no-` or `not-`

### Why is this bad?

Features are supposed to be additive, and negatively-named features violate it.

### Example

```
[features]
default = []
no-abc = []
not-def = []
```

Use instead:

```
[features]
default = ["abc", "def"]
abc = []
def = []
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.57.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+negative_feature_names)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/cargo/mod.rs#L122)

never\_loop
[¶](#never_loop) 📋 correctness deny
-----------------------------------------------

### What it does

Checks for loops that will always `break`, `return` or
`continue` an outer loop.

### Why is this bad?

This loop never loops, all it does is obfuscating the
code.

### Example

```
loop {
    ..;
    break;
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+never_loop)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L584)

new\_ret\_no\_self
[¶](#new_ret_no_self) 📋 style warn
-----------------------------------------------------

### What it does

Checks for `new` not returning a type that contains `Self`.

### Why is this bad?

As a convention, `new` methods are used to make a new
instance of a type.

### Example

In an impl block:

```
impl Foo {
    fn new() -> NotAFoo {
    }
}
```

```
struct Bar(Foo);
impl Foo {
    // Bad. The type name must contain `Self`
    fn new() -> Bar {
    }
}
```

```
impl Foo {
    // Good. Return type contains `Self`
    fn new() -> Result<Foo, FooError> {
    }
}
```

Or in a trait definition:

```
pub trait Trait {
    // Bad. The type name must contain `Self`
    fn new();
}
```

```
pub trait Trait {
    // Good. Return type contains `Self`
    fn new() -> Self;
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+new_ret_no_self)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2727)

new\_without\_default
[¶](#new_without_default) 📋 style warn
------------------------------------------------------------

### What it does

Checks for public types with a `pub fn new() -> Self` method and no
implementation of
[`Default`](https://doc.rust-lang.org/std/default/trait.Default.html).

### Why is this bad?

The user might expect to be able to use
[`Default`](https://doc.rust-lang.org/std/default/trait.Default.html) as the
type can be constructed without arguments.

### Example

```
pub struct Foo(Bar);

impl Foo {
    pub fn new() -> Self {
        Foo(Bar::new())
    }
}
```

To fix the lint, add a `Default` implementation that delegates to `new`:

```
pub struct Foo(Bar);

impl Default for Foo {
    fn default() -> Self {
        Foo::new()
    }
}
```

### Past names

* new\_without\_default\_derive

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+new_without_default)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/new_without_default.rs#L13)

no\_effect
[¶](#no_effect) 📋 complexity warn
--------------------------------------------

### What it does

Checks for statements which have no effect.

### Why is this bad?

Unlike dead code, these statements are actually
executed. However, as they have no effect, all they do is make the code less
readable.

### Example

```
0;
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+no_effect)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/no_effect.rs#L18)

no\_effect\_replace
[¶](#no_effect_replace) 📋 suspicious warn
-------------------------------------------------------------

### What it does

Checks for `replace` statements which have no effect.

### Why is this bad?

It’s either a mistake or confusing.

### Example

```
"1234".replace("12", "12");
"1234".replacen("12", "12", 1);
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.63.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+no_effect_replace)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2789)

no\_effect\_underscore\_binding
[¶](#no_effect_underscore_binding) 📋 pedantic allow
-----------------------------------------------------------------------------------

### What it does

Checks for binding to underscore prefixed variable without side-effects.

### Why is this bad?

Unlike dead code, these bindings are actually
executed. However, as they have no effect and shouldn’t be used further on, all they
do is make the code less readable.

### Example

```
let _i_serve_no_purpose = 1;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.58.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+no_effect_underscore_binding)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/no_effect.rs#L37)

no\_mangle\_with\_rust\_abi
[¶](#no_mangle_with_rust_abi) 📋 pedantic allow
--------------------------------------------------------------------------

### What it does

Checks for Rust ABI functions with the `#[no_mangle]` attribute.

### Why is this bad?

The Rust ABI is not stable, but in many simple cases matches
enough with the C ABI that it is possible to forget to add
`extern "C"` to a function called from C. Changes to the
Rust ABI can break this at any point.

### Example

```
 #[no_mangle]
 fn example(arg_one: u32, arg_two: usize) {}
```

Use instead:

```
 #[no_mangle]
 extern "C" fn example(arg_one: u32, arg_two: usize) {}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.69.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+no_mangle_with_rust_abi)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/no_mangle_with_rust_abi.rs#L10)

non\_ascii\_literal
[¶](#non_ascii_literal) 📋 restriction allow
---------------------------------------------------------------

### What it does

Checks for non-ASCII characters in string and char literals.

### Why restrict this?

Yeah, we know, the 90’s called and wanted their charset
back. Even so, there still are editors and other programs out there that
don’t work well with Unicode. So if the code is meant to be used
internationally, on multiple operating systems, or has other portability
requirements, activating this lint could be useful.

### Example

```
let x = String::from("€");
```

Use instead:

```
let x = String::from("\u{20ac}");
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+non_ascii_literal)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unicode.rs#L29)

non\_canonical\_clone\_impl
[¶](#non_canonical_clone_impl) 📋 suspicious warn
----------------------------------------------------------------------------

### What it does

Checks for non-canonical implementations of `Clone` when `Copy` is already implemented.

### Why is this bad?

If both `Clone` and `Copy` are implemented, they must agree. This can done by dereferencing
`self` in `Clone`’s implementation, which will avoid any possibility of the implementations
becoming out of sync.

### Example

```
#[derive(Eq, PartialEq)]
struct A(u32);

impl Clone for A {
    fn clone(&self) -> Self {
        Self(self.0)
    }
}

impl Copy for A {}
```

Use instead:

```
#[derive(Eq, PartialEq)]
struct A(u32);

impl Clone for A {
    fn clone(&self) -> Self {
        *self
    }
}

impl Copy for A {}
```

### Past names

* incorrect\_clone\_impl\_on\_copy\_type

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+non_canonical_clone_impl)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/non_canonical_impls.rs#L15)

non\_canonical\_partial\_ord\_impl
[¶](#non_canonical_partial_ord_impl) 📋 suspicious warn
-----------------------------------------------------------------------------------------

### What it does

Checks for non-canonical implementations of `PartialOrd` when `Ord` is already implemented.

### Why is this bad?

If both `PartialOrd` and `Ord` are implemented, they must agree. This is commonly done by
wrapping the result of `cmp` in `Some` for `partial_cmp`. Not doing this may silently
introduce an error upon refactoring.

### Known issues

Code that calls the `.into()` method instead will be flagged, despite `.into()` wrapping it
in `Some`.

### Example

```
#[derive(Eq, PartialEq)]
struct A(u32);

impl Ord for A {
    fn cmp(&self, other: &Self) -> Ordering {
        // ...
    }
}

impl PartialOrd for A {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> {
        // ...
    }
}
```

Use instead:

```
#[derive(Eq, PartialEq)]
struct A(u32);

impl Ord for A {
    fn cmp(&self, other: &Self) -> Ordering {
        // ...
    }
}

impl PartialOrd for A {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> {
        Some(self.cmp(other))   // or self.cmp(other).into()
    }
}
```

### Past names

* incorrect\_partial\_ord\_impl\_on\_ord\_type

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+non_canonical_partial_ord_impl)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/non_canonical_impls.rs#L56)

non\_minimal\_cfg
[¶](#non_minimal_cfg) 📋 style warn
----------------------------------------------------

### What it does

Checks for `any` and `all` combinators in `cfg` with only one condition.

### Why is this bad?

If there is only one condition, no need to wrap it into `any` or `all` combinators.

### Example

```
#[cfg(any(unix))]
pub struct Bar;
```

Use instead:

```
#[cfg(unix)]
pub struct Bar;
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.71.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+non_minimal_cfg)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/attrs/mod.rs#L307)

non\_octal\_unix\_permissions
[¶](#non_octal_unix_permissions) 📋 correctness deny
---------------------------------------------------------------------------------

### What it does

Checks for non-octal values used to set Unix file permissions.

### Why is this bad?

They will be converted into octal, creating potentially
unintended file permissions.

### Example

```
use std::fs::OpenOptions;
use std::os::unix::fs::OpenOptionsExt;

let mut options = OpenOptions::new();
options.mode(644);
```

Use instead:

```
use std::fs::OpenOptions;
use std::os::unix::fs::OpenOptionsExt;

let mut options = OpenOptions::new();
options.mode(0o644);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.53.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+non_octal_unix_permissions)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/non_octal_unix_permissions.rs#L8)

non\_send\_fields\_in\_send\_ty
[¶](#non_send_fields_in_send_ty) 📋 nursery allow
--------------------------------------------------------------------------------

### What it does

This lint warns about a `Send` implementation for a type that
contains fields that are not safe to be sent across threads.
It tries to detect fields that can cause a soundness issue
when sent to another thread (e.g., `Rc`) while allowing `!Send` fields
that are expected to exist in a `Send` type, such as raw pointers.

### Why is this bad?

Sending the struct to another thread effectively sends all of its fields,
and the fields that do not implement `Send` can lead to soundness bugs
such as data races when accessed in a thread
that is different from the thread that created it.

See:

* [*The Rustonomicon* about *Send and Sync*](https://doc.rust-lang.org/nomicon/send-and-sync.html)
* [The documentation of `Send`](https://doc.rust-lang.org/std/marker/trait.Send.html)

### Known Problems

This lint relies on heuristics to distinguish types that are actually
unsafe to be sent across threads and `!Send` types that are expected to
exist in `Send` type. Its rule can filter out basic cases such as
`Vec<*const T>`, but it’s not perfect. Feel free to create an issue if
you have a suggestion on how this heuristic can be improved.

### Example

```
struct ExampleStruct<T> {
    rc_is_not_send: Rc<String>,
    unbounded_generic_field: T,
}

// This impl is unsound because it allows sending `!Send` types through `ExampleStruct`
unsafe impl<T> Send for ExampleStruct<T> {}
```

Use thread-safe types like [`std::sync::Arc`](https://doc.rust-lang.org/std/sync/struct.Arc.html)
or specify correct bounds on generic type parameters (`T: Send`).

### Configuration

* `enable-raw-pointer-heuristic-for-send`: Whether to apply the raw pointer heuristic to determine if a type is `Send`.

  (default: `true`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.57.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+non_send_fields_in_send_ty)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/non_send_fields_in_send_ty.rs#L14)

non\_std\_lazy\_statics
[¶](#non_std_lazy_statics) 📋 pedantic allow
-------------------------------------------------------------------

### What it does

Lints when `once_cell::sync::Lazy` or `lazy_static!` are used to define a static variable,
and suggests replacing such cases with `std::sync::LazyLock` instead.

Note: This lint will not trigger in crate with `no_std` context, or with MSRV < 1.80.0. It
also will not trigger on `once_cell::sync::Lazy` usage in crates which use other types
from `once_cell`, such as `once_cell::race::OnceBox`.

### Why restrict this?

* Reduces the need for an extra dependency
* Enforce convention of using standard library types when possible

### Example

```
lazy_static! {
    static ref FOO: String = "foo".to_uppercase();
}
static BAR: once_cell::sync::Lazy<String> = once_cell::sync::Lazy::new(|| "BAR".to_lowercase());
```

Use instead:

```
static FOO: std::sync::LazyLock<String> = std::sync::LazyLock::new(|| "FOO".to_lowercase());
static BAR: std::sync::LazyLock<String> = std::sync::LazyLock::new(|| "BAR".to_lowercase());
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.86.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+non_std_lazy_statics)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/non_std_lazy_statics.rs#L16)

non\_zero\_suggestions
[¶](#non_zero_suggestions) 📋 restriction allow
---------------------------------------------------------------------

### What it does

Checks for conversions from `NonZero` types to regular integer types,
and suggests using `NonZero` types for the target as well.

### Why is this bad?

Converting from `NonZero` types to regular integer types and then back to `NonZero`
types is less efficient and loses the type-safety guarantees provided by `NonZero` types.
Using `NonZero` types consistently can lead to more optimized code and prevent
certain classes of errors related to zero values.

### Example

```
use std::num::{NonZeroU32, NonZeroU64};

fn example(x: u64, y: NonZeroU32) {
    // Bad: Converting NonZeroU32 to u64 unnecessarily
    let r1 = x / u64::from(y.get());
    let r2 = x % u64::from(y.get());
}
```

Use instead:

```
use std::num::{NonZeroU32, NonZeroU64};

fn example(x: u64, y: NonZeroU32) {
    // Good: Preserving the NonZero property
    let r1 = x / NonZeroU64::from(y);
    let r2 = x % NonZeroU64::from(y);
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.83.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+non_zero_suggestions)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/non_zero_suggestions.rs#L10)

nonminimal\_bool
[¶](#nonminimal_bool) 📋 pedantic allow
-------------------------------------------------------

### What it does

Checks for boolean expressions that can be written more
concisely.

### Why is this bad?

Readability of boolean expressions suffers from
unnecessary duplication.

### Known problems

Ignores short circuiting behavior of `||` and
`&&`. Ignores `|`, `&` and `^`.

Creates a big toll on performance, **only enable sporadically**

### Example

```
if a && true {}
if !(a == b) {}
```

Use instead:

```
if a {}
if a != b {}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+nonminimal_bool)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/booleans.rs#L20)

nonnull\_unchecked\_on\_box\_ptr
[¶](#nonnull_unchecked_on_box_ptr) 📋 complexity warn
-------------------------------------------------------------------------------------

### What it does

Checks for unsafe usage of `NonNull::new_unchecked(Box::into_raw(x))`, and suggests calling `NonNull::from_mut(Box::leak(x))` instead.

### Why is this bad?

`NonNull::new_unchecked` is an unsafe function, which we don’t need to call at all if we can instead use a mutable reference.

### Example

```
use std::ptr::NonNull;
let one = Box::new(1);
let ptr = unsafe { NonNull::new_unchecked(Box::into_raw(one)) };
```

Use instead:

```
use std::ptr::NonNull;
let one = Box::new(1);
let ptr = NonNull::from_mut(Box::leak(one));
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.98.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+nonnull_unchecked_on_box_ptr)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/nonnull_unchecked_on_box_ptr.rs#L13)

nonsensical\_open\_options
[¶](#nonsensical_open_options) 📋 correctness deny
----------------------------------------------------------------------------

### What it does

Checks for duplicate open options as well as combinations
that make no sense.

### Why is this bad?

In the best case, the code will be harder to read than
necessary. I don’t know the worst case.

### Example

```
use std::fs::OpenOptions;

OpenOptions::new().read(true).truncate(true);
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+nonsensical_open_options)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2807)

nonstandard\_macro\_braces
[¶](#nonstandard_macro_braces) 📋 style warn
----------------------------------------------------------------------

### What it does

Checks that common macros are used with consistent bracing.

### Why is this bad?

Having non-conventional braces on well-stablished macros can be confusing
when debugging, and they bring incosistencies with the rest of the ecosystem.

### Example

```
vec!{1, 2, 3};
```

Use instead:

```
vec![1, 2, 3];
```

### Configuration

* `standard-macro-braces`: Enforce the named macros always use the braces specified.

A `MacroMatcher` can be added like so `{ name = "macro_name", brace = "(" }`. If the macro
could be used with a full path two `MacroMatcher`s have to be added one with the full path
`crate_name::macro_name` and one with just the macro name.

(default: `[]`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.55.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+nonstandard_macro_braces)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/nonstandard_macro_braces.rs#L15)

not\_unsafe\_ptr\_arg\_deref
[¶](#not_unsafe_ptr_arg_deref) 📋 correctness deny
------------------------------------------------------------------------------

### What it does

Checks for public functions that dereference raw pointer
arguments but are not marked `unsafe`.

### Why is this bad?

The function should almost definitely be marked `unsafe`, since for an
arbitrary raw pointer, there is no way of telling for sure if it is valid.

In general, this lint should **never be disabled** unless it is definitely a
false positive (please submit an issue if so) since it breaks Rust’s
soundness guarantees, directly exposing API users to potentially dangerous
program behavior. This is also true for internal APIs, as it is easy to leak
unsoundness.

### Context

In Rust, an `unsafe {...}` block is used to indicate that the code in that
section has been verified in some way that the compiler can not. For a
function that accepts a raw pointer then accesses the pointer’s data, this is
generally impossible as the incoming pointer could point anywhere, valid or
not. So, the signature should be marked `unsafe fn`: this indicates that the
function’s caller must provide some verification that the arguments it sends
are valid (and then call the function within an `unsafe` block).

### Known problems

* It does not check functions recursively so if the pointer is passed to a
  private non-`unsafe` function which does the dereferencing, the lint won’t
  trigger (false negative).
* It only checks for arguments whose type are raw pointers, not raw pointers
  got from an argument in some other way (`fn foo(bar: &[*const u8])` or
  `some_argument.get_raw_ptr()`) (false negative).

### Example

```
pub fn foo(x: *const u8) {
    println!("{}", unsafe { *x });
}

// this call "looks" safe but will segfault or worse!
// foo(invalid_ptr);
```

Use instead:

```
pub unsafe fn foo(x: *const u8) {
    println!("{}", unsafe { *x });
}

// this would cause a compiler error for calling without `unsafe`
// foo(invalid_ptr);

// sound call if the caller knows the pointer is valid
unsafe { foo(valid_ptr); }
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+not_unsafe_ptr_arg_deref)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/functions/mod.rs#L196)

obfuscated\_if\_else
[¶](#obfuscated_if_else) 📋 style warn
----------------------------------------------------------

### What it does

Checks for unnecessary method chains that can be simplified into `if .. else ..`.

### Why is this bad?

This can be written more clearly with `if .. else ..`

### Limitations

This lint currently only looks for usages of
`.{then, then_some}(..).{unwrap_or, unwrap_or_else, unwrap_or_default}(..)`, but will be expanded
to account for similar patterns.

### Example

```
let x = true;
x.then_some("a").unwrap_or("b");
```

Use instead:

```
let x = true;
if x { "a" } else { "b" };
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.64.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+obfuscated_if_else)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2828)

octal\_escapes
[¶](#octal_escapes) 📋 suspicious warn
----------------------------------------------------

### What it does

Checks for `\0` escapes in string and byte literals that look like octal
character escapes in C.

### Why is this bad?

C and other languages support octal character escapes in strings, where
a backslash is followed by up to three octal digits. For example, `\033`
stands for the ASCII character 27 (ESC). Rust does not support this
notation, but has the escape code `\0` which stands for a null
byte/character, and any following digits do not form part of the escape
sequence. Therefore, `\033` is not a compiler error but the result may
be surprising.

### Known problems

The actual meaning can be the intended one. `\x00` can be used in these
cases to be unambiguous.

The lint does not trigger for format strings in `print!()`, `write!()`
and friends since the string is already preprocessed when Clippy lints
can see it.

### Example

```
let one = "\033[1m Bold? \033[0m";  // \033 intended as escape
let two = "\033\0";                 // \033 intended as null-3-3
```

Use instead:

```
let one = "\x1b[1mWill this be bold?\x1b[0m";
let two = "\x0033\x00";
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.59.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+octal_escapes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/octal_escapes.rs#L9)

ok\_expect
[¶](#ok_expect) 📋 style warn
---------------------------------------

### What it does

Checks for usage of `ok().expect(..)`.

Note: This lint only triggers for code marked compatible
with versions of the compiler older than Rust 1.82.0.

### Why is this bad?

Because you usually call `expect()` on the `Result`
directly to get a better error message.

### Example

```
x.ok().expect("why did I do this again?");
```

Use instead:

```
x.expect("why did I do this again?");
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ok_expect)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2857)

only\_used\_in\_recursion
[¶](#only_used_in_recursion) 📋 complexity warn
------------------------------------------------------------------------

### What it does

Checks for arguments that are only used in recursion with no side-effects.

### Why is this bad?

It could contain a useless calculation and can make function simpler.

The arguments can be involved in calculations and assignments but as long as
the calculations have no side-effects (function calls or mutating dereference)
and the assigned variables are also only in recursion, it is useless.

### Example

```
fn f(a: usize, b: usize) -> usize {
    if a == 0 {
        1
    } else {
        f(a - 1, b + 1)
    }
}
```

Use instead:

```
fn f(a: usize) -> usize {
    if a == 0 {
        1
    } else {
        f(a - 1)
    }
}
```

### Known problems

Too many code paths in the linting code are currently untested and prone to produce false
positives or are prone to have performance implications.

In some cases, this would not catch all useless arguments.

```
fn foo(a: usize, b: usize) -> usize {
    let f = |x| x + 1;

    if a == 0 {
        1
    } else {
        foo(a - 1, f(b))
    }
}
```

For example, the argument `b` is only used in recursion, but the lint would not catch it.

List of some examples that can not be caught:

* binary operation of non-primitive types
* closure usage
* some `break` relative operations
* struct pattern binding

Also, when you recurse the function name with path segments, it is not possible to detect.

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.61.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+only_used_in_recursion)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/only_used_in_recursion.rs#L18)

op\_ref
[¶](#op_ref) 📋 style warn
---------------------------------

### What it does

Checks for arguments to `==` which have their address
taken to satisfy a bound
and suggests to dereference the other argument instead

### Why is this bad?

It is more idiomatic to dereference the other argument.

### Example

```
&x == y
```

Use instead:

```
x == *y
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+op_ref)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L884)

option\_as\_ref\_cloned
[¶](#option_as_ref_cloned) 📋 pedantic allow
-------------------------------------------------------------------

### What it does

Checks for usage of `.as_ref().cloned()` and `.as_mut().cloned()` on `Option`s

### Why is this bad?

This can be written more concisely by cloning the `Option` directly.

### Example

```
fn foo(bar: &Option<Vec<u8>>) -> Option<Vec<u8>> {
    bar.as_ref().cloned()
}
```

Use instead:

```
fn foo(bar: &Option<Vec<u8>>) -> Option<Vec<u8>> {
    bar.clone()
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.77.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+option_as_ref_cloned)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2885)

option\_as\_ref\_deref
[¶](#option_as_ref_deref) 📋 complexity warn
------------------------------------------------------------------

### What it does

Checks for usage of `_.as_ref().map(Deref::deref)` or its aliases (such as String::as\_str).

### Why is this bad?

Readability, this can be written more concisely as
`_.as_deref()`.

### Example

```
opt.as_ref().map(String::as_str)
```

Can be written as

```
opt.as_deref()
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.42.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+option_as_ref_deref)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2910)

option\_env\_unwrap
[¶](#option_env_unwrap) 📋 correctness deny
--------------------------------------------------------------

### What it does

Checks for usage of `option_env!(...).unwrap()` and
suggests usage of the `env!` macro.

### Why is this bad?

Unwrapping the result of `option_env!` will panic
at run-time if the environment variable doesn’t exist, whereas `env!`
catches it at compile-time.

### Example

```
let _ = option_env!("HOME").unwrap();
```

Is better expressed as:

```
let _ = env!("HOME");
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.43.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+option_env_unwrap)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/option_env_unwrap.rs#L7)

option\_filter\_map
[¶](#option_filter_map) 📋 complexity warn
-------------------------------------------------------------

### What it does

Checks for iterators of `Option`s using `.filter(Option::is_some).map(Option::unwrap)` that may
be replaced with a `.flatten()` call.

### Why is this bad?

`Option` is like a collection of 0-1 things, so `flatten`
automatically does this without suspicious-looking `unwrap` calls.

### Example

```
let _ = std::iter::empty::<Option<i32>>().filter(Option::is_some).map(Option::unwrap);
```

Use instead:

```
let _ = std::iter::empty::<Option<i32>>().flatten();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.53.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+option_filter_map)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2936)

option\_if\_let\_else
[¶](#option_if_let_else) 📋 nursery allow
--------------------------------------------------------------

### What it does

Lints usage of `if let Some(v) = ... { y } else { x }` and
`match .. { Some(v) => y, None/_ => x }` which are more
idiomatically done with `Option::map_or` (if the else bit is a pure
expression) or `Option::map_or_else` (if the else bit is an impure
expression).

### Why is this bad?

Using the dedicated functions of the `Option` type is clearer and
more concise than an `if let` expression.

### Notes

This lint uses a deliberately conservative metric for checking if the
inside of either body contains loop control expressions `break` or
`continue` (which cannot be used within closures). If these are found,
this lint will not be raised.

### Example

```
let _ = if let Some(foo) = optional {
    foo
} else {
    5
};
let _ = match optional {
    Some(val) => val + 1,
    None => 5
};
let _ = if let Some(foo) = optional {
    foo
} else {
    let y = do_complicated_function();
    y*y
};
```

should be

```
let _ = optional.map_or(5, |foo| foo);
let _ = optional.map_or(5, |val| val + 1);
let _ = optional.map_or_else(||{
    let y = do_complicated_function();
    y*y
}, |foo| foo);
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.47.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+option_if_let_else)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/option_if_let_else.rs#L23)

option\_map\_or\_err\_ok
[¶](#option_map_or_err_ok) 📋 deprecated none
---------------------------------------------------------------------

### What it does

Nothing. This lint has been deprecated

### Deprecation reason

`clippy::manual_ok_or` covers this case.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Deprecated in: 1.87.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+option_map_or_err_ok)

option\_map\_or\_none
[¶](#option_map_or_none) 📋 style warn
-----------------------------------------------------------

### What it does

Checks for usage of `_.map_or(None, _)`.

### Why is this bad?

Readability, this can be written more concisely as
`_.and_then(_)`.

### Known problems

The order of the arguments is not in execution order.

### Example

```
opt.map_or(None, |a| Some(a + 1));
```

Use instead:

```
opt.and_then(|a| Some(a + 1));
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+option_map_or_none)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2959)

option\_map\_unit\_fn
[¶](#option_map_unit_fn) 📋 complexity warn
----------------------------------------------------------------

### What it does

Checks for usage of `option.map(f)` where f is a function
or closure that returns the unit type `()`.

### Why is this bad?

Readability, this can be written more clearly with
an if let statement

### Example

```
let x: Option<String> = do_stuff();
x.map(log_err_msg);
x.map(|msg| log_err_msg(format_msg(msg)));
```

The correct use would be:

```
let x: Option<String> = do_stuff();
if let Some(msg) = x {
    log_err_msg(msg);
}

if let Some(msg) = x {
    log_err_msg(format_msg(msg));
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+option_map_unit_fn)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/map_unit_fn.rs#L11)

option\_option
[¶](#option_option) 📋 pedantic allow
---------------------------------------------------

### What it does

Checks for usage of `Option<Option<_>>` in function signatures and type
definitions

### Why is this bad?

`Option<_>` represents an optional value. `Option<Option<_>>`
represents an optional value which itself wraps an optional. This is logically the
same thing as an optional value but has an unneeded extra level of wrapping.

If you have a case where `Some(Some(_))`, `Some(None)` and `None` are distinct cases,
consider a custom `enum` instead, with clear names for each case.

### Example

```
fn get_data() -> Option<Option<u32>> {
    None
}
```

Better:

```
pub enum Contents {
    Data(Vec<u8>), // Was Some(Some(Vec<u8>))
    NotYetFetched, // Was Some(None)
    None,          // Was None
}

fn get_data() -> Contents {
    Contents::None
}
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+option_option)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/types/mod.rs#L120)

option\_zip\_none
[¶](#option_zip_none) 📋 suspicious warn
---------------------------------------------------------

### What it does

Checks for calls of the form `Option::zip(_, None)` or `Option::zip(None, _)`.

### Why is this bad?

`Option::zip` with `None` always returns `None`.

### Example

```
let foo = Some(5);
foo.zip(None);
```

Use instead:

```
None
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.99.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+option_zip_none)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L2987)

or\_fun\_call
[¶](#or_fun_call) 📋 nursery allow
-----------------------------------------------

### What it does

Checks for calls to `.or(foo(..))`, `.unwrap_or(foo(..))`,
`.or_insert(foo(..))` etc., and suggests to use `.or_else(|| foo(..))`,
`.unwrap_or_else(|| foo(..))`, `.unwrap_or_default()` or `.or_default()`
etc. instead.

### Why is this bad?

The function will always be called. This is only bad if it allocates or
does some non-trivial amount of work.

### Known problems

If the function has side-effects, not calling it will change the
semantic of the program, but you shouldn’t rely on that.

The lint also cannot figure out whether the function you call is
actually expensive to call or not.

### Example

```
foo.unwrap_or(String::from("empty"));
```

Use instead:

```
foo.unwrap_or_else(|| String::from("empty"));
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+or_fun_call)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3009)

or\_then\_unwrap
[¶](#or_then_unwrap) 📋 complexity warn
-------------------------------------------------------

### What it does

Checks for `.or(…).unwrap()` calls to Options and Results.

### Why is this bad?

You should use `.unwrap_or(…)` instead for clarity.

### Example

```
// Result
let value = result.or::<Error>(Ok(fallback)).unwrap();

// Option
let value = option.or(Some(fallback)).unwrap();
```

Use instead:

```
// Result
let value = result.unwrap_or(fallback);

// Option
let value = option.unwrap_or(fallback);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.61.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+or_then_unwrap)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3044)

out\_of\_bounds\_indexing
[¶](#out_of_bounds_indexing) 📋 correctness deny
-------------------------------------------------------------------------

### What it does

Checks for out of bounds array indexing with a constant
index.

### Why is this bad?

This will always panic at runtime.

### Example

```
let x = [1, 2, 3, 4];

x[9];
&x[2..9];
```

Use instead:

```
// Index within bounds

x[0];
x[3];
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+out_of_bounds_indexing)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/indexing_slicing.rs#L64)

overly\_complex\_bool\_expr
[¶](#overly_complex_bool_expr) 📋 pedantic allow
---------------------------------------------------------------------------

### What it does

Checks for boolean expressions that contain terminals that
can be eliminated.

### Why is this bad?

This is most likely a logic bug.

### Known problems

Ignores short circuiting behavior.
Creates a big toll on performance, **only enable sporadically**

### Example

```
// The `b` is unnecessary, the expression is equivalent to `if a`.
if a && b || a { ... }
```

Use instead:

```
if a {}
```

### Past names

* logic\_bug

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+overly_complex_bool_expr)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/booleans.rs#L52)

owned\_cow
[¶](#owned_cow) 📋 style warn
---------------------------------------

### What it does

Detects needlessly owned `Cow` types.

### Why is this bad?

The borrowed types are usually more flexible, in that e.g. a
`Cow<'_, str>` can accept both `&str` and `String` while
`Cow<'_, String>` can only accept `&String` and `String`. In
particular, `&str` is more general, because it allows for string
literals while `&String` can only be borrowed from a heap-owned
`String`).

### Known Problems

The lint does not check for usage of the type. There may be external
interfaces that require the use of an owned type.

At least the `CString` type also has a different API than `CStr`: The
former has an `as_bytes` method which the latter calls `to_bytes`.
There is no guarantee that other types won’t gain additional methods
leading to a similar mismatch.

In addition, the lint only checks for the known problematic types
`String`, `Vec<_>`, `CString`, `OsString` and `PathBuf`. Custom types
that implement `ToOwned` will not be detected.

### Example

```
let wrogn: std::borrow::Cow<'_, Vec<u8>>;
```

Use instead:

```
let right: std::borrow::Cow<'_, [u8]>;
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.87.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+owned_cow)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/types/mod.rs#L159)

panic
[¶](#panic) 📋 restriction allow
-------------------------------------

### What it does

Checks for usage of `panic!`.

### Why restrict this?

This macro, or panics in general, may be unwanted in production code.

### Example

```
panic!("even with a good reason");
```

### Configuration

* `allow-panic-in-tests`: Whether `panic` should be allowed in test functions or `#[cfg(test)]`

  (default: `false`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.40.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+panic)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/panic_unimplemented.rs#L21)

panic\_in\_result\_fn
[¶](#panic_in_result_fn) 📋 restriction allow
------------------------------------------------------------------

### What it does

Checks for usage of `panic!` or assertions in a function whose return type is `Result`.

### Why restrict this?

For some codebases, it is desirable for functions of type result to return an error instead of crashing. Hence panicking macros should be avoided.

### Known problems

Functions called from a function returning a `Result` may invoke a panicking macro. This is not checked.

### Example

```
fn result_with_panic() -> Result<bool, String>
{
    panic!("error");
}
```

Use instead:

```
fn result_without_panic() -> Result<bool, String> {
    Err(String::from("error"))
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.48.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+panic_in_result_fn)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/panic_in_result_fn.rs#L13)

panicking\_overflow\_checks
[¶](#panicking_overflow_checks) 📋 correctness deny
------------------------------------------------------------------------------

### What it does

Detects C-style underflow/overflow checks.

### Why is this bad?

These checks will, by default, panic in debug builds rather than check
whether the operation caused an overflow.

### Example

```
if a + b < a {
    // handle overflow
}
```

Use instead:

```
if a.checked_add(b).is_none() {
    // handle overflow
}
```

Or:

```
if a.overflowing_add(b).1 {
    // handle overflow
}
```

### Past names

* overflow\_check\_conditional

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+panicking_overflow_checks)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/panicking_overflow_checks.rs#L7)

panicking\_unwrap
[¶](#panicking_unwrap) 📋 correctness deny
-----------------------------------------------------------

### What it does

Checks for calls of `unwrap[_err]()` that will always fail.

### Why is this bad?

If panicking is desired, an explicit `panic!()` should be used.

### Known problems

This lint only checks `if` conditions not assignments.
So something like `let x: Option<()> = None; x.unwrap();` will not be recognized.

### Example

```
if option.is_none() {
    do_something_with(option.unwrap())
}
```

This code will always panic. The if condition should probably be inverted.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+panicking_unwrap)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unwrap.rs#L24)

partial\_pub\_fields
[¶](#partial_pub_fields) 📋 restriction allow
-----------------------------------------------------------------

### What it does

Checks whether some but not all fields of a `struct` are public.

Either make all fields of a type public, or make none of them public

### Why restrict this?

Most types should either be:

* Abstract data types: complex objects with opaque implementation which guard
  interior invariants and expose intentionally limited API to the outside world.
* Data: relatively simple objects which group a bunch of related attributes together,
  but have no invariants.

### Example

```
pub struct Color {
    pub r: u8,
    pub g: u8,
    b: u8,
}
```

Use instead:

```
pub struct Color {
    pub r: u8,
    pub g: u8,
    pub b: u8,
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.66.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+partial_pub_fields)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/partial_pub_fields.rs#L5)

partialeq\_ne\_impl
[¶](#partialeq_ne_impl) 📋 complexity warn
-------------------------------------------------------------

### What it does

Checks for manual re-implementations of `PartialEq::ne`.

### Why is this bad?

`PartialEq::ne` is required to always return the
negated result of `PartialEq::eq`, which is exactly what the default
implementation does. Therefore, there should never be any need to
re-implement it.

### Example

```
struct Foo;

impl PartialEq for Foo {
    fn eq(&self, other: &Foo) -> bool { true }
    fn ne(&self, other: &Foo) -> bool { !(self == other) }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+partialeq_ne_impl)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/partialeq_ne_impl.rs#L6)

partialeq\_to\_none
[¶](#partialeq_to_none) 📋 style warn
--------------------------------------------------------

### What it does

Checks for binary comparisons to a literal `Option::None`.

### Why is this bad?

A programmer checking if some `foo` is `None` via a comparison `foo == None`
is usually inspired from other programming languages (e.g. `foo is None`
in Python).
Checking if a value of type `Option<T>` is (not) equal to `None` in that
way relies on `T: PartialEq` to do the comparison, which is unneeded.

### Example

```
fn foo(f: Option<u32>) -> &'static str {
    if f != None { "yay" } else { "nay" }
}
```

Use instead:

```
fn foo(f: Option<u32>) -> &'static str {
    if f.is_some() { "yay" } else { "nay" }
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.65.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+partialeq_to_none)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/partialeq_to_none.rs#L9)

path\_buf\_push\_overwrite
[¶](#path_buf_push_overwrite) 📋 nursery allow
------------------------------------------------------------------------

### What it does

* Checks for [push](https://doc.rust-lang.org/std/path/struct.PathBuf.html#method.push)
  calls on `PathBuf` that can cause overwrites.

### Why is this bad?

Calling `push` with a root path at the start can overwrite the
previous defined path.

### Example

```
use std::path::PathBuf;

let mut x = PathBuf::from("/foo");
x.push("/bar");
assert_eq!(x, PathBuf::from("/bar"));
```

Could be written:

```
use std::path::PathBuf;

let mut x = PathBuf::from("/foo");
x.push("bar");
assert_eq!(x, PathBuf::from("/foo/bar"));
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.36.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+path_buf_push_overwrite)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3080)

path\_ends\_with\_ext
[¶](#path_ends_with_ext) 📋 suspicious warn
----------------------------------------------------------------

### What it does

Looks for calls to `Path::ends_with` calls where the argument looks like a file extension.

By default, Clippy has a short list of known filenames that start with a dot
but aren’t necessarily file extensions (e.g. the `.git` folder), which are allowed by default.
The `allowed-dotfiles` configuration can be used to allow additional
file extensions that Clippy should not lint.

### Why is this bad?

This doesn’t actually compare file extensions. Rather, `ends_with` compares the given argument
to the last **component** of the path and checks if it matches exactly.

### Known issues

File extensions are often at most three characters long, so this only lints in those cases
in an attempt to avoid false positives.
Any extension names longer than that are assumed to likely be real path components and are
therefore ignored.

### Example

```
fn is_markdown(path: &Path) -> bool {
    path.ends_with(".md")
}
```

Use instead:

```
fn is_markdown(path: &Path) -> bool {
    path.extension().is_some_and(|ext| ext == "md")
}
```

### Configuration

* `allowed-dotfiles`: Additional dotfiles (files or directories starting with a dot) to allow

  (default: `[]`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.74.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+path_ends_with_ext)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3112)

pathbuf\_init\_then\_push
[¶](#pathbuf_init_then_push) 📋 restriction allow
--------------------------------------------------------------------------

### What it does

Checks for calls to `push` immediately after creating a new `PathBuf`.

### Why is this bad?

Multiple `.join()` calls are usually easier to read than multiple `.push`
calls across multiple statements. It might also be possible to use
`PathBuf::from` instead.

### Known problems

`.join()` introduces an implicit `clone()`. `PathBuf::from` can alternatively be
used when the `PathBuf` is newly constructed. This will avoid the implicit clone.

### Example

```
let mut path_buf = PathBuf::new();
path_buf.push("foo");
```

Use instead:

```
let path_buf = PathBuf::from("foo");
// or
let path_buf = PathBuf::new().join("foo");
```

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.82.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+pathbuf_init_then_push)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/pathbuf_init_then_push.rs#L12)

pattern\_type\_mismatch
[¶](#pattern_type_mismatch) 📋 restriction allow
-----------------------------------------------------------------------

### What it does

Checks for patterns that aren’t exact representations of the types
they are applied to.

To satisfy this lint, you will have to adjust either the expression that is matched
against or the pattern itself, as well as the bindings that are introduced by the
adjusted patterns. For matching you will have to either dereference the expression
with the `*` operator, or amend the patterns to explicitly match against `&<pattern>`
or `&mut <pattern>` depending on the reference mutability. For the bindings you need
to use the inverse. You can leave them as plain bindings if you wish for the value
to be copied, but you must use `ref mut <variable>` or `ref <variable>` to construct
a reference into the matched structure.

If you are looking for a way to learn about ownership semantics in more detail, it
is recommended to look at IDE options available to you to highlight types, lifetimes
and reference semantics in your code. The available tooling would expose these things
in a general way even outside of the various pattern matching mechanics. Of course
this lint can still be used to highlight areas of interest and ensure a good understanding
of ownership semantics.

### Why restrict this?

It increases ownership hints in the code, and will guard against some changes
in ownership.

### Example

This example shows the basic adjustments necessary to satisfy the lint. Note how
the matched expression is explicitly dereferenced with `*` and the `inner` variable
is bound to a shared borrow via `ref inner`.

```
// Bad
let value = &Some(Box::new(23));
match value {
    Some(inner) => println!("{}", inner),
    None => println!("none"),
}

// Good
let value = &Some(Box::new(23));
match *value {
    Some(ref inner) => println!("{}", inner),
    None => println!("none"),
}
```

The following example demonstrates one of the advantages of the more verbose style.
Note how the second version uses `ref mut a` to explicitly declare `a` a shared mutable
borrow, while `b` is simply taken by value. This ensures that the loop body cannot
accidentally modify the wrong part of the structure.

```
// Bad
let mut values = vec![(2, 3), (3, 4)];
for (a, b) in &mut values {
    *a += *b;
}

// Good
let mut values = vec![(2, 3), (3, 4)];
for &mut (ref mut a, b) in &mut values {
    *a += b;
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.47.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+pattern_type_mismatch)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/pattern_type_mismatch.rs#L10)

permissions\_set\_readonly\_false
[¶](#permissions_set_readonly_false) 📋 suspicious warn
----------------------------------------------------------------------------------------

### What it does

Checks for calls to `std::fs::Permissions.set_readonly` with argument `false`.

### Why is this bad?

On Unix platforms this results in the file being world writable,
equivalent to `chmod a+w <file>`.

### Example

```
use std::fs::File;
let f = File::create("foo.txt").unwrap();
let metadata = f.metadata().unwrap();
let mut permissions = metadata.permissions();
permissions.set_readonly(false);
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.68.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+permissions_set_readonly_false)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/permissions_set_readonly_false.rs#L8)

pointer\_format
[¶](#pointer_format) 📋 restriction allow
--------------------------------------------------------

### What it does

Detects [pointer format](https://doc.rust-lang.org/std/fmt/index.html#formatting-traits) as well as `Debug` formatting of raw pointers or function pointers
or any types that have a derived `Debug` impl that recursively contains them.

### Why restrict this?

The addresses are only useful in very specific contexts, and certain projects may want to keep addresses of
certain data structures or functions from prying hacker eyes as an additional line of security.

### Known problems

The lint currently only looks through derived `Debug` implementations. Checking whether a manual
implementation prints an address is left as an exercise to the next lint implementer.

### Example

```
let foo = &0_u32;
fn bar() {}
println!("{:p}", foo);
let _ = format!("{:?}", &(bar as fn()));
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.89.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+pointer_format)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/format_args.rs#L61)

pointers\_in\_nomem\_asm\_block
[¶](#pointers_in_nomem_asm_block) 📋 suspicious warn
-----------------------------------------------------------------------------------

### What it does

Checks if any pointer is being passed to an asm! block with `nomem` option.

### Why is this bad?

`nomem` forbids any reads or writes to memory and passing a pointer suggests
that either of those will happen.

### Example

```
fn f(p: *mut u32) {
    unsafe { core::arch::asm!("mov [{p}], 42", p = in(reg) p, options(nomem, nostack)); }
}
```

Use instead:

```
fn f(p: *mut u32) {
    unsafe { core::arch::asm!("mov [{p}], 42", p = in(reg) p, options(nostack)); }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.81.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+pointers_in_nomem_asm_block)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/pointers_in_nomem_asm_block.rs#L7)

possible\_missing\_comma
[¶](#possible_missing_comma) 📋 correctness deny
------------------------------------------------------------------------

### What it does

Checks for possible missing comma in an array. It lints if
an array element is a binary operator expression and it lies on two lines.

### Why is this bad?

This could lead to unexpected results.

### Example

```
let a = &[
    -1, -2, -3 // <= no comma here
    -4, -5, -6
];
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+possible_missing_comma)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/formatting.rs#L8)

possible\_missing\_else
[¶](#possible_missing_else) 📋 suspicious warn
---------------------------------------------------------------------

### What it does

Checks for an `if` expression followed by either a block or another `if` that
looks like it should have an `else` between them.

### Why is this bad?

This is probably some refactoring remnant, even if the code is correct, it
might look confusing.

### Example

```
if foo {
} { // looks like an `else` is missing here
}

if foo {
} if bar { // looks like an `else` is missing here
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.91.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+possible_missing_else)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/formatting.rs#L29)

precedence
[¶](#precedence) 📋 complexity warn
---------------------------------------------

### What it does

Checks for operations where precedence may be unclear and suggests to add parentheses.
It catches a mixed usage of arithmetic and bit shifting/combining operators,
as well as method calls applied to closures.

### Why is this bad?

Not everyone knows the precedence of those operators by
heart, so expressions like these may trip others trying to reason about the
code.

### Example

`1 << 2 + 3` equals 32, while `(1 << 2) + 3` equals 7

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+precedence)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/precedence.rs#L9)

precedence\_bits
[¶](#precedence_bits) 📋 restriction allow
----------------------------------------------------------

### What it does

Checks for bit shifting operations combined with bit masking/combining operators
and suggest using parentheses.

### Why restrict this?

Not everyone knows the precedence of those operators by
heart, so expressions like these may trip others trying to reason about the
code.

### Example

`0x2345 & 0xF000 >> 12` equals 5, while `(0x2345 & 0xF000) >> 12` equals 2

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.86.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+precedence_bits)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/precedence.rs#L28)

print\_in\_format\_impl
[¶](#print_in_format_impl) 📋 suspicious warn
--------------------------------------------------------------------

### What it does

Checks for usage of `println`, `print`, `eprintln` or `eprint` in an
implementation of a formatting trait.

### Why is this bad?

Using a print macro is likely unintentional since formatting traits
should write to the `Formatter`, not stdout/stderr.

### Example

```
use std::fmt::{Display, Error, Formatter};

struct S;
impl Display for S {
    fn fmt(&self, f: &mut Formatter) -> Result<(), Error> {
        println!("S");

        Ok(())
    }
}
```

Use instead:

```
use std::fmt::{Display, Error, Formatter};

struct S;
impl Display for S {
    fn fmt(&self, f: &mut Formatter) -> Result<(), Error> {
        writeln!(f, "S");

        Ok(())
    }
}
```

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.61.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+print_in_format_impl)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/format_impl.rs#L12)

print\_literal
[¶](#print_literal) 📋 style warn
-----------------------------------------------

### What it does

This lint warns about the use of literals as `print!`/`println!` args.

### Why is this bad?

Using literals as `println!` args is inefficient
(c.f., https://github.com/matthiaskrgr/rust-str-bench) and unnecessary
(i.e., just put the literal in the format string)

### Example

```
println!("{}", "foo");
```

use the literal without formatting:

```
println!("foo");
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+print_literal)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/write/mod.rs#L13)

print\_stderr
[¶](#print_stderr) 📋 restriction allow
----------------------------------------------------

### What it does

Checks for printing on *stderr*. The purpose of this lint
is to catch debugging remnants.

### Why restrict this?

People often print on *stderr* while debugging an
application and might forget to remove those prints afterward.

### Known problems

Only catches `eprint!` and `eprintln!` calls.

### Example

```
eprintln!("Hello world!");
```

### Configuration

* `allow-print-in-tests`: Whether print macros (ex. `println!`) should be allowed in test functions or `#[cfg(test)]`

  (default: `false`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.50.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+print_stderr)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/write/mod.rs#L36)

print\_stdout
[¶](#print_stdout) 📋 restriction allow
----------------------------------------------------

### What it does

Checks for printing on *stdout*. The purpose of this lint
is to catch debugging remnants.

### Why restrict this?

People often print on *stdout* while debugging an
application and might forget to remove those prints afterward.

### Known problems

Only catches `print!` and `println!` calls.

### Example

```
println!("Hello world!");
```

### Configuration

* `allow-print-in-tests`: Whether print macros (ex. `println!`) should be allowed in test functions or `#[cfg(test)]`

  (default: `false`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+print_stdout)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/write/mod.rs#L58)

print\_with\_newline
[¶](#print_with_newline) 📋 style warn
----------------------------------------------------------

### What it does

This lint warns when you use `print!()` with a format
string that ends in a newline.

### Why is this bad?

You should use `println!()` instead, which appends the
newline.

### Example

```
print!("Hello {}!\n", name);
```

use println!() instead

```
println!("Hello {}!", name);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+print_with_newline)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/write/mod.rs#L80)

println\_empty\_string
[¶](#println_empty_string) 📋 style warn
--------------------------------------------------------------

### What it does

This lint warns when you use `println!("")` to
print a newline.

### Why is this bad?

You should use `println!()`, which is simpler.

### Example

```
println!("");
```

Use instead:

```
println!();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+println_empty_string)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/write/mod.rs#L105)

ptr\_arg
[¶](#ptr_arg) 📋 style warn
-----------------------------------

### What it does

This lint checks for function arguments of type `&String`, `&Vec`,
`&PathBuf`, and `Cow<_>`. It will also suggest you replace `.clone()` calls
with the appropriate `.to_owned()`/`to_string()` calls.

### Why is this bad?

Requiring the argument to be of the specific type
makes the function less useful for no benefit; slices in the form of `&[T]`
or `&str` usually suffice and can be obtained from other types, too.

### Known problems

There may be `fn(&Vec)`-typed references pointing to your function.
If you have them, you will get a compiler error after applying this lint’s
suggestions. You then have the choice to undo your changes or change the
type of the reference.

Note that if the function is part of your public interface, there may be
other crates referencing it, of which you may not be aware. Carefully
deprecate the function before applying the lint suggestions in this case.

### Example

```
fn foo(&Vec<u32>) { .. }
```

Use instead:

```
fn foo(&[u32]) { .. }
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ptr_arg)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/ptr/mod.rs#L72)

ptr\_as\_ptr
[¶](#ptr_as_ptr) 📋 pedantic allow
----------------------------------------------

### What it does

Checks for `as` casts between raw pointers that don’t change their
constness, namely `*const T` to `*const U` and `*mut T` to `*mut U`.

### Why is this bad?

Though `as` casts between raw pointers are not terrible,
`pointer::cast` is safer because it cannot accidentally change the
pointer’s mutability, nor cast the pointer to other types like `usize`.

### Example

```
let ptr: *const u32 = &42_u32;
let mut_ptr: *mut u32 = &mut 42_u32;
let _ = ptr as *const i32;
let _ = mut_ptr as *mut i32;
```

Use instead:

```
let ptr: *const u32 = &42_u32;
let mut_ptr: *mut u32 = &mut 42_u32;
let _ = ptr.cast::<i32>();
let _ = mut_ptr.cast::<i32>();
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.51.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ptr_as_ptr)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L699)

ptr\_cast\_constness
[¶](#ptr_cast_constness) 📋 pedantic allow
--------------------------------------------------------------

### What it does

Checks for `as` casts between raw pointers that change their constness, namely `*const T` to
`*mut T` and `*mut T` to `*const T`.

### Why is this bad?

Though `as` casts between raw pointers are not terrible, `pointer::cast_mut` and
`pointer::cast_const` are safer because they cannot accidentally cast the pointer to another
type. Or, when null pointers are involved, `null()` and `null_mut()` can be used directly.

### Example

```
let ptr: *const u32 = &42_u32;
let mut_ptr = ptr as *mut u32;
let ptr = mut_ptr as *const u32;
let ptr1 = std::ptr::null::<u32>() as *mut u32;
let ptr2 = std::ptr::null_mut::<u32>() as *const u32;
let ptr3 = std::ptr::null::<u32>().cast_mut();
let ptr4 = std::ptr::null_mut::<u32>().cast_const();
```

Use instead:

```
let ptr: *const u32 = &42_u32;
let mut_ptr = ptr.cast_mut();
let ptr = mut_ptr.cast_const();
let ptr1 = std::ptr::null_mut::<u32>();
let ptr2 = std::ptr::null::<u32>();
let ptr3 = std::ptr::null_mut::<u32>();
let ptr4 = std::ptr::null::<u32>();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ptr_cast_constness)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L729)

ptr\_eq
[¶](#ptr_eq) 📋 style warn
---------------------------------

### What it does

Use `std::ptr::eq` when applicable

### Why is this bad?

`ptr::eq` can be used to compare `&T` references
(which coerce to `*const T` implicitly) by their address rather than
comparing the values they point to.

### Example

```
let a = &[1, 2, 3];
let b = &[1, 2, 3];

assert!(a as *const _ as usize == b as *const _ as usize);
```

Use instead:

```
let a = &[1, 2, 3];
let b = &[1, 2, 3];

assert!(std::ptr::eq(a, b));
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ptr_eq)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/ptr/mod.rs#L108)

ptr\_offset\_by\_literal
[¶](#ptr_offset_by_literal) 📋 pedantic allow
---------------------------------------------------------------------

### What it does

Checks for usage of the `offset` pointer method with an integer
literal.

### Why is this bad?

The `add` and `sub` methods more accurately express the intent.

### Example

```
let vec = vec![b'a', b'b', b'c'];
let ptr = vec.as_ptr();

unsafe {
    ptr.offset(-8);
}
```

Could be written:

```
let vec = vec![b'a', b'b', b'c'];
let ptr = vec.as_ptr();

unsafe {
    ptr.sub(8);
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.94.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ptr_offset_by_literal)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3151)

ptr\_offset\_with\_cast
[¶](#ptr_offset_with_cast) 📋 complexity warn
--------------------------------------------------------------------

### What it does

Checks for usage of the `offset` pointer method with a `usize` cast to an
`isize`.

### Why is this bad?

If we’re always increasing the pointer address, we can avoid the numeric
cast by using the `add` method instead.

### Example

```
let vec = vec![b'a', b'b', b'c'];
let ptr = vec.as_ptr();
let offset = 1_usize;

unsafe {
    ptr.offset(offset as isize);
}
```

Could be written:

```
let vec = vec![b'a', b'b', b'c'];
let ptr = vec.as_ptr();
let offset = 1_usize;

unsafe {
    ptr.add(offset);
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.30.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ptr_offset_with_cast)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3185)

pub\_enum\_variant\_names
[¶](#pub_enum_variant_names) 📋 deprecated none
------------------------------------------------------------------------

### What it does

Nothing. This lint has been deprecated

### Deprecation reason

`clippy::enum_variant_names` now covers this case via the `avoid-breaking-exported-api` config.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Deprecated in: 1.54.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+pub_enum_variant_names)

pub\_underscore\_fields
[¶](#pub_underscore_fields) 📋 pedantic allow
--------------------------------------------------------------------

### What it does

Checks whether any field of the struct is prefixed with an `_` (underscore) and also marked
`pub` (public)

### Why is this bad?

Fields prefixed with an `_` are inferred as unused, which suggests it should not be marked
as `pub`, because marking it as `pub` infers it will be used.

### Example

```
struct FileHandle {
    pub _descriptor: usize,
}
```

Use instead:

```
struct FileHandle {
    _descriptor: usize,
}
```

OR

```
struct FileHandle {
    pub descriptor: usize,
}
```

### Configuration

* `pub-underscore-fields-behavior`: Lint “public” fields in a struct that are prefixed with an underscore based on their
  exported visibility, or whether they are marked as “pub”.

  (default: `"PubliclyExported"`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.77.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+pub_underscore_fields)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/pub_underscore_fields.rs#L11)

pub\_use
[¶](#pub_use) 📋 restriction allow
------------------------------------------

### What it does

Restricts the usage of `pub use ...`

### Why restrict this?

A project may wish to limit `pub use` instances to prevent
unintentional exports, or to encourage placing exported items directly in public modules.

### Example

```
pub mod outer {
    mod inner {
        pub struct Test {}
    }
    pub use inner::Test;
}

use outer::Test;
```

Use instead:

```
pub mod outer {
    pub struct Test {}
}

use outer::Test;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.62.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+pub_use)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/pub_use.rs#L5)

pub\_with\_shorthand
[¶](#pub_with_shorthand) 📋 restriction allow
-----------------------------------------------------------------

### What it does

Checks for usage of `pub(<loc>)` with `in`.

### Why restrict this?

Consistency. Use it or don’t, just be consistent about it.

Also see the `pub_without_shorthand` lint for an alternative.

### Example

```
pub(super) type OptBox<T> = Option<Box<T>>;
```

Use instead:

```
pub(in super) type OptBox<T> = Option<Box<T>>;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+pub_with_shorthand)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/visibility.rs#L30)

pub\_without\_shorthand
[¶](#pub_without_shorthand) 📋 restriction allow
-----------------------------------------------------------------------

### What it does

Checks for usage of `pub(<loc>)` without `in`.

Note: As you cannot write a module’s path in `pub(<loc>)`, this will only trigger on
`pub(super)` and the like.

### Why restrict this?

Consistency. Use it or don’t, just be consistent about it.

Also see the `pub_with_shorthand` lint for an alternative.

### Example

```
pub(in super) type OptBox<T> = Option<Box<T>>;
```

Use instead:

```
pub(super) type OptBox<T> = Option<Box<T>>;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+pub_without_shorthand)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/visibility.rs#L53)

question\_mark
[¶](#question_mark) 📋 style warn
-----------------------------------------------

### What it does

Checks for expressions that could be replaced by the `?` operator.

### Why is this bad?

Using the `?` operator is shorter and more idiomatic.

### Example

```
if option.is_none() {
    return None;
}
```

Could be written:

```
option?;
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+question_mark)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/question_mark.rs#L29)

question\_mark\_used
[¶](#question_mark_used) 📋 restriction allow
-----------------------------------------------------------------

### What it does

Checks for expressions that use the `?` operator and rejects them.

### Why restrict this?

Sometimes code wants to avoid the `?` operator because for instance a local
block requires a macro to re-throw errors to attach additional information to the
error.

### Example

```
let result = expr?;
```

Could be written:

```
utility_macro!(expr);
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.69.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+question_mark_used)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/question_mark_used.rs#L6)

range\_minus\_one
[¶](#range_minus_one) 📋 pedantic allow
--------------------------------------------------------

### What it does

Checks for inclusive ranges where 1 is subtracted from
the upper bound, e.g., `x..=(y-1)`.

### Why is this bad?

The code is more readable with an exclusive range
like `x..y`.

### Limitations

The lint is conservative and will trigger only when switching
from an inclusive to an exclusive range is provably safe from
a typing point of view. This corresponds to situations where
the range is used as an iterator, or for indexing.

### Example

```
for i in x..=(y-1) {
    // ..
}
```

Use instead:

```
for i in x..y {
    // ..
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+range_minus_one)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/ranges.rs#L55)

range\_plus\_one
[¶](#range_plus_one) 📋 pedantic allow
------------------------------------------------------

### What it does

Checks for exclusive ranges where 1 is added to the
upper bound, e.g., `x..(y+1)`.

### Why is this bad?

The code is more readable with an inclusive range
like `x..=y`.

### Limitations

The lint is conservative and will trigger only when switching
from an exclusive to an inclusive range is provably safe from
a typing point of view. This corresponds to situations where
the range is used as an iterator, or for indexing.

### Known problems

Will add unnecessary pair of parentheses when the
expression is not wrapped in a pair but starts with an opening parenthesis
and ends with a closing one.
I.e., `let _ = (f()+1)..(f()+1)` results in `let _ = ((f()+1)..=f())`.

Also in many cases, inclusive ranges are still slower to run than
exclusive ranges, because they essentially add an extra branch that
LLVM may fail to hoist out of the loop.

### Example

```
for i in x..(y+1) {
    // ..
}
```

Use instead:

```
for i in x..=y {
    // ..
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+range_plus_one)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/ranges.rs#L93)

range\_step\_by\_zero
[¶](#range_step_by_zero) 📋 deprecated none
----------------------------------------------------------------

### What it does

Nothing. This lint has been deprecated

### Deprecation reason

`Iterator::step_by(0)` now panics and is no longer an infinite iterator.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Deprecated in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+range_step_by_zero)

range\_zip\_with\_len
[¶](#range_zip_with_len) 📋 complexity warn
----------------------------------------------------------------

### What it does

Checks for zipping a collection with the range of
`0.._.len()`.

### Why is this bad?

The code is better expressed with `.enumerate()`.

### Example

```
let _ = x.iter().zip(0..x.len());
```

Use instead:

```
let _ = x.iter().enumerate();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+range_zip_with_len)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3222)

rc\_buffer
[¶](#rc_buffer) 📋 restriction allow
----------------------------------------------

### What it does

Checks for `Rc<T>` and `Arc<T>` when `T` is a mutable buffer type such as `String` or `Vec`.

### Why restrict this?

Expressions such as `Rc<String>` usually have no advantage over `Rc<str>`, since
it is larger and involves an extra level of indirection, and doesn’t implement `Borrow<str>`.

While mutating a buffer type would still be possible with `Rc::get_mut()`, it only
works if there are no additional references yet, which usually defeats the purpose of
enclosing it in a shared ownership type. Instead, additionally wrapping the inner
type with an interior mutable container (such as `RefCell` or `Mutex`) would normally
be used.

### Known problems

This pattern can be desirable to avoid the overhead of a `RefCell` or `Mutex` for
cases where mutation only happens before there are any additional references.

### Example

```
fn foo(interned: Rc<String>) { ... }
```

Better:

```
fn foo(interned: Rc<str>) { ... }
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.48.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+rc_buffer)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/types/mod.rs#L198)

rc\_clone\_in\_vec\_init
[¶](#rc_clone_in_vec_init) 📋 suspicious warn
---------------------------------------------------------------------

### What it does

Checks for reference-counted pointers (`Arc`, `Rc`, `rc::Weak`, and `sync::Weak`)
in `vec![elem; len]`

### Why is this bad?

This will create `elem` once and clone it `len` times - doing so with `Arc`/`Rc`/`Weak`
is a bit misleading, as it will create references to the same pointer, rather
than different instances.

### Example

```
let v = vec![std::sync::Arc::new("some data".to_string()); 100];
// or
let v = vec![std::rc::Rc::new("some data".to_string()); 100];
```

Use instead:

```
// Initialize each value separately:
let mut data = Vec::with_capacity(100);
for _ in 0..100 {
    data.push(std::rc::Rc::new("some data".to_string()));
}

// Or if you want clones of the same reference,
// Create the reference beforehand to clarify that
// it should be cloned for each value
let data = std::rc::Rc::new("some data".to_string());
let v = vec![data; 100];
```

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.63.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+rc_clone_in_vec_init)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/rc_clone_in_vec_init.rs#L12)

rc\_mutex
[¶](#rc_mutex) 📋 restriction allow
--------------------------------------------

### What it does

Checks for `Rc<Mutex<T>>`.

### Why restrict this?

`Rc` is used in single thread and `Mutex` is used in multi thread.
Consider using `Rc<RefCell<T>>` in single thread or `Arc<Mutex<T>>` in multi thread.

### Known problems

Sometimes combining generic types can lead to the requirement that a
type use Rc in conjunction with Mutex. We must consider those cases false positives, but
alas they are quite hard to rule out. Luckily they are also rare.

### Example

```
use std::rc::Rc;
use std::sync::Mutex;
fn foo(interned: Rc<Mutex<i32>>) { ... }
```

Better:

```
use std::rc::Rc;
use std::cell::RefCell
fn foo(interned: Rc<RefCell<i32>>) { ... }
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.55.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+rc_mutex)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/types/mod.rs#L233)

read\_line\_without\_trim
[¶](#read_line_without_trim) 📋 correctness deny
-------------------------------------------------------------------------

### What it does

Looks for calls to [`Stdin::read_line`] to read a line from the standard input
into a string, then later attempting to use that string for an operation that will never
work for strings with a trailing newline character in it (e.g. parsing into a `i32`).

### Why is this bad?

The operation will always fail at runtime no matter what the user enters, thus
making it a useless operation.

### Example

```
let mut input = String::new();
std::io::stdin().read_line(&mut input).expect("Failed to read a line");
let num: i32 = input.parse().expect("Not a number!");
assert_eq!(num, 42); // we never even get here!
```

Use instead:

```
let mut input = String::new();
std::io::stdin().read_line(&mut input).expect("Failed to read a line");
let num: i32 = input.trim_end().parse().expect("Not a number!");
//                  ^^^^^^^^^^^ remove the trailing newline
assert_eq!(num, 42);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+read_line_without_trim)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3247)

read\_zero\_byte\_vec
[¶](#read_zero_byte_vec) 📋 nursery allow
--------------------------------------------------------------

### What it does

This lint catches reads into a zero-length `Vec`.
Especially in the case of a call to `with_capacity`, this lint warns that read
gets the number of bytes from the `Vec`’s length, not its capacity.

### Why is this bad?

Reading zero bytes is almost certainly not the intended behavior.

### Known problems

In theory, a very unusual read implementation could assign some semantic meaning
to zero-byte reads. But it seems exceptionally unlikely that code intending to do
a zero-byte read would allocate a `Vec` for it.

### Example

```
use std::io;
fn foo<F: io::Read>(mut f: F) {
    let mut data = Vec::with_capacity(100);
    f.read(&mut data).unwrap();
}
```

Use instead:

```
use std::io;
fn foo<F: io::Read>(mut f: F) {
    let mut data = Vec::with_capacity(100);
    data.resize(100, 0);
    f.read(&mut data).unwrap();
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.63.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+read_zero_byte_vec)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/read_zero_byte_vec.rs#L12)

readonly\_write\_lock
[¶](#readonly_write_lock) 📋 perf warn
-----------------------------------------------------------

### What it does

Looks for calls to `RwLock::write` where the lock is only used for reading.

### Why is this bad?

The write portion of `RwLock` is exclusive, meaning that no other thread
can access the lock while this writer is active.

### Example

```
use std::sync::RwLock;
fn assert_is_zero(lock: &RwLock<i32>) {
    let num = lock.write().unwrap();
    assert_eq!(*num, 0);
}
```

Use instead:

```
use std::sync::RwLock;
fn assert_is_zero(lock: &RwLock<i32>) {
    let num = lock.read().unwrap();
    assert_eq!(*num, 0);
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+readonly_write_lock)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3278)

recursive\_format\_impl
[¶](#recursive_format_impl) 📋 correctness deny
----------------------------------------------------------------------

### What it does

Checks for format trait implementations (e.g. `Display`) with a recursive call to itself
which uses `self` as a parameter.
This is typically done indirectly with the `write!` macro or with `to_string()`.

### Why is this bad?

This will lead to infinite recursion and a stack overflow.

### Example

```
use std::fmt;

struct Structure(i32);
impl fmt::Display for Structure {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "{}", self.to_string())
    }
}
```

Use instead:

```
use std::fmt;

struct Structure(i32);
impl fmt::Display for Structure {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "{}", self.0)
    }
}
```

### Past names

* to\_string\_in\_display

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.48.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+recursive_format_impl)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/format_impl.rs#L53)

redundant\_allocation
[¶](#redundant_allocation) 📋 perf warn
------------------------------------------------------------

### What it does

Checks for usage of redundant allocations anywhere in the code.

### Why is this bad?

Expressions such as `Rc<&T>`, `Rc<Rc<T>>`, `Rc<Arc<T>>`, `Rc<Box<T>>`, `Arc<&T>`, `Arc<Rc<T>>`,
`Arc<Arc<T>>`, `Arc<Box<T>>`, `Box<&T>`, `Box<Rc<T>>`, `Box<Arc<T>>`, `Box<Box<T>>`, add an unnecessary level of indirection.

### Example

```
fn foo(bar: Rc<&usize>) {}
```

Better:

```
fn foo(bar: &usize) {}
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.44.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_allocation)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/types/mod.rs#L266)

redundant\_as\_str
[¶](#redundant_as_str) 📋 complexity warn
-----------------------------------------------------------

### What it does

Checks for usage of `as_str()` on a `String` chained with a method available on the `String` itself.

### Why is this bad?

The `as_str()` conversion is pointless and can be removed for simplicity and cleanliness.

### Example

```
let owned_string = "This is a string".to_owned();
owned_string.as_str().as_bytes()
```

Use instead:

```
let owned_string = "This is a string".to_owned();
owned_string.as_bytes()
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.74.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_as_str)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3309)

redundant\_async\_block
[¶](#redundant_async_block) 📋 complexity warn
---------------------------------------------------------------------

### What it does

Checks for `async` block that only returns `await` on a future.

### Why is this bad?

It is simpler and more efficient to use the future directly.

### Example

```
let f = async {
    1 + 2
};
let fut = async {
    f.await
};
```

Use instead:

```
let f = async {
    1 + 2
};
let fut = f;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.70.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_async_block)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/redundant_async_block.rs#L10)

redundant\_at\_rest\_pattern
[¶](#redundant_at_rest_pattern) 📋 complexity warn
------------------------------------------------------------------------------

### What it does

Checks for `[all @ ..]` patterns.

### Why is this bad?

In all cases, `all` works fine and can often make code simpler, as you possibly won’t need
to convert from say a `Vec` to a slice by dereferencing.

### Example

```
if let [all @ ..] = &*v {
    // NOTE: Type is a slice here
    println!("all elements: {all:#?}");
}
```

Use instead:

```
if let all = v {
    // NOTE: Type is a `Vec` here
    println!("all elements: {all:#?}");
}
// or
println!("all elements: {v:#?}");
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_at_rest_pattern)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/misc_early/mod.rs#L65)

redundant\_clone
[¶](#redundant_clone) 📋 nursery allow
------------------------------------------------------

### What it does

Checks for a redundant `clone()` (and its relatives) which clones an owned
value that is going to be dropped without further use.

### Why is this bad?

It is not always possible for the compiler to eliminate useless
allocations and deallocations generated by redundant `clone()`s.

### Known problems

False-negatives: analysis performed by this lint is conservative and limited.

### Example

```
{
    let x = Foo::new();
    call(x.clone());
    call(x.clone()); // this can just pass `x`
}

["lorem", "ipsum"].join(" ").to_string();

Path::new("/a/b").join("c").to_path_buf();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.32.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_clone)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/redundant_clone.rs#L19)

redundant\_closure
[¶](#redundant_closure) 📋 style warn
-------------------------------------------------------

### What it does

Checks for closures which just call another function where
the function can be called directly. `unsafe` functions, calls where types
get adjusted or where the callee is marked `#[track_caller]` are ignored.

### Why is this bad?

Needlessly creating a closure adds code for no benefit
and gives the optimizer more work.

### Example

```
xs.map(|x| foo(x))
```

Use instead:

```
// where `foo(_)` is a plain function that takes the exact argument type of `x`.
xs.map(foo)
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_closure)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/eta_reduction.rs#L20)

redundant\_closure\_call
[¶](#redundant_closure_call) 📋 complexity warn
-----------------------------------------------------------------------

### What it does

Detects closures called in the same expression where they
are defined.

### Why is this bad?

It is unnecessarily adding to the expression’s
complexity.

### Example

```
let a = (|| 42)();
```

Use instead:

```
let a = 42;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_closure_call)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/redundant_closure_call.rs#L17)

redundant\_closure\_for\_method\_calls
[¶](#redundant_closure_for_method_calls) 📋 pedantic allow
------------------------------------------------------------------------------------------------

### What it does

Checks for closures which only invoke a method on the closure
argument and can be replaced by referencing the method directly.

### Why is this bad?

It’s unnecessary to create the closure.

### Example

```
Some('a').map(|s| s.to_uppercase());
```

may be rewritten as

```
Some('a').map(char::to_uppercase);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.35.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_closure_for_method_calls)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/eta_reduction.rs#L46)

redundant\_comparisons
[¶](#redundant_comparisons) 📋 correctness deny
---------------------------------------------------------------------

### What it does

Checks for ineffective double comparisons against constants.

### Why is this bad?

Only one of the comparisons has any effect on the result, the programmer
probably intended to flip one of the comparison operators, or compare a
different value entirely.

### Example

```
if status_code <= 400 && status_code < 500 {}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_comparisons)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L908)

redundant\_else
[¶](#redundant_else) 📋 pedantic allow
-----------------------------------------------------

### What it does

Checks for `else` blocks that can be removed without changing semantics.

### Why is this bad?

The `else` block adds unnecessary indentation and verbosity.

### Known problems

Some may prefer to keep the `else` block for clarity.

### Example

```
fn my_func(count: u32) {
    if count == 0 {
        print!("Nothing to do");
        return;
    } else {
        print!("Moving on...");
    }
}
```

Use instead:

```
fn my_func(count: u32) {
    if count == 0 {
        print!("Nothing to do");
        return;
    }
    print!("Moving on...");
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.50.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_else)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/redundant_else.rs#L10)

redundant\_feature\_names
[¶](#redundant_feature_names) 📋 cargo allow
---------------------------------------------------------------------

### What it does

Checks for feature names with prefix `use-`, `with-` or suffix `-support`

### Why is this bad?

These prefixes and suffixes have no significant meaning.

### Example

```
[features]
default = ["use-abc", "with-def", "ghi-support"]
use-abc = []  // redundant
with-def = []   // redundant
ghi-support = []   // redundant
```

Use instead:

```
[features]
default = ["abc", "def", "ghi"]
abc = []
def = []
ghi = []
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.57.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_feature_names)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/cargo/mod.rs#L152)

redundant\_field\_names
[¶](#redundant_field_names) 📋 style warn
----------------------------------------------------------------

### What it does

Checks for fields in struct literals where shorthands
could be used.

### Why is this bad?

If the field and variable names are the same,
the field name is redundant.

### Example

```
let bar: u8 = 123;

struct Foo {
    bar: u8,
}

let foo = Foo { bar: bar };
```

the last line can be simplified to

```
let foo = Foo { bar };
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_field_names)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/redundant_field_names.rs#L8)

redundant\_guards
[¶](#redundant_guards) 📋 complexity warn
----------------------------------------------------------

### What it does

Checks for unnecessary guards in match expressions.

### Why is this bad?

It’s more complex and much less readable. Making it part of the pattern can improve
exhaustiveness checking as well.

### Example

```
match x {
    Some(x) if matches!(x, Some(1)) => ..,
    Some(x) if x == Some(2) => ..,
    _ => todo!(),
}
```

Use instead:

```
match x {
    Some(Some(1)) => ..,
    Some(Some(2)) => ..,
    _ => todo!(),
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_guards)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L634)

redundant\_iter\_cloned
[¶](#redundant_iter_cloned) 📋 perf warn
---------------------------------------------------------------

### What it does

Checks for calls to `Iterator::cloned` where the original value could be used
instead.

### Why is this bad?

It is not always possible for the compiler to eliminate useless allocations and
deallocations generated by redundant `clone()`s.

### Example

```
let x = vec![String::new()];
let _ = x.iter().cloned().map(|x| x.len());
```

Use instead:

```
let x = vec![String::new()];
let _ = x.iter().map(|x| x.len());
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.92.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_iter_cloned)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3335)

redundant\_locals
[¶](#redundant_locals) 📋 suspicious warn
----------------------------------------------------------

### What it does

Checks for redundant redefinitions of local bindings.

### Why is this bad?

Redundant redefinitions of local bindings do not change behavior other than variable’s lifetimes and are likely to be unintended.

These rebindings can be intentional to shorten the lifetimes of variables because they affect when the `Drop` implementation is called. Other than that, they do not affect your code’s meaning but they *may* affect `rustc`’s stack allocation.

### Example

```
let a = 0;
let a = a;

fn foo(b: i32) {
    let b = b;
}
```

Use instead:

```
let a = 0;
// no redefinition with the same name

fn foo(b: i32) {
  // no redefinition with the same name
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_locals)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/redundant_locals.rs#L13)

redundant\_pattern
[¶](#redundant_pattern) 📋 style warn
-------------------------------------------------------

### What it does

Checks for patterns in the form `name @ _`.

### Why is this bad?

It’s almost always more readable to just use direct
bindings.

### Example

```
match v {
    Some(x) => (),
    y @ _ => (),
}
```

Use instead:

```
match v {
    Some(x) => (),
    y => (),
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_pattern)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/misc_early/mod.rs#L95)

redundant\_pattern\_matching
[¶](#redundant_pattern_matching) 📋 style warn
--------------------------------------------------------------------------

### What it does

Lint for redundant pattern matching over `Result`, `Option`,
`std::task::Poll`, `std::net::IpAddr` or `bool`s

### Why is this bad?

It’s more concise and clear to just use the proper
utility function or using the condition directly

### Known problems

For suggestions involving bindings in patterns, this will change the drop order for the matched type.
Both `if let` and `while let` will drop the value at the end of the block, both `if` and `while` will drop the
value before entering the block. For most types this change will not matter, but for a few
types this will not be an acceptable change (e.g. locks). See the
[reference](https://doc.rust-lang.org/reference/destructors.html#drop-scopes) for more about
drop order.

### Example

```
if let Ok(_) = Ok::<i32, i32>(42) {}
if let Err(_) = Err::<i32, i32>(42) {}
if let None = None::<()> {}
if let Some(_) = Some(42) {}
if let Poll::Pending = Poll::Pending::<()> {}
if let Poll::Ready(_) = Poll::Ready(42) {}
if let IpAddr::V4(_) = IpAddr::V4(Ipv4Addr::LOCALHOST) {}
if let IpAddr::V6(_) = IpAddr::V6(Ipv6Addr::LOCALHOST) {}
match Ok::<i32, i32>(42) {
    Ok(_) => true,
    Err(_) => false,
};

let cond = true;
if let true = cond {}
matches!(cond, true);
```

The more idiomatic use would be:

```
if Ok::<i32, i32>(42).is_ok() {}
if Err::<i32, i32>(42).is_err() {}
if None::<()>.is_none() {}
if Some(42).is_some() {}
if Poll::Pending::<()>.is_pending() {}
if Poll::Ready(42).is_ready() {}
if IpAddr::V4(Ipv4Addr::LOCALHOST).is_ipv4() {}
if IpAddr::V6(Ipv6Addr::LOCALHOST).is_ipv6() {}
Ok::<i32, i32>(42).is_ok();

let cond = true;
if cond {}
cond;
```

### Past names

* if\_let\_redundant\_pattern\_matching

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.31.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_pattern_matching)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L664)

redundant\_pub\_crate
[¶](#redundant_pub_crate) 📋 nursery allow
---------------------------------------------------------------

### What it does

Checks for items declared `pub(crate)` that are not crate visible because they
are inside a private module.

### Why is this bad?

Writing `pub(crate)` is misleading when it’s redundant due to the parent
module’s visibility.

### Example

```
mod internal {
    pub(crate) fn internal_fn() { }
}
```

This function is not visible outside the module and it can be declared with `pub` or
private visibility

```
mod internal {
    pub fn internal_fn() { }
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.44.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_pub_crate)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/redundant_pub_crate.rs#L9)

redundant\_slicing
[¶](#redundant_slicing) 📋 complexity warn
------------------------------------------------------------

### What it does

Checks for redundant slicing expressions which use the full range, and
do not change the type.

### Why is this bad?

It unnecessarily adds complexity to the expression.

### Known problems

If the type being sliced has an implementation of `Index<RangeFull>`
that actually changes anything then it can’t be removed. However, this would be surprising
to people reading the code and should have a note with it.

### Example

```
fn get_slice(x: &[u32]) -> &[u32] {
    &x[..]
}
```

Use instead:

```
fn get_slice(x: &[u32]) -> &[u32] {
    x
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.51.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_slicing)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/redundant_slicing.rs#L38)

redundant\_static\_lifetimes
[¶](#redundant_static_lifetimes) 📋 style warn
--------------------------------------------------------------------------

### What it does

Checks for constants and statics with an explicit `'static` lifetime.

### Why is this bad?

Adding `'static` to every reference can create very
complicated types.

### Example

```
const FOO: &'static [(&'static str, &'static str, fn(&Bar) -> bool)] =
&[...]
static FOO: &'static [(&'static str, &'static str, fn(&Bar) -> bool)] =
&[...]
```

This code can be rewritten as

```
 const FOO: &[(&str, &str, fn(&Bar) -> bool)] = &[...]
 static FOO: &[(&str, &str, fn(&Bar) -> bool)] = &[...]
```

### Past names

* const\_static\_lifetime

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.37.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_static_lifetimes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/redundant_static_lifetimes.rs#L10)

redundant\_test\_prefix
[¶](#redundant_test_prefix) 📋 restriction allow
-----------------------------------------------------------------------

### What it does

Checks for test functions (functions annotated with `#[test]`) that are prefixed
with `test_` which is redundant.

### Why is this bad?

This is redundant because test functions are already annotated with `#[test]`.
Moreover, it clutters the output of `cargo test` since test functions are expanded as
`module::tests::test_use_case` in the output. Without the redundant prefix, the output
becomes `module::tests::use_case`, which is more readable.

### Example

```
#[cfg(test)]
mod tests {
  use super::*;

  #[test]
  fn test_use_case() {
      // test code
  }
}
```

Use instead:

```
#[cfg(test)]
mod tests {
  use super::*;

  #[test]
  fn use_case() {
      // test code
  }
}
```

### Note

Clippy can only lint compiled code. For this lint to trigger, you must configure `cargo clippy`
to include test compilation, for instance, by using flags such as `--tests` or `--all-targets`.

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.88.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_test_prefix)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/redundant_test_prefix.rs#L14)

redundant\_type\_annotations
[¶](#redundant_type_annotations) 📋 restriction allow
---------------------------------------------------------------------------------

### What it does

Warns about needless / redundant type annotations.

### Why restrict this?

Code without type annotations is shorter and in most cases
more idiomatic and easier to modify.

### Limitations

This lint doesn’t support:

* Generics
* Refs returned from anything else than a `MethodCall`
* Complex types (tuples, arrays, etc…)
* `Path` to anything else than a primitive type.

### Example

```
let foo: String = String::new();
```

Use instead:

```
let foo = String::new();
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+redundant_type_annotations)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/redundant_type_annotations.rs#L9)

ref\_as\_ptr
[¶](#ref_as_ptr) 📋 pedantic allow
----------------------------------------------

### What it does

Checks for casts of references to pointer using `as`
and suggests `std::ptr::from_ref` and `std::ptr::from_mut` instead.

### Why is this bad?

Using `as` casts may result in silently changing mutability or type.

### Example

```
let a_ref = &1;
let a_ptr = a_ref as *const _;
```

Use instead:

```
let a_ref = &1;
let a_ptr = std::ptr::from_ref(a_ref);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.78.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ref_as_ptr)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L765)

ref\_binding\_to\_reference
[¶](#ref_binding_to_reference) 📋 pedantic allow
---------------------------------------------------------------------------

### What it does

Checks for `ref` bindings which create a reference to a reference.

### Why is this bad?

The address-of operator at the use site is clearer about the need for a reference.

### Example

```
let x = Some("");
if let Some(ref x) = x {
    // use `x` here
}
```

Use instead:

```
let x = Some("");
if let Some(x) = x {
    // use `&x` here
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.54.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ref_binding_to_reference)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/dereference.rs#L118)

ref\_option
[¶](#ref_option) 📋 pedantic allow
---------------------------------------------

### What it does

Warns when a function signature uses `&Option<T>` instead of `Option<&T>`.

### Why is this bad?

More flexibility, better memory optimization, and more idiomatic Rust code.

`&Option<T>` in a function signature breaks encapsulation because the caller must own T
and move it into an Option to call with it. When returned, the owner must internally store
it as `Option<T>` in order to return it.
At a lower level, `&Option<T>` points to memory with the `presence` bit flag plus the `T` value,
whereas `Option<&T>` is usually [optimized](https://doc.rust-lang.org/1.81.0/std/option/index.html#representation)
to a single pointer, so it may be more optimal.

See this [YouTube video](https://www.youtube.com/watch?v=6c7pZYP_iIE) by
Logan Smith for an in-depth explanation of why this is important.

### Known problems

This lint recommends changing the function signatures, but it cannot
automatically change the function calls or the function implementations.

### Example

```
// caller uses  foo(&opt)
fn foo(a: &Option<String>) {}
fn bar(&self) -> &Option<String> { &None }
```

Use instead:

```
// caller should use  `foo1(opt.as_ref())`
fn foo1(a: Option<&String>) {}
// better yet, use string slice  `foo2(opt.as_deref())`
fn foo2(a: Option<&str>) {}
fn bar(&self) -> Option<&String> { None }
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.83.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ref_option)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/functions/mod.rs#L256)

ref\_option\_ref
[¶](#ref_option_ref) 📋 pedantic allow
------------------------------------------------------

### What it does

Checks for usage of `&Option<&T>`.

### Why is this bad?

Since `&` is Copy, it’s useless to have a
reference on `Option<&T>`.

### Known problems

It may be irrelevant to use this lint on
public API code as it will make a breaking change to apply it.

### Example

```
let x: &Option<&u32> = &Some(&0u32);
```

Use instead:

```
let x: Option<&u32> = Some(&0u32);
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ref_option_ref)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/ref_option_ref.rs#L9)

ref\_patterns
[¶](#ref_patterns) 📋 restriction allow
----------------------------------------------------

### What it does

Checks for usages of the `ref` keyword.

### Why restrict this?

The `ref` keyword can be confusing for people unfamiliar with it, and often
it is more concise to use `&` instead.

### Example

```
let opt = Some(5);
if let Some(ref foo) = opt {}
```

Use instead:

```
let opt = Some(5);
if let Some(foo) = &opt {}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.71.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+ref_patterns)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/ref_patterns.rs#L6)

regex\_creation\_in\_loops
[¶](#regex_creation_in_loops) 📋 perf warn
--------------------------------------------------------------------

### What it does

Checks for [regex](https://crates.io/crates/regex) compilation inside a loop with a literal.

### Why is this bad?

Compiling a regex is a much more expensive operation than using one, and a compiled regex can be used multiple times.
This is documented as an antipattern [on the regex documentation](https://docs.rs/regex/latest/regex/#avoid-re-compiling-regexes-especially-in-a-loop)

### Example

```
for haystack in haystacks {
    let regex = regex::Regex::new(MY_REGEX).unwrap();
    if regex.is_match(haystack) {
        // Perform operation
    }
}
```

can be replaced with

```
let regex = regex::Regex::new(MY_REGEX).unwrap();
for haystack in haystacks {
    if regex.is_match(haystack) {
        // Perform operation
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.84.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+regex_creation_in_loops)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/regex.rs#L40)

regex\_macro
[¶](#regex_macro) 📋 deprecated none
------------------------------------------------

### What it does

Nothing. This lint has been deprecated

### Deprecation reason

The `regex!` macro was removed from the regex crate in 2018.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Deprecated in: 1.47.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+regex_macro)

renamed\_function\_params
[¶](#renamed_function_params) 📋 restriction allow
---------------------------------------------------------------------------

### What it does

Lints when the name of function parameters from trait impl is
different than its default implementation.

### Why restrict this?

Using the default name for parameters of a trait method is more consistent.

### Example

```
struct A(u32);

impl PartialEq for A {
    fn eq(&self, b: &Self) -> bool {
        self.0 == b.0
    }
}
```

Use instead:

```
struct A(u32);

impl PartialEq for A {
    fn eq(&self, other: &Self) -> bool {
        self.0 == other.0
    }
}
```

### Configuration

* `allow-renamed-params-for`: List of trait paths to ignore when checking renamed function parameters.

#### Example

```
allow-renamed-params-for = [ "std::convert::From" ]
```

#### Noteworthy

* By default, the following traits are ignored: `From`, `TryFrom`, `FromStr`
* `".."` can be used as part of the list to indicate that the configured values should be appended to the
  default configuration of Clippy. By default, any configuration will replace the default value.

  (default: `["core::convert::From", "core::convert::TryFrom", "core::str::FromStr"]`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.80.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+renamed_function_params)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/functions/mod.rs#L303)

repeat\_once
[¶](#repeat_once) 📋 complexity warn
------------------------------------------------

### What it does

Checks for usage of `.repeat(1)` and suggest the following method for each types.

* `.to_string()` for `str`
* `.clone()` for `String`
* `.to_vec()` for `slice`

The lint will evaluate constant expressions and values as arguments of `.repeat(..)` and emit a message if
they are equivalent to `1`. (Related discussion in [rust-clippy#7306](https://github.com/rust-lang/rust-clippy/issues/7306))

### Why is this bad?

For example, `String.repeat(1)` is equivalent to `.clone()`. If cloning
the string is the intention behind this, `clone()` should be used.

### Example

```
fn main() {
    let x = String::from("hello world").repeat(1);
}
```

Use instead:

```
fn main() {
    let x = String::from("hello world").clone();
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.47.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+repeat_once)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3360)

repeat\_vec\_with\_capacity
[¶](#repeat_vec_with_capacity) 📋 suspicious warn
----------------------------------------------------------------------------

### What it does

Looks for patterns such as `vec![Vec::with_capacity(x); n]` or `iter::repeat(Vec::with_capacity(x))`.

### Why is this bad?

These constructs work by cloning the element, but cloning a `Vec<_>` does not
respect the old vector’s capacity and effectively discards it.

This makes `iter::repeat(Vec::with_capacity(x))` especially suspicious because the user most certainly
expected that the yielded `Vec<_>` will have the requested capacity, otherwise one can simply write
`iter::repeat(Vec::new())` instead and it will have the same effect.

Similarly for `vec![x; n]`, the element `x` is cloned to fill the vec.
Unlike `iter::repeat` however, the vec repeat macro does not have to clone the value `n` times
but just `n - 1` times, because it can reuse the passed value for the last slot.
That means that the last `Vec<_>` gets the requested capacity but all other ones do not.

### Example

```
let _: Vec<Vec<u8>> = vec![Vec::with_capacity(42); 123];
let _: Vec<Vec<u8>> = iter::repeat(Vec::with_capacity(42)).take(123).collect();
```

Use instead:

```
let _: Vec<Vec<u8>> = iter::repeat_with(|| Vec::with_capacity(42)).take(123).collect();
//                                      ^^^ this closure executes 123 times
//                                          and the vecs will have the expected capacity
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.76.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+repeat_vec_with_capacity)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/repeat_vec_with_capacity.rs#L24)

replace\_box
[¶](#replace_box) 📋 perf warn
------------------------------------------

### What it does

Detects assignments of `Default::default()` or `Box::new(value)`
to a place of type `Box<T>`.

### Why is this bad?

This incurs an extra heap allocation compared to assigning the boxed
storage.

### Example

```
let mut b = Box::new(1u32);
b = Default::default();
```

Use instead:

```
let mut b = Box::new(1u32);
*b = Default::default();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.92.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+replace_box)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/replace_box.rs#L18)

replace\_consts
[¶](#replace_consts) 📋 deprecated none
------------------------------------------------------

### What it does

Nothing. This lint has been deprecated

### Deprecation reason

`min_value` and `max_value` are now deprecated.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Deprecated in: 1.44.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+replace_consts)

repr\_packed\_without\_abi
[¶](#repr_packed_without_abi) 📋 suspicious warn
--------------------------------------------------------------------------

### What it does

Checks for items with `#[repr(packed)]`-attribute without ABI qualification

### Why is this bad?

Without qualification, `repr(packed)` implies `repr(Rust)`. The Rust-ABI is inherently unstable.
While this is fine as long as the type is accessed correctly within Rust-code, most uses
of `#[repr(packed)]` involve FFI and/or data structures specified by network-protocols or
other external specifications. In such situations, the unstable Rust-ABI implied in
`#[repr(packed)]` may lead to future bugs should the Rust-ABI change.

In case you are relying on a well defined and stable memory layout, qualify the type’s
representation using the `C`-ABI. Otherwise, if the type in question is only ever
accessed from Rust-code according to Rust’s rules, use the `Rust`-ABI explicitly.

### Example

```
#[repr(packed)]
struct NetworkPacketHeader {
    header_length: u8,
    header_version: u16
}
```

Use instead:

```
#[repr(C, packed)]
struct NetworkPacketHeader {
    header_length: u8,
    header_version: u16
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.85.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+repr_packed_without_abi)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/attrs/mod.rs#L331)

reserve\_after\_initialization
[¶](#reserve_after_initialization) 📋 complexity warn
-----------------------------------------------------------------------------------

### What it does

Informs the user about a more concise way to create a vector with a known capacity.

### Why is this bad?

The `Vec::with_capacity` constructor is less complex.

### Example

```
let mut v: Vec<usize> = vec![];
v.reserve(10);
```

Use instead:

```
let mut v: Vec<usize> = Vec::with_capacity(10);
```

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.74.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+reserve_after_initialization)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/reserve_after_initialization.rs#L12)

rest\_pat\_in\_fully\_bound\_structs
[¶](#rest_pat_in_fully_bound_structs) 📋 restriction allow
----------------------------------------------------------------------------------------------

### What it does

Checks for unnecessary ‘..’ pattern binding on struct when all fields are explicitly matched.

### Why restrict this?

Correctness and readability. It’s like having a wildcard pattern after
matching all enum variants explicitly.

### Example

```
let a = A { a: 5 };

match a {
    A { a: 5, .. } => {},
    _ => {},
}
```

Use instead:

```
match a {
    A { a: 5 } => {},
    _ => {},
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.43.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+rest_pat_in_fully_bound_structs)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L728)

rest\_pattern\_accessible\_field
[¶](#rest_pattern_accessible_field) 📋 restriction allow
----------------------------------------------------------------------------------------

### What it does

Disallow the use of rest patterns for accessible fields

### Why restrict this?

It might lead to unhandled fields when the struct changes.

### Example

```
struct S {
    a: u8,
    b: u8,
    c: u8,
}

let s = S { a: 1, b: 2, c: 3 };

let S { a, b, .. } = s;
```

Use instead:

```
struct S {
    a: u8,
    b: u8,
    c: u8,
}

let s = S { a: 1, b: 2, c: 3 };

let S { a, b, c: _ } = s;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.99.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+rest_pattern_accessible_field)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/rest_when_destructuring_struct.rs#L9)

result\_filter\_map
[¶](#result_filter_map) 📋 complexity warn
-------------------------------------------------------------

### What it does

Checks for iterators of `Result`s using `.filter(Result::is_ok).map(Result::unwrap)` that may
be replaced with a `.flatten()` call.

### Why is this bad?

`Result` implements `IntoIterator<Item = T>`. This means that `Result` can be flattened
automatically without suspicious-looking `unwrap` calls.

### Example

```
let _ = std::iter::empty::<Result<i32, ()>>().filter(Result::is_ok).map(Result::unwrap);
```

Use instead:

```
let _ = std::iter::empty::<Result<i32, ()>>().flatten();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.77.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+result_filter_map)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3392)

result\_large\_err
[¶](#result_large_err) 📋 perf warn
-----------------------------------------------------

### What it does

Checks for functions that return `Result` with an unusually large
`Err`-variant.

### Why is this bad?

A `Result` is at least as large as the `Err`-variant. While we
expect that variant to be seldom used, the compiler needs to reserve
and move that much memory every single time.
Furthermore, errors are often simply passed up the call-stack, making
use of the `?`-operator and its type-conversion mechanics. If the
`Err`-variant further up the call-stack stores the `Err`-variant in
question (as library code often does), it itself needs to be at least
as large, propagating the problem.

### Known problems

The size determined by Clippy is platform-dependent.

### Examples

```
pub enum ParseError {
    UnparsedBytes([u8; 512]),
    UnexpectedEof,
}

// The `Result` has at least 512 bytes, even in the `Ok`-case
pub fn parse() -> Result<(), ParseError> {
    Ok(())
}
```

should be

```
pub enum ParseError {
    UnparsedBytes(Box<[u8; 512]>),
    UnexpectedEof,
}

// The `Result` is slightly larger than a pointer
pub fn parse() -> Result<(), ParseError> {
    Ok(())
}
```

### Configuration

* `large-error-ignored`: A list of paths to types that should be ignored as overly large `Err`-variants in a
  `Result` returned from a function

  (default: `[]`)
* `large-error-threshold`: The maximum size of the `Err`-variant in a `Result` returned from a function

  (default: `128`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.65.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+result_large_err)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/functions/mod.rs#L337)

result\_map\_or\_into\_option
[¶](#result_map_or_into_option) 📋 style warn
--------------------------------------------------------------------------

### What it does

Checks for usage of `_.map_or(None, Some)`.

### Why is this bad?

Readability, this can be written more concisely as
`_.ok()`.

### Example

```
assert_eq!(Some(1), r.map_or(None, Some));
```

Use instead:

```
assert_eq!(Some(1), r.ok());
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.44.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+result_map_or_into_option)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3415)

result\_map\_unit\_fn
[¶](#result_map_unit_fn) 📋 complexity warn
----------------------------------------------------------------

### What it does

Checks for usage of `result.map(f)` where f is a function
or closure that returns the unit type `()`.

### Why is this bad?

Readability, this can be written more clearly with
an if let statement

### Example

```
let x: Result<String, String> = do_stuff();
x.map(log_err_msg);
x.map(|msg| log_err_msg(format_msg(msg)));
```

The correct use would be:

```
let x: Result<String, String> = do_stuff();
if let Ok(msg) = x {
    log_err_msg(msg);
};
if let Ok(msg) = x {
    log_err_msg(format_msg(msg));
};
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+result_map_unit_fn)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/map_unit_fn.rs#L53)

result\_unit\_err
[¶](#result_unit_err) 📋 style warn
----------------------------------------------------

### What it does

Checks for public functions that return a `Result`
with an `Err` type of `()`. It suggests using a custom type that
implements `std::error::Error`.

### Why is this bad?

Unit does not implement `Error` and carries no
further information about what went wrong.

### Known problems

Of course, this lint assumes that `Result` is used
for a fallible operation (which is after all the intended use). However
code may opt to (mis)use it as a basic two-variant-enum. In that case,
the suggestion is misguided, and the code should use a custom enum
instead.

### Examples

```
pub fn read_u8() -> Result<u8, ()> { Err(()) }
```

should become

```
use std::fmt;

#[derive(Debug)]
pub struct EndOfStream;

impl fmt::Display for EndOfStream {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "End of Stream")
    }
}

impl std::error::Error for EndOfStream { }

pub fn read_u8() -> Result<u8, EndOfStream> { Err(EndOfStream) }
```

Note that there are crates that simplify creating the error type, e.g.
[`thiserror`](https://docs.rs/thiserror).

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+result_unit_err)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/functions/mod.rs#L385)

return\_and\_then
[¶](#return_and_then) 📋 restriction allow
-----------------------------------------------------------

### What it does

Detect functions that end with `Option::and_then` or `Result::and_then`, and suggest using
the `?` operator instead.

### Why is this bad?

The `and_then` method is used to chain a computation that returns an `Option` or a `Result`.
This can be replaced with the `?` operator, which is more concise and idiomatic.

### Example

```
fn test(opt: Option<i32>) -> Option<i32> {
    opt.and_then(|n| {
        if n > 1 {
            Some(n + 1)
        } else {
            None
       }
    })
}
```

Use instead:

```
fn test(opt: Option<i32>) -> Option<i32> {
    let n = opt?;
    if n > 1 {
        Some(n + 1)
    } else {
        None
    }
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.86.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+return_and_then)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3440)

return\_self\_not\_must\_use
[¶](#return_self_not_must_use) 📋 pedantic allow
----------------------------------------------------------------------------

### What it does

This lint warns when a method returning `Self` doesn’t have the `#[must_use]` attribute.

### Why is this bad?

Methods returning `Self` often create new values, having the `#[must_use]` attribute
prevents users from “forgetting” to use the newly created value.

The `#[must_use]` attribute can be added to the type itself to ensure that instances
are never forgotten. Functions returning a type marked with `#[must_use]` will not be
linted, as the usage is already enforced by the type attribute.

### Limitations

This lint is only applied on methods taking a `self` argument. It would be mostly noise
if it was added on constructors for example.

### Example

```
pub struct Bar;
impl Bar {
    // Missing attribute
    pub fn bar(&self) -> Self {
        Self
    }
}
```

Use instead:

```
// It's better to have the `#[must_use]` attribute on the method like this:
pub struct Bar;
impl Bar {
    #[must_use]
    pub fn bar(&self) -> Self {
        Self
    }
}

// Or on the type definition like this:
#[must_use]
pub struct Bar;
impl Bar {
    pub fn bar(&self) -> Self {
        Self
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.59.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+return_self_not_must_use)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/return_self_not_must_use.rs#L11)

reversed\_empty\_ranges
[¶](#reversed_empty_ranges) 📋 correctness deny
----------------------------------------------------------------------

### What it does

Checks for range expressions `x..y` where both `x` and `y`
are constant and `x` is greater to `y`. Also triggers if `x` is equal to `y` when they are conditions to a `for` loop.

### Why is this bad?

Empty ranges yield no values so iterating them is a no-op.
Moreover, trying to use a reversed range to index a slice will panic at run-time.

### Example

```
fn main() {
    (10..=0).for_each(|x| println!("{}", x));

    let arr = [1, 2, 3, 4, 5];
    let sub = &arr[3..1];
}
```

Use instead:

```
fn main() {
    (0..=10).rev().for_each(|x| println!("{}", x));

    let arr = [1, 2, 3, 4, 5];
    let sub = &arr[1..3];
}
```

### Past names

* reverse\_range\_loop

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.45.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+reversed_empty_ranges)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/ranges.rs#L141)

same\_functions\_in\_if\_condition
[¶](#same_functions_in_if_condition) 📋 pedantic allow
----------------------------------------------------------------------------------------

### What it does

Checks for consecutive `if`s with the same function call.

### Why is this bad?

This is probably a copy & paste error.
Despite the fact that function can have side effects and `if` works as
intended, such an approach is implicit and can be considered a “code smell”.

### Example

```
if foo() == bar {
    …
} else if foo() == bar {
    …
}
```

This probably should be:

```
if foo() == bar {
    …
} else if foo() == baz {
    …
}
```

or if the original code was not a typo and called function mutates a state,
consider move the mutation out of the `if` condition to avoid similarity to
a copy & paste error:

```
let first = foo();
if first == bar {
    …
} else {
    let second = foo();
    if second == bar {
    …
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.41.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+same_functions_in_if_condition)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/ifs/mod.rs#L119)

same\_item\_push
[¶](#same_item_push) 📋 style warn
--------------------------------------------------

### What it does

Checks whether a for loop is being used to push a constant
value into a Vec.

### Why is this bad?

This kind of operation can be expressed more succinctly with
`vec![item; SIZE]` or `vec.resize(NEW_SIZE, item)` and using these alternatives may also
have better performance.

### Example

```
let item1 = 2;
let item2 = 3;
let mut vec: Vec<u8> = Vec::new();
for _ in 0..20 {
    vec.push(item1);
}
for _ in 0..30 {
    vec.push(item2);
}
```

Use instead:

```
let item1 = 2;
let item2 = 3;
let mut vec: Vec<u8> = vec![item1; 20];
vec.resize(20 + 30, item2);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.47.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+same_item_push)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L606)

same\_length\_and\_capacity
[¶](#same_length_and_capacity) 📋 pedantic allow
---------------------------------------------------------------------------

### What it does

Checks for usages of `Vec::from_raw_parts` and `String::from_raw_parts`
where the same expression is used for the length and the capacity.

### Why is this bad?

If the same expression is being passed for the length and
capacity, it is most likely a semantic error. In the case of a
Vec, for example, the only way to end up with one that has
the same length and capacity is by going through a boxed slice,
e.g. `Box::from(some_vec)`, which shrinks the capacity to match
the length.

### Example

```
#![feature(vec_into_raw_parts)]
let mut original: Vec::<i32> = Vec::with_capacity(20);
original.extend([1, 2, 3, 4, 5]);

let (ptr, mut len, cap) = original.into_raw_parts();

// I will add three more integers:
unsafe {
   let ptr = ptr as *mut i32;

   for i in 6..9 {
       *ptr.add(i - 1) = i as i32;
       len += 1;
   }
}

// But I forgot the capacity was separate from the length:
let reconstructed = unsafe { Vec::from_raw_parts(ptr, len, len) };
```

Use instead:

```
#![feature(vec_into_raw_parts)]
let mut original: Vec::<i32> = Vec::with_capacity(20);
original.extend([1, 2, 3, 4, 5]);

let (ptr, mut len, cap) = original.into_raw_parts();

// I will add three more integers:
unsafe {
   let ptr = ptr as *mut i32;

   for i in 6..9 {
       *ptr.add(i - 1) = i as i32;
       len += 1;
   }
}

// This time, leverage the previously saved capacity:
let reconstructed = unsafe { Vec::from_raw_parts(ptr, len, cap) };
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.94.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+same_length_and_capacity)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/same_length_and_capacity.rs#L9)

same\_name\_method
[¶](#same_name_method) 📋 restriction allow
-------------------------------------------------------------

### What it does

It lints if a struct has two methods with the same name:
one from a trait, another not from a trait.

### Why restrict this?

Confusing.

### Example

```
trait T {
    fn foo(&self) {}
}

struct S;

impl T for S {
    fn foo(&self) {}
}

impl S {
    fn foo(&self) {}
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.57.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+same_name_method)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/same_name_method.rs#L11)

search\_is\_some
[¶](#search_is_some) 📋 nursery allow
-----------------------------------------------------

### What it does

Checks for an iterator or string search (such as `find()`,
`position()`, or `rposition()`) followed by a call to `is_some()` or `is_none()`.

### Why is this bad?

Readability, this can be written more concisely as:

* `_.any(_)`, or `_.contains(_)` for `is_some()`,
* `!_.any(_)`, or `!_.contains(_)` for `is_none()`.

### Example

```
let vec = vec![1];
vec.iter().find(|x| **x == 0).is_some();

"hello world".find("world").is_none();
```

Use instead:

```
let vec = vec![1];
vec.iter().any(|x| *x == 0);

!"hello world".contains("world");
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+search_is_some)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3479)

seek\_from\_current
[¶](#seek_from_current) 📋 complexity warn
-------------------------------------------------------------

### What it does

Checks if the `seek` method of the `Seek` trait is called with `SeekFrom::Current(0)`,
and if it is, suggests using `stream_position` instead.

### Why is this bad?

Readability. Use dedicated method.

### Example

```
use std::fs::File;
use std::io::{self, Write, Seek, SeekFrom};

fn main() -> io::Result<()> {
    let mut f = File::create("foo.txt")?;
    f.write_all(b"Hello")?;
    eprintln!("Written {} bytes", f.seek(SeekFrom::Current(0))?);

    Ok(())
}
```

Use instead:

```
use std::fs::File;
use std::io::{self, Write, Seek, SeekFrom};

fn main() -> io::Result<()> {
    let mut f = File::create("foo.txt")?;
    f.write_all(b"Hello")?;
    eprintln!("Written {} bytes", f.stream_position()?);

    Ok(())
}
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.67.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+seek_from_current)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3510)

seek\_to\_start\_instead\_of\_rewind
[¶](#seek_to_start_instead_of_rewind) 📋 complexity warn
--------------------------------------------------------------------------------------------

### What it does

Checks for jumps to the start of a stream that implements `Seek`
and uses the `seek` method providing `Start` as parameter.

### Why is this bad?

Readability. There is a specific method that was implemented for
this exact scenario.

### Example

```
fn foo<T: io::Seek>(t: &mut T) {
    t.seek(io::SeekFrom::Start(0));
}
```

Use instead:

```
fn foo<T: io::Seek>(t: &mut T) {
    t.rewind();
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.67.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+seek_to_start_instead_of_rewind)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3553)

self\_assignment
[¶](#self_assignment) 📋 correctness deny
---------------------------------------------------------

### What it does

Checks for explicit self-assignments.

### Why is this bad?

Self-assignments are redundant and unlikely to be
intentional.

### Known problems

If expression contains any deref coercions or
indexing operations they are assumed not to have any side effects.

### Example

```
struct Event {
    x: i32,
}

fn copy_position(a: &mut Event, b: &Event) {
    a.x = a.x;
}
```

Should be:

```
struct Event {
    x: i32,
}

fn copy_position(a: &mut Event, b: &Event) {
    a.x = b.x;
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.48.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+self_assignment)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L928)

self\_named\_constructors
[¶](#self_named_constructors) 📋 style warn
--------------------------------------------------------------------

### What it does

Warns when constructors have the same name as their types.

### Why is this bad?

Repeating the name of the type is redundant.

### Example

```
struct Foo {}

impl Foo {
    pub fn foo() -> Foo {
        Foo {}
    }
}
```

Use instead:

```
struct Foo {}

impl Foo {
    pub fn new() -> Foo {
        Foo {}
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.55.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+self_named_constructors)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/self_named_constructors.rs#L7)

self\_named\_module\_files
[¶](#self_named_module_files) 📋 restriction allow
----------------------------------------------------------------------------

### What it does

Checks that module layout uses only `mod.rs` files.

### Why restrict this?

Having multiple module layout styles in a project can be confusing.

### Example

```
src/
  stuff/
    stuff_files.rs
  stuff.rs
  lib.rs
```

Use instead:

```
src/
  stuff/
    stuff_files.rs
    mod.rs
  lib.rs
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.57.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+self_named_module_files)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/module_style.rs#L72)

self\_only\_used\_in\_recursion
[¶](#self_only_used_in_recursion) 📋 pedantic allow
----------------------------------------------------------------------------------

### What it does

Checks for `self` receiver that is only used in recursion with no side-effects.

### Why is this bad?

It may be possible to remove the `self` argument, allowing the function to be
used without an object of type `Self`.

### Example

```
struct Foo;
impl Foo {
    fn f(&self, n: u32) -> u32 {
        if n == 0 {
            1
        } else {
            n * self.f(n - 1)
        }
    }
}
```

Use instead:

```
struct Foo;
impl Foo {
    fn f(n: u32) -> u32 {
        if n == 0 {
            1
        } else {
            n * Self::f(n - 1)
        }
    }
}
```

### Known problems

Too many code paths in the linting code are currently untested and prone to produce false
positives or are prone to have performance implications.

In some cases, this would not catch all useless arguments.

```
struct Foo;
impl Foo {
    fn foo(&self, a: usize) -> usize {
        let f = |x| x;

        if a == 0 {
            1
        } else {
            f(self).foo(a)
        }
    }
}
```

For example, here `self` is only used in recursion, but the lint would not catch it.

List of some examples that can not be caught:

* binary operation of non-primitive types
* closure usage
* some `break` relative operations
* struct pattern binding

Also, when you recurse the function name with path segments, it is not possible to detect.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.92.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+self_only_used_in_recursion)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/only_used_in_recursion.rs#L89)

semicolon\_if\_nothing\_returned
[¶](#semicolon_if_nothing_returned) 📋 pedantic allow
-------------------------------------------------------------------------------------

### What it does

Looks for blocks of expressions and fires if the last expression returns
`()` but is not followed by a semicolon.

### Why is this bad?

The semicolon might be optional but when extending the block with new
code, it doesn’t require a change in previous last line.

### Example

```
fn main() {
    println!("Hello world")
}
```

Use instead:

```
fn main() {
    println!("Hello world");
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.52.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+semicolon_if_nothing_returned)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/semicolon_if_nothing_returned.rs#L9)

semicolon\_inside\_block
[¶](#semicolon_inside_block) 📋 restriction allow
-------------------------------------------------------------------------

### What it does

Suggests moving the semicolon after a block to the inside of the block, after its last
expression.

### Why restrict this?

For consistency it’s best to have the semicolon inside/outside the block. Either way is fine
and this lint suggests inside the block.
Take a look at `semicolon_outside_block` for the other alternative.

### Example

```
unsafe { f(x) };
```

Use instead:

```
unsafe { f(x); }
```

### Configuration

* `semicolon-inside-block-ignore-singleline`: Whether to lint only if it’s multiline.

  (default: `false`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.68.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+semicolon_inside_block)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/semicolon_block.rs#L9)

semicolon\_outside\_block
[¶](#semicolon_outside_block) 📋 restriction allow
---------------------------------------------------------------------------

### What it does

Suggests moving the semicolon from a block’s final expression outside of the block.

### Why restrict this?

For consistency it’s best to have the semicolon inside/outside the block. Either way is fine
and this lint suggests outside the block.
Take a look at `semicolon_inside_block` for the other alternative.

### Example

```
unsafe { f(x); }
```

Use instead:

```
unsafe { f(x) };
```

### Configuration

* `semicolon-outside-block-ignore-multiline`: Whether to lint only if it’s singleline.

  (default: `false`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.68.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+semicolon_outside_block)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/semicolon_block.rs#L39)

separated\_literal\_suffix
[¶](#separated_literal_suffix) 📋 restriction allow
-----------------------------------------------------------------------------

### What it does

Warns if literal suffixes are separated by an underscore.
To enforce separated literal suffix style,
see the `unseparated_literal_suffix` lint.

### Why restrict this?

Suffix style should be consistent.

### Example

```
123832_i32
```

Use instead:

```
123832i32
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.58.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+separated_literal_suffix)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/misc_early/mod.rs#L126)

serde\_api\_misuse
[¶](#serde_api_misuse) 📋 correctness deny
------------------------------------------------------------

### What it does

Checks for misuses of the serde API.

### Why is this bad?

Serde is very finicky about how its API should be
used, but the type system can’t be used to enforce it (yet?).

### Example

Implementing `Visitor::visit_string` but not
`Visitor::visit_str`.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+serde_api_misuse)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/serde_api.rs#L6)

set\_contains\_or\_insert
[¶](#set_contains_or_insert) 📋 nursery allow
----------------------------------------------------------------------

### What it does

Checks for usage of `contains` to see if a value is not present
in a set like `HashSet` or `BTreeSet`, followed by an `insert`.

### Why is this bad?

Using just `insert` and checking the returned `bool` is more efficient.

### Known problems

In case the value that wants to be inserted is borrowed and also expensive or impossible
to clone. In such a scenario, the developer might want to check with `contains` before inserting,
to avoid the clone. In this case, it will report a false positive.

### Example

```
use std::collections::HashSet;
let mut set = HashSet::new();
let value = 5;
if !set.contains(&value) {
    set.insert(value);
    println!("inserted {value:?}");
}
```

Use instead:

```
use std::collections::HashSet;
let mut set = HashSet::new();
let value = 5;
if set.insert(&value) {
    println!("inserted {value:?}");
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.81.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+set_contains_or_insert)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/set_contains_or_insert.rs#L12)

shadow\_reuse
[¶](#shadow_reuse) 📋 restriction allow
----------------------------------------------------

### What it does

Checks for bindings that shadow other bindings already in
scope, while reusing the original value.

### Why restrict this?

Some argue that name shadowing like this hurts readability,
because a value may be bound to different things depending on position in
the code.

See also `shadow_same` and `shadow_unrelated` for other restrictions on shadowing.

### Example

```
let x = 2;
let x = x + 1;
```

use different variable name:

```
let x = 2;
let y = x + 1;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+shadow_reuse)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/shadow.rs#L17)

shadow\_same
[¶](#shadow_same) 📋 restriction allow
--------------------------------------------------

### What it does

Checks for bindings that shadow other bindings already in
scope, while just changing reference level or mutability.

### Why restrict this?

To require that what are formally distinct variables be given distinct names.

See also `shadow_reuse` and `shadow_unrelated` for other restrictions on shadowing.

### Example

```
let x = &x;
```

Use instead:

```
let y = &x; // use different variable name
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+shadow_same)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/shadow.rs#L45)

shadow\_unrelated
[¶](#shadow_unrelated) 📋 restriction allow
------------------------------------------------------------

### What it does

Checks for bindings that shadow other bindings already in
scope, either without an initialization or with one that does not even use
the original value.

### Why restrict this?

Shadowing a binding with a closely related one is part of idiomatic Rust,
but shadowing a binding by accident with an unrelated one may indicate a mistake.

Additionally, name shadowing in general can hurt readability, especially in
large code bases, because it is easy to lose track of the active binding at
any place in the code. If linting against all shadowing is desired, you may wish
to use the `shadow_same` and `shadow_reuse` lints as well.

### Example

```
let x = y;
let x = z; // shadows the earlier binding
```

Use instead:

```
let x = y;
let w = z; // use different variable name
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+shadow_unrelated)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/shadow.rs#L72)

short\_circuit\_statement
[¶](#short_circuit_statement) 📋 complexity warn
-------------------------------------------------------------------------

### What it does

Checks for the use of short circuit boolean conditions as
a
statement.

### Why is this bad?

Using a short circuit boolean condition as a statement
may hide the fact that the second part is executed or not depending on the
outcome of the first part.

### Example

```
f() && g(); // We should write `if f() { g(); }`.
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+short_circuit_statement)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/misc.rs#L12)

should\_assert\_eq
[¶](#should_assert_eq) 📋 deprecated none
-----------------------------------------------------------

### What it does

Nothing. This lint has been deprecated

### Deprecation reason

`assert!(a == b)` can now print the values the same way `assert\_eq!(a, b) can.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Deprecated in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+should_assert_eq)

should\_implement\_trait
[¶](#should_implement_trait) 📋 style warn
------------------------------------------------------------------

### What it does

Checks for methods that should live in a trait
implementation of a `std` trait (see [llogiq’s blog
post](http://llogiq.github.io/2015/07/30/traits.html) for further
information) instead of an inherent implementation.

### Why is this bad?

Implementing the traits improve ergonomics for users of
the code, often with very little cost. Also people seeing a `mul(...)`
method
may expect `*` to work equally, so you should have good reason to disappoint
them.

### Example

```
struct X;
impl X {
    fn add(&self, other: &X) -> X {
        // ..
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+should_implement_trait)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3584)

should\_panic\_without\_expect
[¶](#should_panic_without_expect) 📋 pedantic allow
---------------------------------------------------------------------------------

### What it does

Checks for `#[should_panic]` attributes without specifying the expected panic message.

### Why is this bad?

The expected panic message should be specified to ensure that the test is actually
panicking with the expected message, and not another unrelated panic.

### Example

```
fn random() -> i32 { 0 }

#[should_panic]
#[test]
fn my_test() {
    let _ = 1 / random();
}
```

Use instead:

```
fn random() -> i32 { 0 }

#[should_panic = "attempt to divide by zero"]
#[test]
fn my_test() {
    let _ = 1 / random();
}
```

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.74.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+should_panic_without_expect)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/attrs/mod.rs#L369)

significant\_drop\_in\_scrutinee
[¶](#significant_drop_in_scrutinee) 📋 nursery allow
------------------------------------------------------------------------------------

### What it does

Checks for temporaries returned from function calls in a match scrutinee that have the
`clippy::has_significant_drop` attribute.

### Why is this bad?

The `clippy::has_significant_drop` attribute can be added to types whose Drop impls have
an important side-effect, such as unlocking a mutex, making it important for users to be
able to accurately understand their lifetimes. When a temporary is returned in a function
call in a match scrutinee, its lifetime lasts until the end of the match block, which may
be surprising.

For `Mutex`es this can lead to a deadlock. This happens when the match scrutinee uses a
function call that returns a `MutexGuard` and then tries to lock again in one of the match
arms. In that case the `MutexGuard` in the scrutinee will not be dropped until the end of
the match block and thus will not unlock.

### Example

```
let mutex = Mutex::new(State {});

match mutex.lock().unwrap().foo() {
    true => {
        mutex.lock().unwrap().bar(); // Deadlock!
    }
    false => {}
};

println!("All done!");
```

Use instead:

```
let mutex = Mutex::new(State {});

let is_foo = mutex.lock().unwrap().foo();
match is_foo {
    true => {
        mutex.lock().unwrap().bar();
    }
    false => {}
};

println!("All done!");
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.60.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+significant_drop_in_scrutinee)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L762)

significant\_drop\_tightening
[¶](#significant_drop_tightening) 📋 nursery allow
-------------------------------------------------------------------------------

### What it does

Searches for elements marked with `#[clippy::has_significant_drop]` that could be early
dropped but are in fact dropped at the end of their scopes. In other words, enforces the
“tightening” of their possible lifetimes.

### Why is this bad?

Elements marked with `#[clippy::has_significant_drop]` are generally synchronizing
primitives that manage shared resources, as such, it is desired to release them as soon as
possible to avoid unnecessary resource contention.

### Example

```
fn main() {
  let lock = some_sync_resource.lock();
  let owned_rslt = lock.do_stuff_with_resource();
  // Only `owned_rslt` is needed but `lock` is still held.
  do_heavy_computation_that_takes_time(owned_rslt);
}
```

Use instead:

```
fn main() {
    let owned_rslt = some_sync_resource.lock().do_stuff_with_resource();
    do_heavy_computation_that_takes_time(owned_rslt);
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.69.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+significant_drop_tightening)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/significant_drop_tightening.rs#L18)

similar\_names
[¶](#similar_names) 📋 pedantic allow
---------------------------------------------------

### What it does

Checks for names that are very similar and thus confusing. In particular,
the lint checks for names with a single character change.

It does not warn about names that have a single additional character at
the beginning nor the end; only insertions in the middle are considered.

Note: this lint looks for similar names throughout each
scope. To allow it, you need to allow it on the scope
level, not on the name that is reported.

### Why is this bad?

It’s hard to distinguish between names that differ only
by a single character.

### Example

```
let checked_exp = something;
let checked_eap = something_else;
```

### Example 2

```
let orange = val;
let ornange = val2;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+similar_names)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/non_expressive_names.rs#L52)

single\_call\_fn
[¶](#single_call_fn) 📋 restriction allow
---------------------------------------------------------

### What it does

Checks for functions that are only used once. Does not lint tests.

### Why restrict this?

If a function is only used once (perhaps because it used to be used more widely),
then the code could be simplified by moving that function’s code into its caller.

However, there are reasons not to do this everywhere:

* Splitting a large function into multiple parts often improves readability
  by giving names to its parts.
* A function’s signature might serve a necessary purpose, such as constraining
  the type of a closure passed to it.
* Generic functions might call non-generic functions to reduce duplication
  in the produced machine code.

If this lint is used, prepare to `#[allow]` it a lot.

### Example

```
pub fn a<T>(t: &T)
where
    T: AsRef<str>,
{
    a_inner(t.as_ref())
}

fn a_inner(t: &str) {
    /* snip */
}
```

Use instead:

```
pub fn a<T>(t: &T)
where
    T: AsRef<str>,
{
    let t = t.as_ref();
    /* snip */
}
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+single_call_fn)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/single_call_fn.rs#L11)

single\_char\_add\_str
[¶](#single_char_add_str) 📋 style warn
-------------------------------------------------------------

### What it does

Warns when using `push_str`/`insert_str` with a single-character string literal
where `push`/`insert` with a `char` would work fine.

### Why is this bad?

It’s less clear that we are pushing a single character.

### Example

```
string.insert_str(0, "R");
string.push_str("R");
```

Use instead:

```
string.insert(0, 'R');
string.push('R');
```

### Past names

* single\_char\_push\_str

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+single_char_add_str)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3614)

single\_char\_lifetime\_names
[¶](#single_char_lifetime_names) 📋 restriction allow
----------------------------------------------------------------------------------

### What it does

Checks for lifetimes with names which are one character
long.

### Why restrict this?

A single character is likely not enough to express the
purpose of a lifetime. Using a longer name can make code
easier to understand.

### Known problems

Rust programmers and learning resources tend to use single
character lifetimes, so this lint is at odds with the
ecosystem at large. In addition, the lifetime’s purpose may
be obvious or, rarely, expressible in one character.

### Example

```
struct DiagnosticCtx<'a> {
    source: &'a str,
}
```

Use instead:

```
struct DiagnosticCtx<'src> {
    source: &'src str,
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.60.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+single_char_lifetime_names)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/single_char_lifetime_names.rs#L5)

single\_char\_pattern
[¶](#single_char_pattern) 📋 pedantic allow
----------------------------------------------------------------

### What it does

Checks for string methods that receive a single-character
`str` as an argument, e.g., `_.split("x")`.

### Why is this bad?

While this can make a perf difference on some systems,
benchmarks have proven inconclusive. But at least using a
char literal makes it clear that we are looking at a single
character.

### Known problems

Does not catch multi-byte unicode characters. This is by
design, on many machines, splitting by a non-ascii char is
actually slower. Please do your own measurements instead of
relying solely on the results of this lint.

### Example

```
_.split("x");
```

Use instead:

```
_.split('x');
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+single_char_pattern)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/string_patterns.rs#L42)

single\_component\_path\_imports
[¶](#single_component_path_imports) 📋 style warn
---------------------------------------------------------------------------------

### What it does

Checking for imports with single component use path.

### Why is this bad?

Import with single component use path such as `use cratename;`
is not necessary, and thus should be removed.

### Example

```
use regex;

fn main() {
    regex::Regex::new(r"^\d{4}-\d{2}-\d{2}$").unwrap();
}
```

Better as

```
fn main() {
    regex::Regex::new(r"^\d{4}-\d{2}-\d{2}$").unwrap();
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.43.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+single_component_path_imports)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/single_component_path_imports.rs#L11)

single\_element\_loop
[¶](#single_element_loop) 📋 complexity warn
-----------------------------------------------------------------

### What it does

Checks whether a for loop has a single element.

### Why is this bad?

There is no reason to have a loop of a
single element.

### Example

```
let item1 = 2;
for item in &[item1] {
    println!("{}", item);
}
```

Use instead:

```
let item1 = 2;
let item = &item1;
println!("{}", item);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+single_element_loop)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L642)

single\_match
[¶](#single_match) 📋 style warn
---------------------------------------------

### What it does

Checks for matches with a single arm where an `if let`
will usually suffice.

This intentionally does not lint if there are comments
inside of the other arm, so as to allow the user to document
why having another explicit pattern with an empty body is necessary,
or because the comments need to be preserved for other reasons.

### Why is this bad?

Just readability – `if let` nests less than a `match`.

### Example

```
match x {
    Some(ref foo) => bar(foo),
    _ => (),
}
```

Use instead:

```
if let Some(ref foo) = x {
    bar(foo);
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+single_match)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L828)

single\_match\_else
[¶](#single_match_else) 📋 pedantic allow
------------------------------------------------------------

### What it does

Checks for matches with two arms where an `if let else` will
usually suffice.

### Why is this bad?

Just readability – `if let` nests less than a `match`.

### Known problems

Personal style preferences may differ.

### Example

Using `match`:

```
match x {
    Some(ref foo) => bar(foo),
    _ => bar(&other_ref),
}
```

Using `if let` with `else`:

```
if let Some(ref foo) = x {
    bar(foo);
} else {
    bar(&other_ref);
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+single_match_else)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L865)

single\_option\_map
[¶](#single_option_map) 📋 nursery allow
-----------------------------------------------------------

### What it does

Checks for functions with method calls to `.map(_)` on an arg
of type `Option` as the outermost expression.

### Why is this bad?

Taking and returning an `Option<T>` may require additional
`Some(_)` and `unwrap` if all you have is a `T`.

### Example

```
fn double(param: Option<u32>) -> Option<u32> {
    param.map(|x| x * 2)
}
```

Use instead:

```
fn double(param: u32) -> u32 {
    param * 2
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.87.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+single_option_map)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/single_option_map.rs#L11)

single\_range\_in\_vec\_init
[¶](#single_range_in_vec_init) 📋 suspicious warn
-----------------------------------------------------------------------------

### What it does

Checks for `Vec` or array initializations that contain only one range.

### Why is this bad?

This is almost always incorrect, as it will result in a `Vec` that has only one element.
Almost always, the programmer intended for it to include all elements in the range or for
the end of the range to be the length instead.

### Example

```
let x = [0..200];
```

Use instead:

```
// If it was intended to include every element in the range...
let x = (0..200).collect::<Vec<i32>>();
// ...Or if 200 was meant to be the len
let x = [0; 200];
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+single_range_in_vec_init)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/single_range_in_vec_init.rs#L13)

size\_of\_in\_element\_count
[¶](#size_of_in_element_count) 📋 correctness deny
------------------------------------------------------------------------------

### What it does

Detects expressions where
`size_of::<T>` or `size_of_val::<T>` is used as a
count of elements of type `T`

### Why is this bad?

These functions expect a count
of `T` and not a number of bytes

### Example

```
const SIZE: usize = 128;
let x = [2u8; SIZE];
let mut y = [2u8; SIZE];
unsafe { copy_nonoverlapping(x.as_ptr(), y.as_mut_ptr(), size_of::<u8>() * SIZE) };
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.50.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+size_of_in_element_count)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/size_of_in_element_count.rs#L8)

size\_of\_ref
[¶](#size_of_ref) 📋 suspicious warn
-------------------------------------------------

### What it does

Checks for calls to `size_of_val()` where the argument is
a reference to a reference.

### Why is this bad?

Calling `size_of_val()` with a reference to a reference as the argument
yields the size of the reference-type, not the size of the value behind
the reference.

### Example

```
struct Foo {
    buffer: [u8],
}

impl Foo {
    fn size(&self) -> usize {
        // Note that `&self` as an argument is a `&&Foo`: Because `self`
        // is already a reference, `&self` is a double-reference.
        // The return value of `size_of_val()` therefore is the
        // size of the reference-type, not the size of `self`.
        size_of_val(&self)
    }
}
```

Use instead:

```
struct Foo {
    buffer: [u8],
}

impl Foo {
    fn size(&self) -> usize {
        // Correct
        size_of_val(self)
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.68.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+size_of_ref)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/size_of_ref.rs#L8)

skip\_while\_next
[¶](#skip_while_next) 📋 complexity warn
---------------------------------------------------------

### What it does

Checks for usage of `_.skip_while(condition).next()`.

### Why is this bad?

Readability, this can be written more concisely as
`_.find(!condition)`.

### Example

```
vec.iter().skip_while(|x| **x == 0).next();
```

Use instead:

```
vec.iter().find(|x| **x != 0);
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.42.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+skip_while_next)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3641)

sliced\_string\_as\_bytes
[¶](#sliced_string_as_bytes) 📋 perf warn
------------------------------------------------------------------

### What it does

Checks for string slices immediately followed by `as_bytes`.

### Why is this bad?

It involves doing an unnecessary UTF-8 alignment check which is less efficient, and can cause a panic.

### Known problems

In some cases, the UTF-8 validation and potential panic from string slicing may be required for
the code’s correctness. If you need to ensure the slice boundaries fall on valid UTF-8 character
boundaries, the original form (`s[1..5].as_bytes()`) should be preferred.

### Example

```
let s = "Lorem ipsum";
s[1..5].as_bytes();
```

Use instead:

```
let s = "Lorem ipsum";
&s.as_bytes()[1..5];
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.86.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+sliced_string_as_bytes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3666)

slow\_vector\_initialization
[¶](#slow_vector_initialization) 📋 perf warn
-------------------------------------------------------------------------

### What it does

Checks slow zero-filled vector initialization

### Why is this bad?

These structures are non-idiomatic and less efficient than simply using
`vec![0; len]`.

Specifically, for `vec![0; len]`, the compiler can use a specialized type of allocation
that also zero-initializes the allocated memory in the same call
(see: [alloc\_zeroed](https://doc.rust-lang.org/stable/std/alloc/trait.GlobalAlloc.html#method.alloc_zeroed)).

Writing `Vec::new()` followed by `vec.resize(len, 0)` is suboptimal because,
while it does do the same number of allocations,
it involves two operations for allocating and initializing.
The `resize` call first allocates memory (since `Vec::new()` did not), and only *then* zero-initializes it.

### Example

```
let mut vec1 = Vec::new();
vec1.resize(len, 0);

let mut vec2 = Vec::with_capacity(len);
vec2.resize(len, 0);

let mut vec3 = Vec::with_capacity(len);
vec3.extend(repeat(0).take(len));
```

Use instead:

```
let mut vec1 = vec![0; len];
let mut vec2 = vec![0; len];
let mut vec3 = vec![0; len];
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.32.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+slow_vector_initialization)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/slow_vector_initialization.rs#L12)

some\_filter
[¶](#some_filter) 📋 complexity warn
------------------------------------------------

### What it does

Checks for usage of `Some(x).filter(|_| predicate)`.

### Why is this bad?

Readability, this can be written more concisely as `predicate.then_some(x)`.

### Example

```
let x = false;
Some(0).filter(|_| x);
```

Use instead:

```
let x = false;
x.then_some(0);
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.97.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+some_filter)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3694)

stable\_sort\_primitive
[¶](#stable_sort_primitive) 📋 pedantic allow
--------------------------------------------------------------------

### What it does

When sorting primitive values (integers, bools, chars, as well
as arrays, slices, and tuples of such items), it is typically better to
use an unstable sort than a stable sort.

### Why is this bad?

Typically, using a stable sort consumes more memory and cpu cycles.
Because values which compare equal are identical, preserving their
relative order (the guarantee that a stable sort provides) means
nothing, while the extra costs still apply.

### Known problems

As pointed out in
[issue #8241](https://github.com/rust-lang/rust-clippy/issues/8241),
a stable sort can instead be significantly faster for certain scenarios
(eg. when a sorted vector is extended with new data and resorted).

For more information and benchmarking results, please refer to the
issue linked above.

### Example

```
let mut vec = vec![2, 1, 3];
vec.sort();
```

Use instead:

```
let mut vec = vec![2, 1, 3];
vec.sort_unstable();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.47.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+stable_sort_primitive)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3717)

std\_instead\_of\_alloc
[¶](#std_instead_of_alloc) 📋 restriction allow
----------------------------------------------------------------------

### What it does

Finds items imported through `std` when available through `alloc`.

### Why restrict this?

Crates which have `no_std` compatibility and require alloc may wish to ensure types are imported from
alloc to ensure disabling `std` does not cause the crate to fail to compile. This lint is also useful
for crates migrating to become `no_std` compatible.

### Example

```
use std::vec::Vec;
```

Use instead:

```
use alloc::vec::Vec;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.64.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+std_instead_of_alloc)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/std_instead_of_core.rs#L42)

std\_instead\_of\_core
[¶](#std_instead_of_core) 📋 restriction allow
--------------------------------------------------------------------

### What it does

Finds items imported through `std` when available through `core`.

### Why restrict this?

Crates which have `no_std` compatibility may wish to ensure types are imported from core to ensure
disabling `std` does not cause the crate to fail to compile. This lint is also useful for crates
migrating to become `no_std` compatible.

### Example

```
use std::hash::Hasher;
```

Use instead:

```
use core::hash::Hasher;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.64.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+std_instead_of_core)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/std_instead_of_core.rs#L66)

str\_split\_at\_newline
[¶](#str_split_at_newline) 📋 pedantic allow
-------------------------------------------------------------------

### What it does

Checks for usages of `str.trim().split("\n")` and `str.trim().split("\r\n")`.

### Why is this bad?

Hard-coding the line endings makes the code less compatible. `str.lines` should be used instead.

### Example

```
"some\ntext\nwith\nnewlines\n".trim().split('\n');
```

Use instead:

```
"some\ntext\nwith\nnewlines\n".lines();
```

### Known Problems

This lint cannot detect if the split is intentionally restricted to a single type of newline (`"\n"` or
`"\r\n"`), for example during the parsing of a specific file format in which precisely one newline type is
valid.

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.77.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+str_split_at_newline)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3755)

str\_to\_string
[¶](#str_to_string) 📋 restriction allow
-------------------------------------------------------

### What it does

This lint checks for `.to_string()` method calls on values of type `&str`.

### Why restrict this?

The `to_string` method is also used on other types to convert them to a string.
When called on a `&str` it turns the `&str` into the owned variant `String`, which can be
more specifically expressed with `.to_owned()`.

### Example

```
let _ = "str".to_string();
```

Use instead:

```
let _ = "str".to_owned();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+str_to_string)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/strings.rs#L12)

string\_add
[¶](#string_add) 📋 restriction allow
------------------------------------------------

### What it does

Checks for all instances of `x + _` where `x` is of type
`String`, but only if [`string_add_assign`](#string_add_assign) does *not*
match.

### Why restrict this?

This particular
`Add` implementation is asymmetric (the other operand need not be `String`,
but `x` does), while addition as mathematically defined is symmetric, and
the `String::push_str(_)` function is a perfectly good replacement.
Therefore, some dislike it and wish not to have it in their code.

That said, other people think that string addition, having a long tradition
in other languages is actually fine, which is why we decided to make this
particular lint `allow` by default.

### Example

```
let x = "Hello".to_owned();
x + ", World";
```

Use instead:

```
let mut x = "Hello".to_owned();
x.push_str(", World");
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+string_add)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/strings.rs#L35)

string\_add\_assign
[¶](#string_add_assign) 📋 pedantic allow
------------------------------------------------------------

### What it does

Checks for string appends of the form `x = x + y` (without
`let`!).

### Why is this bad?

It’s not really bad, but some people think that the
`.push_str(_)` method is more readable.

### Example

```
let mut x = "Hello".to_owned();
x = x + ", World";

// More readable
x += ", World";
x.push_str(", World");
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+string_add_assign)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/strings.rs#L69)

string\_extend\_chars
[¶](#string_extend_chars) 📋 style warn
------------------------------------------------------------

### What it does

Checks for the use of `.extend(s.chars())` where s is a
`&str` or `String`.

### Why is this bad?

`.push_str(s)` is clearer

### Example

```
let abc = "abc";
let def = String::from("def");
let mut s = String::new();
s.extend(abc.chars());
s.extend(def.chars());
```

The correct use would be:

```
let abc = "abc";
let def = String::from("def");
let mut s = String::new();
s.push_str(abc);
s.push_str(&def);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+string_extend_chars)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3784)

string\_from\_utf8\_as\_bytes
[¶](#string_from_utf8_as_bytes) 📋 complexity warn
-------------------------------------------------------------------------------

### What it does

Check if the string is transformed to byte array and casted back to string.

### Why is this bad?

It’s unnecessary, the string can be used directly.

### Example

```
std::str::from_utf8(&"Hello World!".as_bytes()[6..11]).unwrap();
```

Use instead:

```
&"Hello World!"[6..11];
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.50.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+string_from_utf8_as_bytes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3814)

string\_lit\_as\_bytes
[¶](#string_lit_as_bytes) 📋 nursery allow
----------------------------------------------------------------

### What it does

Checks for the `as_bytes` method called on string literals
that contain only ASCII characters.

### Why is this bad?

Byte string literals (e.g., `b"foo"`) can be used
instead. They are shorter but less discoverable than `as_bytes()`.

### Known problems

`"str".as_bytes()` and the suggested replacement of `b"str"` are not
equivalent because they have different types. The former is `&[u8]`
while the latter is `&[u8; 3]`. That means in general they will have a
different set of methods and different trait implementations.

```
fn f(v: Vec<u8>) {}

f("...".as_bytes().to_owned()); // works
f(b"...".to_owned()); // does not work, because arg is [u8; 3] not Vec<u8>

fn g(r: impl std::io::Read) {}

g("...".as_bytes()); // works
g(b"..."); // does not work
```

The actual equivalent of `"str".as_bytes()` with the same type is not
`b"str"` but `&b"str"[..]`, which is a great deal of punctuation and not
more readable than a function call.

### Example

```
let bstr = "a byte string".as_bytes();
```

Use instead:

```
let bstr = b"a byte string";
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+string_lit_as_bytes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/strings.rs#L93)

string\_lit\_chars\_any
[¶](#string_lit_chars_any) 📋 restriction allow
----------------------------------------------------------------------

### What it does

Checks for `<string_lit>.chars().any(|i| i == c)`.

### Why is this bad?

It’s significantly slower than using a pattern instead, like
`matches!(c, '\\' | '.' | '+')`.

Despite this being faster, this is not `perf` as this is pretty common, and is a rather nice
way to check if a `char` is any in a set. In any case, this `restriction` lint is available
for situations where that additional performance is absolutely necessary.

### Example

```
"\\.+*?()|[]{}^$#&-~".chars().any(|x| x == c);
```

Use instead:

```
matches!(c, '\\' | '.' | '+' | '*' | '(' | ')' | '|' | '[' | ']' | '{' | '}' | '^' | '$' | '#' | '&' | '-' | '~');
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+string_lit_chars_any)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3836)

string\_slice
[¶](#string_slice) 📋 restriction allow
----------------------------------------------------

### What it does

Checks for slice operations on strings

### Why restrict this?

UTF-8 characters span multiple bytes, and it is easy to inadvertently confuse character
counts and string indices. This may lead to panics, and should warrant some test cases
containing wide UTF-8 characters. This lint is most useful in code that should avoid
panics at all costs.

### Known problems

Probably lots of false positives. If an index comes from a known valid position (e.g.
obtained via `char_indices` over the same string), it is totally OK.

### Example

```
&"Ölkanne"[1..];
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.58.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+string_slice)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/strings.rs#L139)

string\_to\_string
[¶](#string_to_string) 📋 deprecated none
-----------------------------------------------------------

### What it does

Nothing. This lint has been deprecated

### Deprecation reason

`clippy::implicit_clone` covers those cases.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Deprecated in: 1.91.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+string_to_string)

strlen\_on\_c\_strings
[¶](#strlen_on_c_strings) 📋 complexity warn
------------------------------------------------------------------

### What it does

Checks for usage of `libc::strlen` on a `CString` or `CStr` value,
and suggest calling `count_bytes()` instead.

### Why is this bad?

libc::strlen is an unsafe function, which we don’t need to call
if all we want to know is the length of the c-string.

### Example

```
use std::ffi::CString;
let cstring = CString::new("foo").expect("CString::new failed");
let len = unsafe { libc::strlen(cstring.as_ptr()) };
```

Use instead:

```
use std::ffi::CString;
let cstring = CString::new("foo").expect("CString::new failed");
let len = cstring.count_bytes();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.55.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+strlen_on_c_strings)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/strlen_on_c_strings.rs#L13)

struct\_excessive\_bools
[¶](#struct_excessive_bools) 📋 pedantic allow
----------------------------------------------------------------------

### What it does

Checks for excessive
use of bools in structs.

### Why is this bad?

Excessive bools in a struct is often a sign that
the type is being used to represent a state
machine, which is much better implemented as an
enum.

The reason an enum is better for state machines
over structs is that enums more easily forbid
invalid states.

Structs with too many booleans may benefit from refactoring
into multi variant enums for better readability and API.

### Example

```
struct S {
    is_pending: bool,
    is_processing: bool,
    is_finished: bool,
}
```

Use instead:

```
enum S {
    Pending,
    Processing,
    Finished,
}
```

### Configuration

* `max-struct-bools`: The maximum number of bool fields a struct can have

  (default: `3`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.43.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+struct_excessive_bools)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/excessive_bools.rs#L65)

struct\_field\_names
[¶](#struct_field_names) 📋 pedantic allow
--------------------------------------------------------------

### What it does

Detects struct fields that are prefixed or suffixed
by the same characters or the name of the struct itself.

### Why is this bad?

Information common to all struct fields is better represented in the struct name.

### Limitations

Characters with no casing will be considered when comparing prefixes/suffixes
This applies to numbers and non-ascii characters without casing
e.g. `foo1` and `foo2` is considered to have different prefixes
(the prefixes are `foo1` and `foo2` respectively), as also `bar螃`, `bar蟹`

### Example

```
struct Cake {
    cake_sugar: u8,
    cake_flour: u8,
    cake_eggs: u8
}
```

Use instead:

```
struct Cake {
    sugar: u8,
    flour: u8,
    eggs: u8
}
```

### Configuration

* `struct-field-name-threshold`: The minimum number of struct fields for the lints about field names to trigger

  (default: `3`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.75.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+struct_field_names)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/item_name_repetitions.rs#L122)

suboptimal\_flops
[¶](#suboptimal_flops) 📋 nursery allow
--------------------------------------------------------

### What it does

Looks for floating-point expressions that
can be expressed using built-in methods to improve both
accuracy and performance.

### Why is this bad?

Negatively impacts accuracy and performance.

### Example

```
use std::f32::consts::E;

let a = 3f32;
let _ = (2f32).powf(a);
let _ = E.powf(a);
let _ = a.powf(1.0 / 2.0);
let _ = a.log(2.0);
let _ = a.log(10.0);
let _ = a.log(E);
let _ = a.powf(2.0);
let _ = a * 2.0 + 4.0;
let _ = if a < 0.0 {
    -a
} else {
    a
};
let _ = if a < 0.0 {
    a
} else {
    -a
};
```

is better expressed as

```
use std::f32::consts::E;

let a = 3f32;
let _ = a.exp2();
let _ = a.exp();
let _ = a.sqrt();
let _ = a.log2();
let _ = a.log10();
let _ = a.ln();
let _ = a.powi(2);
let _ = a.mul_add(2.0, 4.0);
let _ = a.abs();
let _ = -a.abs();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.43.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+suboptimal_flops)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/floating_point_arithmetic/mod.rs#L50)

suspicious\_arithmetic\_impl
[¶](#suspicious_arithmetic_impl) 📋 suspicious warn
-------------------------------------------------------------------------------

### What it does

Lints for suspicious operations in impls of arithmetic operators, e.g.
subtracting elements in an Add impl.

### Why is this bad?

This is probably a typo or copy-and-paste error and not intended.

### Example

```
impl Add for Foo {
    type Output = Foo;

    fn add(self, other: Foo) -> Foo {
        Foo(self.0 - other.0)
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+suspicious_arithmetic_impl)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/suspicious_trait_impl.rs#L9)

suspicious\_assignment\_formatting
[¶](#suspicious_assignment_formatting) 📋 suspicious warn
-------------------------------------------------------------------------------------------

### What it does

Checks for usage of the non-existent `=*`, `=!` and `=-`
operators.

### Why is this bad?

This is either a typo of `*=`, `!=` or `-=` or
confusing.

### Example

```
a =- 42; // confusing, should it be `a -= 42` or `a = -42`?
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+suspicious_assignment_formatting)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/formatting.rs#L54)

suspicious\_command\_arg\_space
[¶](#suspicious_command_arg_space) 📋 suspicious warn
------------------------------------------------------------------------------------

### What it does

Checks for `Command::arg()` invocations that look like they
should be multiple arguments instead, such as `arg("-t ext2")`.

### Why is this bad?

`Command::arg()` does not split arguments by space. An argument like `arg("-t ext2")`
will be passed as a single argument to the command,
which is likely not what was intended.

### Example

```
std::process::Command::new("echo").arg("-n hello").spawn().unwrap();
```

Use instead:

```
std::process::Command::new("echo").args(["-n", "hello"]).spawn().unwrap();
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.69.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+suspicious_command_arg_space)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3864)

suspicious\_doc\_comments
[¶](#suspicious_doc_comments) 📋 suspicious warn
-------------------------------------------------------------------------

### What it does

Detects the use of outer doc comments (`///`, `/**`) followed by a bang (`!`): `///!`

### Why is this bad?

Triple-slash comments (known as “outer doc comments”) apply to items that follow it.
An outer doc comment followed by a bang (i.e. `///!`) has no specific meaning.

The user most likely meant to write an inner doc comment (`//!`, `/*!`), which
applies to the parent item (i.e. the item that the comment is contained in,
usually a module or crate).

### Known problems

Inner doc comments can only appear before items, so there are certain cases where the suggestion
made by this lint is not valid code. For example:

```
fn foo() {}
///!
fn bar() {}
```

This lint detects the doc comment and suggests changing it to `//!`, but an inner doc comment
is not valid at that position.

### Example

In this example, the doc comment is attached to the *function*, rather than the *module*.

```
pub mod util {
    ///! This module contains utility functions.

    pub fn dummy() {}
}
```

Use instead:

```
pub mod util {
    //! This module contains utility functions.

    pub fn dummy() {}
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.70.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+suspicious_doc_comments)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L560)

suspicious\_else\_formatting
[¶](#suspicious_else_formatting) 📋 suspicious warn
-------------------------------------------------------------------------------

### What it does

Checks for formatting of `else`. It lints if the `else`
is followed immediately by a newline or the `else` seems to be missing.

### Why is this bad?

This is probably some refactoring remnant, even if the
code is correct, it might look confusing.

### Example

```
if foo {
} { // looks like an `else` is missing here
}

if foo {
} if bar { // looks like an `else` is missing here
}

if foo {
} else

{ // this is the `else` block of the previous `if`, but should it be?
}

if foo {
} else

if bar { // this is the `else` block of the previous `if`, but should it be?
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+suspicious_else_formatting)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/formatting.rs#L73)

suspicious\_map
[¶](#suspicious_map) 📋 suspicious warn
------------------------------------------------------

### What it does

Checks for calls to `map` followed by a `count`.

### Why is this bad?

It looks suspicious. Maybe `map` was confused with `filter`.
If the `map` call is intentional, this should be rewritten
using `inspect`. Or, if you intend to drive the iterator to
completion, you can just use `for_each` instead.

### Example

```
let _ = (0..3).map(|x| x + 2).count();
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.39.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+suspicious_map)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3890)

suspicious\_op\_assign\_impl
[¶](#suspicious_op_assign_impl) 📋 suspicious warn
------------------------------------------------------------------------------

### What it does

Lints for suspicious operations in impls of OpAssign, e.g.
subtracting elements in an AddAssign impl.

### Why is this bad?

This is probably a typo or copy-and-paste error and not intended.

### Example

```
impl AddAssign for Foo {
    fn add_assign(&mut self, other: Foo) {
        *self = *self - other;
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+suspicious_op_assign_impl)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/suspicious_trait_impl.rs#L33)

suspicious\_open\_options
[¶](#suspicious_open_options) 📋 suspicious warn
-------------------------------------------------------------------------

### What it does

Checks for the suspicious use of `OpenOptions::create()`
without an explicit `OpenOptions::truncate()`.

### Why is this bad?

`create()` alone will either create a new file or open an
existing file. If the file already exists, it will be
overwritten when written to, but the file will not be
truncated by default.
If less data is written to the file
than it already contains, the remainder of the file will
remain unchanged, and the end of the file will contain old
data.
In most cases, one should either use `create_new` to ensure
the file is created from scratch, or ensure `truncate` is
called so that the truncation behaviour is explicit. `truncate(true)`
will ensure the file is entirely overwritten with new data, whereas
`truncate(false)` will explicitly keep the default behavior.

### Example

```
use std::fs::OpenOptions;

OpenOptions::new().create(true);
```

Use instead:

```
use std::fs::OpenOptions;

OpenOptions::new().create(true).truncate(true);
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.77.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+suspicious_open_options)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3910)

suspicious\_operation\_groupings
[¶](#suspicious_operation_groupings) 📋 nursery allow
-------------------------------------------------------------------------------------

### What it does

Checks for unlikely usages of binary operators that are almost
certainly typos and/or copy/paste errors, given the other usages
of binary operators nearby.

### Why is this bad?

They are probably bugs and if they aren’t then they look like bugs
and you should add a comment explaining why you are doing such an
odd set of operations.

### Known problems

There may be some false positives if you are trying to do something
unusual that happens to look like a typo.

### Example

```
struct Vec3 {
    x: f64,
    y: f64,
    z: f64,
}

impl Eq for Vec3 {}

impl PartialEq for Vec3 {
    fn eq(&self, other: &Self) -> bool {
        // This should trigger the lint because `self.x` is compared to `other.y`
        self.x == other.y && self.y == other.y && self.z == other.z
    }
}
```

Use instead:

```
// same as above except:
impl PartialEq for Vec3 {
    fn eq(&self, other: &Self) -> bool {
        // Note we now compare other.x to self.x
        self.x == other.x && self.y == other.y && self.z == other.z
    }
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.50.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+suspicious_operation_groupings)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/suspicious_operation_groupings.rs#L12)

suspicious\_splitn
[¶](#suspicious_splitn) 📋 correctness deny
-------------------------------------------------------------

### What it does

Checks for calls to [`splitn`]
(https://doc.rust-lang.org/std/primitive.str.html#method.splitn) and
related functions with either zero or one splits.

### Why is this bad?

These calls don’t actually split the value and are
likely to be intended as a different number.

### Example

```
for x in s.splitn(1, ":") {
    // ..
}
```

Use instead:

```
for x in s.splitn(2, ":") {
    // ..
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.54.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+suspicious_splitn)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3948)

suspicious\_to\_owned
[¶](#suspicious_to_owned) 📋 suspicious warn
-----------------------------------------------------------------

### What it does

Checks for the usage of `_.to_owned()`, on a `Cow<'_, _>`.

### Why is this bad?

Calling `to_owned()` on a `Cow` creates a clone of the `Cow`
itself, without taking ownership of the `Cow` contents (i.e.
it’s equivalent to calling `Cow::clone`).
The similarly named `into_owned` method, on the other hand,
clones the `Cow` contents, effectively turning any `Cow::Borrowed`
into a `Cow::Owned`.

Given the potential ambiguity, consider replacing `to_owned`
with `clone` for better readability or, if getting a `Cow::Owned`
was the original intent, using `into_owned` instead.

### Example

```
let s = "Hello world!";
let cow = Cow::Borrowed(s);

let data = cow.to_owned();
assert!(matches!(data, Cow::Borrowed(_)))
```

Use instead:

```
let s = "Hello world!";
let cow = Cow::Borrowed(s);

let data = cow.clone();
assert!(matches!(data, Cow::Borrowed(_)))
```

or

```
let s = "Hello world!";
let cow = Cow::Borrowed(s);

let _data: String = cow.into_owned();
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.65.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+suspicious_to_owned)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L3979)

suspicious\_unary\_op\_formatting
[¶](#suspicious_unary_op_formatting) 📋 suspicious warn
----------------------------------------------------------------------------------------

### What it does

Checks the formatting of a unary operator on the right hand side
of a binary operator. It lints if there is no space between the binary and unary operators,
but there is a space between the unary and its operand.

### Why is this bad?

This is either a typo in the binary operator or confusing.

### Example

```
// &&! looks like a different operator
if foo &&! bar {}
```

Use instead:

```
if foo && !bar {}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.40.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+suspicious_unary_op_formatting)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/formatting.rs#L110)

suspicious\_xor\_used\_as\_pow
[¶](#suspicious_xor_used_as_pow) 📋 restriction allow
-----------------------------------------------------------------------------------

### What it does

Warns for a Bitwise XOR (`^`) operator being probably confused as a powering. It will not trigger if any of the numbers are not in decimal.

### Why restrict this?

It’s most probably a typo and may lead to unexpected behaviours.

### Example

```
let x = 3_i32 ^ 4_i32;
```

Use instead:

```
let x = 3_i32.pow(4);
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.67.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+suspicious_xor_used_as_pow)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/suspicious_xor_used_as_pow.rs#L9)

swap\_ptr\_to\_ref
[¶](#swap_ptr_to_ref) 📋 suspicious warn
----------------------------------------------------------

### What it does

Checks for calls to `core::mem::swap` where either parameter is derived from a pointer

### Why is this bad?

When at least one parameter to `swap` is derived from a pointer it may overlap with the
other. This would then lead to undefined behavior.

### Example

```
unsafe fn swap(x: &[*mut u32], y: &[*mut u32]) {
    for (&x, &y) in x.iter().zip(y) {
        core::mem::swap(&mut *x, &mut *y);
    }
}
```

Use instead:

```
unsafe fn swap(x: &[*mut u32], y: &[*mut u32]) {
    for (&x, &y) in x.iter().zip(y) {
        core::ptr::swap(x, y);
    }
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.63.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+swap_ptr_to_ref)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/swap_ptr_to_ref.rs#L9)

swap\_with\_temporary
[¶](#swap_with_temporary) 📋 complexity warn
-----------------------------------------------------------------

### What it does

Checks for usage of `std::mem::swap` with temporary values.

### Why is this bad?

Storing a new value in place of a temporary value which will
be dropped right after the `swap` is an inefficient way of performing
an assignment. The same result can be achieved by using a regular
assignment.

### Examples

```
fn replace_string(s: &mut String) {
    std::mem::swap(s, &mut String::from("replaced"));
}
```

Use instead:

```
fn replace_string(s: &mut String) {
    *s = String::from("replaced");
}
```

Also, swapping two temporary values has no effect, as they will
both be dropped right after swapping them. This is likely an indication
of a bug. For example, the following code swaps the references to
the last element of the vectors, instead of swapping the elements
themselves:

```
fn bug(v1: &mut [i32], v2: &mut [i32]) {
    // Incorrect: swapping temporary references (`&mut &mut` passed to swap)
    std::mem::swap(&mut v1.last_mut().unwrap(), &mut v2.last_mut().unwrap());
}
```

Use instead:

```
fn correct(v1: &mut [i32], v2: &mut [i32]) {
    std::mem::swap(v1.last_mut().unwrap(), v2.last_mut().unwrap());
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.88.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+swap_with_temporary)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4027)

tabs\_in\_doc\_comments
[¶](#tabs_in_doc_comments) 📋 style warn
---------------------------------------------------------------

### What it does

Checks doc comments for usage of tab characters.

### Why is this bad?

The rust style-guide promotes spaces instead of tabs for indentation.
To keep a consistent view on the source, also doc comments should not have tabs.
Also, explaining ascii-diagrams containing tabs can get displayed incorrectly when the
display settings of the author and reader differ.

### Example

```
///
/// Struct to hold two strings:
/// 	- first		one
/// 	- second	one
pub struct DoubleString {
   ///
   /// 	- First String:
   /// 		- needs to be inside here
   first_string: String,
   ///
   /// 	- Second String:
   /// 		- needs to be inside here
   second_string: String,
}
```

Will be converted to:

```
///
/// Struct to hold two strings:
///     - first        one
///     - second    one
pub struct DoubleString {
   ///
   ///     - First String:
   ///         - needs to be inside here
   first_string: String,
   ///
   ///     - Second String:
   ///         - needs to be inside here
   second_string: String,
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.41.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+tabs_in_doc_comments)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/tabs_in_doc_comments.rs#L9)

temporary\_assignment
[¶](#temporary_assignment) 📋 complexity warn
------------------------------------------------------------------

### What it does

Checks for construction of a structure or tuple just to
assign a value in it.

### Why is this bad?

Readability. If the structure is only created to be
updated, why not write the structure you want in the first place?

### Example

```
(0, 0).0 = 1
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+temporary_assignment)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/temporary_assignment.rs#L6)

test\_attr\_in\_doctest
[¶](#test_attr_in_doctest) 📋 suspicious warn
--------------------------------------------------------------------

### What it does

Checks for `#[test]` in doctests unless they are marked with
either `ignore`, `no_run` or `compile_fail`.

### Why is this bad?

Code in examples marked as `#[test]` will somewhat
surprisingly not be run by `cargo test`. If you really want
to show how to test stuff in an example, mark it `no_run` to
make the intent clear.

### Examples

```
/// An example of a doctest with a `main()` function
///
/// # Examples
///
/// ```
/// #[test]
/// fn equality_works() {
///     assert_eq!(1_u8, 1);
/// }
/// ```
fn test_attr_in_doctest() {
    unimplemented!();
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.76.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+test_attr_in_doctest)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L607)

tests\_outside\_test\_module
[¶](#tests_outside_test_module) 📋 restriction allow
--------------------------------------------------------------------------------

### What it does

Triggers when a testing function (marked with the `#[test]` attribute) isn’t inside a testing module
(marked with `#[cfg(test)]`).

### Why restrict this?

The idiomatic (and more performant) way of writing tests is inside a testing module (flagged with `#[cfg(test)]`),
having test functions outside of this module is confusing and may lead to them being “hidden”.

### Example

```
#[test]
fn my_cool_test() {
    // [...]
}

#[cfg(test)]
mod tests {
    // [...]
}
```

Use instead:

```
#[cfg(test)]
mod tests {
    #[test]
    fn my_cool_test() {
        // [...]
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.70.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+tests_outside_test_module)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/tests_outside_test_module.rs#L9)

to\_digit\_is\_some
[¶](#to_digit_is_some) 📋 style warn
-------------------------------------------------------

### What it does

Checks for `.to_digit(..).is_some()` on `char`s.

### Why is this bad?

This is a convoluted way of checking if a `char` is a digit. It’s
more straight forward to use the dedicated `is_digit` method.

### Example

```
let is_digit = c.to_digit(radix).is_some();
```

can be written as:

```
let is_digit = c.is_digit(radix);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.41.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+to_digit_is_some)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/to_digit_is_some.rs#L11)

to\_string\_in\_format\_args
[¶](#to_string_in_format_args) 📋 perf warn
-----------------------------------------------------------------------

### What it does

Checks for [`ToString::to_string`](https://doc.rust-lang.org/std/string/trait.ToString.html#tymethod.to_string)
applied to a type that implements [`Display`](https://doc.rust-lang.org/std/fmt/trait.Display.html)
in a macro that does formatting.

### Why is this bad?

Since the type implements `Display`, the use of `to_string` is
unnecessary.

### Example

```
println!("error: something failed at {}", Location::caller().to_string());
```

Use instead:

```
println!("error: something failed at {}", Location::caller());
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.58.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+to_string_in_format_args)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/format_args.rs#L89)

to\_string\_trait\_impl
[¶](#to_string_trait_impl) 📋 style warn
---------------------------------------------------------------

### What it does

Checks for direct implementations of `ToString`.

### Why is this bad?

This trait is automatically implemented for any type which implements the `Display` trait.
As such, `ToString` shouldn’t be implemented directly: `Display` should be implemented instead,
and you get the `ToString` implementation for free.

### Example

```
struct Point {
  x: usize,
  y: usize,
}

impl ToString for Point {
  fn to_string(&self) -> String {
    format!("({}, {})", self.x, self.y)
  }
}
```

Use instead:

```
struct Point {
  x: usize,
  y: usize,
}

impl std::fmt::Display for Point {
  fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
    write!(f, "({}, {})", self.x, self.y)
  }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.78.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+to_string_trait_impl)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/to_string_trait_impl.rs#L6)

todo
[¶](#todo) 📋 restriction allow
-----------------------------------

### What it does

Checks for usage of `todo!`.

### Why restrict this?

The `todo!` macro indicates the presence of unfinished code,
so it should not be present in production code.

### Example

```
todo!();
```

Finish the implementation, or consider marking it as explicitly unimplemented.

```
unimplemented!();
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.40.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+todo)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/panic_unimplemented.rs#L38)

too\_long\_first\_doc\_paragraph
[¶](#too_long_first_doc_paragraph) 📋 nursery allow
-----------------------------------------------------------------------------------

### What it does

Checks if the first paragraph in the documentation of items listed in the module page is too long.

### Why is this bad?

Documentation will show the first paragraph of the docstring in the summary page of a
module. Having a nice, short summary in the first paragraph is part of writing good docs.

### Example

```
/// A very short summary.
/// A much longer explanation that goes into a lot more detail about
/// how the thing works, possibly with doclinks and so one,
/// and probably spanning a many rows.
struct Foo {}
```

Use instead:

```
/// A very short summary.
///
/// A much longer explanation that goes into a lot more detail about
/// how the thing works, possibly with doclinks and so one,
/// and probably spanning a many rows.
struct Foo {}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.82.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+too_long_first_doc_paragraph)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L640)

too\_many\_arguments
[¶](#too_many_arguments) 📋 complexity warn
---------------------------------------------------------------

### What it does

Checks for functions with too many parameters.

### Why is this bad?

Functions with lots of parameters are considered bad
style and reduce readability (“what does the 5th parameter mean?”). Consider
grouping some parameters into a new type.

### Example

```
fn foo(x: u32, y: u32, name: &str, c: Color, w: f32, h: f32, a: f32, b: f32) {
    // ..
}
```

### Configuration

* `too-many-arguments-threshold`: The maximum number of argument a function or method can have

  (default: `7`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+too_many_arguments)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/functions/mod.rs#L435)

too\_many\_lines
[¶](#too_many_lines) 📋 pedantic allow
------------------------------------------------------

### What it does

Checks for functions with a large amount of lines.

### Why is this bad?

Functions with a lot of lines are harder to understand
due to having to look at a larger amount of code to understand what the
function is doing. Consider splitting the body of the function into
multiple functions.

### Example

```
fn im_too_long() {
    println!("");
    // ... 100 more LoC
    println!("");
}
```

### Configuration

* `too-many-lines-threshold`: The maximum number of lines a function or method can have

  (default: `100`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.34.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+too_many_lines)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/functions/mod.rs#L457)

toplevel\_ref\_arg
[¶](#toplevel_ref_arg) 📋 style warn
------------------------------------------------------

### What it does

Checks for function arguments and let bindings denoted as
`ref`.

### Why is this bad?

The `ref` declaration makes the function take an owned
value, but turns the argument into a reference (which means that the value
is destroyed when exiting the function). This adds not much value: either
take a reference type, or take an owned value and create references in the
body.

For let bindings, `let x = &foo;` is preferred over `let ref x = foo`. The
type of `x` is more obvious with the former.

### Known problems

If the argument is dereferenced within the function,
removing the `ref` will lead to errors. This can be fixed by removing the
dereferences, e.g., changing `*x` to `x` within the function.

### Example

```
fn foo(ref _x: u8) {}
```

Use instead:

```
fn foo(_x: &u8) {}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+toplevel_ref_arg)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/toplevel_ref_arg.rs#L14)

trailing\_empty\_array
[¶](#trailing_empty_array) 📋 nursery allow
-----------------------------------------------------------------

### What it does

Displays a warning when a struct with a trailing zero-sized array is declared without a `repr` attribute.

### Why is this bad?

Zero-sized arrays aren’t very useful in Rust itself, so such a struct is likely being created to pass to C code or in some other situation where control over memory layout matters (for example, in conjunction with manual allocation to make it easy to compute the offset of the array). Either way, `#[repr(C)]` (or another `repr` attribute) is needed.

### Example

```
struct RarelyUseful {
    some_field: u32,
    last: [u32; 0],
}
```

Use instead:

```
#[repr(C)]
struct MoreOftenUseful {
    some_field: usize,
    last: [u32; 0],
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.58.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+trailing_empty_array)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/trailing_empty_array.rs#L7)

trait\_duplication\_in\_bounds
[¶](#trait_duplication_in_bounds) 📋 nursery allow
--------------------------------------------------------------------------------

### What it does

Checks for cases where generics or trait objects are being used and multiple
syntax specifications for trait bounds are used simultaneously.

### Why is this bad?

Duplicate bounds makes the code
less readable than specifying them only once.

### Example

```
fn func<T: Clone + Default>(arg: T) where T: Clone + Default {}
```

Use instead:

```
fn func<T: Clone + Default>(arg: T) {}

// or

fn func<T>(arg: T) where T: Clone + Default {}
```

```
fn foo<T: Default + Default>(bar: T) {}
```

Use instead:

```
fn foo<T: Default>(bar: T) {}
```

```
fn foo<T>(bar: T) where T: Default + Default {}
```

Use instead:

```
fn foo<T>(bar: T) where T: Default {}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.47.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+trait_duplication_in_bounds)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/trait_bounds.rs#L20)

transmute\_bytes\_to\_str
[¶](#transmute_bytes_to_str) 📋 complexity warn
------------------------------------------------------------------------

### What it does

Checks for transmutes from a `&[u8]` to a `&str`.

### Why is this bad?

Not every byte slice is a valid UTF-8 string.

### Known problems

* [`from_utf8`](https://doc.rust-lang.org/std/str/fn.from_utf8.html) which this lint suggests using is slower than `transmute`
  as it needs to validate the input.
  If you are certain that the input is always a valid UTF-8,
  use [`from_utf8_unchecked`](https://doc.rust-lang.org/std/str/fn.from_utf8_unchecked.html) which is as fast as `transmute`
  but has a semantically meaningful name.
* You might want to handle errors returned from [`from_utf8`](https://doc.rust-lang.org/std/str/fn.from_utf8.html) instead of calling `unwrap`.

### Example

```
let b: &[u8] = &[1_u8, 2_u8];
unsafe {
    let _: &str = std::mem::transmute(b); // where b: &[u8]
}

// should be:
let _ = std::str::from_utf8(b).unwrap();
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+transmute_bytes_to_str)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/transmute/mod.rs#L155)

transmute\_int\_to\_bool
[¶](#transmute_int_to_bool) 📋 complexity warn
----------------------------------------------------------------------

### What it does

Checks for transmutes from an integer to a `bool`.

### Why is this bad?

This might result in an invalid in-memory representation of a `bool`.

### Example

```
let x = 1_u8;
unsafe {
    let _: bool = std::mem::transmute(x); // where x: u8
}

// should be:
let _: bool = x != 0;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+transmute_int_to_bool)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/transmute/mod.rs#L189)

transmute\_int\_to\_non\_zero
[¶](#transmute_int_to_non_zero) 📋 complexity warn
-------------------------------------------------------------------------------

### What it does

Checks for transmutes from `T` to `NonZero<T>`, and suggests the `new_unchecked`
method instead.

### Why is this bad?

Transmutes work on any types and thus might cause unsoundness when those types change
elsewhere. `new_unchecked` only works for the appropriate types instead.

### Example

```
let _: NonZero<u32> = unsafe { std::mem::transmute(123) };
```

Use instead:

```
let _: NonZero<u32> = unsafe { NonZero::new_unchecked(123) };
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.69.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+transmute_int_to_non_zero)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/transmute/mod.rs#L212)

transmute\_null\_to\_fn
[¶](#transmute_null_to_fn) 📋 correctness deny
---------------------------------------------------------------------

### What it does

Checks for null function pointer creation through transmute.

### Why is this bad?

Creating a null function pointer is undefined behavior.

More info: https://doc.rust-lang.org/nomicon/ffi.html#the-nullable-pointer-optimization

### Known problems

Not all cases can be detected at the moment of this writing.
For example, variables which hold a null pointer and are then fed to a `transmute`
call, aren’t detectable yet.

### Example

```
let null_fn: fn() = unsafe { std::mem::transmute( std::ptr::null::<()>() ) };
```

Use instead:

```
let null_fn: Option<fn()> = None;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.68.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+transmute_null_to_fn)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/transmute/mod.rs#L237)

transmute\_ptr\_to\_ptr
[¶](#transmute_ptr_to_ptr) 📋 pedantic allow
-------------------------------------------------------------------

### What it does

Checks for transmutes from a pointer to a pointer, or
from a reference to a reference.

### Why is this bad?

Transmutes are dangerous, and these can instead be
written as casts.

### Example

```
let ptr = &1u32 as *const u32;
unsafe {
    // pointer-to-pointer transmute
    let _: *const f32 = std::mem::transmute(ptr);
    // ref-ref transmute
    let _: &f32 = std::mem::transmute(&1u32);
}
// These can be respectively written:
let _ = ptr as *const f32;
let _ = unsafe{ &*(&1u32 as *const u32 as *const f32) };
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+transmute_ptr_to_ptr)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/transmute/mod.rs#L265)

transmute\_ptr\_to\_ref
[¶](#transmute_ptr_to_ref) 📋 complexity warn
--------------------------------------------------------------------

### What it does

Checks for transmutes from a pointer to a reference.

### Why is this bad?

This can always be rewritten with `&` and `*`.

### Known problems

* `mem::transmute` in statics and constants is stable from Rust 1.46.0,
  while dereferencing raw pointer is not stable yet.
  If you need to do this in those places,
  you would have to use `transmute` instead.

### Example

```
unsafe {
    let _: &T = std::mem::transmute(p); // where p: *const T
}

// can be written:
let _: &T = &*p;
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+transmute_ptr_to_ref)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/transmute/mod.rs#L293)

transmute\_undefined\_repr
[¶](#transmute_undefined_repr) 📋 nursery allow
-------------------------------------------------------------------------

### What it does

Checks for transmutes between types which do not have a representation defined relative to
each other.

### Why is this bad?

The results of such a transmute are not defined.

### Known problems

This lint has had multiple problems in the past and was moved to `nursery`. See issue
[#8496](https://github.com/rust-lang/rust-clippy/issues/8496) for more details.

### Example

```
struct Foo<T>(u32, T);
let _ = unsafe { core::mem::transmute::<Foo<u32>, Foo<i32>>(Foo(0u32, 0u32)) };
```

Use instead:

```
#[repr(C)]
struct Foo<T>(u32, T);
let _ = unsafe { core::mem::transmute::<Foo<u32>, Foo<i32>>(Foo(0u32, 0u32)) };
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.60.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+transmute_undefined_repr)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/transmute/mod.rs#L321)

transmutes\_expressible\_as\_ptr\_casts
[¶](#transmutes_expressible_as_ptr_casts) 📋 complexity warn
---------------------------------------------------------------------------------------------------

### What it does

Checks for transmutes that could be a pointer cast.

### Why is this bad?

Readability. The code tricks people into thinking that
something complex is going on.

### Example

```
unsafe { std::mem::transmute::<*const [i32], *const [u16]>(p) };
```

Use instead:

```
p as *const [u16];
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.47.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+transmutes_expressible_as_ptr_casts)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/transmute/mod.rs#L350)

transmuting\_null
[¶](#transmuting_null) 📋 correctness deny
-----------------------------------------------------------

### What it does

Checks for transmute calls which would receive a null pointer.

### Why is this bad?

Transmuting a null pointer is undefined behavior.

### Known problems

Not all cases can be detected at the moment of this writing.
For example, variables which hold a null pointer and are then fed to a `transmute`
call, aren’t detectable yet.

### Example

```
let null_ref: &u64 = unsafe { std::mem::transmute(0 as *const u64) };
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.35.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+transmuting_null)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/transmute/mod.rs#L375)

trim\_split\_whitespace
[¶](#trim_split_whitespace) 📋 style warn
----------------------------------------------------------------

### What it does

Warns about calling `str::trim` (or variants) before `str::split_whitespace`.

### Why is this bad?

`split_whitespace` already ignores leading and trailing whitespace.

### Example

```
" A B C ".trim().split_whitespace();
```

Use instead:

```
" A B C ".split_whitespace();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.62.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+trim_split_whitespace)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4074)

trivial\_regex
[¶](#trivial_regex) 📋 nursery allow
--------------------------------------------------

### What it does

Checks for trivial [regex](https://crates.io/crates/regex)
creation (with `Regex::new`, `RegexBuilder::new`, or `RegexSet::new`).

### Why is this bad?

Matching the regex can likely be replaced by `==` or
`str::starts_with`, `str::ends_with` or `std::contains` or other `str`
methods.

### Known problems

If the same regex is going to be applied to multiple
inputs, the precomputations done by `Regex` construction can give
significantly better performance than any of the `str`-based methods.

### Example

```
Regex::new("^foobar")
```

Use instead:

```
str::starts_with("foobar")
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+trivial_regex)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/regex.rs#L78)

trivially\_copy\_pass\_by\_ref
[¶](#trivially_copy_pass_by_ref) 📋 pedantic allow
--------------------------------------------------------------------------------

### What it does

Checks for functions taking arguments by reference, where
the argument type is `Copy` and small enough to be more efficient to always
pass by value.

### Why is this bad?

In many calling conventions instances of structs will
be passed through registers if they fit into two or less general purpose
registers.

### Known problems

This lint is target dependent, some cases will lint on 64-bit targets but
not 32-bit or lower targets.

The configuration option `trivial_copy_size_limit` can be set to override
this limit for a project.

This lint attempts to allow passing arguments by reference if a reference
to that argument is returned. This is implemented by comparing the lifetime
of the argument and return value for equality. However, this can cause
false positives in cases involving multiple lifetimes that are bounded by
each other.

Also, it does not take account of other similar cases where getting memory addresses
matters; namely, returning the pointer to the argument in question,
and passing the argument, as both references and pointers,
to a function that needs the memory address. For further details, refer to
[this issue](https://github.com/rust-lang/rust-clippy/issues/5953)
that explains a real case in which this false positive
led to an **undefined behavior** introduced with unsafe code.

### Example

```
fn foo(v: &u32) {}
```

Use instead:

```
fn foo(v: u32) {}
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)
* `trivial-copy-size-limit`: The maximum size (in bytes) to consider a `Copy` type for passing by value instead of by
  reference.

  (default: `target_pointer_width`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+trivially_copy_pass_by_ref)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/pass_by_ref_or_value.rs#L56)

try\_err
[¶](#try_err) 📋 restriction allow
------------------------------------------

### What it does

Checks for usage of `Err(x)?`.

### Why restrict this?

The `?` operator is designed to allow calls that
can fail to be easily chained. For example, `foo()?.bar()` or
`foo(bar()?)`. Because `Err(x)?` can’t be used that way (it will
always return), it is more clear to write `return Err(x)`.

### Example

```
fn foo(fail: bool) -> Result<i32, String> {
    if fail {
      Err("failed")?;
    }
    Ok(0)
}
```

Could be written:

```
fn foo(fail: bool) -> Result<i32, String> {
    if fail {
      return Err("failed".into());
    }
    Ok(0)
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.38.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+try_err)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L907)

tuple\_array\_conversions
[¶](#tuple_array_conversions) 📋 nursery allow
-----------------------------------------------------------------------

### What it does

Checks for tuple<=>array conversions that are not done with `.into()`.

### Why is this bad?

It may be unnecessary complexity. `.into()` works for converting tuples<=> arrays of up to
12 elements and conveys the intent more clearly, while also leaving less room for hard to
spot bugs!

### Known issues

The suggested code may hide potential asymmetry in some cases. See
[#11085](https://github.com/rust-lang/rust-clippy/issues/11085) for more info.

### Example

```
let t1 = &[(1, 2), (3, 4)];
let v1: Vec<[u32; 2]> = t1.iter().map(|&(a, b)| [a, b]).collect();
```

Use instead:

```
let t1 = &[(1, 2), (3, 4)];
let v1: Vec<[u32; 2]> = t1.iter().map(|&t| t.into()).collect();
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+tuple_array_conversions)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/tuple_array_conversions.rs#L19)

type\_complexity
[¶](#type_complexity) 📋 complexity warn
--------------------------------------------------------

### What it does

Checks for types used in structs, parameters and `let`
declarations above a certain complexity threshold.

### Why is this bad?

Too complex types make the code less readable. Consider
using a `type` definition to simplify them.

### Example

```
struct PointMatrixContainer {
    matrix: Rc<Vec<Vec<Box<(u32, u32, u32, u32)>>>>,
}

fn main() {
    let point_matrix: Vec<Vec<Box<(u32, u32, u32, u32)>>> = vec![
        vec![
            Box::new((1, 2, 3, 4)),
            Box::new((5, 6, 7, 8)),
        ],
        vec![
            Box::new((9, 10, 11, 12)),
        ],
    ];

    let shared_point_matrix: Rc<Vec<Vec<Box<(u32, u32, u32, u32)>>>> = Rc::new(point_matrix);

    let container = PointMatrixContainer {
        matrix: shared_point_matrix,
    };

    // ...
}
```

Use instead:

### Example

```
type PointMatrix = Vec<Vec<Box<(u32, u32, u32, u32)>>>;
type SharedPointMatrix = Rc<PointMatrix>;

struct PointMatrixContainer {
    matrix: SharedPointMatrix,
}

fn main() {
    let point_matrix: PointMatrix = vec![
        vec![
            Box::new((1, 2, 3, 4)),
            Box::new((5, 6, 7, 8)),
        ],
        vec![
            Box::new((9, 10, 11, 12)),
        ],
    ];

    let shared_point_matrix: SharedPointMatrix = Rc::new(point_matrix);

    let container = PointMatrixContainer {
        matrix: shared_point_matrix,
    };

    // ...
}
```

### Configuration

* `type-complexity-threshold`: The maximum complexity a type can have

  (default: `250`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+type_complexity)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/types/mod.rs#L291)

type\_id\_on\_box
[¶](#type_id_on_box) 📋 suspicious warn
--------------------------------------------------------

### What it does

Looks for calls to `.type_id()` on a `Box<dyn _>`.

### Why is this bad?

This almost certainly does not do what the user expects and can lead to subtle bugs.
Calling `.type_id()` on a `Box<dyn Trait>` returns a fixed `TypeId` of the `Box` itself,
rather than returning the `TypeId` of the underlying type behind the trait object.

For `Box<dyn Any>` specifically (and trait objects that have `Any` as its supertrait),
this lint will provide a suggestion, which is to dereference the receiver explicitly
to go from `Box<dyn Any>` to `dyn Any`.
This makes sure that `.type_id()` resolves to a dynamic call on the trait object
and not on the box.

If the fixed `TypeId` of the `Box` is the intended behavior, it’s better to be explicit about it
and write `TypeId::of::<Box<dyn Trait>>()`:
this makes it clear that a fixed `TypeId` is returned and not the `TypeId` of the implementor.

### Example

```
use std::any::{Any, TypeId};

let any_box: Box<dyn Any> = Box::new(42_i32);
assert_eq!(any_box.type_id(), TypeId::of::<i32>()); // ⚠️ this fails!
```

Use instead:

```
use std::any::{Any, TypeId};

let any_box: Box<dyn Any> = Box::new(42_i32);
assert_eq!((*any_box).type_id(), TypeId::of::<i32>());
//          ^ dereference first, to call `type_id` on `dyn Any`
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.73.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+type_id_on_box)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4095)

type\_repetition\_in\_bounds
[¶](#type_repetition_in_bounds) 📋 nursery allow
----------------------------------------------------------------------------

### What it does

This lint warns about unnecessary type repetitions in trait bounds

### Why is this bad?

Repeating the type for every bound makes the code
less readable than combining the bounds

### Example

```
pub fn foo<T>(t: T) where T: Copy, T: Clone {}
```

Use instead:

```
pub fn foo<T>(t: T) where T: Copy + Clone {}
```

### Configuration

* `max-trait-bounds`: The maximum number of bounds a trait can have to be linted

  (default: `3`)
* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.38.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+type_repetition_in_bounds)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/trait_bounds.rs#L66)

unbuffered\_bytes
[¶](#unbuffered_bytes) 📋 perf warn
----------------------------------------------------

### What it does

Checks for calls to `Read::bytes` on types which don’t implement `BufRead`.

### Why is this bad?

The default implementation calls `read` for each byte, which can be very inefficient for data that’s not in memory, such as `File`.

### Example

```
use std::io::Read;
use std::fs::File;
let file = File::open("./bytes.txt").unwrap();
file.bytes();
```

Use instead:

```
use std::io::{BufReader, Read};
use std::fs::File;
let file = BufReader::new(File::open("./bytes.txt").unwrap());
file.bytes();
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.87.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unbuffered_bytes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4135)

unchecked\_time\_subtraction
[¶](#unchecked_time_subtraction) 📋 pedantic allow
------------------------------------------------------------------------------

### What it does

Lints subtraction between an `Instant` and a `Duration`, or between two `Duration` values.

### Why is this bad?

Unchecked subtraction could cause underflow on certain platforms, leading to
unintentional panics.

### Example

```
let time_passed = Instant::now() - Duration::from_secs(5);
let dur1 = Duration::from_secs(3);
let dur2 = Duration::from_secs(5);
let diff = dur1 - dur2;
```

Use instead:

```
let time_passed = Instant::now().checked_sub(Duration::from_secs(5));
let dur1 = Duration::from_secs(3);
let dur2 = Duration::from_secs(5);
let diff = dur1.checked_sub(dur2);
```

### Past names

* unchecked\_duration\_subtraction

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.67.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unchecked_time_subtraction)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/time_subtraction.rs#L44)

unconditional\_recursion
[¶](#unconditional_recursion) 📋 suspicious warn
------------------------------------------------------------------------

### What it does

Checks that there isn’t an infinite recursion in trait
implementations.

### Why is this bad?

Infinite recursion in trait implementation will either cause crashes
or result in an infinite loop, and it is hard to detect.

### Example

```
enum Foo {
    A,
    B,
}

impl PartialEq for Foo {
    fn eq(&self, other: &Self) -> bool {
        self == other // bad!
    }
}
```

Use instead:

```
#[derive(PartialEq)]
enum Foo {
    A,
    B,
}
```

As an alternative, rewrite the logic without recursion:

```
enum Foo {
    A,
    B,
}

impl PartialEq for Foo {
    fn eq(&self, other: &Self) -> bool {
        matches!((self, other), (Foo::A, Foo::A) | (Foo::B, Foo::B))
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.77.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unconditional_recursion)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unconditional_recursion.rs#L20)

undocumented\_unsafe\_blocks
[¶](#undocumented_unsafe_blocks) 📋 restriction allow
---------------------------------------------------------------------------------

### What it does

Checks for `unsafe` blocks and impls without a `// SAFETY:`  comment
explaining why the unsafe operations performed inside
the block are safe.

Note the comment must appear on the line(s) preceding the unsafe block
with nothing appearing in between. The following is ok:

```
foo(
    // SAFETY:
    // This is a valid safety comment
    unsafe { *x }
)
```

But neither of these are:

```
// SAFETY:
// This is not a valid safety comment
foo(
    /* SAFETY: Neither is this */ unsafe { *x },
);
```

### Why restrict this?

Undocumented unsafe blocks and impls can make it difficult to read and maintain code.
Writing out the safety justification may help in discovering unsoundness or bugs.

### Example

```
use std::ptr::NonNull;
let a = &mut 42;

let ptr = unsafe { NonNull::new_unchecked(a) };
```

Use instead:

```
use std::ptr::NonNull;
let a = &mut 42;

// SAFETY: references are guaranteed to be non-null.
let ptr = unsafe { NonNull::new_unchecked(a) };
```

### Configuration

* `accept-comment-above-attributes`: Whether to accept a safety comment to be placed above the attributes for the `unsafe` block

  (default: `true`)
* `accept-comment-above-statement`: Whether to accept a safety comment to be placed above the statement containing the `unsafe` block

  (default: `true`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.58.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+undocumented_unsafe_blocks)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/undocumented_unsafe_blocks.rs#L17)

unicode\_not\_nfc
[¶](#unicode_not_nfc) 📋 pedantic allow
--------------------------------------------------------

### What it does

Checks for string literals that contain Unicode in a form
that is not equal to its
[NFC-recomposition](http://www.unicode.org/reports/tr15/#Norm_Forms).

### Why is this bad?

If such a string is compared to another, the results
may be surprising.

### Example

You may not see it, but “à”“ and “à”“ aren’t the same string. The
former when escaped is actually `"a\u{300}"` while the latter is `"\u{e0}"`.

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unicode_not_nfc)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unicode.rs#L55)

unimplemented
[¶](#unimplemented) 📋 restriction allow
-----------------------------------------------------

### What it does

Checks for usage of `unimplemented!`.

### Why restrict this?

This macro, or panics in general, may be unwanted in production code.

### Example

```
unimplemented!();
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unimplemented)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/panic_unimplemented.rs#L60)

uninhabited\_references
[¶](#uninhabited_references) 📋 nursery allow
--------------------------------------------------------------------

### What it does

It detects references to uninhabited types, such as `!` and
warns when those are either dereferenced or returned from a function.

### Why is this bad?

Dereferencing a reference to an uninhabited type would create
an instance of such a type, which cannot exist. This constitutes
undefined behaviour. Such a reference could have been created
by `unsafe` code.

### Example

The following function can return a reference to an uninhabited type
(`Infallible`) because it uses `unsafe` code to create it. However,
the user of such a function could dereference the return value and
trigger an undefined behavior from safe code.

```
fn create_ref() -> &'static std::convert::Infallible {
    unsafe { std::mem::transmute(&()) }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.76.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+uninhabited_references)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/uninhabited_references.rs#L9)

uninit\_assumed\_init
[¶](#uninit_assumed_init) 📋 correctness deny
------------------------------------------------------------------

### What it does

Checks for `MaybeUninit::uninit().assume_init()`.

### Why is this bad?

For most types, this is undefined behavior.

### Known problems

For now, we accept empty tuples and tuples / arrays
of `MaybeUninit`. There may be other types that allow uninitialized
data, but those are not yet rigorously defined.

### Example

```
// Beware the UB
use std::mem::MaybeUninit;

let _: usize = unsafe { MaybeUninit::uninit().assume_init() };
```

Note that the following is OK:

```
use std::mem::MaybeUninit;

let _: [MaybeUninit<bool>; 5] = unsafe {
    MaybeUninit::uninit().assume_init()
};
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.39.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+uninit_assumed_init)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4162)

uninit\_vec
[¶](#uninit_vec) 📋 correctness deny
-----------------------------------------------

### What it does

Checks for `set_len()` call that creates `Vec` with uninitialized elements.
This is commonly caused by calling `set_len()` right after allocating or
reserving a buffer with `new()`, `default()`, `with_capacity()`, or `reserve()`.

### Why is this bad?

It creates a `Vec` with uninitialized data, which leads to
undefined behavior with most safe operations. Notably, uninitialized
`Vec<u8>` must not be used with generic `Read`.

Moreover, calling `set_len()` on a `Vec` created with `new()` or `default()`
creates out-of-bound values that lead to heap memory corruption when used.

### Known Problems

This lint only checks directly adjacent statements.

### Example

```
let mut vec: Vec<u8> = Vec::with_capacity(1000);
unsafe { vec.set_len(1000); }
reader.read(&mut vec); // undefined behavior!
```

### How to fix?

1. Use an initialized buffer:

   ```
   let mut vec: Vec<u8> = vec![0; 1000];
   reader.read(&mut vec);
   ```
2. Wrap the content in `MaybeUninit`:

   ```
   let mut vec: Vec<MaybeUninit<T>> = Vec::with_capacity(1000);
   vec.set_len(1000);  // `MaybeUninit` can be uninitialized
   ```
3. If you are on 1.60.0 or later, `Vec::spare_capacity_mut()` is available:

   ```
   let mut vec: Vec<u8> = Vec::with_capacity(1000);
   let remaining = vec.spare_capacity_mut();  // `&mut [MaybeUninit<u8>]`
   // perform initialization with `remaining`
   vec.set_len(...);  // Safe to call `set_len()` on initialized part
   ```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.58.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+uninit_vec)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/uninit_vec.rs#L12)

uninlined\_format\_args
[¶](#uninlined_format_args) 📋 pedantic allow
--------------------------------------------------------------------

### What it does

Detect when a variable is not inlined in a format string,
and suggests to inline it.

### Why is this bad?

Non-inlined code is slightly more difficult to read and understand,
as it requires arguments to be matched against the format string.
The inlined syntax, where allowed, is simpler.

### Example

```
format!("{}", var);
format!("{:?}", var);
format!("{v:?}", v = var);
format!("{0} {0}", var);
format!("{0:1$}", var, width);
format!("{:.*}", prec, var);
```

Use instead:

```
format!("{var}");
format!("{var:?}");
format!("{var:?}");
format!("{var} {var}");
format!("{var:width$}");
format!("{var:.prec$}");
```

If `allow-mixed-uninlined-format-args` is set to `false` in clippy.toml,
the following code will also trigger the lint:

```
format!("{} {}", var, 1+2);
```

Use instead:

```
format!("{var} {}", 1+2);
```

### Known Problems

If a format string contains a numbered argument that cannot be inlined
nothing will be suggested, e.g. `println!("{0}={1}", var, 1+2)`.

### Configuration

* `allow-mixed-uninlined-format-args`: Whether to allow mixed uninlined format args, e.g. `format!("{} {}", a, foo.bar)`

  (default: `true`)
* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.66.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+uninlined_format_args)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/format_args.rs#L115)

unit\_arg
[¶](#unit_arg) 📋 complexity warn
------------------------------------------

### What it does

Checks for passing a unit value as an argument to a function without using a
unit literal (`()`).

### Why is this bad?

This is likely the result of an accidental semicolon.

### Example

```
foo({
    let a = bar();
    baz(a);
})
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unit_arg)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unit_types/mod.rs#L30)

unit\_cmp
[¶](#unit_cmp) 📋 correctness deny
-------------------------------------------

### What it does

Checks for comparisons to unit. This includes all binary
comparisons (like `==` and `<`) and asserts.

### Why is this bad?

Unit is always equal to itself, and thus is just a
clumsily written constant. Mostly this happens when someone accidentally
adds semicolons at the end of the operands.

### Example

```
if {
    foo();
} == {
    bar();
} {
    baz();
}
```

is equal to

```
{
    foo();
    bar();
    baz();
}
```

For asserts:

```
assert_eq!({ foo(); }, { bar(); });
```

will always succeed

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unit_cmp)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unit_types/mod.rs#L51)

unit\_hash
[¶](#unit_hash) 📋 correctness deny
---------------------------------------------

### What it does

Detects `().hash(_)`.

### Why is this bad?

Hashing a unit value doesn’t do anything as the implementation of `Hash` for `()` is a no-op.

### Example

```
match my_enum {
	Empty => ().hash(&mut state),
	WithValue(x) => x.hash(&mut state),
}
```

Use instead:

```
match my_enum {
	Empty => 0_u8.hash(&mut state),
	WithValue(x) => x.hash(&mut state),
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.58.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unit_hash)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4197)

unit\_return\_expecting\_ord
[¶](#unit_return_expecting_ord) 📋 correctness deny
-------------------------------------------------------------------------------

### What it does

Checks for functions that expect closures of type
Fn(…) -> Ord where the implemented closure returns the unit type.
The lint also suggests to remove the semi-colon at the end of the statement if present.

### Why is this bad?

Likely, returning the unit type is unintentional, and
could simply be caused by an extra semi-colon. Since () implements Ord
it doesn’t cause a compilation error.
This is the same reasoning behind the unit\_cmp lint.

### Known problems

If returning unit is intentional, then there is no
way of specifying this without triggering needless\_return lint

### Example

```
let mut twins = vec![(1, 1), (2, 2)];
twins.sort_by_key(|x| { x.1; });
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.47.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unit_return_expecting_ord)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unit_return_expecting_ord.rs#L9)

unnecessary\_box\_returns
[¶](#unnecessary_box_returns) 📋 pedantic allow
------------------------------------------------------------------------

### What it does

Checks for a return type containing a `Box<T>` where `T` implements `Sized`

The lint ignores `Box<T>` where `T` is larger than `unnecessary_box_size`,
as returning a large `T` directly may be detrimental to performance.

### Why is this bad?

It’s better to just return `T` in these cases. The caller may not need
the value to be boxed, and it’s expensive to free the memory once the
`Box<T>` been dropped.

### Example

```
fn foo() -> Box<String> {
    Box::new(String::from("Hello, world!"))
}
```

Use instead:

```
fn foo() -> String {
    String::from("Hello, world!")
}
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)
* `unnecessary-box-size`: The byte size a `T` in `Box<T>` can have, below which it triggers the `clippy::unnecessary_box` lint

  (default: `128`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.70.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_box_returns)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unnecessary_box_returns.rs#L10)

unnecessary\_cast
[¶](#unnecessary_cast) 📋 complexity warn
----------------------------------------------------------

### What it does

Checks for casts to the same type, casts of int literals to integer
types, casts of float literals to float types, and casts between raw
pointers that don’t change type or constness.

### Why is this bad?

It’s just unnecessary.

### Known problems

When the expression on the left is a function call, the lint considers
the return type to be a type alias if it’s aliased through a `use`
statement (like `use std::io::Result as IoResult`). It will not lint
such cases.

This check will only work on primitive types without any intermediate
references: raw pointers and trait objects may or may not work.

### Example

```
let _ = 2i32 as i32;
let _ = 0.5 as f32;
```

Better:

```
let _ = 2_i32;
let _ = 0.5_f32;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_cast)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L789)

unnecessary\_clippy\_cfg
[¶](#unnecessary_clippy_cfg) 📋 suspicious warn
-----------------------------------------------------------------------

### What it does

Checks for `#[cfg_attr(clippy, allow(clippy::lint))]`
and suggests to replace it with `#[allow(clippy::lint)]`.

### Why is this bad?

There is no reason to put clippy attributes behind a clippy `cfg` as they are not
run by anything else than clippy.

### Example

```
#![cfg_attr(clippy, allow(clippy::deprecated_cfg_attr))]
```

Use instead:

```
#![allow(clippy::deprecated_cfg_attr)]
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.78.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_clippy_cfg)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/attrs/mod.rs#L404)

unnecessary\_debug\_formatting
[¶](#unnecessary_debug_formatting) 📋 pedantic allow
----------------------------------------------------------------------------------

### What it does

Checks for `Debug` formatting (`{:?}`) applied to an `OsStr` or `Path`.

This includes:

* Format specifiers on `format_args!()` (width, precision have no effect)
* Format width too small for the format trait (e.g. `{:#02x}` outputs “0x1”
  so width 2 has no effect; minimum is 4 for alternate hex/octal/binary)

### Why is this bad?

Rust doesn’t guarantee what `Debug` formatting looks like, and it could
change in the future. `OsStr`s and `Path`s can be `Display` formatted
using their `display` methods.

Furthermore, with `Debug` formatting, certain characters are escaped.
Thus, a `Debug` formatted `Path` is less likely to be clickable.

### Example

```
let path = Path::new("...");
println!("The path is {:?}", path);
```

Use instead:

```
let path = Path::new("…");
println!("The path is {}", path.display());
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.87.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_debug_formatting)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/format_args.rs#L172)

unnecessary\_fallible\_conversions
[¶](#unnecessary_fallible_conversions) 📋 style warn
--------------------------------------------------------------------------------------

### What it does

Checks for calls to `TryInto::try_into` and `TryFrom::try_from` when their infallible counterparts
could be used.

### Why is this bad?

In those cases, the `TryInto` and `TryFrom` trait implementation is a blanket impl that forwards
to `Into` or `From`, which always succeeds.
The returned `Result<_, !>` requires error handling to get the contained value
even though the conversion can never fail.

### Example

```
let _: Result<i64, _> = 1i32.try_into();
let _: Result<i64, _> = <_>::try_from(1i32);
```

Use `from`/`into` instead:

```
let _: i64 = 1i32.into();
let _: i64 = <_>::from(1i32);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.75.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_fallible_conversions)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4236)

unnecessary\_filter\_map
[¶](#unnecessary_filter_map) 📋 complexity warn
-----------------------------------------------------------------------

### What it does

Checks for `filter_map` calls that could be replaced by `filter` or `map`.
More specifically it checks if the closure provided is only performing one of the
filter or map operations and suggests the appropriate option.

### Why is this bad?

Complexity. The intent is also clearer if only a single
operation is being performed.

### Example

```
let _ = (0..3).filter_map(|x| if x > 2 { Some(x) } else { None });

// As there is no transformation of the argument this could be written as:
let _ = (0..3).filter(|&x| x > 2);
```

```
let _ = (0..4).filter_map(|x| Some(x + 1));

// As there is no conditional check on the argument this could be written as:
let _ = (0..4).map(|x| x + 1);
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.31.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_filter_map)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4263)

unnecessary\_find\_map
[¶](#unnecessary_find_map) 📋 complexity warn
-------------------------------------------------------------------

### What it does

Checks for `find_map` calls that could be replaced by `find` or `map`. More
specifically it checks if the closure provided is only performing one of the
find or map operations and suggests the appropriate option.

### Why is this bad?

Complexity. The intent is also clearer if only a single
operation is being performed.

### Example

```
let _ = (0..3).find_map(|x| if x > 2 { Some(x) } else { None });

// As there is no transformation of the argument this could be written as:
let _ = (0..3).find(|&x| x > 2);
```

```
let _ = (0..4).find_map(|x| Some(x + 1));

// As there is no conditional check on the argument this could be written as:
let _ = (0..4).map(|x| x + 1).next();
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.61.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_find_map)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4293)

unnecessary\_first\_then\_check
[¶](#unnecessary_first_then_check) 📋 complexity warn
------------------------------------------------------------------------------------

### What it does

Checks the usage of `.first().is_some()` or `.first().is_none()` to check if a slice is
empty.

### Why is this bad?

Using `.is_empty()` is shorter and better communicates the intention.

### Example

```
let v = vec![1, 2, 3];
if v.first().is_none() {
    // The vector is empty...
}
```

Use instead:

```
let v = vec![1, 2, 3];
if v.is_empty() {
    // The vector is empty...
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.83.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_first_then_check)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4323)

unnecessary\_fold
[¶](#unnecessary_fold) 📋 style warn
-----------------------------------------------------

### What it does

Checks for usage of `fold` when a more succinct alternative exists.
Specifically, this checks for `fold`s which could be replaced by `any`, `all`,
`sum` or `product`, and for folds over an `Option`’s iterator which could be
replaced by `map_or`.

### Why is this bad?

Readability.

### Example

```
(0..3).fold(false, |acc, x| acc || x > 2);
opt.iter().fold(0, |acc, x| acc | x);
```

Use instead:

```
(0..3).any(|x| x > 2);
opt.as_ref().map_or(0, |x| 0 | x);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_fold)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4351)

unnecessary\_get\_then\_check
[¶](#unnecessary_get_then_check) 📋 complexity warn
--------------------------------------------------------------------------------

### What it does

Checks the usage of `.get().is_some()` or `.get().is_none()` on std map types.

### Why is this bad?

It can be done in one call with `.contains()`/`.contains_key()`.

### Example

```
let s: HashSet<String> = HashSet::new();
if s.get("a").is_some() {
    // code
}
```

Use instead:

```
let s: HashSet<String> = HashSet::new();
if s.contains("a") {
    // code
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.78.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_get_then_check)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4380)

unnecessary\_join
[¶](#unnecessary_join) 📋 pedantic allow
---------------------------------------------------------

### What it does

Checks for usage of `.collect::<Vec<String>>().join("")` on iterators.

### Why is this bad?

`.collect::<String>()` is more concise and might be more performant

### Example

```
let vector = vec!["hello",  "world"];
let output = vector.iter().map(|item| item.to_uppercase()).collect::<Vec<String>>().join("");
println!("{}", output);
```

The correct use would be:

```
let vector = vec!["hello",  "world"];
let output = vector.iter().map(|item| item.to_uppercase()).collect::<String>();
println!("{}", output);
```

### Known problems

While `.collect::<String>()` is sometimes more performant, there are cases where
using `.collect::<String>()` over `.collect::<Vec<String>>().join("")`
will prevent loop unrolling and will result in a negative performance impact.

Additionally, differences have been observed between aarch64 and x86\_64 assembly output,
with aarch64 tending to producing faster assembly in more cases when using `.collect::<String>()`

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.61.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_join)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4409)

unnecessary\_lazy\_evaluations
[¶](#unnecessary_lazy_evaluations) 📋 style warn
------------------------------------------------------------------------------

### What it does

As the counterpart to `or_fun_call`, this lint looks for unnecessary
lazily evaluated closures on `Option` and `Result`.

This lint suggests changing the following functions, when eager evaluation results in
simpler code:

* `unwrap_or_else` to `unwrap_or`
* `and_then` to `and`
* `or_else` to `or`
* `get_or_insert_with` to `get_or_insert`
* `ok_or_else` to `ok_or`
* `then` to `then_some` (for msrv >= 1.62.0)

### Why is this bad?

Using eager evaluation is shorter and simpler in some cases.

### Known problems

It is possible, but not recommended for `Deref` and `Index` to have
side effects. Eagerly evaluating them can change the semantics of the program.

### Example

```
let opt: Option<u32> = None;

opt.unwrap_or_else(|| 42);
```

Use instead:

```
let opt: Option<u32> = None;

opt.unwrap_or(42);
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.48.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_lazy_evaluations)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4441)

unnecessary\_literal\_bound
[¶](#unnecessary_literal_bound) 📋 pedantic allow
----------------------------------------------------------------------------

### What it does

Detects functions that are written to return `&str` that could return `&'static str` but instead return a `&'a str`.

### Why is this bad?

This leaves the caller unable to use the `&str` as `&'static str`, causing unnecessary allocations or confusion.
This is also most likely what you meant to write.

### Example

```
impl MyType {
    fn returns_literal(&self) -> &str {
        "Literal"
    }
}
```

Use instead:

```
impl MyType {
    fn returns_literal(&self) -> &'static str {
        "Literal"
    }
}
```

Or, in case you may return a non-literal `str` in future:

```
impl MyType {
    fn returns_literal<'a>(&'a self) -> &'a str {
        "Literal"
    }
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.84.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_literal_bound)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unnecessary_literal_bound.rs#L12)

unnecessary\_literal\_unwrap
[¶](#unnecessary_literal_unwrap) 📋 complexity warn
-------------------------------------------------------------------------------

### What it does

Checks for `.unwrap()` related calls on `Result`s and `Option`s that are constructed.

### Why is this bad?

It is better to write the value directly without the indirection.

### Examples

```
let val1 = Some(1).unwrap();
let val2 = Ok::<_, ()>(1).unwrap();
let val3 = Err::<(), _>(1).unwrap_err();
```

Use instead:

```
let val1 = 1;
let val2 = 1;
let val3 = 1;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.72.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_literal_unwrap)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4480)

unnecessary\_map\_on\_constructor
[¶](#unnecessary_map_on_constructor) 📋 complexity warn
----------------------------------------------------------------------------------------

### What it does

Suggests removing the use of a `map()` (or `map_err()`) method when an `Option` or `Result`
is being constructed.

### Why is this bad?

It introduces unnecessary complexity. Instead, the function can be called before
constructing the `Option` or `Result` from its return value.

### Example

```
Some(4).map(i32::swap_bytes)
```

Use instead:

```
Some(i32::swap_bytes(4))
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.74.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_map_on_constructor)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unnecessary_map_on_constructor.rs#L9)

unnecessary\_map\_or
[¶](#unnecessary_map_or) 📋 style warn
----------------------------------------------------------

### What it does

Converts some constructs mapping an enum value for equality or variant checks.

### Why is this bad?

Calls such as `opt.map_or(false, |val| val == 5)` are needlessly long and cumbersome,
and can be reduced to, for example, `opt == Some(5)` assuming `opt` implements `PartialEq`.
Also, calls such as `opt.map_or(true, |val| val == 5)` can be reduced to
`opt.is_none_or(|val| val == 5)`.
Calls that map the two variants of a `Result` to opposite boolean constants can be
reduced to `is_ok()` or `is_err()`.
This lint offers readability and conciseness improvements.

### Example

```
pub fn a(x: Option<i32>, result: Result<i32, i32>) -> (bool, bool, bool) {
    (
        x.map_or(false, |n| n == 5),
        x.map_or(true, |n| n > 5),
        result.map_or_else(|_| false, |_| true),
    )
}
```

Use instead:

```
pub fn a(x: Option<i32>, result: Result<i32, i32>) -> (bool, bool, bool) {
    (
        x == Some(5),
        x.is_none_or(|n| n > 5),
        result.is_ok(),
    )
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.84.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_map_or)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4506)

unnecessary\_min\_or\_max
[¶](#unnecessary_min_or_max) 📋 complexity warn
------------------------------------------------------------------------

### What it does

Checks for unnecessary calls to `min()` or `max()` in the following cases

* Either both side is constant
* One side is clearly larger than the other, like i32::MIN and an i32 variable

### Why is this bad?

In the aforementioned cases it is not necessary to call `min()` or `max()`
to compare values, it may even cause confusion.

### Example

```
let _ = 0.min(7_u32);
```

Use instead:

```
let _ = 0;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.81.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_min_or_max)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4545)

unnecessary\_mut\_passed
[¶](#unnecessary_mut_passed) 📋 style warn
------------------------------------------------------------------

### What it does

Detects passing a mutable reference to a function that only
requires an immutable reference.

### Why is this bad?

The mutable reference rules out all other references to
the value. Also the code misleads about the intent of the call site.

### Example

```
vec.push(&mut value);
```

Use instead:

```
vec.push(&value);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_mut_passed)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unnecessary_mut_passed.rs#L10)

unnecessary\_operation
[¶](#unnecessary_operation) 📋 complexity warn
--------------------------------------------------------------------

### What it does

Checks for expression statements that can be reduced to a
sub-expression.

### Why is this bad?

Expressions by themselves often have no side-effects.
Having such expressions reduces readability.

### Example

```
compute_array()[0];
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_operation)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/no_effect.rs#L56)

unnecessary\_option\_map\_or\_else
[¶](#unnecessary_option_map_or_else) 📋 suspicious warn
-----------------------------------------------------------------------------------------

### What it does

Checks for usage of `.map_or_else()` “map closure” for `Option` type.

### Why is this bad?

This can be written more concisely by using `unwrap_or_else()`.

### Example

```
let k = 10;
let x: Option<u32> = Some(4);
let y = x.map_or_else(|| 2 * k, |n| n);
```

Use instead:

```
let k = 10;
let x: Option<u32> = Some(4);
let y = x.unwrap_or_else(|| 2 * k);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.92.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_option_map_or_else)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4570)

unnecessary\_owned\_empty\_strings
[¶](#unnecessary_owned_empty_strings) 📋 style warn
-------------------------------------------------------------------------------------

### What it does

Detects cases of owned empty strings being passed as an argument to a function expecting `&str`

### Why is this bad?

This results in longer and less readable code

### Example

```
vec!["1", "2", "3"].join(&String::new());
```

Use instead:

```
vec!["1", "2", "3"].join("");
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.62.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_owned_empty_strings)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unnecessary_owned_empty_strings.rs#L11)

unnecessary\_rest\_pattern
[¶](#unnecessary_rest_pattern) 📋 restriction allow
-----------------------------------------------------------------------------

### What it does

Disallow the use of rest patterns that don’t capture any fields.

### Why restrict this?

It might lead to unhandled fields when the struct changes.

### Example

```
struct S {
    a: u8,
    b: u8,
    c: u8,
}

let s = S { a: 1, b: 2, c: 3 };

let S { a, b, c, .. } = s;
```

Use instead:

```
struct S {
    a: u8,
    b: u8,
    c: u8,
}

let s = S { a: 1, b: 2, c: 3 };

let S { a, b, c } = s;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.99.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_rest_pattern)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/rest_when_destructuring_struct.rs#L46)

unnecessary\_result\_map\_or\_else
[¶](#unnecessary_result_map_or_else) 📋 suspicious warn
-----------------------------------------------------------------------------------------

### What it does

Checks for usage of `.map_or_else()` “map closure” for `Result` type.

### Why is this bad?

This can be written more concisely by using `unwrap_or_else()`.

### Example

```
let x: Result<u32, ()> = Ok(0);
let y = x.map_or_else(|err| handle_error(err), |n| n);
```

Use instead:

```
let x: Result<u32, ()> = Ok(0);
let y = x.unwrap_or_else(|err| handle_error(err));
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.78.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_result_map_or_else)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4595)

unnecessary\_safety\_comment
[¶](#unnecessary_safety_comment) 📋 restriction allow
---------------------------------------------------------------------------------

### What it does

Checks for `// SAFETY:`  comments on safe code.

### Why restrict this?

Safe code has no safety requirements, so there is no need to
describe safety invariants.

### Example

```
use std::ptr::NonNull;
let a = &mut 42;

// SAFETY: references are guaranteed to be non-null.
let ptr = NonNull::new(a).unwrap();
```

Use instead:

```
use std::ptr::NonNull;
let a = &mut 42;

let ptr = NonNull::new(a).unwrap();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.67.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_safety_comment)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/undocumented_unsafe_blocks.rs#L66)

unnecessary\_safety\_doc
[¶](#unnecessary_safety_doc) 📋 restriction allow
-------------------------------------------------------------------------

### What it does

Checks for the doc comments of publicly visible
safe functions and traits and warns if there is a `# Safety` section.

### Why restrict this?

Safe functions and traits are safe to implement and therefore do not
need to describe safety preconditions that users are required to uphold.

### Examples

```
/// # Safety
///
/// This function should not be called before the horsemen are ready.
pub fn start_apocalypse_but_safely(u: &mut Universe) {
    unimplemented!();
}
```

The function is safe, so there shouldn’t be any preconditions
that have to be explained for safety reasons.

```
/// This function should really be documented
pub fn start_apocalypse(u: &mut Universe) {
    unimplemented!();
}
```

### Configuration

* `check-private-items`: Whether to also run the listed lints on private items.

  (default: `false`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.67.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_safety_doc)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/doc/mod.rs#L671)

unnecessary\_self\_imports
[¶](#unnecessary_self_imports) 📋 restriction allow
-----------------------------------------------------------------------------

### What it does

Checks for imports ending in `::{self}`.

### Why restrict this?

In most cases, this can be written much more cleanly by omitting `::{self}`.

### Known problems

Removing `::{self}` will cause any non-module items at the same path to also be imported.
This might cause a naming conflict (https://github.com/rust-lang/rustfmt/issues/3568). This lint makes no attempt
to detect this scenario and that is why it is a restriction lint.

### Example

```
use std::io::{self};
```

Use instead:

```
use std::io;
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.53.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_self_imports)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unnecessary_self_imports.rs#L7)

unnecessary\_semicolon
[¶](#unnecessary_semicolon) 📋 pedantic allow
-------------------------------------------------------------------

### What it does

Checks for the presence of a semicolon at the end of
a `match` or `if` statement evaluating to `()`.

### Why is this bad?

The semicolon is not needed, and may be removed to
avoid confusion and visual clutter.

### Example

```
if a > 10 {
    println!("a is greater than 10");
};
```

Use instead:

```
if a > 10 {
    println!("a is greater than 10");
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.86.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_semicolon)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unnecessary_semicolon.rs#L8)

unnecessary\_sort\_by
[¶](#unnecessary_sort_by) 📋 complexity warn
-----------------------------------------------------------------

### What it does

Checks for usage of `Vec::sort_by` passing in a closure
which compares the two arguments, either directly or indirectly.

### Why is this bad?

It is more clear to use `Vec::sort_by_key` (or `Vec::sort` if
possible) than to use `Vec::sort_by` and a more complicated
closure.

### Known problems

If the suggested `Vec::sort_by_key` uses Reverse and it isn’t already
imported by a use statement, then it will need to be added manually.

### Example

```
vec.sort_by(|a, b| a.foo().cmp(&b.foo()));
```

Use instead:

```
vec.sort_by_key(|a| a.foo());
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.46.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_sort_by)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4620)

unnecessary\_struct\_initialization
[¶](#unnecessary_struct_initialization) 📋 nursery allow
-------------------------------------------------------------------------------------------

### What it does

Checks for initialization of an identical `struct` from another instance
of the type, either by copying a base without setting any field or by
moving all fields individually.

### Why is this bad?

Readability suffers from unnecessary struct building.

### Example

```
struct S { s: String }

let a = S { s: String::from("Hello, world!") };
let b = S { ..a };
```

Use instead:

```
struct S { s: String }

let a = S { s: String::from("Hello, world!") };
let b = a;
```

The struct literal `S { ..a }` in the assignment to `b` could be replaced
with just `a`.

### Known Problems

Has false positives when the base is a place expression that cannot be
moved out of, see [#10547](https://github.com/rust-lang/rust-clippy/issues/10547).

Empty structs are ignored by the lint.

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.70.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_struct_initialization)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unnecessary_struct_initialization.rs#L10)

unnecessary\_to\_owned
[¶](#unnecessary_to_owned) 📋 perf warn
-------------------------------------------------------------

### What it does

Checks for unnecessary calls to [`ToOwned::to_owned`](https://doc.rust-lang.org/std/borrow/trait.ToOwned.html#tymethod.to_owned)
and other `to_owned`-like functions.

### Why is this bad?

The unnecessary calls result in useless allocations.

### Known problems

`unnecessary_to_owned` can falsely trigger if `IntoIterator::into_iter` is applied to an
owned copy of a resource and the resource is later used mutably. See
[#8148](https://github.com/rust-lang/rust-clippy/issues/8148).

### Example

```
let path = std::path::Path::new("x");
foo(&path.to_string_lossy().to_string());
fn foo(s: &str) {}
```

Use instead:

```
let path = std::path::Path::new("x");
foo(&path.to_string_lossy());
fn foo(s: &str) {}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.59.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_to_owned)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4654)

unnecessary\_trailing\_comma
[¶](#unnecessary_trailing_comma) 📋 pedantic allow
------------------------------------------------------------------------------

### What it does

Suggests removing an unnecessary trailing comma before the closing parenthesis in
single-line macro invocations.

### Why is this bad?

The trailing comma is redundant and removing it is more consistent with how
`rustfmt` formats regular function calls.

### Known limitations

This lint currently only runs on format-like macros (e.g. `format!`, `println!`,
`write!`) because it relies on format-argument parsing; applying it to arbitrary
user macros could cause incorrect suggestions. It may be extended to other
macros in the future. Only single-line macro invocations are linted.

### Example

```
println!("Foo={}", 1,);
```

Use instead:

```
println!("Foo={}", 1);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.95.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_trailing_comma)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/format_args.rs#L207)

unnecessary\_unwrap
[¶](#unnecessary_unwrap) 📋 complexity warn
--------------------------------------------------------------

### What it does

Checks for calls of `unwrap[_err]()` that cannot fail.

### Why is this bad?

Using `if let` or `match` is more idiomatic.

### Example

```
if option.is_some() {
    do_something_with(option.unwrap())
}
```

Could be written:

```
if let Some(value) = option {
    do_something_with(value)
}
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_unwrap)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unwrap.rs#L51)

unnecessary\_unwrap\_unchecked
[¶](#unnecessary_unwrap_unchecked) 📋 complexity warn
-----------------------------------------------------------------------------------

### What it does

Checks for calls to `unwrap_unchecked` when an `_unchecked` variant of the function exists.

### Why is this bad?

Calling the non-unchecked variant may result in checking that is then discarded
if `unwrap_unchecked` is called directly afterwards, whereas the unchecked
variant most likely avoids performing the check completely.

### Known problems

The unchecked variant is only suggested if it’s defined in the same `impl` block
as the non-unchecked one

### Example

```
let s = unsafe { std::str::from_utf8(&[]).unwrap_unchecked() };
```

Use instead:

```
let s = unsafe { std::str::from_utf8_unchecked(&[]) };
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.98.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_unwrap_unchecked)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4685)

unnecessary\_wraps
[¶](#unnecessary_wraps) 📋 pedantic allow
-----------------------------------------------------------

### What it does

Checks for private functions that only return `Ok` or `Some`.

### Why is this bad?

It is not meaningful to wrap values when no `None` or `Err` is returned.

### Known problems

There can be false positives if the function signature is designed to
fit some external requirement.

### Example

```
fn get_cool_number(a: bool, b: bool) -> Option<i32> {
    if a && b {
        return Some(50);
    }
    if a {
        Some(0)
    } else {
        Some(10)
    }
}
```

Use instead:

```
fn get_cool_number(a: bool, b: bool) -> i32 {
    if a && b {
        return 50;
    }
    if a {
        0
    } else {
        10
    }
}
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.50.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnecessary_wraps)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unnecessary_wraps.rs#L19)

unneeded\_field\_pattern
[¶](#unneeded_field_pattern) 📋 restriction allow
-------------------------------------------------------------------------

### What it does

Checks for structure field patterns bound to wildcards.

### Why restrict this?

Using `..` instead is shorter and leaves the focus on
the fields that are actually bound.

### Example

```
let f = Foo { a: 0, b: 0, c: 0 };

match f {
    Foo { a: _, b: 0, .. } => {},
    Foo { a: _, b: _, c: _ } => {},
}
```

Use instead:

```
let f = Foo { a: 0, b: 0, c: 0 };

match f {
    Foo { b: 0, .. } => {},
    Foo { .. } => {},
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unneeded_field_pattern)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/misc_early/mod.rs#L154)

unneeded\_struct\_pattern
[¶](#unneeded_struct_pattern) 📋 style warn
--------------------------------------------------------------------

### What it does

Checks for struct patterns that match against unit variant.

### Why is this bad?

Struct pattern `{ }` or `{ .. }` is not needed for unit variant.

### Example

```
match Some(42) {
    Some(v) => v,
    None { .. } => 0,
};
// Or
match Some(42) {
    Some(v) => v,
    None { } => 0,
};
```

Use instead:

```
match Some(42) {
    Some(v) => v,
    None => 0,
};
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.86.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unneeded_struct_pattern)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unneeded_struct_pattern.rs#L8)

unneeded\_wildcard\_pattern
[¶](#unneeded_wildcard_pattern) 📋 complexity warn
-----------------------------------------------------------------------------

### What it does

Checks for tuple and struct patterns with a wildcard
pattern (`_`) is next to a rest pattern (`..`).

*NOTE*: While `_, ..` means there is at least one element left, `..`
means there are 0 or more elements left. This can make a difference
when refactoring, but shouldn’t result in errors in the refactored code,
since the wildcard pattern isn’t used anyway.

### Why is this bad?

The wildcard pattern is unneeded as the rest pattern
can match that element as well.

### Example

```
match t {
    TupleStruct(0, .., _) => (),
    _ => (),
}
```

Use instead:

```
match t {
    TupleStruct(0, ..) => (),
    _ => (),
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.40.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unneeded_wildcard_pattern)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/misc_early/mod.rs#L197)

unnested\_or\_patterns
[¶](#unnested_or_patterns) 📋 pedantic allow
------------------------------------------------------------------

### What it does

Checks for unnested or-patterns, e.g., `Some(0) | Some(2)` and
suggests replacing the pattern with a nested one, `Some(0 | 2)`.

Another way to think of this is that it rewrites patterns in
*disjunctive normal form (DNF)* into *conjunctive normal form (CNF)*.

### Why is this bad?

In the example above, `Some` is repeated, which unnecessarily complicates the pattern.

### Example

```
fn main() {
    if let Some(0) | Some(2) = Some(0) {}
}
```

Use instead:

```
fn main() {
    if let Some(0 | 2) = Some(0) {}
}
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.46.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unnested_or_patterns)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unnested_or_patterns.rs#L21)

unreachable
[¶](#unreachable) 📋 restriction allow
-------------------------------------------------

### What it does

Checks for usage of `unreachable!`.

### Why restrict this?

This macro, or panics in general, may be unwanted in production code.

### Example

```
unreachable!();
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.40.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unreachable)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/panic_unimplemented.rs#L77)

unreadable\_literal
[¶](#unreadable_literal) 📋 pedantic allow
-------------------------------------------------------------

### What it does

Warns if a long integral or floating-point constant does
not contain underscores.

### Why is this bad?

Reading long numbers is difficult without separators.

### Example

```
61864918973511
```

Use instead:

```
61_864_918_973_511
```

### Configuration

* `unreadable-literal-lint-fractions`: Should the fraction of a decimal be linted to include separators.

  (default: `true`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unreadable_literal)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/literal_representation.rs#L101)

unsafe\_derive\_deserialize
[¶](#unsafe_derive_deserialize) 📋 pedantic allow
----------------------------------------------------------------------------

### What it does

Checks for deriving `serde::Deserialize` on a type that
has methods using `unsafe`.

### Why is this bad?

Deriving `serde::Deserialize` will create a constructor
that may violate invariants held by another constructor.

### Example

```
use serde::Deserialize;

#[derive(Deserialize)]
pub struct Foo {
    // ..
}

impl Foo {
    pub fn new() -> Self {
        // setup here ..
    }

    pub unsafe fn parts() -> (&str, &str) {
        // assumes invariants hold
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.45.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unsafe_derive_deserialize)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/derive/mod.rs#L152)

unsafe\_removed\_from\_name
[¶](#unsafe_removed_from_name) 📋 style warn
-----------------------------------------------------------------------

### What it does

Checks for imports that remove “unsafe” from an item’s
name.

### Why is this bad?

Renaming makes it less clear which traits and
structures are unsafe.

### Example

```
use std::cell::{UnsafeCell as TotallySafeCell};

extern crate crossbeam;
use crossbeam::{spawn_unsafe as spawn};
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unsafe_removed_from_name)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unsafe_removed_from_name.rs#L7)

unsafe\_vector\_initialization
[¶](#unsafe_vector_initialization) 📋 deprecated none
-----------------------------------------------------------------------------------

### What it does

Nothing. This lint has been deprecated

### Deprecation reason

The suggested alternative could be substantially slower.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Deprecated in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unsafe_vector_initialization)

unseparated\_literal\_suffix
[¶](#unseparated_literal_suffix) 📋 restriction allow
---------------------------------------------------------------------------------

### What it does

Warns if literal suffixes are not separated by an
underscore.
To enforce unseparated literal suffix style,
see the `separated_literal_suffix` lint.

### Why restrict this?

Suffix style should be consistent.

### Example

```
123832i32
```

Use instead:

```
123832_i32
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unseparated_literal_suffix)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/misc_early/mod.rs#L236)

unsound\_collection\_transmute
[¶](#unsound_collection_transmute) 📋 correctness deny
------------------------------------------------------------------------------------

### What it does

Checks for transmutes between collections whose
types have different ABI, size or alignment.

### Why is this bad?

This is undefined behavior.

### Known problems

Currently, we cannot know whether a type is a
collection, so we just lint the ones that come with `std`.

### Example

```
// different size, therefore likely out-of-bounds memory access
// You absolutely do not want this in your code!
unsafe {
    std::mem::transmute::<_, Vec<u32>>(vec![2_u16])
};
```

You must always iterate, map and collect the values:

```
vec![2_u16].into_iter().map(u32::from).collect::<Vec<_>>();
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.40.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unsound_collection_transmute)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/transmute/mod.rs#L397)

unstable\_as\_mut\_slice
[¶](#unstable_as_mut_slice) 📋 deprecated none
----------------------------------------------------------------------

### What it does

Nothing. This lint has been deprecated

### Deprecation reason

`Vec::as_mut_slice` is now stable.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Deprecated in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unstable_as_mut_slice)

unstable\_as\_slice
[¶](#unstable_as_slice) 📋 deprecated none
-------------------------------------------------------------

### What it does

Nothing. This lint has been deprecated

### Deprecation reason

`Vec::as_slice` is now stable.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Deprecated in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unstable_as_slice)

unused\_async
[¶](#unused_async) 📋 pedantic allow
-------------------------------------------------

### What it does

Checks for functions that are declared `async` but have no `.await`s inside of them.

### Why is this bad?

Async functions with no async code create overhead, both mentally and computationally.
Callers of async methods either need to be calling from an async function themselves or run it on an executor, both of which
causes runtime overhead and hassle for the caller.

### Example

```
async fn get_random_number() -> i64 {
    4 // Chosen by fair dice roll. Guaranteed to be random.
}
let number_future = get_random_number();
```

Use instead:

```
fn get_random_number_improved() -> i64 {
    4 // Chosen by fair dice roll. Guaranteed to be random.
}
let number_future = async { get_random_number_improved() };
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.54.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unused_async)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unused_async.rs#L17)

unused\_async\_trait\_impl
[¶](#unused_async_trait_impl) 📋 pedantic allow
-------------------------------------------------------------------------

### What it does

Checks for trait method implementations that are declared `async` but have no `.await`s inside of them.

### Why is this bad?

Async functions with no async code create computational overhead.
Even though the trait requires the method to return a future,
returning a `core::future::ready` with the result is more efficient
as it reduces the number of states in the Future state machine by at least one.

Note that the behaviour is slightly different when using `core::future::ready`,
as the value is computed immediately and stored in a future for later retrieval at the first (and only valid) call to `poll`.
An `async` block generates code that completely defers the computation of this value until the Future is polled.

### Example

```
trait AsyncTrait {
    async fn get_random_number() -> i64;
}

impl AsyncTrait for () {
    async fn get_random_number() -> i64 {
        4 // Chosen by fair dice roll. Guaranteed to be random.
    }
}
```

Use instead:

```
trait AsyncTrait {
    async fn get_random_number() -> i64;
}

impl AsyncTrait for () {
    fn get_random_number() -> impl Future<Output = i64> {
        core::future::ready(4) // Chosen by fair dice roll. Guaranteed to be random.
    }
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.98.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unused_async_trait_impl)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unused_async.rs#L47)

unused\_collect
[¶](#unused_collect) 📋 deprecated none
------------------------------------------------------

### What it does

Nothing. This lint has been deprecated

### Deprecation reason

`Iterator::collect` is now marked as `#[must_use]`.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Deprecated in: 1.39.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unused_collect)

unused\_enumerate\_index
[¶](#unused_enumerate_index) 📋 style warn
------------------------------------------------------------------

### What it does

Checks for uses of the `enumerate` method where the index is unused (`_`)

### Why is this bad?

The index from `.enumerate()` is immediately dropped.

### Example

```
let v = vec![1, 2, 3, 4];
for (_, x) in v.iter().enumerate() {
    println!("{x}");
}
```

Use instead:

```
let v = vec![1, 2, 3, 4];
for x in v.iter() {
    println!("{x}");
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.75.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unused_enumerate_index)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L670)

unused\_format\_specs
[¶](#unused_format_specs) 📋 complexity warn
-----------------------------------------------------------------

### What it does

Detects [formatting parameters](https://doc.rust-lang.org/std/fmt/index.html#formatting-parameters) that have no effect on the output of
`format!()`, `println!()` or similar macros.

This includes:

* Format specifiers on `format_args!()` (width, precision have no effect)
* Format width too small for the format trait (e.g. `{:#02x}` outputs “0x1”
  so width 2 has no effect; minimum is 4 for alternate hex/octal/binary)

### Why is this bad?

Shorter format specifiers are easier to read, it may also indicate that
an expected formatting operation such as adding padding isn’t happening.

### Example

```
println!("{:.}", 1.0);

println!("not padded: {:5}", format_args!("..."));

// width 2 has no effect for alternate hex (outputs "0x1")
format!("{:#02x}", 1_u8);
```

Use instead:

```
println!("{}", 1.0);

println!("not padded: {}", format_args!("..."));
// OR
println!("padded: {:5}", format!("..."));

format!("{:#04x}", 1_u8);  // width 4 for two-digit zero-padded hex
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.66.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unused_format_specs)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/format_args.rs#L236)

unused\_io\_amount
[¶](#unused_io_amount) 📋 correctness deny
------------------------------------------------------------

### What it does

Checks for unused written/read amount.

### Why is this bad?

`io::Write::write(_vectored)` and
`io::Read::read(_vectored)` are not guaranteed to
process the entire buffer. They return how many bytes were processed, which
might be smaller
than a given buffer’s length. If you don’t need to deal with
partial-write/read, use
`write_all`/`read_exact` instead.

When working with asynchronous code (either with the `futures`
crate or with `tokio`), a similar issue exists for
`AsyncWriteExt::write()` and `AsyncReadExt::read()` : these
functions are also not guaranteed to process the entire
buffer. Your code should either handle partial-writes/reads, or
call the `write_all`/`read_exact` methods on those traits instead.

### Known problems

Detects only common patterns.

### Examples

```
use std::io;
fn foo<W: io::Write>(w: &mut W) -> io::Result<()> {
    w.write(b"foo")?;
    Ok(())
}
```

Use instead:

```
use std::io;
fn foo<W: io::Write>(w: &mut W) -> io::Result<()> {
    w.write_all(b"foo")?;
    Ok(())
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unused_io_amount)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unused_io_amount.rs#L11)

unused\_peekable
[¶](#unused_peekable) 📋 nursery allow
------------------------------------------------------

### What it does

Checks for the creation of a `peekable` iterator that is never `.peek()`ed

### Why is this bad?

Creating a peekable iterator without using any of its methods is likely a mistake,
or just a leftover after a refactor.

### Example

```
let collection = vec![1, 2, 3];
let iter = collection.iter().peekable();

for item in iter {
    // ...
}
```

Use instead:

```
let collection = vec![1, 2, 3];
let iter = collection.iter();

for item in iter {
    // ...
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.65.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unused_peekable)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unused_peekable.rs#L12)

unused\_result\_ok
[¶](#unused_result_ok) 📋 restriction allow
-------------------------------------------------------------

### What it does

Checks for calls to `Result::ok()` without using the returned `Option`.

### Why is this bad?

Using `Result::ok()` may look like the result is checked like `unwrap` or `expect` would do
but it only silences the warning caused by `#[must_use]` on the `Result`.

### Example

```
some_function().ok();
```

Use instead:

```
let _ = some_function();
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.82.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unused_result_ok)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unused_result_ok.rs#L9)

unused\_rounding
[¶](#unused_rounding) 📋 nursery allow
------------------------------------------------------

### What it does

Detects cases where a whole-number literal float is being rounded, using
the `floor`, `ceil`, or `round` methods.

### Why is this bad?

This is unnecessary and confusing to the reader. Doing this is probably a mistake.

### Example

```
let x = 1f32.ceil();
```

Use instead:

```
let x = 1f32;
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.63.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unused_rounding)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unused_rounding.rs#L9)

unused\_self
[¶](#unused_self) 📋 pedantic allow
-----------------------------------------------

### What it does

Checks methods that contain a `self` argument but don’t use it

### Why is this bad?

It may be clearer to define the method as an associated function instead
of an instance method if it doesn’t require `self`.

### Example

```
struct A;
impl A {
    fn method(&self) {}
}
```

Could be written:

```
struct A;
impl A {
    fn method() {}
}
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.40.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unused_self)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unused_self.rs#L8)

unused\_trait\_names
[¶](#unused_trait_names) 📋 restriction allow
-----------------------------------------------------------------

### What it does

Checks for `use Trait` where the Trait is only used for its methods and not referenced by a path directly.

### Why is this bad?

Traits imported that aren’t used directly can be imported anonymously with `use Trait as _`.
It is more explicit, avoids polluting the current scope with unused names and can be useful to show which imports are required for traits.

### Example

```
use std::fmt::Write;

fn main() {
    let mut s = String::new();
    let _ = write!(s, "hello, world!");
    println!("{s}");
}
```

Use instead:

```
use std::fmt::Write as _;

fn main() {
    let mut s = String::new();
    let _ = write!(s, "hello, world!");
    println!("{s}");
}
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.83.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unused_trait_names)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unused_trait_names.rs#L12)

unused\_unit
[¶](#unused_unit) 📋 style warn
-------------------------------------------

### What it does

Checks for unit (`()`) expressions that can be removed.

### Why is this bad?

Such expressions add no value, but can make the code
less readable. Depending on formatting they can make a `break` or `return`
statement look like a function call.

### Example

```
fn return_unit() -> () {
    ()
}
```

is equivalent to

```
fn return_unit() {}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.31.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unused_unit)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unused_unit.rs#L16)

unusual\_byte\_groupings
[¶](#unusual_byte_groupings) 📋 style warn
------------------------------------------------------------------

### What it does

Warns if hexadecimal or binary literals are not grouped
by nibble or byte.

### Why is this bad?

Negatively impacts readability.

### Example

```
let x: u32 = 0xFFF_FFF;
let y: u8 = 0b01_011_101;
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.49.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unusual_byte_groupings)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/literal_representation.rs#L128)

unwrap\_in\_result
[¶](#unwrap_in_result) 📋 restriction allow
-------------------------------------------------------------

### What it does

Checks for functions of type `Result` that contain `expect()` or `unwrap()`

### Why restrict this?

These functions promote recoverable errors to non-recoverable errors,
which may be undesirable in code bases which wish to avoid panics,
or be a bug in the specific function.

### Known problems

This can cause false positives in functions that handle both recoverable and non recoverable errors.

### Example

Before:

```
fn divisible_by_3(i_str: String) -> Result<(), String> {
    let i = i_str
        .parse::<i32>()
        .expect("cannot divide the input by three");

    if i % 3 != 0 {
        Err("Number is not divisible by 3")?
    }

    Ok(())
}
```

After:

```
fn divisible_by_3(i_str: String) -> Result<(), String> {
    let i = i_str
        .parse::<i32>()
        .map_err(|e| format!("cannot divide the input by three: {}", e))?;

    if i % 3 != 0 {
        Err("Number is not divisible by 3")?
    }

    Ok(())
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.48.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unwrap_in_result)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/unwrap_in_result.rs#L10)

unwrap\_or\_default
[¶](#unwrap_or_default) 📋 style warn
--------------------------------------------------------

### What it does

Checks for usages of the following functions with an argument that constructs a default value
(e.g., `Default::default` or `String::new`):

* `unwrap_or`
* `unwrap_or_else`
* `or_insert`
* `or_insert_with`

### Why is this bad?

Readability. Using `unwrap_or_default` in place of `unwrap_or`/`unwrap_or_else`, or `or_default`
in place of `or_insert`/`or_insert_with`, is simpler and more concise.

### Known problems

In some cases, the argument of `unwrap_or`, etc. is needed for type inference. The lint uses a
heuristic to try to identify such cases. However, the heuristic can produce false negatives.

### Examples

```
x.unwrap_or(Default::default());
map.entry(42).or_insert_with(String::new);
```

Use instead:

```
x.unwrap_or_default();
map.entry(42).or_default();
```

### Past names

* unwrap\_or\_else\_default

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.56.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unwrap_or_default)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4713)

unwrap\_used
[¶](#unwrap_used) 📋 restriction allow
--------------------------------------------------

### What it does

Checks for `.unwrap()` or `.unwrap_err()` calls on `Result`s and `.unwrap()` call on `Option`s.

### Why restrict this?

It is better to handle the `None` or `Err` case,
or at least call `.expect(_)` with a more helpful message. Still, for a lot of
quick-and-dirty code, `unwrap` is a good choice, which is why this lint is
`Allow` by default.

`result.unwrap()` will let the thread panic on `Err` values.
Normally, you want to implement more sophisticated error handling,
and propagate errors upwards with `?` operator.

Even if you want to panic on errors, not all `Error`s implement good
messages on display. Therefore, it may be beneficial to look at the places
where they may get displayed. Activate this lint to do just that.

### Examples

```
option.unwrap();
result.unwrap();
```

Use instead:

```
option.expect("more helpful message");
result.expect("more helpful message");
```

If [expect\_used](#expect_used) is enabled, instead:

```
option?;

// or

result?;
```

### Past names

* option\_unwrap\_used
* result\_unwrap\_used

### Configuration

* `allow-unwrap-in-consts`: Whether `unwrap` should be allowed in code always evaluated at compile time

  (default: `true`)
* `allow-unwrap-in-tests`: Whether `unwrap` should be allowed in test functions or `#[cfg(test)]`

  (default: `false`)
* `allow-unwrap-types`: List of types to allow `unwrap()` and `expect()` on.

#### Example

```
allow-unwrap-types = [ "std::sync::LockResult" ]
```

(default: `[]`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.45.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+unwrap_used)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4751)

upper\_case\_acronyms
[¶](#upper_case_acronyms) 📋 style warn
------------------------------------------------------------

### What it does

Checks for fully capitalized names and optionally names containing a capitalized acronym.

### Why is this bad?

In CamelCase, acronyms count as one word.
See [naming conventions](https://rust-lang.github.io/api-guidelines/naming.html#casing-conforms-to-rfc-430-c-case)
for more.

By default, the lint only triggers on fully-capitalized names.
You can use the `upper-case-acronyms-aggressive: true` config option to enable linting
on all camel case names

### Known problems

When two acronyms are contiguous, the lint can’t tell where
the first acronym ends and the second starts, so it suggests to lowercase all of
the letters in the second acronym.

### Example

```
struct HTTPResponse;
```

Use instead:

```
struct HttpResponse;
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)
* `upper-case-acronyms-aggressive`: Enables verbose mode. Triggers if there is more than one uppercase char next to each other

  (default: `false`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.51.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+upper_case_acronyms)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/upper_case_acronyms.rs#L9)

use\_debug
[¶](#use_debug) 📋 restriction allow
----------------------------------------------

### What it does

Checks for usage of `Debug` formatting. The purpose of this
lint is to catch debugging remnants.

### Why restrict this?

The purpose of the `Debug` trait is to facilitate debugging Rust code,
and [no guarantees are made about its output](https://doc.rust-lang.org/stable/std/fmt/trait.Debug.html#stability).
It should not be used in user-facing output.

### Example

```
println!("{:?}", foo);
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+use_debug)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/write/mod.rs#L128)

use\_self
[¶](#use_self) 📋 nursery allow
----------------------------------------

### What it does

Checks for unnecessary repetition of structure name when a
replacement with `Self` is applicable.

### Why is this bad?

Unnecessary repetition. Mixed use of `Self` and struct
name
feels inconsistent.

### Known problems

* Unaddressed false negative in fn bodies of trait implementations

### Example

```
struct Foo;
impl Foo {
    fn new() -> Foo {
        Foo {}
    }
}
```

could be

```
struct Foo;
impl Foo {
    fn new() -> Self {
        Self {}
    }
}
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)
* `recursive-self-in-type-definitions`: Whether the type itself in a struct or enum should be replaced with `Self` when encountering recursive types.

  (default: `true`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+use_self)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/use_self.rs#L21)

used\_underscore\_binding
[¶](#used_underscore_binding) 📋 pedantic allow
------------------------------------------------------------------------

### What it does

Checks for the use of bindings with a single leading
underscore.

### Why is this bad?

A single leading underscore is usually used to indicate
that a binding will not be used. Using such a binding breaks this
expectation.

### Known problems

The lint does not work properly with desugaring and
macro, it has been allowed in the meantime.

### Example

```
let _x = 0;
let y = _x + 1; // Here we are using `_x`, even though it has a leading
                // underscore. We should rename `_x` to `x`
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+used_underscore_binding)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/misc.rs#L33)

used\_underscore\_items
[¶](#used_underscore_items) 📋 pedantic allow
--------------------------------------------------------------------

### What it does

Checks for the use of item with a single leading
underscore.

### Why is this bad?

A single leading underscore is usually used to indicate
that a item will not be used. Using such a item breaks this
expectation.

### Example

```
fn _foo() {}

struct _FooStruct {}

fn main() {
    _foo();
    let _ = _FooStruct{};
}
```

Use instead:

```
fn foo() {}

struct FooStruct {}

fn main() {
    foo();
    let _ = FooStruct{};
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.83.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+used_underscore_items)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/misc.rs#L59)

useless\_asref
[¶](#useless_asref) 📋 complexity warn
----------------------------------------------------

### What it does

Checks for usage of `.as_ref()` or `.as_mut()` where the
types before and after the call are the same.

### Why is this bad?

The call is unnecessary.

### Example

```
let x: &[i32] = &[1, 2, 3, 4, 5];
do_stuff(x.as_ref());
```

The correct use would be:

```
let x: &[i32] = &[1, 2, 3, 4, 5];
do_stuff(x);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+useless_asref)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4801)

useless\_attribute
[¶](#useless_attribute) 📋 correctness deny
-------------------------------------------------------------

### What it does

Checks for `extern crate` and `use` items annotated with
lint attributes.

This lint permits lint attributes for lints emitted on the items themself.
For `use` items these lints are:

* ambiguous\_glob\_reexports
* dead\_code
* deprecated
* hidden\_glob\_reexports
* unreachable\_pub
* unused
* unused\_braces
* unused\_import\_braces
* clippy::disallowed\_types
* clippy::enum\_glob\_use
* clippy::macro\_use\_imports
* clippy::module\_name\_repetitions
* clippy::redundant\_pub\_crate
* clippy::single\_component\_path\_imports
* clippy::unsafe\_removed\_from\_name
* clippy::wildcard\_imports

For `extern crate` items these lints are:

* `unused_imports` on items with `#[macro_use]`

### Why is this bad?

Lint attributes have no effect on crate imports. Most
likely a `!` was forgotten.

### Example

```
#[deny(dead_code)]
extern crate foo;
#[forbid(dead_code)]
use foo::bar;
```

Use instead:

```
#[allow(unused_imports)]
use foo::baz;
#[allow(unused_imports)]
#[macro_use]
extern crate baz;
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+useless_attribute)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/attrs/mod.rs#L428)

useless\_borrows\_in\_formatting
[¶](#useless_borrows_in_formatting) 📋 perf warn
--------------------------------------------------------------------------------

### What it does

Detects format!-style macros (e.g. `format!`, `println!`, `write!`) where an argument
is passed with an explicit `&` but the value is already a reference, resulting in a
double reference (e.g. `&&T`).

### Why is this bad?

The extra `&` is redundant and can make the code less clear. Format macros take
references to the arguments internally, so passing `&x` when `x` is already a
reference produces a double reference. The compiler is currently unable to
optimize double references, which results in about 6% degradation per call.

### Example

```
let s: &str = "hello";
println!("{}", &s);
```

Use instead:

```
let s: &str = "hello";
println!("{}", s);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.97.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+useless_borrows_in_formatting)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/format_args.rs#L277)

useless\_concat
[¶](#useless_concat) 📋 complexity warn
------------------------------------------------------

### What it does

Checks that the `concat!` macro has at least two arguments.

### Why is this bad?

If there are less than 2 arguments, then calling the macro is doing nothing.

### Example

```
let x = concat!("a");
```

Use instead:

```
let x = "a";
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.89.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+useless_concat)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/useless_concat.rs#L11)

useless\_conversion
[¶](#useless_conversion) 📋 complexity warn
--------------------------------------------------------------

### What it does

Checks for `Into`, `TryInto`, `From`, `TryFrom`, or `IntoIterator` calls
which uselessly convert to the same type.

### Why is this bad?

Redundant code.

### Example

```
// format!() returns a `String`
let s: String = format!("hello").into();
```

Use instead:

```
let s: String = format!("hello");
```

### Past names

* identity\_conversion

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.45.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+useless_conversion)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/useless_conversion.rs#L20)

useless\_format
[¶](#useless_format) 📋 complexity warn
------------------------------------------------------

### What it does

Checks for the use of `format!("string literal with no argument")` and `format!("{}", foo)` where `foo` is a string.

### Why is this bad?

There is no point of doing that. `format!("foo")` can
be replaced by `"foo".to_owned()` if you really need a `String`. The even
worse `&format!("foo")` is often encountered in the wild. `format!("{}", foo)` can be replaced by `foo.clone()` if `foo: String` or `foo.to_owned()`
if `foo: &str`.

### Examples

```
let foo = "foo";
format!("{}", foo);
```

Use instead:

```
let foo = "foo";
foo.to_owned();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+useless_format)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/format.rs#L13)

useless\_let\_if\_seq
[¶](#useless_let_if_seq) 📋 nursery allow
--------------------------------------------------------------

### What it does

Checks for variable declarations immediately followed by a
conditional affectation.

### Why is this bad?

This is not idiomatic Rust.

### Example

```
let foo;

if bar() {
    foo = 42;
} else {
    foo = 0;
}

let mut baz = None;

if bar() {
    baz = Some(42);
}
```

should be written

```
let foo = if bar() {
    42
} else {
    0
};

let baz = if bar() {
    Some(42)
} else {
    None
};
```

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+useless_let_if_seq)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/let_if_seq.rs#L10)

useless\_nonzero\_new\_unchecked
[¶](#useless_nonzero_new_unchecked) 📋 complexity warn
--------------------------------------------------------------------------------------

### What it does

Checks for `NonZero*::new_unchecked()` being used in a `const` context.

### Why is this bad?

Using `NonZero*::new_unchecked()` is an `unsafe` function and requires an `unsafe` context. When used in a
context evaluated at compilation time, `NonZero*::new().unwrap()` will provide the same result with identical
runtime performances while not requiring `unsafe`.

### Example

```
use std::num::NonZeroUsize;
const PLAYERS: NonZeroUsize = unsafe { NonZeroUsize::new_unchecked(3) };
```

Use instead:

```
use std::num::NonZeroUsize;
const PLAYERS: NonZeroUsize = NonZeroUsize::new(3).unwrap();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.86.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+useless_nonzero_new_unchecked)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4827)

useless\_transmute
[¶](#useless_transmute) 📋 complexity warn
------------------------------------------------------------

### What it does

Checks for transmutes to the original type of the object
and transmutes that could be a cast.

### Why is this bad?

Readability. The code tricks people into thinking that
something complex is going on.

### Example

```
core::intrinsics::transmute(t); // where the result type is the same as `t`'s
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+useless_transmute)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/transmute/mod.rs#L429)

useless\_vec
[¶](#useless_vec) 📋 perf warn
------------------------------------------

### What it does

Checks for usage of `vec![..]` when using `[..]` would
be possible.

### Why is this bad?

This is less efficient.

### Example

```
fn foo(_x: &[u8]) {}

foo(&vec![1, 2]);
```

Use instead:

```
foo(&[1, 2]);
```

### Configuration

* `allow-useless-vec-in-tests`: Whether `useless_vec` should ignore test functions or `#[cfg(test)]`

  (default: `false`)
* `too-large-for-stack`: The maximum size of objects (in bytes) that will be linted. Larger objects are ok on the heap

  (default: `200`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+useless_vec)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/useless_vec.rs#L59)

vec\_box
[¶](#vec_box) 📋 complexity warn
----------------------------------------

### What it does

Checks for usage of `Vec<Box<T>>` where T: Sized anywhere in the code.
Check the [Box documentation](https://doc.rust-lang.org/std/boxed/index.html) for more information.

### Why is this bad?

`Vec` already keeps its contents in a separate area on
the heap. So if you `Box` its contents, you just add another level of indirection.

### Example

```
struct X {
    values: Vec<Box<i32>>,
}
```

Better:

```
struct X {
    values: Vec<i32>,
}
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)
* `vec-box-size-threshold`: The size of the boxed type in bytes, where boxing in a `Vec` is allowed

  (default: `4096`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.33.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+vec_box)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/types/mod.rs#L364)

vec\_init\_then\_push
[¶](#vec_init_then_push) 📋 perf warn
----------------------------------------------------------

### What it does

Checks for calls to `push` immediately after creating a new `Vec`.

If the `Vec` is created using `with_capacity` this will only lint if the capacity is a
constant and the number of pushes is greater than or equal to the initial capacity.

If the `Vec` is extended after the initial sequence of pushes and it was default initialized
then this will only lint after there were at least four pushes. This number may change in
the future.

### Why is this bad?

The `vec![]` macro is both more performant and easier to read than
multiple `push` calls.

### Example

```
let mut v = Vec::new();
v.push(0);
v.push(1);
v.push(2);
```

Use instead:

```
let v = vec![0, 1, 2];
```

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.51.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+vec_init_then_push)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/vec_init_then_push.rs#L14)

vec\_resize\_to\_zero
[¶](#vec_resize_to_zero) 📋 correctness deny
-----------------------------------------------------------------

### What it does

Finds occurrences of `Vec::resize(0, an_int)`

### Why is this bad?

This is probably an argument inversion mistake.

### Example

```
vec![1, 2, 3, 4, 5].resize(0, 5)
```

Use instead:

```
vec![1, 2, 3, 4, 5].clear()
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.46.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+vec_resize_to_zero)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4854)

verbose\_bit\_mask
[¶](#verbose_bit_mask) 📋 pedantic allow
----------------------------------------------------------

### What it does

Checks for bit masks that can be replaced by a call
to `trailing_zeros`

### Why is this bad?

`x.trailing_zeros() >= 4` is much clearer than `x & 15 == 0`

### Example

```
if x & 0b1111 == 0 { }
```

Use instead:

```
if x.trailing_zeros() >= 4 { }
```

### Configuration

* `verbose-bit-mask-threshold`: The maximum allowed size of a bit mask before suggesting to use ‘trailing\_zeros’

  (default: `1`)

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+verbose_bit_mask)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/operators/mod.rs#L967)

verbose\_file\_reads
[¶](#verbose_file_reads) 📋 restriction allow
-----------------------------------------------------------------

### What it does

Checks for usage of File::read\_to\_end and File::read\_to\_string.

### Why restrict this?

`fs::{read, read_to_string}` provide the same functionality when `buf` is empty with fewer imports and no intermediate values.
See also: [fs::read docs](https://doc.rust-lang.org/std/fs/fn.read.html), [fs::read\_to\_string docs](https://doc.rust-lang.org/std/fs/fn.read_to_string.html)

### Example

```
let mut f = File::open("foo.txt").unwrap();
let mut bytes = Vec::new();
f.read_to_end(&mut bytes).unwrap();
```

Can be written more concisely as

```
let mut bytes = fs::read("foo.txt").unwrap();
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.44.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+verbose_file_reads)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4876)

volatile\_composites
[¶](#volatile_composites) 📋 nursery allow
--------------------------------------------------------------

### What it does

This lint warns when volatile load/store operations
(`write_volatile`/`read_volatile`) are applied to composite types.

### Why is this bad?

Volatile operations are typically used with memory mapped IO devices,
where the precise number and ordering of load and store instructions is
important because they can have side effects. This is well defined for
primitive types like `u32`, but less well defined for structures and
other composite types. In practice it’s implementation defined, and the
behavior can be rustc-version dependent.

As a result, code should only apply `write_volatile`/`read_volatile` to
primitive types to be fully well-defined.

### Example

```
struct MyDevice {
    addr: usize,
    count: usize
}

fn start_device(device: *mut MyDevice, addr: usize, count: usize) {
    unsafe {
        device.write_volatile(MyDevice { addr, count });
    }
}
```

Instead, operate on each primtive field individually:

```
struct MyDevice {
    addr: usize,
    count: usize
}

fn start_device(device: *mut MyDevice, addr: usize, count: usize) {
    unsafe {
        (&raw mut (*device).addr).write_volatile(addr);
        (&raw mut (*device).count).write_volatile(count);
    }
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.92.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+volatile_composites)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/volatile_composites.rs#L10)

waker\_clone\_wake
[¶](#waker_clone_wake) 📋 perf warn
-----------------------------------------------------

### What it does

Checks for usage of `waker.clone().wake()`

### Why is this bad?

Cloning the waker is not necessary, `wake_by_ref()` enables the same operation
without extra cloning/dropping.

### Example

```
waker.clone().wake();
```

Should be written

```
waker.wake_by_ref();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.75.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+waker_clone_wake)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4903)

while\_float
[¶](#while_float) 📋 nursery allow
----------------------------------------------

### What it does

Checks for while loops comparing floating point values.

### Why is this bad?

If you increment floating point values, errors can compound,
so, use integers instead if possible.

### Known problems

The lint will catch all while loops comparing floating point
values without regarding the increment.

### Example

```
let mut x = 0.0;
while x < 42.0 {
    x += 1.0;
}
```

Use instead:

```
let mut x = 0;
while x < 42 {
    x += 1;
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.80.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+while_float)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L697)

while\_immutable\_condition
[¶](#while_immutable_condition) 📋 correctness deny
------------------------------------------------------------------------------

### What it does

Checks whether variables used within while loop condition
can be (and are) mutated in the body.

### Why is this bad?

If the condition is unchanged, entering the body of the loop
will lead to an infinite loop.

### Known problems

If the `while`-loop is in a closure, the check for mutation of the
condition variables in the body can cause false negatives. For example when only `Upvar` `a` is
in the condition and only `Upvar` `b` gets mutated in the body, the lint will not trigger.

### Example

```
let i = 0;
while i > 10 {
    println!("let me loop forever!");
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+while_immutable_condition)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L730)

while\_let\_loop
[¶](#while_let_loop) 📋 complexity warn
-------------------------------------------------------

### What it does

Detects `loop + match` combinations that are easier
written as a `while let` loop.

### Why is this bad?

The `while let` loop is usually shorter and more
readable.

### Example

```
let y = Some(1);
loop {
    let x = match y {
        Some(x) => x,
        None => break,
    };
    // ..
}
```

Use instead:

```
let y = Some(1);
while let Some(x) = y {
    // ..
};
```

Applicability: HasPlaceholders[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+while_let_loop)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L757)

while\_let\_on\_iterator
[¶](#while_let_on_iterator) 📋 style warn
-----------------------------------------------------------------

### What it does

Checks for `while let` expressions on iterators.

### Why is this bad?

Readability. A simple `for` loop is shorter and conveys
the intent better.

### Example

```
while let Some(val) = iter.next() {
    ..
}
```

Use instead:

```
for val in &mut iter {
    ..
}
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+while_let_on_iterator)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/loops/mod.rs#L790)

wildcard\_dependencies
[¶](#wildcard_dependencies) 📋 cargo allow
----------------------------------------------------------------

### What it does

Checks for wildcard dependencies in the `Cargo.toml`.

### Why is this bad?

[As the edition guide says](https://rust-lang-nursery.github.io/edition-guide/rust-2018/cargo-and-crates-io/crates-io-disallows-wildcard-dependencies.html),
it is highly unlikely that you work with any possible version of your dependency,
and wildcard dependencies would cause unnecessary breakage in the ecosystem.

### Example

```
[dependencies]
regex = "*"
```

Use instead:

```
[dependencies]
some_crate_1 = "~1.2.3"

some_crate_2 = "=1.2.3"
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.32.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+wildcard_dependencies)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/cargo/mod.rs#L184)

wildcard\_enum\_match\_arm
[¶](#wildcard_enum_match_arm) 📋 restriction allow
----------------------------------------------------------------------------

### What it does

Checks for wildcard enum matches using `_`.

### Why restrict this?

New enum variants added by library updates can be missed.

### Known problems

Suggested replacements may be incorrect if guards exhaustively cover some
variants, and also may not use correct path to enum if it’s not present in the current scope.

### Example

```
match x {
    Foo::A(_) => {},
    _ => {},
}
```

Use instead:

```
match x {
    Foo::A(_) => {},
    Foo::B(_) => {},
}
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.34.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+wildcard_enum_match_arm)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L942)

wildcard\_imports
[¶](#wildcard_imports) 📋 pedantic allow
---------------------------------------------------------

### What it does

Checks for wildcard imports `use _::*`.

### Why is this bad?

wildcard imports can pollute the namespace. This is especially bad if
you try to import something through a wildcard, that already has been imported by name from
a different source:

```
use crate1::foo; // Imports a function named foo
use crate2::*; // Has a function named foo

foo(); // Calls crate1::foo
```

This can lead to confusing error messages at best and to unexpected behavior at worst.

### Exceptions

Wildcard imports are allowed from modules that their name contains `prelude`. Many crates
(including the standard library) provide modules named “prelude” specifically designed
for wildcard import.

Wildcard imports reexported through `pub use` are also allowed.

`use super::*` is allowed in test modules. This is defined as any module with “test” in the name.

These exceptions can be disabled using the `warn-on-all-wildcard-imports` configuration flag.

### Known problems

If macros are imported through the wildcard, this macro is not included
by the suggestion and has to be added by hand.

Applying the suggestion when explicit imports of the things imported with a glob import
exist, may result in `unused_imports` warnings.

### Example

```
use crate1::*;

foo();
```

Use instead:

```
use crate1::foo;

foo();
```

### Configuration

* `allowed-wildcard-imports`: List of path segments allowed to have wildcard imports.

#### Example

```
allowed-wildcard-imports = [ "utils", "common" ]
```

#### Noteworthy

1. This configuration has no effects if used with `warn_on_all_wildcard_imports = true`.
2. Paths with any segment that containing the word ‘prelude’
   are already allowed by default.

(default: `[]`)

* `warn-on-all-wildcard-imports`: Whether to emit warnings on all wildcard imports, including those from `prelude`, from `super` in tests,
  or for `pub use` reexports.

  (default: `false`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.43.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+wildcard_imports)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/wildcard_imports.rs#L47)

wildcard\_in\_or\_patterns
[¶](#wildcard_in_or_patterns) 📋 complexity warn
--------------------------------------------------------------------------

### What it does

Checks for wildcard pattern used with others patterns in same match arm.

### Why is this bad?

Wildcard pattern already covers any other pattern as it will match anyway.
It makes the code less readable, especially to spot wildcard pattern use in match arm.

### Example

```
match s {
    "a" => {},
    "bar" | _ => {},
}
```

Use instead:

```
match s {
    "a" => {},
    _ => {},
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.42.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+wildcard_in_or_patterns)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/matches/mod.rs#L978)

with\_capacity\_zero
[¶](#with_capacity_zero) 📋 pedantic allow
--------------------------------------------------------------

### What it does

Checks for calls to `with_capacity(0)` on standard library collections and types.

### Why is this bad?

Calling `with_capacity(0)` does not allocate any initial capacity and behaves identically
to `new()`. Using `new()` is more idiomatic, concise, and is a `const fn` for these types.

### Example

```
let v: Vec<i32> = Vec::with_capacity(0);
let s = String::with_capacity(0);
```

Use instead:

```
let v: Vec<i32> = Vec::new();
let s = String::new();
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.98.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+with_capacity_zero)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/with_capacity_zero.rs#L10)

write\_literal
[¶](#write_literal) 📋 style warn
-----------------------------------------------

### What it does

This lint warns about the use of literals as `write!`/`writeln!` args.

### Why is this bad?

Using literals as `writeln!` args is inefficient
(c.f., https://github.com/matthiaskrgr/rust-str-bench) and unnecessary
(i.e., just put the literal in the format string)

### Example

```
writeln!(buf, "{}", "foo");
```

Use instead:

```
writeln!(buf, "foo");
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+write_literal)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/write/mod.rs#L151)

write\_with\_newline
[¶](#write_with_newline) 📋 style warn
----------------------------------------------------------

### What it does

This lint warns when you use `write!()` with a format
string that
ends in a newline.

### Why is this bad?

You should use `writeln!()` instead, which appends the
newline.

### Example

```
write!(buf, "Hello {}!\n", name);
```

Use instead:

```
writeln!(buf, "Hello {}!", name);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+write_with_newline)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/write/mod.rs#L179)

writeln\_empty\_string
[¶](#writeln_empty_string) 📋 style warn
--------------------------------------------------------------

### What it does

This lint warns when you use `writeln!(buf, "")` to
print a newline.

### Why is this bad?

You should use `writeln!(buf)`, which is simpler.

### Example

```
writeln!(buf, "");
```

Use instead:

```
writeln!(buf);
```

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+writeln_empty_string)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/write/mod.rs#L210)

wrong\_pub\_self\_convention
[¶](#wrong_pub_self_convention) 📋 deprecated none
------------------------------------------------------------------------------

### What it does

Nothing. This lint has been deprecated

### Deprecation reason

`clippy::wrong_self_convention` now covers this case via the `avoid-breaking-exported-api` config.

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Deprecated in: 1.54.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+wrong_pub_self_convention)

wrong\_self\_convention
[¶](#wrong_self_convention) 📋 style warn
----------------------------------------------------------------

### What it does

Checks for methods with certain name prefixes or suffixes, and which
do not adhere to standard conventions regarding how `self` is taken.
The actual rules are:

| Prefix | Postfix | `self` taken | `self` type |
| --- | --- | --- | --- |
| `as_` | none | `&self` or `&mut self` | any |
| `from_` | none | none | any |
| `into_` | none | `self` | any |
| `is_` | none | `&mut self` or `&self` or none | any |
| `to_` | `_mut` | `&mut self` | any |
| `to_` | not `_mut` | `self` | `Copy` |
| `to_` | not `_mut` | `&self` | not `Copy` |

Note: Clippy doesn’t trigger methods with `to_` prefix in:

* Traits definition.
  Clippy can not tell if a type that implements a trait is `Copy` or not.
* Traits implementation, when `&self` is taken.
  The method signature is controlled by the trait and often `&self` is required for all types that implement the trait
  (see e.g. the `std::string::ToString` trait).

Clippy allows `Pin<&Self>` and `Pin<&mut Self>` if `&self` and `&mut self` is required.

Please find more info here:
https://rust-lang.github.io/api-guidelines/naming.html#ad-hoc-conversions-follow-as\_-to\_-into\_-conventions-c-conv

### Why is this bad?

Consistency breeds readability. If you follow the
conventions, your users won’t be surprised that they, e.g., need to supply a
mutable reference to a `as_..` function.

### Example

```
impl X {
    fn as_str(self) -> &'static str {
        // ..
    }
}
```

Use instead:

```
impl X {
    fn as_str(&self) -> &'static str {
        // ..
    }
}
```

### Configuration

* `avoid-breaking-exported-api`: Suppress lints whenever the suggested change would cause breakage for other crates.

  (default: `true`)

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+wrong_self_convention)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4925)

wrong\_transmute
[¶](#wrong_transmute) 📋 correctness deny
---------------------------------------------------------

### What it does

Checks for transmutes that can’t ever be correct on any
architecture.

### Why is this bad?

It’s basically guaranteed to be undefined behavior.

### Known problems

When accessing C, users might want to store pointer
sized objects in `extradata` arguments to save an allocation.

### Example

```
let ptr: *const T = core::intrinsics::transmute('x')
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+wrong_transmute)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/transmute/mod.rs#L448)

zero\_divided\_by\_zero
[¶](#zero_divided_by_zero) 📋 complexity warn
--------------------------------------------------------------------

### What it does

Checks for `0.0 / 0.0`.

### Why is this bad?

It’s less readable than `f32::NAN` or `f64::NAN`.

### Example

```
let nan = 0.0f32 / 0.0;
```

Use instead:

```
let nan = f32::NAN;
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+zero_divided_by_zero)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/zero_div_zero.rs#L6)

zero\_prefixed\_literal
[¶](#zero_prefixed_literal) 📋 complexity warn
---------------------------------------------------------------------

### What it does

Warns if an integral constant literal starts with `0`.

### Why is this bad?

In some languages (including the infamous C language
and most of its
family), this marks an octal constant. In Rust however, this is a decimal
constant. This could
be confusing for both the writer and a reader of the constant.

### Example

In Rust:

```
fn main() {
    let a = 0123;
    println!("{}", a);
}
```

prints `123`, while in C:

```
#include <stdio.h>

int main() {
    int a = 0123;
    printf("%d\n", a);
}
```

prints `83` (as `83 == 0o123` while `123 == 0o173`).

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+zero_prefixed_literal)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/misc_early/mod.rs#L265)

zero\_ptr
[¶](#zero_ptr) 📋 style warn
-------------------------------------

### What it does

Catch casts from `0` to some pointer type

### Why is this bad?

This generally means `null` and is better expressed as
{`std`, `core`}`::ptr::`{`null`, `null_mut`}.

### Example

```
let a = 0 as *const u32;
```

Use instead:

```
let a = std::ptr::null::<u32>();
```

### Configuration

* `msrv`: The minimum rust version that the project supports. Defaults to the `rust-version` field in `Cargo.toml`

  (default: `current version`)

Applicability: MachineApplicable[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: pre 1.29.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+zero_ptr)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/casts/mod.rs#L825)

zero\_repeat\_side\_effects
[¶](#zero_repeat_side_effects) 📋 suspicious warn
----------------------------------------------------------------------------

### What it does

Checks for array or vec initializations which contain an expression with side effects,
but which have a repeat count of zero.

### Why is this bad?

Such an initialization, despite having a repeat length of 0, will still call the inner function.
This may not be obvious and as such there may be unintended side effects in code.

### Example

```
fn side_effect() -> i32 {
    println!("side effect");
    10
}
let a = [side_effect(); 0];
```

Use instead:

```
fn side_effect() -> i32 {
    println!("side effect");
    10
}
side_effect();
let a: [i32; 0] = [];
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.79.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+zero_repeat_side_effects)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/zero_repeat_side_effects.rs#L12)

zero\_sized\_map\_values
[¶](#zero_sized_map_values) 📋 pedantic allow
---------------------------------------------------------------------

### What it does

Checks for maps with zero-sized value types anywhere in the code.

### Why is this bad?

Since there is only a single value for a zero-sized type, a map
containing zero sized values is effectively a set. Using a set in that case improves
readability and communicates intent more clearly.

### Known problems

* A zero-sized type cannot be recovered later if it contains private fields.
* This lints the signature of public items

### Example

```
fn unique_words(text: &str) -> HashMap<&str, ()> {
    todo!();
}
```

Use instead:

```
fn unique_words(text: &str) -> HashSet<&str> {
    todo!();
}
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.50.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+zero_sized_map_values)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/zero_sized_map_values.rs#L10)

zombie\_processes
[¶](#zombie_processes) 📋 suspicious warn
----------------------------------------------------------

### What it does

Looks for code that spawns a process but never calls `wait()` on the child.

### Why is this bad?

As explained in the [standard library documentation](https://doc.rust-lang.org/stable/std/process/struct.Child.html#warning),
calling `wait()` is necessary on Unix platforms to properly release all OS resources associated with the process.
Not doing so will effectively leak process IDs and/or other limited global resources,
which can eventually lead to resource exhaustion, so it’s recommended to call `wait()` in long-running applications.
Such processes are called “zombie processes”.

To reduce the rate of false positives, if the spawned process is assigned to a binding, the lint actually works the other way around; it
conservatively checks that all uses of a variable definitely don’t call `wait()` and only then emits a warning.
For that reason, a seemingly unrelated use can get called out as calling `wait()` in help messages.

### Control flow

If a `wait()` call exists in an if/then block but not in the else block (or there is no else block),
then this still gets linted as not calling `wait()` in all code paths.
Likewise, when early-returning from the function, `wait()` calls that appear after the return expression
are also not accepted.
In other words, the `wait()` call must be unconditionally reachable after the spawn expression.

### Example

```
use std::process::Command;

let _child = Command::new("ls").spawn().expect("failed to execute child");
```

Use instead:

```
use std::process::Command;

let mut child = Command::new("ls").spawn().expect("failed to execute child");
child.wait().expect("failed to wait on child");
```

Applicability: MaybeIncorrect[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.83.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+zombie_processes)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/zombie_processes.rs#L16)

zst\_offset
[¶](#zst_offset) 📋 correctness deny
-----------------------------------------------

### What it does

Checks for `offset(_)`, `wrapping_`{`add`, `sub`}, etc. on raw pointers to
zero-sized types

### Why is this bad?

This is a no-op, and likely unintended

### Example

```
unsafe { (&() as *const ()).offset(1) };
```

Applicability: Unspecified[(?)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/enum.Applicability.html#variants)

Added in: 1.41.0

[Related Issues](https://github.com/rust-lang/rust-clippy/issues?q=is%3Aissue+zst_offset)[View Source](https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/methods/mod.rs#L4985)