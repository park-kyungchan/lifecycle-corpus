[Skip to main content](#main-content)

[NumBuffer](#)
--------------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../core/index.html)

[core](../../core/index.html)1.100.0
------------------------------------

(0ef1bc386 2026-11-09)

[NumBuffer](#)
--------------

### [Sections](#)

* [Examples](#examples "Examples")

### [Associated Functions](#implementations)

* [new](#method.new "new")

### [Trait Implementations](#trait-implementations)

* [Debug](#impl-Debug-for-NumBuffer%3CT%3E "Debug")

### [Auto Trait Implementations](#synthetic-implementations)

* [Freeze](#impl-Freeze-for-NumBuffer%3CT%3E "Freeze")
* [RefUnwindSafe](#impl-RefUnwindSafe-for-NumBuffer%3CT%3E "RefUnwindSafe")
* [Send](#impl-Send-for-NumBuffer%3CT%3E "Send")
* [Sync](#impl-Sync-for-NumBuffer%3CT%3E "Sync")
* [Unpin](#impl-Unpin-for-NumBuffer%3CT%3E "Unpin")
* [UnsafeUnpin](#impl-UnsafeUnpin-for-NumBuffer%3CT%3E "UnsafeUnpin")
* [UnwindSafe](#impl-UnwindSafe-for-NumBuffer%3CT%3E "UnwindSafe")

### [Blanket Implementations](#blanket-implementations)

* [Any](#impl-Any-for-T "Any")
* [Borrow<T>](#impl-Borrow%3CT%3E-for-T "Borrow<T>")
* [BorrowMut<T>](#impl-BorrowMut%3CT%3E-for-T "BorrowMut<T>")
* [From<T>](#impl-From%3CT%3E-for-T "From<T>")
* [Into<U>](#impl-Into%3CU%3E-for-T "Into<U>")
* [TryFrom<U>](#impl-TryFrom%3CU%3E-for-T "TryFrom<U>")
* [TryInto<U>](#impl-TryInto%3CU%3E-for-T "TryInto<U>")

[In core::fmt](index.html)
--------------------------

[core](../index.html)::[fmt](index.html)

Struct NumBuffer Copy item path
===============================

1.98.0 · [Source](../../src/core/fmt/num_buffer.rs.html#66-69)

```
pub struct NumBuffer<T: NumBufferTrait> { /* private fields */ }
```

Expand description

Memory for formatting numbers using [`T::format_into()`](../primitive.u8.html#method.format_into "method u8::format_into").

This type consists of enough memory to hold the longest decimal string representation
a number of type `T` could have.
It is used only by calling `format_into()`; there is no other way to access its contents.
Its purpose is to allow formatting numbers without involving the dynamic dispatch of the
[`fmt`](index.html "mod core::fmt") system, which may be more efficient when [`fmt`](index.html "mod core::fmt") is not otherwise used.

[§](#examples)Examples
----------------------

```
use core::fmt::NumBuffer;

let mut buf = NumBuffer::new();
let n1 = 1972u32;
assert_eq!(n1.format_into(&mut buf), "1972");

// Formatting a negative integer includes the sign.
let mut buf = NumBuffer::new();
let n2 = -1972i32;
assert_eq!(n2.format_into(&mut buf), "-1972");
```

Implementations[§](#implementations)
------------------------------------

1.98.0 · [Source](../../src/core/fmt/num_buffer.rs.html#79-86)[§](#impl-NumBuffer%3CT%3E)

### impl<T: [NumBufferTrait](trait.NumBufferTrait.html "trait core::fmt::NumBufferTrait")> [NumBuffer](struct.NumBuffer.html "struct core::fmt::NumBuffer")<T>

1.98.0 (const: 1.98.0) · [Source](../../src/core/fmt/num_buffer.rs.html#83-85)

#### pub const fn [new](#method.new)() -> Self

Initializes internal buffer.

Trait Implementations[§](#trait-implementations)
------------------------------------------------

1.98.0 · [Source](../../src/core/fmt/num_buffer.rs.html#72-76)[§](#impl-Debug-for-NumBuffer%3CT%3E)

### impl<T: [NumBufferTrait](trait.NumBufferTrait.html "trait core::fmt::NumBufferTrait")> [Debug](trait.Debug.html "trait core::fmt::Debug") for [NumBuffer](struct.NumBuffer.html "struct core::fmt::NumBuffer")<T>

[Source](../../src/core/fmt/num_buffer.rs.html#73-75)[§](#method.fmt)

#### fn [fmt](trait.Debug.html#tymethod.fmt)(&self, f: &mut [Formatter](struct.Formatter.html "struct core::fmt::Formatter")<'\_>) -> [Result](type.Result.html "type core::fmt::Result")

Formats the value using the given formatter. [Read more](trait.Debug.html#tymethod.fmt)

Auto Trait Implementations[§](#synthetic-implementations)
---------------------------------------------------------

[§](#impl-Freeze-for-NumBuffer%3CT%3E)

### impl<T> [Freeze](../marker/trait.Freeze.html "trait core::marker::Freeze") for [NumBuffer](struct.NumBuffer.html "struct core::fmt::NumBuffer")<T> where <T as [NumBufferTrait](trait.NumBufferTrait.html "trait core::fmt::NumBufferTrait")>::[Buf](trait.NumBufferTrait.html#associatedtype.Buf "type core::fmt::NumBufferTrait::Buf"): [Freeze](../marker/trait.Freeze.html "trait core::marker::Freeze"),

[§](#impl-RefUnwindSafe-for-NumBuffer%3CT%3E)

### impl<T> [RefUnwindSafe](../panic/trait.RefUnwindSafe.html "trait core::panic::RefUnwindSafe") for [NumBuffer](struct.NumBuffer.html "struct core::fmt::NumBuffer")<T> where <T as [NumBufferTrait](trait.NumBufferTrait.html "trait core::fmt::NumBufferTrait")>::[Buf](trait.NumBufferTrait.html#associatedtype.Buf "type core::fmt::NumBufferTrait::Buf"): [RefUnwindSafe](../panic/trait.RefUnwindSafe.html "trait core::panic::RefUnwindSafe"), T: [RefUnwindSafe](../panic/trait.RefUnwindSafe.html "trait core::panic::RefUnwindSafe"),

[§](#impl-Send-for-NumBuffer%3CT%3E)

### impl<T> [Send](../marker/trait.Send.html "trait core::marker::Send") for [NumBuffer](struct.NumBuffer.html "struct core::fmt::NumBuffer")<T> where <T as [NumBufferTrait](trait.NumBufferTrait.html "trait core::fmt::NumBufferTrait")>::[Buf](trait.NumBufferTrait.html#associatedtype.Buf "type core::fmt::NumBufferTrait::Buf"): [Send](../marker/trait.Send.html "trait core::marker::Send"), T: [Send](../marker/trait.Send.html "trait core::marker::Send"),

[§](#impl-Sync-for-NumBuffer%3CT%3E)

### impl<T> [Sync](../marker/trait.Sync.html "trait core::marker::Sync") for [NumBuffer](struct.NumBuffer.html "struct core::fmt::NumBuffer")<T> where <T as [NumBufferTrait](trait.NumBufferTrait.html "trait core::fmt::NumBufferTrait")>::[Buf](trait.NumBufferTrait.html#associatedtype.Buf "type core::fmt::NumBufferTrait::Buf"): [Sync](../marker/trait.Sync.html "trait core::marker::Sync"), T: [Sync](../marker/trait.Sync.html "trait core::marker::Sync"),

[§](#impl-Unpin-for-NumBuffer%3CT%3E)

### impl<T> [Unpin](../marker/trait.Unpin.html "trait core::marker::Unpin") for [NumBuffer](struct.NumBuffer.html "struct core::fmt::NumBuffer")<T> where <T as [NumBufferTrait](trait.NumBufferTrait.html "trait core::fmt::NumBufferTrait")>::[Buf](trait.NumBufferTrait.html#associatedtype.Buf "type core::fmt::NumBufferTrait::Buf"): [Unpin](../marker/trait.Unpin.html "trait core::marker::Unpin"), T: [Unpin](../marker/trait.Unpin.html "trait core::marker::Unpin"),

[§](#impl-UnsafeUnpin-for-NumBuffer%3CT%3E)

### impl<T> [UnsafeUnpin](../marker/trait.UnsafeUnpin.html "trait core::marker::UnsafeUnpin") for [NumBuffer](struct.NumBuffer.html "struct core::fmt::NumBuffer")<T> where <T as [NumBufferTrait](trait.NumBufferTrait.html "trait core::fmt::NumBufferTrait")>::[Buf](trait.NumBufferTrait.html#associatedtype.Buf "type core::fmt::NumBufferTrait::Buf"): [UnsafeUnpin](../marker/trait.UnsafeUnpin.html "trait core::marker::UnsafeUnpin"),

[§](#impl-UnwindSafe-for-NumBuffer%3CT%3E)

### impl<T> [UnwindSafe](../panic/trait.UnwindSafe.html "trait core::panic::UnwindSafe") for [NumBuffer](struct.NumBuffer.html "struct core::fmt::NumBuffer")<T> where <T as [NumBufferTrait](trait.NumBufferTrait.html "trait core::fmt::NumBufferTrait")>::[Buf](trait.NumBufferTrait.html#associatedtype.Buf "type core::fmt::NumBufferTrait::Buf"): [UnwindSafe](../panic/trait.UnwindSafe.html "trait core::panic::UnwindSafe"), T: [UnwindSafe](../panic/trait.UnwindSafe.html "trait core::panic::UnwindSafe"),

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