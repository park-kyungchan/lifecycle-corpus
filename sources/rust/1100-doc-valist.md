[Skip to main content](#main-content)

[VaList](#)
-----------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../core/index.html)

[core](../../core/index.html)1.100.0
------------------------------------

(0ef1bc386 2026-11-09)

[VaList](#)
-----------

### [Methods](#implementations)

* [next\_arg](#method.next_arg "next_arg")

### [Trait Implementations](#trait-implementations)

* [Clone](#impl-Clone-for-VaList%3C'f%3E "Clone")
* [Debug](#impl-Debug-for-VaList%3C'_%3E "Debug")
* [Drop](#impl-Drop-for-VaList%3C'f%3E "Drop")

### [Auto Trait Implementations](#synthetic-implementations)

* [!Send](#impl-Send-for-VaList%3C'a%3E "!Send")
* [!Sync](#impl-Sync-for-VaList%3C'a%3E "!Sync")
* [Freeze](#impl-Freeze-for-VaList%3C'a%3E "Freeze")
* [RefUnwindSafe](#impl-RefUnwindSafe-for-VaList%3C'a%3E "RefUnwindSafe")
* [Unpin](#impl-Unpin-for-VaList%3C'a%3E "Unpin")
* [UnsafeUnpin](#impl-UnsafeUnpin-for-VaList%3C'a%3E "UnsafeUnpin")
* [UnwindSafe](#impl-UnwindSafe-for-VaList%3C'a%3E "UnwindSafe")

### [Blanket Implementations](#blanket-implementations)

* [Any](#impl-Any-for-T "Any")
* [Borrow<T>](#impl-Borrow%3CT%3E-for-T "Borrow<T>")
* [BorrowMut<T>](#impl-BorrowMut%3CT%3E-for-T "BorrowMut<T>")
* [CloneToUninit](#impl-CloneToUninit-for-T "CloneToUninit")
* [From<T>](#impl-From%3CT%3E-for-T "From<T>")
* [Into<U>](#impl-Into%3CU%3E-for-T "Into<U>")
* [TryFrom<U>](#impl-TryFrom%3CU%3E-for-T "TryFrom<U>")
* [TryInto<U>](#impl-TryInto%3CU%3E-for-T "TryInto<U>")

[In core::ffi](index.html)
--------------------------

[core](../index.html)::[ffi](index.html)

Struct VaList Copy item path
============================

1.99.0 · [Source](../../src/core/ffi/va_list.rs.html#222-225)

```
pub struct VaList<'a> { /* private fields */ }
```

Expand description

A variable argument list, ABI-compatible with `va_list` in C.

This type is created in c-variadic functions when `...` is desugared. A `VaList`
is automatically initialized (equivalent to calling `va_start` in C).

```
use std::ffi::VaList;

/// # Safety
/// Must be passed at least `count` arguments of type `i32`.
unsafe extern "C" fn my_func(count: u32, ap: ...) -> i32 {
    unsafe { vmy_func(count, ap) }
}

/// # Safety
/// Must be passed at least `count` arguments of type `i32`.
unsafe fn vmy_func(count: u32, mut ap: VaList<'_>) -> i32 {
    let mut sum = 0;
    for _ in 0..count {
        sum += unsafe { ap.next_arg::<i32>() };
    }
    sum
}

assert_eq!(unsafe { my_func(1, 42i32) }, 42);
assert_eq!(unsafe { my_func(3, 42i32, -7i32, 20i32) }, 55);
```

The [`VaList::next_arg`](struct.VaList.html#method.next_arg "method core::ffi::VaList::next_arg") method reads the next argument from the variable argument list,
and is equivalent to C `va_arg`.

Cloning a `VaList` performs the equivalent of C `va_copy`, producing an independent cursor
that arguments can be read from without affecting the original. Dropping a `VaList` performs
the equivalent of C `va_end`.

A `VaList` can be used across an FFI boundary, and fully matches the platform’s `va_list` in
terms of layout and ABI.

Implementations[§](#implementations)
------------------------------------

[Source](../../src/core/ffi/va_list.rs.html#494-528)[§](#impl-VaList%3C'f%3E)

### impl<'f> [VaList](struct.VaList.html "struct core::ffi::VaList")<'f>

1.99.0 (const: [unstable](https://github.com/rust-lang/rust/issues/151787 "Tracking issue for const_c_variadic")) · [Source](../../src/core/ffi/va_list.rs.html#524-527)

#### pub unsafe fn [next\_arg](#method.next_arg)<T: [VaArgSafe](trait.VaArgSafe.html "trait core::ffi::VaArgSafe")>(&mut self) -> T

Read the next argument from the variable argument list.

Only types that implement [`VaArgSafe`](trait.VaArgSafe.html "trait core::ffi::VaArgSafe") can be read from a variable argument list.

##### [§](#safety)Safety

This function is safe to call only if all of the following conditions are satisfied:

* There is another c-variadic argument to read.
* The actual type of the argument `U` is compatible with `T` (as defined below).
* If `U` and `T` are both integer types, then the value passed by the caller must be
  representable in both types.
* If `T` is not [`Copy`](../marker/trait.Copy.html "trait core::marker::Copy"), then it must not have already been read using `next_arg`
  on a [`clone`](struct.VaList.html#method.clone "method core::ffi::VaList::clone")d copy of this `VaList`.
  (Currently, all types implementing [`VaArgSafe`](trait.VaArgSafe.html "trait core::ffi::VaArgSafe") also implement [`Copy`](../marker/trait.Copy.html "trait core::marker::Copy"),
  but this may change in the future.)

Types `T` and `U` are compatible when:

* `T` and `U` are the same type.
* `T` and `U` are integer types of the same size.
* `T` and `U` are both pointers, and their target types are compatible.
* `T` is a pointer to [`c_void`](enum.c_void.html "enum core::ffi::c_void") and `U` is a pointer to [`i8`](../primitive.i8.html "primitive i8") or [`u8`](../primitive.u8.html "primitive u8"), or vice versa.

Trait Implementations[§](#trait-implementations)
------------------------------------------------

1.99.0 (const: [unstable](https://github.com/rust-lang/rust/issues/151787 "Tracking issue for const_c_variadic")) · [Source](../../src/core/ffi/va_list.rs.html#244-256)[§](#impl-Clone-for-VaList%3C'f%3E)

### impl<'f> [Clone](../clone/trait.Clone.html "trait core::clone::Clone") for [VaList](struct.VaList.html "struct core::ffi::VaList")<'f>

[Source](../../src/core/ffi/va_list.rs.html#249-255)[§](#method.clone)

#### fn [clone](../clone/trait.Clone.html#tymethod.clone)(&self) -> Self

Clone the [`VaList`](struct.VaList.html "struct core::ffi::VaList"), producing a second independent cursor into the variable argument list.

Corresponds to `va_copy` in C.

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/142757 "Tracking issue for const_clone")) · [Source](../../src/core/clone.rs.html#245-250)[§](#method.clone_from)

#### fn [clone\_from](../clone/trait.Clone.html#method.clone_from)(&mut self, source: &Self) where Self:,

Performs copy-assignment from `source`. [Read more](../clone/trait.Clone.html#method.clone_from)

1.99.0 · [Source](../../src/core/ffi/va_list.rs.html#228-233)[§](#impl-Debug-for-VaList%3C'_%3E)

### impl [Debug](../fmt/trait.Debug.html "trait core::fmt::Debug") for [VaList](struct.VaList.html "struct core::ffi::VaList")<'\_>

[Source](../../src/core/ffi/va_list.rs.html#229-232)[§](#method.fmt)

#### fn [fmt](../fmt/trait.Debug.html#tymethod.fmt)(&self, f: &mut [Formatter](../fmt/struct.Formatter.html "struct core::fmt::Formatter")<'\_>) -> [Result](../fmt/type.Result.html "type core::fmt::Result")

Formats the value using the given formatter. [Read more](../fmt/trait.Debug.html#tymethod.fmt)

1.99.0 (const: [unstable](https://github.com/rust-lang/rust/issues/151787 "Tracking issue for const_c_variadic")) · [Source](../../src/core/ffi/va_list.rs.html#260-272)[§](#impl-Drop-for-VaList%3C'f%3E)

### impl<'f> [Drop](../ops/trait.Drop.html "trait core::ops::Drop") for [VaList](struct.VaList.html "struct core::ffi::VaList")<'f>

[Source](../../src/core/ffi/va_list.rs.html#265-271)[§](#method.drop)

#### fn [drop](../ops/trait.Drop.html#method.drop)(&mut self)

Drop the [`VaList`](struct.VaList.html "struct core::ffi::VaList").

Corresponds to `va_end` in C.

[Source](../../src/core/ops/drop.rs.html#267)[§](#method.pin_drop)

#### fn [pin\_drop](../ops/trait.Drop.html#method.pin_drop)(self: [Pin](../pin/struct.Pin.html "struct core::pin::Pin")<&mut Self>)

🔬This is a nightly-only experimental API. (`pin_ergonomics` [#130494](https://github.com/rust-lang/rust/issues/130494))

Execute the destructor for this type, but different to [`Drop::drop`](../ops/trait.Drop.html#method.drop "method core::ops::Drop::drop"), it requires `self`
to be pinned. [Read more](../ops/trait.Drop.html#method.pin_drop)

Auto Trait Implementations[§](#synthetic-implementations)
---------------------------------------------------------

[§](#impl-Send-for-VaList%3C'a%3E)

### impl<'a> ![Send](../marker/trait.Send.html "trait core::marker::Send") for [VaList](struct.VaList.html "struct core::ffi::VaList")<'a>

[§](#impl-Sync-for-VaList%3C'a%3E)

### impl<'a> ![Sync](../marker/trait.Sync.html "trait core::marker::Sync") for [VaList](struct.VaList.html "struct core::ffi::VaList")<'a>

[§](#impl-Freeze-for-VaList%3C'a%3E)

### impl<'a> [Freeze](../marker/trait.Freeze.html "trait core::marker::Freeze") for [VaList](struct.VaList.html "struct core::ffi::VaList")<'a>

[§](#impl-RefUnwindSafe-for-VaList%3C'a%3E)

### impl<'a> [RefUnwindSafe](../panic/trait.RefUnwindSafe.html "trait core::panic::RefUnwindSafe") for [VaList](struct.VaList.html "struct core::ffi::VaList")<'a>

[§](#impl-Unpin-for-VaList%3C'a%3E)

### impl<'a> [Unpin](../marker/trait.Unpin.html "trait core::marker::Unpin") for [VaList](struct.VaList.html "struct core::ffi::VaList")<'a>

[§](#impl-UnsafeUnpin-for-VaList%3C'a%3E)

### impl<'a> [UnsafeUnpin](../marker/trait.UnsafeUnpin.html "trait core::marker::UnsafeUnpin") for [VaList](struct.VaList.html "struct core::ffi::VaList")<'a>

[§](#impl-UnwindSafe-for-VaList%3C'a%3E)

### impl<'a> [UnwindSafe](../panic/trait.UnwindSafe.html "trait core::panic::UnwindSafe") for [VaList](struct.VaList.html "struct core::ffi::VaList")<'a>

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