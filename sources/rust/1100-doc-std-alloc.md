[Skip to main content](#main-content)

[Module alloc](#)
-----------------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../std/index.html)

[std](../../std/index.html)1.100.0
----------------------------------

(0ef1bc386 2026-11-09)

[Module alloc](#)
-----------------

### [Sections](#)

* [The `#[global_allocator]` attribute](#the-global_allocator-attribute "The `#[global_allocator]` attribute")

### [Module Items](#structs)

* [Structs](#structs "Structs")
* [Traits](#traits "Traits")
* [Functions](#functions "Functions")
* [Type Aliases](#types "Type Aliases")

[In crate std](../index.html)
-----------------------------

[std](../index.html)

Module alloc Copy item path
===========================

1.28.0 · [Source](../../src/std/alloc.rs.html#1-514)

Expand description

Memory allocation APIs.

In a given program, the standard library has one “global” memory allocator
that is used for example by `Box<T>` and `Vec<T>`.

Currently the default global allocator is unspecified. Libraries, however,
like `cdylib`s and `staticlib`s are guaranteed to use the [`System`](struct.System.html "struct std::alloc::System") by
default.

[§](#the-global_allocator-attribute)The `#[global_allocator]` attribute
-----------------------------------------------------------------------

This attribute allows configuring the choice of global allocator.
You can use this to implement a completely custom global allocator
to route all[1](#fn1) default allocation requests to a custom object.

```
use std::alloc::{GlobalAlloc, System, Layout};

struct MyAllocator;

unsafe impl GlobalAlloc for MyAllocator {
    unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
        unsafe { System.alloc(layout) }
    }

    unsafe fn dealloc(&self, ptr: *mut u8, layout: Layout) {
        unsafe { System.dealloc(ptr, layout) }
    }
}

#[global_allocator]
static GLOBAL: MyAllocator = MyAllocator;

fn main() {
    // This `Vec` will allocate memory through `GLOBAL` above
    let mut v = Vec::new();
    v.push(1);
}
```

The attribute is used on a `static` item whose type implements the
[`GlobalAlloc`](trait.GlobalAlloc.html "trait std::alloc::GlobalAlloc") trait. This type can be provided by an external library:

[ⓘ](# "This example is not tested")

```
use jemallocator::Jemalloc;

#[global_allocator]
static GLOBAL: Jemalloc = Jemalloc;

fn main() {}
```

The `#[global_allocator]` can only be used once in a crate
or its recursive dependencies.

The global allocator is invoked via the functions in this module
([`alloc`](fn.alloc.html "fn std::alloc::alloc"), [`alloc_zeroed`](fn.alloc_zeroed.html "fn std::alloc::alloc_zeroed"), [`dealloc`](fn.dealloc.html "fn std::alloc::dealloc"), [`realloc`](fn.realloc.html "fn std::alloc::realloc")). Note, however,
that invoking those functions is *not* equivalent to directly invoking the underlying methods on
the declared global allocator! See the documentation of those functions for details.

---

1. Note that the Rust standard library internals may still
   directly call [`System`](struct.System.html "struct std::alloc::System") when necessary (for example for the runtime
   support typically required to implement a global allocator, see [re-entrance](trait.GlobalAlloc.html#re-entrance) on [`GlobalAlloc`](trait.GlobalAlloc.html "trait std::alloc::GlobalAlloc")
   for more details). [↩](#fnref1)

Structs[§](#structs)
--------------------

[AllocError](struct.AllocError.html "struct std::alloc::AllocError")
:   The `AllocError` error indicates an allocation failure
    that may be due to resource exhaustion or to
    something wrong when combining the given input arguments with this
    allocator.

[Global](struct.Global.html "struct std::alloc::Global")
:   A wrapper for the global allocator.

[Layout](struct.Layout.html "struct std::alloc::Layout")
:   Layout of a block of memory.

[LayoutError](struct.LayoutError.html "struct std::alloc::LayoutError")
:   The `LayoutError` is returned when the parameters given
    to `Layout::from_size_align`
    or some other `Layout` constructor
    do not satisfy its documented constraints.

[System](struct.System.html "struct std::alloc::System")
:   The default memory allocator provided by the operating system.

Traits[§](#traits)
------------------

[Allocator](trait.Allocator.html "trait std::alloc::Allocator")
:   An implementation of `Allocator` can allocate, grow, shrink, and deallocate arbitrary blocks of
    data described via [`Layout`](struct.Layout.html "struct std::alloc::Layout").

[GlobalAlloc](trait.GlobalAlloc.html "trait std::alloc::GlobalAlloc")
:   A memory allocator that can be registered as the standard library’s default
    through the `#[global_allocator]` attribute.

[AllocatorClone](trait.AllocatorClone.html "trait std::alloc::AllocatorClone")Experimental
:   Marks a type’s [`Clone`](../clone/trait.Clone.html "trait std::clone::Clone") implementation as sound with regard to [`Allocator`](trait.Allocator.html "trait std::alloc::Allocator") equivalence.
    Implementors must ensure that, upon cloning, the two allocators are equivalent
    (i.e. it is possible to free memory with one that was allocated with the other).
    Further, mutable accesses such as moving or dropping the allocator must not invalidate
    its currently allocated blocks at least so long as clones exist.

[GlobalAllocator](trait.GlobalAllocator.html "trait std::alloc::GlobalAllocator")Experimental
:   An [`Allocator`](trait.Allocator.html "trait std::alloc::Allocator") that can be registered as the standard library’s default
    through the `#[global_allocator]` attribute.

[StaticAllocator](trait.StaticAllocator.html "trait std::alloc::StaticAllocator")Experimental
:   Marks that an allocator and its supertypes will never invalidate currently allocated
    memory unless explicitly deallocated via a call to a deallocating method, even if
    dropped or if the allocator’s lifetime expires.

Functions[§](#functions)
------------------------

[alloc](fn.alloc.html "fn std::alloc::alloc")⚠
:   Allocates memory with the global allocator.

[alloc\_zeroed](fn.alloc_zeroed.html "fn std::alloc::alloc_zeroed")⚠
:   Allocates zero-initialized memory with the global allocator.

[dealloc](fn.dealloc.html "fn std::alloc::dealloc")⚠
:   Deallocates memory with the global allocator.

[handle\_alloc\_error](fn.handle_alloc_error.html "fn std::alloc::handle_alloc_error")
:   Signals a memory allocation error.

[realloc](fn.realloc.html "fn std::alloc::realloc")⚠
:   Reallocates memory with the global allocator.

[set\_alloc\_error\_hook](fn.set_alloc_error_hook.html "fn std::alloc::set_alloc_error_hook")Experimental
:   Registers a custom allocation error hook, replacing any that was previously registered.

[take\_alloc\_error\_hook](fn.take_alloc_error_hook.html "fn std::alloc::take_alloc_error_hook")Experimental
:   Unregisters the current allocation error hook, returning it.

Type Aliases[§](#types)
-----------------------

[LayoutErr](type.LayoutErr.html "type std::alloc::LayoutErr")Deprecated