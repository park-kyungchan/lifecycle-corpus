[Skip to main content](#main-content)

[Module alloc](#)
-----------------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../core/index.html)

[core](../../core/index.html)1.100.0
------------------------------------

(0ef1bc386 2026-11-09)

[Module alloc](#)
-----------------

### [Module Items](#structs)

* [Structs](#structs "Structs")
* [Traits](#traits "Traits")
* [Type Aliases](#types "Type Aliases")

[In crate core](../index.html)
------------------------------

[core](../index.html)

Module alloc Copy item path
===========================

1.28.0 · [Source](../../src/core/alloc/mod.rs.html#1-755)

Expand description

Memory allocation APIs

Structs[§](#structs)
--------------------

[AllocError](struct.AllocError.html "struct core::alloc::AllocError")
:   The `AllocError` error indicates an allocation failure
    that may be due to resource exhaustion or to
    something wrong when combining the given input arguments with this
    allocator.

[Layout](struct.Layout.html "struct core::alloc::Layout")
:   Layout of a block of memory.

[LayoutError](struct.LayoutError.html "struct core::alloc::LayoutError")
:   The `LayoutError` is returned when the parameters given
    to `Layout::from_size_align`
    or some other `Layout` constructor
    do not satisfy its documented constraints.

Traits[§](#traits)
------------------

[Allocator](trait.Allocator.html "trait core::alloc::Allocator")
:   An implementation of `Allocator` can allocate, grow, shrink, and deallocate arbitrary blocks of
    data described via [`Layout`](struct.Layout.html "struct core::alloc::Layout").

[GlobalAlloc](trait.GlobalAlloc.html "trait core::alloc::GlobalAlloc")
:   A memory allocator that can be registered as the standard library’s default
    through the `#[global_allocator]` attribute.

[AllocatorClone](trait.AllocatorClone.html "trait core::alloc::AllocatorClone")Experimental
:   Marks a type’s [`Clone`](../clone/trait.Clone.html "trait core::clone::Clone") implementation as sound with regard to [`Allocator`](trait.Allocator.html "trait core::alloc::Allocator") equivalence.
    Implementors must ensure that, upon cloning, the two allocators are equivalent
    (i.e. it is possible to free memory with one that was allocated with the other).
    Further, mutable accesses such as moving or dropping the allocator must not invalidate
    its currently allocated blocks at least so long as clones exist.

[GlobalAllocator](trait.GlobalAllocator.html "trait core::alloc::GlobalAllocator")Experimental
:   An [`Allocator`](trait.Allocator.html "trait core::alloc::Allocator") that can be registered as the standard library’s default
    through the `#[global_allocator]` attribute.

[StaticAllocator](trait.StaticAllocator.html "trait core::alloc::StaticAllocator")Experimental
:   Marks that an allocator and its supertypes will never invalidate currently allocated
    memory unless explicitly deallocated via a call to a deallocating method, even if
    dropped or if the allocator’s lifetime expires.

Type Aliases[§](#types)
-----------------------

[LayoutErr](type.LayoutErr.html "type core::alloc::LayoutErr")Deprecated