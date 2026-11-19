[Skip to main content](#main-content)

[Range](#)
----------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../core/index.html)

[core](../../core/index.html)1.100.0
------------------------------------

(0ef1bc386 2026-11-09)

[Range](#)
----------

### [Sections](#)

* [Examples](#examples "Examples")
* [Edition notes](#edition-notes "Edition notes")

### [Fields](#fields)

* [end](#structfield.end "end")
* [start](#structfield.start "start")

### [Methods](#implementations)

* [contains](#method.contains "contains")
* [is\_empty](#method.is_empty "is_empty")
* [iter](#method.iter "iter")

### [Trait Implementations](#trait-implementations)

* [Clone](#impl-Clone-for-Range%3CIdx%3E "Clone")
* [CloneFromCell](#impl-CloneFromCell-for-Range%3CT%3E "CloneFromCell")
* [Copy](#impl-Copy-for-Range%3CIdx%3E "Copy")
* [Debug](#impl-Debug-for-Range%3CIdx%3E "Debug")
* [Default](#impl-Default-for-Range%3CIdx%3E "Default")
* [Eq](#impl-Eq-for-Range%3CIdx%3E "Eq")
* [From<Range<T>>](#impl-From%3CRange%3CT%3E%3E-for-Range%3CT%3E "From<Range<T>>")
* [From<Range<T>>](#impl-From%3CRange%3CT%3E%3E-for-Range%3CT%3E-1 "From<Range<T>>")
* [GetDisjointMutIndex](#impl-GetDisjointMutIndex-for-Range%3Cusize%3E "GetDisjointMutIndex")
* [Hash](#impl-Hash-for-Range%3CIdx%3E "Hash")
* [IntoBounds<T>](#impl-IntoBounds%3CT%3E-for-Range%3CT%3E "IntoBounds<T>")
* [IntoIterator](#impl-IntoIterator-for-Range%3CA%3E "IntoIterator")
* [PartialEq](#impl-PartialEq-for-Range%3CIdx%3E "PartialEq")
* [RangeBounds<T>](#impl-RangeBounds%3CT%3E-for-Range%3C%26T%3E "RangeBounds<T>")
* [RangeBounds<T>](#impl-RangeBounds%3CT%3E-for-Range%3CT%3E "RangeBounds<T>")
* [SliceIndex<ByteStr>](#impl-SliceIndex%3CByteStr%3E-for-Range%3Cusize%3E "SliceIndex<ByteStr>")
* [SliceIndex<[T]>](#impl-SliceIndex%3C%5BT%5D%3E-for-Range%3Cusize%3E "SliceIndex<[T]>")
* [SliceIndex<str>](#impl-SliceIndex%3Cstr%3E-for-Range%3Cusize%3E "SliceIndex<str>")
* [StructuralPartialEq](#impl-StructuralPartialEq-for-Range%3CIdx%3E "StructuralPartialEq")

### [Auto Trait Implementations](#synthetic-implementations)

* [Freeze](#impl-Freeze-for-Range%3CIdx%3E "Freeze")
* [RefUnwindSafe](#impl-RefUnwindSafe-for-Range%3CIdx%3E "RefUnwindSafe")
* [Send](#impl-Send-for-Range%3CIdx%3E "Send")
* [Sync](#impl-Sync-for-Range%3CIdx%3E "Sync")
* [Unpin](#impl-Unpin-for-Range%3CIdx%3E "Unpin")
* [UnsafeUnpin](#impl-UnsafeUnpin-for-Range%3CIdx%3E "UnsafeUnpin")
* [UnwindSafe](#impl-UnwindSafe-for-Range%3CIdx%3E "UnwindSafe")

### [Blanket Implementations](#blanket-implementations)

* [Any](#impl-Any-for-T "Any")
* [Borrow<T>](#impl-Borrow%3CT%3E-for-T "Borrow<T>")
* [BorrowMut<T>](#impl-BorrowMut%3CT%3E-for-T "BorrowMut<T>")
* [CloneToUninit](#impl-CloneToUninit-for-T "CloneToUninit")
* [From<T>](#impl-From%3CT%3E-for-T "From<T>")
* [Into<U>](#impl-Into%3CU%3E-for-T "Into<U>")
* [TryFrom<U>](#impl-TryFrom%3CU%3E-for-T "TryFrom<U>")
* [TryInto<U>](#impl-TryInto%3CU%3E-for-T "TryInto<U>")

[In core::range](index.html)
----------------------------

[core](../index.html)::[range](index.html)

Struct Range Copy item path
===========================

1.96.0 · [Source](../../src/core/range.rs.html#72-79)

```
pub struct Range<Idx> {
    pub start: Idx,
    pub end: Idx,
}
```

Expand description

A (half-open) range bounded inclusively below and exclusively above.

The `Range` contains all values with `start <= x < end`.
It is empty if `start >= end`.

Note that this type is not suited to represent all possible ranges. For example, `Range<u8>`
cannot represent the range that covers all of `u8`. Use [`(Bound<T>, Bound<T>)`](../ops/enum.Bound.html "enum core::ops::Bound") if you
need a type that can store an arbitrary range.

[§](#examples)Examples
----------------------

```
use core::range::Range;

assert_eq!(Range::from(3..5), Range { start: 3, end: 5 });
assert_eq!(3 + 4 + 5, Range::from(3..6).into_iter().sum());
```

[§](#edition-notes)Edition notes
--------------------------------

It is planned that the syntax `start..end` will construct this
type in a future edition, but it does not do so today.

Fields[§](#fields)
------------------

[§](#structfield.start)`start: Idx`

The lower bound of the range (inclusive).

[§](#structfield.end)`end: Idx`

The upper bound of the range (exclusive).

Implementations[§](#implementations)
------------------------------------

[Source](../../src/core/range.rs.html#91-111)[§](#impl-Range%3CIdx%3E)

### impl<Idx: [Step](../iter/trait.Step.html "trait core::iter::Step")> [Range](struct.Range.html "struct core::range::Range")<Idx>

1.96.0 · [Source](../../src/core/range.rs.html#108-110)

#### pub fn [iter](#method.iter)(&self) -> [RangeIter](struct.RangeIter.html "struct core::range::RangeIter")<Idx> [ⓘ](#)

Creates an iterator over the elements within this range.

Shorthand for `.clone().into_iter()`

##### [§](#examples-1)Examples

```
use core::range::Range;

let mut i = Range::from(3..9).iter().map(|n| n*n);
assert_eq!(i.next(), Some(9));
assert_eq!(i.next(), Some(16));
assert_eq!(i.next(), Some(25));
```

[Source](../../src/core/range.rs.html#113-176)[§](#impl-Range%3CIdx%3E-1)

### impl<Idx: [PartialOrd](../cmp/trait.PartialOrd.html "trait core::cmp::PartialOrd")<Idx>> [Range](struct.Range.html "struct core::range::Range")<Idx>

1.96.0 (const: unstable) · [Source](../../src/core/range.rs.html#137-143)

#### pub fn [contains](#method.contains)<U>(&self, item: [&U](../primitive.reference.html)) -> [bool](../primitive.bool.html) where Idx: [PartialOrd](../cmp/trait.PartialOrd.html "trait core::cmp::PartialOrd")<U>, U: ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized") + [PartialOrd](../cmp/trait.PartialOrd.html "trait core::cmp::PartialOrd")<Idx>,

Returns `true` if `item` is contained in the range.

##### [§](#examples-2)Examples

```
use core::range::Range;

assert!(!Range::from(3..5).contains(&2));
assert!( Range::from(3..5).contains(&3));
assert!( Range::from(3..5).contains(&4));
assert!(!Range::from(3..5).contains(&5));

assert!(!Range::from(3..3).contains(&3));
assert!(!Range::from(3..2).contains(&3));

assert!( Range::from(0.0..1.0).contains(&0.5));
assert!(!Range::from(0.0..1.0).contains(&f32::NAN));
assert!(!Range::from(0.0..f32::NAN).contains(&0.5));
assert!(!Range::from(f32::NAN..1.0).contains(&0.5));
```

1.96.0 (const: unstable) · [Source](../../src/core/range.rs.html#170-175)

#### pub fn [is\_empty](#method.is_empty)(&self) -> [bool](../primitive.bool.html) where Idx: [PartialOrd](../cmp/trait.PartialOrd.html "trait core::cmp::PartialOrd"),

Returns `true` if the range contains no items.

##### [§](#examples-3)Examples

```
use core::range::Range;

assert!(!Range::from(3..5).is_empty());
assert!( Range::from(3..3).is_empty());
assert!( Range::from(3..2).is_empty());
```

The range is empty if either side is incomparable:

```
use core::range::Range;

assert!(!Range::from(3.0..5.0).is_empty());
assert!( Range::from(3.0..f32::NAN).is_empty());
assert!( Range::from(f32::NAN..5.0).is_empty());
```

Trait Implementations[§](#trait-implementations)
------------------------------------------------

1.96.0 (const: [unstable](https://github.com/rust-lang/rust/issues/118304 "Tracking issue for derive_const")) · [Source](../../src/core/range.rs.html#70)[§](#impl-Clone-for-Range%3CIdx%3E)

### impl<Idx: [Clone](../clone/trait.Clone.html "trait core::clone::Clone")> [Clone](../clone/trait.Clone.html "trait core::clone::Clone") for [Range](struct.Range.html "struct core::range::Range")<Idx>

[Source](../../src/core/range.rs.html#70)[§](#method.clone)

#### fn [clone](../clone/trait.Clone.html#tymethod.clone)(&self) -> Self

Returns a duplicate of the value. [Read more](../clone/trait.Clone.html#tymethod.clone)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/142757 "Tracking issue for const_clone")) · [Source](../../src/core/clone.rs.html#245-250)[§](#method.clone_from)

#### fn [clone\_from](../clone/trait.Clone.html#method.clone_from)(&mut self, source: &Self) where Self:,

Performs copy-assignment from `source`. [Read more](../clone/trait.Clone.html#method.clone_from)

[Source](../../src/core/cell.rs.html#819)[§](#impl-CloneFromCell-for-Range%3CT%3E)

### impl<T: [CloneFromCell](../cell/trait.CloneFromCell.html "trait core::cell::CloneFromCell")> [CloneFromCell](../cell/trait.CloneFromCell.html "trait core::cell::CloneFromCell") for [Range](struct.Range.html "struct core::range::Range")<T>

1.96.0 · [Source](../../src/core/range.rs.html#69)[§](#impl-Copy-for-Range%3CIdx%3E)

### impl<Idx: [Copy](../marker/trait.Copy.html "trait core::marker::Copy")> [Copy](../marker/trait.Copy.html "trait core::marker::Copy") for [Range](struct.Range.html "struct core::range::Range")<Idx>

1.96.0 · [Source](../../src/core/range.rs.html#82-89)[§](#impl-Debug-for-Range%3CIdx%3E)

### impl<Idx: [Debug](../fmt/trait.Debug.html "trait core::fmt::Debug")> [Debug](../fmt/trait.Debug.html "trait core::fmt::Debug") for [Range](struct.Range.html "struct core::range::Range")<Idx>

[Source](../../src/core/range.rs.html#83-88)[§](#method.fmt)

#### fn [fmt](../fmt/trait.Debug.html#tymethod.fmt)(&self, fmt: &mut [Formatter](../fmt/struct.Formatter.html "struct core::fmt::Formatter")<'\_>) -> [Result](../fmt/type.Result.html "type core::fmt::Result")

Formats the value using the given formatter. [Read more](../fmt/trait.Debug.html#tymethod.fmt)

1.96.0 (const: [unstable](https://github.com/rust-lang/rust/issues/118304 "Tracking issue for derive_const")) · [Source](../../src/core/range.rs.html#70)[§](#impl-Default-for-Range%3CIdx%3E)

### impl<Idx: [Default](../default/trait.Default.html "trait core::default::Default")> [Default](../default/trait.Default.html "trait core::default::Default") for [Range](struct.Range.html "struct core::range::Range")<Idx>

[Source](../../src/core/range.rs.html#70)[§](#method.default)

#### fn [default](../default/trait.Default.html#tymethod.default)() -> Self

Returns the “default value” for a type. [Read more](../default/trait.Default.html#tymethod.default)

1.96.0 (const: [unstable](https://github.com/rust-lang/rust/issues/118304 "Tracking issue for derive_const")) · [Source](../../src/core/range.rs.html#70)[§](#impl-Eq-for-Range%3CIdx%3E)

### impl<Idx: [Eq](../cmp/trait.Eq.html "trait core::cmp::Eq")> [Eq](../cmp/trait.Eq.html "trait core::cmp::Eq") for [Range](struct.Range.html "struct core::range::Range")<Idx>

1.96.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143773 "Tracking issue for const_convert")) · [Source](../../src/core/range.rs.html#216-221)[§](#impl-From%3CRange%3CT%3E%3E-for-Range%3CT%3E)

### impl<T> [From](../convert/trait.From.html "trait core::convert::From")<[Range](struct.Range.html "struct core::range::Range")<T>> for [Range](../ops/struct.Range.html "struct core::ops::Range")<T>

[Source](../../src/core/range.rs.html#218-220)[§](#method.from)

#### fn [from](../convert/trait.From.html#tymethod.from)(value: [Range](struct.Range.html "struct core::range::Range")<T>) -> Self

Converts to this type from the input type.

1.96.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143773 "Tracking issue for const_convert")) · [Source](../../src/core/range.rs.html#224-229)[§](#impl-From%3CRange%3CT%3E%3E-for-Range%3CT%3E-1)

### impl<T> [From](../convert/trait.From.html "trait core::convert::From")<[Range](../ops/struct.Range.html "struct core::ops::Range")<T>> for [Range](struct.Range.html "struct core::range::Range")<T>

[Source](../../src/core/range.rs.html#226-228)[§](#method.from-1)

#### fn [from](../convert/trait.From.html#tymethod.from)(value: [Range](../ops/struct.Range.html "struct core::ops::Range")<T>) -> Self

Converts to this type from the input type.

[Source](../../src/core/slice/mod.rs.html#5821-5831)[§](#impl-GetDisjointMutIndex-for-Range%3Cusize%3E)

### impl [GetDisjointMutIndex](../slice/trait.GetDisjointMutIndex.html "trait core::slice::GetDisjointMutIndex") for [Range](struct.Range.html "struct core::range::Range")<[usize](../primitive.usize.html)>

[Source](../../src/core/slice/mod.rs.html#5823-5825)[§](#method.is_in_bounds)

#### fn [is\_in\_bounds](../slice/trait.GetDisjointMutIndex.html#tymethod.is_in_bounds)(&self, len: [usize](../primitive.usize.html)) -> [bool](../primitive.bool.html)

🔬This is a nightly-only experimental API. (`get_disjoint_mut_helpers`)

Returns `true` if `self` is in bounds for `len` slice elements.

[Source](../../src/core/slice/mod.rs.html#5828-5830)[§](#method.is_overlapping)

#### fn [is\_overlapping](../slice/trait.GetDisjointMutIndex.html#tymethod.is_overlapping)(&self, other: &Self) -> [bool](../primitive.bool.html)

🔬This is a nightly-only experimental API. (`get_disjoint_mut_helpers`)

Returns `true` if `self` overlaps with `other`. [Read more](../slice/trait.GetDisjointMutIndex.html#tymethod.is_overlapping)

1.96.0 · [Source](../../src/core/range.rs.html#69)[§](#impl-Hash-for-Range%3CIdx%3E)

### impl<Idx: [Hash](../hash/trait.Hash.html "trait core::hash::Hash")> [Hash](../hash/trait.Hash.html "trait core::hash::Hash") for [Range](struct.Range.html "struct core::range::Range")<Idx>

[Source](../../src/core/range.rs.html#69)[§](#method.hash)

#### fn [hash](../hash/trait.Hash.html#tymethod.hash)<\_\_H: [Hasher](../hash/trait.Hasher.html "trait core::hash::Hasher")>(&self, state: [&mut \_\_H](../primitive.reference.html))

Feeds this value into the given [`Hasher`](../hash/trait.Hasher.html "trait core::hash::Hasher"). [Read more](../hash/trait.Hash.html#tymethod.hash)

1.3.0 · [Source](../../src/core/hash/mod.rs.html#234-241)[§](#method.hash_slice)

#### fn [hash\_slice](../hash/trait.Hash.html#method.hash_slice)<H: [Hasher](../hash/trait.Hasher.html "trait core::hash::Hasher")>(data: &[Self], state: [&mut H](../primitive.reference.html)) where Self: [Sized](../marker/trait.Sized.html "trait core::marker::Sized"),

Feeds a slice of this type into the given [`Hasher`](../hash/trait.Hasher.html "trait core::hash::Hasher"). [Read more](../hash/trait.Hash.html#method.hash_slice)

[Source](../../src/core/range.rs.html#208-212)[§](#impl-IntoBounds%3CT%3E-for-Range%3CT%3E)

### impl<T> [IntoBounds](../ops/trait.IntoBounds.html "trait core::ops::IntoBounds")<T> for [Range](struct.Range.html "struct core::range::Range")<T>

[Source](../../src/core/range.rs.html#209-211)[§](#method.into_bounds)

#### fn [into\_bounds](../ops/trait.IntoBounds.html#tymethod.into_bounds)(self) -> ([Bound](../ops/enum.Bound.html "enum core::ops::Bound")<T>, [Bound](../ops/enum.Bound.html "enum core::ops::Bound")<T>)

🔬This is a nightly-only experimental API. (`range_into_bounds` [#136903](https://github.com/rust-lang/rust/issues/136903))

Convert this range into the start and end bounds.
Returns `(start_bound, end_bound)`. [Read more](../ops/trait.IntoBounds.html#tymethod.into_bounds)

[Source](../../src/core/ops/range.rs.html#1018-1059)[§](#method.intersect)

#### fn [intersect](../ops/trait.IntoBounds.html#method.intersect)<R>(self, other: R) -> ([Bound](../ops/enum.Bound.html "enum core::ops::Bound")<T>, [Bound](../ops/enum.Bound.html "enum core::ops::Bound")<T>) where Self: [Sized](../marker/trait.Sized.html "trait core::marker::Sized"), T: [Ord](../cmp/trait.Ord.html "trait core::cmp::Ord"), R: [Sized](../marker/trait.Sized.html "trait core::marker::Sized") + [IntoBounds](../ops/trait.IntoBounds.html "trait core::ops::IntoBounds")<T>,

🔬This is a nightly-only experimental API. (`range_into_bounds` [#136903](https://github.com/rust-lang/rust/issues/136903))

Compute the intersection of `self` and `other`. [Read more](../ops/trait.IntoBounds.html#method.intersect)

1.96.0 · [Source](../../src/core/range/iter.rs.html#160-167)[§](#impl-IntoIterator-for-Range%3CA%3E)

### impl<A: [Step](../iter/trait.Step.html "trait core::iter::Step")> [IntoIterator](../iter/trait.IntoIterator.html "trait core::iter::IntoIterator") for [Range](struct.Range.html "struct core::range::Range")<A>

[Source](../../src/core/range/iter.rs.html#161)[§](#associatedtype.Item)

#### type [Item](../iter/trait.IntoIterator.html#associatedtype.Item) = A

The type of the elements being iterated over.

[Source](../../src/core/range/iter.rs.html#162)[§](#associatedtype.IntoIter)

#### type [IntoIter](../iter/trait.IntoIterator.html#associatedtype.IntoIter) = [RangeIter](struct.RangeIter.html "struct core::range::RangeIter")<A>

Which kind of iterator are we turning this into?

[Source](../../src/core/range/iter.rs.html#164-166)[§](#method.into_iter)

#### fn [into\_iter](../iter/trait.IntoIterator.html#tymethod.into_iter)(self) -> Self::[IntoIter](../iter/trait.IntoIterator.html#associatedtype.IntoIter "type core::iter::IntoIterator::IntoIter")

Creates an iterator from a value. [Read more](../iter/trait.IntoIterator.html#tymethod.into_iter)

1.96.0 (const: [unstable](https://github.com/rust-lang/rust/issues/118304 "Tracking issue for derive_const")) · [Source](../../src/core/range.rs.html#70)[§](#impl-PartialEq-for-Range%3CIdx%3E)

### impl<Idx: [PartialEq](../cmp/trait.PartialEq.html "trait core::cmp::PartialEq")> [PartialEq](../cmp/trait.PartialEq.html "trait core::cmp::PartialEq") for [Range](struct.Range.html "struct core::range::Range")<Idx>

[Source](../../src/core/range.rs.html#70)[§](#method.eq)

#### fn [eq](../cmp/trait.PartialEq.html#tymethod.eq)(&self, other: &Self) -> [bool](../primitive.bool.html)

Equality operator `==`. [Read more](../cmp/trait.PartialEq.html#tymethod.eq)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../../src/core/cmp.rs.html#278-280)[§](#method.ne)

#### fn [ne](../cmp/trait.PartialEq.html#method.ne)(&self, other: [&Rhs](../primitive.reference.html)) -> [bool](../primitive.bool.html)

Inequality operator `!=`. [Read more](../cmp/trait.PartialEq.html#method.ne)

1.96.0 (const: unstable) · [Source](../../src/core/range.rs.html#180-187)[§](#impl-RangeBounds%3CT%3E-for-Range%3CT%3E)

### impl<T> [RangeBounds](../ops/trait.RangeBounds.html "trait core::ops::RangeBounds")<T> for [Range](struct.Range.html "struct core::range::Range")<T>

[Source](../../src/core/range.rs.html#181-183)[§](#method.start_bound)

#### fn [start\_bound](../ops/trait.RangeBounds.html#tymethod.start_bound)(&self) -> [Bound](../ops/enum.Bound.html "enum core::ops::Bound")<[&T](../primitive.reference.html)>

Start index bound. [Read more](../ops/trait.RangeBounds.html#tymethod.start_bound)

[Source](../../src/core/range.rs.html#184-186)[§](#method.end_bound)

#### fn [end\_bound](../ops/trait.RangeBounds.html#tymethod.end_bound)(&self) -> [Bound](../ops/enum.Bound.html "enum core::ops::Bound")<[&T](../primitive.reference.html)>

End index bound. [Read more](../ops/trait.RangeBounds.html#tymethod.end_bound)

1.35.0 (const: unstable) · [Source](../../src/core/ops/range.rs.html#886-900)[§](#method.contains-1)

#### fn [contains](../ops/trait.RangeBounds.html#method.contains)<U>(&self, item: [&U](../primitive.reference.html)) -> [bool](../primitive.bool.html) where T: [PartialOrd](../cmp/trait.PartialOrd.html "trait core::cmp::PartialOrd")<U>, U: ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized") + [PartialOrd](../cmp/trait.PartialOrd.html "trait core::cmp::PartialOrd")<T>,

Returns `true` if `item` is contained in the range. [Read more](../ops/trait.RangeBounds.html#method.contains)

[Source](../../src/core/ops/range.rs.html#954-965)[§](#method.is_empty-1)

#### fn [is\_empty](../ops/trait.RangeBounds.html#method.is_empty)(&self) -> [bool](../primitive.bool.html) where T: [PartialOrd](../cmp/trait.PartialOrd.html "trait core::cmp::PartialOrd"),

🔬This is a nightly-only experimental API. (`range_bounds_is_empty` [#137300](https://github.com/rust-lang/rust/issues/137300))

Returns `true` if the range contains no items.
One-sided ranges (`RangeFrom`, etc) always return `false`. [Read more](../ops/trait.RangeBounds.html#method.is_empty)

1.96.0 (const: unstable) · [Source](../../src/core/range.rs.html#197-204)[§](#impl-RangeBounds%3CT%3E-for-Range%3C%26T%3E)

### impl<T> [RangeBounds](../ops/trait.RangeBounds.html "trait core::ops::RangeBounds")<T> for [Range](struct.Range.html "struct core::range::Range")<[&T](../primitive.reference.html)>

If you need to use this implementation where `T` is unsized,
consider using the `RangeBounds` impl for a 2-tuple of [`Bound<&T>`](../ops/enum.Bound.html "enum core::ops::Bound"),
i.e. replace `start..end` with `(Bound::Included(start), Bound::Excluded(end))`.

[Source](../../src/core/range.rs.html#198-200)[§](#method.start_bound-1)

#### fn [start\_bound](../ops/trait.RangeBounds.html#tymethod.start_bound)(&self) -> [Bound](../ops/enum.Bound.html "enum core::ops::Bound")<[&T](../primitive.reference.html)>

Start index bound. [Read more](../ops/trait.RangeBounds.html#tymethod.start_bound)

[Source](../../src/core/range.rs.html#201-203)[§](#method.end_bound-1)

#### fn [end\_bound](../ops/trait.RangeBounds.html#tymethod.end_bound)(&self) -> [Bound](../ops/enum.Bound.html "enum core::ops::Bound")<[&T](../primitive.reference.html)>

End index bound. [Read more](../ops/trait.RangeBounds.html#tymethod.end_bound)

1.35.0 (const: unstable) · [Source](../../src/core/ops/range.rs.html#886-900)[§](#method.contains-2)

#### fn [contains](../ops/trait.RangeBounds.html#method.contains)<U>(&self, item: [&U](../primitive.reference.html)) -> [bool](../primitive.bool.html) where T: [PartialOrd](../cmp/trait.PartialOrd.html "trait core::cmp::PartialOrd")<U>, U: ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized") + [PartialOrd](../cmp/trait.PartialOrd.html "trait core::cmp::PartialOrd")<T>,

Returns `true` if `item` is contained in the range. [Read more](../ops/trait.RangeBounds.html#method.contains)

[Source](../../src/core/ops/range.rs.html#954-965)[§](#method.is_empty-2)

#### fn [is\_empty](../ops/trait.RangeBounds.html#method.is_empty)(&self) -> [bool](../primitive.bool.html) where T: [PartialOrd](../cmp/trait.PartialOrd.html "trait core::cmp::PartialOrd"),

🔬This is a nightly-only experimental API. (`range_bounds_is_empty` [#137300](https://github.com/rust-lang/rust/issues/137300))

Returns `true` if the range contains no items.
One-sided ranges (`RangeFrom`, etc) always return `false`. [Read more](../ops/trait.RangeBounds.html#method.is_empty)

[Source](../../src/core/bstr/traits.rs.html#268)[§](#impl-SliceIndex%3CByteStr%3E-for-Range%3Cusize%3E)

### impl [SliceIndex](../slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[ByteStr](../bstr/struct.ByteStr.html "struct core::bstr::ByteStr")> for [Range](struct.Range.html "struct core::range::Range")<[usize](../primitive.usize.html)>

[Source](../../src/core/bstr/traits.rs.html#268)[§](#associatedtype.Output)

#### type [Output](../slice/trait.SliceIndex.html#associatedtype.Output) = [ByteStr](../bstr/struct.ByteStr.html "struct core::bstr::ByteStr")

The output type returned by methods.

[Source](../../src/core/bstr/traits.rs.html#268)[§](#method.get)

#### fn [get](../slice/trait.SliceIndex.html#tymethod.get)(self, slice: &[ByteStr](../bstr/struct.ByteStr.html "struct core::bstr::ByteStr")) -> [Option](../option/enum.Option.html "enum core::option::Option")<&Self::[Output](../slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, if in
bounds.

[Source](../../src/core/bstr/traits.rs.html#268)[§](#method.get_mut)

#### fn [get\_mut](../slice/trait.SliceIndex.html#tymethod.get_mut)(self, slice: &mut [ByteStr](../bstr/struct.ByteStr.html "struct core::bstr::ByteStr")) -> [Option](../option/enum.Option.html "enum core::option::Option")<&mut Self::[Output](../slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, if in
bounds.

[Source](../../src/core/bstr/traits.rs.html#268)[§](#method.get_unchecked)

#### unsafe fn [get\_unchecked](../slice/trait.SliceIndex.html#tymethod.get_unchecked)(self, slice: [\*const](../primitive.pointer.html) [ByteStr](../bstr/struct.ByteStr.html "struct core::bstr::ByteStr")) -> [\*const](../primitive.pointer.html) Self::[Output](../slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a pointer to the output at this location, without
performing any bounds checking. [Read more](../slice/trait.SliceIndex.html#tymethod.get_unchecked)

[Source](../../src/core/bstr/traits.rs.html#268)[§](#method.get_unchecked_mut)

#### unsafe fn [get\_unchecked\_mut](../slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)(self, slice: [\*mut](../primitive.pointer.html) [ByteStr](../bstr/struct.ByteStr.html "struct core::bstr::ByteStr")) -> [\*mut](../primitive.pointer.html) Self::[Output](../slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable pointer to the output at this location, without
performing any bounds checking. [Read more](../slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)

[Source](../../src/core/bstr/traits.rs.html#268)[§](#method.index)

#### fn [index](../slice/trait.SliceIndex.html#tymethod.index)(self, slice: &[ByteStr](../bstr/struct.ByteStr.html "struct core::bstr::ByteStr")) -> &Self::[Output](../slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, panicking
if out of bounds.

[Source](../../src/core/bstr/traits.rs.html#268)[§](#method.index_mut)

#### fn [index\_mut](../slice/trait.SliceIndex.html#tymethod.index_mut)(self, slice: &mut [ByteStr](../bstr/struct.ByteStr.html "struct core::bstr::ByteStr")) -> &mut Self::[Output](../slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, panicking
if out of bounds.

1.96.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143775 "Tracking issue for const_index")) · [Source](../../src/core/slice/index.rs.html#434-470)[§](#impl-SliceIndex%3C%5BT%5D%3E-for-Range%3Cusize%3E)

### impl<T> [SliceIndex](../slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[[T]](../primitive.slice.html)> for [Range](struct.Range.html "struct core::range::Range")<[usize](../primitive.usize.html)>

[Source](../../src/core/slice/index.rs.html#435)[§](#associatedtype.Output-1)

#### type [Output](../slice/trait.SliceIndex.html#associatedtype.Output) = [[T]](../primitive.slice.html)

The output type returned by methods.

[Source](../../src/core/slice/index.rs.html#438-440)[§](#method.get-1)

#### fn [get](../slice/trait.SliceIndex.html#tymethod.get)(self, slice: &[[T]](../primitive.slice.html)) -> [Option](../option/enum.Option.html "enum core::option::Option")<&[[T]](../primitive.slice.html)>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, if in
bounds.

[Source](../../src/core/slice/index.rs.html#444-446)[§](#method.get_mut-1)

#### fn [get\_mut](../slice/trait.SliceIndex.html#tymethod.get_mut)(self, slice: &mut [[T]](../primitive.slice.html)) -> [Option](../option/enum.Option.html "enum core::option::Option")<&mut [[T]](../primitive.slice.html)>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, if in
bounds.

[Source](../../src/core/slice/index.rs.html#449-452)[§](#method.get_unchecked-1)

#### unsafe fn [get\_unchecked](../slice/trait.SliceIndex.html#tymethod.get_unchecked)(self, slice: [\*const](../primitive.pointer.html) [[T]](../primitive.slice.html)) -> [\*const](../primitive.pointer.html) [[T]](../primitive.slice.html)

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a pointer to the output at this location, without
performing any bounds checking. [Read more](../slice/trait.SliceIndex.html#tymethod.get_unchecked)

[Source](../../src/core/slice/index.rs.html#455-458)[§](#method.get_unchecked_mut-1)

#### unsafe fn [get\_unchecked\_mut](../slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)(self, slice: [\*mut](../primitive.pointer.html) [[T]](../primitive.slice.html)) -> [\*mut](../primitive.pointer.html) [[T]](../primitive.slice.html)

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable pointer to the output at this location, without
performing any bounds checking. [Read more](../slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)

[Source](../../src/core/slice/index.rs.html#461-463)[§](#method.index-1)

#### fn [index](../slice/trait.SliceIndex.html#tymethod.index)(self, slice: &[[T]](../primitive.slice.html)) -> &[[T]](../primitive.slice.html)

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, panicking
if out of bounds.

[Source](../../src/core/slice/index.rs.html#467-469)[§](#method.index_mut-1)

#### fn [index\_mut](../slice/trait.SliceIndex.html#tymethod.index_mut)(self, slice: &mut [[T]](../primitive.slice.html)) -> &mut [[T]](../primitive.slice.html)

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, panicking
if out of bounds.

1.96.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143775 "Tracking issue for const_index")) · [Source](../../src/core/str/traits.rs.html#260-351)[§](#impl-SliceIndex%3Cstr%3E-for-Range%3Cusize%3E)

### impl [SliceIndex](../slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](../primitive.str.html)> for [Range](struct.Range.html "struct core::range::Range")<[usize](../primitive.usize.html)>

[Source](../../src/core/str/traits.rs.html#261)[§](#associatedtype.Output-2)

#### type [Output](../slice/trait.SliceIndex.html#associatedtype.Output) = [str](../primitive.str.html)

The output type returned by methods.

[Source](../../src/core/str/traits.rs.html#263-272)[§](#method.get-2)

#### fn [get](../slice/trait.SliceIndex.html#tymethod.get)(self, slice: &[str](../primitive.str.html)) -> [Option](../option/enum.Option.html "enum core::option::Option")<&Self::[Output](../slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, if in
bounds.

[Source](../../src/core/str/traits.rs.html#274-282)[§](#method.get_mut-2)

#### fn [get\_mut](../slice/trait.SliceIndex.html#tymethod.get_mut)(self, slice: &mut [str](../primitive.str.html)) -> [Option](../option/enum.Option.html "enum core::option::Option")<&mut Self::[Output](../slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, if in
bounds.

[Source](../../src/core/str/traits.rs.html#285-310)[§](#method.get_unchecked-2)

#### unsafe fn [get\_unchecked](../slice/trait.SliceIndex.html#tymethod.get_unchecked)(self, slice: [\*const](../primitive.pointer.html) [str](../primitive.str.html)) -> [\*const](../primitive.pointer.html) Self::[Output](../slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a pointer to the output at this location, without
performing any bounds checking. [Read more](../slice/trait.SliceIndex.html#tymethod.get_unchecked)

[Source](../../src/core/str/traits.rs.html#313-331)[§](#method.get_unchecked_mut-2)

#### unsafe fn [get\_unchecked\_mut](../slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)(self, slice: [\*mut](../primitive.pointer.html) [str](../primitive.str.html)) -> [\*mut](../primitive.pointer.html) Self::[Output](../slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable pointer to the output at this location, without
performing any bounds checking. [Read more](../slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)

[Source](../../src/core/str/traits.rs.html#333-339)[§](#method.index-2)

#### fn [index](../slice/trait.SliceIndex.html#tymethod.index)(self, slice: &[str](../primitive.str.html)) -> &Self::[Output](../slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, panicking
if out of bounds.

[Source](../../src/core/str/traits.rs.html#341-350)[§](#method.index_mut-2)

#### fn [index\_mut](../slice/trait.SliceIndex.html#tymethod.index_mut)(self, slice: &mut [str](../primitive.str.html)) -> &mut Self::[Output](../slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, panicking
if out of bounds.

1.96.0 · [Source](../../src/core/range.rs.html#70)[§](#impl-StructuralPartialEq-for-Range%3CIdx%3E)

### impl<Idx: [PartialEq](../cmp/trait.PartialEq.html "trait core::cmp::PartialEq")> [StructuralPartialEq](../marker/trait.StructuralPartialEq.html "trait core::marker::StructuralPartialEq") for [Range](struct.Range.html "struct core::range::Range")<Idx>

Auto Trait Implementations[§](#synthetic-implementations)
---------------------------------------------------------

[§](#impl-Freeze-for-Range%3CIdx%3E)

### impl<Idx> [Freeze](../marker/trait.Freeze.html "trait core::marker::Freeze") for [Range](struct.Range.html "struct core::range::Range")<Idx> where Idx: [Freeze](../marker/trait.Freeze.html "trait core::marker::Freeze"),

[§](#impl-RefUnwindSafe-for-Range%3CIdx%3E)

### impl<Idx> [RefUnwindSafe](../panic/trait.RefUnwindSafe.html "trait core::panic::RefUnwindSafe") for [Range](struct.Range.html "struct core::range::Range")<Idx> where Idx: [RefUnwindSafe](../panic/trait.RefUnwindSafe.html "trait core::panic::RefUnwindSafe"),

[§](#impl-Send-for-Range%3CIdx%3E)

### impl<Idx> [Send](../marker/trait.Send.html "trait core::marker::Send") for [Range](struct.Range.html "struct core::range::Range")<Idx> where Idx: [Send](../marker/trait.Send.html "trait core::marker::Send"),

[§](#impl-Sync-for-Range%3CIdx%3E)

### impl<Idx> [Sync](../marker/trait.Sync.html "trait core::marker::Sync") for [Range](struct.Range.html "struct core::range::Range")<Idx> where Idx: [Sync](../marker/trait.Sync.html "trait core::marker::Sync"),

[§](#impl-Unpin-for-Range%3CIdx%3E)

### impl<Idx> [Unpin](../marker/trait.Unpin.html "trait core::marker::Unpin") for [Range](struct.Range.html "struct core::range::Range")<Idx> where Idx: [Unpin](../marker/trait.Unpin.html "trait core::marker::Unpin"),

[§](#impl-UnsafeUnpin-for-Range%3CIdx%3E)

### impl<Idx> [UnsafeUnpin](../marker/trait.UnsafeUnpin.html "trait core::marker::UnsafeUnpin") for [Range](struct.Range.html "struct core::range::Range")<Idx> where Idx: [UnsafeUnpin](../marker/trait.UnsafeUnpin.html "trait core::marker::UnsafeUnpin"),

[§](#impl-UnwindSafe-for-Range%3CIdx%3E)

### impl<Idx> [UnwindSafe](../panic/trait.UnwindSafe.html "trait core::panic::UnwindSafe") for [Range](struct.Range.html "struct core::range::Range")<Idx> where Idx: [UnwindSafe](../panic/trait.UnwindSafe.html "trait core::panic::UnwindSafe"),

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

[Source](../../src/core/convert/mod.rs.html#790-792)[§](#method.from-2)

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