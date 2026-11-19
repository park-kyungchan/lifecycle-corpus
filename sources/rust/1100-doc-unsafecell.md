[Skip to main content](#main-content)

[UnsafeCell](#)
---------------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../core/index.html)

[core](../../core/index.html)1.100.0
------------------------------------

(0ef1bc386 2026-11-09)

[UnsafeCell](#)
---------------

### [Sections](#)

* [Aliasing rules](#aliasing-rules "Aliasing rules")
* [Memory layout](#memory-layout "Memory layout")
* [Examples](#examples "Examples")

### [Associated Functions](#implementations)

* [new](#method.new "new")
* [from\_mut](#method.from_mut "from_mut")
* [raw\_get](#method.raw_get "raw_get")

### [Methods](#implementations)

* [as\_mut\_unchecked](#method.as_mut_unchecked "as_mut_unchecked")
* [as\_ref\_unchecked](#method.as_ref_unchecked "as_ref_unchecked")
* [get](#method.get "get")
* [get\_mut](#method.get_mut "get_mut")
* [into\_inner](#method.into_inner "into_inner")
* [replace](#method.replace "replace")

### [Trait Implementations](#trait-implementations)

* [!Freeze](#impl-Freeze-for-UnsafeCell%3CT%3E "!Freeze")
* [!RefUnwindSafe](#impl-RefUnwindSafe-for-UnsafeCell%3CT%3E "!RefUnwindSafe")
* [!Sync](#impl-Sync-for-UnsafeCell%3CT%3E "!Sync")
* [CoerceUnsized<UnsafeCell<U>>](#impl-CoerceUnsized%3CUnsafeCell%3CU%3E%3E-for-UnsafeCell%3CT%3E "CoerceUnsized<UnsafeCell<U>>")
* [Debug](#impl-Debug-for-UnsafeCell%3CT%3E "Debug")
* [Default](#impl-Default-for-UnsafeCell%3CT%3E "Default")
* [DispatchFromDyn<UnsafeCell<U>>](#impl-DispatchFromDyn%3CUnsafeCell%3CU%3E%3E-for-UnsafeCell%3CT%3E "DispatchFromDyn<UnsafeCell<U>>")
* [From<T>](#impl-From%3CT%3E-for-UnsafeCell%3CT%3E "From<T>")

### [Auto Trait Implementations](#synthetic-implementations)

* [Send](#impl-Send-for-UnsafeCell%3CT%3E "Send")
* [Unpin](#impl-Unpin-for-UnsafeCell%3CT%3E "Unpin")
* [UnsafeUnpin](#impl-UnsafeUnpin-for-UnsafeCell%3CT%3E "UnsafeUnpin")
* [UnwindSafe](#impl-UnwindSafe-for-UnsafeCell%3CT%3E "UnwindSafe")

### [Blanket Implementations](#blanket-implementations)

* [Any](#impl-Any-for-T "Any")
* [Borrow<T>](#impl-Borrow%3CT%3E-for-T "Borrow<T>")
* [BorrowMut<T>](#impl-BorrowMut%3CT%3E-for-T "BorrowMut<T>")
* [From<T>](#impl-From%3CT%3E-for-T "From<T>")
* [Into<U>](#impl-Into%3CU%3E-for-T "Into<U>")
* [TryFrom<U>](#impl-TryFrom%3CU%3E-for-T "TryFrom<U>")
* [TryInto<U>](#impl-TryInto%3CU%3E-for-T "TryInto<U>")

[In core::cell](index.html)
---------------------------

[core](../index.html)::[cell](index.html)

Struct UnsafeCell Copy item path
================================

1.6.0 · [Source](../../src/core/cell.rs.html#2311-2313)

```
#[repr(transparent)]

pub struct UnsafeCell<T: ?Sized> { /* private fields */ }
```

Expand description

The core primitive for interior mutability in Rust.

If you have a reference `&T`, then normally in Rust the compiler performs optimizations based on
the knowledge that `&T` points to immutable data. Mutating that data, for example through an
alias or by transmuting a `&T` into a `&mut T`, is considered undefined behavior.
`UnsafeCell<T>` opts-out of the immutability guarantee for `&T`: a shared reference
`&UnsafeCell<T>` may point to data that is being mutated. This is called “interior mutability”.

All other types that allow internal mutability, such as [`Cell<T>`](struct.Cell.html "struct core::cell::Cell") and [`RefCell<T>`](struct.RefCell.html "struct core::cell::RefCell"), internally
use `UnsafeCell` to wrap their data.

Note that only the immutability guarantee for shared references is affected by `UnsafeCell`. The
uniqueness guarantee for mutable references is unaffected. As explained below, for the duration
of the lifetime of an `&mut`, no other reference may exist and no pointer may be used to access
that memory; this applies even with `UnsafeCell<T>`.

`UnsafeCell` does nothing to avoid data races; they are still undefined behavior. If multiple
threads have access to the same `UnsafeCell`, they must follow the usual rules of the
[concurrent memory model](../sync/atomic/index.html#memory-model-for-atomic-accesses): conflicting non-synchronized accesses must be done via the APIs in
[`core::sync::atomic`](../sync/atomic/index.html "mod core::sync::atomic").

The `UnsafeCell` API itself is technically very simple: [`.get()`](struct.UnsafeCell.html#method.get "method core::cell::UnsafeCell::get") gives you a raw pointer
`*mut T` to its contents. It is up to *you* as the abstraction designer to use that raw pointer
correctly.

[§](#aliasing-rules)Aliasing rules
----------------------------------

The precise Rust aliasing rules are somewhat in flux, but the main points are not contentious:

* If you create a safe reference with lifetime `'a` (either a `&T` or `&mut T` reference), then
  you must not access the data in any way that contradicts that reference for the remainder of
  `'a`, and you must not create any contradicting references. For example, this means that if
  you take the `*mut T` from an `UnsafeCell<T>` and cast it to a `&T`, then the data in `T` must
  remain immutable (modulo any `UnsafeCell` data found within `T`, of course) until that
  reference’s lifetime expires, and no `&mut` reference to this data may be created. Similarly,
  if you create a `&mut T` reference, then you must not access the data within the `UnsafeCell`
  with any other pointer/reference until that reference expires, and no reference of any kind
  may be created.
* For both `&T` without `UnsafeCell<_>` and `&mut T`, you must also not deallocate the data
  until the reference expires. As a special exception, given a `&T`, any part of it that is
  inside an `UnsafeCell<_>` may be deallocated during the lifetime of the reference, after the
  last time the reference is used (dereferenced or reborrowed). Since you cannot deallocate a part
  of what a reference points to, this means the memory a `&T` points to can be deallocated only if
  *every part of it* (including padding) is inside an `UnsafeCell`.

However, whenever a `&UnsafeCell<T>` is constructed or dereferenced, it must still point to
live memory and the compiler is allowed to insert spurious reads if it can prove that this
memory has not yet been deallocated.

To assist with proper design, the following scenarios are explicitly declared legal
for single-threaded code:

1. A `&T` reference can be released to safe code and there it can co-exist with other `&T`
   references, but not with a `&mut T`
2. A `&mut T` reference may be released to safe code provided neither other `&mut T` nor `&T`
   co-exist with it. A `&mut T` must always be unique.

Note that whilst mutating the contents of a `&UnsafeCell<T>` (even while other
`&UnsafeCell<T>` references alias the cell) is
ok (provided you enforce the above invariants some other way), it is still undefined behavior
to have aliasing `&mut UnsafeCell<T>` (or aliasing `&mut` of *any* type). That is, `UnsafeCell` is a wrapper
designed to have a special interaction with *shared* accesses (*i.e.*, through an
`&UnsafeCell<_>` reference); there is no magic whatsoever when dealing with *exclusive*
accesses (*e.g.*, through a `&mut UnsafeCell<_>`): neither the cell nor the wrapped value
may be aliased for the duration of that `&mut` borrow.
This is showcased by the [`.get_mut()`](struct.UnsafeCell.html#method.get_mut "method core::cell::UnsafeCell::get_mut") accessor, which is a *safe* getter that yields
a `&mut T`.

[§](#memory-layout)Memory layout
--------------------------------

`UnsafeCell<T>` has the same in-memory representation as its inner type `T`. A consequence
of this guarantee is that it is possible to convert between `T` and `UnsafeCell<T>`.
Special care has to be taken when converting a nested `T` inside of an `Outer<T>` type
to an `Outer<UnsafeCell<T>>` type: this is not sound when the `Outer<T>` type enables [niche](https://rust-lang.github.io/unsafe-code-guidelines/glossary.html#niche)
optimizations. For example, the type `Option<NonNull<u8>>` is typically 8 bytes large on
64-bit platforms, but the type `Option<UnsafeCell<NonNull<u8>>>` takes up 16 bytes of space.
Therefore this is not a valid conversion, despite `NonNull<u8>` and `UnsafeCell<NonNull<u8>>>`
having the same memory layout. This is because `UnsafeCell` disables niche optimizations in
order to avoid its interior mutability property from spreading from `T` into the `Outer` type,
thus this can cause distortions in the type size in these cases.

The following examples make use of this guarantee:

```
/// # Safety
/// The caller must not call `get_mut_unchecked` again (on any alias of `ptr`) for the duration
/// of the lifetime of the returned reference.
unsafe fn get_mut_unchecked<T>(ptr: &UnsafeCell<T>) -> &mut T {
  let t = ptr as *const UnsafeCell<T> as *mut T;
  unsafe { &mut *t }
}
```

```
fn get_shared<T>(ptr: &mut T) -> &UnsafeCell<T> {
  let t = ptr as *mut T as *const UnsafeCell<T>;
  // SAFETY: `T` and `UnsafeCell<T>` have the same memory layout
  unsafe { &*t }
}
```

[§](#examples)Examples
----------------------

Here is an example showcasing how to soundly mutate the contents of an `UnsafeCell<_>` despite
there being multiple references aliasing the cell:

```
use std::cell::UnsafeCell;

let x: UnsafeCell<i32> = 42.into();
// Get multiple / concurrent / shared references to the same `x`.
let (p1, p2): (&UnsafeCell<i32>, &UnsafeCell<i32>) = (&x, &x);

unsafe {
    // SAFETY: within this scope there are no other references to `x`'s contents,
    // so ours is effectively unique.
    let p1_exclusive: &mut i32 = &mut *p1.get(); // -- borrow --+
    *p1_exclusive += 27; //                                     |
} // <---------- cannot go beyond this point -------------------+

unsafe {
    // SAFETY: within this scope nobody expects to have exclusive access to `x`'s contents,
    // so we can have multiple shared accesses concurrently.
    let p2_shared: &i32 = &*p2.get();
    assert_eq!(*p2_shared, 42 + 27);
    let p1_shared: &i32 = &*p1.get();
    assert_eq!(*p1_shared, *p2_shared);
}
```

The following example showcases the fact that exclusive access to an `UnsafeCell<T>`
implies exclusive access to its `T`:

```
#![forbid(unsafe_code)]
// with exclusive accesses, `UnsafeCell` is a transparent no-op wrapper, so no need for
// `unsafe` here.
use std::cell::UnsafeCell;

let mut x: UnsafeCell<i32> = 42.into();

// Get a compile-time-checked unique reference to `x`.
let p_unique: &mut UnsafeCell<i32> = &mut x;
// With an exclusive reference, we can mutate the contents for free.
*p_unique.get_mut() = 0;
// Or, equivalently:
x = UnsafeCell::new(0);

// When we own the value, we can extract the contents for free.
let contents: i32 = x.into_inner();
assert_eq!(contents, 0);
```

Implementations[§](#implementations)
------------------------------------

[Source](../../src/core/cell.rs.html#2318-2386)[§](#impl-UnsafeCell%3CT%3E)

### impl<T> [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T>

1.0.0 (const: 1.32.0) · [Source](../../src/core/cell.rs.html#2334-2336)

#### pub const fn [new](#method.new)(value: T) -> [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T>

Constructs a new instance of `UnsafeCell` which will wrap the specified
value.

All access to the inner value through `&UnsafeCell<T>` requires `unsafe` code.

##### [§](#examples-1)Examples

```
use std::cell::UnsafeCell;

let uc = UnsafeCell::new(5);
```

1.0.0 (const: 1.83.0) · [Source](../../src/core/cell.rs.html#2353-2355)

#### pub const fn [into\_inner](#method.into_inner)(self) -> T

Unwraps the value, consuming the cell.

##### [§](#examples-2)Examples

```
use std::cell::UnsafeCell;

let uc = UnsafeCell::new(5);

let five = uc.into_inner();
```

1.100.0 (const: 1.100.0) · [Source](../../src/core/cell.rs.html#2382-2385)

#### pub const unsafe fn [replace](#method.replace)(&self, value: T) -> T

Replace the value in this `UnsafeCell` and return the old value.

##### [§](#safety)Safety

The caller must take care to avoid aliasing and data races.

* It is Undefined Behavior to allow calls to race with
  any other access to the wrapped value.
* It is Undefined Behavior to call this while any other
  reference(s) to the wrapped value are alive.

##### [§](#examples-3)Examples

```
use std::cell::UnsafeCell;

let uc = UnsafeCell::new(5);

let old = unsafe { uc.replace(10) };
assert_eq!(old, 5);
```

[Source](../../src/core/cell.rs.html#2388-2557)[§](#impl-UnsafeCell%3CT%3E-1)

### impl<T: ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized")> [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T>

1.84.0 (const: 1.84.0) · [Source](../../src/core/cell.rs.html#2405-2408)

#### pub const fn [from\_mut](#method.from_mut)(value: [&mut T](../primitive.reference.html)) -> &mut [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T>

Converts from `&mut T` to `&mut UnsafeCell<T>`.

##### [§](#examples-4)Examples

```
use std::cell::UnsafeCell;

let mut val = 42;
let uc = UnsafeCell::from_mut(&mut val);

*uc.get_mut() -= 1;
assert_eq!(*uc.get_mut(), 41);
```

1.0.0 (const: 1.32.0) · [Source](../../src/core/cell.rs.html#2434-2438)

#### pub const fn [get](#method.get)(&self) -> [\*mut T](../primitive.pointer.html)

Gets a mutable pointer to the wrapped value.

This can be cast to a pointer of any kind. When creating (shared or mutable) references, you
must uphold the aliasing rules; see [the type-level docs](struct.UnsafeCell.html#aliasing-rules "struct core::cell::UnsafeCell") for
more discussion and caveats.

This is equivalent to casting `self` to a raw pointer and then casting that raw
pointer to `*mut T`.

##### [§](#examples-5)Examples

```
use std::cell::UnsafeCell;

let uc = UnsafeCell::new(5);

let five = uc.get();
```

1.50.0 (const: 1.83.0) · [Source](../../src/core/cell.rs.html#2458-2460)

#### pub const fn [get\_mut](#method.get_mut)(&mut self) -> [&mut T](../primitive.reference.html)

Returns a mutable reference to the underlying data.

This call borrows the `UnsafeCell` mutably (at compile-time) which
guarantees that we possess the only reference.

##### [§](#examples-6)Examples

```
use std::cell::UnsafeCell;

let mut c = UnsafeCell::new(5);
*c.get_mut() += 1;

assert_eq!(*c.get_mut(), 6);
```

1.56.0 (const: 1.56.0) · [Source](../../src/core/cell.rs.html#2495-2499)

#### pub const fn [raw\_get](#method.raw_get)(this: [\*const](../primitive.pointer.html) Self) -> [\*mut T](../primitive.pointer.html)

Gets a mutable pointer to the wrapped value.
The difference from [`get`](struct.UnsafeCell.html#method.get "method core::cell::UnsafeCell::get") is that this function accepts a raw pointer,
which is useful to avoid the creation of temporary references.

This can be cast to a pointer of any kind. When creating (shared or mutable) references, you
must uphold the aliasing rules; see [the type-level docs](struct.UnsafeCell.html#aliasing-rules "struct core::cell::UnsafeCell") for
more discussion and caveats.

This is equivalent to casting `this` to `*mut T`.

##### [§](#examples-7)Examples

Gradual initialization of an `UnsafeCell` requires `raw_get`, as
calling `get` would require creating a reference to uninitialized data:

```
use std::cell::UnsafeCell;
use std::mem::MaybeUninit;

let m = MaybeUninit::<UnsafeCell<i32>>::uninit();
unsafe { UnsafeCell::raw_get(m.as_ptr()).write(5); }
// avoid below which references to uninitialized data
// unsafe { UnsafeCell::get(&*m.as_ptr()).write(5); }
let uc = unsafe { m.assume_init() };

assert_eq!(uc.into_inner(), 5);
```

1.100.0 (const: 1.100.0) · [Source](../../src/core/cell.rs.html#2524-2527)

#### pub const unsafe fn [as\_ref\_unchecked](#method.as_ref_unchecked)(&self) -> [&T](../primitive.reference.html)

Get a shared reference to the value within the `UnsafeCell`.

##### [§](#safety-1)Safety

* It is Undefined Behavior to call this while any mutable
  reference to the wrapped value is alive.
* Mutating the wrapped value while the returned
  reference is alive is Undefined Behavior.

##### [§](#examples-8)Examples

```
use std::cell::UnsafeCell;

let uc = UnsafeCell::new(5);

let val = unsafe { uc.as_ref_unchecked() };
assert_eq!(val, &5);
```

1.100.0 (const: 1.100.0) · [Source](../../src/core/cell.rs.html#2553-2556)

#### pub const unsafe fn [as\_mut\_unchecked](#method.as_mut_unchecked)(&self) -> [&mut T](../primitive.reference.html)

Get an exclusive reference to the value within the `UnsafeCell`.

##### [§](#safety-2)Safety

* It is Undefined Behavior to call this while any other
  reference(s) to the wrapped value are alive.
* Mutating the wrapped value through other means while the
  returned reference is alive is Undefined Behavior.

##### [§](#examples-9)Examples

```
use std::cell::UnsafeCell;

let uc = UnsafeCell::new(5);

unsafe { *uc.as_mut_unchecked() += 1; }
assert_eq!(uc.into_inner(), 6);
```

Trait Implementations[§](#trait-implementations)
------------------------------------------------

[Source](../../src/core/marker.rs.html#909)[§](#impl-Freeze-for-UnsafeCell%3CT%3E)

### impl<T: [PointeeSized](../marker/trait.PointeeSized.html "trait core::marker::PointeeSized")> ![Freeze](../marker/trait.Freeze.html "trait core::marker::Freeze") for [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T>

1.9.0 · [Source](../../src/core/panic/unwind_safe.rs.html#201)[§](#impl-RefUnwindSafe-for-UnsafeCell%3CT%3E)

### impl<T: ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized")> ![RefUnwindSafe](../panic/trait.RefUnwindSafe.html "trait core::panic::RefUnwindSafe") for [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T>

1.0.0 · [Source](../../src/core/cell.rs.html#2316)[§](#impl-Sync-for-UnsafeCell%3CT%3E)

### impl<T: ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized")> ![Sync](../marker/trait.Sync.html "trait core::marker::Sync") for [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T>

[Source](../../src/core/cell.rs.html#2578)[§](#impl-CoerceUnsized%3CUnsafeCell%3CU%3E%3E-for-UnsafeCell%3CT%3E)

### impl<T: [CoerceUnsized](../ops/trait.CoerceUnsized.html "trait core::ops::CoerceUnsized")<U>, U> [CoerceUnsized](../ops/trait.CoerceUnsized.html "trait core::ops::CoerceUnsized")<[UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<U>> for [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T>

1.9.0 · [Source](../../src/core/fmt/mod.rs.html#3180-3184)[§](#impl-Debug-for-UnsafeCell%3CT%3E)

### impl<T: ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized")> [Debug](../fmt/trait.Debug.html "trait core::fmt::Debug") for [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T>

[Source](../../src/core/fmt/mod.rs.html#3181-3183)[§](#method.fmt)

#### fn [fmt](../fmt/trait.Debug.html#tymethod.fmt)(&self, f: &mut [Formatter](../fmt/struct.Formatter.html "struct core::fmt::Formatter")<'\_>) -> [Result](../fmt/type.Result.html "type core::fmt::Result")

Formats the value using the given formatter. [Read more](../fmt/trait.Debug.html#tymethod.fmt)

1.10.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143894 "Tracking issue for const_default")) · [Source](../../src/core/cell.rs.html#2561-2566)[§](#impl-Default-for-UnsafeCell%3CT%3E)

### impl<T: [Default](../default/trait.Default.html "trait core::default::Default")> [Default](../default/trait.Default.html "trait core::default::Default") for [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T>

[Source](../../src/core/cell.rs.html#2563-2565)[§](#method.default)

#### fn [default](../default/trait.Default.html#tymethod.default)() -> [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T>

Creates an `UnsafeCell`, with the `Default` value for T.

[Source](../../src/core/cell.rs.html#2588)[§](#impl-DispatchFromDyn%3CUnsafeCell%3CU%3E%3E-for-UnsafeCell%3CT%3E)

### impl<T: [DispatchFromDyn](../ops/trait.DispatchFromDyn.html "trait core::ops::DispatchFromDyn")<U>, U> [DispatchFromDyn](../ops/trait.DispatchFromDyn.html "trait core::ops::DispatchFromDyn")<[UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<U>> for [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T>

1.12.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143773 "Tracking issue for const_convert")) · [Source](../../src/core/cell.rs.html#2570-2575)[§](#impl-From%3CT%3E-for-UnsafeCell%3CT%3E)

### impl<T> [From](../convert/trait.From.html "trait core::convert::From")<T> for [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T>

[Source](../../src/core/cell.rs.html#2572-2574)[§](#method.from)

#### fn [from](../convert/trait.From.html#tymethod.from)(t: T) -> [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T>

Creates a new `UnsafeCell<T>` containing the given value.

Auto Trait Implementations[§](#synthetic-implementations)
---------------------------------------------------------

[§](#impl-Send-for-UnsafeCell%3CT%3E)

### impl<T> [Send](../marker/trait.Send.html "trait core::marker::Send") for [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T> where T: [Send](../marker/trait.Send.html "trait core::marker::Send") + ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized"),

[§](#impl-Unpin-for-UnsafeCell%3CT%3E)

### impl<T> [Unpin](../marker/trait.Unpin.html "trait core::marker::Unpin") for [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T> where T: [Unpin](../marker/trait.Unpin.html "trait core::marker::Unpin") + ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized"),

[§](#impl-UnsafeUnpin-for-UnsafeCell%3CT%3E)

### impl<T> [UnsafeUnpin](../marker/trait.UnsafeUnpin.html "trait core::marker::UnsafeUnpin") for [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T> where T: [UnsafeUnpin](../marker/trait.UnsafeUnpin.html "trait core::marker::UnsafeUnpin") + ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized"),

[§](#impl-UnwindSafe-for-UnsafeCell%3CT%3E)

### impl<T> [UnwindSafe](../panic/trait.UnwindSafe.html "trait core::panic::UnwindSafe") for [UnsafeCell](struct.UnsafeCell.html "struct core::cell::UnsafeCell")<T> where T: [UnwindSafe](../panic/trait.UnwindSafe.html "trait core::panic::UnwindSafe") + ?[Sized](../marker/trait.Sized.html "trait core::marker::Sized"),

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

[Source](../../src/core/convert/mod.rs.html#787-793)[§](#impl-From%3CT%3E-for-T)

### impl<T> [From](../convert/trait.From.html "trait core::convert::From")<T> for T

[Source](../../src/core/convert/mod.rs.html#790-792)[§](#method.from-1)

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