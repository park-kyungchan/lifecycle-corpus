[Skip to main content](#main-content)

[Module mem](#)
---------------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../core/index.html)

[core](../../core/index.html)1.100.0
------------------------------------

(0ef1bc386 2026-11-09)

[Module mem](#)
---------------

### [Module Items](#modules)

* [Modules](#modules "Modules")
* [Macros](#macros "Macros")
* [Structs](#structs "Structs")
* [Traits](#traits "Traits")
* [Functions](#functions "Functions")
* [Unions](#unions "Unions")

[In crate core](../index.html)
------------------------------

[core](../index.html)

Module mem Copy item path
=========================

1.6.0 · [Source](../../src/core/mem/mod.rs.html#1-1729)

Expand description

Basic functions for dealing with memory, values, and types.

The contents of this module can be seen as belonging to a few families:

* [`drop`](fn.drop.html "fn core::mem::drop"), [`replace`](fn.replace.html "fn core::mem::replace"), [`swap`](fn.swap.html "fn core::mem::swap"), and [`take`](fn.take.html "fn core::mem::take")
  are safe functions for moving values in particular ways.
  They are useful in everyday Rust code.
* [`size_of`](fn.size_of.html "fn core::mem::size_of"), [`size_of_val`](fn.size_of_val.html "fn core::mem::size_of_val"), [`align_of`](fn.align_of.html "fn core::mem::align_of"), [`align_of_val`](fn.align_of_val.html "fn core::mem::align_of_val"), and [`offset_of`](macro.offset_of.html "macro core::mem::offset_of")
  give information about the representation of values in memory.
* [`discriminant`](fn.discriminant.html "fn core::mem::discriminant")
  allows comparing the variants of [`enum`](../../std/keyword.enum.html) values while ignoring their fields.
* [`forget`](fn.forget.html "fn core::mem::forget") and [`ManuallyDrop`](struct.ManuallyDrop.html "struct core::mem::ManuallyDrop")
  prevent destructors from running, which is used in certain kinds of ownership transfer.
  [`needs_drop`](fn.needs_drop.html "fn core::mem::needs_drop")
  tells you whether a type’s destructor even does anything.
* [`transmute`](fn.transmute.html "fn core::mem::transmute"), [`transmute_copy`](fn.transmute_copy.html "fn core::mem::transmute_copy"), and [`MaybeUninit`](union.MaybeUninit.html "union core::mem::MaybeUninit")
  convert and construct values in [`unsafe`](../../std/keyword.unsafe.html) ways.

See also the [`alloc`](../../std/alloc/index.html) and [`ptr`](../ptr/index.html "mod core::ptr") modules for more primitive operations on memory.

Modules[§](#modules)
--------------------

[type\_info](type_info/index.html "mod core::mem::type_info")Experimental
:   MVP for exposing compile-time information about types in a
    runtime or const-eval processable way.

Macros[§](#macros)
------------------

[offset\_of](macro.offset_of.html "macro core::mem::offset_of")
:   Expands to the offset in bytes of a field from the beginning of the given type.

Structs[§](#structs)
--------------------

[Discriminant](struct.Discriminant.html "struct core::mem::Discriminant")
:   Opaque type representing the discriminant of an enum.

[DropGuard](struct.DropGuard.html "struct core::mem::DropGuard")
:   Wrap a value and run a closure when dropped.

[ManuallyDrop](struct.ManuallyDrop.html "struct core::mem::ManuallyDrop")
:   A wrapper to inhibit the compiler from automatically calling `T`’s
    destructor. This wrapper is 0-cost.

[Alignment](struct.Alignment.html "struct core::mem::Alignment")Experimental
:   A type storing a `usize` which is a power of two, and thus
    represents a possible alignment in the Rust abstract machine.

[Assume](struct.Assume.html "struct core::mem::Assume")Experimental
:   Configurable proof assumptions of [`TransmuteFrom`](trait.TransmuteFrom.html "trait core::mem::TransmuteFrom").

[MaybeDangling](struct.MaybeDangling.html "struct core::mem::MaybeDangling")Experimental
:   Allows wrapped [references](../primitive.reference.html "primitive reference") and [boxes](../../std/boxed/struct.Box.html) to dangle.

Traits[§](#traits)
------------------

[TransmuteFrom](trait.TransmuteFrom.html "trait core::mem::TransmuteFrom")Experimental
:   Marks that `Src` is transmutable into `Self`.

Functions[§](#functions)
------------------------

[align\_of](fn.align_of.html "fn core::mem::align_of")
:   Returns the [ABI](https://en.wikipedia.org/wiki/Application_binary_interface)-required minimum alignment of a type, in bytes.

[align\_of\_val](fn.align_of_val.html "fn core::mem::align_of_val")
:   Returns the [ABI](https://en.wikipedia.org/wiki/Application_binary_interface)-required minimum alignment of the type of the value that `val` points to, in
    bytes.

[align\_of\_val\_raw](fn.align_of_val_raw.html "fn core::mem::align_of_val_raw")⚠
:   Returns the [ABI](https://en.wikipedia.org/wiki/Application_binary_interface)-required minimum alignment of the type of the value that `val` points to, in
    bytes.

[conjure\_zst](fn.conjure_zst.html "fn core::mem::conjure_zst")⚠
:   Create a fresh instance of the inhabited ZST type `T`.

[discriminant](fn.discriminant.html "fn core::mem::discriminant")
:   Returns a value uniquely identifying the enum variant in `v`.

[drop](fn.drop.html "fn core::mem::drop")
:   Disposes of a value.

[forget](fn.forget.html "fn core::mem::forget")
:   Takes ownership and “forgets” about the value **without running its destructor**.

[min\_align\_of](fn.min_align_of.html "fn core::mem::min_align_of")Deprecated
:   Returns the [ABI](https://en.wikipedia.org/wiki/Application_binary_interface)-required minimum alignment of a type in bytes.

[min\_align\_of\_val](fn.min_align_of_val.html "fn core::mem::min_align_of_val")Deprecated
:   Returns the [ABI](https://en.wikipedia.org/wiki/Application_binary_interface)-required minimum alignment of the type of the value that `val` points to in
    bytes.

[needs\_drop](fn.needs_drop.html "fn core::mem::needs_drop")
:   Returns `true` if dropping values of type `T` matters.

[replace](fn.replace.html "fn core::mem::replace")
:   Moves `src` into the referenced `dest`, returning the previous `dest` value.

[size\_of](fn.size_of.html "fn core::mem::size_of")
:   Returns the size of a type in bytes.

[size\_of\_val](fn.size_of_val.html "fn core::mem::size_of_val")
:   Returns the size of the pointed-to value in bytes.

[size\_of\_val\_raw](fn.size_of_val_raw.html "fn core::mem::size_of_val_raw")⚠
:   Returns the size of the pointed-to value in bytes.

[swap](fn.swap.html "fn core::mem::swap")
:   Swaps the values at two mutable locations, without deinitializing either one.

[take](fn.take.html "fn core::mem::take")
:   Replaces `dest` with the default value of `T`, returning the previous `dest` value.

[transmute](fn.transmute.html "fn core::mem::transmute")⚠
:   Reinterprets the bits of a value of one type as another type.

[transmute\_copy](fn.transmute_copy.html "fn core::mem::transmute_copy")⚠
:   Interprets `src` as having type `&Dst`, and then reads `src` without moving
    the contained value.

[uninitialized](fn.uninitialized.html "fn core::mem::uninitialized")⚠Deprecated
:   Bypasses Rust’s normal memory-initialization checks by pretending to
    produce a value of type `T`, while doing nothing at all.

[zeroed](fn.zeroed.html "fn core::mem::zeroed")⚠
:   Returns the value of type `T` represented by the all-zero byte-pattern.

[copy](fn.copy.html "fn core::mem::copy")Experimental
:   Bitwise-copies a value.

[forget\_unsized](fn.forget_unsized.html "fn core::mem::forget_unsized")Experimental
:   Like [`forget`](fn.forget.html "fn core::mem::forget"), but also accepts unsized values.

[transmute\_neo](fn.transmute_neo.html "fn core::mem::transmute_neo")⚠Experimental
:   New version of `transmute`, exposed under this name so it can be iterated upon
    without risking breakage to uses of “real” transmute.

[transmute\_prefix](fn.transmute_prefix.html "fn core::mem::transmute_prefix")⚠Experimental
:   Like [`transmute`](fn.transmute.html "fn core::mem::transmute"), but only initializes the “common prefix” of the first
    `min(size_of::<Src>(), size_of::<Dst>())` bytes of the destination from the
    corresponding bytes of the source.

[variant\_count](fn.variant_count.html "fn core::mem::variant_count")Experimental
:   Returns the number of variants in the enum type `T`.

Unions[§](#unions)
------------------

[MaybeUninit](union.MaybeUninit.html "union core::mem::MaybeUninit")
:   A wrapper type to construct uninitialized instances of `T`.