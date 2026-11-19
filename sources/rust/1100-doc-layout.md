[Skip to main content](#main-content)

[Layout](#)
-----------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../core/index.html)

[core](../../core/index.html)1.100.0
------------------------------------

(0ef1bc386 2026-11-09)

[Layout](#)
-----------

### [Associated Functions](#implementations)

* [from\_size\_align](#method.from_size_align "from_size_align")
* [from\_size\_alignment](#method.from_size_alignment "from_size_alignment")
* [from\_size\_align\_unchecked](#method.from_size_align_unchecked "from_size_align_unchecked")
* [from\_size\_alignment\_unchecked](#method.from_size_alignment_unchecked "from_size_alignment_unchecked")
* [new](#method.new "new")
* [for\_value](#method.for_value "for_value")
* [for\_value\_raw](#method.for_value_raw "for_value_raw")
* [array](#method.array "array")

### [Methods](#implementations)

* [adjust\_alignment\_to](#method.adjust_alignment_to "adjust_alignment_to")
* [align](#method.align "align")
* [align\_to](#method.align_to "align_to")
* [alignment](#method.alignment "alignment")
* [dangling\_ptr](#method.dangling_ptr "dangling_ptr")
* [extend](#method.extend "extend")
* [extend\_packed](#method.extend_packed "extend_packed")
* [pad\_to\_align](#method.pad_to_align "pad_to_align")
* [padding\_needed\_for](#method.padding_needed_for "padding_needed_for")
* [repeat](#method.repeat "repeat")
* [repeat\_packed](#method.repeat_packed "repeat_packed")
* [size](#method.size "size")

### [Trait Implementations](#trait-implementations)

* [Clone](#impl-Clone-for-Layout "Clone")
* [Copy](#impl-Copy-for-Layout "Copy")
* [Debug](#impl-Debug-for-Layout "Debug")
* [Eq](#impl-Eq-for-Layout "Eq")
* [Hash](#impl-Hash-for-Layout "Hash")
* [PartialEq](#impl-PartialEq-for-Layout "PartialEq")
* [StructuralPartialEq](#impl-StructuralPartialEq-for-Layout "StructuralPartialEq")

### [Auto Trait Implementations](#synthetic-implementations)

* [Freeze](#impl-Freeze-for-Layout "Freeze")
* [RefUnwindSafe](#impl-RefUnwindSafe-for-Layout "RefUnwindSafe")
* [Send](#impl-Send-for-Layout "Send")
* [Sync](#impl-Sync-for-Layout "Sync")
* [Unpin](#impl-Unpin-for-Layout "Unpin")
* [UnsafeUnpin](#impl-UnsafeUnpin-for-Layout "UnsafeUnpin")
* [UnwindSafe](#impl-UnwindSafe-for-Layout "UnwindSafe")

### [Blanket Implementations](#blanket-implementations)

* [Any](#impl-Any-for-T "Any")
* [Borrow<T>](#impl-Borrow%3CT%3E-for-T "Borrow<T>")
* [BorrowMut<T>](#impl-BorrowMut%3CT%3E-for-T "BorrowMut<T>")
* [CloneToUninit](#impl-CloneToUninit-for-T "CloneToUninit")
* [From<T>](#impl-From%3CT%3E-for-T "From<T>")
* [Into<U>](#impl-Into%3CU%3E-for-T "Into<U>")
* [TryFrom<U>](#impl-TryFrom%3CU%3E-for-T "TryFrom<U>")
* [TryInto<U>](#impl-TryInto%3CU%3E-for-T "TryInto<U>")

[In core::alloc](index.html)
----------------------------

[core](../index.html)::[alloc](index.html)

Struct Layout Copy item path
============================

1.28.0 · [Source](../../src/core/alloc/layout.rs.html#30-42)

```
pub struct Layout { /* private fields */ }
```

Expand description

Layout of a block of memory.

An instance of `Layout` describes a particular layout of memory.
You build a `Layout` up as an input to give to an allocator.

All layouts have an associated size and a power-of-two alignment. The size, when rounded up to
the nearest multiple of `align`, does not overflow `isize` (i.e., the rounded value will always be
less than or equal to `isize::MAX`).

(Note that layouts are *not* required to have non-zero size,
even though `GlobalAlloc` requires that all memory requests
be non-zero in size. A caller must either ensure that conditions
like this are met, use specific allocators with looser
requirements, or use the more lenient `Allocator` interface.)

Implementations[§](#implementations)
------------------------------------

[Source](../../src/core/alloc/layout.rs.html#44-595)[§](#impl-Layout)

### impl [Layout](struct.Layout.html "struct core::alloc::Layout")

1.28.0 (const: 1.50.0) · [Source](../../src/core/alloc/layout.rs.html#59-66)

#### pub const fn [from\_size\_align](#method.from_size_align)( size: [usize](../primitive.usize.html), align: [usize](../primitive.usize.html), ) -> [Result](../result/enum.Result.html "enum core::result::Result")<Self, [LayoutError](struct.LayoutError.html "struct core::alloc::LayoutError")>

Constructs a `Layout` from a given `size` and `align`,
or returns `LayoutError` if any of the following conditions
are not met:

* `align` must not be zero,
* `align` must be a power of two,
* `size`, when rounded up to the nearest multiple of `align`,
  must not overflow `isize` (i.e., the rounded value must be
  less than or equal to `isize::MAX`).

[Source](../../src/core/alloc/layout.rs.html#109-119)

#### pub const fn [from\_size\_alignment](#method.from_size_alignment)( size: [usize](../primitive.usize.html), alignment: [Alignment](../mem/struct.Alignment.html "struct core::mem::Alignment"), ) -> [Result](../result/enum.Result.html "enum core::result::Result")<Self, [LayoutError](struct.LayoutError.html "struct core::alloc::LayoutError")>

🔬This is a nightly-only experimental API. (`ptr_alignment_type` [#102070](https://github.com/rust-lang/rust/issues/102070))

Constructs a `Layout` from a given `size` and `alignment`,
or returns `LayoutError` if any of the following conditions
are not met:

* `size`, when rounded up to the nearest multiple of `alignment`,
  must not overflow `isize` (i.e., the rounded value must be
  less than or equal to `isize::MAX`).

1.28.0 (const: 1.36.0) · [Source](../../src/core/alloc/layout.rs.html#132-144)

#### pub const unsafe fn [from\_size\_align\_unchecked](#method.from_size_align_unchecked)(size: [usize](../primitive.usize.html), align: [usize](../primitive.usize.html)) -> Self

Creates a layout, bypassing all checks.

##### [§](#safety)Safety

The arguments passed must meet the preconditions from
[`Layout::from_size_align`](struct.Layout.html#method.from_size_align "associated function core::alloc::Layout::from_size_align").

[Source](../../src/core/alloc/layout.rs.html#156-168)

#### pub const unsafe fn [from\_size\_alignment\_unchecked](#method.from_size_alignment_unchecked)( size: [usize](../primitive.usize.html), alignment: [Alignment](../mem/struct.Alignment.html "struct core::mem::Alignment"), ) -> Self

🔬This is a nightly-only experimental API. (`ptr_alignment_type` [#102070](https://github.com/rust-lang/rust/issues/102070))

Creates a layout, bypassing all checks.

##### [§](#safety-1)Safety

This function is unsafe as it does not verify the preconditions from
[`Layout::from_size_alignment`](struct.Layout.html#method.from_size_alignment "associated function core::alloc::Layout::from_size_alignment").

1.28.0 (const: 1.50.0) · [Source](../../src/core/alloc/layout.rs.html#175-177)

#### pub const fn [size](#method.size)(&self) -> [usize](../primitive.usize.html)

The minimum size in bytes for a memory block of this layout.

1.28.0 (const: 1.50.0) · [Source](../../src/core/alloc/layout.rs.html#187-189)

#### pub const fn [align](#method.align)(&self) -> [usize](../primitive.usize.html)

The minimum byte alignment for a memory block of this layout.

The returned alignment is guaranteed to be a power of two.

[Source](../../src/core/alloc/layout.rs.html#197-199)

#### pub const fn [alignment](#method.alignment)(&self) -> [Alignment](../mem/struct.Alignment.html "struct core::mem::Alignment")

🔬This is a nightly-only experimental API. (`ptr_alignment_type` [#102070](https://github.com/rust-lang/rust/issues/102070))

The minimum byte alignment for a memory block of this layout.

The returned alignment is guaranteed to be a power of two.

1.28.0 (const: 1.42.0) · [Source](../../src/core/alloc/layout.rs.html#206-208)

#### pub const fn [new](#method.new)<T>() -> Self

Constructs a `Layout` suitable for holding a value of type `T`.

1.28.0 (const: 1.85.0) · [Source](../../src/core/alloc/layout.rs.html#217-221)

#### pub const fn [for\_value](#method.for_value)<T: ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized")>(t: [&T](../primitive.reference.html)) -> Self

Produces layout describing a record that could be used to
allocate backing structure for `T` (which could be a trait
or other unsized type like a slice).

1.99.0 (const: 1.99.0) · [Source](../../src/core/alloc/layout.rs.html#259-264)

#### pub const unsafe fn [for\_value\_raw](#method.for_value_raw)<T: ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized")>(val: [\*const T](../primitive.pointer.html)) -> Self

Produces layout describing a record that could be used to
allocate backing structure for `T` (which could be a trait
or other unsized type like a slice).

##### [§](#safety-2)Safety

This function is safe to call if the pointer is safe to reborrow as `&T`
(in which case you could also call [`for_value`](struct.Layout.html#method.for_value "associated function core::alloc::Layout::for_value")).
Otherwise, the following conditions must hold:

* If `T` is `Sized`, this function is always safe to call.
* If the unsized tail of `T` is:
  + a [slice](../primitive.slice.html "primitive slice") `[U]`, `str`, or a [trait object](../../book/ch17-02-trait-objects.html) `dyn Trait`, then the size of the *entire value*
    (dynamic tail length + statically sized prefix) must fit in `isize`.
    For the special case where the dynamic tail length is 0, this function
    is safe to call.
  + No other kind of unsized tail currently exists that satisfies the trait bounds for this
    function. If more kinds of unsized tails get introduced in the future, the documentation
    of this function will have to be extended before it can be used for such types.

Here, *unsized tail* refers to the type obtained by recursively descending through the last
field of a tuple or struct until we arrived at a built-in unsized type.

As a consequence of these rules, it is the case that whenever it is allowed to convert `val`
into a shared reference, then it is also allowed to invoke this function.

1.95.0 (const: 1.95.0) · [Source](../../src/core/alloc/layout.rs.html#276-278)

#### pub const fn [dangling\_ptr](#method.dangling_ptr)(&self) -> [NonNull](../ptr/struct.NonNull.html "struct core::ptr::NonNull")<[u8](../primitive.u8.html)>

Creates a `NonNull` that is dangling, but well-aligned for this Layout.

Note that the address of the returned pointer may potentially
be that of a valid pointer, which means this must not be used
as a “not yet initialized” sentinel value.
Types that lazily allocate must track initialization by some other means.

1.44.0 (const: 1.85.0) · [Source](../../src/core/alloc/layout.rs.html#297-303)

#### pub const fn [align\_to](#method.align_to)(&self, align: [usize](../primitive.usize.html)) -> [Result](../result/enum.Result.html "enum core::result::Result")<Self, [LayoutError](struct.LayoutError.html "struct core::alloc::LayoutError")>

Creates a layout describing the record that can hold a value
of the same layout as `self`, but that also is aligned to
alignment `align` (measured in bytes).

If `self` already meets the prescribed alignment, then returns
`self`.

Note that this method does not add any padding to the overall
size, regardless of whether the returned layout has a different
alignment. In other words, if `K` has size 16, `K.align_to(32)`
will *still* have size 16.

Returns an error if the combination of `self.size()` and the given
`align` violates the conditions listed in [`Layout::from_size_align`](struct.Layout.html#method.from_size_align "associated function core::alloc::Layout::from_size_align").

[Source](../../src/core/alloc/layout.rs.html#321-323)

#### pub const fn [adjust\_alignment\_to](#method.adjust_alignment_to)( &self, alignment: [Alignment](../mem/struct.Alignment.html "struct core::mem::Alignment"), ) -> [Result](../result/enum.Result.html "enum core::result::Result")<Self, [LayoutError](struct.LayoutError.html "struct core::alloc::LayoutError")>

🔬This is a nightly-only experimental API. (`ptr_alignment_type` [#102070](https://github.com/rust-lang/rust/issues/102070))

Creates a layout describing the record that can hold a value
of the same layout as `self`, but that also is aligned to
alignment `alignment`.

If `self` already meets the prescribed alignment, then returns
`self`.

Note that this method does not add any padding to the overall
size, regardless of whether the returned layout has a different
alignment. In other words, if `K` has size 16, `K.align_to(32)`
will *still* have size 16.

Returns an error if the combination of `self.size()` and the given
`alignment` violates the conditions listed in [`Layout::from_size_alignment`](struct.Layout.html#method.from_size_alignment "associated function core::alloc::Layout::from_size_alignment").

[Source](../../src/core/alloc/layout.rs.html#341-345)

#### pub const fn [padding\_needed\_for](#method.padding_needed_for)(&self, alignment: [Alignment](../mem/struct.Alignment.html "struct core::mem::Alignment")) -> [usize](../primitive.usize.html)

🔬This is a nightly-only experimental API. (`ptr_alignment_type` [#102070](https://github.com/rust-lang/rust/issues/102070))

Returns the amount of padding we must insert after `self`
to ensure that the following address will satisfy `alignment`.

e.g., if `self.size()` is 9, then `self.padding_needed_for(alignment4)`
(where `alignment4.as_usize() == 4`)
returns 3, because that is the minimum number of bytes of
padding required to get a 4-aligned address (assuming that the
corresponding memory block starts at a 4-aligned address).

Note that the utility of the returned value requires `alignment`
to be less than or equal to the alignment of the starting
address for the whole allocated block of memory. One way to
satisfy this constraint is to ensure `alignment.as_usize() <= self.align()`.

1.44.0 (const: 1.85.0) · [Source](../../src/core/alloc/layout.rs.html#387-396)

#### pub const fn [pad\_to\_align](#method.pad_to_align)(&self) -> [Layout](struct.Layout.html "struct core::alloc::Layout")

Creates a layout by rounding the size of this layout up to a multiple
of the layout’s alignment.

This is equivalent to adding the result of `padding_needed_for`
to the layout’s current size.

1.95.0 (const: 1.95.0) · [Source](../../src/core/alloc/layout.rs.html#435-450)

#### pub const fn [repeat](#method.repeat)(&self, n: [usize](../primitive.usize.html)) -> [Result](../result/enum.Result.html "enum core::result::Result")<(Self, [usize](../primitive.usize.html)), [LayoutError](struct.LayoutError.html "struct core::alloc::LayoutError")>

Creates a layout describing the record for `n` instances of
`self`, with a suitable amount of padding between each to
ensure that each instance is given its requested size and
alignment. On success, returns `(k, offs)` where `k` is the
layout of the array and `offs` is the distance between the start
of each element in the array.

Does not include padding after the trailing element.

(That distance between elements is sometimes known as “stride”.)

On arithmetic overflow, returns `LayoutError`.

##### [§](#examples)Examples

```
use std::alloc::Layout;

// All rust types have a size that's a multiple of their alignment.
let normal = Layout::from_size_align(12, 4).unwrap();
let repeated = normal.repeat(3).unwrap();
assert_eq!(repeated, (Layout::from_size_align(36, 4).unwrap(), 12));

// But you can manually make layouts which don't meet that rule.
let padding_needed = Layout::from_size_align(6, 4).unwrap();
let repeated = padding_needed.repeat(3).unwrap();
assert_eq!(repeated, (Layout::from_size_align(22, 4).unwrap(), 8));

// Repeating an element zero times has zero size, but keeps the alignment (like `[T; 0]`)
let repeated = normal.repeat(0).unwrap();
assert_eq!(repeated, (Layout::from_size_align(0, 4).unwrap(), 12));
let repeated = padding_needed.repeat(0).unwrap();
assert_eq!(repeated, (Layout::from_size_align(0, 4).unwrap(), 8));
```

1.44.0 (const: 1.85.0) · [Source](../../src/core/alloc/layout.rs.html#500-515)

#### pub const fn [extend](#method.extend)(&self, next: Self) -> [Result](../result/enum.Result.html "enum core::result::Result")<(Self, [usize](../primitive.usize.html)), [LayoutError](struct.LayoutError.html "struct core::alloc::LayoutError")>

Creates a layout describing the record for `self` followed by
`next`, including any necessary padding to ensure that `next`
will be properly aligned, but *no trailing padding*.

In order to match C representation layout `repr(C)`, you should
call `pad_to_align` after extending the layout with all fields.
(There is no way to match the default Rust representation
layout `repr(Rust)`, as it is unspecified.)

Note that the alignment of the resulting layout will be the maximum of
those of `self` and `next`, in order to ensure alignment of both parts.

Returns `Ok((k, offset))`, where `k` is layout of the concatenated
record and `offset` is the relative location, in bytes, of the
start of the `next` embedded within the concatenated record
(assuming that the record itself starts at offset 0).

On arithmetic overflow, returns `LayoutError`.

##### [§](#examples-1)Examples

To calculate the layout of a `#[repr(C)]` structure and the offsets of
the fields from its fields’ layouts:

```
pub fn repr_c(fields: &[Layout]) -> Result<(Layout, Vec<usize>), LayoutError> {
    let mut offsets = Vec::new();
    let mut layout = Layout::from_size_align(0, 1)?;
    for &field in fields {
        let (new_layout, offset) = layout.extend(field)?;
        layout = new_layout;
        offsets.push(offset);
    }
    // Remember to finalize with `pad_to_align`!
    Ok((layout.pad_to_align(), offsets))
}
```

1.95.0 (const: 1.95.0) · [Source](../../src/core/alloc/layout.rs.html#532-539)

#### pub const fn [repeat\_packed](#method.repeat_packed)(&self, n: [usize](../primitive.usize.html)) -> [Result](../result/enum.Result.html "enum core::result::Result")<Self, [LayoutError](struct.LayoutError.html "struct core::alloc::LayoutError")>

Creates a layout describing the record for `n` instances of
`self`, with no padding between each instance.

Note that, unlike `repeat`, `repeat_packed` does not guarantee
that the repeated instances of `self` will be properly
aligned, even if a given instance of `self` is properly
aligned. In other words, if the layout returned by
`repeat_packed` is used to allocate an array, it is not
guaranteed that all elements in the array will be properly
aligned.

On arithmetic overflow, returns `LayoutError`.

1.95.0 (const: 1.95.0) · [Source](../../src/core/alloc/layout.rs.html#550-556)

#### pub const fn [extend\_packed](#method.extend_packed)(&self, next: Self) -> [Result](../result/enum.Result.html "enum core::result::Result")<Self, [LayoutError](struct.LayoutError.html "struct core::alloc::LayoutError")>

Creates a layout describing the record for `self` followed by
`next` with no additional padding between the two. Since no
padding is inserted, the alignment of `next` is irrelevant,
and is not incorporated *at all* into the resulting layout.

On arithmetic overflow, returns `LayoutError`.

1.44.0 (const: 1.85.0) · [Source](../../src/core/alloc/layout.rs.html#565-594)

#### pub const fn [array](#method.array)<T>(n: [usize](../primitive.usize.html)) -> [Result](../result/enum.Result.html "enum core::result::Result")<Self, [LayoutError](struct.LayoutError.html "struct core::alloc::LayoutError")>

Creates a layout describing the record for a `[T; n]`.

On arithmetic overflow or when the total size would exceed
`isize::MAX`, returns `LayoutError`.

Trait Implementations[§](#trait-implementations)
------------------------------------------------

1.28.0 · [Source](../../src/core/alloc/layout.rs.html#28)[§](#impl-Clone-for-Layout)

### impl [Clone](../clone/trait.Clone.html "trait core::clone::Clone") for [Layout](struct.Layout.html "struct core::alloc::Layout")

[Source](../../src/core/alloc/layout.rs.html#28)[§](#method.clone)

#### fn [clone](../clone/trait.Clone.html#tymethod.clone)(&self) -> Self

Returns a duplicate of the value. [Read more](../clone/trait.Clone.html#tymethod.clone)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/142757 "Tracking issue for const_clone")) · [Source](../../src/core/clone.rs.html#245-250)[§](#method.clone_from)

#### fn [clone\_from](../clone/trait.Clone.html#method.clone_from)(&mut self, source: &Self) where Self:,

Performs copy-assignment from `source`. [Read more](../clone/trait.Clone.html#method.clone_from)

1.28.0 · [Source](../../src/core/alloc/layout.rs.html#28)[§](#impl-Copy-for-Layout)

### impl [Copy](../marker/trait.Copy.html "trait core::marker::Copy") for [Layout](struct.Layout.html "struct core::alloc::Layout")

1.28.0 · [Source](../../src/core/alloc/layout.rs.html#28)[§](#impl-Debug-for-Layout)

### impl [Debug](../fmt/trait.Debug.html "trait core::fmt::Debug") for [Layout](struct.Layout.html "struct core::alloc::Layout")

[Source](../../src/core/alloc/layout.rs.html#28)[§](#method.fmt)

#### fn [fmt](../fmt/trait.Debug.html#tymethod.fmt)(&self, f: &mut [Formatter](../fmt/struct.Formatter.html "struct core::fmt::Formatter")<'\_>) -> [Result](../fmt/type.Result.html "type core::fmt::Result")

Formats the value using the given formatter. [Read more](../fmt/trait.Debug.html#tymethod.fmt)

1.28.0 · [Source](../../src/core/alloc/layout.rs.html#28)[§](#impl-Eq-for-Layout)

### impl [Eq](../cmp/trait.Eq.html "trait core::cmp::Eq") for [Layout](struct.Layout.html "struct core::alloc::Layout")

1.28.0 · [Source](../../src/core/alloc/layout.rs.html#28)[§](#impl-Hash-for-Layout)

### impl [Hash](../hash/trait.Hash.html "trait core::hash::Hash") for [Layout](struct.Layout.html "struct core::alloc::Layout")

[Source](../../src/core/alloc/layout.rs.html#28)[§](#method.hash)

#### fn [hash](../hash/trait.Hash.html#tymethod.hash)<\_\_H: [Hasher](../hash/trait.Hasher.html "trait core::hash::Hasher")>(&self, state: [&mut \_\_H](../primitive.reference.html))

Feeds this value into the given [`Hasher`](../hash/trait.Hasher.html "trait core::hash::Hasher"). [Read more](../hash/trait.Hash.html#tymethod.hash)

1.3.0 · [Source](../../src/core/hash/mod.rs.html#234-241)[§](#method.hash_slice)

#### fn [hash\_slice](../hash/trait.Hash.html#method.hash_slice)<H: [Hasher](../hash/trait.Hasher.html "trait core::hash::Hasher")>(data: &[Self], state: [&mut H](../primitive.reference.html)) where Self: [Sized](../marker/trait.Sized.html "trait core::marker::Sized"),

Feeds a slice of this type into the given [`Hasher`](../hash/trait.Hasher.html "trait core::hash::Hasher"). [Read more](../hash/trait.Hash.html#method.hash_slice)

1.28.0 · [Source](../../src/core/alloc/layout.rs.html#28)[§](#impl-PartialEq-for-Layout)

### impl [PartialEq](../cmp/trait.PartialEq.html "trait core::cmp::PartialEq") for [Layout](struct.Layout.html "struct core::alloc::Layout")

[Source](../../src/core/alloc/layout.rs.html#28)[§](#method.eq)

#### fn [eq](../cmp/trait.PartialEq.html#tymethod.eq)(&self, other: &Self) -> [bool](../primitive.bool.html)

Equality operator `==`. [Read more](../cmp/trait.PartialEq.html#tymethod.eq)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../../src/core/cmp.rs.html#278-280)[§](#method.ne)

#### fn [ne](../cmp/trait.PartialEq.html#method.ne)(&self, other: [&Rhs](../primitive.reference.html)) -> [bool](../primitive.bool.html)

Inequality operator `!=`. [Read more](../cmp/trait.PartialEq.html#method.ne)

1.28.0 · [Source](../../src/core/alloc/layout.rs.html#28)[§](#impl-StructuralPartialEq-for-Layout)

### impl [StructuralPartialEq](../marker/trait.StructuralPartialEq.html "trait core::marker::StructuralPartialEq") for [Layout](struct.Layout.html "struct core::alloc::Layout")

Auto Trait Implementations[§](#synthetic-implementations)
---------------------------------------------------------

[§](#impl-Freeze-for-Layout)

### impl [Freeze](../marker/trait.Freeze.html "trait core::marker::Freeze") for [Layout](struct.Layout.html "struct core::alloc::Layout")

[§](#impl-RefUnwindSafe-for-Layout)

### impl [RefUnwindSafe](../panic/trait.RefUnwindSafe.html "trait core::panic::RefUnwindSafe") for [Layout](struct.Layout.html "struct core::alloc::Layout")

[§](#impl-Send-for-Layout)

### impl [Send](../marker/trait.Send.html "trait core::marker::Send") for [Layout](struct.Layout.html "struct core::alloc::Layout")

[§](#impl-Sync-for-Layout)

### impl [Sync](../marker/trait.Sync.html "trait core::marker::Sync") for [Layout](struct.Layout.html "struct core::alloc::Layout")

[§](#impl-Unpin-for-Layout)

### impl [Unpin](../marker/trait.Unpin.html "trait core::marker::Unpin") for [Layout](struct.Layout.html "struct core::alloc::Layout")

[§](#impl-UnsafeUnpin-for-Layout)

### impl [UnsafeUnpin](../marker/trait.UnsafeUnpin.html "trait core::marker::UnsafeUnpin") for [Layout](struct.Layout.html "struct core::alloc::Layout")

[§](#impl-UnwindSafe-for-Layout)

### impl [UnwindSafe](../panic/trait.UnwindSafe.html "trait core::panic::UnwindSafe") for [Layout](struct.Layout.html "struct core::alloc::Layout")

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