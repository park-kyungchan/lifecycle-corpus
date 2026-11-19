[Skip to main content](#main-content)

[DropGuard](#)
--------------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../core/index.html)

[core](../../core/index.html)1.100.0
------------------------------------

(0ef1bc386 2026-11-09)

[DropGuard](#)
--------------

### [Sections](#)

* [Examples](#examples "Examples")

### [Associated Functions](#implementations)

* [new](#method.new "new")
* [dismiss](#method.dismiss "dismiss")

### [Trait Implementations](#trait-implementations)

* [Debug](#impl-Debug-for-DropGuard%3CT,+F%3E "Debug")
* [Deref](#impl-Deref-for-DropGuard%3CT,+F%3E "Deref")
* [DerefMut](#impl-DerefMut-for-DropGuard%3CT,+F%3E "DerefMut")
* [Drop](#impl-Drop-for-DropGuard%3CT,+F%3E "Drop")

### [Auto Trait Implementations](#synthetic-implementations)

* [Freeze](#impl-Freeze-for-DropGuard%3CT,+F%3E "Freeze")
* [RefUnwindSafe](#impl-RefUnwindSafe-for-DropGuard%3CT,+F%3E "RefUnwindSafe")
* [Send](#impl-Send-for-DropGuard%3CT,+F%3E "Send")
* [Sync](#impl-Sync-for-DropGuard%3CT,+F%3E "Sync")
* [Unpin](#impl-Unpin-for-DropGuard%3CT,+F%3E "Unpin")
* [UnsafeUnpin](#impl-UnsafeUnpin-for-DropGuard%3CT,+F%3E "UnsafeUnpin")
* [UnwindSafe](#impl-UnwindSafe-for-DropGuard%3CT,+F%3E "UnwindSafe")

### [Blanket Implementations](#blanket-implementations)

* [Any](#impl-Any-for-T "Any")
* [Borrow<T>](#impl-Borrow%3CT%3E-for-T "Borrow<T>")
* [BorrowMut<T>](#impl-BorrowMut%3CT%3E-for-T "BorrowMut<T>")
* [From<T>](#impl-From%3CT%3E-for-T "From<T>")
* [Into<U>](#impl-Into%3CU%3E-for-T "Into<U>")
* [Receiver](#impl-Receiver-for-P "Receiver")
* [TryFrom<U>](#impl-TryFrom%3CU%3E-for-T "TryFrom<U>")
* [TryInto<U>](#impl-TryInto%3CU%3E-for-T "TryInto<U>")

[In core::mem](index.html)
--------------------------

[core](../index.html)::[mem](index.html)

Struct DropGuard Copy item path
===============================

1.100.0 · [Source](../../src/core/mem/drop_guard.rs.html#33-39)

```
pub struct DropGuard<T, F>

where
    F: FnOnce(T),

{ /* private fields */ }
```

Expand description

Wrap a value and run a closure when dropped.

This is useful for quickly creating destructors inline.

[§](#examples)Examples
----------------------

```
use std::mem::DropGuard;

{
    // Create a new guard around a string that will
    // print its value when dropped.
    let s = String::from("Chashu likes tuna");
    let mut s = DropGuard::new(s, |s| println!("{s}"));

    // Modify the string contained in the guard.
    s.push_str("!!!");

    // The guard will be dropped here, printing:
    // "Chashu likes tuna!!!"
}
```

Implementations[§](#implementations)
------------------------------------

[Source](../../src/core/mem/drop_guard.rs.html#41-106)[§](#impl-DropGuard%3CT,+F%3E)

### impl<T, F> [DropGuard](struct.DropGuard.html "struct core::mem::DropGuard")<T, F> where F: [FnOnce](../ops/trait.FnOnce.html "trait core::ops::FnOnce")(T),

1.100.0 (const: unstable) · [Source](../../src/core/mem/drop_guard.rs.html#60-62)

#### pub fn [new](#method.new)(inner: T, f: F) -> Self

Create a new instance of `DropGuard`.

##### [§](#example)Example

```
use std::mem::DropGuard;

let value = String::from("Chashu likes tuna");
let guard = DropGuard::new(value, |s| println!("{s}"));
```

1.100.0 (const: unstable) · [Source](../../src/core/mem/drop_guard.rs.html#85-105)

#### pub fn [dismiss](#method.dismiss)(guard: Self) -> T where F:,

Consumes the `DropGuard`, returning the wrapped value.

This will not execute the closure. It is typically preferred to call
this function instead of `mem::forget` because it will return the stored
value and drop variables captured by the closure instead of leaking their
owned resources.

##### [§](#example-1)Example

```
use std::mem::DropGuard;

let value = String::from("Nori likes chicken");
let guard = DropGuard::new(value, |s| println!("{s}"));
assert_eq!(DropGuard::dismiss(guard), "Nori likes chicken");
```

Trait Implementations[§](#trait-implementations)
------------------------------------------------

1.100.0 · [Source](../../src/core/mem/drop_guard.rs.html#150-158)[§](#impl-Debug-for-DropGuard%3CT,+F%3E)

### impl<T, F> [Debug](../fmt/trait.Debug.html "trait core::fmt::Debug") for [DropGuard](struct.DropGuard.html "struct core::mem::DropGuard")<T, F> where T: [Debug](../fmt/trait.Debug.html "trait core::fmt::Debug"), F: [FnOnce](../ops/trait.FnOnce.html "trait core::ops::FnOnce")(T),

[Source](../../src/core/mem/drop_guard.rs.html#155-157)[§](#method.fmt)

#### fn [fmt](../fmt/trait.Debug.html#tymethod.fmt)(&self, f: &mut [Formatter](../fmt/struct.Formatter.html "struct core::fmt::Formatter")<'\_>) -> [Result](../fmt/type.Result.html "type core::fmt::Result")

Formats the value using the given formatter. [Read more](../fmt/trait.Debug.html#tymethod.fmt)

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143773 "Tracking issue for const_convert")) · [Source](../../src/core/mem/drop_guard.rs.html#110-119)[§](#impl-Deref-for-DropGuard%3CT,+F%3E)

### impl<T, F> [Deref](../ops/trait.Deref.html "trait core::ops::Deref") for [DropGuard](struct.DropGuard.html "struct core::mem::DropGuard")<T, F> where F: [FnOnce](../ops/trait.FnOnce.html "trait core::ops::FnOnce")(T),

[Source](../../src/core/mem/drop_guard.rs.html#114)[§](#associatedtype.Target)

#### type [Target](../ops/trait.Deref.html#associatedtype.Target) = T

The resulting type after dereferencing.

[Source](../../src/core/mem/drop_guard.rs.html#116-118)[§](#method.deref)

#### fn [deref](../ops/trait.Deref.html#tymethod.deref)(&self) -> [&T](../primitive.reference.html)

Dereferences the value.

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143773 "Tracking issue for const_convert")) · [Source](../../src/core/mem/drop_guard.rs.html#123-130)[§](#impl-DerefMut-for-DropGuard%3CT,+F%3E)

### impl<T, F> [DerefMut](../ops/trait.DerefMut.html "trait core::ops::DerefMut") for [DropGuard](struct.DropGuard.html "struct core::mem::DropGuard")<T, F> where F: [FnOnce](../ops/trait.FnOnce.html "trait core::ops::FnOnce")(T),

[Source](../../src/core/mem/drop_guard.rs.html#127-129)[§](#method.deref_mut)

#### fn [deref\_mut](../ops/trait.DerefMut.html#tymethod.deref_mut)(&mut self) -> [&mut T](../primitive.reference.html)

Mutably dereferences the value.

1.100.0 (const: unstable) · [Source](../../src/core/mem/drop_guard.rs.html#134-147)[§](#impl-Drop-for-DropGuard%3CT,+F%3E)

### impl<T, F> [Drop](../ops/trait.Drop.html "trait core::ops::Drop") for [DropGuard](struct.DropGuard.html "struct core::mem::DropGuard")<T, F> where F: [FnOnce](../ops/trait.FnOnce.html "trait core::ops::FnOnce")(T),

[Source](../../src/core/mem/drop_guard.rs.html#138-146)[§](#method.drop)

#### fn [drop](../ops/trait.Drop.html#method.drop)(&mut self)

Executes the destructor for this type. [Read more](../ops/trait.Drop.html#method.drop)

[Source](../../src/core/ops/drop.rs.html#267)[§](#method.pin_drop)

#### fn [pin\_drop](../ops/trait.Drop.html#method.pin_drop)(self: [Pin](../pin/struct.Pin.html "struct core::pin::Pin")<&mut Self>)

🔬This is a nightly-only experimental API. (`pin_ergonomics` [#130494](https://github.com/rust-lang/rust/issues/130494))

Execute the destructor for this type, but different to [`Drop::drop`](../ops/trait.Drop.html#method.drop "method core::ops::Drop::drop"), it requires `self`
to be pinned. [Read more](../ops/trait.Drop.html#method.pin_drop)

Auto Trait Implementations[§](#synthetic-implementations)
---------------------------------------------------------

[§](#impl-Freeze-for-DropGuard%3CT,+F%3E)

### impl<T, F> [Freeze](../marker/trait.Freeze.html "trait core::marker::Freeze") for [DropGuard](struct.DropGuard.html "struct core::mem::DropGuard")<T, F> where T: [Freeze](../marker/trait.Freeze.html "trait core::marker::Freeze"), F: [Freeze](../marker/trait.Freeze.html "trait core::marker::Freeze"),

[§](#impl-RefUnwindSafe-for-DropGuard%3CT,+F%3E)

### impl<T, F> [RefUnwindSafe](../panic/trait.RefUnwindSafe.html "trait core::panic::RefUnwindSafe") for [DropGuard](struct.DropGuard.html "struct core::mem::DropGuard")<T, F> where T: [RefUnwindSafe](../panic/trait.RefUnwindSafe.html "trait core::panic::RefUnwindSafe"), F: [RefUnwindSafe](../panic/trait.RefUnwindSafe.html "trait core::panic::RefUnwindSafe"),

[§](#impl-Send-for-DropGuard%3CT,+F%3E)

### impl<T, F> [Send](../marker/trait.Send.html "trait core::marker::Send") for [DropGuard](struct.DropGuard.html "struct core::mem::DropGuard")<T, F> where T: [Send](../marker/trait.Send.html "trait core::marker::Send"), F: [Send](../marker/trait.Send.html "trait core::marker::Send"),

[§](#impl-Sync-for-DropGuard%3CT,+F%3E)

### impl<T, F> [Sync](../marker/trait.Sync.html "trait core::marker::Sync") for [DropGuard](struct.DropGuard.html "struct core::mem::DropGuard")<T, F> where T: [Sync](../marker/trait.Sync.html "trait core::marker::Sync"), F: [Sync](../marker/trait.Sync.html "trait core::marker::Sync"),

[§](#impl-Unpin-for-DropGuard%3CT,+F%3E)

### impl<T, F> [Unpin](../marker/trait.Unpin.html "trait core::marker::Unpin") for [DropGuard](struct.DropGuard.html "struct core::mem::DropGuard")<T, F> where T: [Unpin](../marker/trait.Unpin.html "trait core::marker::Unpin"), F: [Unpin](../marker/trait.Unpin.html "trait core::marker::Unpin"),

[§](#impl-UnsafeUnpin-for-DropGuard%3CT,+F%3E)

### impl<T, F> [UnsafeUnpin](../marker/trait.UnsafeUnpin.html "trait core::marker::UnsafeUnpin") for [DropGuard](struct.DropGuard.html "struct core::mem::DropGuard")<T, F> where T: [UnsafeUnpin](../marker/trait.UnsafeUnpin.html "trait core::marker::UnsafeUnpin"), F: [UnsafeUnpin](../marker/trait.UnsafeUnpin.html "trait core::marker::UnsafeUnpin"),

[§](#impl-UnwindSafe-for-DropGuard%3CT,+F%3E)

### impl<T, F> [UnwindSafe](../panic/trait.UnwindSafe.html "trait core::panic::UnwindSafe") for [DropGuard](struct.DropGuard.html "struct core::mem::DropGuard")<T, F> where T: [UnwindSafe](../panic/trait.UnwindSafe.html "trait core::panic::UnwindSafe"), F: [UnwindSafe](../panic/trait.UnwindSafe.html "trait core::panic::UnwindSafe"),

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

[Source](../../src/core/ops/deref.rs.html#380-385)[§](#impl-Receiver-for-P)

### impl<P, T> [Receiver](../ops/trait.Receiver.html "trait core::ops::Receiver") for P where P: [Deref](../ops/trait.Deref.html "trait core::ops::Deref")<Target = T> + ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized"), T: ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized"),

[Source](../../src/core/ops/deref.rs.html#384)[§](#associatedtype.Target-1)

#### type [Target](../ops/trait.Receiver.html#associatedtype.Target) = T

🔬This is a nightly-only experimental API. (`arbitrary_self_types` [#44874](https://github.com/rust-lang/rust/issues/44874))

The target type on which the method may be called.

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