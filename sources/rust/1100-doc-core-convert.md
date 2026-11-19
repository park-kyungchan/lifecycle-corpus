[Skip to main content](#main-content)

[Module convert](#)
-------------------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../core/index.html)

[core](../../core/index.html)1.100.0
------------------------------------

(0ef1bc386 2026-11-09)

[Module convert](#)
-------------------

### [Sections](#)

* [Generic Implementations](#generic-implementations "Generic Implementations")

### [Module Items](#traits)

* [Traits](#traits "Traits")
* [Functions](#functions "Functions")
* [Type Aliases](#types "Type Aliases")

[In crate core](../index.html)
------------------------------

[core](../index.html)

Module convert Copy item path
=============================

1.6.0 · [Source](../../src/core/convert/mod.rs.html#1-915)

Expand description

Traits for conversions between types.

The traits in this module provide a way to convert from one type to another type.
Each trait serves a different purpose:

* Implement the [`AsRef`](trait.AsRef.html "trait core::convert::AsRef") trait for cheap reference-to-reference conversions
* Implement the [`AsMut`](trait.AsMut.html "trait core::convert::AsMut") trait for cheap mutable-to-mutable conversions
* Implement the [`From`](trait.From.html "trait core::convert::From") trait for consuming value-to-value conversions that cannot fail. This
  automatically provides an implementation of [`Into`](trait.Into.html "trait core::convert::Into")
* Implement the [`TryFrom`](trait.TryFrom.html "trait core::convert::TryFrom") trait for consuming value-to-value conversions that can fail. This
  automatically provides an implementation of [`TryInto`](trait.TryInto.html "trait core::convert::TryInto")

The traits in this module are often used as trait bounds for generic functions such that
arguments of multiple types are supported. See the documentation of each trait for examples.

As a library author, you should always prefer implementing [`From<T>`](trait.From.html "trait core::convert::From") or
[`TryFrom<T>`](trait.TryFrom.html "trait core::convert::TryFrom") rather than [`Into<U>`](trait.Into.html "trait core::convert::Into") or [`TryInto<U>`](trait.TryInto.html "trait core::convert::TryInto"),
as [`From`](trait.From.html "trait core::convert::From") and [`TryFrom`](trait.TryFrom.html "trait core::convert::TryFrom") provide greater flexibility and offer
equivalent [`Into`](trait.Into.html "trait core::convert::Into") or [`TryInto`](trait.TryInto.html "trait core::convert::TryInto") implementations for free, thanks to a
blanket implementation in the standard library. In versions of Rust prior to Rust 1.41,
it was sometimes necessary to implement [`Into`](trait.Into.html "trait core::convert::Into") or [`TryInto`](trait.TryInto.html "trait core::convert::TryInto") directly when converting to a
type outside the current crate.

[§](#generic-implementations)Generic Implementations
----------------------------------------------------

* [`AsRef`](trait.AsRef.html "trait core::convert::AsRef") and [`AsMut`](trait.AsMut.html "trait core::convert::AsMut") auto-dereference if the inner type is a reference
  (but not generally for all [dereferenceable types](../ops/trait.Deref.html "trait core::ops::Deref"))
* [`From`](trait.From.html "trait core::convert::From")`<U> for T` implies [`Into`](trait.Into.html "trait core::convert::Into")`<T> for U`
* [`TryFrom`](trait.TryFrom.html "trait core::convert::TryFrom")`<U> for T` implies [`TryInto`](trait.TryInto.html "trait core::convert::TryInto")`<T> for U`
* [`From`](trait.From.html "trait core::convert::From") and [`Into`](trait.Into.html "trait core::convert::Into") are reflexive, which means that all types can
  `into` themselves and `from` themselves

See each trait for usage examples.

Traits[§](#traits)
------------------

[AsMut](trait.AsMut.html "trait core::convert::AsMut")
:   Used to do a cheap mutable-to-mutable reference conversion.

[AsRef](trait.AsRef.html "trait core::convert::AsRef")
:   Used to do a cheap reference-to-reference conversion.

[From](trait.From.html "trait core::convert::From")
:   Used to do value-to-value conversions while consuming the input value. It is the reciprocal of
    [`Into`](trait.Into.html "trait core::convert::Into").

[Into](trait.Into.html "trait core::convert::Into")
:   A value-to-value conversion that consumes the input value. The
    opposite of [`From`](trait.From.html "trait core::convert::From").

[TryFrom](trait.TryFrom.html "trait core::convert::TryFrom")
:   Simple and safe type conversions that may fail in a controlled
    way under some circumstances. It is the reciprocal of [`TryInto`](trait.TryInto.html "trait core::convert::TryInto").

[TryInto](trait.TryInto.html "trait core::convert::TryInto")
:   An attempted conversion that consumes `self`, which may or may not be
    expensive.

[BoundedCastFromInt](trait.BoundedCastFromInt.html "trait core::convert::BoundedCastFromInt")Experimental
:   Conversion between integers, wrapping around or saturating at the target type’s boundaries.

[CheckedCastFromInt](trait.CheckedCastFromInt.html "trait core::convert::CheckedCastFromInt")Experimental
:   Fallible conversion between integers.

[FloatToFloat](trait.FloatToFloat.html "trait core::convert::FloatToFloat")Experimental
:   Supporting trait for the inherent `cast` method converting between float types.
    Typically doesn’t need to be used directly.

[FloatToInt](trait.FloatToInt.html "trait core::convert::FloatToInt")Experimental
:   Supporting trait for inherent methods of `f32` and `f64` such as `to_int_unchecked`.
    Typically doesn’t need to be used directly.

Functions[§](#functions)
------------------------

[identity](fn.identity.html "fn core::convert::identity")
:   The identity function.

Type Aliases[§](#types)
-----------------------

[Infallible](type.Infallible.html "type core::convert::Infallible")
:   The error type for errors that can never happen.