---
title: "Rust 1.100.0 Core & Std API Reference"
description: "Exact rustdoc API signatures, trait implementations, safety contracts, and official examples for ! (never), Infallible = !, DropGuard, Allocator + Box/Vec custom allocators, conjure_zst, UnsafeCell helpers, and Windows CommandExt::show_window."
date: "2026-11-18"
source_urls:
  - "https://doc.rust-lang.org/std/primitive.never.html"
  - "https://doc.rust-lang.org/core/convert/type.Infallible.html"
  - "https://doc.rust-lang.org/core/mem/struct.DropGuard.html"
  - "https://raw.githubusercontent.com/rust-lang/rust/master/library/core/src/mem/drop_guard.rs"
  - "https://doc.rust-lang.org/alloc/alloc/trait.Allocator.html"
  - "https://doc.rust-lang.org/core/alloc/struct.AllocError.html"
  - "https://doc.rust-lang.org/std/boxed/struct.Box.html"
  - "https://doc.rust-lang.org/std/vec/struct.Vec.html"
  - "https://github.com/rust-lang/rust/pull/156882"
  - "https://goals.rust-lang.org/2026/allocators-1.0.html"
  - "https://doc.rust-lang.org/core/mem/fn.conjure_zst.html"
  - "https://doc.rust-lang.org/core/cell/struct.UnsafeCell.html"
  - "https://github.com/rust-lang/rust/pull/159730"
  - "https://doc.rust-lang.org/std/os/windows/process/trait.CommandExt.html"
raw_sources:
  - "sources/rust/1100-doc-never.md"
  - "sources/rust/1100-doc-infallible-type.md"
  - "sources/rust/1100-doc-never-fallback.md"
  - "sources/rust/1100-doc-dropguard.md"
  - "sources/rust/1100-src-drop_guard.txt"
  - "sources/rust/1100-doc-alloc-allocator.md"
  - "sources/rust/1100-doc-allocerror.md"
  - "sources/rust/1100-doc-box.md"
  - "sources/rust/1100-doc-vec.md"
  - "sources/rust/1100-pr-156882.md"
  - "sources/rust/1100-goal-allocators-1.0.md"
  - "sources/rust/1100-doc-conjure-zst.md"
  - "sources/rust/1100-doc-unsafecell.md"
  - "sources/rust/1100-pr-159730.md"
  - "sources/rust/1100-doc-commandext.md"
category: "Primary Source — Rust 1.100.0 Std/Core API Reference"
summary: "Exact Rust 1.100.0 rustdoc signatures, trait implementations, safety invariants, edge cases, and official code examples for the core/std APIs stabilized in 1.100.0."
---

# Rust 1.100.0 Core & Std API Reference

> [!NOTE]
> **Provenance**: All signatures, trait implementations, safety requirements, and examples below are verified directly against Rust `1.100.0 (0ef1bc386 2026-11-09)` rustdoc HTML/markdown captures and `library/core` source stored in `sources/rust/1100-*`.

---

## 1. Never Type (`!`, `std::primitive::never`)

- **Stabilized in**: `1.100.0` (can now be named in all type positions, not only `-> !`).
- **Semantics**: `!` is the canonical uninhabited type representing diverging computations (`return`, `break`, `continue`, `become`, infinite `loop`, `panic!`, `std::process::exit`). Any code following an expression of type `!` is unreachable.

### 1.1 Never-to-Any Coercion & All-Edition Fallback
- `!` implicitly coerces to any type `T` at coercion sites (distinct from user-defined empty enums `enum Void {}`, which do not coerce).
- As of Rust `1.100.0`, never-to-any coercions fall back to `!` instead of `()` across **all editions** (`2015`, `2018`, `2021`, `2024`), and `dependency_on_unit_never_type_fallback` was removed.
- **`!` as `impl Trait`**: Returning `todo!()` from `-> impl Iterator<Item = f32>` fails with `E0277: '!' is not an iterator` because the hidden return type infers as `!`. Fix by casting `!` to a concrete implementing type: `todo!() as std::iter::Empty<_>`.

### 1.2 Infallible Errors & Exhaustive Pattern Matching
Because `!` has no values, `Err(!)` cannot be constructed and can be omitted in exhaustive matches and irrefutable `let` bindings. Note that `Option<!>` remains inhabited via `None`:

```rust
use std::str::FromStr;

fn infallible_unwrap<T>(res: Result<T, !>) -> T {
    let Ok(v) = res;
    v
}

// Compatible with traits using `type Err = Infallible` because `Infallible = !`
let Ok(s) = String::from_str("hello");

enum Void {}
enum Onomatopoeias {
    Miu(!),             // uninhabited -> omitted from match
    Nya(u32, !),        // any uninhabited field makes variant uninhabited
    Mjau(Void),         // other uninhabited types behave the same
    Miaow,
    Myaaoo(Option<!>),  // inhabited via `None`
}

let _ = |x: Onomatopoeias| match x {
    Onomatopoeias::Miaow => 0,
    Onomatopoeias::Myaaoo(None) => 1,
};
```

### 1.3 Trait Implementations on `!`
- **Stabilized in `1.100.0`**:
  - `impl<T: ?Sized> AsMut<T> for !` (`fn as_mut(&mut self) -> &mut T`)
  - `impl<T: ?Sized> AsRef<T> for !` (`fn as_ref(&self) -> &T`)
  - `impl Clone for !` (`fn clone(&self) -> !`; `const` unstable `#142757`)
  - `impl Copy for !`
  - `impl Debug for !`
  - `impl Display for !`
  - `impl Eq for !` (`const` unstable `#143800`)
  - `impl Error for !`
  - `impl From<!> for TryFromIntError` (`const` unstable `#143773`)
  - `impl Ord for !` (`const` unstable `#143800`)
  - `impl PartialEq for !` (`const` unstable `#143800`)
  - `impl PartialOrd for !` (`const` unstable `#143800`)
- **Previously stabilized**:
  - `impl From<!> for TryFromSliceError` (`1.36.0`)
  - `impl Hash for !` (`1.29.0`)
  - `impl Not for !` (`type Output = !`, `1.60.0`)
  - `impl Termination for !` (`1.61.0`)
- **Auto traits**: `Freeze`, `RefUnwindSafe`, `Send`, `Sync`, `Unpin`, `UnsafeUnpin`, `UnwindSafe`.
- **Intentionally NOT implemented**: `Default` (would require `default()` to diverge via panic or infinite loop), `Iterator`.

---

## 2. `core::convert::Infallible`

- **Module path**: `core::convert::Infallible` (re-exported as `std::convert::Infallible`).
- **Definition**:
  ```rust
  pub type Infallible = !;
  ```
- **Compatibility & Guidance**:
  - Blanket `TryFrom<U> for T where U: Into<T>` defines `type Error = Infallible;` (equivalent to `!` in `1.100.0+`).
  - Official rustdoc note: *"Since `!` (the 'never' type) was stabilized in Rust 1.100.0, it is preferred to use `!` directly unless targeting older Rust versions. `Infallible` may be deprecated in a future Rust version."*

---

## 3. `core::mem::DropGuard`

- **Module path**: `core::mem::DropGuard` (re-exported as `std::mem::DropGuard`), stabilized in `1.100.0`.
- **Definition** (`core/src/mem/drop_guard.rs`):
  ```rust
  pub struct DropGuard<T, F>
  where
      F: FnOnce(T),
  { /* private fields */ }
  ```

### 3.1 Associated Functions & Methods
```rust
impl<T, F> DropGuard<T, F>
where
    F: FnOnce(T),
{
    #[must_use]
    pub fn new(inner: T, f: F) -> Self; // const: unstable (`const_drop_guard`)

    pub fn dismiss(guard: Self) -> T;   // const: unstable (`const_drop_guard`)
}
```
- **Why `dismiss` is an associated function (`DropGuard::dismiss(guard)`)**: Deliberately not a method so it cannot collide with `DerefMut`-resolved methods on the wrapped `T`.
- **Why `dismiss` is preferred over `mem::forget`**: Internally `dismiss` wraps `guard` in `ManuallyDrop`, takes `guard.inner`, and then calls `ManuallyDrop::drop(&mut guard.f)` *after* extracting `inner` (so even if dropping `f` panics, `value` is still dropped during unwinding), returning `T` and dropping any resources captured by `f` instead of leaking them.
- **`#[must_use]` on `DropGuard::new`**: Prevents accidentally creating a temporary guard that runs `f` immediately on the same statement.

### 3.2 Trait Implementations
- `impl<T, F: FnOnce(T)> Deref for DropGuard<T, F>` (`type Target = T`, `fn deref(&self) -> &T`)
- `impl<T, F: FnOnce(T)> DerefMut for DropGuard<T, F>` (`fn deref_mut(&mut self) -> &mut T`)
- `impl<T, F: FnOnce(T)> Drop for DropGuard<T, F>` (takes `inner` and `f` from `ManuallyDrop` and calls `f(inner)`)
- `impl<T: Debug, F: FnOnce(T)> Debug for DropGuard<T, F>` (delegates to `Debug::fmt(&**self, f)`)
- **Auto traits** (when `T` and `F` implement them): `Freeze`, `RefUnwindSafe`, `Send`, `Sync`, `Unpin`, `UnsafeUnpin`, `UnwindSafe`.

### 3.3 Official Examples
Basic inline destructor (`DropGuard` docs):
```rust
use std::mem::DropGuard;

{
    let s = String::from("Chashu likes tuna");
    let mut s = DropGuard::new(s, |s| println!("{s}"));
    s.push_str("!!!");
    // Guard drops here, printing: "Chashu likes tuna!!!"
}
```

Transaction / rollback pattern on early `?` return or panic (Rust `1.100.0` release announcement):
```rust
use std::mem::DropGuard;
use std::num::ParseIntError;

/// Attempt to parse all `strings` and push them into `nums`.
/// If parsing any of them fails, `nums` remains unchanged.
fn parse_all(nums: &mut Vec<u32>, strings: &[&str]) -> Result<(), ParseIntError> {
    let len = nums.len();
    let mut nums = DropGuard::new(nums, move |nums| {
        nums.truncate(len);    // 1. Roll back on early `?` return or unwind
    });

    for s in strings {
        nums.push(s.parse()?); // 2. DerefMut forwards to `&mut Vec<u32>`
    }

    DropGuard::dismiss(nums);  // 3. Commit without running the rollback closure
    Ok(())
}
```

---

## 4. `core::alloc::Allocator` & `Box` / `Vec` Custom Allocator APIs

- **Stabilized in**: `1.100.0` (`#156882`, `const`: unstable `#79597`).
- **Module paths**:
  - `core::alloc::{Allocator, AllocError}` (re-exported at `alloc::alloc::*` and `std::alloc::*`)
  - `alloc::alloc::Global` (re-exported at `std::alloc::Global`)
  - `std::alloc::System` (existed since `1.28.0`; `Allocator` impl stabilized in `1.100.0`)

### 4.1 `AllocError` & `Allocator` Signatures
```rust
// Clone, Copy, Debug, Display, Eq, Error, PartialEq, StructuralPartialEq
pub struct AllocError;

pub unsafe trait Allocator {
    // Required methods
    fn allocate(&self, layout: Layout) -> Result<NonNull<[u8]>, AllocError>;
    unsafe fn deallocate(&self, ptr: NonNull<u8>, layout: Layout);

    // Provided methods
    fn allocate_zeroed(&self, layout: Layout) -> Result<NonNull<[u8]>, AllocError> { ... }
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
- **Dyn compatibility**: `Allocator` **is** dyn-compatible (`&dyn Allocator` is valid). `by_ref` was removed before stabilization because `impl<A: Allocator + ?Sized> Allocator for &A` covers `&alloc`.

### 4.2 Stabilized `Allocator` Implementors (`1.100.0`)
- `impl Allocator for Global`
- `impl Allocator for System`
- `impl<A: Allocator + ?Sized> Allocator for &A`
- `impl<A: Allocator + ?Sized> Allocator for &mut A`
- `impl<T: ?Sized + Allocator, A: Allocator> Allocator for Box<T, A>`
- `impl<T: ?Sized + Allocator, A: Allocator> Allocator for Rc<T, A>`
- `impl<T: ?Sized + Allocator, A: Allocator> Allocator for Arc<T, A>`

### 4.3 `Allocator` Safety Contract & Edge Cases
1. **Zero-sized allocations**: Unlike `GlobalAlloc`, `Allocator` explicitly allows `layout.size() == 0`. Implementations atop allocators that return null or fail on size 0 (e.g., `libc::malloc`) must intercept size-0 requests and return a valid dangling `NonNull<[u8]>`.
2. **No unwinding**: None of `allocate`, `allocate_zeroed`, `deallocate`, `grow`, `grow_zeroed`, `shrink`, nor dropping the allocator (`Drop` / drop glue) may unwind.
3. **Equivalence**: Equivalence is reflexive, symmetric, and transitive, and is preserved by moves, subtyping, unsizing, and trait upcasting.
   - All `Global` instances are mutually equivalent; all `System` instances are mutually equivalent; `&A`, `&mut A`, `Box<A, _>`, `Rc<A, _>`, `Arc<A, _>` are equivalent to the inner `A`.
   - **`Global` and `System` are NOT equivalent to each other** (memory allocated by `Global` must not be passed to `System::deallocate` or vice versa).
4. **Invalidation**: A currently allocated block is invalidated when passed to `deallocate`, passed to `grow`/`grow_zeroed`/`shrink` returning `Ok` (even if grown/shrunk in-place: the old `ptr` is invalidated and only the returned `NonNull<[u8]>` is valid; on `Err`, the old block remains valid and unaltered), or when for *all* equivalent allocators either the destructor runs, the allocator is mutated via untrusted `&mut`, or a lifetime in the allocator's type expires.
5. **Memory fitting & address-space bounds**: Returned blocks with base `p` and size `n` must satisfy `p as usize + n <= usize::MAX` and be disjoint. For `deallocate`/`grow`/`shrink`, `layout.align()` must equal the block's allocation alignment, and `layout.size()` must lie in `min..=max` (requested size .. actual returned slice length).
6. **Memory ownership**: Implementors must not read, write, or deallocate currently allocated memory; it is immediate UB for `deallocate` to free backing memory that invalidates `&self`.

### 4.4 `Box<T, A = Global>` Stabilized `1.100.0` Methods
```rust
pub struct Box<T: ?Sized, A: Allocator = Global>(/* private fields */);

impl<T, A: Allocator> Box<T, A> {
    pub fn new_in(x: T, alloc: A) -> Box<T, A>;
    pub fn take(boxed: Box<T, A>) -> (T, Box<MaybeUninit<T>, A>);
    pub fn map<U>(this: Box<T, A>, f: impl FnOnce(T) -> U) -> Box<U, A>;
}

impl<T: ?Sized, A: Allocator> Box<T, A> {
    pub unsafe fn from_raw_in(raw: *mut T, alloc: A) -> Box<T, A>;
    pub unsafe fn from_non_null_in(raw: NonNull<T>, alloc: A) -> Box<T, A>;
    pub fn into_raw_with_allocator(b: Box<T, A>) -> (*mut T, A);
    pub fn into_non_null_with_allocator(b: Box<T, A>) -> (NonNull<T>, A);
    pub fn allocator(b: &Box<T, A>) -> &A;
}
```
Note: `into_raw_with_allocator`, `into_non_null_with_allocator`, `allocator`, `take`, and `map` are associated functions (`Box::allocator(&b)`) to avoid method-resolution conflicts with `T`.

Official round-trip example:
```rust
use std::alloc::System;

let x = Box::new_in(String::from("Hello"), System);
let (non_null, alloc) = Box::into_non_null_with_allocator(x);
let x = unsafe { Box::from_non_null_in(non_null, alloc) };
```

### 4.5 `Vec<T, A = Global>` Stabilized `1.100.0` Methods
```rust
pub struct Vec<T, A: Allocator = Global> { /* private fields */ }

impl<T, A: Allocator> Vec<T, A> {
    pub fn new_in(alloc: A) -> Vec<T, A>;
    pub fn with_capacity_in(capacity: usize, alloc: A) -> Vec<T, A>;
    pub unsafe fn from_raw_parts_in(
        ptr: *mut T,
        length: usize,
        capacity: usize,
        alloc: A,
    ) -> Vec<T, A>;
    pub unsafe fn from_parts_in(
        ptr: NonNull<T>,
        length: usize,
        capacity: usize,
        alloc: A,
    ) -> Vec<T, A>;
    pub fn into_raw_parts_with_allocator(self) -> (*mut T, usize, usize, A);
    pub fn into_parts_with_allocator(self) -> (NonNull<T>, usize, usize, A);
    pub fn allocator(&self) -> &A;
}
```
*(Also stabilized in `1.100.0` on `Vec<T>` with `Global`: `pub fn from_fn<F: FnMut(usize) -> T>(length: usize, f: F) -> Vec<T>`.)*

Official `Vec` round-trip example:
```rust
use std::alloc::System;

let mut v: Vec<i32, System> = Vec::new_in(System);
v.push(-1);
v.push(0);
v.push(1);

let (ptr, len, cap, alloc) = v.into_parts_with_allocator();
let rebuilt = unsafe {
    let ptr = ptr.cast::<u32>();
    Vec::from_parts_in(ptr, len, cap, alloc)
};
assert_eq!(rebuilt, [4294967295, 0, 1]);
```

### 4.6 Remaining Scope (`allocator_ext` `#163177` & `Allocators 1.0`)
The `1.100.0` stabilization is an MVP (`#156882`). Items left unstable under `#![feature(allocator_ext)]` (`#163177`) include:
- Fallible constructors (`Box::try_new_in`, `Box::new_uninit_in`, `Box::try_new_uninit_in`, `Box::new_zeroed_in`, `Box::try_new_zeroed_in`, `Vec::try_with_capacity_in`).
- `Box::pin_in` and custom-allocator `Pin::new` support (blocked on `StaticAllocator` marker trait to resolve covariance/lifetime soundness `#157089`, `#159445`; `Box<T, A>` is not `#[fundamental]` over `A`).
- Additional `std`/`alloc` types (`VecDeque`, `String`, `HashMap`, `BTreeMap`, `Rc::new_in`, `Arc::new_in`).
- Future trait splits and extensions: `Deallocator` supertrait, `AllocatorClone`, `StaticAllocator`, `GlobalAllocator`, `AllocatorEq`, `NativeAllocator`, `reallocate()`, `MIN_ALIGN`, and `Store` API (`RFC 3446` draft).

---

## 5. `core::mem::conjure_zst`

- **Module path**: `core::mem::conjure_zst` (re-exported as `std::mem::conjure_zst`).
- **Stabilized in**: `1.100.0` (`const: 1.100.0`).
- **Signature**:
  ```rust
  pub const unsafe fn conjure_zst<T>() -> T
  ```
- **Purpose**: Creates a fresh instance of an inhabited zero-sized type `T` where `T` lacks a `Default` bound. Replaces `mem::zeroed()`, `mem::uninitialized()`, `mem::transmute(())`, and `transmute_copy` for ZSTs (use `MaybeUninit` if `T` is not known to be an inhabited ZST).
- **Panics**: Panics if `size_of::<T>() != 0`.
- **Safety**:
  - `T` must be **inhabited** (conjuring `!` or zero-variant enums is UB).
  - The caller must use the returned value only in ways that do not violate any **safety invariants** of `T`. Although any inhabited ZST has only one bit-level representation (zero bytes), libraries use `!Default + !Clone` ZSTs as unforgeable capability tokens (e.g., PyO3's `Python<'py>` token proving the Python GIL is held); forging such a token breaks safety invariants and causes UB.
- **Official example**:
  ```rust
  use std::mem::conjure_zst;

  assert_eq!(unsafe { conjure_zst::<()>() }, ());
  assert_eq!(unsafe { conjure_zst::<[i32; 0]>() }, []);
  ```

---

## 6. `core::cell::UnsafeCell` (`1.100.0` Helpers & `1.99.0` Guarantee)

- **Type**: `#[repr(transparent)] pub struct UnsafeCell<T: ?Sized> { /* private fields */ }`
- **Language / OpSem guarantee (`1.99.0`, `#159730`)**: The contents of an `UnsafeCell<T>` may be accessed via pointer casts without calling `UnsafeCell::get()` (e.g., casting `&UnsafeCell<T>` to `*mut T` or using `UnsafeCell::raw_get`), and `UnsafeCell<T>` has the same memory layout as `T` (note: `Option<UnsafeCell<NonNull<u8>>>` disables niche optimizations compared to `Option<NonNull<u8>>`).

### 6.1 Methods Stabilized in `1.100.0`
```rust
impl<T> UnsafeCell<T> {
    // 1.100.0 (const: 1.100.0)
    pub const unsafe fn replace(&self, value: T) -> T;
}

impl<T: ?Sized> UnsafeCell<T> {
    // 1.100.0 (const: 1.100.0)
    pub const unsafe fn as_ref_unchecked(&self) -> &T;
    // 1.100.0 (const: 1.100.0)
    pub const unsafe fn as_mut_unchecked(&self) -> &mut T;
}
```

### 6.2 Safety Contracts & Official Examples
- **`replace(&self, value: T) -> T`**:
  - UB to race with any other access to the wrapped value.
  - UB to call while any other reference(s) to the wrapped value are alive.
  ```rust
  use std::cell::UnsafeCell;

  let uc = UnsafeCell::new(5);
  let old = unsafe { uc.replace(10) };
  assert_eq!(old, 5);
  ```
- **`as_ref_unchecked(&self) -> &T`**:
  - UB to call while any mutable reference to the wrapped value is alive.
  - Mutating the wrapped value while the returned reference is alive is UB.
  ```rust
  use std::cell::UnsafeCell;

  let uc = UnsafeCell::new(5);
  let val = unsafe { uc.as_ref_unchecked() };
  assert_eq!(val, &5);
  ```
- **`as_mut_unchecked(&self) -> &mut T`**:
  - UB to call while any other reference(s) to the wrapped value are alive.
  - Mutating the wrapped value through other means while the returned reference is alive is UB.
  ```rust
  use std::cell::UnsafeCell;

  let uc = UnsafeCell::new(5);
  unsafe { *uc.as_mut_unchecked() += 1; }
  assert_eq!(uc.into_inner(), 6);
  ```

---

## 7. `std::os::windows::process::CommandExt::show_window`

- **Module path**: `std::os::windows::process::CommandExt` (Windows-only, sealed/cannot be implemented outside `std`, **not** dyn-compatible).
- **Trait context & `show_window` signature (`1.100.0`)**:
  ```rust
  // Available on Windows only; implemented for `std::process::Command`
  pub trait CommandExt {
      fn creation_flags(&mut self, flags: u32) -> &mut Command;               // 1.16.0
      fn show_window(&mut self, cmd_show: u16) -> &mut Command;               // 1.100.0
      fn raw_arg<S: AsRef<OsStr>>(&mut self, text_to_append_as_is: S) -> &mut Command; // 1.62.0
      // ... plus unstable nightly-only methods (desktop, force_quotes, async_pipes,
      //     spawn_with_attributes, startupinfo_*, inherit_handles)
  }
  ```
- **Behavior**: Sets the `wShowWindow` field of the Win32 `STARTUPINFO` struct passed to `CreateProcess`. Allowed `cmd_show` values are the WinUser `ShowWindow` constants (such as `SW_HIDE`, `SW_SHOWNORMAL`, etc.).
- *(Related `1.100.0` Windows API: `std::os::windows::process::ChildExt::main_thread_handle`.)*
