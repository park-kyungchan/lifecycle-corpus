[Skip to main content](#main-content)

[System](#)
-----------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../std/index.html)

[std](../../std/index.html)1.100.0
----------------------------------

(0ef1bc386 2026-11-09)

[System](#)
-----------

### [Trait Implementations](#trait-implementations)

* [Allocator](#impl-Allocator-for-System "Allocator")
* [AllocatorClone](#impl-AllocatorClone-for-System "AllocatorClone")
* [Clone](#impl-Clone-for-System "Clone")
* [Copy](#impl-Copy-for-System "Copy")
* [Debug](#impl-Debug-for-System "Debug")
* [Default](#impl-Default-for-System "Default")
* [GlobalAllocator](#impl-GlobalAllocator-for-System "GlobalAllocator")
* [StaticAllocator](#impl-StaticAllocator-for-System "StaticAllocator")

### [Auto Trait Implementations](#synthetic-implementations)

* [Freeze](#impl-Freeze-for-System "Freeze")
* [RefUnwindSafe](#impl-RefUnwindSafe-for-System "RefUnwindSafe")
* [Send](#impl-Send-for-System "Send")
* [Sync](#impl-Sync-for-System "Sync")
* [Unpin](#impl-Unpin-for-System "Unpin")
* [UnsafeUnpin](#impl-UnsafeUnpin-for-System "UnsafeUnpin")
* [UnwindSafe](#impl-UnwindSafe-for-System "UnwindSafe")

### [Blanket Implementations](#blanket-implementations)

* [Any](#impl-Any-for-T "Any")
* [Borrow<T>](#impl-Borrow%3CT%3E-for-T "Borrow<T>")
* [BorrowMut<T>](#impl-BorrowMut%3CT%3E-for-T "BorrowMut<T>")
* [CloneToUninit](#impl-CloneToUninit-for-T "CloneToUninit")
* [From<T>](#impl-From%3CT%3E-for-T "From<T>")
* [GlobalAlloc](#impl-GlobalAlloc-for-A "GlobalAlloc")
* [Into<U>](#impl-Into%3CU%3E-for-T "Into<U>")
* [ToOwned](#impl-ToOwned-for-T "ToOwned")
* [TryFrom<U>](#impl-TryFrom%3CU%3E-for-T "TryFrom<U>")
* [TryInto<U>](#impl-TryInto%3CU%3E-for-T "TryInto<U>")

[In std::alloc](index.html)
---------------------------

[std](../index.html)::[alloc](index.html)

Struct System Copy item path
============================

1.28.0 · [Source](../../src/std/alloc.rs.html#154)

```
pub struct System;
```

Expand description

The default memory allocator provided by the operating system.

This is based on `malloc` on Unix platforms and `HeapAlloc` on Windows,
plus related functions. However, it is not valid to mix use of the backing
system allocator with `System`, as this implementation may include extra
work, such as to serve alignment requests greater than the alignment
provided directly by the backing system allocator.

This type implements the [`GlobalAlloc`](trait.GlobalAlloc.html "trait std::alloc::GlobalAlloc") trait. Currently the default
global allocator is unspecified. Libraries, however, like `cdylib`s and
`staticlib`s are guaranteed to use the [`System`](struct.System.html "struct std::alloc::System") by default and as such
work as if they had this definition:

```
use std::alloc::System;

#[global_allocator]
static A: System = System;

fn main() {
    let a = Box::new(4); // Allocates from the system allocator.
    println!("{a}");
}
```

Note that this does *not* mean you can deallocate allocations from [`Global`](struct.Global.html "struct std::alloc::Global")
with [`System`](struct.System.html "struct std::alloc::System") (or vice-versa), as the [`Global`](struct.Global.html "struct std::alloc::Global") allocator is special in
the compiler. For more details, see the relevant docs about
[`#[global_allocator]`](trait.GlobalAlloc.html#the-global_allocator-attribute "trait std::alloc::GlobalAlloc").

You can also define your own wrapper around `System` if you’d like, such as
keeping track of the number of all bytes allocated (note that due to
optimizations, this may not be accurate):

```
use std::alloc::{System, GlobalAlloc, Layout};
use std::sync::atomic::{AtomicUsize, Ordering::Relaxed};

struct Counter;

static ALLOCATED: AtomicUsize = AtomicUsize::new(0);

unsafe impl GlobalAlloc for Counter {
    unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
        let ret = unsafe { System.alloc(layout) };
        if !ret.is_null() {
            ALLOCATED.fetch_add(layout.size(), Relaxed);
        }
        ret
    }

    unsafe fn dealloc(&self, ptr: *mut u8, layout: Layout) {
        unsafe { System.dealloc(ptr, layout); }
        ALLOCATED.fetch_sub(layout.size(), Relaxed);
    }
}

#[global_allocator]
static A: Counter = Counter;

fn main() {
    println!("allocated bytes before main: {}", ALLOCATED.load(Relaxed));
}
```

It can also be used directly to allocate memory independently of whatever
global allocator has been selected for a Rust program. For example if a Rust
program opts in to using jemalloc as the global allocator, `System` will
still allocate memory using `malloc` and `HeapAlloc`.

Trait Implementations[§](#trait-implementations)
------------------------------------------------

1.100.0 · [Source](../../src/std/alloc.rs.html#228-312)[§](#impl-Allocator-for-System)

### impl [Allocator](trait.Allocator.html "trait std::alloc::Allocator") for [System](struct.System.html "struct std::alloc::System")

[Source](../../src/std/alloc.rs.html#230-232)[§](#method.allocate)

#### fn [allocate](trait.Allocator.html#tymethod.allocate)(&self, layout: [Layout](struct.Layout.html "struct std::alloc::Layout")) -> [Result](../result/enum.Result.html "enum std::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](struct.AllocError.html "struct std::alloc::AllocError")>

Attempts to allocate a block of memory. [Read more](trait.Allocator.html#tymethod.allocate)

[Source](../../src/std/alloc.rs.html#235-237)[§](#method.allocate_zeroed)

#### fn [allocate\_zeroed](trait.Allocator.html#method.allocate_zeroed)(&self, layout: [Layout](struct.Layout.html "struct std::alloc::Layout")) -> [Result](../result/enum.Result.html "enum std::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](struct.AllocError.html "struct std::alloc::AllocError")>

Behaves like `allocate`, but also ensures that the returned memory is zero-initialized. [Read more](trait.Allocator.html#method.allocate_zeroed)

[Source](../../src/std/alloc.rs.html#240-246)[§](#method.deallocate)

#### unsafe fn [deallocate](trait.Allocator.html#tymethod.deallocate)(&self, ptr: [NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[u8](../primitive.u8.html)>, layout: [Layout](struct.Layout.html "struct std::alloc::Layout"))

Deallocates the memory referenced by `ptr`. [Read more](trait.Allocator.html#tymethod.deallocate)

[Source](../../src/std/alloc.rs.html#249-257)[§](#method.grow)

#### unsafe fn [grow](trait.Allocator.html#method.grow)( &self, ptr: [NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[u8](../primitive.u8.html)>, old\_layout: [Layout](struct.Layout.html "struct std::alloc::Layout"), new\_layout: [Layout](struct.Layout.html "struct std::alloc::Layout"), ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](struct.AllocError.html "struct std::alloc::AllocError")>

Attempts to extend the memory block. [Read more](trait.Allocator.html#method.grow)

[Source](../../src/std/alloc.rs.html#260-268)[§](#method.grow_zeroed)

#### unsafe fn [grow\_zeroed](trait.Allocator.html#method.grow_zeroed)( &self, ptr: [NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[u8](../primitive.u8.html)>, old\_layout: [Layout](struct.Layout.html "struct std::alloc::Layout"), new\_layout: [Layout](struct.Layout.html "struct std::alloc::Layout"), ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](struct.AllocError.html "struct std::alloc::AllocError")>

Behaves like `grow`, but also ensures that the new contents are set to zero before being
returned. [Read more](trait.Allocator.html#method.grow_zeroed)

[Source](../../src/std/alloc.rs.html#271-311)[§](#method.shrink)

#### unsafe fn [shrink](trait.Allocator.html#method.shrink)( &self, ptr: [NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[u8](../primitive.u8.html)>, old\_layout: [Layout](struct.Layout.html "struct std::alloc::Layout"), new\_layout: [Layout](struct.Layout.html "struct std::alloc::Layout"), ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](struct.AllocError.html "struct std::alloc::AllocError")>

Attempts to shrink the memory block. [Read more](trait.Allocator.html#method.shrink)

[Source](../../src/std/alloc.rs.html#157)[§](#impl-AllocatorClone-for-System)

### impl [AllocatorClone](trait.AllocatorClone.html "trait std::alloc::AllocatorClone") for [System](struct.System.html "struct std::alloc::System")

1.28.0 (const: [unstable](https://github.com/rust-lang/rust/issues/118304 "Tracking issue for derive_const")) · [Source](../../src/std/alloc.rs.html#153)[§](#impl-Clone-for-System)

### impl [Clone](../clone/trait.Clone.html "trait std::clone::Clone") for [System](struct.System.html "struct std::alloc::System")

[Source](../../src/std/alloc.rs.html#153)[§](#method.clone)

#### fn [clone](../clone/trait.Clone.html#tymethod.clone)(&self) -> Self

Returns a duplicate of the value. [Read more](../clone/trait.Clone.html#tymethod.clone)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/142757 "Tracking issue for const_clone")) · [Source](../../src/core/clone.rs.html#245-247)[§](#method.clone_from)

#### fn [clone\_from](../clone/trait.Clone.html#method.clone_from)(&mut self, source: &Self)

Performs copy-assignment from `source`. [Read more](../clone/trait.Clone.html#method.clone_from)

1.28.0 · [Source](../../src/std/alloc.rs.html#152)[§](#impl-Copy-for-System)

### impl [Copy](../marker/trait.Copy.html "trait std::marker::Copy") for [System](struct.System.html "struct std::alloc::System")

1.28.0 · [Source](../../src/std/alloc.rs.html#152)[§](#impl-Debug-for-System)

### impl [Debug](../fmt/trait.Debug.html "trait std::fmt::Debug") for [System](struct.System.html "struct std::alloc::System")

[Source](../../src/std/alloc.rs.html#152)[§](#method.fmt)

#### fn [fmt](../fmt/trait.Debug.html#tymethod.fmt)(&self, f: &mut [Formatter](../fmt/struct.Formatter.html "struct std::fmt::Formatter")<'\_>) -> [Result](../fmt/type.Result.html "type std::fmt::Result")

Formats the value using the given formatter. [Read more](../fmt/trait.Debug.html#tymethod.fmt)

1.28.0 (const: [unstable](https://github.com/rust-lang/rust/issues/118304 "Tracking issue for derive_const")) · [Source](../../src/std/alloc.rs.html#153)[§](#impl-Default-for-System)

### impl [Default](../default/trait.Default.html "trait std::default::Default") for [System](struct.System.html "struct std::alloc::System")

[Source](../../src/std/alloc.rs.html#153)[§](#method.default)

#### fn [default](../default/trait.Default.html#tymethod.default)() -> Self

Returns the “default value” for a type. [Read more](../default/trait.Default.html#tymethod.default)

[Source](../../src/std/alloc.rs.html#315)[§](#impl-GlobalAllocator-for-System)

### impl [GlobalAllocator](trait.GlobalAllocator.html "trait std::alloc::GlobalAllocator") for [System](struct.System.html "struct std::alloc::System")

[Source](../../src/std/alloc.rs.html#160)[§](#impl-StaticAllocator-for-System)

### impl [StaticAllocator](trait.StaticAllocator.html "trait std::alloc::StaticAllocator") for [System](struct.System.html "struct std::alloc::System")

Auto Trait Implementations[§](#synthetic-implementations)
---------------------------------------------------------

[§](#impl-Freeze-for-System)

### impl [Freeze](../marker/trait.Freeze.html "trait std::marker::Freeze") for [System](struct.System.html "struct std::alloc::System")

[§](#impl-RefUnwindSafe-for-System)

### impl [RefUnwindSafe](../panic/trait.RefUnwindSafe.html "trait std::panic::RefUnwindSafe") for [System](struct.System.html "struct std::alloc::System")

[§](#impl-Send-for-System)

### impl [Send](../marker/trait.Send.html "trait std::marker::Send") for [System](struct.System.html "struct std::alloc::System")

[§](#impl-Sync-for-System)

### impl [Sync](../marker/trait.Sync.html "trait std::marker::Sync") for [System](struct.System.html "struct std::alloc::System")

[§](#impl-Unpin-for-System)

### impl [Unpin](../marker/trait.Unpin.html "trait std::marker::Unpin") for [System](struct.System.html "struct std::alloc::System")

[§](#impl-UnsafeUnpin-for-System)

### impl [UnsafeUnpin](../marker/trait.UnsafeUnpin.html "trait std::marker::UnsafeUnpin") for [System](struct.System.html "struct std::alloc::System")

[§](#impl-UnwindSafe-for-System)

### impl [UnwindSafe](../panic/trait.UnwindSafe.html "trait std::panic::UnwindSafe") for [System](struct.System.html "struct std::alloc::System")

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

[Source](../../src/core/alloc/global.rs.html#352-354)[§](#impl-GlobalAlloc-for-A)

### impl<A> [GlobalAlloc](trait.GlobalAlloc.html "trait std::alloc::GlobalAlloc") for A where A: [GlobalAllocator](trait.GlobalAllocator.html "trait std::alloc::GlobalAllocator") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/core/alloc/global.rs.html#356)[§](#method.alloc)

#### unsafe fn [alloc](trait.GlobalAlloc.html#tymethod.alloc)(&self, layout: [Layout](struct.Layout.html "struct std::alloc::Layout")) -> [\*mut](../primitive.pointer.html) [u8](../primitive.u8.html)

Allocates memory as described by the given `layout`. [Read more](trait.GlobalAlloc.html#tymethod.alloc)

[Source](../../src/core/alloc/global.rs.html#367)[§](#method.dealloc)

#### unsafe fn [dealloc](trait.GlobalAlloc.html#tymethod.dealloc)(&self, ptr: [\*mut](../primitive.pointer.html) [u8](../primitive.u8.html), layout: [Layout](struct.Layout.html "struct std::alloc::Layout"))

Deallocates the block of memory at the given `ptr` pointer with the given `layout`. [Read more](trait.GlobalAlloc.html#tymethod.dealloc)

[Source](../../src/core/alloc/global.rs.html#376)[§](#method.alloc_zeroed)

#### unsafe fn [alloc\_zeroed](trait.GlobalAlloc.html#method.alloc_zeroed)(&self, layout: [Layout](struct.Layout.html "struct std::alloc::Layout")) -> [\*mut](../primitive.pointer.html) [u8](../primitive.u8.html)

Behaves like `alloc`, but also ensures that the contents
are set to zero before being returned. [Read more](trait.GlobalAlloc.html#method.alloc_zeroed)

[Source](../../src/core/alloc/global.rs.html#385)[§](#method.realloc)

#### unsafe fn [realloc](trait.GlobalAlloc.html#method.realloc)( &self, ptr: [\*mut](../primitive.pointer.html) [u8](../primitive.u8.html), layout: [Layout](struct.Layout.html "struct std::alloc::Layout"), new\_size: [usize](../primitive.usize.html), ) -> [\*mut](../primitive.pointer.html) [u8](../primitive.u8.html)

Shrinks or grows a block of memory to the given `new_size` in bytes.
The block is described by the given `ptr` pointer and `layout`. [Read more](trait.GlobalAlloc.html#method.realloc)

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