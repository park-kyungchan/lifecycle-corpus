[Skip to main content](#main-content)

[Global](#)
-----------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../std/index.html)

[std](../../std/index.html)1.100.0
----------------------------------

(0ef1bc386 2026-11-09)

[Global](#)
-----------

### [Trait Implementations](#trait-implementations)

* [Allocator](#impl-Allocator-for-Global "Allocator")
* [AllocatorClone](#impl-AllocatorClone-for-Global "AllocatorClone")
* [Clone](#impl-Clone-for-Global "Clone")
* [Copy](#impl-Copy-for-Global "Copy")
* [Debug](#impl-Debug-for-Global "Debug")
* [Default](#impl-Default-for-Global "Default")
* [StaticAllocator](#impl-StaticAllocator-for-Global "StaticAllocator")

### [Auto Trait Implementations](#synthetic-implementations)

* [Freeze](#impl-Freeze-for-Global "Freeze")
* [RefUnwindSafe](#impl-RefUnwindSafe-for-Global "RefUnwindSafe")
* [Send](#impl-Send-for-Global "Send")
* [Sync](#impl-Sync-for-Global "Sync")
* [Unpin](#impl-Unpin-for-Global "Unpin")
* [UnsafeUnpin](#impl-UnsafeUnpin-for-Global "UnsafeUnpin")
* [UnwindSafe](#impl-UnwindSafe-for-Global "UnwindSafe")

### [Blanket Implementations](#blanket-implementations)

* [Any](#impl-Any-for-T "Any")
* [Borrow<T>](#impl-Borrow%3CT%3E-for-T "Borrow<T>")
* [BorrowMut<T>](#impl-BorrowMut%3CT%3E-for-T "BorrowMut<T>")
* [CloneToUninit](#impl-CloneToUninit-for-T "CloneToUninit")
* [From<T>](#impl-From%3CT%3E-for-T "From<T>")
* [Into<U>](#impl-Into%3CU%3E-for-T "Into<U>")
* [ToOwned](#impl-ToOwned-for-T "ToOwned")
* [TryFrom<U>](#impl-TryFrom%3CU%3E-for-T "TryFrom<U>")
* [TryInto<U>](#impl-TryInto%3CU%3E-for-T "TryInto<U>")

[In std::alloc](index.html)
---------------------------

[std](../index.html)::[alloc](index.html)

Struct Global Copy item path
============================

1.100.0 · [Source](../../src/alloc/alloc.rs.html#86)

```
pub struct Global;
```

Expand description

A wrapper for the global allocator.

This type implements the [`Allocator`](trait.Allocator.html "trait std::alloc::Allocator") trait by forwarding calls
to the allocator registered with the `#[global_allocator]` attribute
if there is one, or the `std` crate’s default.

`Global` is not “the global allocator”, but a wrapper for it.
If the global allocator used `Global`, it would call itself recursively.
To avoid this, `Global` does not implement [`GlobalAlloc`](trait.GlobalAlloc.html "trait std::alloc::GlobalAlloc").

Similar to [`alloc`](fn.alloc.html "fn std::alloc::alloc"), [`dealloc`](fn.dealloc.html "fn std::alloc::dealloc"), and the other global allocation functions,
when and how calls are forwarded to the allocator registered with
`#[global_allocator]` is unspecified. See their safety docs for more information.

In particular, even if you know which allocator was registered
as the global allocator, calling it directly is not the same as calling
`Global`. You cannot deallocate memory from one using the other.

`Global` must be treated like an opaque allocator that only guarantees the contract
described in the docs of [`Allocator`](trait.Allocator.html "trait std::alloc::Allocator"), as well as the following:

* All instances of `Global` are [*equivalent*](trait.Allocator.html#equivalent-allocators "trait std::alloc::Allocator").
* Allocations from `Global` are only invalidated by calls to de-/reallocating functions.
  If no such call is made, then the allocation will live for the rest of the program.
* The global allocation functions in the [`alloc`](../../alloc/alloc/index.html "mod alloc::alloc") module are equivalent to the
  methods on `Global`, except that they disallow zero-sized allocations, and implicitly
  ignore any returned excess size.
  In particular, you may deallocate memory from [`alloc::alloc`](fn.alloc.html "fn std::alloc::alloc") using
  [`Global.deallocate`](struct.Global.html#method.deallocate "method std::alloc::Global::deallocate") and vice-versa.

Note that the current implementation of `Global` does not take advantage of
some features of [`Allocator`](trait.Allocator.html "trait std::alloc::Allocator"), such as zero-sized allocations (which currently
return a dangling pointer) and overallocating.
This may change in the future. You must not rely on it for correctness!

Trait Implementations[§](#trait-implementations)
------------------------------------------------

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/79597 "Tracking issue for const_heap")) · [Source](../../src/alloc/alloc.rs.html#571)[§](#impl-Allocator-for-Global)

### impl [Allocator](trait.Allocator.html "trait std::alloc::Allocator") for [Global](struct.Global.html "struct std::alloc::Global")

[Source](../../src/alloc/alloc.rs.html#574)[§](#method.allocate)

#### fn [allocate](trait.Allocator.html#tymethod.allocate)(&self, layout: [Layout](struct.Layout.html "struct std::alloc::Layout")) -> [Result](../result/enum.Result.html "enum std::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](struct.AllocError.html "struct std::alloc::AllocError")>

Attempts to allocate a block of memory. [Read more](trait.Allocator.html#tymethod.allocate)

[Source](../../src/alloc/alloc.rs.html#580)[§](#method.allocate_zeroed)

#### fn [allocate\_zeroed](trait.Allocator.html#method.allocate_zeroed)(&self, layout: [Layout](struct.Layout.html "struct std::alloc::Layout")) -> [Result](../result/enum.Result.html "enum std::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](struct.AllocError.html "struct std::alloc::AllocError")>

Behaves like `allocate`, but also ensures that the returned memory is zero-initialized. [Read more](trait.Allocator.html#method.allocate_zeroed)

[Source](../../src/alloc/alloc.rs.html#586)[§](#method.deallocate)

#### unsafe fn [deallocate](trait.Allocator.html#tymethod.deallocate)(&self, ptr: [NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[u8](../primitive.u8.html)>, layout: [Layout](struct.Layout.html "struct std::alloc::Layout"))

Deallocates the memory referenced by `ptr`. [Read more](trait.Allocator.html#tymethod.deallocate)

[Source](../../src/alloc/alloc.rs.html#593-598)[§](#method.grow)

#### unsafe fn [grow](trait.Allocator.html#method.grow)( &self, ptr: [NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[u8](../primitive.u8.html)>, old\_layout: [Layout](struct.Layout.html "struct std::alloc::Layout"), new\_layout: [Layout](struct.Layout.html "struct std::alloc::Layout"), ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](struct.AllocError.html "struct std::alloc::AllocError")>

Attempts to extend the memory block. [Read more](trait.Allocator.html#method.grow)

[Source](../../src/alloc/alloc.rs.html#605-610)[§](#method.grow_zeroed)

#### unsafe fn [grow\_zeroed](trait.Allocator.html#method.grow_zeroed)( &self, ptr: [NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[u8](../primitive.u8.html)>, old\_layout: [Layout](struct.Layout.html "struct std::alloc::Layout"), new\_layout: [Layout](struct.Layout.html "struct std::alloc::Layout"), ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](struct.AllocError.html "struct std::alloc::AllocError")>

Behaves like `grow`, but also ensures that the new contents are set to zero before being
returned. [Read more](trait.Allocator.html#method.grow_zeroed)

[Source](../../src/alloc/alloc.rs.html#617-622)[§](#method.shrink)

#### unsafe fn [shrink](trait.Allocator.html#method.shrink)( &self, ptr: [NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[u8](../primitive.u8.html)>, old\_layout: [Layout](struct.Layout.html "struct std::alloc::Layout"), new\_layout: [Layout](struct.Layout.html "struct std::alloc::Layout"), ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](struct.AllocError.html "struct std::alloc::AllocError")>

Attempts to shrink the memory block. [Read more](trait.Allocator.html#method.shrink)

[Source](../../src/alloc/alloc.rs.html#89)[§](#impl-AllocatorClone-for-Global)

### impl [AllocatorClone](trait.AllocatorClone.html "trait std::alloc::AllocatorClone") for [Global](struct.Global.html "struct std::alloc::Global")

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/118304 "Tracking issue for derive_const")) · [Source](../../src/alloc/alloc.rs.html#83)[§](#impl-Clone-for-Global)

### impl [Clone](../clone/trait.Clone.html "trait std::clone::Clone") for [Global](struct.Global.html "struct std::alloc::Global")

[Source](../../src/alloc/alloc.rs.html#83)[§](#method.clone)

#### fn [clone](../clone/trait.Clone.html#tymethod.clone)(&self) -> [Global](struct.Global.html "struct std::alloc::Global")

Returns a duplicate of the value. [Read more](../clone/trait.Clone.html#tymethod.clone)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/142757 "Tracking issue for const_clone")) · [Source](../../src/core/clone.rs.html#245-247)[§](#method.clone_from)

#### fn [clone\_from](../clone/trait.Clone.html#method.clone_from)(&mut self, source: &Self)

Performs copy-assignment from `source`. [Read more](../clone/trait.Clone.html#method.clone_from)

1.100.0 · [Source](../../src/alloc/alloc.rs.html#82)[§](#impl-Copy-for-Global)

### impl [Copy](../marker/trait.Copy.html "trait std::marker::Copy") for [Global](struct.Global.html "struct std::alloc::Global")

1.100.0 · [Source](../../src/alloc/alloc.rs.html#82)[§](#impl-Debug-for-Global)

### impl [Debug](../fmt/trait.Debug.html "trait std::fmt::Debug") for [Global](struct.Global.html "struct std::alloc::Global")

[Source](../../src/alloc/alloc.rs.html#82)[§](#method.fmt)

#### fn [fmt](../fmt/trait.Debug.html#tymethod.fmt)(&self, f: &mut [Formatter](../fmt/struct.Formatter.html "struct std::fmt::Formatter")<'\_>) -> [Result](../result/enum.Result.html "enum std::result::Result")<[()](../primitive.unit.html), [Error](../fmt/struct.Error.html "struct std::fmt::Error")>

Formats the value using the given formatter. [Read more](../fmt/trait.Debug.html#tymethod.fmt)

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/118304 "Tracking issue for derive_const")) · [Source](../../src/alloc/alloc.rs.html#83)[§](#impl-Default-for-Global)

### impl [Default](../default/trait.Default.html "trait std::default::Default") for [Global](struct.Global.html "struct std::alloc::Global")

[Source](../../src/alloc/alloc.rs.html#83)[§](#method.default)

#### fn [default](../default/trait.Default.html#tymethod.default)() -> [Global](struct.Global.html "struct std::alloc::Global")

Returns the “default value” for a type. [Read more](../default/trait.Default.html#tymethod.default)

[Source](../../src/alloc/alloc.rs.html#92)[§](#impl-StaticAllocator-for-Global)

### impl [StaticAllocator](trait.StaticAllocator.html "trait std::alloc::StaticAllocator") for [Global](struct.Global.html "struct std::alloc::Global")

Auto Trait Implementations[§](#synthetic-implementations)
---------------------------------------------------------

[§](#impl-Freeze-for-Global)

### impl [Freeze](../marker/trait.Freeze.html "trait std::marker::Freeze") for [Global](struct.Global.html "struct std::alloc::Global")

[§](#impl-RefUnwindSafe-for-Global)

### impl [RefUnwindSafe](../panic/trait.RefUnwindSafe.html "trait std::panic::RefUnwindSafe") for [Global](struct.Global.html "struct std::alloc::Global")

[§](#impl-Send-for-Global)

### impl [Send](../marker/trait.Send.html "trait std::marker::Send") for [Global](struct.Global.html "struct std::alloc::Global")

[§](#impl-Sync-for-Global)

### impl [Sync](../marker/trait.Sync.html "trait std::marker::Sync") for [Global](struct.Global.html "struct std::alloc::Global")

[§](#impl-Unpin-for-Global)

### impl [Unpin](../marker/trait.Unpin.html "trait std::marker::Unpin") for [Global](struct.Global.html "struct std::alloc::Global")

[§](#impl-UnsafeUnpin-for-Global)

### impl [UnsafeUnpin](../marker/trait.UnsafeUnpin.html "trait std::marker::UnsafeUnpin") for [Global](struct.Global.html "struct std::alloc::Global")

[§](#impl-UnwindSafe-for-Global)

### impl [UnwindSafe](../panic/trait.UnwindSafe.html "trait std::panic::UnwindSafe") for [Global](struct.Global.html "struct std::alloc::Global")

Blanket Implementations[§](#blanket-implementations)
----------------------------------------------------

[Source](../../src/core/any.rs.html#141)[§](#impl-Any-for-T)

### impl<T> [Any](../any/trait.Any.html "trait std::any::Any") for T where T: 'static + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/core/any.rs.html#142)[§](#method.type_id)

#### fn [type\_id](../any/trait.Any.html#tymethod.type_id)(&self) -> [TypeId](../any/struct.TypeId.html "struct std::any::TypeId")

Gets the `TypeId` of `self`. [Read more](../any/trait.Any.html#tymethod.type_id)

[Source](../../src/core/borrow.rs.html#212)[§](#impl-Borrow%3CT%3E-for-T)

### impl<T> [Borrow](../borrow/trait.Borrow.html "trait std::borrow::Borrow")<T> for T where T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/core/borrow.rs.html#214)[§](#method.borrow)

#### fn [borrow](../borrow/trait.Borrow.html#tymethod.borrow)(&self) -> [&T](../primitive.reference.html)

Immutably borrows from an owned value. [Read more](../borrow/trait.Borrow.html#tymethod.borrow)

[Source](../../src/core/borrow.rs.html#221)[§](#impl-BorrowMut%3CT%3E-for-T)

### impl<T> [BorrowMut](../borrow/trait.BorrowMut.html "trait std::borrow::BorrowMut")<T> for T where T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/core/borrow.rs.html#222)[§](#method.borrow_mut)

#### fn [borrow\_mut](../borrow/trait.BorrowMut.html#tymethod.borrow_mut)(&mut self) -> [&mut T](../primitive.reference.html)

Mutably borrows from an owned value. [Read more](../borrow/trait.BorrowMut.html#tymethod.borrow_mut)

[Source](../../src/core/clone.rs.html#648)[§](#impl-CloneToUninit-for-T)

### impl<T> [CloneToUninit](../clone/trait.CloneToUninit.html "trait std::clone::CloneToUninit") for T where T: [Clone](../clone/trait.Clone.html "trait std::clone::Clone"),

[Source](../../src/core/clone.rs.html#650)[§](#method.clone_to_uninit)

#### unsafe fn [clone\_to\_uninit](../clone/trait.CloneToUninit.html#tymethod.clone_to_uninit)(&self, dest: [\*mut](../primitive.pointer.html) [u8](../primitive.u8.html))

🔬This is a nightly-only experimental API. (`clone_to_uninit` [#126799](https://github.com/rust-lang/rust/issues/126799))

Performs copy-assignment from `self` to `dest`. [Read more](../clone/trait.CloneToUninit.html#tymethod.clone_to_uninit)

[Source](../../src/core/convert/mod.rs.html#787)[§](#impl-From%3CT%3E-for-T)

### impl<T> [From](../convert/trait.From.html "trait std::convert::From")<T> for T

[Source](../../src/core/convert/mod.rs.html#790)[§](#method.from)

#### fn [from](../convert/trait.From.html#tymethod.from)(t: T) -> T

Returns the argument unchanged.

[Source](../../src/core/convert/mod.rs.html#769-771)[§](#impl-Into%3CU%3E-for-T)

### impl<T, U> [Into](../convert/trait.Into.html "trait std::convert::Into")<U> for T where U: [From](../convert/trait.From.html "trait std::convert::From")<T>,

[Source](../../src/core/convert/mod.rs.html#779)[§](#method.into)

#### fn [into](../convert/trait.Into.html#tymethod.into)(self) -> U

Calls `U::from(self)`.

That is, this conversion is whatever the implementation of
`From<T> for U` chooses to do.

[Source](../../src/alloc/borrow.rs.html#72-74)[§](#impl-ToOwned-for-T)

### impl<T> [ToOwned](../borrow/trait.ToOwned.html "trait std::borrow::ToOwned") for T where T: [Clone](../clone/trait.Clone.html "trait std::clone::Clone"),

[Source](../../src/alloc/borrow.rs.html#76)[§](#associatedtype.Owned)

#### type [Owned](../borrow/trait.ToOwned.html#associatedtype.Owned) = T

The resulting type after obtaining ownership.

[Source](../../src/alloc/borrow.rs.html#77)[§](#method.to_owned)

#### fn [to\_owned](../borrow/trait.ToOwned.html#tymethod.to_owned)(&self) -> T

Creates owned data from borrowed data, usually by cloning. [Read more](../borrow/trait.ToOwned.html#tymethod.to_owned)

[Source](../../src/alloc/borrow.rs.html#81)[§](#method.clone_into)

#### fn [clone\_into](../borrow/trait.ToOwned.html#method.clone_into)(&self, target: [&mut T](../primitive.reference.html))

Uses borrowed data to replace owned data, usually by cloning. [Read more](../borrow/trait.ToOwned.html#method.clone_into)

[Source](../../src/core/convert/mod.rs.html#814-816)[§](#impl-TryFrom%3CU%3E-for-T)

### impl<T, U> [TryFrom](../convert/trait.TryFrom.html "trait std::convert::TryFrom")<U> for T where U: [Into](../convert/trait.Into.html "trait std::convert::Into")<T>,

[Source](../../src/core/convert/mod.rs.html#818)[§](#associatedtype.Error)

#### type [Error](../convert/trait.TryFrom.html#associatedtype.Error) = [!](../primitive.never.html)

The type returned in the event of a conversion error.

[Source](../../src/core/convert/mod.rs.html#821)[§](#method.try_from)

#### fn [try\_from](../convert/trait.TryFrom.html#tymethod.try_from)(value: U) -> [Result](../result/enum.Result.html "enum std::result::Result")<T, [!](../primitive.never.html)>

Performs the conversion.

[Source](../../src/core/convert/mod.rs.html#798-800)[§](#impl-TryInto%3CU%3E-for-T)

### impl<T, U> [TryInto](../convert/trait.TryInto.html "trait std::convert::TryInto")<U> for T where U: [TryFrom](../convert/trait.TryFrom.html "trait std::convert::TryFrom")<T>,

[Source](../../src/core/convert/mod.rs.html#802)[§](#associatedtype.Error-1)

#### type [Error](../convert/trait.TryInto.html#associatedtype.Error) = <U as [TryFrom](../convert/trait.TryFrom.html "trait std::convert::TryFrom")<T>>::[Error](../convert/trait.TryFrom.html#associatedtype.Error "type std::convert::TryFrom::Error")

The type returned in the event of a conversion error.

[Source](../../src/core/convert/mod.rs.html#805)[§](#method.try_into)

#### fn [try\_into](../convert/trait.TryInto.html#tymethod.try_into)(self) -> [Result](../result/enum.Result.html "enum std::result::Result")<U, <U as [TryFrom](../convert/trait.TryFrom.html "trait std::convert::TryFrom")<T>>::[Error](../convert/trait.TryFrom.html#associatedtype.Error "type std::convert::TryFrom::Error")>

Performs the conversion.