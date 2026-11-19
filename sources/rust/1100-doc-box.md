[Skip to main content](#main-content)

[Box](#)
--------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../std/index.html)

[std](../../std/index.html)1.100.0
----------------------------------

(0ef1bc386 2026-11-09)

[Box](#)
--------

### [Associated Functions](#implementations)

* [new](#method.new "new")
* [new\_uninit](#method.new_uninit "new_uninit")
* [new\_zeroed](#method.new_zeroed "new_zeroed")
* [pin](#method.pin "pin")
* [try\_new](#method.try_new "try_new")
* [try\_new\_uninit](#method.try_new_uninit "try_new_uninit")
* [try\_new\_zeroed](#method.try_new_zeroed "try_new_zeroed")
* [new\_in](#method.new_in "new_in")
* [try\_new\_in](#method.try_new_in "try_new_in")
* [new\_uninit\_in](#method.new_uninit_in "new_uninit_in")
* [try\_new\_uninit\_in](#method.try_new_uninit_in "try_new_uninit_in")
* [new\_zeroed\_in](#method.new_zeroed_in "new_zeroed_in")
* [try\_new\_zeroed\_in](#method.try_new_zeroed_in "try_new_zeroed_in")
* [pin\_in](#method.pin_in "pin_in")
* [into\_boxed\_slice](#method.into_boxed_slice "into_boxed_slice")
* [into\_inner](#method.into_inner "into_inner")
* [take](#method.take "take")
* [map](#method.map "map")
* [try\_map](#method.try_map "try_map")
* [clone\_from\_ref](#method.clone_from_ref "clone_from_ref")
* [try\_clone\_from\_ref](#method.try_clone_from_ref "try_clone_from_ref")
* [clone\_from\_ref\_in](#method.clone_from_ref_in "clone_from_ref_in")
* [try\_clone\_from\_ref\_in](#method.try_clone_from_ref_in "try_clone_from_ref_in")
* [new\_uninit\_slice](#method.new_uninit_slice "new_uninit_slice")
* [new\_zeroed\_slice](#method.new_zeroed_slice "new_zeroed_slice")
* [try\_new\_uninit\_slice](#method.try_new_uninit_slice "try_new_uninit_slice")
* [try\_new\_zeroed\_slice](#method.try_new_zeroed_slice "try_new_zeroed_slice")
* [new\_uninit\_slice\_in](#method.new_uninit_slice_in "new_uninit_slice_in")
* [new\_zeroed\_slice\_in](#method.new_zeroed_slice_in "new_zeroed_slice_in")
* [try\_new\_uninit\_slice\_in](#method.try_new_uninit_slice_in "try_new_uninit_slice_in")
* [try\_new\_zeroed\_slice\_in](#method.try_new_zeroed_slice_in "try_new_zeroed_slice_in")
* [write](#method.write "write")
* [from\_raw](#method.from_raw "from_raw")
* [from\_non\_null](#method.from_non_null "from_non_null")
* [into\_raw](#method.into_raw "into_raw")
* [into\_non\_null](#method.into_non_null "into_non_null")
* [from\_raw\_in](#method.from_raw_in "from_raw_in")
* [from\_non\_null\_in](#method.from_non_null_in "from_non_null_in")
* [into\_raw\_with\_allocator](#method.into_raw_with_allocator "into_raw_with_allocator")
* [into\_non\_null\_with\_allocator](#method.into_non_null_with_allocator "into_non_null_with_allocator")
* [as\_mut\_ptr](#method.as_mut_ptr "as_mut_ptr")
* [as\_ptr](#method.as_ptr "as_ptr")
* [as\_non\_null](#method.as_non_null "as_non_null")
* [allocator](#method.allocator "allocator")
* [leak](#method.leak "leak")
* [into\_pin](#method.into_pin "into_pin")

### [Methods](#implementations)

* [assume\_init](#method.assume_init "assume_init")
* [assume\_init](#method.assume_init-1 "assume_init")
* [downcast](#method.downcast "downcast")
* [downcast](#method.downcast-1 "downcast")
* [downcast](#method.downcast-2 "downcast")
* [downcast\_unchecked](#method.downcast_unchecked "downcast_unchecked")
* [downcast\_unchecked](#method.downcast_unchecked-1 "downcast_unchecked")
* [downcast\_unchecked](#method.downcast_unchecked-2 "downcast_unchecked")
* [into\_array](#method.into_array "into_array")

### [Trait Implementations](#trait-implementations)

* [!Iterator](#impl-Iterator-for-%26Box%3C%5BI;+N%5D,+A%3E "!Iterator")
* [!Iterator](#impl-Iterator-for-%26Box%3C%5BT%5D,+A%3E "!Iterator")
* [!Iterator](#impl-Iterator-for-%26mut+Box%3C%5BI;+N%5D,+A%3E "!Iterator")
* [!Iterator](#impl-Iterator-for-%26mut+Box%3C%5BT%5D,+A%3E "!Iterator")
* [!Iterator](#impl-Iterator-for-Box%3C%5BI;+N%5D,+A%3E "!Iterator")
* [!Iterator](#impl-Iterator-for-Box%3C%5BT%5D,+A%3E "!Iterator")
* [Allocator](#impl-Allocator-for-Box%3CT,+A%3E "Allocator")
* [AsFd](#impl-AsFd-for-Box%3CT,+A%3E "AsFd")
* [AsHandle](#impl-AsHandle-for-Box%3CT,+A%3E "AsHandle")
* [AsMut<T>](#impl-AsMut%3CT%3E-for-Box%3CT,+A%3E "AsMut<T>")
* [AsRawFd](#impl-AsRawFd-for-Box%3CT,+A%3E "AsRawFd")
* [AsRef<T>](#impl-AsRef%3CT%3E-for-Box%3CT,+A%3E "AsRef<T>")
* [AsSocket](#impl-AsSocket-for-Box%3CT,+A%3E "AsSocket")
* [AsyncFn<Args>](#impl-AsyncFn%3CArgs%3E-for-Box%3CF,+A%3E "AsyncFn<Args>")
* [AsyncFnMut<Args>](#impl-AsyncFnMut%3CArgs%3E-for-Box%3CF,+A%3E "AsyncFnMut<Args>")
* [AsyncFnOnce<Args>](#impl-AsyncFnOnce%3CArgs%3E-for-Box%3CF,+A%3E "AsyncFnOnce<Args>")
* [AsyncIterator](#impl-AsyncIterator-for-Box%3CS%3E "AsyncIterator")
* [Borrow<T>](#impl-Borrow%3CT%3E-for-Box%3CT,+A%3E "Borrow<T>")
* [BorrowMut<T>](#impl-BorrowMut%3CT%3E-for-Box%3CT,+A%3E "BorrowMut<T>")
* [BufRead](#impl-BufRead-for-Box%3CB,+A%3E "BufRead")
* [Clone](#impl-Clone-for-Box%3C%5BT%5D,+A%3E "Clone")
* [Clone](#impl-Clone-for-Box%3CByteStr,+A%3E "Clone")
* [Clone](#impl-Clone-for-Box%3CCStr,+A%3E "Clone")
* [Clone](#impl-Clone-for-Box%3COsStr,+A%3E "Clone")
* [Clone](#impl-Clone-for-Box%3CPath,+A%3E "Clone")
* [Clone](#impl-Clone-for-Box%3CT,+A%3E "Clone")
* [Clone](#impl-Clone-for-Box%3Cstr,+A%3E "Clone")
* [CoerceUnsized<Box<U, A>>](#impl-CoerceUnsized%3CBox%3CU,+A%3E%3E-for-Box%3CT,+A%3E "CoerceUnsized<Box<U, A>>")
* [Coroutine<R>](#impl-Coroutine%3CR%3E-for-Box%3CG,+A%3E "Coroutine<R>")
* [Coroutine<R>](#impl-Coroutine%3CR%3E-for-Pin%3CBox%3CG,+A%3E%3E "Coroutine<R>")
* [Debug](#impl-Debug-for-Box%3CT,+A%3E "Debug")
* [Default](#impl-Default-for-Box%3C%5BT%5D%3E "Default")
* [Default](#impl-Default-for-Box%3CCStr%3E "Default")
* [Default](#impl-Default-for-Box%3COsStr%3E "Default")
* [Default](#impl-Default-for-Box%3CT%3E "Default")
* [Default](#impl-Default-for-Box%3Cstr%3E "Default")
* [Default](#impl-Default-for-Pin%3CBox%3CT%3E%3E "Default")
* [Deref](#impl-Deref-for-Box%3CT,+A%3E "Deref")
* [DerefMut](#impl-DerefMut-for-Box%3CT,+A%3E "DerefMut")
* [DerefPure](#impl-DerefPure-for-Box%3CT,+A%3E "DerefPure")
* [DispatchFromDyn<Box<U>>](#impl-DispatchFromDyn%3CBox%3CU%3E%3E-for-Box%3CT%3E "DispatchFromDyn<Box<U>>")
* [Display](#impl-Display-for-Box%3CT,+A%3E "Display")
* [DoubleEndedIterator](#impl-DoubleEndedIterator-for-Box%3CI,+A%3E "DoubleEndedIterator")
* [Drop](#impl-Drop-for-Box%3CT,+A%3E "Drop")
* [Eq](#impl-Eq-for-Box%3CT,+A%3E "Eq")
* [Error](#impl-Error-for-Box%3CE,+A%3E "Error")
* [ExactSizeIterator](#impl-ExactSizeIterator-for-Box%3CI,+A%3E "ExactSizeIterator")
* [Extend<Box<str, A>>](#impl-Extend%3CBox%3Cstr,+A%3E%3E-for-String "Extend<Box<str, A>>")
* [Fn<Args>](#impl-Fn%3CArgs%3E-for-Box%3CF,+A%3E "Fn<Args>")
* [FnMut<Args>](#impl-FnMut%3CArgs%3E-for-Box%3CF,+A%3E "FnMut<Args>")
* [FnOnce<Args>](#impl-FnOnce%3CArgs%3E-for-Box%3CF,+A%3E "FnOnce<Args>")
* [From<&CStr>](#impl-From%3C%26CStr%3E-for-Box%3CCStr%3E "From<&CStr>")
* [From<&OsStr>](#impl-From%3C%26OsStr%3E-for-Box%3COsStr%3E "From<&OsStr>")
* [From<&Path>](#impl-From%3C%26Path%3E-for-Box%3CPath%3E "From<&Path>")
* [From<&[T]>](#impl-From%3C%26%5BT%5D%3E-for-Box%3C%5BT%5D%3E "From<&[T]>")
* [From<&mut CStr>](#impl-From%3C%26mut+CStr%3E-for-Box%3CCStr%3E "From<&mut CStr>")
* [From<&mut OsStr>](#impl-From%3C%26mut+OsStr%3E-for-Box%3COsStr%3E "From<&mut OsStr>")
* [From<&mut Path>](#impl-From%3C%26mut+Path%3E-for-Box%3CPath%3E "From<&mut Path>")
* [From<&mut [T]>](#impl-From%3C%26mut+%5BT%5D%3E-for-Box%3C%5BT%5D%3E "From<&mut [T]>")
* [From<&mut str>](#impl-From%3C%26mut+str%3E-for-Box%3Cstr%3E "From<&mut str>")
* [From<&str>](#impl-From%3C%26str%3E-for-Box%3Cdyn+Error%3E "From<&str>")
* [From<&str>](#impl-From%3C%26str%3E-for-Box%3Cdyn+Error+%2B+Send+%2B+Sync%3E "From<&str>")
* [From<&str>](#impl-From%3C%26str%3E-for-Box%3Cstr%3E "From<&str>")
* [From<Box<ByteStr>>](#impl-From%3CBox%3CByteStr%3E%3E-for-Box%3C%5Bu8%5D%3E "From<Box<ByteStr>>")
* [From<Box<CStr>>](#impl-From%3CBox%3CCStr%3E%3E-for-CString "From<Box<CStr>>")
* [From<Box<OsStr>>](#impl-From%3CBox%3COsStr%3E%3E-for-OsString "From<Box<OsStr>>")
* [From<Box<Path>>](#impl-From%3CBox%3CPath%3E%3E-for-PathBuf "From<Box<Path>>")
* [From<Box<T, A>>](#impl-From%3CBox%3CT,+A%3E%3E-for-Arc%3CT,+A%3E "From<Box<T, A>>")
* [From<Box<T, A>>](#impl-From%3CBox%3CT,+A%3E%3E-for-Pin%3CBox%3CT,+A%3E%3E "From<Box<T, A>>")
* [From<Box<T, A>>](#impl-From%3CBox%3CT,+A%3E%3E-for-Rc%3CT,+A%3E "From<Box<T, A>>")
* [From<Box<[T], A>>](#impl-From%3CBox%3C%5BT%5D,+A%3E%3E-for-Vec%3CT,+A%3E "From<Box<[T], A>>")
* [From<Box<[u8]>>](#impl-From%3CBox%3C%5Bu8%5D%3E%3E-for-Box%3CByteStr%3E "From<Box<[u8]>>")
* [From<Box<str, A>>](#impl-From%3CBox%3Cstr,+A%3E%3E-for-Box%3C%5Bu8%5D,+A%3E "From<Box<str, A>>")
* [From<Box<str>>](#impl-From%3CBox%3Cstr%3E%3E-for-String "From<Box<str>>")
* [From<CString>](#impl-From%3CCString%3E-for-Box%3CCStr%3E "From<CString>")
* [From<Cow<'\_, CStr>>](#impl-From%3CCow%3C'_,+CStr%3E%3E-for-Box%3CCStr%3E "From<Cow<'_, CStr>>")
* [From<Cow<'\_, OsStr>>](#impl-From%3CCow%3C'_,+OsStr%3E%3E-for-Box%3COsStr%3E "From<Cow<'_, OsStr>>")
* [From<Cow<'\_, Path>>](#impl-From%3CCow%3C'_,+Path%3E%3E-for-Box%3CPath%3E "From<Cow<'_, Path>>")
* [From<Cow<'\_, [T]>>](#impl-From%3CCow%3C'_,+%5BT%5D%3E%3E-for-Box%3C%5BT%5D%3E "From<Cow<'_, [T]>>")
* [From<Cow<'\_, str>>](#impl-From%3CCow%3C'_,+str%3E%3E-for-Box%3Cstr%3E "From<Cow<'_, str>>")
* [From<Cow<'b, str>>](#impl-From%3CCow%3C'b,+str%3E%3E-for-Box%3Cdyn+Error%3E "From<Cow<'b, str>>")
* [From<Cow<'b, str>>](#impl-From%3CCow%3C'b,+str%3E%3E-for-Box%3Cdyn+Error+%2B+Send+%2B+Sync%3E "From<Cow<'b, str>>")
* [From<E>](#impl-From%3CE%3E-for-Box%3Cdyn+Error%3E "From<E>")
* [From<E>](#impl-From%3CE%3E-for-Box%3Cdyn+Error+%2B+Send+%2B+Sync%3E "From<E>")
* [From<OsString>](#impl-From%3COsString%3E-for-Box%3COsStr%3E "From<OsString>")
* [From<PathBuf>](#impl-From%3CPathBuf%3E-for-Box%3CPath%3E "From<PathBuf>")
* [From<String>](#impl-From%3CString%3E-for-Box%3Cdyn+Error%3E "From<String>")
* [From<String>](#impl-From%3CString%3E-for-Box%3Cdyn+Error+%2B+Send+%2B+Sync%3E "From<String>")
* [From<String>](#impl-From%3CString%3E-for-Box%3Cstr%3E "From<String>")
* [From<T>](#impl-From%3CT%3E-for-Box%3CT%3E "From<T>")
* [From<Vec<T, A>>](#impl-From%3CVec%3CT,+A%3E%3E-for-Box%3C%5BT%5D,+A%3E "From<Vec<T, A>>")
* [From<[T; N]>](#impl-From%3C%5BT;+N%5D%3E-for-Box%3C%5BT%5D%3E "From<[T; N]>")
* [FromIterator<&'a char>](#impl-FromIterator%3C%26char%3E-for-Box%3Cstr%3E "FromIterator<&'a char>")
* [FromIterator<&'a str>](#impl-FromIterator%3C%26str%3E-for-Box%3Cstr%3E "FromIterator<&'a str>")
* [FromIterator<Box<str, A>>](#impl-FromIterator%3CBox%3Cstr,+A%3E%3E-for-Box%3Cstr%3E "FromIterator<Box<str, A>>")
* [FromIterator<Box<str, A>>](#impl-FromIterator%3CBox%3Cstr,+A%3E%3E-for-String "FromIterator<Box<str, A>>")
* [FromIterator<Cow<'a, str>>](#impl-FromIterator%3CCow%3C'a,+str%3E%3E-for-Box%3Cstr%3E "FromIterator<Cow<'a, str>>")
* [FromIterator<String>](#impl-FromIterator%3CString%3E-for-Box%3Cstr%3E "FromIterator<String>")
* [FromIterator<T>](#impl-FromIterator%3CT%3E-for-Box%3C%5BT%5D%3E "FromIterator<T>")
* [FromIterator<char>](#impl-FromIterator%3Cchar%3E-for-Box%3Cstr%3E "FromIterator<char>")
* [FusedIterator](#impl-FusedIterator-for-Box%3CI,+A%3E "FusedIterator")
* [Future](#impl-Future-for-Box%3CF,+A%3E "Future")
* [Hash](#impl-Hash-for-Box%3CT,+A%3E "Hash")
* [Hasher](#impl-Hasher-for-Box%3CT,+A%3E "Hasher")
* [IntoIterator](#impl-IntoIterator-for-%26Box%3C%5BT%5D,+A%3E "IntoIterator")
* [IntoIterator](#impl-IntoIterator-for-%26Box%3C%5BT;+N%5D,+A%3E "IntoIterator")
* [IntoIterator](#impl-IntoIterator-for-%26mut+Box%3C%5BT%5D,+A%3E "IntoIterator")
* [IntoIterator](#impl-IntoIterator-for-%26mut+Box%3C%5BT;+N%5D,+A%3E "IntoIterator")
* [IntoIterator](#impl-IntoIterator-for-Box%3C%5BT%5D,+A%3E "IntoIterator")
* [IntoIterator](#impl-IntoIterator-for-Box%3C%5BT;+N%5D,+A%3E "IntoIterator")
* [Iterator](#impl-Iterator-for-Box%3CI,+A%3E "Iterator")
* [Ord](#impl-Ord-for-Box%3CT,+A%3E "Ord")
* [PartialEq](#impl-PartialEq-for-Box%3CT,+A%3E "PartialEq")
* [PartialOrd](#impl-PartialOrd-for-Box%3CT,+A%3E "PartialOrd")
* [PinSafePointer](#impl-PinSafePointer-for-Box%3CT,+A%3E "PinSafePointer")
* [Pointer](#impl-Pointer-for-Box%3CT,+A%3E "Pointer")
* [Read](#impl-Read-for-Box%3CR,+A%3E "Read")
* [Rng](#impl-Rng-for-Box%3CR,+A%3E "Rng")
* [Seek](#impl-Seek-for-Box%3CS,+A%3E "Seek")
* [TryFrom<Box<[T], A>>](#impl-TryFrom%3CBox%3C%5BT%5D,+A%3E%3E-for-Box%3C%5BT;+N%5D,+A%3E "TryFrom<Box<[T], A>>")
* [TryFrom<Vec<T, A>>](#impl-TryFrom%3CVec%3CT,+A%3E%3E-for-Box%3C%5BT;+N%5D,+A%3E "TryFrom<Vec<T, A>>")
* [Unpin](#impl-Unpin-for-Box%3CT,+A%3E "Unpin")
* [Write](#impl-Write-for-Box%3CW,+A%3E "Write")

### [Auto Trait Implementations](#synthetic-implementations)

* [Freeze](#impl-Freeze-for-Box%3CT,+A%3E "Freeze")
* [RefUnwindSafe](#impl-RefUnwindSafe-for-Box%3CT,+A%3E "RefUnwindSafe")
* [Send](#impl-Send-for-Box%3CT,+A%3E "Send")
* [Sync](#impl-Sync-for-Box%3CT,+A%3E "Sync")
* [UnsafeUnpin](#impl-UnsafeUnpin-for-Box%3CT,+A%3E "UnsafeUnpin")
* [UnwindSafe](#impl-UnwindSafe-for-Box%3CT,+A%3E "UnwindSafe")

### [Blanket Implementations](#blanket-implementations)

* [Any](#impl-Any-for-T "Any")
* [Borrow<T>](#impl-Borrow%3CT%3E-for-T "Borrow<T>")
* [BorrowMut<T>](#impl-BorrowMut%3CT%3E-for-T "BorrowMut<T>")
* [CloneToUninit](#impl-CloneToUninit-for-T "CloneToUninit")
* [From<T>](#impl-From%3CT%3E-for-T "From<T>")
* [Into<U>](#impl-Into%3CU%3E-for-T "Into<U>")
* [IntoAsyncIterator](#impl-IntoAsyncIterator-for-I "IntoAsyncIterator")
* [IntoFuture](#impl-IntoFuture-for-F "IntoFuture")
* [IntoIterator](#impl-IntoIterator-for-I "IntoIterator")
* [Pattern](#impl-Pattern-for-F "Pattern")
* [Receiver](#impl-Receiver-for-P "Receiver")
* [ToOwned](#impl-ToOwned-for-T "ToOwned")
* [ToString](#impl-ToString-for-T "ToString")
* [TryFrom<U>](#impl-TryFrom%3CU%3E-for-T "TryFrom<U>")
* [TryInto<U>](#impl-TryInto%3CU%3E-for-T "TryInto<U>")

[In std::boxed](index.html)
---------------------------

[std](../index.html)::[boxed](index.html)

Struct Box Copy item path
=========================

1.0.0 · [Source](../../src/alloc/boxed.rs.html#243-246)

```
pub struct Box<T, A = Global>(/* private fields */)
where
    A: Allocator,
    T: ?Sized;
```

Expand description

A pointer type that uniquely owns a heap allocation of type `T`.

See the [module-level documentation](../../std/boxed/index.html) for more.

Implementations[§](#implementations)
------------------------------------

[Source](../../src/alloc/boxed/convert.rs.html#316)[§](#impl-Box%3Cdyn+Any,+A%3E)

### impl<A> [Box](struct.Box.html "struct std::boxed::Box")<dyn [Any](../any/trait.Any.html "trait std::any::Any"), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

1.0.0 · [Source](../../src/alloc/boxed/convert.rs.html#336)

#### pub fn [downcast](#method.downcast)<T>(self) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<T, A>, [Box](struct.Box.html "struct std::boxed::Box")<dyn [Any](../any/trait.Any.html "trait std::any::Any"), A>> where T: [Any](../any/trait.Any.html "trait std::any::Any"),

Attempts to downcast the box to a concrete type.

##### [§](#examples)Examples

```
use std::any::Any;

fn print_if_string(value: Box<dyn Any>) {
    if let Ok(string) = value.downcast::<String>() {
        println!("String ({}): {}", string.len(), string);
    }
}

let my_string = "Hello World".to_string();
print_if_string(Box::new(my_string));
print_if_string(Box::new(0i8));
```

[Source](../../src/alloc/boxed/convert.rs.html#367)

#### pub unsafe fn [downcast\_unchecked](#method.downcast_unchecked)<T>(self) -> [Box](struct.Box.html "struct std::boxed::Box")<T, A> where T: [Any](../any/trait.Any.html "trait std::any::Any"),

🔬This is a nightly-only experimental API. (`downcast_unchecked` [#90850](https://github.com/rust-lang/rust/issues/90850))

Downcasts the box to a concrete type.

For a safe alternative see [`downcast`](struct.Box.html#method.downcast "method std::boxed::Box::downcast").

##### [§](#examples-1)Examples

```
#![feature(downcast_unchecked)]

use std::any::Any;

let x: Box<dyn Any> = Box::new(1_usize);

unsafe {
    assert_eq!(*x.downcast_unchecked::<usize>(), 1);
}
```

##### [§](#safety)Safety

The contained value must be of type `T`. Calling this method
with the incorrect type is *undefined behavior*.

[Source](../../src/alloc/boxed/convert.rs.html#377)[§](#impl-Box%3Cdyn+Any+%2B+Send,+A%3E)

### impl<A> [Box](struct.Box.html "struct std::boxed::Box")<dyn [Any](../any/trait.Any.html "trait std::any::Any") + [Send](../marker/trait.Send.html "trait std::marker::Send"), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

1.0.0 · [Source](../../src/alloc/boxed/convert.rs.html#397)

#### pub fn [downcast](#method.downcast-1)<T>(self) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<T, A>, [Box](struct.Box.html "struct std::boxed::Box")<dyn [Any](../any/trait.Any.html "trait std::any::Any") + [Send](../marker/trait.Send.html "trait std::marker::Send"), A>> where T: [Any](../any/trait.Any.html "trait std::any::Any"),

Attempts to downcast the box to a concrete type.

##### [§](#examples-2)Examples

```
use std::any::Any;

fn print_if_string(value: Box<dyn Any + Send>) {
    if let Ok(string) = value.downcast::<String>() {
        println!("String ({}): {}", string.len(), string);
    }
}

let my_string = "Hello World".to_string();
print_if_string(Box::new(my_string));
print_if_string(Box::new(0i8));
```

[Source](../../src/alloc/boxed/convert.rs.html#428)

#### pub unsafe fn [downcast\_unchecked](#method.downcast_unchecked-1)<T>(self) -> [Box](struct.Box.html "struct std::boxed::Box")<T, A> where T: [Any](../any/trait.Any.html "trait std::any::Any"),

🔬This is a nightly-only experimental API. (`downcast_unchecked` [#90850](https://github.com/rust-lang/rust/issues/90850))

Downcasts the box to a concrete type.

For a safe alternative see [`downcast`](struct.Box.html#method.downcast "method std::boxed::Box::downcast").

##### [§](#examples-3)Examples

```
#![feature(downcast_unchecked)]

use std::any::Any;

let x: Box<dyn Any + Send> = Box::new(1_usize);

unsafe {
    assert_eq!(*x.downcast_unchecked::<usize>(), 1);
}
```

##### [§](#safety-1)Safety

The contained value must be of type `T`. Calling this method
with the incorrect type is *undefined behavior*.

[Source](../../src/alloc/boxed/convert.rs.html#438)[§](#impl-Box%3Cdyn+Any+%2B+Send+%2B+Sync,+A%3E)

### impl<A> [Box](struct.Box.html "struct std::boxed::Box")<dyn [Any](../any/trait.Any.html "trait std::any::Any") + [Sync](../marker/trait.Sync.html "trait std::marker::Sync") + [Send](../marker/trait.Send.html "trait std::marker::Send"), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

1.51.0 · [Source](../../src/alloc/boxed/convert.rs.html#458)

#### pub fn [downcast](#method.downcast-2)<T>(self) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<T, A>, [Box](struct.Box.html "struct std::boxed::Box")<dyn [Any](../any/trait.Any.html "trait std::any::Any") + [Sync](../marker/trait.Sync.html "trait std::marker::Sync") + [Send](../marker/trait.Send.html "trait std::marker::Send"), A>> where T: [Any](../any/trait.Any.html "trait std::any::Any"),

Attempts to downcast the box to a concrete type.

##### [§](#examples-4)Examples

```
use std::any::Any;

fn print_if_string(value: Box<dyn Any + Send + Sync>) {
    if let Ok(string) = value.downcast::<String>() {
        println!("String ({}): {}", string.len(), string);
    }
}

let my_string = "Hello World".to_string();
print_if_string(Box::new(my_string));
print_if_string(Box::new(0i8));
```

[Source](../../src/alloc/boxed/convert.rs.html#489)

#### pub unsafe fn [downcast\_unchecked](#method.downcast_unchecked-2)<T>(self) -> [Box](struct.Box.html "struct std::boxed::Box")<T, A> where T: [Any](../any/trait.Any.html "trait std::any::Any"),

🔬This is a nightly-only experimental API. (`downcast_unchecked` [#90850](https://github.com/rust-lang/rust/issues/90850))

Downcasts the box to a concrete type.

For a safe alternative see [`downcast`](struct.Box.html#method.downcast "method std::boxed::Box::downcast").

##### [§](#examples-5)Examples

```
#![feature(downcast_unchecked)]

use std::any::Any;

let x: Box<dyn Any + Send + Sync> = Box::new(1_usize);

unsafe {
    assert_eq!(*x.downcast_unchecked::<usize>(), 1);
}
```

##### [§](#safety-2)Safety

The contained value must be of type `T`. Calling this method
with the incorrect type is *undefined behavior*.

[Source](../../src/alloc/boxed.rs.html#281)[§](#impl-Box%3CT%3E)

### impl<T> [Box](struct.Box.html "struct std::boxed::Box")<T>

1.0.0 · [Source](../../src/alloc/boxed.rs.html#300)

#### pub fn [new](#method.new)(x: T) -> [Box](struct.Box.html "struct std::boxed::Box")<T>

Allocates memory on the heap and then places `x` into it.

This doesn’t actually allocate if `T` is zero-sized.
See the [memory layout](index.html#memory-layout "mod std::boxed") section for more details.

##### [§](#examples-6)Examples

```
let five = Box::new(5);
```

1.82.0 (const: [unstable](https://github.com/rust-lang/rust/issues/79597 "Tracking issue for const_heap")) · [Source](../../src/alloc/boxed.rs.html#328)

#### pub fn [new\_uninit](#method.new_uninit)() -> [Box](struct.Box.html "struct std::boxed::Box")<[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>>

Constructs a new box with uninitialized contents.

##### [§](#examples-7)Examples

```
let mut five = Box::<u32>::new_uninit();
// Deferred initialization:
five.write(5);
let five = unsafe { five.assume_init() };

assert_eq!(*five, 5)
```

1.92.0 · [Source](../../src/alloc/boxed.rs.html#357)

#### pub fn [new\_zeroed](#method.new_zeroed)() -> [Box](struct.Box.html "struct std::boxed::Box")<[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>>

Constructs a new `Box` with uninitialized contents, with the memory
being filled with `0` bytes.

See [`MaybeUninit::zeroed`](../mem/union.MaybeUninit.html#method.zeroed "associated function std::mem::MaybeUninit::zeroed") for examples of correct and incorrect usage
of this method.

##### [§](#examples-8)Examples

```
let zero = Box::<u32>::new_zeroed();
let zero = unsafe { zero.assume_init() };

assert_eq!(*zero, 0)
```

1.33.0 · [Source](../../src/alloc/boxed.rs.html#372)

#### pub fn [pin](#method.pin)(x: T) -> [Pin](../pin/struct.Pin.html "struct std::pin::Pin")<[Box](struct.Box.html "struct std::boxed::Box")<T>>

Constructs a new `Pin<Box<T>>`. If `T` does not implement [`Unpin`](../marker/trait.Unpin.html "trait std::marker::Unpin"), then
`x` will be pinned in memory and unable to be moved.

Constructing and pinning of the `Box` can also be done in two steps: `Box::pin(x)`
does the same as `Box::into_pin(Box::new(x))`. Consider using
[`into_pin`](struct.Box.html#method.into_pin "associated function std::boxed::Box::into_pin") if you already have a `Box<T>`, or if you want to
construct a (pinned) `Box` in a different way than with [`Box::new`](struct.Box.html#method.new "associated function std::boxed::Box::new").

[Source](../../src/alloc/boxed.rs.html#394)

#### pub fn [try\_new](#method.try_new)(x: T) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<T>, [AllocError](../alloc/struct.AllocError.html "struct std::alloc::AllocError")>

🔬This is a nightly-only experimental API. (`allocator_ext` [#163177](https://github.com/rust-lang/rust/issues/163177))

Allocates memory on the heap then places `x` into it,
returning an error if the allocation fails

This doesn’t actually allocate if `T` is zero-sized.
See the [memory layout](index.html#memory-layout "mod std::boxed") section for more details.

##### [§](#examples-9)Examples

```
#![feature(allocator_ext)]

let five = Box::try_new(5)?;
```

[Source](../../src/alloc/boxed.rs.html#416)

#### pub fn [try\_new\_uninit](#method.try_new_uninit)() -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>>, [AllocError](../alloc/struct.AllocError.html "struct std::alloc::AllocError")>

🔬This is a nightly-only experimental API. (`allocator_ext` [#163177](https://github.com/rust-lang/rust/issues/163177))

Constructs a new box with uninitialized contents on the heap,
returning an error if the allocation fails

##### [§](#examples-10)Examples

```
#![feature(allocator_ext)]

let mut five = Box::<u32>::try_new_uninit()?;
// Deferred initialization:
five.write(5);
let five = unsafe { five.assume_init() };

assert_eq!(*five, 5);
```

[Source](../../src/alloc/boxed.rs.html#441)

#### pub fn [try\_new\_zeroed](#method.try_new_zeroed)() -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>>, [AllocError](../alloc/struct.AllocError.html "struct std::alloc::AllocError")>

🔬This is a nightly-only experimental API. (`allocator_ext` [#163177](https://github.com/rust-lang/rust/issues/163177))

Constructs a new `Box` with uninitialized contents, with the memory
being filled with `0` bytes on the heap

See [`MaybeUninit::zeroed`](../mem/union.MaybeUninit.html#method.zeroed "associated function std::mem::MaybeUninit::zeroed") for examples of correct and incorrect usage
of this method.

##### [§](#examples-11)Examples

```
#![feature(allocator_ext)]

let zero = Box::<u32>::try_new_zeroed()?;
let zero = unsafe { zero.assume_init() };

assert_eq!(*zero, 0);
```

[Source](../../src/alloc/boxed.rs.html#446)[§](#impl-Box%3CT,+A%3E)

### impl<T, A> [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

1.100.0 · [Source](../../src/alloc/boxed.rs.html#465)

#### pub fn [new\_in](#method.new_in)(x: T, alloc: A) -> [Box](struct.Box.html "struct std::boxed::Box")<T, A>

Allocates memory in the given allocator then places `x` into it.

This doesn’t actually allocate if `T` is zero-sized.
See the [memory layout](index.html#memory-layout "mod std::boxed") section for more details.

##### [§](#examples-12)Examples

```
use std::alloc::System;

let five = Box::new_in(5, System);
```

[Source](../../src/alloc/boxed.rs.html#492)

#### pub fn [try\_new\_in](#method.try_new_in)(x: T, alloc: A) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<T, A>, [AllocError](../alloc/struct.AllocError.html "struct std::alloc::AllocError")>

🔬This is a nightly-only experimental API. (`allocator_ext` [#163177](https://github.com/rust-lang/rust/issues/163177))

Allocates memory in the given allocator then places `x` into it,
returning an error if the allocation fails

This doesn’t actually allocate if `T` is zero-sized.
See the [memory layout](index.html#memory-layout "mod std::boxed") section for more details.

##### [§](#examples-13)Examples

```
#![feature(allocator_ext)]

use std::alloc::System;

let five = Box::try_new_in(5, System)?;
```

[Source](../../src/alloc/boxed.rs.html#518)

#### pub fn [new\_uninit\_in](#method.new_uninit_in)(alloc: A) -> [Box](struct.Box.html "struct std::boxed::Box")<[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>, A>

🔬This is a nightly-only experimental API. (`allocator_ext` [#163177](https://github.com/rust-lang/rust/issues/163177))

Constructs a new box with uninitialized contents in the provided allocator.

##### [§](#examples-14)Examples

```
#![feature(allocator_ext)]

use std::alloc::System;

let mut five = Box::<u32, _>::new_uninit_in(System);
// Deferred initialization:
five.write(5);
let five = unsafe { five.assume_init() };

assert_eq!(*five, 5)
```

[Source](../../src/alloc/boxed.rs.html#547)

#### pub fn [try\_new\_uninit\_in](#method.try_new_uninit_in)(alloc: A) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>, A>, [AllocError](../alloc/struct.AllocError.html "struct std::alloc::AllocError")>

🔬This is a nightly-only experimental API. (`allocator_ext` [#163177](https://github.com/rust-lang/rust/issues/163177))

Constructs a new box with uninitialized contents in the provided allocator,
returning an error if the allocation fails

##### [§](#examples-15)Examples

```
#![feature(allocator_ext)]

use std::alloc::System;

let mut five = Box::<u32, _>::try_new_uninit_in(System)?;
// Deferred initialization:
five.write(5);
let five = unsafe { five.assume_init() };

assert_eq!(*five, 5);
```

[Source](../../src/alloc/boxed.rs.html#581)

#### pub fn [new\_zeroed\_in](#method.new_zeroed_in)(alloc: A) -> [Box](struct.Box.html "struct std::boxed::Box")<[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>, A>

🔬This is a nightly-only experimental API. (`allocator_ext` [#163177](https://github.com/rust-lang/rust/issues/163177))

Constructs a new `Box` with uninitialized contents, with the memory
being filled with `0` bytes in the provided allocator.

See [`MaybeUninit::zeroed`](../mem/union.MaybeUninit.html#method.zeroed "associated function std::mem::MaybeUninit::zeroed") for examples of correct and incorrect usage
of this method.

##### [§](#examples-16)Examples

```
#![feature(allocator_ext)]

use std::alloc::System;

let zero = Box::<u32, _>::new_zeroed_in(System);
let zero = unsafe { zero.assume_init() };

assert_eq!(*zero, 0)
```

[Source](../../src/alloc/boxed.rs.html#614)

#### pub fn [try\_new\_zeroed\_in](#method.try_new_zeroed_in)(alloc: A) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>, A>, [AllocError](../alloc/struct.AllocError.html "struct std::alloc::AllocError")>

🔬This is a nightly-only experimental API. (`allocator_ext` [#163177](https://github.com/rust-lang/rust/issues/163177))

Constructs a new `Box` with uninitialized contents, with the memory
being filled with `0` bytes in the provided allocator,
returning an error if the allocation fails,

See [`MaybeUninit::zeroed`](../mem/union.MaybeUninit.html#method.zeroed "associated function std::mem::MaybeUninit::zeroed") for examples of correct and incorrect usage
of this method.

##### [§](#examples-17)Examples

```
#![feature(allocator_ext)]

use std::alloc::System;

let zero = Box::<u32, _>::try_new_zeroed_in(System)?;
let zero = unsafe { zero.assume_init() };

assert_eq!(*zero, 0);
```

[Source](../../src/alloc/boxed.rs.html#645-647)

#### pub fn [pin\_in](#method.pin_in)(x: T, alloc: A) -> [Pin](../pin/struct.Pin.html "struct std::pin::Pin")<[Box](struct.Box.html "struct std::boxed::Box")<T, A>> where A: [StaticAllocator](../alloc/trait.StaticAllocator.html "trait std::alloc::StaticAllocator"),

🔬This is a nightly-only experimental API. (`allocator_ext` [#163177](https://github.com/rust-lang/rust/issues/163177))

Constructs a new `Pin<Box<T, A>>`. If `T` does not implement [`Unpin`](../marker/trait.Unpin.html "trait std::marker::Unpin"), then
`x` will be pinned in memory and unable to be moved.

Constructing and pinning of the `Box` can also be done in two steps: `Box::pin_in(x, alloc)`
does the same as `Box::into_pin(Box::new_in(x, alloc))`. Consider using
[`into_pin`](struct.Box.html#method.into_pin "associated function std::boxed::Box::into_pin") if you already have a `Box<T, A>`, or if you want to
construct a (pinned) `Box` in a different way than with [`Box::new_in`](struct.Box.html#method.new_in "associated function std::boxed::Box::new_in").

##### [§](#examples-18)Examples

```
#![feature(allocator_ext)]
use std::alloc::System;

let x = Box::pin_in(1, System);
```

[Source](../../src/alloc/boxed.rs.html#656)

#### pub fn [into\_boxed\_slice](#method.into_boxed_slice)(boxed: [Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A>

🔬This is a nightly-only experimental API. (`box_into_boxed_slice` [#71582](https://github.com/rust-lang/rust/issues/71582))

Converts a `Box<T>` into a `Box<[T]>`

This conversion does not allocate on the heap and happens in place.

[Source](../../src/alloc/boxed.rs.html#675)

#### pub fn [into\_inner](#method.into_inner)(boxed: [Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> T

🔬This is a nightly-only experimental API. (`box_into_inner` [#80437](https://github.com/rust-lang/rust/issues/80437))

Consumes the `Box`, returning the wrapped value.

##### [§](#examples-19)Examples

```
#![feature(box_into_inner)]

let c = Box::new(5);

assert_eq!(Box::into_inner(c), 5);
```

1.100.0 · [Source](../../src/alloc/boxed.rs.html#699)

#### pub fn [take](#method.take)(boxed: [Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> (T, [Box](struct.Box.html "struct std::boxed::Box")<[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>, A>)

Consumes the `Box` without consuming its allocation, returning the wrapped value and a `Box`
to the uninitialized memory where the wrapped value used to live.

This can be used together with [`write`](struct.Box.html#method.write "associated function std::boxed::Box::write") to reuse the allocation for multiple
boxed values.

##### [§](#examples-20)Examples

```
let c = Box::new(5);

// take the value out of the box
let (value, uninit) = Box::take(c);
assert_eq!(value, 5);

// reuse the box for a second value
let c = Box::write(uninit, 6);
assert_eq!(*c, 6);
```

1.100.0 · [Source](../../src/alloc/boxed.rs.html#727)

#### pub fn [map](#method.map)<U>(this: [Box](struct.Box.html "struct std::boxed::Box")<T, A>, f: impl [FnOnce](../ops/trait.FnOnce.html "trait std::ops::FnOnce")(T) -> U) -> [Box](struct.Box.html "struct std::boxed::Box")<U, A>

Maps the value in a box, reusing the allocation if possible.

`f` is called on the value in the box, and the result is returned, also boxed.

Note: this is an associated function, which means that you have
to call it as `Box::map(b, f)` instead of `b.map(f)`. This
is so that there is no conflict with a method on the inner type.

##### [§](#examples-21)Examples

```
let b = Box::new(7);
let new = Box::map(b, |i| i + 7);
assert_eq!(*new, 14);
```

[Source](../../src/alloc/boxed.rs.html#765-771)

#### pub fn [try\_map](#method.try_map)<R>( this: [Box](struct.Box.html "struct std::boxed::Box")<T, A>, f: impl [FnOnce](../ops/trait.FnOnce.html "trait std::ops::FnOnce")(T) -> R, ) -> <<R as [Try](../ops/trait.Try.html "trait std::ops::Try")>::[Residual](../ops/trait.Try.html#associatedtype.Residual "type std::ops::Try::Residual") as [Residual](../ops/trait.Residual.html "trait std::ops::Residual")<[Box](struct.Box.html "struct std::boxed::Box")<<R as [Try](../ops/trait.Try.html "trait std::ops::Try")>::[Output](../ops/trait.Try.html#associatedtype.Output "type std::ops::Try::Output"), A>>>::[TryType](../ops/trait.Residual.html#associatedtype.TryType "type std::ops::Residual::TryType") where R: [Try](../ops/trait.Try.html "trait std::ops::Try"), <R as [Try](../ops/trait.Try.html "trait std::ops::Try")>::[Residual](../ops/trait.Try.html#associatedtype.Residual "type std::ops::Try::Residual"): [Residual](../ops/trait.Residual.html "trait std::ops::Residual")<[Box](struct.Box.html "struct std::boxed::Box")<<R as [Try](../ops/trait.Try.html "trait std::ops::Try")>::[Output](../ops/trait.Try.html#associatedtype.Output "type std::ops::Try::Output"), A>>,

🔬This is a nightly-only experimental API. (`smart_pointer_try_map` [#144419](https://github.com/rust-lang/rust/issues/144419))

Attempts to map the value in a box, reusing the allocation if possible.

`f` is called on the value in the box, and if the operation succeeds, the result is
returned, also boxed.

Note: this is an associated function, which means that you have
to call it as `Box::try_map(b, f)` instead of `b.try_map(f)`. This
is so that there is no conflict with a method on the inner type.

##### [§](#examples-22)Examples

```
#![feature(smart_pointer_try_map)]

let b = Box::new(7);
let new = Box::try_map(b, u32::try_from).unwrap();
assert_eq!(*new, 7);
```

[Source](../../src/alloc/boxed.rs.html#792)[§](#impl-Box%3CT%3E-1)

### impl<T> [Box](struct.Box.html "struct std::boxed::Box")<T> where T: [CloneToUninit](../clone/trait.CloneToUninit.html "trait std::clone::CloneToUninit") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/alloc/boxed.rs.html#811)

#### pub fn [clone\_from\_ref](#method.clone_from_ref)(src: [&T](../primitive.reference.html)) -> [Box](struct.Box.html "struct std::boxed::Box")<T>

🔬This is a nightly-only experimental API. (`clone_from_ref` [#149075](https://github.com/rust-lang/rust/issues/149075))

Allocates memory on the heap then clones `src` into it.

This doesn’t actually allocate if `src` is zero-sized.
See the [memory layout](index.html#memory-layout "mod std::boxed") section for more details.

##### [§](#examples-23)Examples

```
#![feature(clone_from_ref)]

let hello: Box<str> = Box::clone_from_ref("hello");
```

[Source](../../src/alloc/boxed.rs.html#833)

#### pub fn [try\_clone\_from\_ref](#method.try_clone_from_ref)(src: [&T](../primitive.reference.html)) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<T>, [AllocError](../alloc/struct.AllocError.html "struct std::alloc::AllocError")>

🔬This is a nightly-only experimental API. (`clone_from_ref` [#149075](https://github.com/rust-lang/rust/issues/149075))

Allocates memory on the heap then clones `src` into it, returning an error if allocation fails.

This doesn’t actually allocate if `src` is zero-sized.
See the [memory layout](index.html#memory-layout "mod std::boxed") section for more details.

##### [§](#examples-24)Examples

```
#![feature(clone_from_ref)]

let hello: Box<str> = Box::try_clone_from_ref("hello")?;
```

[Source](../../src/alloc/boxed.rs.html#838)[§](#impl-Box%3CT,+A%3E-1)

### impl<T, A> [Box](struct.Box.html "struct std::boxed::Box")<T, A> where T: [CloneToUninit](../clone/trait.CloneToUninit.html "trait std::clone::CloneToUninit") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#860)

#### pub fn [clone\_from\_ref\_in](#method.clone_from_ref_in)(src: [&T](../primitive.reference.html), alloc: A) -> [Box](struct.Box.html "struct std::boxed::Box")<T, A>

🔬This is a nightly-only experimental API. (`clone_from_ref` [#149075](https://github.com/rust-lang/rust/issues/149075))

Allocates memory in the given allocator then clones `src` into it.

This doesn’t actually allocate if `src` is zero-sized.
See the [memory layout](index.html#memory-layout "mod std::boxed") section for more details.

##### [§](#examples-25)Examples

```
#![feature(clone_from_ref)]

use std::alloc::System;

let hello: Box<str, System> = Box::clone_from_ref_in("hello", System);
```

[Source](../../src/alloc/boxed.rs.html#888)

#### pub fn [try\_clone\_from\_ref\_in](#method.try_clone_from_ref_in)(src: [&T](../primitive.reference.html), alloc: A) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<T, A>, [AllocError](../alloc/struct.AllocError.html "struct std::alloc::AllocError")>

🔬This is a nightly-only experimental API. (`clone_from_ref` [#149075](https://github.com/rust-lang/rust/issues/149075))

Allocates memory in the given allocator then clones `src` into it, returning an error if allocation fails.

This doesn’t actually allocate if `src` is zero-sized.
See the [memory layout](index.html#memory-layout "mod std::boxed") section for more details.

##### [§](#examples-26)Examples

```
#![feature(clone_from_ref)]

use std::alloc::System;

let hello: Box<str, System> = Box::try_clone_from_ref_in("hello", System)?;
```

[Source](../../src/alloc/boxed.rs.html#921)[§](#impl-Box%3C%5BT%5D%3E)

### impl<T> [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html)>

1.82.0 · [Source](../../src/alloc/boxed.rs.html#939)

#### pub fn [new\_uninit\_slice](#method.new_uninit_slice)(len: [usize](../primitive.usize.html)) -> [Box](struct.Box.html "struct std::boxed::Box")<[[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>]>

Constructs a new boxed slice with uninitialized contents.

##### [§](#examples-27)Examples

```
let mut values = Box::<[u32]>::new_uninit_slice(3);
// Deferred initialization:
values[0].write(1);
values[1].write(2);
values[2].write(3);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [1, 2, 3])
```

1.92.0 · [Source](../../src/alloc/boxed.rs.html#963)

#### pub fn [new\_zeroed\_slice](#method.new_zeroed_slice)(len: [usize](../primitive.usize.html)) -> [Box](struct.Box.html "struct std::boxed::Box")<[[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>]>

Constructs a new boxed slice with uninitialized contents, with the memory
being filled with `0` bytes.

See [`MaybeUninit::zeroed`](../mem/union.MaybeUninit.html#method.zeroed "associated function std::mem::MaybeUninit::zeroed") for examples of correct and incorrect usage
of this method.

##### [§](#examples-28)Examples

```
let values = Box::<[u32]>::new_zeroed_slice(3);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [0, 0, 0])
```

[Source](../../src/alloc/boxed.rs.html#988)

#### pub fn [try\_new\_uninit\_slice](#method.try_new_uninit_slice)( len: [usize](../primitive.usize.html), ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<[[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>]>, [AllocError](../alloc/struct.AllocError.html "struct std::alloc::AllocError")>

🔬This is a nightly-only experimental API. (`allocator_ext` [#163177](https://github.com/rust-lang/rust/issues/163177))

Constructs a new boxed slice with uninitialized contents. Returns an error if
the allocation fails.

##### [§](#examples-29)Examples

```
#![feature(allocator_ext)]

let mut values = Box::<[u32]>::try_new_uninit_slice(3)?;
// Deferred initialization:
values[0].write(1);
values[1].write(2);
values[2].write(3);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [1, 2, 3]);
```

[Source](../../src/alloc/boxed.rs.html#1026)

#### pub fn [try\_new\_zeroed\_slice](#method.try_new_zeroed_slice)( len: [usize](../primitive.usize.html), ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<[[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>]>, [AllocError](../alloc/struct.AllocError.html "struct std::alloc::AllocError")>

🔬This is a nightly-only experimental API. (`allocator_ext` [#163177](https://github.com/rust-lang/rust/issues/163177))

Constructs a new boxed slice with uninitialized contents, with the memory
being filled with `0` bytes. Returns an error if the allocation fails.

See [`MaybeUninit::zeroed`](../mem/union.MaybeUninit.html#method.zeroed "associated function std::mem::MaybeUninit::zeroed") for examples of correct and incorrect usage
of this method.

##### [§](#examples-30)Examples

```
#![feature(allocator_ext)]

let values = Box::<[u32]>::try_new_zeroed_slice(3)?;
let values = unsafe { values.assume_init() };

assert_eq!(*values, [0, 0, 0]);
```

[Source](../../src/alloc/boxed.rs.html#1044)[§](#impl-Box%3C%5BT%5D,+A%3E)

### impl<T, A> [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#1066)

#### pub fn [new\_uninit\_slice\_in](#method.new_uninit_slice_in)(len: [usize](../primitive.usize.html), alloc: A) -> [Box](struct.Box.html "struct std::boxed::Box")<[[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>], A>

🔬This is a nightly-only experimental API. (`allocator_ext` [#163177](https://github.com/rust-lang/rust/issues/163177))

Constructs a new boxed slice with uninitialized contents in the provided allocator.

##### [§](#examples-31)Examples

```
#![feature(allocator_ext)]

use std::alloc::System;

let mut values = Box::<[u32], _>::new_uninit_slice_in(3, System);
// Deferred initialization:
values[0].write(1);
values[1].write(2);
values[2].write(3);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [1, 2, 3])
```

[Source](../../src/alloc/boxed.rs.html#1094)

#### pub fn [new\_zeroed\_slice\_in](#method.new_zeroed_slice_in)(len: [usize](../primitive.usize.html), alloc: A) -> [Box](struct.Box.html "struct std::boxed::Box")<[[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>], A>

🔬This is a nightly-only experimental API. (`allocator_ext` [#163177](https://github.com/rust-lang/rust/issues/163177))

Constructs a new boxed slice with uninitialized contents in the provided allocator,
with the memory being filled with `0` bytes.

See [`MaybeUninit::zeroed`](../mem/union.MaybeUninit.html#method.zeroed "associated function std::mem::MaybeUninit::zeroed") for examples of correct and incorrect usage
of this method.

##### [§](#examples-32)Examples

```
#![feature(allocator_ext)]

use std::alloc::System;

let values = Box::<[u32], _>::new_zeroed_slice_in(3, System);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [0, 0, 0])
```

[Source](../../src/alloc/boxed.rs.html#1121-1124)

#### pub fn [try\_new\_uninit\_slice\_in](#method.try_new_uninit_slice_in)( len: [usize](../primitive.usize.html), alloc: A, ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<[[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>], A>, [AllocError](../alloc/struct.AllocError.html "struct std::alloc::AllocError")>

🔬This is a nightly-only experimental API. (`allocator_ext` [#163177](https://github.com/rust-lang/rust/issues/163177))

Constructs a new boxed slice with uninitialized contents in the provided allocator. Returns an error if
the allocation fails.

##### [§](#examples-33)Examples

```
#![feature(allocator_ext)]

use std::alloc::System;

let mut values = Box::<[u32], _>::try_new_uninit_slice_in(3, System)?;
// Deferred initialization:
values[0].write(1);
values[1].write(2);
values[2].write(3);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [1, 2, 3]);
```

[Source](../../src/alloc/boxed.rs.html#1164-1167)

#### pub fn [try\_new\_zeroed\_slice\_in](#method.try_new_zeroed_slice_in)( len: [usize](../primitive.usize.html), alloc: A, ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<[[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>], A>, [AllocError](../alloc/struct.AllocError.html "struct std::alloc::AllocError")>

🔬This is a nightly-only experimental API. (`allocator_ext` [#163177](https://github.com/rust-lang/rust/issues/163177))

Constructs a new boxed slice with uninitialized contents in the provided allocator, with the memory
being filled with `0` bytes. Returns an error if the allocation fails.

See [`MaybeUninit::zeroed`](../mem/union.MaybeUninit.html#method.zeroed "associated function std::mem::MaybeUninit::zeroed") for examples of correct and incorrect usage
of this method.

##### [§](#examples-34)Examples

```
#![feature(allocator_ext)]

use std::alloc::System;

let values = Box::<[u32], _>::try_new_zeroed_slice_in(3, System)?;
let values = unsafe { values.assume_init() };

assert_eq!(*values, [0, 0, 0]);
```

[Source](../../src/alloc/boxed.rs.html#1202)

#### pub fn [into\_array](#method.into_array)<const N: [usize](../primitive.usize.html)>(self) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<[[T; N]](../primitive.array.html), A>, [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A>>

🔬This is a nightly-only experimental API. (`alloc_slice_into_array` [#148082](https://github.com/rust-lang/rust/issues/148082))

Converts the boxed slice into a boxed array.

This operation does not reallocate; the underlying array of the slice is simply reinterpreted as an array type.

##### [§](#errors)Errors

Returns the original `Box<[T]>` in the `Err` variant if `self.len()` does not equal `N`.

##### [§](#examples-35)Examples

```
#![feature(alloc_slice_into_array)]
let box_slice: Box<[i32]> = Box::new([1, 2, 3]);

let box_array: Box<[i32; 3]> = box_slice.into_array().unwrap();
```

[Source](../../src/alloc/boxed.rs.html#1216)[§](#impl-Box%3CMaybeUninit%3CT%3E,+A%3E)

### impl<T, A> [Box](struct.Box.html "struct std::boxed::Box")<[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>, A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

1.82.0 (const: [unstable](https://github.com/rust-lang/rust/issues/79597 "Tracking issue for const_heap")) · [Source](../../src/alloc/boxed.rs.html#1242)

#### pub unsafe fn [assume\_init](#method.assume_init)(self) -> [Box](struct.Box.html "struct std::boxed::Box")<T, A>

Converts to `Box<T, A>`.

##### [§](#safety-3)Safety

As with [`MaybeUninit::assume_init`](../mem/union.MaybeUninit.html#method.assume_init "method std::mem::MaybeUninit::assume_init"),
it is up to the caller to guarantee that the value
really is in an initialized state.
Calling this when the content is not yet fully initialized
causes immediate undefined behavior.

##### [§](#examples-36)Examples

```
let mut five = Box::<u32>::new_uninit();
// Deferred initialization:
five.write(5);
let five: Box<u32> = unsafe { five.assume_init() };

assert_eq!(*five, 5)
```

1.87.0 · [Source](../../src/alloc/boxed.rs.html#1276)

#### pub fn [write](#method.write)(boxed: [Box](struct.Box.html "struct std::boxed::Box")<[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>, A>, value: T) -> [Box](struct.Box.html "struct std::boxed::Box")<T, A>

Writes the value and converts to `Box<T, A>`.

This method converts the box similarly to [`Box::assume_init`](struct.Box.html#method.assume_init "method std::boxed::Box::assume_init") but
writes `value` into it before conversion thus guaranteeing safety.
In some scenarios use of this method may improve performance because
the compiler may be able to optimize copying from stack.

##### [§](#examples-37)Examples

```
let big_box = Box::<[usize; 1024]>::new_uninit();

let mut array = [0; 1024];
for (i, place) in array.iter_mut().enumerate() {
    *place = i;
}

// The optimizer may be able to elide this copy, so previous code writes
// to heap directly.
let big_box = Box::write(big_box, array);

for (i, x) in big_box.iter().enumerate() {
    assert_eq!(*x, i);
}
```

[Source](../../src/alloc/boxed.rs.html#1285)[§](#impl-Box%3C%5BMaybeUninit%3CT%3E%5D,+A%3E)

### impl<T, A> [Box](struct.Box.html "struct std::boxed::Box")<[[MaybeUninit](../mem/union.MaybeUninit.html "union std::mem::MaybeUninit")<T>], A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

1.82.0 · [Source](../../src/alloc/boxed.rs.html#1312)

#### pub unsafe fn [assume\_init](#method.assume_init-1)(self) -> [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A>

Converts to `Box<[T], A>`.

##### [§](#safety-4)Safety

As with [`MaybeUninit::assume_init`](../mem/union.MaybeUninit.html#method.assume_init "method std::mem::MaybeUninit::assume_init"),
it is up to the caller to guarantee that the values
really are in an initialized state.
Calling this when the content is not yet fully initialized
causes immediate undefined behavior.

##### [§](#examples-38)Examples

```
let mut values = Box::<[u32]>::new_uninit_slice(3);
// Deferred initialization:
values[0].write(1);
values[1].write(2);
values[2].write(3);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [1, 2, 3])
```

[Source](../../src/alloc/boxed.rs.html#1319)[§](#impl-Box%3CT%3E-2)

### impl<T> [Box](struct.Box.html "struct std::boxed::Box")<T> where T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

1.4.0 · [Source](../../src/alloc/boxed.rs.html#1374)

#### pub unsafe fn [from\_raw](#method.from_raw)(raw: [\*mut T](../primitive.pointer.html)) -> [Box](struct.Box.html "struct std::boxed::Box")<T>

Constructs a box from a raw pointer.

After calling this function, the raw pointer is owned by the
resulting `Box`. Specifically, the `Box` destructor will call
the destructor of `T` and free the allocated memory. For this
to be safe, the memory must have been allocated in accordance
with the [memory layout](index.html#memory-layout "mod std::boxed") used by `Box` .

##### [§](#safety-5)Safety

This function is unsafe because improper use may lead to
memory problems. For example, a double-free may occur if the
function is called twice on the same raw pointer.

The exact safety requirements are described in the [memory layout](index.html#memory-layout "mod std::boxed") section, together
with recommendations about how to handle the special case of zero-sized allocations
correctly.

In particular, if the size of the pointee, as reported by [`size_of_val`](../mem/fn.size_of_val.html "fn std::mem::size_of_val"), is
nonzero, then the raw pointer must point to a block of memory allocated by
[`Global`](../alloc/struct.Global.html "struct std::alloc::Global").
If the size of the pointee is zero, then the raw pointer can be any
sufficiently aligned non-null pointer, e.g. [`ptr::dangling`](../ptr/fn.dangling.html "fn std::ptr::dangling").

Note that the [considerations for unsafe code](index.html#considerations-for-unsafe-code "mod std::boxed") apply to all `Box<T>` values.

##### [§](#examples-39)Examples

Recreate a `Box` which was previously converted to a raw pointer
using [`Box::into_raw`](struct.Box.html#method.into_raw "associated function std::boxed::Box::into_raw"):

```
let x = Box::new(5);
let ptr = Box::into_raw(x);
let x = unsafe { Box::from_raw(ptr) };
```

Manually create a `Box` from scratch by using the global allocator:

```
use std::alloc::{alloc, Layout};

unsafe {
    let ptr = alloc(Layout::new::<i32>()) as *mut i32;
    // In general .write is required to avoid attempting to destruct
    // the (uninitialized) previous contents of `ptr`, though for this
    // simple example `*ptr = 5` would have worked as well.
    ptr.write(5);
    let x = Box::from_raw(ptr);
}
```

1.99.0 · [Source](../../src/alloc/boxed.rs.html#1434)

#### pub unsafe fn [from\_non\_null](#method.from_non_null)(ptr: [NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<T>) -> [Box](struct.Box.html "struct std::boxed::Box")<T>

Constructs a box from a `NonNull` pointer.

After calling this function, the `NonNull` pointer is owned by
the resulting `Box`. Specifically, the `Box` destructor will call
the destructor of `T` and free the allocated memory. For this
to be safe, the memory must have been allocated in accordance
with the [memory layout](index.html#memory-layout "mod std::boxed") used by `Box` .

##### [§](#safety-6)Safety

This function is unsafe because improper use may lead to
memory problems. For example, a double-free may occur if the
function is called twice on the same `NonNull` pointer.

The exact safety requirements are described in the [memory layout](index.html#memory-layout "mod std::boxed") section, together
with recommendations about how to handle the special case of zero-sized allocations
correctly.

In particular, if the size of the pointee, as reported by [`size_of_val`](../mem/fn.size_of_val.html "fn std::mem::size_of_val"), is
nonzero, then the raw pointer must point to a block of memory allocated by
[`Global`](../alloc/struct.Global.html "struct std::alloc::Global").
If the size of the pointee is zero, then the raw pointer can be any
sufficiently aligned pointer, e.g. [`NonNull::dangling`](../ptr/struct.NonNull.html#method.dangling "associated function std::ptr::NonNull::dangling").

Note that the [considerations for unsafe code](index.html#considerations-for-unsafe-code "mod std::boxed") apply to all `Box<T>` values.

##### [§](#examples-40)Examples

Recreate a `Box` which was previously converted to a `NonNull`
pointer using [`Box::into_non_null`](struct.Box.html#method.into_non_null "associated function std::boxed::Box::into_non_null"):

```
let x = Box::new(5);
let non_null = Box::into_non_null(x);
let x = unsafe { Box::from_non_null(non_null) };
```

Manually create a `Box` from scratch by using the global allocator:

```
use std::alloc::{alloc, Layout};
use std::ptr::NonNull;

unsafe {
    let non_null = NonNull::new(alloc(Layout::new::<i32>()).cast::<i32>())
        .expect("alloc should have successfully allocated memory");
    // In general .write is required to avoid attempting to destruct
    // the (uninitialized) previous contents of `non_null`.
    non_null.write(5);
    let x = Box::from_non_null(non_null);
}
```

1.4.0 · [Source](../../src/alloc/boxed.rs.html#1495)

#### pub fn [into\_raw](#method.into_raw)(b: [Box](struct.Box.html "struct std::boxed::Box")<T>) -> [\*mut T](../primitive.pointer.html)

Consumes the `Box`, returning a wrapped raw pointer.

The pointer will be properly aligned and non-null.

After calling this function, the caller is responsible for the
memory previously managed by the `Box`. In particular, the
caller should properly destroy `T` and release the memory, taking
into account the [memory layout](index.html#memory-layout "mod std::boxed") used by `Box`. The easiest way to
do this is to convert the raw pointer back into a `Box` with the
[`Box::from_raw`](struct.Box.html#method.from_raw "associated function std::boxed::Box::from_raw") function, allowing the `Box` destructor to perform
the cleanup.

While manually deallocating the pointer through [`deallocate`](../alloc/trait.Allocator.html#tymethod.deallocate "method std::alloc::Allocator::deallocate")
is possible, you must only do this if the pointee’s size, as reported by
[`size_of_val`](../mem/fn.size_of_val.html "fn std::mem::size_of_val"), is non-zero (the `Box` may be a dangling pointer
otherwise). See the [memory layout](index.html#memory-layout "mod std::boxed") section for more details.

Note: this is an associated function, which means that you have
to call it as `Box::into_raw(b)` instead of `b.into_raw()`. This
is so that there is no conflict with a method on the inner type.

##### [§](#examples-41)Examples

Converting the raw pointer back into a `Box` with [`Box::from_raw`](struct.Box.html#method.from_raw "associated function std::boxed::Box::from_raw")
for automatic cleanup:

```
let x = Box::new(String::from("Hello"));
let ptr = Box::into_raw(x);
let x = unsafe { Box::from_raw(ptr) };
```

Manual cleanup by explicitly running the destructor and deallocating
the memory:

```
use std::alloc::{dealloc, Layout};
use std::ptr;

let x = Box::new(String::from("Hello"));
let ptr = Box::into_raw(x);
unsafe {
    ptr::drop_in_place(ptr);
    dealloc(ptr as *mut u8, Layout::new::<String>());
}
```

Note: This is equivalent to the following:

```
let x = Box::new(String::from("Hello"));
let ptr = Box::into_raw(x);
unsafe {
    drop(Box::from_raw(ptr));
}
```

1.99.0 · [Source](../../src/alloc/boxed.rs.html#1562)

#### pub fn [into\_non\_null](#method.into_non_null)(b: [Box](struct.Box.html "struct std::boxed::Box")<T>) -> [NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<T>

Consumes the `Box`, returning a wrapped `NonNull` pointer.

The pointer will be properly aligned.

After calling this function, the caller is responsible for the
memory previously managed by the `Box`. In particular, the
caller should properly destroy `T` and release the memory, taking
into account the [memory layout](index.html#memory-layout "mod std::boxed") used by `Box`. The easiest way to
do this is to convert the `NonNull` pointer back into a `Box` with the
[`Box::from_non_null`](struct.Box.html#method.from_non_null "associated function std::boxed::Box::from_non_null") function, allowing the `Box` destructor to
perform the cleanup.

While manually deallocating the pointer through [`deallocate`](../alloc/trait.Allocator.html#tymethod.deallocate "method std::alloc::Allocator::deallocate")
is possible, you must only do this if the pointee’s size, as reported by
[`size_of_val`](../mem/fn.size_of_val.html "fn std::mem::size_of_val"), is non-zero (the `Box` may be a dangling pointer
otherwise). See the [memory layout](index.html#memory-layout "mod std::boxed") section for more details.

Note: this is an associated function, which means that you have
to call it as `Box::into_non_null(b)` instead of `b.into_non_null()`.
This is so that there is no conflict with a method on the inner type.

##### [§](#examples-42)Examples

Converting the `NonNull` pointer back into a `Box` with [`Box::from_non_null`](struct.Box.html#method.from_non_null "associated function std::boxed::Box::from_non_null")
for automatic cleanup:

```
let x = Box::new(String::from("Hello"));
let non_null = Box::into_non_null(x);
let x = unsafe { Box::from_non_null(non_null) };
```

Manual cleanup by explicitly running the destructor and deallocating
the memory:

```
use std::alloc::{dealloc, Layout};

let x = Box::new(String::from("Hello"));
let non_null = Box::into_non_null(x);
unsafe {
    non_null.drop_in_place();
    dealloc(non_null.as_ptr().cast::<u8>(), Layout::new::<String>());
}
```

Note: This is equivalent to the following:

```
let x = Box::new(String::from("Hello"));
let non_null = Box::into_non_null(x);
unsafe {
    drop(Box::from_non_null(non_null));
}
```

[Source](../../src/alloc/boxed.rs.html#1572)[§](#impl-Box%3CT,+A%3E-2)

### impl<T, A> [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"), T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

1.100.0 · [Source](../../src/alloc/boxed.rs.html#1630)

#### pub unsafe fn [from\_raw\_in](#method.from_raw_in)(raw: [\*mut T](../primitive.pointer.html), alloc: A) -> [Box](struct.Box.html "struct std::boxed::Box")<T, A>

Constructs a box from a raw pointer in the given allocator.

After calling this function, the raw pointer is owned by the
resulting `Box`. Specifically, the `Box` destructor will call
the destructor of `T` and free the allocated memory, except
in the cases described in the [memory layout](index.html#memory-layout "mod std::boxed") section.

##### [§](#safety-7)Safety

This function is unsafe because improper use may lead to
memory problems. For example, a double-free may occur if the
function is called twice on the same raw pointer.

The exact safety requirements are described in the [memory layout](index.html#memory-layout "mod std::boxed") section, together
with recommendations about how to handle the special case of zero-sized allocations
correctly.

In particular, if the size of the pointee, as reported by [`size_of_val`](../mem/fn.size_of_val.html "fn std::mem::size_of_val"), is
nonzero, then the raw pointer must point to a block of memory allocated by
`alloc`.
If the size of the pointee is zero, then the raw pointer can be any
sufficiently aligned non-null pointer, e.g. [`ptr::dangling`](../ptr/fn.dangling.html "fn std::ptr::dangling").

Note that the [considerations for unsafe code](index.html#considerations-for-unsafe-code "mod std::boxed") apply to all `Box<T, A>` values.

##### [§](#examples-43)Examples

Recreate a `Box` which was previously converted to a raw pointer
using [`Box::into_raw_with_allocator`](struct.Box.html#method.into_raw_with_allocator "associated function std::boxed::Box::into_raw_with_allocator"):

```
use std::alloc::System;

let x = Box::new_in(5, System);
let (ptr, alloc) = Box::into_raw_with_allocator(x);
let x = unsafe { Box::from_raw_in(ptr, alloc) };
```

Manually create a `Box` from scratch by using the system allocator:

```
#![feature(slice_ptr_get)]

use std::alloc::{Allocator, Layout, System};

unsafe {
    let ptr = System.allocate(Layout::new::<i32>())?.as_mut_ptr() as *mut i32;
    // In general .write is required to avoid attempting to destruct
    // the (uninitialized) previous contents of `ptr`, though for this
    // simple example `*ptr = 5` would have worked as well.
    ptr.write(5);
    let x = Box::from_raw_in(ptr, System);
}
```

1.100.0 · [Source](../../src/alloc/boxed.rs.html#1689)

#### pub unsafe fn [from\_non\_null\_in](#method.from_non_null_in)(raw: [NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<T>, alloc: A) -> [Box](struct.Box.html "struct std::boxed::Box")<T, A>

Constructs a box from a `NonNull` pointer in the given allocator.

After calling this function, the `NonNull` pointer is owned by
the resulting `Box`. Specifically, the `Box` destructor will call
the destructor of `T` and free the allocated memory, except
in the cases described in the [memory layout](index.html#memory-layout "mod std::boxed") section.

##### [§](#safety-8)Safety

This function is unsafe because improper use may lead to
memory problems. For example, a double-free may occur if the
function is called twice on the same raw pointer.

The exact safety requirements are described in the [memory layout](index.html#memory-layout "mod std::boxed") section, together
with recommendations about how to handle the special case of zero-sized allocations
correctly.

In particular, if the size of the pointee, as reported by [`size_of_val`](../mem/fn.size_of_val.html "fn std::mem::size_of_val"), is
nonzero, then the raw pointer must point to a block of memory allocated by
`alloc`.
If the size of the pointee is zero, then the raw pointer can be any
sufficiently aligned pointer, e.g. [`NonNull::dangling`](../ptr/struct.NonNull.html#method.dangling "associated function std::ptr::NonNull::dangling").

Note that the [considerations for unsafe code](index.html#considerations-for-unsafe-code "mod std::boxed") apply to all `Box<T, A>` values.

##### [§](#examples-44)Examples

Recreate a `Box` which was previously converted to a `NonNull` pointer
using [`Box::into_non_null_with_allocator`](struct.Box.html#method.into_non_null_with_allocator "associated function std::boxed::Box::into_non_null_with_allocator"):

```
use std::alloc::System;

let x = Box::new_in(5, System);
let (non_null, alloc) = Box::into_non_null_with_allocator(x);
let x = unsafe { Box::from_non_null_in(non_null, alloc) };
```

Manually create a `Box` from scratch by using the system allocator:

```
use std::alloc::{Allocator, Layout, System};

unsafe {
    let non_null = System.allocate(Layout::new::<i32>())?.cast::<i32>();
    // In general .write is required to avoid attempting to destruct
    // the (uninitialized) previous contents of `non_null`.
    non_null.write(5);
    let x = Box::from_non_null_in(non_null, System);
}
```

1.100.0 (const: [unstable](https://github.com/rust-lang/rust/issues/79597 "Tracking issue for const_heap")) · [Source](../../src/alloc/boxed.rs.html#1746)

#### pub fn [into\_raw\_with\_allocator](#method.into_raw_with_allocator)(b: [Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> ([\*mut T](../primitive.pointer.html), A)

Consumes the `Box`, returning a wrapped raw pointer and the allocator.

The pointer will be properly aligned and non-null.

After calling this function, the caller is responsible for the
memory previously managed by the `Box`. In particular, the
caller should properly destroy `T` and release the memory, taking
into account the [memory layout](index.html#memory-layout "mod std::boxed") used by `Box`. The easiest way to
do this is to convert the raw pointer back into a `Box` with the
[`Box::from_raw_in`](struct.Box.html#method.from_raw_in "associated function std::boxed::Box::from_raw_in") function, allowing the `Box` destructor to perform
the cleanup.

While manually deallocating the pointer through [`deallocate`](../alloc/trait.Allocator.html#tymethod.deallocate "method std::alloc::Allocator::deallocate")
is possible, you must only do this if the pointee’s size, as reported by
[`size_of_val`](../mem/fn.size_of_val.html "fn std::mem::size_of_val"), is non-zero (the `Box` may be a dangling pointer
otherwise). See the [memory layout](index.html#memory-layout "mod std::boxed") section for more details.

Note: this is an associated function, which means that you have
to call it as `Box::into_raw_with_allocator(b)` instead of `b.into_raw_with_allocator()`. This
is so that there is no conflict with a method on the inner type.

##### [§](#examples-45)Examples

Converting the raw pointer back into a `Box` with [`Box::from_raw_in`](struct.Box.html#method.from_raw_in "associated function std::boxed::Box::from_raw_in")
for automatic cleanup:

```
use std::alloc::System;

let x = Box::new_in(String::from("Hello"), System);
let (ptr, alloc) = Box::into_raw_with_allocator(x);
let x = unsafe { Box::from_raw_in(ptr, alloc) };
```

Manual cleanup by explicitly running the destructor and deallocating
the memory:

```
use std::alloc::{Allocator, Layout, System};
use std::ptr::{self, NonNull};

let x = Box::new_in(String::from("Hello"), System);
let (ptr, alloc) = Box::into_raw_with_allocator(x);
unsafe {
    ptr::drop_in_place(ptr);
    let non_null = NonNull::new_unchecked(ptr);
    alloc.deallocate(non_null.cast(), Layout::new::<String>());
}
```

1.100.0 · [Source](../../src/alloc/boxed.rs.html#1809)

#### pub fn [into\_non\_null\_with\_allocator](#method.into_non_null_with_allocator)(b: [Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> ([NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<T>, A)

Consumes the `Box`, returning a wrapped `NonNull` pointer and the allocator.

The pointer will be properly aligned.

After calling this function, the caller is responsible for the
memory previously managed by the `Box`. In particular, the
caller should properly destroy `T` and release the memory, taking
into account the [memory layout](index.html#memory-layout "mod std::boxed") used by `Box`. The easiest way to
do this is to convert the `NonNull` pointer back into a `Box` with the
[`Box::from_non_null_in`](struct.Box.html#method.from_non_null_in "associated function std::boxed::Box::from_non_null_in") function, allowing the `Box` destructor to
perform the cleanup.

While manually deallocating the pointer through [`deallocate`](../alloc/trait.Allocator.html#tymethod.deallocate "method std::alloc::Allocator::deallocate")
is possible, you must only do this if the pointee’s size, as reported by
[`size_of_val`](../mem/fn.size_of_val.html "fn std::mem::size_of_val"), is non-zero (the `Box` may be a dangling pointer
otherwise). See the [memory layout](index.html#memory-layout "mod std::boxed") section for more details.

Note: this is an associated function, which means that you have
to call it as `Box::into_non_null_with_allocator(b)` instead of
`b.into_non_null_with_allocator()`. This is so that there is no
conflict with a method on the inner type.

##### [§](#examples-46)Examples

Converting the `NonNull` pointer back into a `Box` with
[`Box::from_non_null_in`](struct.Box.html#method.from_non_null_in "associated function std::boxed::Box::from_non_null_in") for automatic cleanup:

```
use std::alloc::System;

let x = Box::new_in(String::from("Hello"), System);
let (non_null, alloc) = Box::into_non_null_with_allocator(x);
let x = unsafe { Box::from_non_null_in(non_null, alloc) };
```

Manual cleanup by explicitly running the destructor and deallocating
the memory:

```
use std::alloc::{Allocator, Layout, System};

let x = Box::new_in(String::from("Hello"), System);
let (non_null, alloc) = Box::into_non_null_with_allocator(x);
unsafe {
    non_null.drop_in_place();
    alloc.deallocate(non_null.cast::<u8>(), Layout::new::<String>());
}
```

1.98.0 · [Source](../../src/alloc/boxed.rs.html#1851)

#### pub fn [as\_mut\_ptr](#method.as_mut_ptr)(b: &mut [Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [\*mut T](../primitive.pointer.html)

Returns a raw mutable pointer to the `Box`’s contents.

The caller must ensure that the `Box` outlives the pointer this
function returns, or else it will end up dangling.

This method guarantees that for the purpose of the aliasing model, this method
does not materialize a reference to the underlying memory, and thus the returned pointer
will remain valid when mixed with other calls to [`as_ptr`](struct.Box.html#method.as_ptr "associated function std::boxed::Box::as_ptr"), [`as_mut_ptr`](struct.Box.html#method.as_mut_ptr "associated function std::boxed::Box::as_mut_ptr"), and [`as_non_null`](struct.Box.html#method.as_non_null "associated function std::boxed::Box::as_non_null").
Note that calling other methods that materialize references to the memory
may still invalidate this pointer.
See the example below for how this guarantee can be used.

##### [§](#examples-47)Examples

Due to the aliasing guarantee, the following code is legal:

```
unsafe {
    let mut b = Box::new(0);
    let ptr1 = Box::as_mut_ptr(&mut b);
    ptr1.write(1);
    let ptr2 = Box::as_mut_ptr(&mut b);
    ptr2.write(2);
    // Notably, the write to `ptr2` did *not* invalidate `ptr1`:
    ptr1.write(3);
}
```

1.98.0 · [Source](../../src/alloc/boxed.rs.html#1900)

#### pub fn [as\_ptr](#method.as_ptr)(b: &[Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [\*const T](../primitive.pointer.html)

Returns a raw pointer to the `Box`’s contents.

The caller must ensure that the `Box` outlives the pointer this
function returns, or else it will end up dangling.

The caller must also ensure that the memory the pointer (non-transitively) points to
is never written to (except inside an `UnsafeCell`) using this pointer or any pointer
derived from it. If you need to mutate the contents of the `Box`, use [`as_mut_ptr`](struct.Box.html#method.as_mut_ptr "associated function std::boxed::Box::as_mut_ptr").

This method guarantees that for the purpose of the aliasing model, this method
does not materialize a reference to the underlying memory, and thus the returned pointer
will remain valid when mixed with other calls to [`as_ptr`](struct.Box.html#method.as_ptr "associated function std::boxed::Box::as_ptr"), [`as_mut_ptr`](struct.Box.html#method.as_mut_ptr "associated function std::boxed::Box::as_mut_ptr"), and [`as_non_null`](struct.Box.html#method.as_non_null "associated function std::boxed::Box::as_non_null").
Note that calling other methods that materialize mutable references to the memory,
as well as writing to this memory, may still invalidate this pointer.
See the example below for how this guarantee can be used.

##### [§](#examples-48)Examples

Due to the aliasing guarantee, the following code is legal:

```
unsafe {
    let mut v = Box::new(0);
    let ptr1 = Box::as_ptr(&v);
    let ptr2 = Box::as_mut_ptr(&mut v);
    let _val = ptr2.read();
    // No write to this memory has happened yet, so `ptr1` is still valid.
    let _val = ptr1.read();
    // However, once we do a write...
    ptr2.write(1);
    // ... `ptr1` is no longer valid.
    // This would be UB: let _val = ptr1.read();
}
```

[Source](../../src/alloc/boxed.rs.html#1943)

#### pub fn [as\_non\_null](#method.as_non_null)(b: &mut [Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<T>

🔬This is a nightly-only experimental API. (`box_as_non_null` [#157345](https://github.com/rust-lang/rust/issues/157345))

Returns a `NonNull` pointer to the `Box`’s contents.

The caller must ensure that the `Box` outlives the pointer this
function returns, or else it will end up dangling.

This method guarantees that for the purpose of the aliasing model, this method
does not materialize a reference to the underlying memory, and thus the returned pointer
will remain valid when mixed with other calls to [`as_ptr`](struct.Box.html#method.as_ptr "associated function std::boxed::Box::as_ptr"), [`as_mut_ptr`](struct.Box.html#method.as_mut_ptr "associated function std::boxed::Box::as_mut_ptr"), and [`as_non_null`](struct.Box.html#method.as_non_null "associated function std::boxed::Box::as_non_null").
Note that calling other methods that materialize references to the memory
may still invalidate this pointer.
See the example below for how this guarantee can be used.

##### [§](#examples-49)Examples

Due to the aliasing guarantee, the following code is legal:

```
#![feature(box_as_non_null)]

unsafe {
    let mut b = Box::new(0);
    let ptr1 = Box::as_non_null(&mut b);
    ptr1.write(1);
    let ptr2 = Box::as_non_null(&mut b);
    ptr2.write(2);
    // Notably, the write to `ptr2` did *not* invalidate `ptr1`:
    ptr1.write(3);
}
```

1.100.0 · [Source](../../src/alloc/boxed.rs.html#1955)

#### pub fn [allocator](#method.allocator)(b: &[Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [&A](../primitive.reference.html)

Returns a reference to the underlying allocator.

Note: this is an associated function, which means that you have
to call it as `Box::allocator(&b)` instead of `b.allocator()`. This
is so that there is no conflict with a method on the inner type.

1.26.0 · [Source](../../src/alloc/boxed.rs.html#2005-2007)

#### pub fn [leak](#method.leak)<'a>(b: [Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [&'a mut T](../primitive.reference.html) where A: 'a,

Consumes and leaks the `Box`, returning a mutable reference,
`&'a mut T`.

Note that the type `T` must outlive the chosen lifetime `'a`. If the type
has only static references, or none at all, then this may be chosen to be
`'static`.

This function is mainly useful for data that lives for the remainder of the program’s life,
i.e., memory that is meant to leak. If the memory should eventually be freed, prefer to use
[`Box::into_raw`](struct.Box.html#method.into_raw "associated function std::boxed::Box::into_raw") or [`Box::into_non_null`](struct.Box.html#method.into_non_null "associated function std::boxed::Box::into_non_null") instead. Reconstructing (“unleaking”) a `Box` from
the mutable reference returned here (e.g. via [`Box::from_raw`](struct.Box.html#method.from_raw "associated function std::boxed::Box::from_raw")) is only possible if the
allocator is `Global`, and even then it is a grey area (meaning it is possible under specific
circumstances but many seemingly harmless ways of doing it are undefined behavior) and should
be avoided.

Note: this is an associated function, which means that you have
to call it as `Box::leak(b)` instead of `b.leak()`. This
is so that there is no conflict with a method on the inner type.

##### [§](#examples-50)Examples

Simple usage:

```
let x = Box::new(41);
let static_ref: &'static mut usize = Box::leak(x);
*static_ref += 1;
assert_eq!(*static_ref, 42);
```

Unsized data:

```
let x = vec![1, 2, 3].into_boxed_slice();
let static_ref = Box::leak(x);
static_ref[0] = 4;
assert_eq!(*static_ref, [4, 2, 3]);
```

1.63.0 · [Source](../../src/alloc/boxed.rs.html#2046-2048)

#### pub fn [into\_pin](#method.into_pin)(boxed: [Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [Pin](../pin/struct.Pin.html "struct std::pin::Pin")<[Box](struct.Box.html "struct std::boxed::Box")<T, A>> where A: [StaticAllocator](../alloc/trait.StaticAllocator.html "trait std::alloc::StaticAllocator"),

Converts a `Box<T>` into a `Pin<Box<T>>`. If `T` does not implement [`Unpin`](../marker/trait.Unpin.html "trait std::marker::Unpin"), then
`*boxed` will be pinned in memory and unable to be moved.

This conversion does not allocate on the heap and happens in place.

This is also available via [`From`](../convert/trait.From.html "trait std::convert::From").

Constructing and pinning a `Box` with `Box::into_pin(Box::new(x))`
can also be written more concisely using `Box::pin(x)`.
This `into_pin` method is useful if you already have a `Box<T>`, or you are
constructing a (pinned) `Box` in a different way than with [`Box::new`](struct.Box.html#method.new "associated function std::boxed::Box::new").

##### [§](#notes)Notes

It’s not recommended that crates add an impl like `From<Box<T>> for Pin<T>`,
as it’ll introduce an ambiguity when calling `Pin::from`.
A demonstration of such a poor impl is shown below.

[ⓘ](# "This example deliberately fails to compile")

```
struct Foo; // A type defined in this crate.
impl From<Box<()>> for Pin<Foo> {
    fn from(_: Box<()>) -> Pin<Foo> {
        Pin::new(Foo)
    }
}

let foo = Box::new(());
let bar = Pin::from(foo);
```

Trait Implementations[§](#trait-implementations)
------------------------------------------------

1.80.0 · [Source](../../src/alloc/boxed/iter.rs.html#99)[§](#impl-Iterator-for-Box%3C%5BT%5D,+A%3E)

### impl<T, A> ![Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator") for [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

This implementation is required to make sure that the `Box<[T]>: IntoIterator`
implementation doesn’t overlap with `IntoIterator for T where T: Iterator` blanket.

1.80.0 · [Source](../../src/alloc/boxed/iter.rs.html#104)[§](#impl-Iterator-for-%26Box%3C%5BT%5D,+A%3E)

### impl<'a, T, A> ![Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator") for &'a [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

This implementation is required to make sure that the `&Box<[T]>: IntoIterator`
implementation doesn’t overlap with `IntoIterator for T where T: Iterator` blanket.

1.80.0 · [Source](../../src/alloc/boxed/iter.rs.html#109)[§](#impl-Iterator-for-%26mut+Box%3C%5BT%5D,+A%3E)

### impl<'a, T, A> ![Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator") for &'a mut [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

This implementation is required to make sure that the `&mut Box<[T]>: IntoIterator`
implementation doesn’t overlap with `IntoIterator for T where T: Iterator` blanket.

1.99.0 · [Source](../../src/alloc/boxed/iter.rs.html#200)[§](#impl-Iterator-for-Box%3C%5BI;+N%5D,+A%3E)

### impl<I, const N: [usize](../primitive.usize.html), A> ![Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator") for [Box](struct.Box.html "struct std::boxed::Box")<[[I; N]](../primitive.array.html), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

This implementation is required to make sure that the `Box<[I; N]>: IntoIterator`
implementation doesn’t overlap with `IntoIterator for T where T: Iterator` blanket.

1.99.0 · [Source](../../src/alloc/boxed/iter.rs.html#205)[§](#impl-Iterator-for-%26Box%3C%5BI;+N%5D,+A%3E)

### impl<'a, const N: [usize](../primitive.usize.html), I, A> ![Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator") for &'a [Box](struct.Box.html "struct std::boxed::Box")<[[I; N]](../primitive.array.html), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

This implementation is required to make sure that the `&Box<[I; N]>: IntoIterator`
implementation doesn’t overlap with `IntoIterator for T where T: Iterator` blanket.

1.99.0 · [Source](../../src/alloc/boxed/iter.rs.html#210)[§](#impl-Iterator-for-%26mut+Box%3C%5BI;+N%5D,+A%3E)

### impl<'a, const N: [usize](../primitive.usize.html), I, A> ![Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator") for &'a mut [Box](struct.Box.html "struct std::boxed::Box")<[[I; N]](../primitive.array.html), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

This implementation is required to make sure that the `&mut Box<[I; N]>: IntoIterator`
implementation doesn’t overlap with `IntoIterator for T where T: Iterator` blanket.

1.100.0 · [Source](../../src/alloc/boxed.rs.html#2575)[§](#impl-Allocator-for-Box%3CT,+A%3E)

### impl<T, A> [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where T: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2577)[§](#method.allocate)

#### fn [allocate](../alloc/trait.Allocator.html#tymethod.allocate)(&self, layout: [Layout](../alloc/struct.Layout.html "struct std::alloc::Layout")) -> [Result](../result/enum.Result.html "enum std::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](../alloc/struct.AllocError.html "struct std::alloc::AllocError")>

Attempts to allocate a block of memory. [Read more](../alloc/trait.Allocator.html#tymethod.allocate)

[Source](../../src/alloc/boxed.rs.html#2582)[§](#method.allocate_zeroed)

#### fn [allocate\_zeroed](../alloc/trait.Allocator.html#method.allocate_zeroed)(&self, layout: [Layout](../alloc/struct.Layout.html "struct std::alloc::Layout")) -> [Result](../result/enum.Result.html "enum std::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](../alloc/struct.AllocError.html "struct std::alloc::AllocError")>

Behaves like `allocate`, but also ensures that the returned memory is zero-initialized. [Read more](../alloc/trait.Allocator.html#method.allocate_zeroed)

[Source](../../src/alloc/boxed.rs.html#2587)[§](#method.deallocate)

#### unsafe fn [deallocate](../alloc/trait.Allocator.html#tymethod.deallocate)(&self, ptr: [NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[u8](../primitive.u8.html)>, layout: [Layout](../alloc/struct.Layout.html "struct std::alloc::Layout"))

Deallocates the memory referenced by `ptr`. [Read more](../alloc/trait.Allocator.html#tymethod.deallocate)

[Source](../../src/alloc/boxed.rs.html#2593-2598)[§](#method.grow)

#### unsafe fn [grow](../alloc/trait.Allocator.html#method.grow)( &self, ptr: [NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[u8](../primitive.u8.html)>, old\_layout: [Layout](../alloc/struct.Layout.html "struct std::alloc::Layout"), new\_layout: [Layout](../alloc/struct.Layout.html "struct std::alloc::Layout"), ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](../alloc/struct.AllocError.html "struct std::alloc::AllocError")>

Attempts to extend the memory block. [Read more](../alloc/trait.Allocator.html#method.grow)

[Source](../../src/alloc/boxed.rs.html#2604-2609)[§](#method.grow_zeroed)

#### unsafe fn [grow\_zeroed](../alloc/trait.Allocator.html#method.grow_zeroed)( &self, ptr: [NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[u8](../primitive.u8.html)>, old\_layout: [Layout](../alloc/struct.Layout.html "struct std::alloc::Layout"), new\_layout: [Layout](../alloc/struct.Layout.html "struct std::alloc::Layout"), ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](../alloc/struct.AllocError.html "struct std::alloc::AllocError")>

Behaves like `grow`, but also ensures that the new contents are set to zero before being
returned. [Read more](../alloc/trait.Allocator.html#method.grow_zeroed)

[Source](../../src/alloc/boxed.rs.html#2615-2620)[§](#method.shrink)

#### unsafe fn [shrink](../alloc/trait.Allocator.html#method.shrink)( &self, ptr: [NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[u8](../primitive.u8.html)>, old\_layout: [Layout](../alloc/struct.Layout.html "struct std::alloc::Layout"), new\_layout: [Layout](../alloc/struct.Layout.html "struct std::alloc::Layout"), ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[NonNull](../ptr/struct.NonNull.html "struct std::ptr::NonNull")<[[u8](../primitive.u8.html)]>, [AllocError](../alloc/struct.AllocError.html "struct std::alloc::AllocError")>

Attempts to shrink the memory block. [Read more](../alloc/trait.Allocator.html#method.shrink)

1.64.0 · [Source](../../src/std/os/fd/owned.rs.html#478-483)[§](#impl-AsFd-for-Box%3CT,+A%3E)

### impl<T: [AsFd](../os/fd/trait.AsFd.html "trait std::os::fd::AsFd") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator")> [AsFd](../os/fd/trait.AsFd.html "trait std::os::fd::AsFd") for [Box](struct.Box.html "struct std::boxed::Box")<T, A>

Available on **Hermit or Motor OS or Trusty or Unix or WASI** only.

[Source](../../src/std/os/fd/owned.rs.html#480-482)[§](#method.as_fd)

#### fn [as\_fd](../os/fd/trait.AsFd.html#tymethod.as_fd)(&self) -> [BorrowedFd](../os/fd/struct.BorrowedFd.html "struct std::os::fd::BorrowedFd")<'\_>

Borrows the file descriptor. [Read more](../os/fd/trait.AsFd.html#tymethod.as_fd)

1.71.0 · [Source](../../src/std/os/windows/io/handle.rs.html#495-500)[§](#impl-AsHandle-for-Box%3CT,+A%3E)

### impl<T: [AsHandle](../os/windows/io/trait.AsHandle.html "trait std::os::windows::io::AsHandle") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator")> [AsHandle](../os/windows/io/trait.AsHandle.html "trait std::os::windows::io::AsHandle") for [Box](struct.Box.html "struct std::boxed::Box")<T, A>

Available on **Windows** only.

[Source](../../src/std/os/windows/io/handle.rs.html#497-499)[§](#method.as_handle)

#### fn [as\_handle](../os/windows/io/trait.AsHandle.html#tymethod.as_handle)(&self) -> [BorrowedHandle](../os/windows/io/struct.BorrowedHandle.html "struct std::os::windows::io::BorrowedHandle")<'\_>

Borrows the handle. [Read more](../os/windows/io/trait.AsHandle.html#tymethod.as_handle)

1.5.0 · [Source](../../src/alloc/boxed.rs.html#2495)[§](#impl-AsMut%3CT%3E-for-Box%3CT,+A%3E)

### impl<T, A> [AsMut](../convert/trait.AsMut.html "trait std::convert::AsMut")<T> for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"), T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/alloc/boxed.rs.html#2496)[§](#method.as_mut)

#### fn [as\_mut](../convert/trait.AsMut.html#tymethod.as_mut)(&mut self) -> [&mut T](../primitive.reference.html)

Converts this type into a mutable reference of the (usually inferred) input type.

1.63.0 · [Source](../../src/std/os/fd/raw.rs.html#286-291)[§](#impl-AsRawFd-for-Box%3CT,+A%3E)

### impl<T: [AsRawFd](../os/fd/trait.AsRawFd.html "trait std::os::fd::AsRawFd"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator")> [AsRawFd](../os/fd/trait.AsRawFd.html "trait std::os::fd::AsRawFd") for [Box](struct.Box.html "struct std::boxed::Box")<T, A>

Available on **Hermit or Motor OS or Trusty or Unix or WASI** only.

[Source](../../src/std/os/fd/raw.rs.html#288-290)[§](#method.as_raw_fd)

#### fn [as\_raw\_fd](../os/fd/trait.AsRawFd.html#tymethod.as_raw_fd)(&self) -> [RawFd](../os/fd/type.RawFd.html "type std::os::fd::RawFd")

Extracts the raw file descriptor. [Read more](../os/fd/trait.AsRawFd.html#tymethod.as_raw_fd)

1.5.0 · [Source](../../src/alloc/boxed.rs.html#2488)[§](#impl-AsRef%3CT%3E-for-Box%3CT,+A%3E)

### impl<T, A> [AsRef](../convert/trait.AsRef.html "trait std::convert::AsRef")<T> for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"), T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/alloc/boxed.rs.html#2489)[§](#method.as_ref)

#### fn [as\_ref](../convert/trait.AsRef.html#tymethod.as_ref)(&self) -> [&T](../primitive.reference.html)

Converts this type into a shared reference of the (usually inferred) input type.

1.71.0 · [Source](../../src/std/os/windows/io/socket.rs.html#279-284)[§](#impl-AsSocket-for-Box%3CT,+A%3E)

### impl<T: [AsSocket](../os/windows/io/trait.AsSocket.html "trait std::os::windows::io::AsSocket"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator")> [AsSocket](../os/windows/io/trait.AsSocket.html "trait std::os::windows::io::AsSocket") for [Box](struct.Box.html "struct std::boxed::Box")<T, A>

Available on **Windows** only.

[Source](../../src/std/os/windows/io/socket.rs.html#281-283)[§](#method.as_socket)

#### fn [as\_socket](../os/windows/io/trait.AsSocket.html#tymethod.as_socket)(&self) -> [BorrowedSocket](../os/windows/io/struct.BorrowedSocket.html "struct std::os::windows::io::BorrowedSocket")<'\_>

Borrows the socket.

1.85.0 · [Source](../../src/alloc/boxed.rs.html#2436)[§](#impl-AsyncFn%3CArgs%3E-for-Box%3CF,+A%3E)

### impl<Args, F, A> [AsyncFn](../ops/trait.AsyncFn.html "trait std::ops::AsyncFn")<Args> for [Box](struct.Box.html "struct std::boxed::Box")<F, A> where Args: [Tuple](../marker/trait.Tuple.html "trait std::marker::Tuple"), F: [AsyncFn](../ops/trait.AsyncFn.html "trait std::ops::AsyncFn")<Args> + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2437)[§](#method.async_call)

#### extern "rust-call" fn [async\_call](../ops/trait.AsyncFn.html#tymethod.async_call)( &self, args: Args, ) -> <[Box](struct.Box.html "struct std::boxed::Box")<F, A> as [AsyncFnMut](../ops/trait.AsyncFnMut.html "trait std::ops::AsyncFnMut")<Args>>::[CallRefFuture](../ops/trait.AsyncFnMut.html#associatedtype.CallRefFuture "type std::ops::AsyncFnMut::CallRefFuture")<'\_>

🔬This is a nightly-only experimental API. (`async_fn_traits`)

Call the [`AsyncFn`](../ops/trait.AsyncFn.html "trait std::ops::AsyncFn"), returning a future which may borrow from the called closure.

1.85.0 · [Source](../../src/alloc/boxed.rs.html#2424)[§](#impl-AsyncFnMut%3CArgs%3E-for-Box%3CF,+A%3E)

### impl<Args, F, A> [AsyncFnMut](../ops/trait.AsyncFnMut.html "trait std::ops::AsyncFnMut")<Args> for [Box](struct.Box.html "struct std::boxed::Box")<F, A> where Args: [Tuple](../marker/trait.Tuple.html "trait std::marker::Tuple"), F: [AsyncFnMut](../ops/trait.AsyncFnMut.html "trait std::ops::AsyncFnMut")<Args> + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2425)[§](#associatedtype.CallRefFuture)

#### type [CallRefFuture](../ops/trait.AsyncFnMut.html#associatedtype.CallRefFuture)<'a> = <F as [AsyncFnMut](../ops/trait.AsyncFnMut.html "trait std::ops::AsyncFnMut")<Args>>::[CallRefFuture](../ops/trait.AsyncFnMut.html#associatedtype.CallRefFuture "type std::ops::AsyncFnMut::CallRefFuture")<'a> where [Box](struct.Box.html "struct std::boxed::Box")<F, A>: 'a

🔬This is a nightly-only experimental API. (`async_fn_traits`)

Future returned by [`AsyncFnMut::async_call_mut`](../ops/trait.AsyncFnMut.html#tymethod.async_call_mut "method std::ops::AsyncFnMut::async_call_mut") and [`AsyncFn::async_call`](../ops/trait.AsyncFn.html#tymethod.async_call "method std::ops::AsyncFn::async_call").

[Source](../../src/alloc/boxed.rs.html#2430)[§](#method.async_call_mut)

#### extern "rust-call" fn [async\_call\_mut](../ops/trait.AsyncFnMut.html#tymethod.async_call_mut)( &mut self, args: Args, ) -> <[Box](struct.Box.html "struct std::boxed::Box")<F, A> as [AsyncFnMut](../ops/trait.AsyncFnMut.html "trait std::ops::AsyncFnMut")<Args>>::[CallRefFuture](../ops/trait.AsyncFnMut.html#associatedtype.CallRefFuture "type std::ops::AsyncFnMut::CallRefFuture")<'\_>

🔬This is a nightly-only experimental API. (`async_fn_traits`)

Call the [`AsyncFnMut`](../ops/trait.AsyncFnMut.html "trait std::ops::AsyncFnMut"), returning a future which may borrow from the called closure.

1.85.0 · [Source](../../src/alloc/boxed.rs.html#2414)[§](#impl-AsyncFnOnce%3CArgs%3E-for-Box%3CF,+A%3E)

### impl<Args, F, A> [AsyncFnOnce](../ops/trait.AsyncFnOnce.html "trait std::ops::AsyncFnOnce")<Args> for [Box](struct.Box.html "struct std::boxed::Box")<F, A> where Args: [Tuple](../marker/trait.Tuple.html "trait std::marker::Tuple"), F: [AsyncFnOnce](../ops/trait.AsyncFnOnce.html "trait std::ops::AsyncFnOnce")<Args> + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2415)[§](#associatedtype.Output)

#### type [Output](../ops/trait.AsyncFnOnce.html#associatedtype.Output) = <F as [AsyncFnOnce](../ops/trait.AsyncFnOnce.html "trait std::ops::AsyncFnOnce")<Args>>::[Output](../ops/trait.AsyncFnOnce.html#associatedtype.Output "type std::ops::AsyncFnOnce::Output")

🔬This is a nightly-only experimental API. (`async_fn_traits`)

Output type of the called closure’s future.

[Source](../../src/alloc/boxed.rs.html#2416)[§](#associatedtype.CallOnceFuture)

#### type [CallOnceFuture](../ops/trait.AsyncFnOnce.html#associatedtype.CallOnceFuture) = <F as [AsyncFnOnce](../ops/trait.AsyncFnOnce.html "trait std::ops::AsyncFnOnce")<Args>>::[CallOnceFuture](../ops/trait.AsyncFnOnce.html#associatedtype.CallOnceFuture "type std::ops::AsyncFnOnce::CallOnceFuture")

🔬This is a nightly-only experimental API. (`async_fn_traits`)

Future returned by [`AsyncFnOnce::async_call_once`](../ops/trait.AsyncFnOnce.html#tymethod.async_call_once "method std::ops::AsyncFnOnce::async_call_once").

[Source](../../src/alloc/boxed.rs.html#2418)[§](#method.async_call_once)

#### extern "rust-call" fn [async\_call\_once](../ops/trait.AsyncFnOnce.html#tymethod.async_call_once)( self, args: Args, ) -> <[Box](struct.Box.html "struct std::boxed::Box")<F, A> as [AsyncFnOnce](../ops/trait.AsyncFnOnce.html "trait std::ops::AsyncFnOnce")<Args>>::[CallOnceFuture](../ops/trait.AsyncFnOnce.html#associatedtype.CallOnceFuture "type std::ops::AsyncFnOnce::CallOnceFuture")

🔬This is a nightly-only experimental API. (`async_fn_traits`)

Call the [`AsyncFnOnce`](../ops/trait.AsyncFnOnce.html "trait std::ops::AsyncFnOnce"), returning a future which may move out of the called closure.

[Source](../../src/alloc/boxed/iter.rs.html#84)[§](#impl-AsyncIterator-for-Box%3CS%3E)

### impl<S> [AsyncIterator](../async_iter/trait.AsyncIterator.html "trait std::async_iter::AsyncIterator") for [Box](struct.Box.html "struct std::boxed::Box")<S> where S: [AsyncIterator](../async_iter/trait.AsyncIterator.html "trait std::async_iter::AsyncIterator") + [Unpin](../marker/trait.Unpin.html "trait std::marker::Unpin") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/alloc/boxed/iter.rs.html#85)[§](#associatedtype.Item)

#### type [Item](../async_iter/trait.AsyncIterator.html#associatedtype.Item) = <S as [AsyncIterator](../async_iter/trait.AsyncIterator.html "trait std::async_iter::AsyncIterator")>::[Item](../async_iter/trait.AsyncIterator.html#associatedtype.Item "type std::async_iter::AsyncIterator::Item")

🔬This is a nightly-only experimental API. (`async_iterator` [#79024](https://github.com/rust-lang/rust/issues/79024))

The type of items yielded by the async iterator.

[Source](../../src/alloc/boxed/iter.rs.html#87)[§](#method.poll_next)

#### fn [poll\_next](../async_iter/trait.AsyncIterator.html#tymethod.poll_next)( self: [Pin](../pin/struct.Pin.html "struct std::pin::Pin")<&mut [Box](struct.Box.html "struct std::boxed::Box")<S>>, cx: &mut [Context](../task/struct.Context.html "struct std::task::Context")<'\_>, ) -> [Poll](../task/enum.Poll.html "enum std::task::Poll")<[Option](../option/enum.Option.html "enum std::option::Option")<<[Box](struct.Box.html "struct std::boxed::Box")<S> as [AsyncIterator](../async_iter/trait.AsyncIterator.html "trait std::async_iter::AsyncIterator")>::[Item](../async_iter/trait.AsyncIterator.html#associatedtype.Item "type std::async_iter::AsyncIterator::Item")>>

🔬This is a nightly-only experimental API. (`async_iterator` [#79024](https://github.com/rust-lang/rust/issues/79024))

Attempts to pull out the next value of this async iterator, registering the
current task for wakeup if the value is not yet available, and returning
`None` if the async iterator is exhausted. [Read more](../async_iter/trait.AsyncIterator.html#tymethod.poll_next)

[Source](../../src/alloc/boxed/iter.rs.html#91)[§](#method.size_hint)

#### fn [size\_hint](../async_iter/trait.AsyncIterator.html#method.size_hint)(&self) -> ([usize](../primitive.usize.html), [Option](../option/enum.Option.html "enum std::option::Option")<[usize](../primitive.usize.html)>)

🔬This is a nightly-only experimental API. (`async_iterator` [#79024](https://github.com/rust-lang/rust/issues/79024))

Returns the bounds on the remaining length of the async iterator. [Read more](../async_iter/trait.AsyncIterator.html#method.size_hint)

1.1.0 · [Source](../../src/alloc/boxed.rs.html#2474)[§](#impl-Borrow%3CT%3E-for-Box%3CT,+A%3E)

### impl<T, A> [Borrow](../borrow/trait.Borrow.html "trait std::borrow::Borrow")<T> for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"), T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/alloc/boxed.rs.html#2475)[§](#method.borrow)

#### fn [borrow](../borrow/trait.Borrow.html#tymethod.borrow)(&self) -> [&T](../primitive.reference.html)

Immutably borrows from an owned value. [Read more](../borrow/trait.Borrow.html#tymethod.borrow)

1.1.0 · [Source](../../src/alloc/boxed.rs.html#2481)[§](#impl-BorrowMut%3CT%3E-for-Box%3CT,+A%3E)

### impl<T, A> [BorrowMut](../borrow/trait.BorrowMut.html "trait std::borrow::BorrowMut")<T> for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"), T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/alloc/boxed.rs.html#2482)[§](#method.borrow_mut)

#### fn [borrow\_mut](../borrow/trait.BorrowMut.html#tymethod.borrow_mut)(&mut self) -> [&mut T](../primitive.reference.html)

Mutably borrows from an owned value. [Read more](../borrow/trait.BorrowMut.html#tymethod.borrow_mut)

1.0.0 · [Source](../../src/alloc/io/impls.rs.html#215)[§](#impl-BufRead-for-Box%3CB,+A%3E)

### impl<B, A> [BufRead](../io/trait.BufRead.html "trait std::io::BufRead") for [Box](struct.Box.html "struct std::boxed::Box")<B, A> where B: [BufRead](../io/trait.BufRead.html "trait std::io::BufRead") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/io/impls.rs.html#217)[§](#method.fill_buf)

#### fn [fill\_buf](../io/trait.BufRead.html#tymethod.fill_buf)(&mut self) -> [Result](../result/enum.Result.html "enum std::result::Result")<&[[u8](../primitive.u8.html)], [Error](../io/struct.Error.html "struct std::io::Error")>

Returns the contents of the internal buffer, filling it with more data, via [`Read`](../io/trait.Read.html "trait std::io::Read") methods, if empty. [Read more](../io/trait.BufRead.html#tymethod.fill_buf)

[Source](../../src/alloc/io/impls.rs.html#222)[§](#method.consume)

#### fn [consume](../io/trait.BufRead.html#tymethod.consume)(&mut self, amt: [usize](../primitive.usize.html))

Marks the given `amount` of additional bytes from the internal buffer as having been read.
Subsequent calls to `read` only return bytes that have not been marked as read. [Read more](../io/trait.BufRead.html#tymethod.consume)

[Source](../../src/alloc/io/impls.rs.html#227)[§](#method.has_data_left)

#### fn [has\_data\_left](../io/trait.BufRead.html#method.has_data_left)(&mut self) -> [Result](../result/enum.Result.html "enum std::result::Result")<[bool](../primitive.bool.html), [Error](../io/struct.Error.html "struct std::io::Error")>

🔬This is a nightly-only experimental API. (`buf_read_has_data_left` [#86423](https://github.com/rust-lang/rust/issues/86423))

Checks if there is any data left to be `read`. [Read more](../io/trait.BufRead.html#method.has_data_left)

[Source](../../src/alloc/io/impls.rs.html#232)[§](#method.read_until)

#### fn [read\_until](../io/trait.BufRead.html#method.read_until)(&mut self, byte: [u8](../primitive.u8.html), buf: &mut [Vec](../vec/struct.Vec.html "struct std::vec::Vec")<[u8](../primitive.u8.html)>) -> [Result](../result/enum.Result.html "enum std::result::Result")<[usize](../primitive.usize.html), [Error](../io/struct.Error.html "struct std::io::Error")>

Reads all bytes into `buf` until the delimiter `byte` or EOF is reached. [Read more](../io/trait.BufRead.html#method.read_until)

[Source](../../src/alloc/io/impls.rs.html#237)[§](#method.skip_until)

#### fn [skip\_until](../io/trait.BufRead.html#method.skip_until)(&mut self, byte: [u8](../primitive.u8.html)) -> [Result](../result/enum.Result.html "enum std::result::Result")<[usize](../primitive.usize.html), [Error](../io/struct.Error.html "struct std::io::Error")>

Skips all bytes until the delimiter `byte` or EOF is reached. [Read more](../io/trait.BufRead.html#method.skip_until)

[Source](../../src/alloc/io/impls.rs.html#242)[§](#method.read_line)

#### fn [read\_line](../io/trait.BufRead.html#method.read_line)(&mut self, buf: &mut [String](../string/struct.String.html "struct std::string::String")) -> [Result](../result/enum.Result.html "enum std::result::Result")<[usize](../primitive.usize.html), [Error](../io/struct.Error.html "struct std::io::Error")>

Reads all bytes until a newline (the `0xA` byte) is reached, and append
them to the provided [`String`](../string/struct.String.html "struct std::string::String") buffer. [Read more](../io/trait.BufRead.html#method.read_line)

1.0.0 · [Source](../../src/alloc/io/buf_read.rs.html#383-385)[§](#method.split)

#### fn [split](../io/trait.BufRead.html#method.split)(self, byte: [u8](../primitive.u8.html)) -> [Split](../io/struct.Split.html "struct std::io::Split")<Self> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Returns an iterator over the contents of this reader split on the byte
`byte`. [Read more](../io/trait.BufRead.html#method.split)

1.0.0 · [Source](../../src/alloc/io/buf_read.rs.html#422-424)[§](#method.lines)

#### fn [lines](../io/trait.BufRead.html#method.lines)(self) -> [Lines](../io/struct.Lines.html "struct std::io::Lines")<Self> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Returns an iterator over the lines of this reader. [Read more](../io/trait.BufRead.html#method.lines)

1.0.0 · [Source](../../src/alloc/boxed.rs.html#2144)[§](#impl-Clone-for-Box%3CT,+A%3E)

### impl<T, A> [Clone](../clone/trait.Clone.html "trait std::clone::Clone") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where T: [Clone](../clone/trait.Clone.html "trait std::clone::Clone"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator") + [Clone](../clone/trait.Clone.html "trait std::clone::Clone"),

[Source](../../src/alloc/boxed.rs.html#2160)[§](#method.clone)

#### fn [clone](../clone/trait.Clone.html#tymethod.clone)(&self) -> [Box](struct.Box.html "struct std::boxed::Box")<T, A>

Returns a new box with a `clone()` of this box’s contents.

##### [§](#examples-51)Examples

```
let x = Box::new(5);
let y = x.clone();

// The value is the same
assert_eq!(x, y);

// But they are unique objects
assert_ne!(&*x as *const i32, &*y as *const i32);
```

[Source](../../src/alloc/boxed.rs.html#2188)[§](#method.clone_from)

#### fn [clone\_from](../clone/trait.Clone.html#method.clone_from)(&mut self, source: &[Box](struct.Box.html "struct std::boxed::Box")<T, A>)

Copies `source`’s contents into `self` without creating a new allocation.

##### [§](#examples-52)Examples

```
let x = Box::new(5);
let mut y = Box::new(10);
let yp: *const i32 = &*y;

y.clone_from(&x);

// The value is the same
assert_eq!(x, y);

// And no allocation occurred
assert_eq!(yp, &*y);
```

1.3.0 · [Source](../../src/alloc/boxed.rs.html#2195)[§](#impl-Clone-for-Box%3C%5BT%5D,+A%3E)

### impl<T, A> [Clone](../clone/trait.Clone.html "trait std::clone::Clone") for [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A> where T: [Clone](../clone/trait.Clone.html "trait std::clone::Clone"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator") + [Clone](../clone/trait.Clone.html "trait std::clone::Clone"),

[Source](../../src/alloc/boxed.rs.html#2219)[§](#method.clone_from-1)

#### fn [clone\_from](../clone/trait.Clone.html#method.clone_from)(&mut self, source: &[Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A>)

Copies `source`’s contents into `self` without creating a new allocation,
so long as the two are of the same length.

##### [§](#examples-53)Examples

```
let x = Box::new([5, 6, 7]);
let mut y = Box::new([8, 9, 10]);
let yp: *const [i32] = &*y;

y.clone_from(&x);

// The value is the same
assert_eq!(x, y);

// And no allocation occurred
assert_eq!(yp, &*y);
```

[Source](../../src/alloc/boxed.rs.html#2196)[§](#method.clone-1)

#### fn [clone](../clone/trait.Clone.html#tymethod.clone)(&self) -> [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A>

Returns a duplicate of the value. [Read more](../clone/trait.Clone.html#tymethod.clone)

1.3.0 · [Source](../../src/alloc/boxed.rs.html#2230)[§](#impl-Clone-for-Box%3Cstr,+A%3E)

### impl<A> [Clone](../clone/trait.Clone.html "trait std::clone::Clone") for [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator") + [Clone](../clone/trait.Clone.html "trait std::clone::Clone"),

[Source](../../src/alloc/boxed.rs.html#2231)[§](#method.clone-2)

#### fn [clone](../clone/trait.Clone.html#tymethod.clone)(&self) -> [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html), A>

Returns a duplicate of the value. [Read more](../clone/trait.Clone.html#tymethod.clone)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/142757 "Tracking issue for const_clone")) · [Source](../../src/core/clone.rs.html#245-247)[§](#method.clone_from-2)

#### fn [clone\_from](../clone/trait.Clone.html#method.clone_from)(&mut self, source: &Self)

Performs copy-assignment from `source`. [Read more](../clone/trait.Clone.html#method.clone_from)

[Source](../../src/alloc/bstr.rs.html#601)[§](#impl-Clone-for-Box%3CByteStr,+A%3E)

### impl<A> [Clone](../clone/trait.Clone.html "trait std::clone::Clone") for [Box](struct.Box.html "struct std::boxed::Box")<[ByteStr](../bstr/struct.ByteStr.html "struct std::bstr::ByteStr"), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator") + [Clone](../clone/trait.Clone.html "trait std::clone::Clone"),

[Source](../../src/alloc/bstr.rs.html#603)[§](#method.clone-3)

#### fn [clone](../clone/trait.Clone.html#tymethod.clone)(&self) -> [Box](struct.Box.html "struct std::boxed::Box")<[ByteStr](../bstr/struct.ByteStr.html "struct std::bstr::ByteStr"), A>

Returns a duplicate of the value. [Read more](../clone/trait.Clone.html#tymethod.clone)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/142757 "Tracking issue for const_clone")) · [Source](../../src/core/clone.rs.html#245-247)[§](#method.clone_from-3)

#### fn [clone\_from](../clone/trait.Clone.html#method.clone_from)(&mut self, source: &Self)

Performs copy-assignment from `source`. [Read more](../clone/trait.Clone.html#method.clone_from)

1.29.0 · [Source](../../src/alloc/ffi/c_str.rs.html#867)[§](#impl-Clone-for-Box%3CCStr,+A%3E)

### impl<A> [Clone](../clone/trait.Clone.html "trait std::clone::Clone") for [Box](struct.Box.html "struct std::boxed::Box")<[CStr](../ffi/struct.CStr.html "struct std::ffi::CStr"), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator") + [Clone](../clone/trait.Clone.html "trait std::clone::Clone"),

[Source](../../src/alloc/ffi/c_str.rs.html#869)[§](#method.clone-4)

#### fn [clone](../clone/trait.Clone.html#tymethod.clone)(&self) -> [Box](struct.Box.html "struct std::boxed::Box")<[CStr](../ffi/struct.CStr.html "struct std::ffi::CStr"), A>

Returns a duplicate of the value. [Read more](../clone/trait.Clone.html#tymethod.clone)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/142757 "Tracking issue for const_clone")) · [Source](../../src/core/clone.rs.html#245-247)[§](#method.clone_from-4)

#### fn [clone\_from](../clone/trait.Clone.html#method.clone_from)(&mut self, source: &Self)

Performs copy-assignment from `source`. [Read more](../clone/trait.Clone.html#method.clone_from)

1.29.0 · [Source](../../src/std/ffi/os_str.rs.html#1399-1404)[§](#impl-Clone-for-Box%3COsStr,+A%3E)

### impl<A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator") + [Clone](../clone/trait.Clone.html "trait std::clone::Clone")> [Clone](../clone/trait.Clone.html "trait std::clone::Clone") for [Box](struct.Box.html "struct std::boxed::Box")<[OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr"), A>

[Source](../../src/std/ffi/os_str.rs.html#1401-1403)[§](#method.clone-5)

#### fn [clone](../clone/trait.Clone.html#tymethod.clone)(&self) -> Self

Returns a duplicate of the value. [Read more](../clone/trait.Clone.html#tymethod.clone)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/142757 "Tracking issue for const_clone")) · [Source](../../src/core/clone.rs.html#245-247)[§](#method.clone_from-5)

#### fn [clone\_from](../clone/trait.Clone.html#method.clone_from)(&mut self, source: &Self)

Performs copy-assignment from `source`. [Read more](../clone/trait.Clone.html#method.clone_from)

1.29.0 · [Source](../../src/std/path.rs.html#1976-1981)[§](#impl-Clone-for-Box%3CPath,+A%3E)

### impl<A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator") + [Clone](../clone/trait.Clone.html "trait std::clone::Clone")> [Clone](../clone/trait.Clone.html "trait std::clone::Clone") for [Box](struct.Box.html "struct std::boxed::Box")<[Path](../path/struct.Path.html "struct std::path::Path"), A>

[Source](../../src/std/path.rs.html#1978-1980)[§](#method.clone-6)

#### fn [clone](../clone/trait.Clone.html#tymethod.clone)(&self) -> Self

Returns a duplicate of the value. [Read more](../clone/trait.Clone.html#tymethod.clone)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/142757 "Tracking issue for const_clone")) · [Source](../../src/core/clone.rs.html#245-247)[§](#method.clone_from-6)

#### fn [clone\_from](../clone/trait.Clone.html#method.clone_from)(&mut self, source: &Self)

Performs copy-assignment from `source`. [Read more](../clone/trait.Clone.html#method.clone_from)

[Source](../../src/alloc/boxed.rs.html#2443)[§](#impl-CoerceUnsized%3CBox%3CU,+A%3E%3E-for-Box%3CT,+A%3E)

### impl<T, U, A> [CoerceUnsized](../ops/trait.CoerceUnsized.html "trait std::ops::CoerceUnsized")<[Box](struct.Box.html "struct std::boxed::Box")<U, A>> for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where T: [Unsize](../marker/trait.Unsize.html "trait std::marker::Unsize")<U> + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"), U: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/alloc/boxed.rs.html#2527)[§](#impl-Coroutine%3CR%3E-for-Box%3CG,+A%3E)

### impl<G, R, A> [Coroutine](../ops/trait.Coroutine.html "trait std::ops::Coroutine")<R> for [Box](struct.Box.html "struct std::boxed::Box")<G, A> where G: [Coroutine](../ops/trait.Coroutine.html "trait std::ops::Coroutine")<R> + [Unpin](../marker/trait.Unpin.html "trait std::marker::Unpin") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2528)[§](#associatedtype.Yield)

#### type [Yield](../ops/trait.Coroutine.html#associatedtype.Yield) = <G as [Coroutine](../ops/trait.Coroutine.html "trait std::ops::Coroutine")<R>>::[Yield](../ops/trait.Coroutine.html#associatedtype.Yield "type std::ops::Coroutine::Yield")

🔬This is a nightly-only experimental API. (`coroutine_trait` [#43122](https://github.com/rust-lang/rust/issues/43122))

The type of value this coroutine yields. [Read more](../ops/trait.Coroutine.html#associatedtype.Yield)

[Source](../../src/alloc/boxed.rs.html#2529)[§](#associatedtype.Return)

#### type [Return](../ops/trait.Coroutine.html#associatedtype.Return) = <G as [Coroutine](../ops/trait.Coroutine.html "trait std::ops::Coroutine")<R>>::[Return](../ops/trait.Coroutine.html#associatedtype.Return "type std::ops::Coroutine::Return")

🔬This is a nightly-only experimental API. (`coroutine_trait` [#43122](https://github.com/rust-lang/rust/issues/43122))

The type of value this coroutine returns. [Read more](../ops/trait.Coroutine.html#associatedtype.Return)

[Source](../../src/alloc/boxed.rs.html#2531)[§](#method.resume)

#### fn [resume](../ops/trait.Coroutine.html#tymethod.resume)( self: [Pin](../pin/struct.Pin.html "struct std::pin::Pin")<&mut [Box](struct.Box.html "struct std::boxed::Box")<G, A>>, arg: R, ) -> [CoroutineState](../ops/enum.CoroutineState.html "enum std::ops::CoroutineState")<<[Box](struct.Box.html "struct std::boxed::Box")<G, A> as [Coroutine](../ops/trait.Coroutine.html "trait std::ops::Coroutine")<R>>::[Yield](../ops/trait.Coroutine.html#associatedtype.Yield "type std::ops::Coroutine::Yield"), <[Box](struct.Box.html "struct std::boxed::Box")<G, A> as [Coroutine](../ops/trait.Coroutine.html "trait std::ops::Coroutine")<R>>::[Return](../ops/trait.Coroutine.html#associatedtype.Return "type std::ops::Coroutine::Return")>

🔬This is a nightly-only experimental API. (`coroutine_trait` [#43122](https://github.com/rust-lang/rust/issues/43122))

Resumes the execution of this coroutine. [Read more](../ops/trait.Coroutine.html#tymethod.resume)

[Source](../../src/alloc/boxed.rs.html#2537-2539)[§](#impl-Coroutine%3CR%3E-for-Pin%3CBox%3CG,+A%3E%3E)

### impl<G, R, A> [Coroutine](../ops/trait.Coroutine.html "trait std::ops::Coroutine")<R> for [Pin](../pin/struct.Pin.html "struct std::pin::Pin")<[Box](struct.Box.html "struct std::boxed::Box")<G, A>> where G: [Coroutine](../ops/trait.Coroutine.html "trait std::ops::Coroutine")<R> + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator") + 'static,

[Source](../../src/alloc/boxed.rs.html#2541)[§](#associatedtype.Yield-1)

#### type [Yield](../ops/trait.Coroutine.html#associatedtype.Yield) = <G as [Coroutine](../ops/trait.Coroutine.html "trait std::ops::Coroutine")<R>>::[Yield](../ops/trait.Coroutine.html#associatedtype.Yield "type std::ops::Coroutine::Yield")

🔬This is a nightly-only experimental API. (`coroutine_trait` [#43122](https://github.com/rust-lang/rust/issues/43122))

The type of value this coroutine yields. [Read more](../ops/trait.Coroutine.html#associatedtype.Yield)

[Source](../../src/alloc/boxed.rs.html#2542)[§](#associatedtype.Return-1)

#### type [Return](../ops/trait.Coroutine.html#associatedtype.Return) = <G as [Coroutine](../ops/trait.Coroutine.html "trait std::ops::Coroutine")<R>>::[Return](../ops/trait.Coroutine.html#associatedtype.Return "type std::ops::Coroutine::Return")

🔬This is a nightly-only experimental API. (`coroutine_trait` [#43122](https://github.com/rust-lang/rust/issues/43122))

The type of value this coroutine returns. [Read more](../ops/trait.Coroutine.html#associatedtype.Return)

[Source](../../src/alloc/boxed.rs.html#2544)[§](#method.resume-1)

#### fn [resume](../ops/trait.Coroutine.html#tymethod.resume)( self: [Pin](../pin/struct.Pin.html "struct std::pin::Pin")<&mut [Pin](../pin/struct.Pin.html "struct std::pin::Pin")<[Box](struct.Box.html "struct std::boxed::Box")<G, A>>>, arg: R, ) -> [CoroutineState](../ops/enum.CoroutineState.html "enum std::ops::CoroutineState")<<[Pin](../pin/struct.Pin.html "struct std::pin::Pin")<[Box](struct.Box.html "struct std::boxed::Box")<G, A>> as [Coroutine](../ops/trait.Coroutine.html "trait std::ops::Coroutine")<R>>::[Yield](../ops/trait.Coroutine.html#associatedtype.Yield "type std::ops::Coroutine::Yield"), <[Pin](../pin/struct.Pin.html "struct std::pin::Pin")<[Box](struct.Box.html "struct std::boxed::Box")<G, A>> as [Coroutine](../ops/trait.Coroutine.html "trait std::ops::Coroutine")<R>>::[Return](../ops/trait.Coroutine.html#associatedtype.Return "type std::ops::Coroutine::Return")>

🔬This is a nightly-only experimental API. (`coroutine_trait` [#43122](https://github.com/rust-lang/rust/issues/43122))

Resumes the execution of this coroutine. [Read more](../ops/trait.Coroutine.html#tymethod.resume)

1.0.0 · [Source](../../src/alloc/boxed.rs.html#2352)[§](#impl-Debug-for-Box%3CT,+A%3E)

### impl<T, A> [Debug](../fmt/trait.Debug.html "trait std::fmt::Debug") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where T: [Debug](../fmt/trait.Debug.html "trait std::fmt::Debug") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2353)[§](#method.fmt)

#### fn [fmt](../fmt/trait.Debug.html#tymethod.fmt)(&self, f: &mut [Formatter](../fmt/struct.Formatter.html "struct std::fmt::Formatter")<'\_>) -> [Result](../result/enum.Result.html "enum std::result::Result")<[()](../primitive.unit.html), [Error](../fmt/struct.Error.html "struct std::fmt::Error")>

Formats the value using the given formatter. [Read more](../fmt/trait.Debug.html#tymethod.fmt)

1.0.0 · [Source](../../src/alloc/boxed.rs.html#2082)[§](#impl-Default-for-Box%3CT%3E)

### impl<T> [Default](../default/trait.Default.html "trait std::default::Default") for [Box](struct.Box.html "struct std::boxed::Box")<T> where T: [Default](../default/trait.Default.html "trait std::default::Default"),

[Source](../../src/alloc/boxed.rs.html#2085)[§](#method.default)

#### fn [default](../default/trait.Default.html#tymethod.default)() -> [Box](struct.Box.html "struct std::boxed::Box")<T>

Creates a `Box<T>`, with the `Default` value for `T`.

1.0.0 · [Source](../../src/alloc/boxed.rs.html#2104)[§](#impl-Default-for-Box%3C%5BT%5D%3E)

### impl<T> [Default](../default/trait.Default.html "trait std::default::Default") for [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html)>

[Source](../../src/alloc/boxed.rs.html#2107)[§](#method.default-1)

#### fn [default](../default/trait.Default.html#tymethod.default)() -> [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html)>

Creates an empty `[T]` inside a `Box`.

1.17.0 · [Source](../../src/alloc/boxed.rs.html#2115)[§](#impl-Default-for-Box%3Cstr%3E)

### impl [Default](../default/trait.Default.html "trait std::default::Default") for [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)>

[Source](../../src/alloc/boxed.rs.html#2117)[§](#method.default-2)

#### fn [default](../default/trait.Default.html#tymethod.default)() -> [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)>

Returns the “default value” for a type. [Read more](../default/trait.Default.html#tymethod.default)

1.91.0 · [Source](../../src/alloc/boxed.rs.html#2129-2132)[§](#impl-Default-for-Pin%3CBox%3CT%3E%3E)

### impl<T> [Default](../default/trait.Default.html "trait std::default::Default") for [Pin](../pin/struct.Pin.html "struct std::pin::Pin")<[Box](struct.Box.html "struct std::boxed::Box")<T>> where [Box](struct.Box.html "struct std::boxed::Box")<T>: [Default](../default/trait.Default.html "trait std::default::Default"), T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/alloc/boxed.rs.html#2135)[§](#method.default-3)

#### fn [default](../default/trait.Default.html#tymethod.default)() -> [Pin](../pin/struct.Pin.html "struct std::pin::Pin")<[Box](struct.Box.html "struct std::boxed::Box")<T>>

Returns the “default value” for a type. [Read more](../default/trait.Default.html#tymethod.default)

1.17.0 · [Source](../../src/alloc/ffi/c_str.rs.html#994)[§](#impl-Default-for-Box%3CCStr%3E)

### impl [Default](../default/trait.Default.html "trait std::default::Default") for [Box](struct.Box.html "struct std::boxed::Box")<[CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")>

[Source](../../src/alloc/ffi/c_str.rs.html#995)[§](#method.default-4)

#### fn [default](../default/trait.Default.html#tymethod.default)() -> [Box](struct.Box.html "struct std::boxed::Box")<[CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")>

Returns the “default value” for a type. [Read more](../default/trait.Default.html#tymethod.default)

1.17.0 · [Source](../../src/std/ffi/os_str.rs.html#1532-1538)[§](#impl-Default-for-Box%3COsStr%3E)

### impl [Default](../default/trait.Default.html "trait std::default::Default") for [Box](struct.Box.html "struct std::boxed::Box")<[OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")>

[Source](../../src/std/ffi/os_str.rs.html#1534-1537)[§](#method.default-5)

#### fn [default](../default/trait.Default.html#tymethod.default)() -> [Box](struct.Box.html "struct std::boxed::Box")<[OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")>

Returns the “default value” for a type. [Read more](../default/trait.Default.html#tymethod.default)

1.0.0 · [Source](../../src/alloc/boxed.rs.html#2369)[§](#impl-Deref-for-Box%3CT,+A%3E)

### impl<T, A> [Deref](../ops/trait.Deref.html "trait std::ops::Deref") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"), T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/alloc/boxed.rs.html#2370)[§](#associatedtype.Target)

#### type [Target](../ops/trait.Deref.html#associatedtype.Target) = T

The resulting type after dereferencing.

[Source](../../src/alloc/boxed.rs.html#2372)[§](#method.deref)

#### fn [deref](../ops/trait.Deref.html#tymethod.deref)(&self) -> [&T](../primitive.reference.html)

Dereferences the value.

1.0.0 · [Source](../../src/alloc/boxed.rs.html#2378)[§](#impl-DerefMut-for-Box%3CT,+A%3E)

### impl<T, A> [DerefMut](../ops/trait.DerefMut.html "trait std::ops::DerefMut") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"), T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/alloc/boxed.rs.html#2379)[§](#method.deref_mut)

#### fn [deref\_mut](../ops/trait.DerefMut.html#tymethod.deref_mut)(&mut self) -> [&mut T](../primitive.reference.html)

Mutably dereferences the value.

[Source](../../src/alloc/boxed.rs.html#2385)[§](#impl-DerefPure-for-Box%3CT,+A%3E)

### impl<T, A> [DerefPure](../ops/trait.DerefPure.html "trait std::ops::DerefPure") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"), T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/alloc/boxed.rs.html#2471)[§](#impl-DispatchFromDyn%3CBox%3CU%3E%3E-for-Box%3CT%3E)

### impl<T, U> [DispatchFromDyn](../ops/trait.DispatchFromDyn.html "trait std::ops::DispatchFromDyn")<[Box](struct.Box.html "struct std::boxed::Box")<U>> for [Box](struct.Box.html "struct std::boxed::Box")<T> where T: [Unsize](../marker/trait.Unsize.html "trait std::marker::Unsize")<U> + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), U: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

1.0.0 · [Source](../../src/alloc/boxed.rs.html#2345)[§](#impl-Display-for-Box%3CT,+A%3E)

### impl<T, A> [Display](../fmt/trait.Display.html "trait std::fmt::Display") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where T: [Display](../fmt/trait.Display.html "trait std::fmt::Display") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2346)[§](#method.fmt-1)

#### fn [fmt](../fmt/trait.Display.html#tymethod.fmt)(&self, f: &mut [Formatter](../fmt/struct.Formatter.html "struct std::fmt::Formatter")<'\_>) -> [Result](../result/enum.Result.html "enum std::result::Result")<[()](../primitive.unit.html), [Error](../fmt/struct.Error.html "struct std::fmt::Error")>

Formats the value using the given formatter. [Read more](../fmt/trait.Display.html#tymethod.fmt)

1.0.0 · [Source](../../src/alloc/boxed/iter.rs.html#62)[§](#impl-DoubleEndedIterator-for-Box%3CI,+A%3E)

### impl<I, A> [DoubleEndedIterator](../iter/trait.DoubleEndedIterator.html "trait std::iter::DoubleEndedIterator") for [Box](struct.Box.html "struct std::boxed::Box")<I, A> where I: [DoubleEndedIterator](../iter/trait.DoubleEndedIterator.html "trait std::iter::DoubleEndedIterator") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed/iter.rs.html#63)[§](#method.next_back)

#### fn [next\_back](../iter/trait.DoubleEndedIterator.html#tymethod.next_back)(&mut self) -> [Option](../option/enum.Option.html "enum std::option::Option")<<I as [Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator")>::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")>

Removes and returns an element from the end of the iterator. [Read more](../iter/trait.DoubleEndedIterator.html#tymethod.next_back)

[Source](../../src/alloc/boxed/iter.rs.html#66)[§](#method.nth_back)

#### fn [nth\_back](../iter/trait.DoubleEndedIterator.html#method.nth_back)(&mut self, n: [usize](../primitive.usize.html)) -> [Option](../option/enum.Option.html "enum std::option::Option")<<I as [Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator")>::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")>

Returns the `n`th element from the end of the iterator. [Read more](../iter/trait.DoubleEndedIterator.html#method.nth_back)

[Source](../../src/core/iter/traits/double_ended.rs.html#137-141)[§](#method.next_chunk_back)

#### fn [next\_chunk\_back](../iter/trait.DoubleEndedIterator.html#method.next_chunk_back)<const N: [usize](../primitive.usize.html)>( &mut self, ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"); [N](../primitive.array.html)], [IntoIter](../array/struct.IntoIter.html "struct std::array::IntoIter")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"), N>> where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

🔬This is a nightly-only experimental API. (`iter_next_chunk` [#98326](https://github.com/rust-lang/rust/issues/98326))

Advances from the back of the iterator and returns an array containing the next
`N` values in sequence. [Read more](../iter/trait.DoubleEndedIterator.html#method.next_chunk_back)

[Source](../../src/core/iter/traits/double_ended.rs.html#188-190)[§](#method.advance_back_by)

#### fn [advance\_back\_by](../iter/trait.DoubleEndedIterator.html#method.advance_back_by)(&mut self, n: [usize](../primitive.usize.html)) -> [Result](../result/enum.Result.html "enum std::result::Result")<[()](../primitive.unit.html), [NonZero](../num/struct.NonZero.html "struct std::num::NonZero")<[usize](../primitive.usize.html)>>

🔬This is a nightly-only experimental API. (`iter_advance_by` [#77404](https://github.com/rust-lang/rust/issues/77404))

Advances the iterator from the back by `n` elements. [Read more](../iter/trait.DoubleEndedIterator.html#method.advance_back_by)

1.27.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/double_ended.rs.html#286-290)[§](#method.try_rfold)

#### fn [try\_rfold](../iter/trait.DoubleEndedIterator.html#method.try_rfold)<B, F, R>(&mut self, init: B, f: F) -> R where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(B, Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> R, R: [Try](../ops/trait.Try.html "trait std::ops::Try")<Output = B>,

This is the reverse version of [`Iterator::try_fold()`](../iter/trait.Iterator.html#method.try_fold "method std::iter::Iterator::try_fold"): it takes
elements starting from the back of the iterator. [Read more](../iter/trait.DoubleEndedIterator.html#method.try_rfold)

1.27.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/double_ended.rs.html#357-360)[§](#method.rfold)

#### fn [rfold](../iter/trait.DoubleEndedIterator.html#method.rfold)<B, F>(self, init: B, f: F) -> B where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(B, Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> B,

An iterator method that reduces the iterator’s elements to a single,
final value, starting from the back. [Read more](../iter/trait.DoubleEndedIterator.html#method.rfold)

1.27.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/double_ended.rs.html#422-426)[§](#method.rfind)

#### fn [rfind](../iter/trait.DoubleEndedIterator.html#method.rfind)<P>(&mut self, predicate: P) -> [Option](../option/enum.Option.html "enum std::option::Option")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")> where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), P: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(&Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [bool](../primitive.bool.html),

Searches for an element of an iterator from the back that satisfies a predicate. [Read more](../iter/trait.DoubleEndedIterator.html#method.rfind)

1.0.0 · [Source](../../src/alloc/boxed.rs.html#2058)[§](#impl-Drop-for-Box%3CT,+A%3E)

### impl<T, A> [Drop](../ops/trait.Drop.html "trait std::ops::Drop") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"), T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/alloc/boxed.rs.html#2060)[§](#method.drop)

#### fn [drop](../ops/trait.Drop.html#method.drop)(&mut self)

Executes the destructor for this type. [Read more](../ops/trait.Drop.html#method.drop)

[Source](../../src/core/ops/drop.rs.html#267)[§](#method.pin_drop)

#### fn [pin\_drop](../ops/trait.Drop.html#method.pin_drop)(self: [Pin](../pin/struct.Pin.html "struct std::pin::Pin")<&mut Self>)

🔬This is a nightly-only experimental API. (`pin_ergonomics` [#130494](https://github.com/rust-lang/rust/issues/130494))

Execute the destructor for this type, but different to [`Drop::drop`](../ops/trait.Drop.html#method.drop "method std::ops::Drop::drop"), it requires `self`
to be pinned. [Read more](../ops/trait.Drop.html#method.pin_drop)

1.0.0 · [Source](../../src/alloc/boxed.rs.html#2283)[§](#impl-Eq-for-Box%3CT,+A%3E)

### impl<T, A> [Eq](../cmp/trait.Eq.html "trait std::cmp::Eq") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where T: [Eq](../cmp/trait.Eq.html "trait std::cmp::Eq") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

1.8.0 · [Source](../../src/alloc/boxed.rs.html#2559)[§](#impl-Error-for-Box%3CE,+A%3E)

### impl<E, A> [Error](../error/trait.Error.html "trait std::error::Error") for [Box](struct.Box.html "struct std::boxed::Box")<E, A> where E: [Error](../error/trait.Error.html "trait std::error::Error"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2561)[§](#method.cause)

#### fn [cause](../error/trait.Error.html#method.cause)(&self) -> [Option](../option/enum.Option.html "enum std::option::Option")<&dyn [Error](../error/trait.Error.html "trait std::error::Error")>

👎Deprecated since 1.33.0:

replaced by Error::source, which can support downcasting

[Source](../../src/alloc/boxed.rs.html#2565)[§](#method.source)

#### fn [source](../error/trait.Error.html#method.source)(&self) -> [Option](../option/enum.Option.html "enum std::option::Option")<&(dyn [Error](../error/trait.Error.html "trait std::error::Error") + 'static)>

Returns the lower-level source of this error, if any. [Read more](../error/trait.Error.html#method.source)

[Source](../../src/alloc/boxed.rs.html#2569)[§](#method.provide)

#### fn [provide](../error/trait.Error.html#method.provide)<'b>(&'b self, request: &mut [Request](../error/struct.Request.html "struct std::error::Request")<'b>)

🔬This is a nightly-only experimental API. (`error_generic_member_access` [#99301](https://github.com/rust-lang/rust/issues/99301))

Provides type-based access to context intended for error reports. [Read more](../error/trait.Error.html#method.provide)

1.0.0 · [Source](../../src/core/error.rs.html#137)[§](#method.description)

#### fn [description](../error/trait.Error.html#method.description)(&self) -> &[str](../primitive.str.html)

👎Deprecated since 1.42.0:

use the Display impl or to\_string()

[Read more](../error/trait.Error.html#method.description)

1.0.0 · [Source](../../src/alloc/boxed/iter.rs.html#71)[§](#impl-ExactSizeIterator-for-Box%3CI,+A%3E)

### impl<I, A> [ExactSizeIterator](../iter/trait.ExactSizeIterator.html "trait std::iter::ExactSizeIterator") for [Box](struct.Box.html "struct std::boxed::Box")<I, A> where I: [ExactSizeIterator](../iter/trait.ExactSizeIterator.html "trait std::iter::ExactSizeIterator") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed/iter.rs.html#72)[§](#method.len)

#### fn [len](../iter/trait.ExactSizeIterator.html#method.len)(&self) -> [usize](../primitive.usize.html)

Returns the exact remaining length of the iterator. [Read more](../iter/trait.ExactSizeIterator.html#method.len)

[Source](../../src/alloc/boxed/iter.rs.html#75)[§](#method.is_empty)

#### fn [is\_empty](../iter/trait.ExactSizeIterator.html#method.is_empty)(&self) -> [bool](../primitive.bool.html)

🔬This is a nightly-only experimental API. (`exact_size_is_empty` [#35428](https://github.com/rust-lang/rust/issues/35428))

Returns `true` if the iterator is empty. [Read more](../iter/trait.ExactSizeIterator.html#method.is_empty)

1.45.0 · [Source](../../src/alloc/string.rs.html#2623)[§](#impl-Extend%3CBox%3Cstr,+A%3E%3E-for-String)

### impl<A> [Extend](../iter/trait.Extend.html "trait std::iter::Extend")<[Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html), A>> for [String](../string/struct.String.html "struct std::string::String") where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/string.rs.html#2624)[§](#method.extend)

#### fn [extend](../iter/trait.Extend.html#tymethod.extend)<I>(&mut self, iter: I) where I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")<Item = [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html), A>>,

Extends a collection with the contents of an iterator. [Read more](../iter/trait.Extend.html#tymethod.extend)

[Source](../../src/core/iter/traits/collect.rs.html#420)[§](#method.extend_one)

#### fn [extend\_one](../iter/trait.Extend.html#method.extend_one)(&mut self, item: T)

🔬This is a nightly-only experimental API. (`extend_one` [#72631](https://github.com/rust-lang/rust/issues/72631))

Extends a collection with exactly one element.

[Source](../../src/core/iter/traits/collect.rs.html#428)[§](#method.extend_reserve)

#### fn [extend\_reserve](../iter/trait.Extend.html#method.extend_reserve)(&mut self, additional: [usize](../primitive.usize.html))

🔬This is a nightly-only experimental API. (`extend_one` [#72631](https://github.com/rust-lang/rust/issues/72631))

Reserves capacity in a collection for the given number of additional elements. [Read more](../iter/trait.Extend.html#method.extend_reserve)

1.35.0 · [Source](../../src/alloc/boxed.rs.html#2407)[§](#impl-Fn%3CArgs%3E-for-Box%3CF,+A%3E)

### impl<Args, F, A> [Fn](../ops/trait.Fn.html "trait std::ops::Fn")<Args> for [Box](struct.Box.html "struct std::boxed::Box")<F, A> where Args: [Tuple](../marker/trait.Tuple.html "trait std::marker::Tuple"), F: [Fn](../ops/trait.Fn.html "trait std::ops::Fn")<Args> + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2408)[§](#method.call)

#### extern "rust-call" fn [call](../ops/trait.Fn.html#tymethod.call)( &self, args: Args, ) -> <[Box](struct.Box.html "struct std::boxed::Box")<F, A> as [FnOnce](../ops/trait.FnOnce.html "trait std::ops::FnOnce")<Args>>::[Output](../ops/trait.FnOnce.html#associatedtype.Output "type std::ops::FnOnce::Output")

🔬This is a nightly-only experimental API. (`fn_traits` [#29625](https://github.com/rust-lang/rust/issues/29625))

Performs the call operation.

1.35.0 · [Source](../../src/alloc/boxed.rs.html#2400)[§](#impl-FnMut%3CArgs%3E-for-Box%3CF,+A%3E)

### impl<Args, F, A> [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")<Args> for [Box](struct.Box.html "struct std::boxed::Box")<F, A> where Args: [Tuple](../marker/trait.Tuple.html "trait std::marker::Tuple"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")<Args> + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2401)[§](#method.call_mut)

#### extern "rust-call" fn [call\_mut](../ops/trait.FnMut.html#tymethod.call_mut)( &mut self, args: Args, ) -> <[Box](struct.Box.html "struct std::boxed::Box")<F, A> as [FnOnce](../ops/trait.FnOnce.html "trait std::ops::FnOnce")<Args>>::[Output](../ops/trait.FnOnce.html#associatedtype.Output "type std::ops::FnOnce::Output")

🔬This is a nightly-only experimental API. (`fn_traits` [#29625](https://github.com/rust-lang/rust/issues/29625))

Performs the call operation.

1.35.0 · [Source](../../src/alloc/boxed.rs.html#2391)[§](#impl-FnOnce%3CArgs%3E-for-Box%3CF,+A%3E)

### impl<Args, F, A> [FnOnce](../ops/trait.FnOnce.html "trait std::ops::FnOnce")<Args> for [Box](struct.Box.html "struct std::boxed::Box")<F, A> where Args: [Tuple](../marker/trait.Tuple.html "trait std::marker::Tuple"), F: [FnOnce](../ops/trait.FnOnce.html "trait std::ops::FnOnce")<Args> + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2392)[§](#associatedtype.Output-1)

#### type [Output](../ops/trait.FnOnce.html#associatedtype.Output) = <F as [FnOnce](../ops/trait.FnOnce.html "trait std::ops::FnOnce")<Args>>::[Output](../ops/trait.FnOnce.html#associatedtype.Output "type std::ops::FnOnce::Output")

The returned type after the call operator is used.

[Source](../../src/alloc/boxed.rs.html#2394)[§](#method.call_once)

#### extern "rust-call" fn [call\_once](../ops/trait.FnOnce.html#tymethod.call_once)( self, args: Args, ) -> <[Box](struct.Box.html "struct std::boxed::Box")<F, A> as [FnOnce](../ops/trait.FnOnce.html "trait std::ops::FnOnce")<Args>>::[Output](../ops/trait.FnOnce.html#associatedtype.Output "type std::ops::FnOnce::Output")

🔬This is a nightly-only experimental API. (`fn_traits` [#29625](https://github.com/rust-lang/rust/issues/29625))

Performs the call operation.

1.17.0 · [Source](../../src/alloc/ffi/c_str.rs.html#779)[§](#impl-From%3C%26CStr%3E-for-Box%3CCStr%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<&[CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")> for [Box](struct.Box.html "struct std::boxed::Box")<[CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")>

[Source](../../src/alloc/ffi/c_str.rs.html#782)[§](#method.from)

#### fn [from](../convert/trait.From.html#tymethod.from)(s: &[CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")) -> [Box](struct.Box.html "struct std::boxed::Box")<[CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")>

Converts a `&CStr` into a `Box<CStr>`,
by copying the contents into a newly allocated [`Box`](struct.Box.html "struct std::boxed::Box").

1.17.0 · [Source](../../src/std/ffi/os_str.rs.html#1349-1355)[§](#impl-From%3C%26OsStr%3E-for-Box%3COsStr%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<&[OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")> for [Box](struct.Box.html "struct std::boxed::Box")<[OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")>

[Source](../../src/std/ffi/os_str.rs.html#1352-1354)[§](#method.from-1)

#### fn [from](../convert/trait.From.html#tymethod.from)(s: &[OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")) -> [Box](struct.Box.html "struct std::boxed::Box")<[OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")>

Copies the string into a newly allocated `Box<OsStr>`.

1.17.0 · [Source](../../src/std/path.rs.html#1919-1926)[§](#impl-From%3C%26Path%3E-for-Box%3CPath%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<&[Path](../path/struct.Path.html "struct std::path::Path")> for [Box](struct.Box.html "struct std::boxed::Box")<[Path](../path/struct.Path.html "struct std::path::Path")>

[Source](../../src/std/path.rs.html#1923-1925)[§](#method.from-2)

#### fn [from](../convert/trait.From.html#tymethod.from)(path: &[Path](../path/struct.Path.html "struct std::path::Path")) -> [Box](struct.Box.html "struct std::boxed::Box")<[Path](../path/struct.Path.html "struct std::path::Path")>

Creates a boxed [`Path`](../path/struct.Path.html "struct std::path::Path") from a reference.

This will allocate and clone `path` to it.

1.17.0 · [Source](../../src/alloc/boxed/convert.rs.html#61)[§](#impl-From%3C%26%5BT%5D%3E-for-Box%3C%5BT%5D%3E)

### impl<T> [From](../convert/trait.From.html "trait std::convert::From")<&[[T]](../primitive.slice.html)> for [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html)> where T: [Clone](../clone/trait.Clone.html "trait std::clone::Clone"),

[Source](../../src/alloc/boxed/convert.rs.html#76)[§](#method.from-3)

#### fn [from](../convert/trait.From.html#tymethod.from)(slice: &[[T]](../primitive.slice.html)) -> [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html)>

Converts a `&[T]` into a `Box<[T]>`

This conversion allocates on the heap
and performs a copy of `slice` and its contents.

##### [§](#examples-54)Examples

```
// create a &[u8] which will be used to create a Box<[u8]>
let slice: &[u8] = &[104, 101, 108, 108, 111];
let boxed_slice: Box<[u8]> = Box::from(slice);

println!("{boxed_slice:?}");
```

1.84.0 · [Source](../../src/alloc/ffi/c_str.rs.html#788)[§](#impl-From%3C%26mut+CStr%3E-for-Box%3CCStr%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<&mut [CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")> for [Box](struct.Box.html "struct std::boxed::Box")<[CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")>

[Source](../../src/alloc/ffi/c_str.rs.html#791)[§](#method.from-4)

#### fn [from](../convert/trait.From.html#tymethod.from)(s: &mut [CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")) -> [Box](struct.Box.html "struct std::boxed::Box")<[CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")>

Converts a `&mut CStr` into a `Box<CStr>`,
by copying the contents into a newly allocated [`Box`](struct.Box.html "struct std::boxed::Box").

1.84.0 · [Source](../../src/std/ffi/os_str.rs.html#1358-1364)[§](#impl-From%3C%26mut+OsStr%3E-for-Box%3COsStr%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<&mut [OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")> for [Box](struct.Box.html "struct std::boxed::Box")<[OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")>

[Source](../../src/std/ffi/os_str.rs.html#1361-1363)[§](#method.from-5)

#### fn [from](../convert/trait.From.html#tymethod.from)(s: &mut [OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")) -> [Box](struct.Box.html "struct std::boxed::Box")<[OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")>

Copies the string into a newly allocated `Box<OsStr>`.

1.84.0 · [Source](../../src/std/path.rs.html#1929-1936)[§](#impl-From%3C%26mut+Path%3E-for-Box%3CPath%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<&mut [Path](../path/struct.Path.html "struct std::path::Path")> for [Box](struct.Box.html "struct std::boxed::Box")<[Path](../path/struct.Path.html "struct std::path::Path")>

[Source](../../src/std/path.rs.html#1933-1935)[§](#method.from-6)

#### fn [from](../convert/trait.From.html#tymethod.from)(path: &mut [Path](../path/struct.Path.html "struct std::path::Path")) -> [Box](struct.Box.html "struct std::boxed::Box")<[Path](../path/struct.Path.html "struct std::path::Path")>

Creates a boxed [`Path`](../path/struct.Path.html "struct std::path::Path") from a reference.

This will allocate and clone `path` to it.

1.84.0 · [Source](../../src/alloc/boxed/convert.rs.html#83)[§](#impl-From%3C%26mut+%5BT%5D%3E-for-Box%3C%5BT%5D%3E)

### impl<T> [From](../convert/trait.From.html "trait std::convert::From")<&mut [[T]](../primitive.slice.html)> for [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html)> where T: [Clone](../clone/trait.Clone.html "trait std::clone::Clone"),

[Source](../../src/alloc/boxed/convert.rs.html#99)[§](#method.from-7)

#### fn [from](../convert/trait.From.html#tymethod.from)(slice: &mut [[T]](../primitive.slice.html)) -> [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html)>

Converts a `&mut [T]` into a `Box<[T]>`

This conversion allocates on the heap
and performs a copy of `slice` and its contents.

##### [§](#examples-55)Examples

```
// create a &mut [u8] which will be used to create a Box<[u8]>
let mut array = [104, 101, 108, 108, 111];
let slice: &mut [u8] = &mut array;
let boxed_slice: Box<[u8]> = Box::from(slice);

println!("{boxed_slice:?}");
```

1.84.0 · [Source](../../src/alloc/boxed/convert.rs.html#144)[§](#impl-From%3C%26mut+str%3E-for-Box%3Cstr%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<&mut [str](../primitive.str.html)> for [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)>

[Source](../../src/alloc/boxed/convert.rs.html#159)[§](#method.from-8)

#### fn [from](../convert/trait.From.html#tymethod.from)(s: &mut [str](../primitive.str.html)) -> [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)>

Converts a `&mut str` into a `Box<str>`

This conversion allocates on the heap
and performs a copy of `s`.

##### [§](#examples-56)Examples

```
let mut original = String::from("hello");
let original: &mut str = &mut original;
let boxed: Box<str> = Box::from(original);
println!("{boxed}");
```

1.17.0 · [Source](../../src/alloc/boxed/convert.rs.html#124)[§](#impl-From%3C%26str%3E-for-Box%3Cstr%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<&[str](../primitive.str.html)> for [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)>

[Source](../../src/alloc/boxed/convert.rs.html#137)[§](#method.from-9)

#### fn [from](../convert/trait.From.html#tymethod.from)(s: &[str](../primitive.str.html)) -> [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)>

Converts a `&str` into a `Box<str>`

This conversion allocates on the heap
and performs a copy of `s`.

##### [§](#examples-57)Examples

```
let boxed: Box<str> = Box::from("hello");
println!("{boxed}");
```

1.0.0 · [Source](../../src/alloc/boxed/convert.rs.html#631)[§](#impl-From%3C%26str%3E-for-Box%3Cdyn+Error+%2B+Send+%2B+Sync%3E)

### impl<'a> [From](../convert/trait.From.html "trait std::convert::From")<&[str](../primitive.str.html)> for [Box](struct.Box.html "struct std::boxed::Box")<dyn [Error](../error/trait.Error.html "trait std::error::Error") + [Sync](../marker/trait.Sync.html "trait std::marker::Sync") + [Send](../marker/trait.Send.html "trait std::marker::Send") + 'a>

[Source](../../src/alloc/boxed/convert.rs.html#647)[§](#method.from-10)

#### fn [from](../convert/trait.From.html#tymethod.from)(err: &[str](../primitive.str.html)) -> [Box](struct.Box.html "struct std::boxed::Box")<dyn [Error](../error/trait.Error.html "trait std::error::Error") + [Sync](../marker/trait.Sync.html "trait std::marker::Sync") + [Send](../marker/trait.Send.html "trait std::marker::Send") + 'a>

Converts a [`str`](../primitive.str.html "primitive str") into a box of dyn [`Error`](../error/trait.Error.html "trait std::error::Error") + [`Send`](../marker/trait.Send.html "trait std::marker::Send") + [`Sync`](../marker/trait.Sync.html "trait std::marker::Sync").

##### [§](#examples-58)Examples

```
use std::error::Error;

let a_str_error = "a str error";
let a_boxed_error = Box::<dyn Error + Send + Sync>::from(a_str_error);
assert!(
    size_of::<Box<dyn Error + Send + Sync>>() == size_of_val(&a_boxed_error))
```

1.6.0 · [Source](../../src/alloc/boxed/convert.rs.html#654)[§](#impl-From%3C%26str%3E-for-Box%3Cdyn+Error%3E)

### impl<'a> [From](../convert/trait.From.html "trait std::convert::From")<&[str](../primitive.str.html)> for [Box](struct.Box.html "struct std::boxed::Box")<dyn [Error](../error/trait.Error.html "trait std::error::Error") + 'a>

[Source](../../src/alloc/boxed/convert.rs.html#668)[§](#method.from-11)

#### fn [from](../convert/trait.From.html#tymethod.from)(err: &[str](../primitive.str.html)) -> [Box](struct.Box.html "struct std::boxed::Box")<dyn [Error](../error/trait.Error.html "trait std::error::Error") + 'a>

Converts a [`str`](../primitive.str.html "primitive str") into a box of dyn [`Error`](../error/trait.Error.html "trait std::error::Error").

##### [§](#examples-59)Examples

```
use std::error::Error;

let a_str_error = "a str error";
let a_boxed_error = Box::<dyn Error>::from(a_str_error);
assert!(size_of::<Box<dyn Error>>() == size_of_val(&a_boxed_error))
```

[Source](../../src/alloc/bstr.rs.html#626)[§](#impl-From%3CBox%3CByteStr%3E%3E-for-Box%3C%5Bu8%5D%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<[Box](struct.Box.html "struct std::boxed::Box")<[ByteStr](../bstr/struct.ByteStr.html "struct std::bstr::ByteStr")>> for [Box](struct.Box.html "struct std::boxed::Box")<[[u8](../primitive.u8.html)]>

[Source](../../src/alloc/bstr.rs.html#628)[§](#method.from-12)

#### fn [from](../convert/trait.From.html#tymethod.from)(s: [Box](struct.Box.html "struct std::boxed::Box")<[ByteStr](../bstr/struct.ByteStr.html "struct std::bstr::ByteStr")>) -> [Box](struct.Box.html "struct std::boxed::Box")<[[u8](../primitive.u8.html)]>

Converts to this type from the input type.

1.18.0 · [Source](../../src/alloc/ffi/c_str.rs.html#810)[§](#impl-From%3CBox%3CCStr%3E%3E-for-CString)

### impl [From](../convert/trait.From.html "trait std::convert::From")<[Box](struct.Box.html "struct std::boxed::Box")<[CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")>> for [CString](../ffi/struct.CString.html "struct std::ffi::CString")

[Source](../../src/alloc/ffi/c_str.rs.html#813)[§](#method.from-13)

#### fn [from](../convert/trait.From.html#tymethod.from)(s: [Box](struct.Box.html "struct std::boxed::Box")<[CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")>) -> [CString](../ffi/struct.CString.html "struct std::ffi::CString")

Converts a `Box<CStr>` into a [`CString`](../ffi/struct.CString.html "struct std::ffi::CString") without copying or allocating.

1.18.0 · [Source](../../src/std/ffi/os_str.rs.html#1380-1387)[§](#impl-From%3CBox%3COsStr%3E%3E-for-OsString)

### impl [From](../convert/trait.From.html "trait std::convert::From")<[Box](struct.Box.html "struct std::boxed::Box")<[OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")>> for [OsString](../ffi/struct.OsString.html "struct std::ffi::OsString")

[Source](../../src/std/ffi/os_str.rs.html#1384-1386)[§](#method.from-14)

#### fn [from](../convert/trait.From.html#tymethod.from)(boxed: [Box](struct.Box.html "struct std::boxed::Box")<[OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")>) -> [OsString](../ffi/struct.OsString.html "struct std::ffi::OsString")

Converts a `Box<OsStr>` into an [`OsString`](../ffi/struct.OsString.html "struct std::ffi::OsString") without copying or
allocating.

1.18.0 · [Source](../../src/std/path.rs.html#1953-1961)[§](#impl-From%3CBox%3CPath%3E%3E-for-PathBuf)

### impl [From](../convert/trait.From.html "trait std::convert::From")<[Box](struct.Box.html "struct std::boxed::Box")<[Path](../path/struct.Path.html "struct std::path::Path")>> for [PathBuf](../path/struct.PathBuf.html "struct std::path::PathBuf")

[Source](../../src/std/path.rs.html#1958-1960)[§](#method.from-15)

#### fn [from](../convert/trait.From.html#tymethod.from)(boxed: [Box](struct.Box.html "struct std::boxed::Box")<[Path](../path/struct.Path.html "struct std::path::Path")>) -> [PathBuf](../path/struct.PathBuf.html "struct std::path::PathBuf")

Converts a `Box<Path>` into a [`PathBuf`](../path/struct.PathBuf.html "struct std::path::PathBuf").

This conversion does not allocate or copy memory.

1.33.0 · [Source](../../src/alloc/boxed/convert.rs.html#39-41)[§](#impl-From%3CBox%3CT,+A%3E%3E-for-Pin%3CBox%3CT,+A%3E%3E)

### impl<T, A> [From](../convert/trait.From.html "trait std::convert::From")<[Box](struct.Box.html "struct std::boxed::Box")<T, A>> for [Pin](../pin/struct.Pin.html "struct std::pin::Pin")<[Box](struct.Box.html "struct std::boxed::Box")<T, A>> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator") + [StaticAllocator](../alloc/trait.StaticAllocator.html "trait std::alloc::StaticAllocator"), T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/alloc/boxed/convert.rs.html#54)[§](#method.from-16)

#### fn [from](../convert/trait.From.html#tymethod.from)(boxed: [Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [Pin](../pin/struct.Pin.html "struct std::pin::Pin")<[Box](struct.Box.html "struct std::boxed::Box")<T, A>>

Converts a `Box<T>` into a `Pin<Box<T>>`. If `T` does not implement [`Unpin`](../marker/trait.Unpin.html "trait std::marker::Unpin"), then
`*boxed` will be pinned in memory and unable to be moved.

This conversion does not allocate on the heap and happens in place.

This is also available via [`Box::into_pin`](struct.Box.html#method.into_pin "associated function std::boxed::Box::into_pin").

Constructing and pinning a `Box` with `<Pin<Box<T>>>::from(Box::new(x))`
can also be written more concisely using `Box::pin(x)`.
This `From` implementation is useful if you already have a `Box<T>`, or you are
constructing a (pinned) `Box` in a different way than with [`Box::new`](struct.Box.html#method.new "associated function std::boxed::Box::new").

1.21.0 · [Source](../../src/alloc/rc.rs.html#3087)[§](#impl-From%3CBox%3CT,+A%3E%3E-for-Rc%3CT,+A%3E)

### impl<T, A> [From](../convert/trait.From.html "trait std::convert::From")<[Box](struct.Box.html "struct std::boxed::Box")<T, A>> for [Rc](../rc/struct.Rc.html "struct std::rc::Rc")<T, A> where A: AllocatorNightly, T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/alloc/rc.rs.html#3099)[§](#method.from-17)

#### fn [from](../convert/trait.From.html#tymethod.from)(v: [Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [Rc](../rc/struct.Rc.html "struct std::rc::Rc")<T, A>

Move a boxed object to a new, reference counted, allocation.

##### [§](#example)Example

```
let original: Box<i32> = Box::new(1);
let shared: Rc<i32> = Rc::from(original);
assert_eq!(1, *shared);
```

1.21.0 · [Source](../../src/alloc/sync.rs.html#4180)[§](#impl-From%3CBox%3CT,+A%3E%3E-for-Arc%3CT,+A%3E)

### impl<T, A> [From](../convert/trait.From.html "trait std::convert::From")<[Box](struct.Box.html "struct std::boxed::Box")<T, A>> for [Arc](../sync/struct.Arc.html "struct std::sync::Arc")<T, A> where A: AllocatorNightly, T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/alloc/sync.rs.html#4192)[§](#method.from-18)

#### fn [from](../convert/trait.From.html#tymethod.from)(v: [Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [Arc](../sync/struct.Arc.html "struct std::sync::Arc")<T, A> [ⓘ](#)

Move a boxed object to a new, reference-counted allocation.

##### [§](#example-1)Example

```
let unique: Box<str> = Box::from("eggplant");
let shared: Arc<str> = Arc::from(unique);
assert_eq!("eggplant", &shared[..]);
```

1.18.0 · [Source](../../src/alloc/vec/mod.rs.html#4479)[§](#impl-From%3CBox%3C%5BT%5D,+A%3E%3E-for-Vec%3CT,+A%3E)

### impl<T, A> [From](../convert/trait.From.html "trait std::convert::From")<[Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A>> for [Vec](../vec/struct.Vec.html "struct std::vec::Vec")<T, A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/vec/mod.rs.html#4489)[§](#method.from-19)

#### fn [from](../convert/trait.From.html#tymethod.from)(s: [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A>) -> [Vec](../vec/struct.Vec.html "struct std::vec::Vec")<T, A>

Converts a boxed slice into a vector by transferring ownership of
the existing heap allocation.

##### [§](#examples-60)Examples

```
let b: Box<[i32]> = vec![1, 2, 3].into_boxed_slice();
assert_eq!(Vec::from(b), vec![1, 2, 3]);
```

[Source](../../src/alloc/bstr.rs.html#617)[§](#impl-From%3CBox%3C%5Bu8%5D%3E%3E-for-Box%3CByteStr%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<[Box](struct.Box.html "struct std::boxed::Box")<[[u8](../primitive.u8.html)]>> for [Box](struct.Box.html "struct std::boxed::Box")<[ByteStr](../bstr/struct.ByteStr.html "struct std::bstr::ByteStr")>

[Source](../../src/alloc/bstr.rs.html#619)[§](#method.from-20)

#### fn [from](../convert/trait.From.html#tymethod.from)(s: [Box](struct.Box.html "struct std::boxed::Box")<[[u8](../primitive.u8.html)]>) -> [Box](struct.Box.html "struct std::boxed::Box")<[ByteStr](../bstr/struct.ByteStr.html "struct std::bstr::ByteStr")>

Converts to this type from the input type.

1.19.0 · [Source](../../src/alloc/boxed/convert.rs.html#200)[§](#impl-From%3CBox%3Cstr,+A%3E%3E-for-Box%3C%5Bu8%5D,+A%3E)

### impl<A> [From](../convert/trait.From.html "trait std::convert::From")<[Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html), A>> for [Box](struct.Box.html "struct std::boxed::Box")<[[u8](../primitive.u8.html)], A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed/convert.rs.html#218)[§](#method.from-21)

#### fn [from](../convert/trait.From.html#tymethod.from)(s: [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html), A>) -> [Box](struct.Box.html "struct std::boxed::Box")<[[u8](../primitive.u8.html)], A>

Converts a `Box<str>` into a `Box<[u8]>`

This conversion does not allocate on the heap and happens in place.

##### [§](#examples-61)Examples

```
// create a Box<str> which will be used to create a Box<[u8]>
let boxed: Box<str> = Box::from("hello");
let boxed_str: Box<[u8]> = Box::from(boxed);

// create a &[u8] which will be used to create a Box<[u8]>
let slice: &[u8] = &[104, 101, 108, 108, 111];
let boxed_slice = Box::from(slice);

assert_eq!(boxed_slice, boxed_str);
```

1.18.0 · [Source](../../src/alloc/string.rs.html#3220)[§](#impl-From%3CBox%3Cstr%3E%3E-for-String)

### impl [From](../convert/trait.From.html "trait std::convert::From")<[Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)>> for [String](../string/struct.String.html "struct std::string::String")

[Source](../../src/alloc/string.rs.html#3233)[§](#method.from-22)

#### fn [from](../convert/trait.From.html#tymethod.from)(s: [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)>) -> [String](../string/struct.String.html "struct std::string::String")

Converts the given boxed `str` slice to a [`String`](../string/struct.String.html "struct std::string::String").
It is notable that the `str` slice is owned.

##### [§](#examples-62)Examples

```
let s1: String = String::from("hello world");
let s2: Box<str> = s1.into_boxed_str();
let s3: String = String::from(s2);

assert_eq!("hello world", s3)
```

1.20.0 · [Source](../../src/alloc/ffi/c_str.rs.html#875)[§](#impl-From%3CCString%3E-for-Box%3CCStr%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<[CString](../ffi/struct.CString.html "struct std::ffi::CString")> for [Box](struct.Box.html "struct std::boxed::Box")<[CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")>

[Source](../../src/alloc/ffi/c_str.rs.html#878)[§](#method.from-23)

#### fn [from](../convert/trait.From.html#tymethod.from)(s: [CString](../ffi/struct.CString.html "struct std::ffi::CString")) -> [Box](struct.Box.html "struct std::boxed::Box")<[CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")>

Converts a [`CString`](../ffi/struct.CString.html "struct std::ffi::CString") into a `Box<CStr>` without copying or allocating.

1.45.0 · [Source](../../src/alloc/ffi/c_str.rs.html#797)[§](#impl-From%3CCow%3C'_,+CStr%3E%3E-for-Box%3CCStr%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<[Cow](../borrow/enum.Cow.html "enum std::borrow::Cow")<'\_, [CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")>> for [Box](struct.Box.html "struct std::boxed::Box")<[CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")>

[Source](../../src/alloc/ffi/c_str.rs.html#801)[§](#method.from-24)

#### fn [from](../convert/trait.From.html#tymethod.from)(cow: [Cow](../borrow/enum.Cow.html "enum std::borrow::Cow")<'\_, [CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")>) -> [Box](struct.Box.html "struct std::boxed::Box")<[CStr](../ffi/struct.CStr.html "struct std::ffi::CStr")>

Converts a `Cow<'a, CStr>` into a `Box<CStr>`,
by copying the contents if they are borrowed.

1.45.0 · [Source](../../src/std/ffi/os_str.rs.html#1367-1377)[§](#impl-From%3CCow%3C'_,+OsStr%3E%3E-for-Box%3COsStr%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<[Cow](../borrow/enum.Cow.html "enum std::borrow::Cow")<'\_, [OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")>> for [Box](struct.Box.html "struct std::boxed::Box")<[OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")>

[Source](../../src/std/ffi/os_str.rs.html#1371-1376)[§](#method.from-25)

#### fn [from](../convert/trait.From.html#tymethod.from)(cow: [Cow](../borrow/enum.Cow.html "enum std::borrow::Cow")<'\_, [OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")>) -> [Box](struct.Box.html "struct std::boxed::Box")<[OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")>

Converts a `Cow<'a, OsStr>` into a `Box<OsStr>`,
by copying the contents if they are borrowed.

1.45.0 · [Source](../../src/std/path.rs.html#1939-1950)[§](#impl-From%3CCow%3C'_,+Path%3E%3E-for-Box%3CPath%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<[Cow](../borrow/enum.Cow.html "enum std::borrow::Cow")<'\_, [Path](../path/struct.Path.html "struct std::path::Path")>> for [Box](struct.Box.html "struct std::boxed::Box")<[Path](../path/struct.Path.html "struct std::path::Path")>

[Source](../../src/std/path.rs.html#1944-1949)[§](#method.from-26)

#### fn [from](../convert/trait.From.html#tymethod.from)(cow: [Cow](../borrow/enum.Cow.html "enum std::borrow::Cow")<'\_, [Path](../path/struct.Path.html "struct std::path::Path")>) -> [Box](struct.Box.html "struct std::boxed::Box")<[Path](../path/struct.Path.html "struct std::path::Path")>

Creates a boxed [`Path`](../path/struct.Path.html "struct std::path::Path") from a clone-on-write pointer.

Converting from a `Cow::Owned` does not clone or allocate.

1.45.0 · [Source](../../src/alloc/boxed/convert.rs.html#106)[§](#impl-From%3CCow%3C'_,+%5BT%5D%3E%3E-for-Box%3C%5BT%5D%3E)

### impl<T> [From](../convert/trait.From.html "trait std::convert::From")<[Cow](../borrow/enum.Cow.html "enum std::borrow::Cow")<'\_, [[T]](../primitive.slice.html)>> for [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html)> where T: [Clone](../clone/trait.Clone.html "trait std::clone::Clone"),

[Source](../../src/alloc/boxed/convert.rs.html#114)[§](#method.from-27)

#### fn [from](../convert/trait.From.html#tymethod.from)(cow: [Cow](../borrow/enum.Cow.html "enum std::borrow::Cow")<'\_, [[T]](../primitive.slice.html)>) -> [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html)>

Converts a `Cow<'_, [T]>` into a `Box<[T]>`

When `cow` is the `Cow::Borrowed` variant, this
conversion allocates on the heap and copies the
underlying slice. Otherwise, it will try to reuse the owned
`Vec`’s allocation.

1.45.0 · [Source](../../src/alloc/boxed/convert.rs.html#166)[§](#impl-From%3CCow%3C'_,+str%3E%3E-for-Box%3Cstr%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<[Cow](../borrow/enum.Cow.html "enum std::borrow::Cow")<'\_, [str](../primitive.str.html)>> for [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)>

[Source](../../src/alloc/boxed/convert.rs.html#191)[§](#method.from-28)

#### fn [from](../convert/trait.From.html#tymethod.from)(cow: [Cow](../borrow/enum.Cow.html "enum std::borrow::Cow")<'\_, [str](../primitive.str.html)>) -> [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)>

Converts a `Cow<'_, str>` into a `Box<str>`

When `cow` is the `Cow::Borrowed` variant, this
conversion allocates on the heap and copies the
underlying `str`. Otherwise, it will try to reuse the owned
`String`’s allocation.

##### [§](#examples-63)Examples

```
use std::borrow::Cow;

let unboxed = Cow::Borrowed("hello");
let boxed: Box<str> = Box::from(unboxed);
println!("{boxed}");
```

```
let unboxed = Cow::Owned("hello".to_string());
let boxed: Box<str> = Box::from(unboxed);
println!("{boxed}");
```

1.22.0 · [Source](../../src/alloc/boxed/convert.rs.html#675)[§](#impl-From%3CCow%3C'b,+str%3E%3E-for-Box%3Cdyn+Error+%2B+Send+%2B+Sync%3E)

### impl<'a, 'b> [From](../convert/trait.From.html "trait std::convert::From")<[Cow](../borrow/enum.Cow.html "enum std::borrow::Cow")<'b, [str](../primitive.str.html)>> for [Box](struct.Box.html "struct std::boxed::Box")<dyn [Error](../error/trait.Error.html "trait std::error::Error") + [Sync](../marker/trait.Sync.html "trait std::marker::Sync") + [Send](../marker/trait.Send.html "trait std::marker::Send") + 'a>

[Source](../../src/alloc/boxed/convert.rs.html#689)[§](#method.from-29)

#### fn [from](../convert/trait.From.html#tymethod.from)(err: [Cow](../borrow/enum.Cow.html "enum std::borrow::Cow")<'b, [str](../primitive.str.html)>) -> [Box](struct.Box.html "struct std::boxed::Box")<dyn [Error](../error/trait.Error.html "trait std::error::Error") + [Sync](../marker/trait.Sync.html "trait std::marker::Sync") + [Send](../marker/trait.Send.html "trait std::marker::Send") + 'a>

Converts a [`Cow`](../borrow/enum.Cow.html "enum std::borrow::Cow") into a box of dyn [`Error`](../error/trait.Error.html "trait std::error::Error") + [`Send`](../marker/trait.Send.html "trait std::marker::Send") + [`Sync`](../marker/trait.Sync.html "trait std::marker::Sync").

##### [§](#examples-64)Examples

```
use std::error::Error;
use std::borrow::Cow;

let a_cow_str_error = Cow::from("a str error");
let a_boxed_error = Box::<dyn Error + Send + Sync>::from(a_cow_str_error);
assert!(
    size_of::<Box<dyn Error + Send + Sync>>() == size_of_val(&a_boxed_error))
```

1.22.0 · [Source](../../src/alloc/boxed/convert.rs.html#696)[§](#impl-From%3CCow%3C'b,+str%3E%3E-for-Box%3Cdyn+Error%3E)

### impl<'a, 'b> [From](../convert/trait.From.html "trait std::convert::From")<[Cow](../borrow/enum.Cow.html "enum std::borrow::Cow")<'b, [str](../primitive.str.html)>> for [Box](struct.Box.html "struct std::boxed::Box")<dyn [Error](../error/trait.Error.html "trait std::error::Error") + 'a>

[Source](../../src/alloc/boxed/convert.rs.html#709)[§](#method.from-30)

#### fn [from](../convert/trait.From.html#tymethod.from)(err: [Cow](../borrow/enum.Cow.html "enum std::borrow::Cow")<'b, [str](../primitive.str.html)>) -> [Box](struct.Box.html "struct std::boxed::Box")<dyn [Error](../error/trait.Error.html "trait std::error::Error") + 'a>

Converts a [`Cow`](../borrow/enum.Cow.html "enum std::borrow::Cow") into a box of dyn [`Error`](../error/trait.Error.html "trait std::error::Error").

##### [§](#examples-65)Examples

```
use std::error::Error;
use std::borrow::Cow;

let a_cow_str_error = Cow::from("a str error");
let a_boxed_error = Box::<dyn Error>::from(a_cow_str_error);
assert!(size_of::<Box<dyn Error>>() == size_of_val(&a_boxed_error))
```

1.0.0 · [Source](../../src/alloc/boxed/convert.rs.html#502)[§](#impl-From%3CE%3E-for-Box%3Cdyn+Error%3E)

### impl<'a, E> [From](../convert/trait.From.html "trait std::convert::From")<E> for [Box](struct.Box.html "struct std::boxed::Box")<dyn [Error](../error/trait.Error.html "trait std::error::Error") + 'a> where E: [Error](../error/trait.Error.html "trait std::error::Error") + 'a,

[Source](../../src/alloc/boxed/convert.rs.html#527)[§](#method.from-31)

#### fn [from](../convert/trait.From.html#tymethod.from)(err: E) -> [Box](struct.Box.html "struct std::boxed::Box")<dyn [Error](../error/trait.Error.html "trait std::error::Error") + 'a>

Converts a type of [`Error`](../error/trait.Error.html "trait std::error::Error") into a box of dyn [`Error`](../error/trait.Error.html "trait std::error::Error").

##### [§](#examples-66)Examples

```
use std::error::Error;
use std::fmt;

#[derive(Debug)]
struct AnError;

impl fmt::Display for AnError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "An error")
    }
}

impl Error for AnError {}

let an_error = AnError;
assert!(0 == size_of_val(&an_error));
let a_boxed_error = Box::<dyn Error>::from(an_error);
assert!(size_of::<Box<dyn Error>>() == size_of_val(&a_boxed_error))
```

1.0.0 · [Source](../../src/alloc/boxed/convert.rs.html#534)[§](#impl-From%3CE%3E-for-Box%3Cdyn+Error+%2B+Send+%2B+Sync%3E)

### impl<'a, E> [From](../convert/trait.From.html "trait std::convert::From")<E> for [Box](struct.Box.html "struct std::boxed::Box")<dyn [Error](../error/trait.Error.html "trait std::error::Error") + [Sync](../marker/trait.Sync.html "trait std::marker::Sync") + [Send](../marker/trait.Send.html "trait std::marker::Send") + 'a> where E: [Error](../error/trait.Error.html "trait std::error::Error") + [Send](../marker/trait.Send.html "trait std::marker::Send") + [Sync](../marker/trait.Sync.html "trait std::marker::Sync") + 'a,

[Source](../../src/alloc/boxed/convert.rs.html#565)[§](#method.from-32)

#### fn [from](../convert/trait.From.html#tymethod.from)(err: E) -> [Box](struct.Box.html "struct std::boxed::Box")<dyn [Error](../error/trait.Error.html "trait std::error::Error") + [Sync](../marker/trait.Sync.html "trait std::marker::Sync") + [Send](../marker/trait.Send.html "trait std::marker::Send") + 'a>

Converts a type of [`Error`](../error/trait.Error.html "trait std::error::Error") + [`Send`](../marker/trait.Send.html "trait std::marker::Send") + [`Sync`](../marker/trait.Sync.html "trait std::marker::Sync") into a box of
dyn [`Error`](../error/trait.Error.html "trait std::error::Error") + [`Send`](../marker/trait.Send.html "trait std::marker::Send") + [`Sync`](../marker/trait.Sync.html "trait std::marker::Sync").

##### [§](#examples-67)Examples

```
use std::error::Error;
use std::fmt;

#[derive(Debug)]
struct AnError;

impl fmt::Display for AnError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "An error")
    }
}

impl Error for AnError {}

unsafe impl Send for AnError {}

unsafe impl Sync for AnError {}

let an_error = AnError;
assert!(0 == size_of_val(&an_error));
let a_boxed_error = Box::<dyn Error + Send + Sync>::from(an_error);
assert!(
    size_of::<Box<dyn Error + Send + Sync>>() == size_of_val(&a_boxed_error))
```

1.20.0 · [Source](../../src/std/ffi/os_str.rs.html#1390-1396)[§](#impl-From%3COsString%3E-for-Box%3COsStr%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<[OsString](../ffi/struct.OsString.html "struct std::ffi::OsString")> for [Box](struct.Box.html "struct std::boxed::Box")<[OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")>

[Source](../../src/std/ffi/os_str.rs.html#1393-1395)[§](#method.from-33)

#### fn [from](../convert/trait.From.html#tymethod.from)(s: [OsString](../ffi/struct.OsString.html "struct std::ffi::OsString")) -> [Box](struct.Box.html "struct std::boxed::Box")<[OsStr](../ffi/struct.OsStr.html "struct std::ffi::OsStr")>

Converts an [`OsString`](../ffi/struct.OsString.html "struct std::ffi::OsString") into a `Box<OsStr>` without copying or allocating.

1.20.0 · [Source](../../src/std/path.rs.html#1964-1973)[§](#impl-From%3CPathBuf%3E-for-Box%3CPath%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<[PathBuf](../path/struct.PathBuf.html "struct std::path::PathBuf")> for [Box](struct.Box.html "struct std::boxed::Box")<[Path](../path/struct.Path.html "struct std::path::Path")>

[Source](../../src/std/path.rs.html#1970-1972)[§](#method.from-34)

#### fn [from](../convert/trait.From.html#tymethod.from)(p: [PathBuf](../path/struct.PathBuf.html "struct std::path::PathBuf")) -> [Box](struct.Box.html "struct std::boxed::Box")<[Path](../path/struct.Path.html "struct std::path::Path")>

Converts a [`PathBuf`](../path/struct.PathBuf.html "struct std::path::PathBuf") into a `Box<Path>`.

This conversion currently should not allocate memory,
but this behavior is not guaranteed on all platforms or in all future versions.

1.0.0 · [Source](../../src/alloc/boxed/convert.rs.html#572)[§](#impl-From%3CString%3E-for-Box%3Cdyn+Error+%2B+Send+%2B+Sync%3E)

### impl<'a> [From](../convert/trait.From.html "trait std::convert::From")<[String](../string/struct.String.html "struct std::string::String")> for [Box](struct.Box.html "struct std::boxed::Box")<dyn [Error](../error/trait.Error.html "trait std::error::Error") + [Sync](../marker/trait.Sync.html "trait std::marker::Sync") + [Send](../marker/trait.Send.html "trait std::marker::Send") + 'a>

[Source](../../src/alloc/boxed/convert.rs.html#586)[§](#method.from-35)

#### fn [from](../convert/trait.From.html#tymethod.from)(err: [String](../string/struct.String.html "struct std::string::String")) -> [Box](struct.Box.html "struct std::boxed::Box")<dyn [Error](../error/trait.Error.html "trait std::error::Error") + [Sync](../marker/trait.Sync.html "trait std::marker::Sync") + [Send](../marker/trait.Send.html "trait std::marker::Send") + 'a>

Converts a [`String`](../string/struct.String.html "struct std::string::String") into a box of dyn [`Error`](../error/trait.Error.html "trait std::error::Error") + [`Send`](../marker/trait.Send.html "trait std::marker::Send") + [`Sync`](../marker/trait.Sync.html "trait std::marker::Sync").

##### [§](#examples-68)Examples

```
use std::error::Error;

let a_string_error = "a string error".to_string();
let a_boxed_error = Box::<dyn Error + Send + Sync>::from(a_string_error);
assert!(
    size_of::<Box<dyn Error + Send + Sync>>() == size_of_val(&a_boxed_error))
```

1.6.0 · [Source](../../src/alloc/boxed/convert.rs.html#610)[§](#impl-From%3CString%3E-for-Box%3Cdyn+Error%3E)

### impl<'a> [From](../convert/trait.From.html "trait std::convert::From")<[String](../string/struct.String.html "struct std::string::String")> for [Box](struct.Box.html "struct std::boxed::Box")<dyn [Error](../error/trait.Error.html "trait std::error::Error") + 'a>

[Source](../../src/alloc/boxed/convert.rs.html#622)[§](#method.from-36)

#### fn [from](../convert/trait.From.html#tymethod.from)(str\_err: [String](../string/struct.String.html "struct std::string::String")) -> [Box](struct.Box.html "struct std::boxed::Box")<dyn [Error](../error/trait.Error.html "trait std::error::Error") + 'a>

Converts a [`String`](../string/struct.String.html "struct std::string::String") into a box of dyn [`Error`](../error/trait.Error.html "trait std::error::Error").

##### [§](#examples-69)Examples

```
use std::error::Error;

let a_string_error = "a string error".to_string();
let a_boxed_error = Box::<dyn Error>::from(a_string_error);
assert!(size_of::<Box<dyn Error>>() == size_of_val(&a_boxed_error))
```

1.20.0 · [Source](../../src/alloc/string.rs.html#3240)[§](#impl-From%3CString%3E-for-Box%3Cstr%3E)

### impl [From](../convert/trait.From.html "trait std::convert::From")<[String](../string/struct.String.html "struct std::string::String")> for [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)>

[Source](../../src/alloc/string.rs.html#3252)[§](#method.from-37)

#### fn [from](../convert/trait.From.html#tymethod.from)(s: [String](../string/struct.String.html "struct std::string::String")) -> [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)>

Converts the given [`String`](../string/struct.String.html "struct std::string::String") to a boxed `str` slice that is owned.

##### [§](#examples-70)Examples

```
let s1: String = String::from("hello world");
let s2: Box<str> = Box::from(s1);
let s3: String = String::from(s2);

assert_eq!("hello world", s3)
```

1.6.0 · [Source](../../src/alloc/boxed/convert.rs.html#19)[§](#impl-From%3CT%3E-for-Box%3CT%3E)

### impl<T> [From](../convert/trait.From.html "trait std::convert::From")<T> for [Box](struct.Box.html "struct std::boxed::Box")<T>

[Source](../../src/alloc/boxed/convert.rs.html#33)[§](#method.from-38)

#### fn [from](../convert/trait.From.html#tymethod.from)(t: T) -> [Box](struct.Box.html "struct std::boxed::Box")<T>

Converts a `T` into a `Box<T>`

The conversion allocates on the heap and moves `t`
from the stack into it.

##### [§](#examples-71)Examples

```
let x = 5;
let boxed = Box::new(5);

assert_eq!(Box::from(x), boxed);
```

1.20.0 · [Source](../../src/alloc/vec/mod.rs.html#4497)[§](#impl-From%3CVec%3CT,+A%3E%3E-for-Box%3C%5BT%5D,+A%3E)

### impl<T, A> [From](../convert/trait.From.html "trait std::convert::From")<[Vec](../vec/struct.Vec.html "struct std::vec::Vec")<T, A>> for [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/vec/mod.rs.html#4518)[§](#method.from-39)

#### fn [from](../convert/trait.From.html#tymethod.from)(v: [Vec](../vec/struct.Vec.html "struct std::vec::Vec")<T, A>) -> [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A>

Converts a vector into a boxed slice.

Before doing the conversion, this method discards excess capacity like [`Vec::shrink_to_fit`](../vec/struct.Vec.html#method.shrink_to_fit "method std::vec::Vec::shrink_to_fit").

##### [§](#examples-72)Examples

```
assert_eq!(Box::from(vec![1, 2, 3]), vec![1, 2, 3].into_boxed_slice());
```

Any excess capacity is removed:

```
let mut vec = Vec::with_capacity(10);
vec.extend([1, 2, 3]);

assert_eq!(Box::from(vec), vec![1, 2, 3].into_boxed_slice());
```

1.45.0 · [Source](../../src/alloc/boxed/convert.rs.html#227)[§](#impl-From%3C%5BT;+N%5D%3E-for-Box%3C%5BT%5D%3E)

### impl<T, const N: [usize](../primitive.usize.html)> [From](../convert/trait.From.html "trait std::convert::From")<[[T; N]](../primitive.array.html)> for [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html)>

[Source](../../src/alloc/boxed/convert.rs.html#238)[§](#method.from-40)

#### fn [from](../convert/trait.From.html#tymethod.from)(array: [[T; N]](../primitive.array.html)) -> [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html)>

Converts a `[T; N]` into a `Box<[T]>`

This conversion moves the array to newly heap-allocated memory.

##### [§](#examples-73)Examples

```
let boxed: Box<[u8]> = Box::from([4, 2]);
println!("{boxed:?}");
```

1.80.0 · [Source](../../src/alloc/boxed/iter.rs.html#159)[§](#impl-FromIterator%3C%26char%3E-for-Box%3Cstr%3E)

### impl<'a> [FromIterator](../iter/trait.FromIterator.html "trait std::iter::FromIterator")<&'a [char](../primitive.char.html)> for [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)>

[Source](../../src/alloc/boxed/iter.rs.html#160)[§](#method.from_iter)

#### fn [from\_iter](../iter/trait.FromIterator.html#tymethod.from_iter)<I>(iter: I) -> [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)> where I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")<Item = &'a [char](../primitive.char.html)>,

Creates a value from an iterator. [Read more](../iter/trait.FromIterator.html#tymethod.from_iter)

1.80.0 · [Source](../../src/alloc/boxed/iter.rs.html#167)[§](#impl-FromIterator%3C%26str%3E-for-Box%3Cstr%3E)

### impl<'a> [FromIterator](../iter/trait.FromIterator.html "trait std::iter::FromIterator")<&'a [str](../primitive.str.html)> for [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)>

[Source](../../src/alloc/boxed/iter.rs.html#168)[§](#method.from_iter-1)

#### fn [from\_iter](../iter/trait.FromIterator.html#tymethod.from_iter)<I>(iter: I) -> [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)> where I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")<Item = &'a [str](../primitive.str.html)>,

Creates a value from an iterator. [Read more](../iter/trait.FromIterator.html#tymethod.from_iter)

1.80.0 · [Source](../../src/alloc/boxed/iter.rs.html#183)[§](#impl-FromIterator%3CBox%3Cstr,+A%3E%3E-for-Box%3Cstr%3E)

### impl<A> [FromIterator](../iter/trait.FromIterator.html "trait std::iter::FromIterator")<[Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html), A>> for [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed/iter.rs.html#184)[§](#method.from_iter-2)

#### fn [from\_iter](../iter/trait.FromIterator.html#tymethod.from_iter)<I>(iter: I) -> [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)> where I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")<Item = [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html), A>>,

Creates a value from an iterator. [Read more](../iter/trait.FromIterator.html#tymethod.from_iter)

1.45.0 · [Source](../../src/alloc/string.rs.html#2493)[§](#impl-FromIterator%3CBox%3Cstr,+A%3E%3E-for-String)

### impl<A> [FromIterator](../iter/trait.FromIterator.html "trait std::iter::FromIterator")<[Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html), A>> for [String](../string/struct.String.html "struct std::string::String") where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/string.rs.html#2494)[§](#method.from_iter-3)

#### fn [from\_iter](../iter/trait.FromIterator.html#tymethod.from_iter)<I>(iter: I) -> [String](../string/struct.String.html "struct std::string::String") where I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")<Item = [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html), A>>,

Creates a value from an iterator. [Read more](../iter/trait.FromIterator.html#tymethod.from_iter)

1.80.0 · [Source](../../src/alloc/boxed/iter.rs.html#191)[§](#impl-FromIterator%3CCow%3C'a,+str%3E%3E-for-Box%3Cstr%3E)

### impl<'a> [FromIterator](../iter/trait.FromIterator.html "trait std::iter::FromIterator")<[Cow](../borrow/enum.Cow.html "enum std::borrow::Cow")<'a, [str](../primitive.str.html)>> for [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)>

[Source](../../src/alloc/boxed/iter.rs.html#192)[§](#method.from_iter-4)

#### fn [from\_iter](../iter/trait.FromIterator.html#tymethod.from_iter)<I>(iter: I) -> [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)> where I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")<Item = [Cow](../borrow/enum.Cow.html "enum std::borrow::Cow")<'a, [str](../primitive.str.html)>>,

Creates a value from an iterator. [Read more](../iter/trait.FromIterator.html#tymethod.from_iter)

1.80.0 · [Source](../../src/alloc/boxed/iter.rs.html#175)[§](#impl-FromIterator%3CString%3E-for-Box%3Cstr%3E)

### impl [FromIterator](../iter/trait.FromIterator.html "trait std::iter::FromIterator")<[String](../string/struct.String.html "struct std::string::String")> for [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)>

[Source](../../src/alloc/boxed/iter.rs.html#176)[§](#method.from_iter-5)

#### fn [from\_iter](../iter/trait.FromIterator.html#tymethod.from_iter)<I>(iter: I) -> [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)> where I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")<Item = [String](../string/struct.String.html "struct std::string::String")>,

Creates a value from an iterator. [Read more](../iter/trait.FromIterator.html#tymethod.from_iter)

1.32.0 · [Source](../../src/alloc/boxed/iter.rs.html#143)[§](#impl-FromIterator%3CT%3E-for-Box%3C%5BT%5D%3E)

### impl<T> [FromIterator](../iter/trait.FromIterator.html "trait std::iter::FromIterator")<T> for [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html)>

[Source](../../src/alloc/boxed/iter.rs.html#144)[§](#method.from_iter-6)

#### fn [from\_iter](../iter/trait.FromIterator.html#tymethod.from_iter)<I>(iter: I) -> [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html)> where I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")<Item = T>,

Creates a value from an iterator. [Read more](../iter/trait.FromIterator.html#tymethod.from_iter)

1.80.0 · [Source](../../src/alloc/boxed/iter.rs.html#151)[§](#impl-FromIterator%3Cchar%3E-for-Box%3Cstr%3E)

### impl [FromIterator](../iter/trait.FromIterator.html "trait std::iter::FromIterator")<[char](../primitive.char.html)> for [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)>

[Source](../../src/alloc/boxed/iter.rs.html#152)[§](#method.from_iter-7)

#### fn [from\_iter](../iter/trait.FromIterator.html#tymethod.from_iter)<I>(iter: I) -> [Box](struct.Box.html "struct std::boxed::Box")<[str](../primitive.str.html)> where I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")<Item = [char](../primitive.char.html)>,

Creates a value from an iterator. [Read more](../iter/trait.FromIterator.html#tymethod.from_iter)

1.26.0 · [Source](../../src/alloc/boxed/iter.rs.html#81)[§](#impl-FusedIterator-for-Box%3CI,+A%3E)

### impl<I, A> [FusedIterator](../iter/trait.FusedIterator.html "trait std::iter::FusedIterator") for [Box](struct.Box.html "struct std::boxed::Box")<I, A> where I: [FusedIterator](../iter/trait.FusedIterator.html "trait std::iter::FusedIterator") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

1.36.0 · [Source](../../src/alloc/boxed.rs.html#2550)[§](#impl-Future-for-Box%3CF,+A%3E)

### impl<F, A> [Future](../future/trait.Future.html "trait std::future::Future") for [Box](struct.Box.html "struct std::boxed::Box")<F, A> where F: [Future](../future/trait.Future.html "trait std::future::Future") + [Unpin](../marker/trait.Unpin.html "trait std::marker::Unpin") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2551)[§](#associatedtype.Output-2)

#### type [Output](../future/trait.Future.html#associatedtype.Output) = <F as [Future](../future/trait.Future.html "trait std::future::Future")>::[Output](../future/trait.Future.html#associatedtype.Output "type std::future::Future::Output")

The type of value produced on completion.

[Source](../../src/alloc/boxed.rs.html#2553)[§](#method.poll)

#### fn [poll](../future/trait.Future.html#tymethod.poll)( self: [Pin](../pin/struct.Pin.html "struct std::pin::Pin")<&mut [Box](struct.Box.html "struct std::boxed::Box")<F, A>>, cx: &mut [Context](../task/struct.Context.html "struct std::task::Context")<'\_>, ) -> [Poll](../task/enum.Poll.html "enum std::task::Poll")<<[Box](struct.Box.html "struct std::boxed::Box")<F, A> as [Future](../future/trait.Future.html "trait std::future::Future")>::[Output](../future/trait.Future.html#associatedtype.Output "type std::future::Future::Output")>

Attempts to resolve the future to a final value, registering
the current task for wakeup if the value is not yet available. [Read more](../future/trait.Future.html#tymethod.poll)

1.0.0 · [Source](../../src/alloc/boxed.rs.html#2286)[§](#impl-Hash-for-Box%3CT,+A%3E)

### impl<T, A> [Hash](../hash/trait.Hash.html "trait std::hash::Hash") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where T: [Hash](../hash/trait.Hash.html "trait std::hash::Hash") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2287)[§](#method.hash)

#### fn [hash](../hash/trait.Hash.html#tymethod.hash)<H>(&self, state: [&mut H](../primitive.reference.html)) where H: [Hasher](../hash/trait.Hasher.html "trait std::hash::Hasher"),

Feeds this value into the given [`Hasher`](../hash/trait.Hasher.html "trait std::hash::Hasher"). [Read more](../hash/trait.Hash.html#tymethod.hash)

1.3.0 · [Source](../../src/core/hash/mod.rs.html#234-236)[§](#method.hash_slice)

#### fn [hash\_slice](../hash/trait.Hash.html#method.hash_slice)<H>(data: &[Self], state: [&mut H](../primitive.reference.html)) where H: [Hasher](../hash/trait.Hasher.html "trait std::hash::Hasher"), Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Feeds a slice of this type into the given [`Hasher`](../hash/trait.Hasher.html "trait std::hash::Hasher"). [Read more](../hash/trait.Hash.html#method.hash_slice)

1.22.0 · [Source](../../src/alloc/boxed.rs.html#2293)[§](#impl-Hasher-for-Box%3CT,+A%3E)

### impl<T, A> [Hasher](../hash/trait.Hasher.html "trait std::hash::Hasher") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where T: [Hasher](../hash/trait.Hasher.html "trait std::hash::Hasher") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2294)[§](#method.finish)

#### fn [finish](../hash/trait.Hasher.html#tymethod.finish)(&self) -> [u64](../primitive.u64.html)

Returns the hash value for the values written so far. [Read more](../hash/trait.Hasher.html#tymethod.finish)

[Source](../../src/alloc/boxed.rs.html#2297)[§](#method.write-1)

#### fn [write](../hash/trait.Hasher.html#tymethod.write)(&mut self, bytes: &[[u8](../primitive.u8.html)])

Writes some data into this `Hasher`. [Read more](../hash/trait.Hasher.html#tymethod.write)

[Source](../../src/alloc/boxed.rs.html#2300)[§](#method.write_u8)

#### fn [write\_u8](../hash/trait.Hasher.html#method.write_u8)(&mut self, i: [u8](../primitive.u8.html))

Writes a single `u8` into this hasher.

[Source](../../src/alloc/boxed.rs.html#2303)[§](#method.write_u16)

#### fn [write\_u16](../hash/trait.Hasher.html#method.write_u16)(&mut self, i: [u16](../primitive.u16.html))

Writes a single `u16` into this hasher.

[Source](../../src/alloc/boxed.rs.html#2306)[§](#method.write_u32)

#### fn [write\_u32](../hash/trait.Hasher.html#method.write_u32)(&mut self, i: [u32](../primitive.u32.html))

Writes a single `u32` into this hasher.

[Source](../../src/alloc/boxed.rs.html#2309)[§](#method.write_u64)

#### fn [write\_u64](../hash/trait.Hasher.html#method.write_u64)(&mut self, i: [u64](../primitive.u64.html))

Writes a single `u64` into this hasher.

[Source](../../src/alloc/boxed.rs.html#2312)[§](#method.write_u128)

#### fn [write\_u128](../hash/trait.Hasher.html#method.write_u128)(&mut self, i: [u128](../primitive.u128.html))

Writes a single `u128` into this hasher.

[Source](../../src/alloc/boxed.rs.html#2315)[§](#method.write_usize)

#### fn [write\_usize](../hash/trait.Hasher.html#method.write_usize)(&mut self, i: [usize](../primitive.usize.html))

Writes a single `usize` into this hasher.

[Source](../../src/alloc/boxed.rs.html#2318)[§](#method.write_i8)

#### fn [write\_i8](../hash/trait.Hasher.html#method.write_i8)(&mut self, i: [i8](../primitive.i8.html))

Writes a single `i8` into this hasher.

[Source](../../src/alloc/boxed.rs.html#2321)[§](#method.write_i16)

#### fn [write\_i16](../hash/trait.Hasher.html#method.write_i16)(&mut self, i: [i16](../primitive.i16.html))

Writes a single `i16` into this hasher.

[Source](../../src/alloc/boxed.rs.html#2324)[§](#method.write_i32)

#### fn [write\_i32](../hash/trait.Hasher.html#method.write_i32)(&mut self, i: [i32](../primitive.i32.html))

Writes a single `i32` into this hasher.

[Source](../../src/alloc/boxed.rs.html#2327)[§](#method.write_i64)

#### fn [write\_i64](../hash/trait.Hasher.html#method.write_i64)(&mut self, i: [i64](../primitive.i64.html))

Writes a single `i64` into this hasher.

[Source](../../src/alloc/boxed.rs.html#2330)[§](#method.write_i128)

#### fn [write\_i128](../hash/trait.Hasher.html#method.write_i128)(&mut self, i: [i128](../primitive.i128.html))

Writes a single `i128` into this hasher.

[Source](../../src/alloc/boxed.rs.html#2333)[§](#method.write_isize)

#### fn [write\_isize](../hash/trait.Hasher.html#method.write_isize)(&mut self, i: [isize](../primitive.isize.html))

Writes a single `isize` into this hasher.

[Source](../../src/alloc/boxed.rs.html#2336)[§](#method.write_length_prefix)

#### fn [write\_length\_prefix](../hash/trait.Hasher.html#method.write_length_prefix)(&mut self, len: [usize](../primitive.usize.html))

🔬This is a nightly-only experimental API. (`hasher_prefixfree_extras` [#96762](https://github.com/rust-lang/rust/issues/96762))

Writes a length prefix into this hasher, as part of being prefix-free. [Read more](../hash/trait.Hasher.html#method.write_length_prefix)

[Source](../../src/alloc/boxed.rs.html#2339)[§](#method.write_str)

#### fn [write\_str](../hash/trait.Hasher.html#method.write_str)(&mut self, s: &[str](../primitive.str.html))

🔬This is a nightly-only experimental API. (`hasher_prefixfree_extras` [#96762](https://github.com/rust-lang/rust/issues/96762))

Writes a single `str` into this hasher. [Read more](../hash/trait.Hasher.html#method.write_str)

1.80.0 · [Source](../../src/alloc/boxed/iter.rs.html#115)[§](#impl-IntoIterator-for-Box%3C%5BT%5D,+A%3E)

### impl<T, A> [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator") for [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed/iter.rs.html#116)[§](#associatedtype.IntoIter)

#### type [IntoIter](../iter/trait.IntoIterator.html#associatedtype.IntoIter) = [IntoIter](../vec/struct.IntoIter.html "struct std::vec::IntoIter")<T, A>

Which kind of iterator are we turning this into?

[Source](../../src/alloc/boxed/iter.rs.html#117)[§](#associatedtype.Item-1)

#### type [Item](../iter/trait.IntoIterator.html#associatedtype.Item) = T

The type of the elements being iterated over.

[Source](../../src/alloc/boxed/iter.rs.html#118)[§](#method.into_iter)

#### fn [into\_iter](../iter/trait.IntoIterator.html#tymethod.into_iter)(self) -> [IntoIter](../vec/struct.IntoIter.html "struct std::vec::IntoIter")<T, A> [ⓘ](#)

Creates an iterator from a value. [Read more](../iter/trait.IntoIterator.html#tymethod.into_iter)

1.80.0 · [Source](../../src/alloc/boxed/iter.rs.html#124)[§](#impl-IntoIterator-for-%26Box%3C%5BT%5D,+A%3E)

### impl<'a, T, A> [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator") for &'a [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed/iter.rs.html#125)[§](#associatedtype.IntoIter-1)

#### type [IntoIter](../iter/trait.IntoIterator.html#associatedtype.IntoIter) = [Iter](../slice/struct.Iter.html "struct std::slice::Iter")<'a, T>

Which kind of iterator are we turning this into?

[Source](../../src/alloc/boxed/iter.rs.html#126)[§](#associatedtype.Item-2)

#### type [Item](../iter/trait.IntoIterator.html#associatedtype.Item) = [&'a T](../primitive.reference.html)

The type of the elements being iterated over.

[Source](../../src/alloc/boxed/iter.rs.html#127)[§](#method.into_iter-1)

#### fn [into\_iter](../iter/trait.IntoIterator.html#tymethod.into_iter)(self) -> [Iter](../slice/struct.Iter.html "struct std::slice::Iter")<'a, T> [ⓘ](#)

Creates an iterator from a value. [Read more](../iter/trait.IntoIterator.html#tymethod.into_iter)

1.80.0 · [Source](../../src/alloc/boxed/iter.rs.html#133)[§](#impl-IntoIterator-for-%26mut+Box%3C%5BT%5D,+A%3E)

### impl<'a, T, A> [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator") for &'a mut [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed/iter.rs.html#134)[§](#associatedtype.IntoIter-2)

#### type [IntoIter](../iter/trait.IntoIterator.html#associatedtype.IntoIter) = [IterMut](../slice/struct.IterMut.html "struct std::slice::IterMut")<'a, T>

Which kind of iterator are we turning this into?

[Source](../../src/alloc/boxed/iter.rs.html#135)[§](#associatedtype.Item-3)

#### type [Item](../iter/trait.IntoIterator.html#associatedtype.Item) = [&'a mut T](../primitive.reference.html)

The type of the elements being iterated over.

[Source](../../src/alloc/boxed/iter.rs.html#136)[§](#method.into_iter-2)

#### fn [into\_iter](../iter/trait.IntoIterator.html#tymethod.into_iter)(self) -> [IterMut](../slice/struct.IterMut.html "struct std::slice::IterMut")<'a, T> [ⓘ](#)

Creates an iterator from a value. [Read more](../iter/trait.IntoIterator.html#tymethod.into_iter)

1.99.0 · [Source](../../src/alloc/boxed/iter.rs.html#213)[§](#impl-IntoIterator-for-%26Box%3C%5BT;+N%5D,+A%3E)

### impl<'a, T, const N: [usize](../primitive.usize.html), A> [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator") for &'a [Box](struct.Box.html "struct std::boxed::Box")<[[T; N]](../primitive.array.html), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed/iter.rs.html#214)[§](#associatedtype.IntoIter-3)

#### type [IntoIter](../iter/trait.IntoIterator.html#associatedtype.IntoIter) = [Iter](../slice/struct.Iter.html "struct std::slice::Iter")<'a, T>

Which kind of iterator are we turning this into?

[Source](../../src/alloc/boxed/iter.rs.html#215)[§](#associatedtype.Item-4)

#### type [Item](../iter/trait.IntoIterator.html#associatedtype.Item) = [&'a T](../primitive.reference.html)

The type of the elements being iterated over.

[Source](../../src/alloc/boxed/iter.rs.html#216)[§](#method.into_iter-3)

#### fn [into\_iter](../iter/trait.IntoIterator.html#tymethod.into_iter)(self) -> [Iter](../slice/struct.Iter.html "struct std::slice::Iter")<'a, T> [ⓘ](#)

Creates an iterator from a value. [Read more](../iter/trait.IntoIterator.html#tymethod.into_iter)

1.99.0 · [Source](../../src/alloc/boxed/iter.rs.html#222)[§](#impl-IntoIterator-for-%26mut+Box%3C%5BT;+N%5D,+A%3E)

### impl<'a, T, const N: [usize](../primitive.usize.html), A> [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator") for &'a mut [Box](struct.Box.html "struct std::boxed::Box")<[[T; N]](../primitive.array.html), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed/iter.rs.html#223)[§](#associatedtype.IntoIter-4)

#### type [IntoIter](../iter/trait.IntoIterator.html#associatedtype.IntoIter) = [IterMut](../slice/struct.IterMut.html "struct std::slice::IterMut")<'a, T>

Which kind of iterator are we turning this into?

[Source](../../src/alloc/boxed/iter.rs.html#224)[§](#associatedtype.Item-5)

#### type [Item](../iter/trait.IntoIterator.html#associatedtype.Item) = [&'a mut T](../primitive.reference.html)

The type of the elements being iterated over.

[Source](../../src/alloc/boxed/iter.rs.html#225)[§](#method.into_iter-4)

#### fn [into\_iter](../iter/trait.IntoIterator.html#tymethod.into_iter)(self) -> [IterMut](../slice/struct.IterMut.html "struct std::slice::IterMut")<'a, T> [ⓘ](#)

Creates an iterator from a value. [Read more](../iter/trait.IntoIterator.html#tymethod.into_iter)

1.99.0 · [Source](../../src/alloc/boxed/iter.rs.html#340)[§](#impl-IntoIterator-for-Box%3C%5BT;+N%5D,+A%3E)

### impl<T, const N: [usize](../primitive.usize.html), A> [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator") for [Box](struct.Box.html "struct std::boxed::Box")<[[T; N]](../primitive.array.html), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed/iter.rs.html#341)[§](#associatedtype.IntoIter-5)

#### type [IntoIter](../iter/trait.IntoIterator.html#associatedtype.IntoIter) = [BoxedArrayIntoIter](struct.BoxedArrayIntoIter.html "struct std::boxed::BoxedArrayIntoIter")<T, N, A>

Which kind of iterator are we turning this into?

[Source](../../src/alloc/boxed/iter.rs.html#342)[§](#associatedtype.Item-6)

#### type [Item](../iter/trait.IntoIterator.html#associatedtype.Item) = T

The type of the elements being iterated over.

[Source](../../src/alloc/boxed/iter.rs.html#343)[§](#method.into_iter-5)

#### fn [into\_iter](../iter/trait.IntoIterator.html#tymethod.into_iter)(self) -> [BoxedArrayIntoIter](struct.BoxedArrayIntoIter.html "struct std::boxed::BoxedArrayIntoIter")<T, N, A> [ⓘ](#)

Creates an iterator from a value. [Read more](../iter/trait.IntoIterator.html#tymethod.into_iter)

1.0.0 · [Source](../../src/alloc/boxed/iter.rs.html#19)[§](#impl-Iterator-for-Box%3CI,+A%3E)

### impl<I, A> [Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator") for [Box](struct.Box.html "struct std::boxed::Box")<I, A> where I: [Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed/iter.rs.html#20)[§](#associatedtype.Item-7)

#### type [Item](../iter/trait.Iterator.html#associatedtype.Item) = <I as [Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator")>::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")

The type of the elements being iterated over.

[Source](../../src/alloc/boxed/iter.rs.html#21)[§](#method.next)

#### fn [next](../iter/trait.Iterator.html#tymethod.next)(&mut self) -> [Option](../option/enum.Option.html "enum std::option::Option")<<I as [Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator")>::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")>

Advances the iterator and returns the next value. [Read more](../iter/trait.Iterator.html#tymethod.next)

[Source](../../src/alloc/boxed/iter.rs.html#24)[§](#method.size_hint-1)

#### fn [size\_hint](../iter/trait.Iterator.html#method.size_hint)(&self) -> ([usize](../primitive.usize.html), [Option](../option/enum.Option.html "enum std::option::Option")<[usize](../primitive.usize.html)>)

Returns the bounds on the remaining length of the iterator. [Read more](../iter/trait.Iterator.html#method.size_hint)

[Source](../../src/alloc/boxed/iter.rs.html#27)[§](#method.nth)

#### fn [nth](../iter/trait.Iterator.html#method.nth)(&mut self, n: [usize](../primitive.usize.html)) -> [Option](../option/enum.Option.html "enum std::option::Option")<<I as [Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator")>::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")>

Returns the `n`th element of the iterator. [Read more](../iter/trait.Iterator.html#method.nth)

[Source](../../src/alloc/boxed/iter.rs.html#30)[§](#method.last)

#### fn [last](../iter/trait.Iterator.html#method.last)(self) -> [Option](../option/enum.Option.html "enum std::option::Option")<<I as [Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator")>::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")>

Consumes the iterator, returning the last element. [Read more](../iter/trait.Iterator.html#method.last)

[Source](../../src/core/iter/traits/iterator.rs.html#112-116)[§](#method.next_chunk)

#### fn [next\_chunk](../iter/trait.Iterator.html#method.next_chunk)<const N: [usize](../primitive.usize.html)>( &mut self, ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"); [N](../primitive.array.html)], [IntoIter](../array/struct.IntoIter.html "struct std::array::IntoIter")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"), N>> where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

🔬This is a nightly-only experimental API. (`iter_next_chunk` [#98326](https://github.com/rust-lang/rust/issues/98326))

Advances the iterator and returns an array containing the next `N` values. [Read more](../iter/trait.Iterator.html#method.next_chunk)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#224-227)[§](#method.count)

#### fn [count](../iter/trait.Iterator.html#method.count)(self) -> [usize](../primitive.usize.html) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Consumes the iterator, counting the number of iterations and returning it. [Read more](../iter/trait.Iterator.html#method.count)

[Source](../../src/core/iter/traits/iterator.rs.html#309-311)[§](#method.advance_by)

#### fn [advance\_by](../iter/trait.Iterator.html#method.advance_by)(&mut self, n: [usize](../primitive.usize.html)) -> [Result](../result/enum.Result.html "enum std::result::Result")<[()](../primitive.unit.html), [NonZero](../num/struct.NonZero.html "struct std::num::NonZero")<[usize](../primitive.usize.html)>>

🔬This is a nightly-only experimental API. (`iter_advance_by` [#77404](https://github.com/rust-lang/rust/issues/77404))

Advances the iterator by `n` elements. [Read more](../iter/trait.Iterator.html#method.advance_by)

1.28.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#453-455)[§](#method.step_by)

#### fn [step\_by](../iter/trait.Iterator.html#method.step_by)(self, step: [usize](../primitive.usize.html)) -> [StepBy](../iter/struct.StepBy.html "struct std::iter::StepBy")<Self> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Creates an iterator starting at the same point, but stepping by
the given amount at each iteration. [Read more](../iter/trait.Iterator.html#method.step_by)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#524-527)[§](#method.chain)

#### fn [chain](../iter/trait.Iterator.html#method.chain)<U>(self, other: U) -> [Chain](../iter/struct.Chain.html "struct std::iter::Chain")<Self, <U as [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")>::[IntoIter](../iter/trait.IntoIterator.html#associatedtype.IntoIter "type std::iter::IntoIterator::IntoIter")> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), U: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")<Item = Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")>,

Takes two iterators and creates a new iterator over both in sequence. [Read more](../iter/trait.Iterator.html#method.chain)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#643-646)[§](#method.zip)

#### fn [zip](../iter/trait.Iterator.html#method.zip)<U>(self, other: U) -> [Zip](../iter/struct.Zip.html "struct std::iter::Zip")<Self, <U as [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")>::[IntoIter](../iter/trait.IntoIterator.html#associatedtype.IntoIter "type std::iter::IntoIterator::IntoIter")> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), U: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator"),

‘Zips up’ two iterators into a single iterator of pairs. [Read more](../iter/trait.Iterator.html#method.zip)

[Source](../../src/core/iter/traits/iterator.rs.html#707-710)[§](#method.intersperse)

#### fn [intersperse](../iter/trait.Iterator.html#method.intersperse)(self, separator: Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [Intersperse](../iter/struct.Intersperse.html "struct std::iter::Intersperse")<Self> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"): [Clone](../clone/trait.Clone.html "trait std::clone::Clone"),

🔬This is a nightly-only experimental API. (`iter_intersperse` [#79524](https://github.com/rust-lang/rust/issues/79524))

Creates a new iterator which places a copy of `separator` between items
of the original iterator. [Read more](../iter/trait.Iterator.html#method.intersperse)

[Source](../../src/core/iter/traits/iterator.rs.html#786-789)[§](#method.intersperse_with)

#### fn [intersperse\_with](../iter/trait.Iterator.html#method.intersperse_with)<G>(self, separator: G) -> [IntersperseWith](../iter/struct.IntersperseWith.html "struct std::iter::IntersperseWith")<Self, G> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), G: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")() -> Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"),

🔬This is a nightly-only experimental API. (`iter_intersperse` [#79524](https://github.com/rust-lang/rust/issues/79524))

Creates a new iterator which places an item generated by `separator`
between items of the original iterator. [Read more](../iter/trait.Iterator.html#method.intersperse_with)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#845-848)[§](#method.map-1)

#### fn [map](../iter/trait.Iterator.html#method.map)<B, F>(self, f: F) -> [Map](../iter/struct.Map.html "struct std::iter::Map")<Self, F> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> B,

Takes a closure and creates an iterator which calls that closure on each
element. [Read more](../iter/trait.Iterator.html#method.map)

1.21.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#891-894)[§](#method.for_each)

#### fn [for\_each](../iter/trait.Iterator.html#method.for_each)<F>(self, f: F) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")),

Calls a closure on each element of an iterator. [Read more](../iter/trait.Iterator.html#method.for_each)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#966-969)[§](#method.filter)

#### fn [filter](../iter/trait.Iterator.html#method.filter)<P>(self, predicate: P) -> [Filter](../iter/struct.Filter.html "struct std::iter::Filter")<Self, P> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), P: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(&Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [bool](../primitive.bool.html),

Creates an iterator which uses a closure to determine if an element
should be yielded. [Read more](../iter/trait.Iterator.html#method.filter)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#1011-1014)[§](#method.filter_map)

#### fn [filter\_map](../iter/trait.Iterator.html#method.filter_map)<B, F>(self, f: F) -> [FilterMap](../iter/struct.FilterMap.html "struct std::iter::FilterMap")<Self, F> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [Option](../option/enum.Option.html "enum std::option::Option")<B>,

Creates an iterator that both filters and maps. [Read more](../iter/trait.Iterator.html#method.filter_map)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#1058-1060)[§](#method.enumerate)

#### fn [enumerate](../iter/trait.Iterator.html#method.enumerate)(self) -> [Enumerate](../iter/struct.Enumerate.html "struct std::iter::Enumerate")<Self> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Creates an iterator which gives the current iteration count as well as
the next value. [Read more](../iter/trait.Iterator.html#method.enumerate)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#1129-1131)[§](#method.peekable)

#### fn [peekable](../iter/trait.Iterator.html#method.peekable)(self) -> [Peekable](../iter/struct.Peekable.html "struct std::iter::Peekable")<Self> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Creates an iterator which can use the [`peek`](../iter/struct.Peekable.html#method.peek "method std::iter::Peekable::peek") and [`peek_mut`](../iter/struct.Peekable.html#method.peek_mut "method std::iter::Peekable::peek_mut") methods
to look at the next element of the iterator without consuming it. See
their documentation for more information. [Read more](../iter/trait.Iterator.html#method.peekable)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#1194-1197)[§](#method.skip_while)

#### fn [skip\_while](../iter/trait.Iterator.html#method.skip_while)<P>(self, predicate: P) -> [SkipWhile](../iter/struct.SkipWhile.html "struct std::iter::SkipWhile")<Self, P> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), P: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(&Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [bool](../primitive.bool.html),

Creates an iterator that [`skip`](../iter/trait.Iterator.html#method.skip "method std::iter::Iterator::skip")s elements based on a predicate. [Read more](../iter/trait.Iterator.html#method.skip_while)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#1272-1275)[§](#method.take_while)

#### fn [take\_while](../iter/trait.Iterator.html#method.take_while)<P>(self, predicate: P) -> [TakeWhile](../iter/struct.TakeWhile.html "struct std::iter::TakeWhile")<Self, P> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), P: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(&Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [bool](../primitive.bool.html),

Creates an iterator that yields elements based on a predicate. [Read more](../iter/trait.Iterator.html#method.take_while)

1.57.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#1360-1363)[§](#method.map_while)

#### fn [map\_while](../iter/trait.Iterator.html#method.map_while)<B, P>(self, predicate: P) -> [MapWhile](../iter/struct.MapWhile.html "struct std::iter::MapWhile")<Self, P> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), P: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [Option](../option/enum.Option.html "enum std::option::Option")<B>,

Creates an iterator that both yields elements based on a predicate and maps. [Read more](../iter/trait.Iterator.html#method.map_while)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#1389-1391)[§](#method.skip)

#### fn [skip](../iter/trait.Iterator.html#method.skip)(self, n: [usize](../primitive.usize.html)) -> [Skip](../iter/struct.Skip.html "struct std::iter::Skip")<Self> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Creates an iterator that skips the first `n` elements. [Read more](../iter/trait.Iterator.html#method.skip)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#1461-1463)[§](#method.take-1)

#### fn [take](../iter/trait.Iterator.html#method.take)(self, n: [usize](../primitive.usize.html)) -> [Take](../iter/struct.Take.html "struct std::iter::Take")<Self> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Creates an iterator that yields the first `n` elements, or fewer
if the underlying iterator ends sooner. [Read more](../iter/trait.Iterator.html#method.take)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#1508-1511)[§](#method.scan)

#### fn [scan](../iter/trait.Iterator.html#method.scan)<St, B, F>(self, initial\_state: St, f: F) -> [Scan](../iter/struct.Scan.html "struct std::iter::Scan")<Self, St, F> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")([&mut St](../primitive.reference.html), Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [Option](../option/enum.Option.html "enum std::option::Option")<B>,

An iterator adapter which, like [`fold`](../iter/trait.Iterator.html#method.fold "method std::iter::Iterator::fold"), holds internal state, but
unlike [`fold`](../iter/trait.Iterator.html#method.fold "method std::iter::Iterator::fold"), produces a new iterator. [Read more](../iter/trait.Iterator.html#method.scan)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#1547-1551)[§](#method.flat_map)

#### fn [flat\_map](../iter/trait.Iterator.html#method.flat_map)<U, F>(self, f: F) -> [FlatMap](../iter/struct.FlatMap.html "struct std::iter::FlatMap")<Self, U, F> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), U: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> U,

Creates an iterator that works like map, but flattens nested structure. [Read more](../iter/trait.Iterator.html#method.flat_map)

1.29.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#1631-1634)[§](#method.flatten)

#### fn [flatten](../iter/trait.Iterator.html#method.flatten)(self) -> [Flatten](../iter/struct.Flatten.html "struct std::iter::Flatten")<Self> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"): [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator"),

Creates an iterator that flattens nested structure. [Read more](../iter/trait.Iterator.html#method.flatten)

[Source](../../src/core/iter/traits/iterator.rs.html#1778-1784)[§](#method.map_windows)

#### fn [map\_windows](../iter/trait.Iterator.html#method.map_windows)<F, R, const N: [usize](../primitive.usize.html)>(self, f: F) -> [MapWindows](../iter/struct.MapWindows.html "struct std::iter::MapWindows")<Self, F, N> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(&[Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"); [N](../primitive.array.html)]) -> R,

🔬This is a nightly-only experimental API. (`iter_map_windows` [#87155](https://github.com/rust-lang/rust/issues/87155))

Calls the given function `f` for each contiguous window of size `N` over
`self` and returns an iterator over the outputs of `f`. Like [`slice::windows()`](../primitive.slice.html#method.windows "method slice::windows"),
the windows during mapping overlap as well. [Read more](../iter/trait.Iterator.html#method.map_windows)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#1843-1845)[§](#method.fuse)

#### fn [fuse](../iter/trait.Iterator.html#method.fuse)(self) -> [Fuse](../iter/struct.Fuse.html "struct std::iter::Fuse")<Self> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Creates an iterator which ends after the first [`None`](../option/enum.Option.html#variant.None "variant std::option::Option::None"). [Read more](../iter/trait.Iterator.html#method.fuse)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#1927-1930)[§](#method.inspect)

#### fn [inspect](../iter/trait.Iterator.html#method.inspect)<F>(self, f: F) -> [Inspect](../iter/struct.Inspect.html "struct std::iter::Inspect")<Self, F> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(&Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")),

Does something with each element of an iterator, passing the value on. [Read more](../iter/trait.Iterator.html#method.inspect)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#1964-1966)[§](#method.by_ref)

#### fn [by\_ref](../iter/trait.Iterator.html#method.by_ref)(&mut self) -> &mut Self where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Creates a “by reference” adapter for this instance of `Iterator`. [Read more](../iter/trait.Iterator.html#method.by_ref)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#2087-2089)[§](#method.collect)

#### fn [collect](../iter/trait.Iterator.html#method.collect)<B>(self) -> B where B: [FromIterator](../iter/trait.FromIterator.html "trait std::iter::FromIterator")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")>, Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Transforms an iterator into a collection. [Read more](../iter/trait.Iterator.html#method.collect)

[Source](../../src/core/iter/traits/iterator.rs.html#2175-2179)[§](#method.try_collect)

#### fn [try\_collect](../iter/trait.Iterator.html#method.try_collect)<B>( &mut self, ) -> <<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item") as [Try](../ops/trait.Try.html "trait std::ops::Try")>::[Residual](../ops/trait.Try.html#associatedtype.Residual "type std::ops::Try::Residual") as [Residual](../ops/trait.Residual.html "trait std::ops::Residual")<B>>::[TryType](../ops/trait.Residual.html#associatedtype.TryType "type std::ops::Residual::TryType") where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"): [Try](../ops/trait.Try.html "trait std::ops::Try"), <Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item") as [Try](../ops/trait.Try.html "trait std::ops::Try")>::[Residual](../ops/trait.Try.html#associatedtype.Residual "type std::ops::Try::Residual"): [Residual](../ops/trait.Residual.html "trait std::ops::Residual")<B>, B: [FromIterator](../iter/trait.FromIterator.html "trait std::iter::FromIterator")<<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item") as [Try](../ops/trait.Try.html "trait std::ops::Try")>::[Output](../ops/trait.Try.html#associatedtype.Output "type std::ops::Try::Output")>,

🔬This is a nightly-only experimental API. (`iterator_try_collect` [#94047](https://github.com/rust-lang/rust/issues/94047))

Fallibly transforms an iterator into a collection, short circuiting if
a failure is encountered. [Read more](../iter/trait.Iterator.html#method.try_collect)

[Source](../../src/core/iter/traits/iterator.rs.html#2248-2250)[§](#method.collect_into)

#### fn [collect\_into](../iter/trait.Iterator.html#method.collect_into)<E>(self, collection: [&mut E](../primitive.reference.html)) -> [&mut E](../primitive.reference.html) where E: [Extend](../iter/trait.Extend.html "trait std::iter::Extend")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")>, Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

🔬This is a nightly-only experimental API. (`iter_collect_into` [#94780](https://github.com/rust-lang/rust/issues/94780))

Collects all the items from an iterator into a collection. [Read more](../iter/trait.Iterator.html#method.collect_into)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#2281-2285)[§](#method.partition)

#### fn [partition](../iter/trait.Iterator.html#method.partition)<B, F>(self, f: F) -> [(B, B)](../primitive.tuple.html) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), B: [Default](../default/trait.Default.html "trait std::default::Default") + [Extend](../iter/trait.Extend.html "trait std::iter::Extend")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")>, F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(&Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [bool](../primitive.bool.html),

Consumes an iterator, creating two collections from it. [Read more](../iter/trait.Iterator.html#method.partition)

[Source](../../src/core/iter/traits/iterator.rs.html#2344-2347)[§](#method.partition_in_place)

#### fn [partition\_in\_place](../iter/trait.Iterator.html#method.partition_in_place)<'a, T, P>(self, predicate: P) -> [usize](../primitive.usize.html) where T: 'a, Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized") + [DoubleEndedIterator](../iter/trait.DoubleEndedIterator.html "trait std::iter::DoubleEndedIterator")<Item = [&'a mut T](../primitive.reference.html)>, P: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")([&T](../primitive.reference.html)) -> [bool](../primitive.bool.html),

🔬This is a nightly-only experimental API. (`iter_partition_in_place` [#62543](https://github.com/rust-lang/rust/issues/62543))

Reorders the elements of this iterator *in-place* according to the given predicate,
such that all those that return `true` precede all those that return `false`.
Returns the number of `true` elements found. [Read more](../iter/trait.Iterator.html#method.partition_in_place)

[Source](../../src/core/iter/traits/iterator.rs.html#2402-2405)[§](#method.is_partitioned)

#### fn [is\_partitioned](../iter/trait.Iterator.html#method.is_partitioned)<P>(self, predicate: P) -> [bool](../primitive.bool.html) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), P: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [bool](../primitive.bool.html),

🔬This is a nightly-only experimental API. (`iter_is_partitioned` [#62544](https://github.com/rust-lang/rust/issues/62544))

Checks if the elements of this iterator are partitioned according to the given predicate,
such that all those that return `true` precede all those that return `false`. [Read more](../iter/trait.Iterator.html#method.is_partitioned)

1.27.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#2496-2500)[§](#method.try_fold)

#### fn [try\_fold](../iter/trait.Iterator.html#method.try_fold)<B, F, R>(&mut self, init: B, f: F) -> R where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(B, Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> R, R: [Try](../ops/trait.Try.html "trait std::ops::Try")<Output = B>,

An iterator method that applies a function as long as it returns
successfully, producing a single, final value. [Read more](../iter/trait.Iterator.html#method.try_fold)

1.27.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#2555-2559)[§](#method.try_for_each)

#### fn [try\_for\_each](../iter/trait.Iterator.html#method.try_for_each)<F, R>(&mut self, f: F) -> R where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> R, R: [Try](../ops/trait.Try.html "trait std::ops::Try")<Output = [()](../primitive.unit.html)>,

An iterator method that applies a fallible function to each item in the
iterator, stopping at the first error and returning that error. [Read more](../iter/trait.Iterator.html#method.try_for_each)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#2674-2677)[§](#method.fold)

#### fn [fold](../iter/trait.Iterator.html#method.fold)<B, F>(self, init: B, f: F) -> B where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(B, Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> B,

Folds every element into an accumulator by applying an operation,
returning the final result. [Read more](../iter/trait.Iterator.html#method.fold)

1.51.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#2711-2714)[§](#method.reduce)

#### fn [reduce](../iter/trait.Iterator.html#method.reduce)<F>(self, f: F) -> [Option](../option/enum.Option.html "enum std::option::Option")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")> where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"), Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"),

Reduces the elements to a single one, by repeatedly applying a reducing
operation. [Read more](../iter/trait.Iterator.html#method.reduce)

[Source](../../src/core/iter/traits/iterator.rs.html#2782-2788)[§](#method.try_reduce)

#### fn [try\_reduce](../iter/trait.Iterator.html#method.try_reduce)<R>( &mut self, f: impl [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"), Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> R, ) -> <<R as [Try](../ops/trait.Try.html "trait std::ops::Try")>::[Residual](../ops/trait.Try.html#associatedtype.Residual "type std::ops::Try::Residual") as [Residual](../ops/trait.Residual.html "trait std::ops::Residual")<[Option](../option/enum.Option.html "enum std::option::Option")<<R as [Try](../ops/trait.Try.html "trait std::ops::Try")>::[Output](../ops/trait.Try.html#associatedtype.Output "type std::ops::Try::Output")>>>::[TryType](../ops/trait.Residual.html#associatedtype.TryType "type std::ops::Residual::TryType") where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), R: [Try](../ops/trait.Try.html "trait std::ops::Try")<Output = Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")>, <R as [Try](../ops/trait.Try.html "trait std::ops::Try")>::[Residual](../ops/trait.Try.html#associatedtype.Residual "type std::ops::Try::Residual"): [Residual](../ops/trait.Residual.html "trait std::ops::Residual")<[Option](../option/enum.Option.html "enum std::option::Option")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")>>,

🔬This is a nightly-only experimental API. (`iterator_try_reduce` [#87053](https://github.com/rust-lang/rust/issues/87053))

Reduces the elements to a single one by repeatedly applying a reducing operation. If the
closure returns a failure, the failure is propagated back to the caller immediately. [Read more](../iter/trait.Iterator.html#method.try_reduce)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#2840-2843)[§](#method.all)

#### fn [all](../iter/trait.Iterator.html#method.all)<F>(&mut self, f: F) -> [bool](../primitive.bool.html) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [bool](../primitive.bool.html),

Tests if every element of the iterator matches a predicate. [Read more](../iter/trait.Iterator.html#method.all)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#2897-2900)[§](#method.any)

#### fn [any](../iter/trait.Iterator.html#method.any)<F>(&mut self, f: F) -> [bool](../primitive.bool.html) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [bool](../primitive.bool.html),

Tests if any element of the iterator matches a predicate. [Read more](../iter/trait.Iterator.html#method.any)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#2971-2974)[§](#method.find)

#### fn [find](../iter/trait.Iterator.html#method.find)<P>(&mut self, predicate: P) -> [Option](../option/enum.Option.html "enum std::option::Option")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")> where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), P: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(&Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [bool](../primitive.bool.html),

Searches for an element of an iterator that satisfies a predicate. [Read more](../iter/trait.Iterator.html#method.find)

1.30.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3003-3006)[§](#method.find_map)

#### fn [find\_map](../iter/trait.Iterator.html#method.find_map)<B, F>(&mut self, f: F) -> [Option](../option/enum.Option.html "enum std::option::Option")<B> where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [Option](../option/enum.Option.html "enum std::option::Option")<B>,

Applies function to the elements of iterator and returns
the first non-none result. [Read more](../iter/trait.Iterator.html#method.find_map)

[Source](../../src/core/iter/traits/iterator.rs.html#3062-3068)[§](#method.try_find)

#### fn [try\_find](../iter/trait.Iterator.html#method.try_find)<R>( &mut self, f: impl [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(&Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> R, ) -> <<R as [Try](../ops/trait.Try.html "trait std::ops::Try")>::[Residual](../ops/trait.Try.html#associatedtype.Residual "type std::ops::Try::Residual") as [Residual](../ops/trait.Residual.html "trait std::ops::Residual")<[Option](../option/enum.Option.html "enum std::option::Option")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")>>>::[TryType](../ops/trait.Residual.html#associatedtype.TryType "type std::ops::Residual::TryType") where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), R: [Try](../ops/trait.Try.html "trait std::ops::Try")<Output = [bool](../primitive.bool.html)>, <R as [Try](../ops/trait.Try.html "trait std::ops::Try")>::[Residual](../ops/trait.Try.html#associatedtype.Residual "type std::ops::Try::Residual"): [Residual](../ops/trait.Residual.html "trait std::ops::Residual")<[Option](../option/enum.Option.html "enum std::option::Option")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")>>,

🔬This is a nightly-only experimental API. (`try_find` [#63178](https://github.com/rust-lang/rust/issues/63178))

Applies function to the elements of iterator and returns
the first true result or the first error. [Read more](../iter/trait.Iterator.html#method.try_find)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3146-3149)[§](#method.position)

#### fn [position](../iter/trait.Iterator.html#method.position)<P>(&mut self, predicate: P) -> [Option](../option/enum.Option.html "enum std::option::Option")<[usize](../primitive.usize.html)> where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), P: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [bool](../primitive.bool.html),

Searches for an element in an iterator, returning its index. [Read more](../iter/trait.Iterator.html#method.position)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3212-3215)[§](#method.rposition)

#### fn [rposition](../iter/trait.Iterator.html#method.rposition)<P>(&mut self, predicate: P) -> [Option](../option/enum.Option.html "enum std::option::Option")<[usize](../primitive.usize.html)> where P: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [bool](../primitive.bool.html), Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized") + [ExactSizeIterator](../iter/trait.ExactSizeIterator.html "trait std::iter::ExactSizeIterator") + [DoubleEndedIterator](../iter/trait.DoubleEndedIterator.html "trait std::iter::DoubleEndedIterator"),

Searches for an element in an iterator from the right, returning its
index. [Read more](../iter/trait.Iterator.html#method.rposition)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3261-3264)[§](#method.max)

#### fn [max](../iter/trait.Iterator.html#method.max)(self) -> [Option](../option/enum.Option.html "enum std::option::Option")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")> where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"): [Ord](../cmp/trait.Ord.html "trait std::cmp::Ord"),

Returns the maximum element of an iterator. [Read more](../iter/trait.Iterator.html#method.max)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3297-3300)[§](#method.min)

#### fn [min](../iter/trait.Iterator.html#method.min)(self) -> [Option](../option/enum.Option.html "enum std::option::Option")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")> where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"): [Ord](../cmp/trait.Ord.html "trait std::cmp::Ord"),

Returns the minimum element of an iterator. [Read more](../iter/trait.Iterator.html#method.min)

1.6.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3320-3323)[§](#method.max_by_key)

#### fn [max\_by\_key](../iter/trait.Iterator.html#method.max_by_key)<B, F>(self, f: F) -> [Option](../option/enum.Option.html "enum std::option::Option")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")> where B: [Ord](../cmp/trait.Ord.html "trait std::cmp::Ord"), Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(&Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> B,

Returns the element that gives the maximum value from the
specified function. [Read more](../iter/trait.Iterator.html#method.max_by_key)

1.15.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3352-3356)[§](#method.max_by)

#### fn [max\_by](../iter/trait.Iterator.html#method.max_by)<F>(self, compare: F) -> [Option](../option/enum.Option.html "enum std::option::Option")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")> where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(&Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"), &Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [Ordering](../cmp/enum.Ordering.html "enum std::cmp::Ordering"),

Returns the element that gives the maximum value with respect to the
specified comparison function. [Read more](../iter/trait.Iterator.html#method.max_by)

1.6.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3387-3390)[§](#method.min_by_key)

#### fn [min\_by\_key](../iter/trait.Iterator.html#method.min_by_key)<B, F>(self, f: F) -> [Option](../option/enum.Option.html "enum std::option::Option")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")> where B: [Ord](../cmp/trait.Ord.html "trait std::cmp::Ord"), Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(&Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> B,

Returns the element that gives the minimum value from the
specified function. [Read more](../iter/trait.Iterator.html#method.min_by_key)

1.15.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3419-3423)[§](#method.min_by)

#### fn [min\_by](../iter/trait.Iterator.html#method.min_by)<F>(self, compare: F) -> [Option](../option/enum.Option.html "enum std::option::Option")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")> where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(&Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"), &Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [Ordering](../cmp/enum.Ordering.html "enum std::cmp::Ordering"),

Returns the element that gives the minimum value with respect to the
specified comparison function. [Read more](../iter/trait.Iterator.html#method.min_by)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3463-3465)[§](#method.rev)

#### fn [rev](../iter/trait.Iterator.html#method.rev)(self) -> [Rev](../iter/struct.Rev.html "struct std::iter::Rev")<Self> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized") + [DoubleEndedIterator](../iter/trait.DoubleEndedIterator.html "trait std::iter::DoubleEndedIterator"),

Reverses an iterator’s direction. [Read more](../iter/trait.Iterator.html#method.rev)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3500-3504)[§](#method.unzip)

#### fn [unzip](../iter/trait.Iterator.html#method.unzip)<A, B, FromA, FromB>(self) -> [(FromA, FromB)](../primitive.tuple.html) where FromA: [Default](../default/trait.Default.html "trait std::default::Default") + [Extend](../iter/trait.Extend.html "trait std::iter::Extend")<A>, FromB: [Default](../default/trait.Default.html "trait std::default::Default") + [Extend](../iter/trait.Extend.html "trait std::iter::Extend")<B>, Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized") + [Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator")<Item = [(A, B)](../primitive.tuple.html)>,

Converts an iterator of pairs into a pair of containers. [Read more](../iter/trait.Iterator.html#method.unzip)

1.36.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3531-3534)[§](#method.copied)

#### fn [copied](../iter/trait.Iterator.html#method.copied)<'a, T>(self) -> [Copied](../iter/struct.Copied.html "struct std::iter::Copied")<Self> [ⓘ](#) where T: [Copy](../marker/trait.Copy.html "trait std::marker::Copy") + 'a, Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized") + [Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator")<Item = [&'a T](../primitive.reference.html)>,

Creates an iterator which copies all of its elements. [Read more](../iter/trait.Iterator.html#method.copied)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3579-3582)[§](#method.cloned)

#### fn [cloned](../iter/trait.Iterator.html#method.cloned)<'a, T>(self) -> [Cloned](../iter/struct.Cloned.html "struct std::iter::Cloned")<Self> [ⓘ](#) where T: [Clone](../clone/trait.Clone.html "trait std::clone::Clone") + 'a, Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized") + [Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator")<Item = [&'a T](../primitive.reference.html)>,

Creates an iterator which [`clone`](../clone/trait.Clone.html#tymethod.clone "method std::clone::Clone::clone")s all of its elements. [Read more](../iter/trait.Iterator.html#method.cloned)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3610-3612)[§](#method.cycle)

#### fn [cycle](../iter/trait.Iterator.html#method.cycle)(self) -> [Cycle](../iter/struct.Cycle.html "struct std::iter::Cycle")<Self> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized") + [Clone](../clone/trait.Clone.html "trait std::clone::Clone"),

Repeats an iterator endlessly. [Read more](../iter/trait.Iterator.html#method.cycle)

[Source](../../src/core/iter/traits/iterator.rs.html#3653-3655)[§](#method.array_chunks)

#### fn [array\_chunks](../iter/trait.Iterator.html#method.array_chunks)<const N: [usize](../primitive.usize.html)>(self) -> [ArrayChunks](../iter/struct.ArrayChunks.html "struct std::iter::ArrayChunks")<Self, N> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

🔬This is a nightly-only experimental API. (`iter_array_chunks` [#100450](https://github.com/rust-lang/rust/issues/100450))

Returns an iterator over `N` elements of the iterator at a time. [Read more](../iter/trait.Iterator.html#method.array_chunks)

1.11.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3689-3692)[§](#method.sum)

#### fn [sum](../iter/trait.Iterator.html#method.sum)<S>(self) -> S where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), S: [Sum](../iter/trait.Sum.html "trait std::iter::Sum")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")>,

Sums the elements of an iterator. [Read more](../iter/trait.Iterator.html#method.sum)

1.11.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3721-3724)[§](#method.product)

#### fn [product](../iter/trait.Iterator.html#method.product)<P>(self) -> P where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), P: [Product](../iter/trait.Product.html "trait std::iter::Product")<Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")>,

Iterates over the entire iterator, multiplying all the elements. [Read more](../iter/trait.Iterator.html#method.product)

1.5.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3743-3747)[§](#method.cmp)

#### fn [cmp](../iter/trait.Iterator.html#method.cmp)<I>(self, other: I) -> [Ordering](../cmp/enum.Ordering.html "enum std::cmp::Ordering") where I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")<Item = Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")>, Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"): [Ord](../cmp/trait.Ord.html "trait std::cmp::Ord"), Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Lexicographically](../cmp/trait.Ord.html#lexicographical-comparison "trait std::cmp::Ord") compares the elements of this [`Iterator`](../iter/trait.Iterator.html "trait std::iter::Iterator") with those
of another. [Read more](../iter/trait.Iterator.html#method.cmp)

[Source](../../src/core/iter/traits/iterator.rs.html#3771-3775)[§](#method.cmp_by)

#### fn [cmp\_by](../iter/trait.Iterator.html#method.cmp_by)<I, F>(self, other: I, cmp: F) -> [Ordering](../cmp/enum.Ordering.html "enum std::cmp::Ordering") where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"), <I as [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")>::[Item](../iter/trait.IntoIterator.html#associatedtype.Item "type std::iter::IntoIterator::Item")) -> [Ordering](../cmp/enum.Ordering.html "enum std::cmp::Ordering"),

🔬This is a nightly-only experimental API. (`iter_order_by` [#64295](https://github.com/rust-lang/rust/issues/64295))

[Lexicographically](../cmp/trait.Ord.html#lexicographical-comparison "trait std::cmp::Ord") compares the elements of this [`Iterator`](../iter/trait.Iterator.html "trait std::iter::Iterator") with those
of another with respect to the specified comparison function. [Read more](../iter/trait.Iterator.html#method.cmp_by)

1.5.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3828-3832)[§](#method.partial_cmp)

#### fn [partial\_cmp](../iter/trait.Iterator.html#method.partial_cmp)<I>(self, other: I) -> [Option](../option/enum.Option.html "enum std::option::Option")<[Ordering](../cmp/enum.Ordering.html "enum std::cmp::Ordering")> where I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator"), Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"): [PartialOrd](../cmp/trait.PartialOrd.html "trait std::cmp::PartialOrd")<<I as [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")>::[Item](../iter/trait.IntoIterator.html#associatedtype.Item "type std::iter::IntoIterator::Item")>, Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Lexicographically](../cmp/trait.Ord.html#lexicographical-comparison "trait std::cmp::Ord") compares the [`PartialOrd`](../cmp/trait.PartialOrd.html "trait std::cmp::PartialOrd") elements of
this [`Iterator`](../iter/trait.Iterator.html "trait std::iter::Iterator") with those of another. The comparison works like short-circuit
evaluation, returning a result without comparing the remaining elements.
As soon as an order can be determined, the evaluation stops and a result is returned. [Read more](../iter/trait.Iterator.html#method.partial_cmp)

[Source](../../src/core/iter/traits/iterator.rs.html#3865-3869)[§](#method.partial_cmp_by)

#### fn [partial\_cmp\_by](../iter/trait.Iterator.html#method.partial_cmp_by)<I, F>(self, other: I, partial\_cmp: F) -> [Option](../option/enum.Option.html "enum std::option::Option")<[Ordering](../cmp/enum.Ordering.html "enum std::cmp::Ordering")> where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"), <I as [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")>::[Item](../iter/trait.IntoIterator.html#associatedtype.Item "type std::iter::IntoIterator::Item")) -> [Option](../option/enum.Option.html "enum std::option::Option")<[Ordering](../cmp/enum.Ordering.html "enum std::cmp::Ordering")>,

🔬This is a nightly-only experimental API. (`iter_order_by` [#64295](https://github.com/rust-lang/rust/issues/64295))

[Lexicographically](../cmp/trait.Ord.html#lexicographical-comparison "trait std::cmp::Ord") compares the elements of this [`Iterator`](../iter/trait.Iterator.html "trait std::iter::Iterator") with those
of another with respect to the specified comparison function. [Read more](../iter/trait.Iterator.html#method.partial_cmp_by)

1.5.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3899-3903)[§](#method.eq)

#### fn [eq](../iter/trait.Iterator.html#method.eq)<I>(self, other: I) -> [bool](../primitive.bool.html) where I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator"), Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"): [PartialEq](../cmp/trait.PartialEq.html "trait std::cmp::PartialEq")<<I as [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")>::[Item](../iter/trait.IntoIterator.html#associatedtype.Item "type std::iter::IntoIterator::Item")>, Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Determines if the elements of this [`Iterator`](../iter/trait.Iterator.html "trait std::iter::Iterator") are equal to those of
another. [Read more](../iter/trait.Iterator.html#method.eq)

[Source](../../src/core/iter/traits/iterator.rs.html#3923-3927)[§](#method.eq_by)

#### fn [eq\_by](../iter/trait.Iterator.html#method.eq_by)<I, F>(self, other: I, eq: F) -> [bool](../primitive.bool.html) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"), <I as [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")>::[Item](../iter/trait.IntoIterator.html#associatedtype.Item "type std::iter::IntoIterator::Item")) -> [bool](../primitive.bool.html),

🔬This is a nightly-only experimental API. (`iter_order_by` [#64295](https://github.com/rust-lang/rust/issues/64295))

Determines if the elements of this [`Iterator`](../iter/trait.Iterator.html "trait std::iter::Iterator") are equal to those of
another with respect to the specified equality function. [Read more](../iter/trait.Iterator.html#method.eq_by)

1.5.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3953-3957)[§](#method.ne)

#### fn [ne](../iter/trait.Iterator.html#method.ne)<I>(self, other: I) -> [bool](../primitive.bool.html) where I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator"), Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"): [PartialEq](../cmp/trait.PartialEq.html "trait std::cmp::PartialEq")<<I as [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")>::[Item](../iter/trait.IntoIterator.html#associatedtype.Item "type std::iter::IntoIterator::Item")>, Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Determines if the elements of this [`Iterator`](../iter/trait.Iterator.html "trait std::iter::Iterator") are not equal to those of
another. [Read more](../iter/trait.Iterator.html#method.ne)

1.5.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3975-3979)[§](#method.lt)

#### fn [lt](../iter/trait.Iterator.html#method.lt)<I>(self, other: I) -> [bool](../primitive.bool.html) where I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator"), Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"): [PartialOrd](../cmp/trait.PartialOrd.html "trait std::cmp::PartialOrd")<<I as [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")>::[Item](../iter/trait.IntoIterator.html#associatedtype.Item "type std::iter::IntoIterator::Item")>, Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Determines if the elements of this [`Iterator`](../iter/trait.Iterator.html "trait std::iter::Iterator") are [lexicographically](../cmp/trait.Ord.html#lexicographical-comparison "trait std::cmp::Ord")
less than those of another. [Read more](../iter/trait.Iterator.html#method.lt)

1.5.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#3997-4001)[§](#method.le)

#### fn [le](../iter/trait.Iterator.html#method.le)<I>(self, other: I) -> [bool](../primitive.bool.html) where I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator"), Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"): [PartialOrd](../cmp/trait.PartialOrd.html "trait std::cmp::PartialOrd")<<I as [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")>::[Item](../iter/trait.IntoIterator.html#associatedtype.Item "type std::iter::IntoIterator::Item")>, Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Determines if the elements of this [`Iterator`](../iter/trait.Iterator.html "trait std::iter::Iterator") are [lexicographically](../cmp/trait.Ord.html#lexicographical-comparison "trait std::cmp::Ord")
less or equal to those of another. [Read more](../iter/trait.Iterator.html#method.le)

1.5.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#4019-4023)[§](#method.gt)

#### fn [gt](../iter/trait.Iterator.html#method.gt)<I>(self, other: I) -> [bool](../primitive.bool.html) where I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator"), Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"): [PartialOrd](../cmp/trait.PartialOrd.html "trait std::cmp::PartialOrd")<<I as [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")>::[Item](../iter/trait.IntoIterator.html#associatedtype.Item "type std::iter::IntoIterator::Item")>, Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Determines if the elements of this [`Iterator`](../iter/trait.Iterator.html "trait std::iter::Iterator") are [lexicographically](../cmp/trait.Ord.html#lexicographical-comparison "trait std::cmp::Ord")
greater than those of another. [Read more](../iter/trait.Iterator.html#method.gt)

1.5.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#4041-4045)[§](#method.ge)

#### fn [ge](../iter/trait.Iterator.html#method.ge)<I>(self, other: I) -> [bool](../primitive.bool.html) where I: [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator"), Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"): [PartialOrd](../cmp/trait.PartialOrd.html "trait std::cmp::PartialOrd")<<I as [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator")>::[Item](../iter/trait.IntoIterator.html#associatedtype.Item "type std::iter::IntoIterator::Item")>, Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Determines if the elements of this [`Iterator`](../iter/trait.Iterator.html "trait std::iter::Iterator") are [lexicographically](../cmp/trait.Ord.html#lexicographical-comparison "trait std::cmp::Ord")
greater than or equal to those of another. [Read more](../iter/trait.Iterator.html#method.ge)

1.82.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#4070-4073)[§](#method.is_sorted)

#### fn [is\_sorted](../iter/trait.Iterator.html#method.is_sorted)(self) -> [bool](../primitive.bool.html) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"): [PartialOrd](../cmp/trait.PartialOrd.html "trait std::cmp::PartialOrd"),

Checks if the elements of this iterator are sorted. [Read more](../iter/trait.Iterator.html#method.is_sorted)

1.82.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#4096-4100)[§](#method.is_sorted_by)

#### fn [is\_sorted\_by](../iter/trait.Iterator.html#method.is_sorted_by)<F>(self, compare: F) -> [bool](../primitive.bool.html) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(&Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item"), &Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> [bool](../primitive.bool.html),

Checks if the elements of this iterator are sorted using the given comparator function. [Read more](../iter/trait.Iterator.html#method.is_sorted_by)

1.82.0 (const: [unstable](https://github.com/rust-lang/rust/issues/92476 "Tracking issue for const_iter")) · [Source](../../src/core/iter/traits/iterator.rs.html#4146-4150)[§](#method.is_sorted_by_key)

#### fn [is\_sorted\_by\_key](../iter/trait.Iterator.html#method.is_sorted_by_key)<F, K>(self, f: F) -> [bool](../primitive.bool.html) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")(Self::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")) -> K, K: [PartialOrd](../cmp/trait.PartialOrd.html "trait std::cmp::PartialOrd"),

Checks if the elements of this iterator are sorted using the given key extraction
function. [Read more](../iter/trait.Iterator.html#method.is_sorted_by_key)

1.0.0 · [Source](../../src/alloc/boxed.rs.html#2275)[§](#impl-Ord-for-Box%3CT,+A%3E)

### impl<T, A> [Ord](../cmp/trait.Ord.html "trait std::cmp::Ord") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where T: [Ord](../cmp/trait.Ord.html "trait std::cmp::Ord") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2277)[§](#method.cmp-1)

#### fn [cmp](../cmp/trait.Ord.html#tymethod.cmp)(&self, other: &[Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [Ordering](../cmp/enum.Ordering.html "enum std::cmp::Ordering")

This method returns an [`Ordering`](../cmp/enum.Ordering.html "enum std::cmp::Ordering") between `self` and `other`. [Read more](../cmp/trait.Ord.html#tymethod.cmp)

1.21.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../../src/core/cmp.rs.html#1097-1099)[§](#method.max-1)

#### fn [max](../cmp/trait.Ord.html#method.max)(self, other: Self) -> Self where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Compares and returns the maximum of two values. [Read more](../cmp/trait.Ord.html#method.max)

1.21.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../../src/core/cmp.rs.html#1136-1138)[§](#method.min-1)

#### fn [min](../cmp/trait.Ord.html#method.min)(self, other: Self) -> Self where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Compares and returns the minimum of two values. [Read more](../cmp/trait.Ord.html#method.min)

1.50.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../../src/core/cmp.rs.html#1162-1164)[§](#method.clamp)

#### fn [clamp](../cmp/trait.Ord.html#method.clamp)(self, min: Self, max: Self) -> Self where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Restrict a value to a certain interval. [Read more](../cmp/trait.Ord.html#method.clamp)

[Source](../../src/core/cmp.rs.html#1197-1200)[§](#method.clamp_to)

#### fn [clamp\_to](../cmp/trait.Ord.html#method.clamp_to)<R>(self, range: R) -> Self where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"), R: [ClampBounds](../cmp/trait.ClampBounds.html "trait std::cmp::ClampBounds")<Self>,

🔬This is a nightly-only experimental API. (`clamp_to` [#147781](https://github.com/rust-lang/rust/issues/147781))

Restrict a value to a certain range. [Read more](../cmp/trait.Ord.html#method.clamp_to)

1.0.0 · [Source](../../src/alloc/boxed.rs.html#2239)[§](#impl-PartialEq-for-Box%3CT,+A%3E)

### impl<T, A> [PartialEq](../cmp/trait.PartialEq.html "trait std::cmp::PartialEq") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where T: [PartialEq](../cmp/trait.PartialEq.html "trait std::cmp::PartialEq") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2241)[§](#method.eq-1)

#### fn [eq](../cmp/trait.PartialEq.html#tymethod.eq)(&self, other: &[Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [bool](../primitive.bool.html)

Equality operator `==`. [Read more](../cmp/trait.PartialEq.html#tymethod.eq)

[Source](../../src/alloc/boxed.rs.html#2245)[§](#method.ne-1)

#### fn [ne](../cmp/trait.PartialEq.html#method.ne)(&self, other: &[Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [bool](../primitive.bool.html)

Inequality operator `!=`. [Read more](../cmp/trait.PartialEq.html#method.ne)

1.0.0 · [Source](../../src/alloc/boxed.rs.html#2251)[§](#impl-PartialOrd-for-Box%3CT,+A%3E)

### impl<T, A> [PartialOrd](../cmp/trait.PartialOrd.html "trait std::cmp::PartialOrd") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where T: [PartialOrd](../cmp/trait.PartialOrd.html "trait std::cmp::PartialOrd") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2253)[§](#method.partial_cmp-1)

#### fn [partial\_cmp](../cmp/trait.PartialOrd.html#tymethod.partial_cmp)(&self, other: &[Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [Option](../option/enum.Option.html "enum std::option::Option")<[Ordering](../cmp/enum.Ordering.html "enum std::cmp::Ordering")>

This method returns an ordering between `self` and `other` values if one exists. [Read more](../cmp/trait.PartialOrd.html#tymethod.partial_cmp)

[Source](../../src/alloc/boxed.rs.html#2257)[§](#method.lt-1)

#### fn [lt](../cmp/trait.PartialOrd.html#method.lt)(&self, other: &[Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [bool](../primitive.bool.html)

Tests less than (for `self` and `other`) and is used by the `<` operator. [Read more](../cmp/trait.PartialOrd.html#method.lt)

[Source](../../src/alloc/boxed.rs.html#2261)[§](#method.le-1)

#### fn [le](../cmp/trait.PartialOrd.html#method.le)(&self, other: &[Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [bool](../primitive.bool.html)

Tests less than or equal to (for `self` and `other`) and is used by the
`<=` operator. [Read more](../cmp/trait.PartialOrd.html#method.le)

[Source](../../src/alloc/boxed.rs.html#2265)[§](#method.ge-1)

#### fn [ge](../cmp/trait.PartialOrd.html#method.ge)(&self, other: &[Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [bool](../primitive.bool.html)

Tests greater than or equal to (for `self` and `other`) and is used by
the `>=` operator. [Read more](../cmp/trait.PartialOrd.html#method.ge)

[Source](../../src/alloc/boxed.rs.html#2269)[§](#method.gt-1)

#### fn [gt](../cmp/trait.PartialOrd.html#method.gt)(&self, other: &[Box](struct.Box.html "struct std::boxed::Box")<T, A>) -> [bool](../primitive.bool.html)

Tests greater than (for `self` and `other`) and is used by the `>`
operator. [Read more](../cmp/trait.PartialOrd.html#method.gt)

[Source](../../src/alloc/boxed.rs.html#2465)[§](#impl-PinSafePointer-for-Box%3CT,+A%3E)

### impl<T, A> [PinSafePointer](../pin/trait.PinSafePointer.html "trait std::pin::PinSafePointer") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [StaticAllocator](../alloc/trait.StaticAllocator.html "trait std::alloc::StaticAllocator"), T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

1.0.0 · [Source](../../src/alloc/boxed.rs.html#2359)[§](#impl-Pointer-for-Box%3CT,+A%3E)

### impl<T, A> [Pointer](../fmt/trait.Pointer.html "trait std::fmt::Pointer") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"), T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/alloc/boxed.rs.html#2360)[§](#method.fmt-2)

#### fn [fmt](../fmt/trait.Pointer.html#tymethod.fmt)(&self, f: &mut [Formatter](../fmt/struct.Formatter.html "struct std::fmt::Formatter")<'\_>) -> [Result](../result/enum.Result.html "enum std::result::Result")<[()](../primitive.unit.html), [Error](../fmt/struct.Error.html "struct std::fmt::Error")>

Formats the value using the given formatter. [Read more](../fmt/trait.Pointer.html#tymethod.fmt)

1.0.0 · [Source](../../src/alloc/io/impls.rs.html#95)[§](#impl-Read-for-Box%3CR,+A%3E)

### impl<R, A> [Read](../io/trait.Read.html "trait std::io::Read") for [Box](struct.Box.html "struct std::boxed::Box")<R, A> where R: [Read](../io/trait.Read.html "trait std::io::Read") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/io/impls.rs.html#97)[§](#method.read)

#### fn [read](../io/trait.Read.html#method.read)(&mut self, buf: &mut [[u8](../primitive.u8.html)]) -> [Result](../result/enum.Result.html "enum std::result::Result")<[usize](../primitive.usize.html), [Error](../io/struct.Error.html "struct std::io::Error")>

Pull some bytes from this source into the specified buffer, returning
how many bytes were read. [Read more](../io/trait.Read.html#method.read)

[Source](../../src/alloc/io/impls.rs.html#102)[§](#method.read_buf)

#### fn [read\_buf](../io/trait.Read.html#method.read_buf)(&mut self, cursor: [BorrowedCursor](../io/struct.BorrowedCursor.html "struct std::io::BorrowedCursor")<'\_, [u8](../primitive.u8.html)>) -> [Result](../result/enum.Result.html "enum std::result::Result")<[()](../primitive.unit.html), [Error](../io/struct.Error.html "struct std::io::Error")>

🔬This is a nightly-only experimental API. (`read_buf` [#78485](https://github.com/rust-lang/rust/issues/78485))

Pull some bytes from this source into the specified buffer. [Read more](../io/trait.Read.html#method.read_buf)

[Source](../../src/alloc/io/impls.rs.html#107)[§](#method.read_vectored)

#### fn [read\_vectored](../io/trait.Read.html#method.read_vectored)(&mut self, bufs: &mut [[IoSliceMut](../io/struct.IoSliceMut.html "struct std::io::IoSliceMut")<'\_>]) -> [Result](../result/enum.Result.html "enum std::result::Result")<[usize](../primitive.usize.html), [Error](../io/struct.Error.html "struct std::io::Error")>

Like `read`, except that it reads into a slice of buffers. [Read more](../io/trait.Read.html#method.read_vectored)

[Source](../../src/alloc/io/impls.rs.html#112)[§](#method.is_read_vectored)

#### fn [is\_read\_vectored](../io/trait.Read.html#method.is_read_vectored)(&self) -> [bool](../primitive.bool.html)

🔬This is a nightly-only experimental API. (`can_vector` [#69941](https://github.com/rust-lang/rust/issues/69941))

Determines if this `Read`er has an efficient `read_vectored`
implementation. [Read more](../io/trait.Read.html#method.is_read_vectored)

[Source](../../src/alloc/io/impls.rs.html#117)[§](#method.read_to_end)

#### fn [read\_to\_end](../io/trait.Read.html#method.read_to_end)(&mut self, buf: &mut [Vec](../vec/struct.Vec.html "struct std::vec::Vec")<[u8](../primitive.u8.html)>) -> [Result](../result/enum.Result.html "enum std::result::Result")<[usize](../primitive.usize.html), [Error](../io/struct.Error.html "struct std::io::Error")>

Reads all bytes until EOF in this source, placing them into `buf`. [Read more](../io/trait.Read.html#method.read_to_end)

[Source](../../src/alloc/io/impls.rs.html#122)[§](#method.read_to_string)

#### fn [read\_to\_string](../io/trait.Read.html#method.read_to_string)(&mut self, buf: &mut [String](../string/struct.String.html "struct std::string::String")) -> [Result](../result/enum.Result.html "enum std::result::Result")<[usize](../primitive.usize.html), [Error](../io/struct.Error.html "struct std::io::Error")>

Reads all bytes until EOF in this source, appending them to `buf`. [Read more](../io/trait.Read.html#method.read_to_string)

[Source](../../src/alloc/io/impls.rs.html#127)[§](#method.read_exact)

#### fn [read\_exact](../io/trait.Read.html#method.read_exact)(&mut self, buf: &mut [[u8](../primitive.u8.html)]) -> [Result](../result/enum.Result.html "enum std::result::Result")<[()](../primitive.unit.html), [Error](../io/struct.Error.html "struct std::io::Error")>

Reads the exact number of bytes required to fill `buf`. [Read more](../io/trait.Read.html#method.read_exact)

[Source](../../src/alloc/io/impls.rs.html#132)[§](#method.read_buf_exact)

#### fn [read\_buf\_exact](../io/trait.Read.html#method.read_buf_exact)( &mut self, cursor: [BorrowedCursor](../io/struct.BorrowedCursor.html "struct std::io::BorrowedCursor")<'\_, [u8](../primitive.u8.html)>, ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[()](../primitive.unit.html), [Error](../io/struct.Error.html "struct std::io::Error")>

🔬This is a nightly-only experimental API. (`read_buf` [#78485](https://github.com/rust-lang/rust/issues/78485))

Reads the exact number of bytes required to fill `cursor`. [Read more](../io/trait.Read.html#method.read_buf_exact)

1.0.0 · [Source](../../src/alloc/io/read.rs.html#473-475)[§](#method.by_ref-1)

#### fn [by\_ref](../io/trait.Read.html#method.by_ref)(&mut self) -> &mut Self where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Creates a “by reference” adapter for this instance of `Read`. [Read more](../io/trait.Read.html#method.by_ref)

1.0.0 · [Source](../../src/alloc/io/read.rs.html#523-525)[§](#method.bytes)

#### fn [bytes](../io/trait.Read.html#method.bytes)(self) -> [Bytes](../io/struct.Bytes.html "struct std::io::Bytes")<Self> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Transforms this `Read` instance to an [`Iterator`](../iter/trait.Iterator.html "trait std::iter::Iterator") over its bytes. [Read more](../io/trait.Read.html#method.bytes)

1.0.0 · [Source](../../src/alloc/io/read.rs.html#559-561)[§](#method.chain-1)

#### fn [chain](../io/trait.Read.html#method.chain)<R>(self, next: R) -> [Chain](../io/struct.Chain.html "struct std::io::Chain")<Self, R> [ⓘ](#) where R: [Read](../io/trait.Read.html "trait std::io::Read"), Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Creates an adapter which will chain this stream with another. [Read more](../io/trait.Read.html#method.chain)

1.0.0 · [Source](../../src/alloc/io/read.rs.html#597-599)[§](#method.take-2)

#### fn [take](../io/trait.Read.html#method.take)(self, limit: [u64](../primitive.u64.html)) -> [Take](../io/struct.Take.html "struct std::io::Take")<Self> [ⓘ](#) where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Creates an adapter which will read at most `limit` bytes from it. [Read more](../io/trait.Read.html#method.take)

[Source](../../src/alloc/io/read.rs.html#634-636)[§](#method.read_array)

#### fn [read\_array](../io/trait.Read.html#method.read_array)<const N: [usize](../primitive.usize.html)>(&mut self) -> [Result](../result/enum.Result.html "enum std::result::Result")<[[u8](../primitive.u8.html); [N](../primitive.array.html)], [Error](../io/struct.Error.html "struct std::io::Error")> where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

🔬This is a nightly-only experimental API. (`read_array` [#148848](https://github.com/rust-lang/rust/issues/148848))

Read and return a fixed array of bytes from this source. [Read more](../io/trait.Read.html#method.read_array)

[Source](../../src/alloc/io/read.rs.html#675-677)[§](#method.read_le)

#### fn [read\_le](../io/trait.Read.html#method.read_le)<T>(&mut self) -> [Result](../result/enum.Result.html "enum std::result::Result")<T, [Error](../io/struct.Error.html "struct std::io::Error")> where T: FromEndianBytes, Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

🔬This is a nightly-only experimental API. (`read_le` [#156984](https://github.com/rust-lang/rust/issues/156984))

Read and return a type (e.g. an integer) in little-endian order. [Read more](../io/trait.Read.html#method.read_le)

[Source](../../src/alloc/io/read.rs.html#710-712)[§](#method.read_be)

#### fn [read\_be](../io/trait.Read.html#method.read_be)<T>(&mut self) -> [Result](../result/enum.Result.html "enum std::result::Result")<T, [Error](../io/struct.Error.html "struct std::io::Error")> where T: FromEndianBytes, Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

🔬This is a nightly-only experimental API. (`read_le` [#156984](https://github.com/rust-lang/rust/issues/156984))

Read and return a type (e.g. an integer) in big-endian order. [Read more](../io/trait.Read.html#method.read_be)

[Source](../../src/alloc/boxed.rs.html#2627)[§](#impl-Rng-for-Box%3CR,+A%3E)

### impl<R, A> [Rng](../random/trait.Rng.html "trait std::random::Rng") for [Box](struct.Box.html "struct std::boxed::Box")<R, A> where R: [Rng](../random/trait.Rng.html "trait std::random::Rng") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed.rs.html#2629)[§](#method.fill_bytes)

#### fn [fill\_bytes](../random/trait.Rng.html#tymethod.fill_bytes)(&mut self, bytes: &mut [[u8](../primitive.u8.html)])

🔬This is a nightly-only experimental API. (`random` [#130703](https://github.com/rust-lang/rust/issues/130703))

Fills `bytes` with random bytes. [Read more](../random/trait.Rng.html#tymethod.fill_bytes)

1.0.0 · [Source](../../src/alloc/io/impls.rs.html#188)[§](#impl-Seek-for-Box%3CS,+A%3E)

### impl<S, A> [Seek](../io/trait.Seek.html "trait std::io::Seek") for [Box](struct.Box.html "struct std::boxed::Box")<S, A> where S: [Seek](../io/trait.Seek.html "trait std::io::Seek") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/io/impls.rs.html#190)[§](#method.seek)

#### fn [seek](../io/trait.Seek.html#tymethod.seek)(&mut self, pos: [SeekFrom](../io/enum.SeekFrom.html "enum std::io::SeekFrom")) -> [Result](../result/enum.Result.html "enum std::result::Result")<[u64](../primitive.u64.html), [Error](../io/struct.Error.html "struct std::io::Error")>

Seek to an offset, in bytes, in a stream. [Read more](../io/trait.Seek.html#tymethod.seek)

[Source](../../src/alloc/io/impls.rs.html#195)[§](#method.rewind)

#### fn [rewind](../io/trait.Seek.html#method.rewind)(&mut self) -> [Result](../result/enum.Result.html "enum std::result::Result")<[()](../primitive.unit.html), [Error](../io/struct.Error.html "struct std::io::Error")>

Rewind to the beginning of a stream. [Read more](../io/trait.Seek.html#method.rewind)

[Source](../../src/alloc/io/impls.rs.html#200)[§](#method.stream_len)

#### fn [stream\_len](../io/trait.Seek.html#method.stream_len)(&mut self) -> [Result](../result/enum.Result.html "enum std::result::Result")<[u64](../primitive.u64.html), [Error](../io/struct.Error.html "struct std::io::Error")>

🔬This is a nightly-only experimental API. (`seek_stream_len` [#59359](https://github.com/rust-lang/rust/issues/59359))

Returns the length of this stream (in bytes). [Read more](../io/trait.Seek.html#method.stream_len)

[Source](../../src/alloc/io/impls.rs.html#205)[§](#method.stream_position)

#### fn [stream\_position](../io/trait.Seek.html#method.stream_position)(&mut self) -> [Result](../result/enum.Result.html "enum std::result::Result")<[u64](../primitive.u64.html), [Error](../io/struct.Error.html "struct std::io::Error")>

Returns the current seek position from the start of the stream. [Read more](../io/trait.Seek.html#method.stream_position)

[Source](../../src/alloc/io/impls.rs.html#210)[§](#method.seek_relative)

#### fn [seek\_relative](../io/trait.Seek.html#method.seek_relative)(&mut self, offset: [i64](../primitive.i64.html)) -> [Result](../result/enum.Result.html "enum std::result::Result")<[()](../primitive.unit.html), [Error](../io/struct.Error.html "struct std::io::Error")>

Seeks relative to the current position. [Read more](../io/trait.Seek.html#method.seek_relative)

1.43.0 · [Source](../../src/alloc/boxed/convert.rs.html#260)[§](#impl-TryFrom%3CBox%3C%5BT%5D,+A%3E%3E-for-Box%3C%5BT;+N%5D,+A%3E)

### impl<T, const N: [usize](../primitive.usize.html), A> [TryFrom](../convert/trait.TryFrom.html "trait std::convert::TryFrom")<[Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A>> for [Box](struct.Box.html "struct std::boxed::Box")<[[T; N]](../primitive.array.html), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed/convert.rs.html#272)[§](#method.try_from)

#### fn [try\_from](../convert/trait.TryFrom.html#tymethod.try_from)( boxed\_slice: [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A>, ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<[[T; N]](../primitive.array.html), A>, <[Box](struct.Box.html "struct std::boxed::Box")<[[T; N]](../primitive.array.html), A> as [TryFrom](../convert/trait.TryFrom.html "trait std::convert::TryFrom")<[Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A>>>::[Error](../convert/trait.TryFrom.html#associatedtype.Error "type std::convert::TryFrom::Error")>

Attempts to convert a `Box<[T]>` into a `Box<[T; N]>`.

The conversion occurs in-place and does not require a
new memory allocation.

##### [§](#errors-1)Errors

Returns the old `Box<[T]>` in the `Err` variant if
`boxed_slice.len()` does not equal `N`.

[Source](../../src/alloc/boxed/convert.rs.html#261)[§](#associatedtype.Error)

#### type [Error](../convert/trait.TryFrom.html#associatedtype.Error) = [Box](struct.Box.html "struct std::boxed::Box")<[[T]](../primitive.slice.html), A>

The type returned in the event of a conversion error.

1.66.0 · [Source](../../src/alloc/boxed/convert.rs.html#284)[§](#impl-TryFrom%3CVec%3CT,+A%3E%3E-for-Box%3C%5BT;+N%5D,+A%3E)

### impl<T, const N: [usize](../primitive.usize.html), A> [TryFrom](../convert/trait.TryFrom.html "trait std::convert::TryFrom")<[Vec](../vec/struct.Vec.html "struct std::vec::Vec")<T, A>> for [Box](struct.Box.html "struct std::boxed::Box")<[[T; N]](../primitive.array.html), A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/boxed/convert.rs.html#305)[§](#method.try_from-1)

#### fn [try\_from](../convert/trait.TryFrom.html#tymethod.try_from)( vec: [Vec](../vec/struct.Vec.html "struct std::vec::Vec")<T, A>, ) -> [Result](../result/enum.Result.html "enum std::result::Result")<[Box](struct.Box.html "struct std::boxed::Box")<[[T; N]](../primitive.array.html), A>, <[Box](struct.Box.html "struct std::boxed::Box")<[[T; N]](../primitive.array.html), A> as [TryFrom](../convert/trait.TryFrom.html "trait std::convert::TryFrom")<[Vec](../vec/struct.Vec.html "struct std::vec::Vec")<T, A>>>::[Error](../convert/trait.TryFrom.html#associatedtype.Error "type std::convert::TryFrom::Error")>

Attempts to convert a `Vec<T>` into a `Box<[T; N]>`.

Like [`Vec::into_boxed_slice`](../vec/struct.Vec.html#method.into_boxed_slice "method std::vec::Vec::into_boxed_slice"), this is in-place if `vec.capacity() == N`,
but will require a reallocation otherwise.

##### [§](#errors-2)Errors

Returns the original `Vec<T>` in the `Err` variant if
`boxed_slice.len()` does not equal `N`.

##### [§](#examples-74)Examples

This can be used with [`vec!`](../macro.vec.html "macro std::vec") to create an array on the heap:

```
let state: Box<[f32; 100]> = vec![1.0; 100].try_into().unwrap();
assert_eq!(state.len(), 100);
```

[Source](../../src/alloc/boxed/convert.rs.html#285)[§](#associatedtype.Error-1)

#### type [Error](../convert/trait.TryFrom.html#associatedtype.Error) = [Vec](../vec/struct.Vec.html "struct std::vec::Vec")<T, A>

The type returned in the event of a conversion error.

1.33.0 · [Source](../../src/alloc/boxed.rs.html#2524)[§](#impl-Unpin-for-Box%3CT,+A%3E)

### impl<T, A> [Unpin](../marker/trait.Unpin.html "trait std::marker::Unpin") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"), T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

1.0.0 · [Source](../../src/alloc/io/impls.rs.html#151)[§](#impl-Write-for-Box%3CW,+A%3E)

### impl<W, A> [Write](../io/trait.Write.html "trait std::io::Write") for [Box](struct.Box.html "struct std::boxed::Box")<W, A> where W: [Write](../io/trait.Write.html "trait std::io::Write") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), A: [Allocator](../alloc/trait.Allocator.html "trait std::alloc::Allocator"),

[Source](../../src/alloc/io/impls.rs.html#153)[§](#method.write-2)

#### fn [write](../io/trait.Write.html#tymethod.write)(&mut self, buf: &[[u8](../primitive.u8.html)]) -> [Result](../result/enum.Result.html "enum std::result::Result")<[usize](../primitive.usize.html), [Error](../io/struct.Error.html "struct std::io::Error")>

Writes a buffer into this writer, returning how many bytes were written. [Read more](../io/trait.Write.html#tymethod.write)

[Source](../../src/alloc/io/impls.rs.html#158)[§](#method.write_vectored)

#### fn [write\_vectored](../io/trait.Write.html#method.write_vectored)(&mut self, bufs: &[[IoSlice](../io/struct.IoSlice.html "struct std::io::IoSlice")<'\_>]) -> [Result](../result/enum.Result.html "enum std::result::Result")<[usize](../primitive.usize.html), [Error](../io/struct.Error.html "struct std::io::Error")>

Like [`write`](../io/trait.Write.html#tymethod.write "method std::io::Write::write"), except that it writes from a slice of buffers. [Read more](../io/trait.Write.html#method.write_vectored)

[Source](../../src/alloc/io/impls.rs.html#163)[§](#method.is_write_vectored)

#### fn [is\_write\_vectored](../io/trait.Write.html#method.is_write_vectored)(&self) -> [bool](../primitive.bool.html)

🔬This is a nightly-only experimental API. (`can_vector` [#69941](https://github.com/rust-lang/rust/issues/69941))

Determines if this `Write`r has an efficient [`write_vectored`](../io/trait.Write.html#method.write_vectored "method std::io::Write::write_vectored")
implementation. [Read more](../io/trait.Write.html#method.is_write_vectored)

[Source](../../src/alloc/io/impls.rs.html#168)[§](#method.flush)

#### fn [flush](../io/trait.Write.html#tymethod.flush)(&mut self) -> [Result](../result/enum.Result.html "enum std::result::Result")<[()](../primitive.unit.html), [Error](../io/struct.Error.html "struct std::io::Error")>

Flushes this output stream, ensuring that all intermediately buffered
contents reach their destination. [Read more](../io/trait.Write.html#tymethod.flush)

[Source](../../src/alloc/io/impls.rs.html#173)[§](#method.write_all)

#### fn [write\_all](../io/trait.Write.html#method.write_all)(&mut self, buf: &[[u8](../primitive.u8.html)]) -> [Result](../result/enum.Result.html "enum std::result::Result")<[()](../primitive.unit.html), [Error](../io/struct.Error.html "struct std::io::Error")>

Attempts to write an entire buffer into this writer. [Read more](../io/trait.Write.html#method.write_all)

[Source](../../src/alloc/io/impls.rs.html#178)[§](#method.write_all_vectored)

#### fn [write\_all\_vectored](../io/trait.Write.html#method.write_all_vectored)(&mut self, bufs: &mut [[IoSlice](../io/struct.IoSlice.html "struct std::io::IoSlice")<'\_>]) -> [Result](../result/enum.Result.html "enum std::result::Result")<[()](../primitive.unit.html), [Error](../io/struct.Error.html "struct std::io::Error")>

🔬This is a nightly-only experimental API. (`write_all_vectored` [#70436](https://github.com/rust-lang/rust/issues/70436))

Attempts to write multiple buffers into this writer. [Read more](../io/trait.Write.html#method.write_all_vectored)

[Source](../../src/alloc/io/impls.rs.html#183)[§](#method.write_fmt)

#### fn [write\_fmt](../io/trait.Write.html#method.write_fmt)(&mut self, fmt: [Arguments](../fmt/struct.Arguments.html "struct std::fmt::Arguments")<'\_>) -> [Result](../result/enum.Result.html "enum std::result::Result")<[()](../primitive.unit.html), [Error](../io/struct.Error.html "struct std::io::Error")>

Writes a formatted string into this writer, returning any error
encountered. [Read more](../io/trait.Write.html#method.write_fmt)

1.0.0 · [Source](../../src/core/io/write.rs.html#361-363)[§](#method.by_ref-2)

#### fn [by\_ref](../io/trait.Write.html#method.by_ref)(&mut self) -> &mut Self where Self: [Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Creates a “by reference” adapter for this instance of `Write`. [Read more](../io/trait.Write.html#method.by_ref)

Auto Trait Implementations[§](#synthetic-implementations)
---------------------------------------------------------

[§](#impl-Freeze-for-Box%3CT,+A%3E)

### impl<T, A> [Freeze](../marker/trait.Freeze.html "trait std::marker::Freeze") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [Freeze](../marker/trait.Freeze.html "trait std::marker::Freeze"), T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[§](#impl-RefUnwindSafe-for-Box%3CT,+A%3E)

### impl<T, A> [RefUnwindSafe](../panic/trait.RefUnwindSafe.html "trait std::panic::RefUnwindSafe") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [RefUnwindSafe](../panic/trait.RefUnwindSafe.html "trait std::panic::RefUnwindSafe"), T: [RefUnwindSafe](../panic/trait.RefUnwindSafe.html "trait std::panic::RefUnwindSafe") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[§](#impl-Send-for-Box%3CT,+A%3E)

### impl<T, A> [Send](../marker/trait.Send.html "trait std::marker::Send") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [Send](../marker/trait.Send.html "trait std::marker::Send"), T: [Send](../marker/trait.Send.html "trait std::marker::Send") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[§](#impl-Sync-for-Box%3CT,+A%3E)

### impl<T, A> [Sync](../marker/trait.Sync.html "trait std::marker::Sync") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [Sync](../marker/trait.Sync.html "trait std::marker::Sync"), T: [Sync](../marker/trait.Sync.html "trait std::marker::Sync") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[§](#impl-UnsafeUnpin-for-Box%3CT,+A%3E)

### impl<T, A> [UnsafeUnpin](../marker/trait.UnsafeUnpin.html "trait std::marker::UnsafeUnpin") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [UnsafeUnpin](../marker/trait.UnsafeUnpin.html "trait std::marker::UnsafeUnpin"), T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[§](#impl-UnwindSafe-for-Box%3CT,+A%3E)

### impl<T, A> [UnwindSafe](../panic/trait.UnwindSafe.html "trait std::panic::UnwindSafe") for [Box](struct.Box.html "struct std::boxed::Box")<T, A> where A: [UnwindSafe](../panic/trait.UnwindSafe.html "trait std::panic::UnwindSafe"), T: [UnwindSafe](../panic/trait.UnwindSafe.html "trait std::panic::UnwindSafe") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

Blanket Implementations[§](#blanket-implementations)
----------------------------------------------------

[Source](../../src/core/any.rs.html#141)[§](#impl-Any-for-T)

### impl<T> [Any](../any/trait.Any.html "trait std::any::Any") for T where T: 'static + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/core/any.rs.html#142)[§](#method.type_id)

#### fn [type\_id](../any/trait.Any.html#tymethod.type_id)(&self) -> [TypeId](../any/struct.TypeId.html "struct std::any::TypeId")

Gets the `TypeId` of `self`. [Read more](../any/trait.Any.html#tymethod.type_id)

[Source](../../src/core/borrow.rs.html#212)[§](#impl-Borrow%3CT%3E-for-T)

### impl<T> [Borrow](../borrow/trait.Borrow.html "trait std::borrow::Borrow")<T> for T where T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/core/borrow.rs.html#214)[§](#method.borrow-1)

#### fn [borrow](../borrow/trait.Borrow.html#tymethod.borrow)(&self) -> [&T](../primitive.reference.html)

Immutably borrows from an owned value. [Read more](../borrow/trait.Borrow.html#tymethod.borrow)

[Source](../../src/core/borrow.rs.html#221)[§](#impl-BorrowMut%3CT%3E-for-T)

### impl<T> [BorrowMut](../borrow/trait.BorrowMut.html "trait std::borrow::BorrowMut")<T> for T where T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/core/borrow.rs.html#222)[§](#method.borrow_mut-1)

#### fn [borrow\_mut](../borrow/trait.BorrowMut.html#tymethod.borrow_mut)(&mut self) -> [&mut T](../primitive.reference.html)

Mutably borrows from an owned value. [Read more](../borrow/trait.BorrowMut.html#tymethod.borrow_mut)

[Source](../../src/core/clone.rs.html#648)[§](#impl-CloneToUninit-for-T)

### impl<T> [CloneToUninit](../clone/trait.CloneToUninit.html "trait std::clone::CloneToUninit") for T where T: [Clone](../clone/trait.Clone.html "trait std::clone::Clone"),

[Source](../../src/core/clone.rs.html#650)[§](#method.clone_to_uninit)

#### unsafe fn [clone\_to\_uninit](../clone/trait.CloneToUninit.html#tymethod.clone_to_uninit)(&self, dest: [\*mut](../primitive.pointer.html) [u8](../primitive.u8.html))

🔬This is a nightly-only experimental API. (`clone_to_uninit` [#126799](https://github.com/rust-lang/rust/issues/126799))

Performs copy-assignment from `self` to `dest`. [Read more](../clone/trait.CloneToUninit.html#tymethod.clone_to_uninit)

[Source](../../src/core/convert/mod.rs.html#787)[§](#impl-From%3CT%3E-for-T)

### impl<T> [From](../convert/trait.From.html "trait std::convert::From")<T> for T

[Source](../../src/core/convert/mod.rs.html#790)[§](#method.from-41)

#### fn [from](../convert/trait.From.html#tymethod.from)(t: T) -> T

Returns the argument unchanged.

[Source](../../src/core/convert/mod.rs.html#769-771)[§](#impl-Into%3CU%3E-for-T)

### impl<T, U> [Into](../convert/trait.Into.html "trait std::convert::Into")<U> for T where U: [From](../convert/trait.From.html "trait std::convert::From")<T>,

[Source](../../src/core/convert/mod.rs.html#779)[§](#method.into)

#### fn [into](../convert/trait.Into.html#tymethod.into)(self) -> U

Calls `U::from(self)`.

That is, this conversion is whatever the implementation of
`From<T> for U` chooses to do.

[Source](../../src/core/async_iter/async_iter.rs.html#157)[§](#impl-IntoAsyncIterator-for-I)

### impl<I> [IntoAsyncIterator](../async_iter/trait.IntoAsyncIterator.html "trait std::async_iter::IntoAsyncIterator") for I where I: [AsyncIterator](../async_iter/trait.AsyncIterator.html "trait std::async_iter::AsyncIterator"),

[Source](../../src/core/async_iter/async_iter.rs.html#158)[§](#associatedtype.Item-8)

#### type [Item](../async_iter/trait.IntoAsyncIterator.html#associatedtype.Item) = <I as [AsyncIterator](../async_iter/trait.AsyncIterator.html "trait std::async_iter::AsyncIterator")>::[Item](../async_iter/trait.AsyncIterator.html#associatedtype.Item "type std::async_iter::AsyncIterator::Item")

🔬This is a nightly-only experimental API. (`async_iterator` [#79024](https://github.com/rust-lang/rust/issues/79024))

The type of the item yielded by the iterator

[Source](../../src/core/async_iter/async_iter.rs.html#159)[§](#associatedtype.IntoAsyncIter)

#### type [IntoAsyncIter](../async_iter/trait.IntoAsyncIterator.html#associatedtype.IntoAsyncIter) = I

🔬This is a nightly-only experimental API. (`async_iterator` [#79024](https://github.com/rust-lang/rust/issues/79024))

The type of the resulting iterator

[Source](../../src/core/async_iter/async_iter.rs.html#161)[§](#method.into_async_iter)

#### fn [into\_async\_iter](../async_iter/trait.IntoAsyncIterator.html#tymethod.into_async_iter)(self) -> <I as [IntoAsyncIterator](../async_iter/trait.IntoAsyncIterator.html "trait std::async_iter::IntoAsyncIterator")>::[IntoAsyncIter](../async_iter/trait.IntoAsyncIterator.html#associatedtype.IntoAsyncIter "type std::async_iter::IntoAsyncIterator::IntoAsyncIter")

🔬This is a nightly-only experimental API. (`async_iterator` [#79024](https://github.com/rust-lang/rust/issues/79024))

Converts `self` into an async iterator

[Source](../../src/core/future/into_future.rs.html#138)[§](#impl-IntoFuture-for-F)

### impl<F> [IntoFuture](../future/trait.IntoFuture.html "trait std::future::IntoFuture") for F where F: [Future](../future/trait.Future.html "trait std::future::Future"),

[Source](../../src/core/future/into_future.rs.html#139)[§](#associatedtype.Output-3)

#### type [Output](../future/trait.IntoFuture.html#associatedtype.Output) = <F as [Future](../future/trait.Future.html "trait std::future::Future")>::[Output](../future/trait.Future.html#associatedtype.Output "type std::future::Future::Output")

The output that the future will produce on completion.

[Source](../../src/core/future/into_future.rs.html#140)[§](#associatedtype.IntoFuture)

#### type [IntoFuture](../future/trait.IntoFuture.html#associatedtype.IntoFuture) = F

Which kind of future are we turning this into?

[Source](../../src/core/future/into_future.rs.html#142)[§](#method.into_future)

#### fn [into\_future](../future/trait.IntoFuture.html#tymethod.into_future)(self) -> <F as [IntoFuture](../future/trait.IntoFuture.html "trait std::future::IntoFuture")>::[IntoFuture](../future/trait.IntoFuture.html#associatedtype.IntoFuture "type std::future::IntoFuture::IntoFuture")

Creates a future from a value. [Read more](../future/trait.IntoFuture.html#tymethod.into_future)

[Source](../../src/core/iter/traits/collect.rs.html#317)[§](#impl-IntoIterator-for-I)

### impl<I> [IntoIterator](../iter/trait.IntoIterator.html "trait std::iter::IntoIterator") for I where I: [Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator"),

[Source](../../src/core/iter/traits/collect.rs.html#318)[§](#associatedtype.Item-9)

#### type [Item](../iter/trait.IntoIterator.html#associatedtype.Item) = <I as [Iterator](../iter/trait.Iterator.html "trait std::iter::Iterator")>::[Item](../iter/trait.Iterator.html#associatedtype.Item "type std::iter::Iterator::Item")

The type of the elements being iterated over.

[Source](../../src/core/iter/traits/collect.rs.html#319)[§](#associatedtype.IntoIter-6)

#### type [IntoIter](../iter/trait.IntoIterator.html#associatedtype.IntoIter) = I

Which kind of iterator are we turning this into?

[Source](../../src/core/iter/traits/collect.rs.html#322)[§](#method.into_iter-6)

#### fn [into\_iter](../iter/trait.IntoIterator.html#tymethod.into_iter)(self) -> I

Creates an iterator from a value. [Read more](../iter/trait.IntoIterator.html#tymethod.into_iter)

[Source](../../src/core/str/pattern.rs.html#943-945)[§](#impl-Pattern-for-F)

### impl<F> [Pattern](../str/pattern/trait.Pattern.html "trait std::str::pattern::Pattern") for F where F: [FnMut](../ops/trait.FnMut.html "trait std::ops::FnMut")([char](../primitive.char.html)) -> [bool](../primitive.bool.html),

[Source](../../src/core/str/pattern.rs.html#947)[§](#associatedtype.Searcher)

#### type [Searcher](../str/pattern/trait.Pattern.html#associatedtype.Searcher)<'a> = [CharPredicateSearcher](../str/pattern/struct.CharPredicateSearcher.html "struct std::str::pattern::CharPredicateSearcher")<'a, F>

🔬This is a nightly-only experimental API. (`pattern` [#27721](https://github.com/rust-lang/rust/issues/27721))

Associated searcher for this pattern

[Source](../../src/core/str/pattern.rs.html#947)[§](#method.into_searcher)

#### fn [into\_searcher](../str/pattern/trait.Pattern.html#tymethod.into_searcher)<'a>(self, haystack: &'a [str](../primitive.str.html)) -> [CharPredicateSearcher](../str/pattern/struct.CharPredicateSearcher.html "struct std::str::pattern::CharPredicateSearcher")<'a, F>

🔬This is a nightly-only experimental API. (`pattern` [#27721](https://github.com/rust-lang/rust/issues/27721))

Constructs the associated searcher from
`self` and the `haystack` to search in.

[Source](../../src/core/str/pattern.rs.html#947)[§](#method.is_contained_in)

#### fn [is\_contained\_in](../str/pattern/trait.Pattern.html#method.is_contained_in)<'a>(self, haystack: &'a [str](../primitive.str.html)) -> [bool](../primitive.bool.html)

🔬This is a nightly-only experimental API. (`pattern` [#27721](https://github.com/rust-lang/rust/issues/27721))

Checks whether the pattern matches anywhere in the haystack

[Source](../../src/core/str/pattern.rs.html#947)[§](#method.is_prefix_of)

#### fn [is\_prefix\_of](../str/pattern/trait.Pattern.html#method.is_prefix_of)<'a>(self, haystack: &'a [str](../primitive.str.html)) -> [bool](../primitive.bool.html)

🔬This is a nightly-only experimental API. (`pattern` [#27721](https://github.com/rust-lang/rust/issues/27721))

Checks whether the pattern matches at the front of the haystack

[Source](../../src/core/str/pattern.rs.html#947)[§](#method.strip_prefix_of)

#### fn [strip\_prefix\_of](../str/pattern/trait.Pattern.html#method.strip_prefix_of)<'a>(self, haystack: &'a [str](../primitive.str.html)) -> [Option](../option/enum.Option.html "enum std::option::Option")<&'a [str](../primitive.str.html)>

🔬This is a nightly-only experimental API. (`pattern` [#27721](https://github.com/rust-lang/rust/issues/27721))

Removes the pattern from the front of haystack, if it matches.

[Source](../../src/core/str/pattern.rs.html#947)[§](#method.is_suffix_of)

#### fn [is\_suffix\_of](../str/pattern/trait.Pattern.html#method.is_suffix_of)<'a>(self, haystack: &'a [str](../primitive.str.html)) -> [bool](../primitive.bool.html) where [CharPredicateSearcher](../str/pattern/struct.CharPredicateSearcher.html "struct std::str::pattern::CharPredicateSearcher")<'a, F>: [ReverseSearcher](../str/pattern/trait.ReverseSearcher.html "trait std::str::pattern::ReverseSearcher")<'a>,

🔬This is a nightly-only experimental API. (`pattern` [#27721](https://github.com/rust-lang/rust/issues/27721))

Checks whether the pattern matches at the back of the haystack

[Source](../../src/core/str/pattern.rs.html#947)[§](#method.strip_suffix_of)

#### fn [strip\_suffix\_of](../str/pattern/trait.Pattern.html#method.strip_suffix_of)<'a>(self, haystack: &'a [str](../primitive.str.html)) -> [Option](../option/enum.Option.html "enum std::option::Option")<&'a [str](../primitive.str.html)> where [CharPredicateSearcher](../str/pattern/struct.CharPredicateSearcher.html "struct std::str::pattern::CharPredicateSearcher")<'a, F>: [ReverseSearcher](../str/pattern/trait.ReverseSearcher.html "trait std::str::pattern::ReverseSearcher")<'a>,

🔬This is a nightly-only experimental API. (`pattern` [#27721](https://github.com/rust-lang/rust/issues/27721))

Removes the pattern from the back of haystack, if it matches.

[Source](../../src/core/str/pattern.rs.html#165)[§](#method.as_utf8_pattern)

#### fn [as\_utf8\_pattern](../str/pattern/trait.Pattern.html#method.as_utf8_pattern)(&self) -> [Option](../option/enum.Option.html "enum std::option::Option")<[Utf8Pattern](../str/pattern/enum.Utf8Pattern.html "enum std::str::pattern::Utf8Pattern")<'\_>>

🔬This is a nightly-only experimental API. (`pattern` [#27721](https://github.com/rust-lang/rust/issues/27721))

Returns the pattern as UTF-8 if possible.

[Source](../../src/core/ops/deref.rs.html#380-382)[§](#impl-Receiver-for-P)

### impl<P, T> [Receiver](../ops/trait.Receiver.html "trait std::ops::Receiver") for P where P: [Deref](../ops/trait.Deref.html "trait std::ops::Deref")<Target = T> + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"), T: ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/core/ops/deref.rs.html#384)[§](#associatedtype.Target-1)

#### type [Target](../ops/trait.Receiver.html#associatedtype.Target) = T

🔬This is a nightly-only experimental API. (`arbitrary_self_types` [#44874](https://github.com/rust-lang/rust/issues/44874))

The target type on which the method may be called.

[Source](../../src/alloc/borrow.rs.html#72-74)[§](#impl-ToOwned-for-T)

### impl<T> [ToOwned](../borrow/trait.ToOwned.html "trait std::borrow::ToOwned") for T where T: [Clone](../clone/trait.Clone.html "trait std::clone::Clone"),

[Source](../../src/alloc/borrow.rs.html#76)[§](#associatedtype.Owned)

#### type [Owned](../borrow/trait.ToOwned.html#associatedtype.Owned) = T

The resulting type after obtaining ownership.

[Source](../../src/alloc/borrow.rs.html#77)[§](#method.to_owned)

#### fn [to\_owned](../borrow/trait.ToOwned.html#tymethod.to_owned)(&self) -> T

Creates owned data from borrowed data, usually by cloning. [Read more](../borrow/trait.ToOwned.html#tymethod.to_owned)

[Source](../../src/alloc/borrow.rs.html#81)[§](#method.clone_into)

#### fn [clone\_into](../borrow/trait.ToOwned.html#method.clone_into)(&self, target: [&mut T](../primitive.reference.html))

Uses borrowed data to replace owned data, usually by cloning. [Read more](../borrow/trait.ToOwned.html#method.clone_into)

[Source](../../src/alloc/string.rs.html#2967)[§](#impl-ToString-for-T)

### impl<T> [ToString](../string/trait.ToString.html "trait std::string::ToString") for T where T: [Display](../fmt/trait.Display.html "trait std::fmt::Display") + ?[Sized](../marker/trait.Sized.html "trait std::marker::Sized"),

[Source](../../src/alloc/string.rs.html#2969)[§](#method.to_string)

#### fn [to\_string](../string/trait.ToString.html#tymethod.to_string)(&self) -> [String](../string/struct.String.html "struct std::string::String")

Converts the given value to a `String`. [Read more](../string/trait.ToString.html#tymethod.to_string)

[Source](../../src/core/convert/mod.rs.html#814-816)[§](#impl-TryFrom%3CU%3E-for-T)

### impl<T, U> [TryFrom](../convert/trait.TryFrom.html "trait std::convert::TryFrom")<U> for T where U: [Into](../convert/trait.Into.html "trait std::convert::Into")<T>,

[Source](../../src/core/convert/mod.rs.html#818)[§](#associatedtype.Error-2)

#### type [Error](../convert/trait.TryFrom.html#associatedtype.Error) = [!](../primitive.never.html)

The type returned in the event of a conversion error.

[Source](../../src/core/convert/mod.rs.html#821)[§](#method.try_from-2)

#### fn [try\_from](../convert/trait.TryFrom.html#tymethod.try_from)(value: U) -> [Result](../result/enum.Result.html "enum std::result::Result")<T, [!](../primitive.never.html)>

Performs the conversion.

[Source](../../src/core/convert/mod.rs.html#798-800)[§](#impl-TryInto%3CU%3E-for-T)

### impl<T, U> [TryInto](../convert/trait.TryInto.html "trait std::convert::TryInto")<U> for T where U: [TryFrom](../convert/trait.TryFrom.html "trait std::convert::TryFrom")<T>,

[Source](../../src/core/convert/mod.rs.html#802)[§](#associatedtype.Error-3)

#### type [Error](../convert/trait.TryInto.html#associatedtype.Error) = <U as [TryFrom](../convert/trait.TryFrom.html "trait std::convert::TryFrom")<T>>::[Error](../convert/trait.TryFrom.html#associatedtype.Error "type std::convert::TryFrom::Error")

The type returned in the event of a conversion error.

[Source](../../src/core/convert/mod.rs.html#805)[§](#method.try_into)

#### fn [try\_into](../convert/trait.TryInto.html#tymethod.try_into)(self) -> [Result](../result/enum.Result.html "enum std::result::Result")<U, <U as [TryFrom](../convert/trait.TryFrom.html "trait std::convert::TryFrom")<T>>::[Error](../convert/trait.TryFrom.html#associatedtype.Error "type std::convert::TryFrom::Error")>

Performs the conversion.