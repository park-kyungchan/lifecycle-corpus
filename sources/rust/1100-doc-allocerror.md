[Skip to main content](#main-content)

[AllocError](#)
---------------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../core/index.html)

[core](../../core/index.html)1.100.0
------------------------------------

(0ef1bc386 2026-11-09)

[AllocError](#)
---------------

### [Trait Implementations](#trait-implementations)

* [Clone](#impl-Clone-for-AllocError "Clone")
* [Copy](#impl-Copy-for-AllocError "Copy")
* [Debug](#impl-Debug-for-AllocError "Debug")
* [Display](#impl-Display-for-AllocError "Display")
* [Eq](#impl-Eq-for-AllocError "Eq")
* [Error](#impl-Error-for-AllocError "Error")
* [PartialEq](#impl-PartialEq-for-AllocError "PartialEq")
* [StructuralPartialEq](#impl-StructuralPartialEq-for-AllocError "StructuralPartialEq")

### [Auto Trait Implementations](#synthetic-implementations)

* [Freeze](#impl-Freeze-for-AllocError "Freeze")
* [RefUnwindSafe](#impl-RefUnwindSafe-for-AllocError "RefUnwindSafe")
* [Send](#impl-Send-for-AllocError "Send")
* [Sync](#impl-Sync-for-AllocError "Sync")
* [Unpin](#impl-Unpin-for-AllocError "Unpin")
* [UnsafeUnpin](#impl-UnsafeUnpin-for-AllocError "UnsafeUnpin")
* [UnwindSafe](#impl-UnwindSafe-for-AllocError "UnwindSafe")

### [Blanket Implementations](#blanket-implementations)

* [Any](#impl-Any-for-T "Any")
* [Borrow<T>](#impl-Borrow%3CT%3E-for-T "Borrow<T>")
* [BorrowMut<T>](#impl-BorrowMut%3CT%3E-for-T "BorrowMut<T>")
* [CloneToUninit](#impl-CloneToUninit-for-T "CloneToUninit")
* [From<T>](#impl-From%3CT%3E-for-T "From<T>")
* [Into<U>](#impl-Into%3CU%3E-for-T "Into<U>")
* [TryFrom<U>](#impl-TryFrom%3CU%3E-for-T "TryFrom<U>")
* [TryInto<U>](#impl-TryInto%3CU%3E-for-T "TryInto<U>")

[In core::alloc](index.html)
----------------------------

[core](../index.html)::[alloc](index.html)

Struct AllocError Copy item path
================================

1.100.0 · [Source](../../src/core/alloc/mod.rs.html#32)

```
pub struct AllocError;
```

Expand description

The `AllocError` error indicates an allocation failure
that may be due to resource exhaustion or to
something wrong when combining the given input arguments with this
allocator.

Trait Implementations[§](#trait-implementations)
------------------------------------------------

1.100.0 · [Source](../../src/core/alloc/mod.rs.html#31)[§](#impl-Clone-for-AllocError)

### impl [Clone](../clone/trait.Clone.html "trait core::clone::Clone") for [AllocError](struct.AllocError.html "struct core::alloc::AllocError")

[Source](../../src/core/alloc/mod.rs.html#31)[§](#method.clone)

#### fn [clone](../clone/trait.Clone.html#tymethod.clone)(&self) -> Self

Returns a duplicate of the value. [Read more](../clone/trait.Clone.html#tymethod.clone)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/142757 "Tracking issue for const_clone")) · [Source](../../src/core/clone.rs.html#245-250)[§](#method.clone_from)

#### fn [clone\_from](../clone/trait.Clone.html#method.clone_from)(&mut self, source: &Self) where Self:,

Performs copy-assignment from `source`. [Read more](../clone/trait.Clone.html#method.clone_from)

1.100.0 · [Source](../../src/core/alloc/mod.rs.html#31)[§](#impl-Copy-for-AllocError)

### impl [Copy](../marker/trait.Copy.html "trait core::marker::Copy") for [AllocError](struct.AllocError.html "struct core::alloc::AllocError")

1.100.0 · [Source](../../src/core/alloc/mod.rs.html#31)[§](#impl-Debug-for-AllocError)

### impl [Debug](../fmt/trait.Debug.html "trait core::fmt::Debug") for [AllocError](struct.AllocError.html "struct core::alloc::AllocError")

[Source](../../src/core/alloc/mod.rs.html#31)[§](#method.fmt)

#### fn [fmt](../fmt/trait.Debug.html#tymethod.fmt)(&self, f: &mut [Formatter](../fmt/struct.Formatter.html "struct core::fmt::Formatter")<'\_>) -> [Result](../fmt/type.Result.html "type core::fmt::Result")

Formats the value using the given formatter. [Read more](../fmt/trait.Debug.html#tymethod.fmt)

1.100.0 · [Source](../../src/core/alloc/mod.rs.html#39-43)[§](#impl-Display-for-AllocError)

### impl [Display](../fmt/trait.Display.html "trait core::fmt::Display") for [AllocError](struct.AllocError.html "struct core::alloc::AllocError")

[Source](../../src/core/alloc/mod.rs.html#40-42)[§](#method.fmt-1)

#### fn [fmt](../fmt/trait.Display.html#tymethod.fmt)(&self, f: &mut [Formatter](../fmt/struct.Formatter.html "struct core::fmt::Formatter")<'\_>) -> [Result](../fmt/type.Result.html "type core::fmt::Result")

Formats the value using the given formatter. [Read more](../fmt/trait.Display.html#tymethod.fmt)

1.100.0 · [Source](../../src/core/alloc/mod.rs.html#31)[§](#impl-Eq-for-AllocError)

### impl [Eq](../cmp/trait.Eq.html "trait core::cmp::Eq") for [AllocError](struct.AllocError.html "struct core::alloc::AllocError")

1.100.0 · [Source](../../src/core/alloc/mod.rs.html#35)[§](#impl-Error-for-AllocError)

### impl [Error](../error/trait.Error.html "trait core::error::Error") for [AllocError](struct.AllocError.html "struct core::alloc::AllocError")

1.30.0 · [Source](../../src/core/error.rs.html#111-113)[§](#method.source)

#### fn [source](../error/trait.Error.html#method.source)(&self) -> [Option](../option/enum.Option.html "enum core::option::Option")<&(dyn [Error](../error/trait.Error.html "trait core::error::Error") + 'static)>

Returns the lower-level source of this error, if any. [Read more](../error/trait.Error.html#method.source)

1.0.0 · [Source](../../src/core/error.rs.html#137-139)[§](#method.description)

#### fn [description](../error/trait.Error.html#method.description)(&self) -> &[str](../primitive.str.html)

👎Deprecated since 1.42.0:

use the Display impl or to\_string()

[Read more](../error/trait.Error.html#method.description)

1.0.0 · [Source](../../src/core/error.rs.html#147-149)[§](#method.cause)

#### fn [cause](../error/trait.Error.html#method.cause)(&self) -> [Option](../option/enum.Option.html "enum core::option::Option")<&dyn [Error](../error/trait.Error.html "trait core::error::Error")>

👎Deprecated since 1.33.0:

replaced by Error::source, which can support downcasting

[Source](../../src/core/error.rs.html#260)[§](#method.provide)

#### fn [provide](../error/trait.Error.html#method.provide)<'a>(&'a self, request: &mut [Request](../error/struct.Request.html "struct core::error::Request")<'a>)

🔬This is a nightly-only experimental API. (`error_generic_member_access` [#99301](https://github.com/rust-lang/rust/issues/99301))

Provides type-based access to context intended for error reports. [Read more](../error/trait.Error.html#method.provide)

1.100.0 · [Source](../../src/core/alloc/mod.rs.html#31)[§](#impl-PartialEq-for-AllocError)

### impl [PartialEq](../cmp/trait.PartialEq.html "trait core::cmp::PartialEq") for [AllocError](struct.AllocError.html "struct core::alloc::AllocError")

[Source](../../src/core/alloc/mod.rs.html#31)[§](#method.eq)

#### fn [eq](../cmp/trait.PartialEq.html#tymethod.eq)(&self, other: &Self) -> [bool](../primitive.bool.html)

Equality operator `==`. [Read more](../cmp/trait.PartialEq.html#tymethod.eq)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../../src/core/cmp.rs.html#278-280)[§](#method.ne)

#### fn [ne](../cmp/trait.PartialEq.html#method.ne)(&self, other: [&Rhs](../primitive.reference.html)) -> [bool](../primitive.bool.html)

Inequality operator `!=`. [Read more](../cmp/trait.PartialEq.html#method.ne)

1.100.0 · [Source](../../src/core/alloc/mod.rs.html#31)[§](#impl-StructuralPartialEq-for-AllocError)

### impl [StructuralPartialEq](../marker/trait.StructuralPartialEq.html "trait core::marker::StructuralPartialEq") for [AllocError](struct.AllocError.html "struct core::alloc::AllocError")

Auto Trait Implementations[§](#synthetic-implementations)
---------------------------------------------------------

[§](#impl-Freeze-for-AllocError)

### impl [Freeze](../marker/trait.Freeze.html "trait core::marker::Freeze") for [AllocError](struct.AllocError.html "struct core::alloc::AllocError")

[§](#impl-RefUnwindSafe-for-AllocError)

### impl [RefUnwindSafe](../panic/trait.RefUnwindSafe.html "trait core::panic::RefUnwindSafe") for [AllocError](struct.AllocError.html "struct core::alloc::AllocError")

[§](#impl-Send-for-AllocError)

### impl [Send](../marker/trait.Send.html "trait core::marker::Send") for [AllocError](struct.AllocError.html "struct core::alloc::AllocError")

[§](#impl-Sync-for-AllocError)

### impl [Sync](../marker/trait.Sync.html "trait core::marker::Sync") for [AllocError](struct.AllocError.html "struct core::alloc::AllocError")

[§](#impl-Unpin-for-AllocError)

### impl [Unpin](../marker/trait.Unpin.html "trait core::marker::Unpin") for [AllocError](struct.AllocError.html "struct core::alloc::AllocError")

[§](#impl-UnsafeUnpin-for-AllocError)

### impl [UnsafeUnpin](../marker/trait.UnsafeUnpin.html "trait core::marker::UnsafeUnpin") for [AllocError](struct.AllocError.html "struct core::alloc::AllocError")

[§](#impl-UnwindSafe-for-AllocError)

### impl [UnwindSafe](../panic/trait.UnwindSafe.html "trait core::panic::UnwindSafe") for [AllocError](struct.AllocError.html "struct core::alloc::AllocError")

Blanket Implementations[§](#blanket-implementations)
----------------------------------------------------

[Source](../../src/core/any.rs.html#141-145)[§](#impl-Any-for-T)

### impl<T> [Any](../any/trait.Any.html "trait core::any::Any") for T where T: 'static + ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized"),

[Source](../../src/core/any.rs.html#142-144)[§](#method.type_id)

#### fn [type\_id](../any/trait.Any.html#tymethod.type_id)(&self) -> [TypeId](../any/struct.TypeId.html "struct core::any::TypeId")

Gets the `TypeId` of `self`. [Read more](../any/trait.Any.html#tymethod.type_id)

[Source](../../src/core/borrow.rs.html#212-217)[§](#impl-Borrow%3CT%3E-for-T)

### impl<T> [Borrow](../borrow/trait.Borrow.html "trait core::borrow::Borrow")<T> for T where T: ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized"),

[Source](../../src/core/borrow.rs.html#214-216)[§](#method.borrow)

#### fn [borrow](../borrow/trait.Borrow.html#tymethod.borrow)(&self) -> [&T](../primitive.reference.html)

Immutably borrows from an owned value. [Read more](../borrow/trait.Borrow.html#tymethod.borrow)

[Source](../../src/core/borrow.rs.html#221-225)[§](#impl-BorrowMut%3CT%3E-for-T)

### impl<T> [BorrowMut](../borrow/trait.BorrowMut.html "trait core::borrow::BorrowMut")<T> for T where T: ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized"),

[Source](../../src/core/borrow.rs.html#222-224)[§](#method.borrow_mut)

#### fn [borrow\_mut](../borrow/trait.BorrowMut.html#tymethod.borrow_mut)(&mut self) -> [&mut T](../primitive.reference.html)

Mutably borrows from an owned value. [Read more](../borrow/trait.BorrowMut.html#tymethod.borrow_mut)

[Source](../../src/core/clone.rs.html#648-654)[§](#impl-CloneToUninit-for-T)

### impl<T> [CloneToUninit](../clone/trait.CloneToUninit.html "trait core::clone::CloneToUninit") for T where T: [Clone](../clone/trait.Clone.html "trait core::clone::Clone"),

[Source](../../src/core/clone.rs.html#650-653)[§](#method.clone_to_uninit)

#### unsafe fn [clone\_to\_uninit](../clone/trait.CloneToUninit.html#tymethod.clone_to_uninit)(&self, dest: [\*mut](../primitive.pointer.html) [u8](../primitive.u8.html))

🔬This is a nightly-only experimental API. (`clone_to_uninit` [#126799](https://github.com/rust-lang/rust/issues/126799))

Performs copy-assignment from `self` to `dest`. [Read more](../clone/trait.CloneToUninit.html#tymethod.clone_to_uninit)

[Source](../../src/core/convert/mod.rs.html#787-793)[§](#impl-From%3CT%3E-for-T)

### impl<T> [From](../convert/trait.From.html "trait core::convert::From")<T> for T

[Source](../../src/core/convert/mod.rs.html#790-792)[§](#method.from)

#### fn [from](../convert/trait.From.html#tymethod.from)(t: T) -> T

Returns the argument unchanged.

[Source](../../src/core/convert/mod.rs.html#769-782)[§](#impl-Into%3CU%3E-for-T)

### impl<T, U> [Into](../convert/trait.Into.html "trait core::convert::Into")<U> for T where U: [From](../convert/trait.From.html "trait core::convert::From")<T>,

[Source](../../src/core/convert/mod.rs.html#779-781)[§](#method.into)

#### fn [into](../convert/trait.Into.html#tymethod.into)(self) -> U

Calls `U::from(self)`.

That is, this conversion is whatever the implementation of
`From<T> for U` chooses to do.

[Source](../../src/core/convert/mod.rs.html#814-824)[§](#impl-TryFrom%3CU%3E-for-T)

### impl<T, U> [TryFrom](../convert/trait.TryFrom.html "trait core::convert::TryFrom")<U> for T where U: [Into](../convert/trait.Into.html "trait core::convert::Into")<T>,

[Source](../../src/core/convert/mod.rs.html#818)[§](#associatedtype.Error)

#### type [Error](../convert/trait.TryFrom.html#associatedtype.Error) = [!](../primitive.never.html)

The type returned in the event of a conversion error.

[Source](../../src/core/convert/mod.rs.html#821-823)[§](#method.try_from)

#### fn [try\_from](../convert/trait.TryFrom.html#tymethod.try_from)(value: U) -> [Result](../result/enum.Result.html "enum core::result::Result")<T, [!](../primitive.never.html)>

Performs the conversion.

[Source](../../src/core/convert/mod.rs.html#798-808)[§](#impl-TryInto%3CU%3E-for-T)

### impl<T, U> [TryInto](../convert/trait.TryInto.html "trait core::convert::TryInto")<U> for T where U: [TryFrom](../convert/trait.TryFrom.html "trait core::convert::TryFrom")<T>,

[Source](../../src/core/convert/mod.rs.html#802)[§](#associatedtype.Error-1)

#### type [Error](../convert/trait.TryInto.html#associatedtype.Error) = <U as [TryFrom](../convert/trait.TryFrom.html "trait core::convert::TryFrom")<T>>::[Error](../convert/trait.TryFrom.html#associatedtype.Error "type core::convert::TryFrom::Error")

The type returned in the event of a conversion error.

[Source](../../src/core/convert/mod.rs.html#805-807)[§](#method.try_into)

#### fn [try\_into](../convert/trait.TryInto.html#tymethod.try_into)(self) -> [Result](../result/enum.Result.html "enum core::result::Result")<U, <U as [TryFrom](../convert/trait.TryFrom.html "trait core::convert::TryFrom")<T>>::[Error](../convert/trait.TryFrom.html#associatedtype.Error "type core::convert::TryFrom::Error")>

Performs the conversion.