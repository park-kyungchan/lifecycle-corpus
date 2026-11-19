[Skip to main content](#main-content)

[never](#)
----------

[![logo](../static.files/rust-logo-9a9549ea.svg)](../std/index.html)

[std](../std/index.html)1.100.0
-------------------------------

(0ef1bc386 2026-11-09)

[never](#)
----------

### [Sections](#)

* [Never-to-any coercion](#never-to-any-coercion "Never-to-any coercion")
* [Infallible errors & disabling enum variants](#infallible-errors--disabling-enum-variants "Infallible errors & disabling enum variants")
* [Implementing traits for `!`](#implementing-traits-for- "Implementing traits for `!`")
* [`!` as `impl Trait`](#-as-impl-trait "`!` as `impl Trait`")

### [Trait Implementations](#trait-implementations)

* [AsMut<T>](#impl-AsMut%3CT%3E-for-! "AsMut<T>")
* [AsRef<T>](#impl-AsRef%3CT%3E-for-! "AsRef<T>")
* [Clone](#impl-Clone-for-! "Clone")
* [Copy](#impl-Copy-for-! "Copy")
* [Debug](#impl-Debug-for-! "Debug")
* [Display](#impl-Display-for-! "Display")
* [Eq](#impl-Eq-for-! "Eq")
* [Error](#impl-Error-for-! "Error")
* [From<!>](#impl-From%3C!%3E-for-TryFromIntError "From<!>")
* [From<!>](#impl-From%3C!%3E-for-TryFromSliceError "From<!>")
* [Hash](#impl-Hash-for-! "Hash")
* [Not](#impl-Not-for-! "Not")
* [Ord](#impl-Ord-for-! "Ord")
* [PartialEq](#impl-PartialEq-for-! "PartialEq")
* [PartialOrd](#impl-PartialOrd-for-! "PartialOrd")
* [Termination](#impl-Termination-for-! "Termination")

### [Auto Trait Implementations](#synthetic-implementations)

* [Freeze](#impl-Freeze-for-! "Freeze")
* [RefUnwindSafe](#impl-RefUnwindSafe-for-! "RefUnwindSafe")
* [Send](#impl-Send-for-! "Send")
* [Sync](#impl-Sync-for-! "Sync")
* [Unpin](#impl-Unpin-for-! "Unpin")
* [UnsafeUnpin](#impl-UnsafeUnpin-for-! "UnsafeUnpin")
* [UnwindSafe](#impl-UnwindSafe-for-! "UnwindSafe")

### [Blanket Implementations](#blanket-implementations)

* [Any](#impl-Any-for-T "Any")
* [Borrow<T>](#impl-Borrow%3CT%3E-for-T "Borrow<T>")
* [BorrowMut<T>](#impl-BorrowMut%3CT%3E-for-T "BorrowMut<T>")
* [CloneToUninit](#impl-CloneToUninit-for-T "CloneToUninit")
* [From<T>](#impl-From%3CT%3E-for-T "From<T>")
* [Into<U>](#impl-Into%3CU%3E-for-T "Into<U>")
* [ToOwned](#impl-ToOwned-for-T "ToOwned")
* [ToString](#impl-ToString-for-T "ToString")
* [TryFrom<U>](#impl-TryFrom%3CU%3E-for-T "TryFrom<U>")
* [TryInto<U>](#impl-TryInto%3CU%3E-for-T "TryInto<U>")

[In crate std](index.html)
--------------------------

Primitive Type never Copy item path
===================================

1.100.0

Expand description

The `!` type, also called “never”.

`!` is the canonical uninhabited type. `!` represents the type of diverging computations –
computations which never resolve to any value.

Another way to look at it is that since `!` has no values (since it is uninhabited), it is a
marker for unreachable code.

For example, the exit function is defined as returning `!`, to signify that it doesn’t return
normally (as it exits the process instead). Thus, any code following a call to [`exit`](../std/process/fn.exit.html) is
unreachable. ([`panic!`](macro.panic.html "macro std::panic") works the same way.)

Similarly, [`return`](../std/keyword.return.html), [`break`](../std/keyword.break.html), [`continue`](../std/keyword.loop.html), [`become`](../std/keyword.become.html), and infinite [`loop`](../std/keyword.loop.html) expressions
all have type `!`, as the code following them is unreachable.

```
fn meow() -> u32 {
    let _: ! = return 123;
    // code following the `return` is unreachable...
    // since it returns from the function
}
```

The `let` binding above is pointless, but shows that `return` expressions have type `!`.

[§](#never-to-any-coercion)Never-to-any coercion
------------------------------------------------

The never type can be coerced to any type:

```
fn nyaa<T>(x: !) -> T {
    x // there is an implicit ! -> T coercion here
}
```

This is sound because a value of type `!` can never exist, and any coercion of such a value will
never actually execute.

This is useful when an `if` branch or `match` arm returns early (or panics, or falls into an
infinite loop, etc.).

```
fn mrrrow(option: Option<u32>) {
    let value = match option {
        // `x` has type `u32`
        Some(x) => x,
        // `return` has type `!`, which is then coerced to `u32`,
        // allowing the `match` to pass type checking.
        None => return,
    };
    // ...
}

fn miau(fallible: impl Fn() -> Result<i64, u32>) -> i64 {
    loop {
        let err = match fallible() {
             Ok(res) => break res,
             Err(err) => err,
        };
        // retry logic...
    }
}
```

[§](#infallible-errors--disabling-enum-variants)Infallible errors & disabling enum variants
-------------------------------------------------------------------------------------------

The never type can also be used to mark operations as infallible.

Consider the [`FromStr`](str/trait.FromStr.html "trait std::str::FromStr") trait:

```
trait FromStr: Sized {
    type Err;
    fn from_str(s: &str) -> Result<Self, Self::Err>;
}
```

When implementing this trait for [`String`](../std/string/struct.String.html), we need to pick a type for
[`Err`](str/trait.FromStr.html#associatedtype.Err "associated type std::str::FromStr::Err"). And since converting a string into a string will never result in an
error, we would like to guarantee to the caller that we never return [`Err(_)`](result/enum.Result.html#variant.Err "variant std::result::Result::Err").

One way to do this is to set the error type to `!`. Since the never type has no values, the
[`Err`](result/enum.Result.html#variant.Err "variant std::result::Result::Err") variant of a [`Result<T, !>`](result/enum.Result.html "enum std::result::Result") cannot be constructed either. Moreover, the compiler can
recognise this fact, and doesn’t require you to handle the [`Err`](result/enum.Result.html#variant.Err "variant std::result::Result::Err") case:

```
// we can exhaustively pattern match with just `Ok`
let Ok(s) = String::from_str("hello");
```

The same works for any enum, not just [`Result`](result/enum.Result.html "enum std::result::Result"), and also for any uninhabited type, not just
`!`:

```
// An enum with no variants is an example of an uninhabited type
enum Void {}

enum Onomatopoeias {
    // This variant can't be created and thus doesn't have to be matched
    Miu(!),
    // It doesn't matter if there are other fields,
    // as long as at least one of them is uninhabited
    Nya(u32, !),
    // Other uninhabited types have the same effect as the never type
    Mjau(Void),

    // Variants without uninhabited fields have to be handled as usual of course
    Miaow,
    // Even though `!` is uninhabited, `Option<!>` is inhabited by the `None` variant
    Myaaoo(Option<!>)
}

use Onomatopoeias::*;

_ = |x: Onomatopoeias| match x {
    Miaow => 0,
    Myaaoo(None) => 1,
};
```

[§](#implementing-traits-for-)Implementing traits for `!`
---------------------------------------------------------

At first glance there is no reason to implement any traits for `!`. Many trait methods take
`self` as an argument, so calling them on `!` is impossible.

However, when `!` is used as a generic argument, it must still satisfy any trait bounds imposed
on it. For example, `Result<T, E>` implements [`Clone`](clone/trait.Clone.html "trait std::clone::Clone") if both `T` and `E` also implement it.
In order for `Result<T, !>` to implement `Clone`, `!` must do so as well.

In general, if a trait only has methods taking a `self` parameter (or `&self`, or an argument
of type `Self`, etc.), consider implementing it for !. In such cases the implementation is
trivial, thanks to never-to-any coercion. As an example, take the [`Debug`](fmt/trait.Debug.html "trait std::fmt::Debug") trait:

```
impl Debug for ! {
    fn fmt(&self, _: &mut fmt::Formatter<'_>) -> fmt::Result {
        // we can dereference `self` (which has type `&!`) to get `!`,
        // which then coerces to `fmt::Result`
        *self
    }
}
```

On the other hand, one trait which would not be appropriate to implement for `!` is [`Default`](default/trait.Default.html "trait std::default::Default"):

```
trait Default {
    fn default() -> Self;
}
```

Since `!` has no values, it has no default value either. There is no meaningful implementation
for `default`, since it would have to return `!` – in other words it would need to diverge.
While one *could* write an implementation using `panic!` or an infinite loop, or something
alike, that would not be useful.

[§](#-as-impl-trait)`!` as `impl Trait`
---------------------------------------

When prototyping functions, one can use [`todo!`](macro.todo.html "macro std::todo") (which has type `!`) to make the incomplete
code type-check:

```
fn mrnjau() -> u32 {
    todo!() // `!` coerces to `u32`
}
```

However, even though `!` can coerce to any type, this does not always work with functions
returning `impl Trait`:

[ⓘ](# "This example deliberately fails to compile")

```
fn mjav() -> impl Iterator<Item = f32> {
    todo!()
}
```

```
error[E0277]: `!` is not an iterator
 --> src/lib.rs:1:14
  |
1 | fn mjav() -> impl Iterator<Item = f32> {
  |              ^^^^^^^^^^^^^^^^^^^^^^^^^ `!` is not an iterator
2 |     todo!()
  |     ------- return type was inferred to be `!` here
  |
  = help: the trait `Iterator` is not implemented for `!`
```

This is because `impl Trait` is not a concrete type, but rather a way to tell the compiler that
a function’s return type is hidden, and the only thing which can be assumed about the hidden
type is that it implements `Trait`.

In this case, the hidden return type is inferred to be `!`, which does not implement
`Iterator`. One fix for this is to explicitly cast `!` to a type which implements the trait:

```
fn mjav() -> impl Iterator<Item = f32> {
    todo!() as std::iter::Empty<_>
}
```

Trait Implementations[§](#trait-implementations)
------------------------------------------------

1.100.0 · [Source](../src/core/convert/mod.rs.html#882)[§](#impl-AsMut%3CT%3E-for-!)

### impl<T> [AsMut](convert/trait.AsMut.html "trait std::convert::AsMut")<T> for [!](primitive.never.html) where T: ?[Sized](marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../src/core/convert/mod.rs.html#883)[§](#method.as_mut)

#### fn [as\_mut](convert/trait.AsMut.html#tymethod.as_mut)(&mut self) -> [&mut T](primitive.reference.html)

Converts this type into a mutable reference of the (usually inferred) input type.

1.100.0 · [Source](../src/core/convert/mod.rs.html#871)[§](#impl-AsRef%3CT%3E-for-!)

### impl<T> [AsRef](convert/trait.AsRef.html "trait std::convert::AsRef")<T> for [!](primitive.never.html) where T: ?[Sized](marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../src/core/convert/mod.rs.html#872)[§](#method.as_ref)

#### fn [as\_ref](convert/trait.AsRef.html#tymethod.as_ref)(&self) -> [&T](primitive.reference.html)

Converts this type into a shared reference of the (usually inferred) input type.

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/142757 "Tracking issue for const_clone")) · [Source](../src/core/clone.rs.html#737)[§](#impl-Clone-for-!)

### impl [Clone](clone/trait.Clone.html "trait std::clone::Clone") for [!](primitive.never.html)

[Source](../src/core/clone.rs.html#739)[§](#method.clone)

#### fn [clone](clone/trait.Clone.html#tymethod.clone)(&self) -> [!](primitive.never.html)

Returns a duplicate of the value. [Read more](clone/trait.Clone.html#tymethod.clone)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/142757 "Tracking issue for const_clone")) · [Source](../src/core/clone.rs.html#245-247)[§](#method.clone_from)

#### fn [clone\_from](clone/trait.Clone.html#method.clone_from)(&mut self, source: &Self)

Performs copy-assignment from `source`. [Read more](clone/trait.Clone.html#method.clone_from)

1.100.0 · [Source](../src/core/marker.rs.html#484)[§](#impl-Copy-for-!)

### impl [Copy](marker/trait.Copy.html "trait std::marker::Copy") for [!](primitive.never.html)

1.100.0 · [Source](../src/core/fmt/mod.rs.html#2885)[§](#impl-Debug-for-!)

### impl [Debug](fmt/trait.Debug.html "trait std::fmt::Debug") for [!](primitive.never.html)

[Source](../src/core/fmt/mod.rs.html#2887)[§](#method.fmt)

#### fn [fmt](fmt/trait.Debug.html#tymethod.fmt)(&self, \_: &mut [Formatter](fmt/struct.Formatter.html "struct std::fmt::Formatter")<'\_>) -> [Result](result/enum.Result.html "enum std::result::Result")<[()](primitive.unit.html), [Error](fmt/struct.Error.html "struct std::fmt::Error")>

Formats the value using the given formatter. [Read more](fmt/trait.Debug.html#tymethod.fmt)

1.100.0 · [Source](../src/core/fmt/mod.rs.html#2893)[§](#impl-Display-for-!)

### impl [Display](fmt/trait.Display.html "trait std::fmt::Display") for [!](primitive.never.html)

[Source](../src/core/fmt/mod.rs.html#2895)[§](#method.fmt-1)

#### fn [fmt](fmt/trait.Display.html#tymethod.fmt)(&self, \_: &mut [Formatter](fmt/struct.Formatter.html "struct std::fmt::Formatter")<'\_>) -> [Result](result/enum.Result.html "enum std::result::Result")<[()](primitive.unit.html), [Error](fmt/struct.Error.html "struct std::fmt::Error")>

Formats the value using the given formatter. [Read more](fmt/trait.Display.html#tymethod.fmt)

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#2423)[§](#impl-Eq-for-!)

### impl [Eq](cmp/trait.Eq.html "trait std::cmp::Eq") for [!](primitive.never.html)

1.100.0 · [Source](../src/core/error.rs.html#272)[§](#impl-Error-for-!)

### impl [Error](error/trait.Error.html "trait std::error::Error") for [!](primitive.never.html)

1.30.0 · [Source](../src/core/error.rs.html#111)[§](#method.source)

#### fn [source](error/trait.Error.html#method.source)(&self) -> [Option](option/enum.Option.html "enum std::option::Option")<&(dyn [Error](error/trait.Error.html "trait std::error::Error") + 'static)>

Returns the lower-level source of this error, if any. [Read more](error/trait.Error.html#method.source)

1.0.0 · [Source](../src/core/error.rs.html#137)[§](#method.description)

#### fn [description](error/trait.Error.html#method.description)(&self) -> &[str](primitive.str.html)

👎Deprecated since 1.42.0:

use the Display impl or to\_string()

[Read more](error/trait.Error.html#method.description)

1.0.0 · [Source](../src/core/error.rs.html#147)[§](#method.cause)

#### fn [cause](error/trait.Error.html#method.cause)(&self) -> [Option](option/enum.Option.html "enum std::option::Option")<&dyn [Error](error/trait.Error.html "trait std::error::Error")>

👎Deprecated since 1.33.0:

replaced by Error::source, which can support downcasting

[Source](../src/core/error.rs.html#260)[§](#method.provide)

#### fn [provide](error/trait.Error.html#method.provide)<'a>(&'a self, request: &mut [Request](error/struct.Request.html "struct std::error::Request")<'a>)

🔬This is a nightly-only experimental API. (`error_generic_member_access` [#99301](https://github.com/rust-lang/rust/issues/99301))

Provides type-based access to context intended for error reports. [Read more](error/trait.Error.html#method.provide)

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143773 "Tracking issue for const_convert")) · [Source](../src/core/num/error.rs.html#39)[§](#impl-From%3C!%3E-for-TryFromIntError)

### impl [From](convert/trait.From.html "trait std::convert::From")<[!](primitive.never.html)> for [TryFromIntError](num/struct.TryFromIntError.html "struct std::num::TryFromIntError")

[Source](../src/core/num/error.rs.html#41)[§](#method.from)

#### fn [from](convert/trait.From.html#tymethod.from)(never: [!](primitive.never.html)) -> [TryFromIntError](num/struct.TryFromIntError.html "struct std::num::TryFromIntError")

Converts to this type from the input type.

1.36.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143773 "Tracking issue for const_convert")) · [Source](../src/core/array/mod.rs.html#197)[§](#impl-From%3C!%3E-for-TryFromSliceError)

### impl [From](convert/trait.From.html "trait std::convert::From")<[!](primitive.never.html)> for [TryFromSliceError](array/struct.TryFromSliceError.html "struct std::array::TryFromSliceError")

[Source](../src/core/array/mod.rs.html#198)[§](#method.from-1)

#### fn [from](convert/trait.From.html#tymethod.from)(x: [!](primitive.never.html)) -> [TryFromSliceError](array/struct.TryFromSliceError.html "struct std::array::TryFromSliceError")

Converts to this type from the input type.

1.29.0 · [Source](../src/core/hash/mod.rs.html#871)[§](#impl-Hash-for-!)

### impl [Hash](hash/trait.Hash.html "trait std::hash::Hash") for [!](primitive.never.html)

[Source](../src/core/hash/mod.rs.html#873)[§](#method.hash)

#### fn [hash](hash/trait.Hash.html#tymethod.hash)<H>(&self, \_: [&mut H](primitive.reference.html)) where H: [Hasher](hash/trait.Hasher.html "trait std::hash::Hasher"),

Feeds this value into the given [`Hasher`](hash/trait.Hasher.html "trait std::hash::Hasher"). [Read more](hash/trait.Hash.html#tymethod.hash)

1.3.0 · [Source](../src/core/hash/mod.rs.html#234-236)[§](#method.hash_slice)

#### fn [hash\_slice](hash/trait.Hash.html#method.hash_slice)<H>(data: &[Self], state: [&mut H](primitive.reference.html)) where H: [Hasher](hash/trait.Hasher.html "trait std::hash::Hasher"), Self: [Sized](marker/trait.Sized.html "trait std::marker::Sized"),

Feeds a slice of this type into the given [`Hasher`](hash/trait.Hasher.html "trait std::hash::Hasher"). [Read more](hash/trait.Hash.html#method.hash_slice)

1.60.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143802 "Tracking issue for const_ops")) · [Source](../src/core/ops/bit.rs.html#76)[§](#impl-Not-for-!)

### impl [Not](ops/trait.Not.html "trait std::ops::Not") for [!](primitive.never.html)

[Source](../src/core/ops/bit.rs.html#77)[§](#associatedtype.Output)

#### type [Output](ops/trait.Not.html#associatedtype.Output) = [!](primitive.never.html)

The resulting type after applying the `!` operator.

[Source](../src/core/ops/bit.rs.html#80)[§](#method.not)

#### fn [not](ops/trait.Not.html#tymethod.not)(self) -> [!](primitive.never.html)

Performs the unary `!` operation. [Read more](ops/trait.Not.html#tymethod.not)

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#2436)[§](#impl-Ord-for-!)

### impl [Ord](cmp/trait.Ord.html "trait std::cmp::Ord") for [!](primitive.never.html)

[Source](../src/core/cmp.rs.html#2438)[§](#method.cmp)

#### fn [cmp](cmp/trait.Ord.html#tymethod.cmp)(&self, \_: &[!](primitive.never.html)) -> [Ordering](cmp/enum.Ordering.html "enum std::cmp::Ordering")

This method returns an [`Ordering`](cmp/enum.Ordering.html "enum std::cmp::Ordering") between `self` and `other`. [Read more](cmp/trait.Ord.html#tymethod.cmp)

1.21.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#1097-1099)[§](#method.max)

#### fn [max](cmp/trait.Ord.html#method.max)(self, other: Self) -> Self where Self: [Sized](marker/trait.Sized.html "trait std::marker::Sized"),

Compares and returns the maximum of two values. [Read more](cmp/trait.Ord.html#method.max)

1.21.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#1136-1138)[§](#method.min)

#### fn [min](cmp/trait.Ord.html#method.min)(self, other: Self) -> Self where Self: [Sized](marker/trait.Sized.html "trait std::marker::Sized"),

Compares and returns the minimum of two values. [Read more](cmp/trait.Ord.html#method.min)

1.50.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#1162-1164)[§](#method.clamp)

#### fn [clamp](cmp/trait.Ord.html#method.clamp)(self, min: Self, max: Self) -> Self where Self: [Sized](marker/trait.Sized.html "trait std::marker::Sized"),

Restrict a value to a certain interval. [Read more](cmp/trait.Ord.html#method.clamp)

[Source](../src/core/cmp.rs.html#1197-1200)[§](#method.clamp_to)

#### fn [clamp\_to](cmp/trait.Ord.html#method.clamp_to)<R>(self, range: R) -> Self where Self: [Sized](marker/trait.Sized.html "trait std::marker::Sized"), R: [ClampBounds](cmp/trait.ClampBounds.html "trait std::cmp::ClampBounds")<Self>,

🔬This is a nightly-only experimental API. (`clamp_to` [#147781](https://github.com/rust-lang/rust/issues/147781))

Restrict a value to a certain range. [Read more](cmp/trait.Ord.html#method.clamp_to)

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#2414)[§](#impl-PartialEq-for-!)

### impl [PartialEq](cmp/trait.PartialEq.html "trait std::cmp::PartialEq") for [!](primitive.never.html)

[Source](../src/core/cmp.rs.html#2416)[§](#method.eq)

#### fn [eq](cmp/trait.PartialEq.html#tymethod.eq)(&self, \_: &[!](primitive.never.html)) -> [bool](primitive.bool.html)

Equality operator `==`. [Read more](cmp/trait.PartialEq.html#tymethod.eq)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#278)[§](#method.ne)

#### fn [ne](cmp/trait.PartialEq.html#method.ne)(&self, other: [&Rhs](primitive.reference.html)) -> [bool](primitive.bool.html)

Inequality operator `!=`. [Read more](cmp/trait.PartialEq.html#method.ne)

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#2427)[§](#impl-PartialOrd-for-!)

### impl [PartialOrd](cmp/trait.PartialOrd.html "trait std::cmp::PartialOrd") for [!](primitive.never.html)

[Source](../src/core/cmp.rs.html#2429)[§](#method.partial_cmp)

#### fn [partial\_cmp](cmp/trait.PartialOrd.html#tymethod.partial_cmp)(&self, \_: &[!](primitive.never.html)) -> [Option](option/enum.Option.html "enum std::option::Option")<[Ordering](cmp/enum.Ordering.html "enum std::cmp::Ordering")>

This method returns an ordering between `self` and `other` values if one exists. [Read more](cmp/trait.PartialOrd.html#tymethod.partial_cmp)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#1502)[§](#method.lt)

#### fn [lt](cmp/trait.PartialOrd.html#method.lt)(&self, other: [&Rhs](primitive.reference.html)) -> [bool](primitive.bool.html)

Tests less than (for `self` and `other`) and is used by the `<` operator. [Read more](cmp/trait.PartialOrd.html#method.lt)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#1520)[§](#method.le)

#### fn [le](cmp/trait.PartialOrd.html#method.le)(&self, other: [&Rhs](primitive.reference.html)) -> [bool](primitive.bool.html)

Tests less than or equal to (for `self` and `other`) and is used by the
`<=` operator. [Read more](cmp/trait.PartialOrd.html#method.le)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#1538)[§](#method.gt)

#### fn [gt](cmp/trait.PartialOrd.html#method.gt)(&self, other: [&Rhs](primitive.reference.html)) -> [bool](primitive.bool.html)

Tests greater than (for `self` and `other`) and is used by the `>`
operator. [Read more](cmp/trait.PartialOrd.html#method.gt)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#1556)[§](#method.ge)

#### fn [ge](cmp/trait.PartialOrd.html#method.ge)(&self, other: [&Rhs](primitive.reference.html)) -> [bool](primitive.bool.html)

Tests greater than or equal to (for `self` and `other`) and is used by
the `>=` operator. [Read more](cmp/trait.PartialOrd.html#method.ge)

1.61.0 · [Source](../src/std/process.rs.html#2697-2701)[§](#impl-Termination-for-!)

### impl [Termination](process/trait.Termination.html "trait std::process::Termination") for [!](primitive.never.html)

[Source](../src/std/process.rs.html#2698-2700)[§](#method.report)

#### fn [report](process/trait.Termination.html#tymethod.report)(self) -> [ExitCode](process/struct.ExitCode.html "struct std::process::ExitCode")

Is called to get the representation of the value as status code.
This status code is returned to the operating system.

Auto Trait Implementations[§](#synthetic-implementations)
---------------------------------------------------------

[§](#impl-Freeze-for-!)

### impl [Freeze](marker/trait.Freeze.html "trait std::marker::Freeze") for [!](primitive.never.html)

[§](#impl-RefUnwindSafe-for-!)

### impl [RefUnwindSafe](panic/trait.RefUnwindSafe.html "trait std::panic::RefUnwindSafe") for [!](primitive.never.html)

[§](#impl-Send-for-!)

### impl [Send](marker/trait.Send.html "trait std::marker::Send") for [!](primitive.never.html)

[§](#impl-Sync-for-!)

### impl [Sync](marker/trait.Sync.html "trait std::marker::Sync") for [!](primitive.never.html)

[§](#impl-Unpin-for-!)

### impl [Unpin](marker/trait.Unpin.html "trait std::marker::Unpin") for [!](primitive.never.html)

[§](#impl-UnsafeUnpin-for-!)

### impl [UnsafeUnpin](marker/trait.UnsafeUnpin.html "trait std::marker::UnsafeUnpin") for [!](primitive.never.html)

[§](#impl-UnwindSafe-for-!)

### impl [UnwindSafe](panic/trait.UnwindSafe.html "trait std::panic::UnwindSafe") for [!](primitive.never.html)

Blanket Implementations[§](#blanket-implementations)
----------------------------------------------------

[Source](../src/core/any.rs.html#141)[§](#impl-Any-for-T)

### impl<T> [Any](any/trait.Any.html "trait std::any::Any") for T where T: 'static + ?[Sized](marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../src/core/any.rs.html#142)[§](#method.type_id)

#### fn [type\_id](any/trait.Any.html#tymethod.type_id)(&self) -> [TypeId](any/struct.TypeId.html "struct std::any::TypeId")

Gets the `TypeId` of `self`. [Read more](any/trait.Any.html#tymethod.type_id)

[Source](../src/core/borrow.rs.html#212)[§](#impl-Borrow%3CT%3E-for-T)

### impl<T> [Borrow](borrow/trait.Borrow.html "trait std::borrow::Borrow")<T> for T where T: ?[Sized](marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../src/core/borrow.rs.html#214)[§](#method.borrow)

#### fn [borrow](borrow/trait.Borrow.html#tymethod.borrow)(&self) -> [&T](primitive.reference.html)

Immutably borrows from an owned value. [Read more](borrow/trait.Borrow.html#tymethod.borrow)

[Source](../src/core/borrow.rs.html#221)[§](#impl-BorrowMut%3CT%3E-for-T)

### impl<T> [BorrowMut](borrow/trait.BorrowMut.html "trait std::borrow::BorrowMut")<T> for T where T: ?[Sized](marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../src/core/borrow.rs.html#222)[§](#method.borrow_mut)

#### fn [borrow\_mut](borrow/trait.BorrowMut.html#tymethod.borrow_mut)(&mut self) -> [&mut T](primitive.reference.html)

Mutably borrows from an owned value. [Read more](borrow/trait.BorrowMut.html#tymethod.borrow_mut)

[Source](../src/core/clone.rs.html#648)[§](#impl-CloneToUninit-for-T)

### impl<T> [CloneToUninit](clone/trait.CloneToUninit.html "trait std::clone::CloneToUninit") for T where T: [Clone](clone/trait.Clone.html "trait std::clone::Clone"),

[Source](../src/core/clone.rs.html#650)[§](#method.clone_to_uninit)

#### unsafe fn [clone\_to\_uninit](clone/trait.CloneToUninit.html#tymethod.clone_to_uninit)(&self, dest: [\*mut](primitive.pointer.html) [u8](primitive.u8.html))

🔬This is a nightly-only experimental API. (`clone_to_uninit` [#126799](https://github.com/rust-lang/rust/issues/126799))

Performs copy-assignment from `self` to `dest`. [Read more](clone/trait.CloneToUninit.html#tymethod.clone_to_uninit)

[Source](../src/core/convert/mod.rs.html#787)[§](#impl-From%3CT%3E-for-T)

### impl<T> [From](convert/trait.From.html "trait std::convert::From")<T> for T

[Source](../src/core/convert/mod.rs.html#790)[§](#method.from-2)

#### fn [from](convert/trait.From.html#tymethod.from)(t: T) -> T

Returns the argument unchanged.

[Source](../src/core/convert/mod.rs.html#769-771)[§](#impl-Into%3CU%3E-for-T)

### impl<T, U> [Into](convert/trait.Into.html "trait std::convert::Into")<U> for T where U: [From](convert/trait.From.html "trait std::convert::From")<T>,

[Source](../src/core/convert/mod.rs.html#779)[§](#method.into)

#### fn [into](convert/trait.Into.html#tymethod.into)(self) -> U

Calls `U::from(self)`.

That is, this conversion is whatever the implementation of
`From<T> for U` chooses to do.

[Source](../src/alloc/borrow.rs.html#72-74)[§](#impl-ToOwned-for-T)

### impl<T> [ToOwned](borrow/trait.ToOwned.html "trait std::borrow::ToOwned") for T where T: [Clone](clone/trait.Clone.html "trait std::clone::Clone"),

[Source](../src/alloc/borrow.rs.html#76)[§](#associatedtype.Owned)

#### type [Owned](borrow/trait.ToOwned.html#associatedtype.Owned) = T

The resulting type after obtaining ownership.

[Source](../src/alloc/borrow.rs.html#77)[§](#method.to_owned)

#### fn [to\_owned](borrow/trait.ToOwned.html#tymethod.to_owned)(&self) -> T

Creates owned data from borrowed data, usually by cloning. [Read more](borrow/trait.ToOwned.html#tymethod.to_owned)

[Source](../src/alloc/borrow.rs.html#81)[§](#method.clone_into)

#### fn [clone\_into](borrow/trait.ToOwned.html#method.clone_into)(&self, target: [&mut T](primitive.reference.html))

Uses borrowed data to replace owned data, usually by cloning. [Read more](borrow/trait.ToOwned.html#method.clone_into)

[Source](../src/alloc/string.rs.html#2967)[§](#impl-ToString-for-T)

### impl<T> [ToString](string/trait.ToString.html "trait std::string::ToString") for T where T: [Display](fmt/trait.Display.html "trait std::fmt::Display") + ?[Sized](marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../src/alloc/string.rs.html#2969)[§](#method.to_string)

#### fn [to\_string](string/trait.ToString.html#tymethod.to_string)(&self) -> [String](string/struct.String.html "struct std::string::String")

Converts the given value to a `String`. [Read more](string/trait.ToString.html#tymethod.to_string)

[Source](../src/core/convert/mod.rs.html#814-816)[§](#impl-TryFrom%3CU%3E-for-T)

### impl<T, U> [TryFrom](convert/trait.TryFrom.html "trait std::convert::TryFrom")<U> for T where U: [Into](convert/trait.Into.html "trait std::convert::Into")<T>,

[Source](../src/core/convert/mod.rs.html#818)[§](#associatedtype.Error)

#### type [Error](convert/trait.TryFrom.html#associatedtype.Error) = [!](primitive.never.html)

The type returned in the event of a conversion error.

[Source](../src/core/convert/mod.rs.html#821)[§](#method.try_from)

#### fn [try\_from](convert/trait.TryFrom.html#tymethod.try_from)(value: U) -> [Result](result/enum.Result.html "enum std::result::Result")<T, [!](primitive.never.html)>

Performs the conversion.

[Source](../src/core/convert/mod.rs.html#798-800)[§](#impl-TryInto%3CU%3E-for-T)

### impl<T, U> [TryInto](convert/trait.TryInto.html "trait std::convert::TryInto")<U> for T where U: [TryFrom](convert/trait.TryFrom.html "trait std::convert::TryFrom")<T>,

[Source](../src/core/convert/mod.rs.html#802)[§](#associatedtype.Error-1)

#### type [Error](convert/trait.TryInto.html#associatedtype.Error) = <U as [TryFrom](convert/trait.TryFrom.html "trait std::convert::TryFrom")<T>>::[Error](convert/trait.TryFrom.html#associatedtype.Error "type std::convert::TryFrom::Error")

The type returned in the event of a conversion error.

[Source](../src/core/convert/mod.rs.html#805)[§](#method.try_into)

#### fn [try\_into](convert/trait.TryInto.html#tymethod.try_into)(self) -> [Result](result/enum.Result.html "enum std::result::Result")<U, <U as [TryFrom](convert/trait.TryFrom.html "trait std::convert::TryFrom")<T>>::[Error](convert/trait.TryFrom.html#associatedtype.Error "type std::convert::TryFrom::Error")>

Performs the conversion.