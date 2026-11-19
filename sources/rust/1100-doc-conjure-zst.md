[Skip to main content](#main-content)

[conjure\_zst](#)
-----------------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../core/index.html)

[core](../../core/index.html)1.100.0
------------------------------------

(0ef1bc386 2026-11-09)

[conjure\_zst](#)
-----------------

### [Sections](#)

* [Panics](#panics "Panics")
* [Safety](#safety "Safety")
* [Examples](#examples "Examples")

[In core::mem](index.html)
--------------------------

[core](../index.html)::[mem](index.html)

Function conjure\_zst Copy item path
====================================

1.100.0 (const: 1.100.0) · [Source](../../src/core/mem/mod.rs.html#1714-1729)

```
pub const unsafe fn conjure_zst<T>() -> T
```

Expand description

Create a fresh instance of the inhabited ZST type `T`.

Prefer this to [`zeroed`](fn.zeroed.html "fn core::mem::zeroed") or [`uninitialized`](fn.uninitialized.html "fn core::mem::uninitialized") or [`transmute_copy`](fn.transmute_copy.html "fn core::mem::transmute_copy")
in places where you know that `T` is zero-sized, but don’t have a bound
(such as [`Default`](../default/trait.Default.html "trait core::default::Default")) that would allow you to instantiate it using safe code.

If you’re not sure whether `T` is an inhabited ZST, then you should be
using [`MaybeUninit`](union.MaybeUninit.html "union core::mem::MaybeUninit"), not this function.

[§](#panics)Panics
------------------

If `size_of::<T>() != 0`.

[§](#safety)Safety
------------------

* `T` must be *[inhabited](https://doc.rust-lang.org/reference/glossary.html#inhabited)*, i.e. possible to construct. This means that types
  like zero-variant enums and [`!`](../primitive.never.html "primitive never") are unsound to conjure.
* You must use the value only in ways which do not violate any *safety*
  invariants of the type.

While it’s easy to create a *valid* instance of an inhabited ZST, since having
no bits in its representation means there’s only one possible value, that
doesn’t mean that it’s always *sound* to do so.

For example, a library could design zero-sized tokens that are `!Default + !Clone`, limiting
their creation to functions that initialize some state or establish a scope. Conjuring such a
token could break invariants and lead to unsoundness.

[§](#examples)Examples
----------------------

```
use std::mem::conjure_zst;

assert_eq!(unsafe { conjure_zst::<()>() }, ());
assert_eq!(unsafe { conjure_zst::<[i32; 0]>() }, []);
```