[Skip to main content](#main-content)

[Allocator](#)
--------------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../core/index.html)

[core](../../core/index.html)1.100.0
------------------------------------

(0ef1bc386 2026-11-09)

[Allocator](#)
--------------

### [Sections](#)

* [Equivalent allocators](#equivalent-allocators "Equivalent allocators")
* [Currently allocated memory](#currently-allocated-memory "Currently allocated memory")
* [Invalidating memory blocks](#invalidating-memory-blocks "Invalidating memory blocks")
* [Memory fitting](#memory-fitting "Memory fitting")
* [Safety](#safety "Safety")

### [Required Methods](#required-methods)

* [allocate](#tymethod.allocate "allocate")
* [deallocate](#tymethod.deallocate "deallocate")

### [Provided Methods](#provided-methods)

* [allocate\_zeroed](#method.allocate_zeroed "allocate_zeroed")
* [grow](#method.grow "grow")
* [grow\_zeroed](#method.grow_zeroed "grow_zeroed")
* [shrink](#method.shrink "shrink")

### [Implementors](#implementors)

[In core::alloc](index.html)
----------------------------

[core](../index.html)::[alloc](index.html)

Trait Allocator Copy item path
==============================

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/79597 "Tracking issue for const_heap")) · [Source](../../src/core/alloc/mod.rs.html#198-469)

```
pub unsafe trait Allocator {
    // Required methods
    fn allocate(&self, layout: Layout) -> Result<NonNull<[u8]>, AllocError>;
    unsafe fn deallocate(&self, ptr: NonNull<u8>, layout: Layout);

    // Provided methods
    fn allocate_zeroed(
        &self,
        layout: Layout,
    ) -> Result<NonNull<[u8]>, AllocError> { ... }
    unsafe fn grow(
        &self,
        ptr: NonNull<u8>,
        old_layout: Layout,
        new_layout: Layout,
    ) -> Result<NonNull<[u8]>, AllocError> { ... }
    unsafe fn grow_zeroed(
        &self,
        ptr: NonNull<u8>,
        old_layout: Layout,
        new_layout: Layout,
    ) -> Result<NonNull<[u8]>, AllocError> { ... }
    unsafe fn shrink(
        &self,
        ptr: NonNull<u8>,
        old_layout: Layout,
        new_layout: Layout,
    ) -> Result<NonNull<[u8]>, AllocError> { ... }
}
```

Expand description

An implementation of `Allocator` can allocate, grow, shrink, and deallocate arbitrary blocks of
data described via [`Layout`](struct.Layout.html "struct core::alloc::Layout").

`Allocator` is mostly designed to be implemented on ZSTs, references, or smart pointers,
but can also be implemented directly on the underlying memory-owning type so long as it
upholds the necessary guarantees. In general, an allocator of the type `MyAlloc([u8; N])`
cannot be soundly created without being pinned or otherwise immovable in order to be
correct.

In contrast to [`GlobalAlloc`](trait.GlobalAlloc.html "trait core::alloc::GlobalAlloc"), `Allocator` allows zero-sized allocations. If an underlying
allocator does not support this (like jemalloc) or responds by returning a null pointer
(such as `libc::malloc`), this must be caught by the implementation.

In order to be usable in a flexible manner while still being sound, implementors of the trait
must uphold very detailed semantics as explained below; the following terms are thus provided
as vocabulary for allocator safety and implementation requirements:

#### [§](#equivalent-allocators)Equivalent allocators

Multiple allocator values can sometimes be interchangeable with each other.
When this is the case, we refer to those allocators as being *equivalent* to
each other.

Users of allocators may assume the following are true of equivalent allocators,
and implementors must ensure these rules are upheld:

* An allocator is equivalent to itself. (Equivalence is reflexive.)
* If an allocator is equivalent to a second allocator, then
  the second allocator is also equivalent to the first. (Equivalence is symmetric.)
* If an allocator is equivalent to a second allocator, and
  the second allocator is equivalent to a third allocator, then
  the first allocator is also equivalent to the third allocator.
  (Equivalence is transitive.)
* Moving, subtyping, unsize-coercing, or trait-upcasting an allocator does not change
  what the allocator is equivalent to.
* Copying or cloning an allocator creates an equivalent one, should the
  [`AllocatorClone`](trait.AllocatorClone.html "trait core::alloc::AllocatorClone") trait be implemented.

Additionally, implementors of `Allocator` may specify additional equivalences
between allocators. It is the responsibility of such implementors to make sure
that equivalent allocators have “compatible” `Allocator` implementations.
In particular, the standard library specifies the following equivalences:

* A reference to an allocator (either `&` or `&mut`) is equivalent to
  the allocator being referenced.
* A `Box`, `Rc`, or `Arc` containing an allocator is equivalent to
  the allocator inside.
* All `Global` allocator instances are equivalent with each other.
* All `System` allocator instances are equivalent with each other.

#### [§](#currently-allocated-memory)Currently allocated memory

Some of the methods require that a memory block is *currently allocated* by some specific allocator.
This means that:

* the starting address for that memory block was previously returned by
  the [`allocate`](trait.Allocator.html#tymethod.allocate "method core::alloc::Allocator::allocate"), [`allocate_zeroed`](trait.Allocator.html#method.allocate_zeroed "method core::alloc::Allocator::allocate_zeroed"), [`grow`](trait.Allocator.html#method.grow "method core::alloc::Allocator::grow"), [`grow_zeroed`](trait.Allocator.html#method.grow_zeroed "method core::alloc::Allocator::grow_zeroed"), or [`shrink`](trait.Allocator.html#method.shrink "method core::alloc::Allocator::shrink") methods,
  called on an allocator that’s equivalent to this specific allocator; and
* the memory block has not subsequently been [*invalidated*](#invalidating-memory-blocks).

#### [§](#invalidating-memory-blocks)Invalidating memory blocks

A memory block that is currently allocated becomes *invalidated* when one
of the following happens:

* The memory block is deallocated. This occurs when the memory block
  is passed as an argument to a [`deallocate`](trait.Allocator.html#tymethod.deallocate "method core::alloc::Allocator::deallocate") call, or when it is passed
  as an argument to a [`grow`](trait.Allocator.html#method.grow "method core::alloc::Allocator::grow"), [`grow_zeroed`](trait.Allocator.html#method.grow_zeroed "method core::alloc::Allocator::grow_zeroed") or [`shrink`](trait.Allocator.html#method.shrink "method core::alloc::Allocator::shrink") call that returns `Ok`.
* For all (equivalent) allocators that this memory block is currently allocated by, at
  least one of the following has occurred:
  + The allocator’s destructor runs.
  + The allocator is mutated through a public or otherwise untrusted API taking `&mut` access.
  + One of the borrow-checker lifetimes in the allocator’s type expires.

Note that these conditions imply that a collection may ensure that
any specific currently allocated memory block won’t be invalidated by:

* not deallocating that memory block,
* owning an allocator that memory block is allocated with, and
* not publicly exposing `&mut` access to that allocator.

Also note that safe public API of an allocator with `&` access is not
allowed to invalidate its memory blocks. Furthermore, unsafe public API
of an allocator with `&` access must document that they invalidate
memory blocks (e.g., by calling `deallocate`) if they do. Therefore,
a collection may safely expose `&` access to its allocator.

Also note that, even in cases where there are other “alive” allocators known
to be equivalent to a given collection’s allocator, most collections still should
not publicly expose `&mut` access to their allocators. The fact that there are
other “alive” allocators would prevent this `&mut` access from invalidating
the collection’s memory block, but public `&mut` access is still likely to
be unsound, since a user could replace the collection’s allocator with
a non-equivalent allocator, causing the collection to deallocate its memory
with the wrong allocator.

#### [§](#memory-fitting)Memory fitting

Some of the methods require that a `layout` *fits* a memory block or vice versa. This means
that the following conditions must hold:

* the memory block must be *currently allocated* by the allocator,
* [`layout.align()`](struct.Layout.html#method.align "method core::alloc::Layout::align") must be the same as the alignment of the layout used to allocate the block, and
* [`layout.size()`](struct.Layout.html#method.size "method core::alloc::Layout::size") must fall in the range `min ..= max`, where:
  + `min` is the size of the layout used to allocate the block, and
  + `max` is the actual size returned from [`allocate`](trait.Allocator.html#tymethod.allocate "method core::alloc::Allocator::allocate"), [`allocate_zeroed`](trait.Allocator.html#method.allocate_zeroed "method core::alloc::Allocator::allocate_zeroed"),
    [`grow`](trait.Allocator.html#method.grow "method core::alloc::Allocator::grow"), [`grow_zeroed`](trait.Allocator.html#method.grow_zeroed "method core::alloc::Allocator::grow_zeroed"), or [`shrink`](trait.Allocator.html#method.shrink "method core::alloc::Allocator::shrink").

[§](#safety)Safety
------------------

Implementors of `Allocator` must ensure that a memory block that
is [*currently allocated*](#currently-allocated-memory) by the allocator points to valid memory
until that memory block is [*invalidated*](#invalidating-memory-blocks). The implementor must also
not violate this invariant of `Allocator` via allocator equivalences
that are in the implementor’s control.

Additionally, any memory block returned by the allocator must
satisfy the allocation invariants described in `core::ptr`.
In particular, if a block has base address `p` and size `n`,
then `p as usize + n <= usize::MAX` must hold. These blocks must also
be wholly disjoint.

This ensures that pointer arithmetic within the allocation
(for example, `ptr.add(len)`) cannot overflow the address space, and
that it is possible to perform nonoverlapping copies between allocations.

None of the allocating or deallocating methods may unwind. This restriction
may be lifted in the future by ensuring unwinding out of an allocating function always
aborts. If an implementor of `Allocator` also has drop glue or directly implements `Drop`,
dropping the allocator must not result in an unwind.

It is undefined behavior for the allocator to read, write, or deallocate any memory that
is currently allocated. This memory is owned by the user; the allocator must not touch it.

Lastly, the methods on this trait must be *correct*; in particular, the layout requested
must be respected, calls must zero out memory if the documentation so requires,
returning an `AllocError` from a reallocating method must indeed ensure that
the old pointer was not invalidated, and de/reallocating calls must accept layouts
in the ranges defined by their documentation.

Required Methods[§](#required-methods)
--------------------------------------

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/79597 "Tracking issue for const_heap")) · [Source](../../src/core/alloc/mod.rs.html#232)

#### fn [allocate](#tymethod.allocate)(&self, layout: [Layout](struct.Layout.html "struct core::alloc::Layout")) -> [Result](../result/enum.Result.html "enum core::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct core::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](struct.AllocError.html "struct core::alloc::AllocError")>

Attempts to allocate a block of memory.

On success, returns a [`NonNull<[u8]>`](../ptr/struct.NonNull.html "struct core::ptr::NonNull") meeting the size and alignment
guarantees of `layout`. The returned block may have a larger size than specified
by `layout.size()`, and may or may not have its contents initialized.

It is recommended that overallocating as per the above is only performed if doing so
is cheap; there is no guarantee that the caller is able to take advantage of the
returned excess. Implementors are free to e.g. provide an alternate method to query
available excess if doing so is expensive and should be left to the caller.

Note that the returned block of memory is considered [*currently allocated*](#currently-allocated-memory)
with this allocator (and equivalent allocators).
Therefore, it is the responsibility of implementors of `Allocator` to make sure that
this block of memory remains valid until it is [*invalidated*](#invalidating-memory-blocks).

##### [§](#errors)Errors

Returning `Err` indicates that either memory is exhausted or `layout` does not meet
allocator’s size or alignment constraints.

Implementations are encouraged to return `Err` on memory exhaustion rather than
aborting, but this is not a strict requirement. (Specifically: it is *legal* to implement
this trait atop an underlying native allocation library that aborts on memory exhaustion.)

Clients wishing to abort computation in response to an allocation error are encouraged to
call the [`handle_alloc_error`](../../alloc/alloc/fn.handle_alloc_error.html) function, rather than directly invoking `panic!` or similar.

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/79597 "Tracking issue for const_heap")) · [Source](../../src/core/alloc/mod.rs.html#274)

#### unsafe fn [deallocate](#tymethod.deallocate)(&self, ptr: [NonNull](../ptr/struct.NonNull.html "struct core::ptr::NonNull")<[u8](../primitive.u8.html)>, layout: [Layout](struct.Layout.html "struct core::alloc::Layout"))

Deallocates the memory referenced by `ptr`.

##### [§](#safety-1)Safety

* `ptr` must denote a block of memory [*currently allocated*](#currently-allocated-memory) via this allocator, and
* `layout` must [*fit*](#memory-fitting) that block of memory.

Note that it is *immediate* language UB for a deallocation or reallocation to
invalidate any outstanding references, smart pointers, etc.; thus, notably, an
allocator that has been moved into its own [*currently allocated*](#currently-allocated-memory) memory may
not have its backing memory be freed, even if the allocator is never used again
afterwards. This is due to the fact that such a deallocation would invalidate the
`&self` reference passed to this method.

Provided Methods[§](#provided-methods)
--------------------------------------

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/79597 "Tracking issue for const_heap")) · [Source](../../src/core/alloc/mod.rs.html#250-255)

#### fn [allocate\_zeroed](#method.allocate_zeroed)(&self, layout: [Layout](struct.Layout.html "struct core::alloc::Layout")) -> [Result](../result/enum.Result.html "enum core::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct core::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](struct.AllocError.html "struct core::alloc::AllocError")>

Behaves like `allocate`, but also ensures that the returned memory is zero-initialized.

##### [§](#errors-1)Errors

Returning `Err` indicates that either memory is exhausted or `layout` does not meet
allocator’s size or alignment constraints.

Implementations are encouraged to return `Err` on memory exhaustion rather than
aborting, but this is not a strict requirement. (Specifically: it is *legal* to implement
this trait atop an underlying native allocation library that aborts on memory exhaustion.)

Clients wishing to abort computation in response to an allocation error are encouraged to
call the [`handle_alloc_error`](../../alloc/alloc/fn.handle_alloc_error.html) function, rather than directly invoking `panic!` or similar.

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/79597 "Tracking issue for const_heap")) · [Source](../../src/core/alloc/mod.rs.html#316-340)

#### unsafe fn [grow](#method.grow)( &self, ptr: [NonNull](../ptr/struct.NonNull.html "struct core::ptr::NonNull")<[u8](../primitive.u8.html)>, old\_layout: [Layout](struct.Layout.html "struct core::alloc::Layout"), new\_layout: [Layout](struct.Layout.html "struct core::alloc::Layout"), ) -> [Result](../result/enum.Result.html "enum core::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct core::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](struct.AllocError.html "struct core::alloc::AllocError")>

Attempts to extend the memory block.

Returns a new [`NonNull<[u8]>`](../ptr/struct.NonNull.html "struct core::ptr::NonNull") containing a pointer and the actual size of the allocated
memory. The pointer is suitable for holding data described by `new_layout`. To accomplish
this, the allocator may extend the allocation referenced by `ptr` to fit the new layout.

If this returns `Ok`, then the memory block referenced by `ptr` has been [*invalidated*](#invalidating-memory-blocks).
The old `ptr` must not be used to access the memory, even if the allocation was grown in-place.
The newly returned pointer is the only valid pointer for accessing this memory now.
All bytes past `old_layout.size()` should be assumed to be uninitialised.

If this method returns `Err`, then the memory block has not been *invalidated*,
and the contents of the memory block are unaltered.

##### [§](#safety-2)Safety

* `ptr` must denote a block of memory [*currently allocated*](#currently-allocated-memory) via this allocator.
* `old_layout` must [*fit*](#memory-fitting) that block of memory (The `new_layout` argument need not fit it.).
* `new_layout.size()` must be greater than or equal to `old_layout.size()`.

Note that `new_layout.align()` need not be the same as `old_layout.align()`.

##### [§](#errors-2)Errors

Returns `Err` if the new layout does not meet the allocator’s size and alignment
constraints of the allocator, or if growing otherwise fails.

Implementations are encouraged to return `Err` on memory exhaustion rather than
aborting, but this is not a strict requirement. (Specifically: it is *legal* to implement
this trait atop an underlying native allocation library that aborts on memory exhaustion.)

Clients wishing to abort computation in response to an allocation error are encouraged to
call the [`handle_alloc_error`](../../alloc/alloc/fn.handle_alloc_error.html) function, rather than directly invoking `panic!` or similar.

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/79597 "Tracking issue for const_heap")) · [Source](../../src/core/alloc/mod.rs.html#377-401)

#### unsafe fn [grow\_zeroed](#method.grow_zeroed)( &self, ptr: [NonNull](../ptr/struct.NonNull.html "struct core::ptr::NonNull")<[u8](../primitive.u8.html)>, old\_layout: [Layout](struct.Layout.html "struct core::alloc::Layout"), new\_layout: [Layout](struct.Layout.html "struct core::alloc::Layout"), ) -> [Result](../result/enum.Result.html "enum core::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct core::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](struct.AllocError.html "struct core::alloc::AllocError")>

Behaves like `grow`, but also ensures that the new contents are set to zero before being
returned.

The memory block will contain the following contents after a successful call to
`grow_zeroed`:

* Bytes `0..old_layout.size()` are preserved from the original allocation.
* Bytes `old_layout.size()..new_size` are zeroed. `new_size` refers to the size
  of the memory block returned by the `grow_zeroed` call, which may be larger than
  `new_layout.size()`.

##### [§](#safety-3)Safety

* `ptr` must denote a block of memory [*currently allocated*](#currently-allocated-memory) via this allocator.
* `old_layout` must [*fit*](#memory-fitting) that block of memory (The `new_layout` argument need not fit it.).
* `new_layout.size()` must be greater than or equal to `old_layout.size()`.

Note that `new_layout.align()` need not be the same as `old_layout.align()`.

##### [§](#errors-3)Errors

Returns `Err` if the new layout does not meet the allocator’s size and alignment
constraints of the allocator, or if growing otherwise fails.

Implementations are encouraged to return `Err` on memory exhaustion rather than
aborting, but this is not a strict requirement. (Specifically: it is *legal* to implement
this trait atop an underlying native allocation library that aborts on memory exhaustion.)

Clients wishing to abort computation in response to an allocation error are encouraged to
call the [`handle_alloc_error`](../../alloc/alloc/fn.handle_alloc_error.html) function, rather than directly invoking `panic!` or similar.

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/79597 "Tracking issue for const_heap")) · [Source](../../src/core/alloc/mod.rs.html#444-468)

#### unsafe fn [shrink](#method.shrink)( &self, ptr: [NonNull](../ptr/struct.NonNull.html "struct core::ptr::NonNull")<[u8](../primitive.u8.html)>, old\_layout: [Layout](struct.Layout.html "struct core::alloc::Layout"), new\_layout: [Layout](struct.Layout.html "struct core::alloc::Layout"), ) -> [Result](../result/enum.Result.html "enum core::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct core::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](struct.AllocError.html "struct core::alloc::AllocError")>

Attempts to shrink the memory block.

Returns a new [`NonNull<[u8]>`](../ptr/struct.NonNull.html "struct core::ptr::NonNull") containing a pointer and the actual size of the allocated
memory. The pointer is suitable for holding data described by `new_layout`. To accomplish
this, the allocator may shrink the allocation referenced by `ptr` to fit the new layout.

If this returns `Ok`, then the memory block referenced by `ptr` has been [*invalidated*](#invalidating-memory-blocks).
The old `ptr` must not be used to access the memory, even if the allocation was shrunk in-place.
The newly returned pointer is the only valid pointer for accessing this memory now.
All bytes past `new_layout.size()` should be assumed to be uninitialised.

If this method returns `Err`, then the memory block has not been *invalidated*,
and the contents of the memory block are unaltered.

##### [§](#safety-4)Safety

* `ptr` must denote a block of memory [*currently allocated*](#currently-allocated-memory) via this allocator.
* `old_layout` must [*fit*](#memory-fitting) that block of memory (The `new_layout` argument need not fit it.).
* `new_layout.size()` must be smaller than or equal to `old_layout.size()`.

Note that `new_layout.align()` need not be the same as `old_layout.align()`.

##### [§](#errors-4)Errors

Returns `Err` if the new layout does not meet the allocator’s size and alignment
constraints of the allocator, or if shrinking otherwise fails.

Implementations are encouraged to return `Err` on memory exhaustion rather than
aborting, but this is not a strict requirement. (Specifically: it is *legal* to implement
this trait atop an underlying native allocation library that aborts on memory exhaustion.)

Clients wishing to abort computation in response to an allocation error are encouraged to
call the [`handle_alloc_error`](../../alloc/alloc/fn.handle_alloc_error.html) function, rather than directly invoking `panic!` or similar.

Dyn Compatibility[§](#dyn-compatibility)
----------------------------------------

This trait **is** [dyn compatible](https://doc.rust-lang.org/1.100.0/reference/items/traits.html#dyn-compatibility).

*In older versions of Rust, dyn compatibility was called "object safety".*

Implementors[§](#implementors)
------------------------------

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/79597 "Tracking issue for const_heap")) · [Source](../../src/core/alloc/mod.rs.html#579-631)[§](#impl-Allocator-for-%26A)

### impl<A> [Allocator](trait.Allocator.html "trait core::alloc::Allocator") for [&A](../primitive.reference.html) where A: [Allocator](trait.Allocator.html "trait core::alloc::Allocator") + ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized"),

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/79597 "Tracking issue for const_heap")) · [Source](../../src/core/alloc/mod.rs.html#635-687)[§](#impl-Allocator-for-%26mut+A)

### impl<A> [Allocator](trait.Allocator.html "trait core::alloc::Allocator") for [&mut A](../primitive.reference.html) where A: [Allocator](trait.Allocator.html "trait core::alloc::Allocator") + ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized"),

[Source](../../src/core/alloc/mod.rs.html#692-744)[§](#impl-Allocator-for-Pin%3CP%3E)

### impl<P> [Allocator](trait.Allocator.html "trait core::alloc::Allocator") for [Pin](../pin/struct.Pin.html "struct core::pin::Pin")<P> where P: [Deref](../ops/trait.Deref.html "trait core::ops::Deref")<Target: [Allocator](trait.Allocator.html "trait core::alloc::Allocator")> + [PinSafePointer](../pin/trait.PinSafePointer.html "trait core::pin::PinSafePointer"),