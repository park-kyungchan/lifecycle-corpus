[Skip to main content](#main-content)

[str](#)
--------

[![logo](../static.files/rust-logo-9a9549ea.svg)](../core/index.html)

[core](../core/index.html)1.100.0
---------------------------------

(0ef1bc386 2026-11-09)

[str](#)
--------

### [Sections](#)

* [Basic Usage](#basic-usage "Basic Usage")
* [Representation](#representation "Representation")
* [Invariant](#invariant "Invariant")

### [Associated Functions](#implementations)

* [from\_utf8](#method.from_utf8 "from_utf8")
* [from\_utf8\_mut](#method.from_utf8_mut "from_utf8_mut")
* [from\_utf8\_unchecked](#method.from_utf8_unchecked "from_utf8_unchecked")
* [from\_utf8\_unchecked\_mut](#method.from_utf8_unchecked_mut "from_utf8_unchecked_mut")

### [Methods](#implementations)

* [as\_ascii](#method.as_ascii "as_ascii")
* [as\_ascii\_unchecked](#method.as_ascii_unchecked "as_ascii_unchecked")
* [as\_bytes](#method.as_bytes "as_bytes")
* [as\_bytes\_mut](#method.as_bytes_mut "as_bytes_mut")
* [as\_mut\_ptr](#method.as_mut_ptr "as_mut_ptr")
* [as\_ptr](#method.as_ptr "as_ptr")
* [as\_str](#method.as_str "as_str")
* [bytes](#method.bytes "bytes")
* [ceil\_char\_boundary](#method.ceil_char_boundary "ceil_char_boundary")
* [char\_indices](#method.char_indices "char_indices")
* [chars](#method.chars "chars")
* [contains](#method.contains "contains")
* [copy\_from\_str](#method.copy_from_str "copy_from_str")
* [encode\_utf16](#method.encode_utf16 "encode_utf16")
* [ends\_with](#method.ends_with "ends_with")
* [eq\_ignore\_ascii\_case](#method.eq_ignore_ascii_case "eq_ignore_ascii_case")
* [eq\_ignore\_case\_unnormalized](#method.eq_ignore_case_unnormalized "eq_ignore_case_unnormalized")
* [escape\_debug](#method.escape_debug "escape_debug")
* [escape\_default](#method.escape_default "escape_default")
* [escape\_unicode](#method.escape_unicode "escape_unicode")
* [find](#method.find "find")
* [floor\_char\_boundary](#method.floor_char_boundary "floor_char_boundary")
* [get](#method.get "get")
* [get\_mut](#method.get_mut "get_mut")
* [get\_unchecked](#method.get_unchecked "get_unchecked")
* [get\_unchecked\_mut](#method.get_unchecked_mut "get_unchecked_mut")
* [is\_ascii](#method.is_ascii "is_ascii")
* [is\_char\_boundary](#method.is_char_boundary "is_char_boundary")
* [is\_empty](#method.is_empty "is_empty")
* [len](#method.len "len")
* [lines](#method.lines "lines")
* [lines\_any](#method.lines_any "lines_any")
* [make\_ascii\_lowercase](#method.make_ascii_lowercase "make_ascii_lowercase")
* [make\_ascii\_uppercase](#method.make_ascii_uppercase "make_ascii_uppercase")
* [match\_indices](#method.match_indices "match_indices")
* [matches](#method.matches "matches")
* [parse](#method.parse "parse")
* [rfind](#method.rfind "rfind")
* [rmatch\_indices](#method.rmatch_indices "rmatch_indices")
* [rmatches](#method.rmatches "rmatches")
* [rsplit](#method.rsplit "rsplit")
* [rsplit\_once](#method.rsplit_once "rsplit_once")
* [rsplit\_terminator](#method.rsplit_terminator "rsplit_terminator")
* [rsplitn](#method.rsplitn "rsplitn")
* [slice\_mut\_unchecked](#method.slice_mut_unchecked "slice_mut_unchecked")
* [slice\_unchecked](#method.slice_unchecked "slice_unchecked")
* [split](#method.split "split")
* [split\_ascii\_whitespace](#method.split_ascii_whitespace "split_ascii_whitespace")
* [split\_at](#method.split_at "split_at")
* [split\_at\_checked](#method.split_at_checked "split_at_checked")
* [split\_at\_mut](#method.split_at_mut "split_at_mut")
* [split\_at\_mut\_checked](#method.split_at_mut_checked "split_at_mut_checked")
* [split\_inclusive](#method.split_inclusive "split_inclusive")
* [split\_once](#method.split_once "split_once")
* [split\_terminator](#method.split_terminator "split_terminator")
* [split\_whitespace](#method.split_whitespace "split_whitespace")
* [splitn](#method.splitn "splitn")
* [starts\_with](#method.starts_with "starts_with")
* [strip\_circumfix](#method.strip_circumfix "strip_circumfix")
* [strip\_prefix](#method.strip_prefix "strip_prefix")
* [strip\_suffix](#method.strip_suffix "strip_suffix")
* [substr\_range](#method.substr_range "substr_range")
* [trim](#method.trim "trim")
* [trim\_ascii](#method.trim_ascii "trim_ascii")
* [trim\_ascii\_end](#method.trim_ascii_end "trim_ascii_end")
* [trim\_ascii\_start](#method.trim_ascii_start "trim_ascii_start")
* [trim\_end](#method.trim_end "trim_end")
* [trim\_end\_matches](#method.trim_end_matches "trim_end_matches")
* [trim\_left](#method.trim_left "trim_left")
* [trim\_left\_matches](#method.trim_left_matches "trim_left_matches")
* [trim\_matches](#method.trim_matches "trim_matches")
* [trim\_prefix](#method.trim_prefix "trim_prefix")
* [trim\_right](#method.trim_right "trim_right")
* [trim\_right\_matches](#method.trim_right_matches "trim_right_matches")
* [trim\_start](#method.trim_start "trim_start")
* [trim\_start\_matches](#method.trim_start_matches "trim_start_matches")
* [trim\_suffix](#method.trim_suffix "trim_suffix")

### [Trait Implementations](#trait-implementations)

* [!Error](#impl-Error-for-%26str "!Error")
* [AsMut<str>](#impl-AsMut%3Cstr%3E-for-str "AsMut<str>")
* [AsRef<ByteStr>](#impl-AsRef%3CByteStr%3E-for-str "AsRef<ByteStr>")
* [AsRef<[u8]>](#impl-AsRef%3C%5Bu8%5D%3E-for-str "AsRef<[u8]>")
* [AsRef<str>](#impl-AsRef%3Cstr%3E-for-str "AsRef<str>")
* [CloneToUninit](#impl-CloneToUninit-for-str "CloneToUninit")
* [ConstParamTy\_](#impl-ConstParamTy_-for-str "ConstParamTy_")
* [Debug](#impl-Debug-for-str "Debug")
* [Default](#impl-Default-for-%26mut+str "Default")
* [Default](#impl-Default-for-%26str "Default")
* [Display](#impl-Display-for-str "Display")
* [Eq](#impl-Eq-for-str "Eq")
* [Hash](#impl-Hash-for-str "Hash")
* [Index<I>](#impl-Index%3CI%3E-for-str "Index<I>")
* [IndexMut<I>](#impl-IndexMut%3CI%3E-for-str "IndexMut<I>")
* [Ord](#impl-Ord-for-str "Ord")
* [PartialEq](#impl-PartialEq-for-str "PartialEq")
* [PartialEq<&str>](#impl-PartialEq%3C%26str%3E-for-ByteStr "PartialEq<&str>")
* [PartialEq<ByteStr>](#impl-PartialEq%3CByteStr%3E-for-%26str "PartialEq<ByteStr>")
* [PartialEq<ByteStr>](#impl-PartialEq%3CByteStr%3E-for-str "PartialEq<ByteStr>")
* [PartialEq<str>](#impl-PartialEq%3Cstr%3E-for-ByteStr "PartialEq<str>")
* [PartialOrd](#impl-PartialOrd-for-str "PartialOrd")
* [Pattern](#impl-Pattern-for-%26str "Pattern")
* [SliceIndex<str>](#impl-SliceIndex%3Cstr%3E-for-(Bound%3Cusize%3E,+Bound%3Cusize%3E) "SliceIndex<str>")
* [SliceIndex<str>](#impl-SliceIndex%3Cstr%3E-for-Range%3Cusize%3E "SliceIndex<str>")
* [SliceIndex<str>](#impl-SliceIndex%3Cstr%3E-for-Range%3Cusize%3E-1 "SliceIndex<str>")
* [SliceIndex<str>](#impl-SliceIndex%3Cstr%3E-for-RangeFrom%3Cusize%3E "SliceIndex<str>")
* [SliceIndex<str>](#impl-SliceIndex%3Cstr%3E-for-RangeFrom%3Cusize%3E-1 "SliceIndex<str>")
* [SliceIndex<str>](#impl-SliceIndex%3Cstr%3E-for-RangeFull "SliceIndex<str>")
* [SliceIndex<str>](#impl-SliceIndex%3Cstr%3E-for-RangeInclusive%3Cusize%3E "SliceIndex<str>")
* [SliceIndex<str>](#impl-SliceIndex%3Cstr%3E-for-RangeInclusive%3Cusize%3E-1 "SliceIndex<str>")
* [SliceIndex<str>](#impl-SliceIndex%3Cstr%3E-for-RangeTo%3Cusize%3E "SliceIndex<str>")
* [SliceIndex<str>](#impl-SliceIndex%3Cstr%3E-for-RangeToInclusive%3Cusize%3E "SliceIndex<str>")
* [SliceIndex<str>](#impl-SliceIndex%3Cstr%3E-for-RangeToInclusive%3Cusize%3E-1 "SliceIndex<str>")
* [StructuralPartialEq](#impl-StructuralPartialEq-for-str "StructuralPartialEq")
* [TryFrom<&'a ByteStr>](#impl-TryFrom%3C%26ByteStr%3E-for-%26str "TryFrom<&'a ByteStr>")
* [TryFrom<&'a mut ByteStr>](#impl-TryFrom%3C%26mut+ByteStr%3E-for-%26mut+str "TryFrom<&'a mut ByteStr>")

### [Auto Trait Implementations](#synthetic-implementations)

* [!Sized](#impl-Sized-for-str "!Sized")
* [Freeze](#impl-Freeze-for-str "Freeze")
* [RefUnwindSafe](#impl-RefUnwindSafe-for-str "RefUnwindSafe")
* [Send](#impl-Send-for-str "Send")
* [Sync](#impl-Sync-for-str "Sync")
* [Unpin](#impl-Unpin-for-str "Unpin")
* [UnsafeUnpin](#impl-UnsafeUnpin-for-str "UnsafeUnpin")
* [UnwindSafe](#impl-UnwindSafe-for-str "UnwindSafe")

### [Blanket Implementations](#blanket-implementations)

* [Any](#impl-Any-for-T "Any")
* [Borrow<T>](#impl-Borrow%3CT%3E-for-T "Borrow<T>")
* [BorrowMut<T>](#impl-BorrowMut%3CT%3E-for-T "BorrowMut<T>")

[In crate core](index.html)
---------------------------

Primitive Type str Copy item path
=================================

1.0.0

Expand description

String slices.

*[See also the `std::str` module](str/index.html "mod core::str").*

The `str` type, also called a ‘string slice’, is the most primitive string
type. It is usually seen in its borrowed form, `&str`. It is also the type
of string literals, `&'static str`.

[§](#basic-usage)Basic Usage
----------------------------

String literals are string slices:

```
let hello_world = "Hello, World!";
```

Here we have declared a string slice initialized with a string literal.
String literals have a static lifetime, which means the string `hello_world`
is guaranteed to be valid for the duration of the entire program.
We can explicitly specify `hello_world`’s lifetime as well:

```
let hello_world: &'static str = "Hello, world!";
```

[§](#representation)Representation
----------------------------------

A `&str` is made up of two components: a pointer to some bytes, and a
length. You can look at these with the [`as_ptr`](primitive.str.html#method.as_ptr "method str::as_ptr") and [`len`](primitive.str.html#method.len "method str::len") methods:

```
use std::slice;
use std::str;

let story = "Once upon a time...";

let ptr = story.as_ptr();
let len = story.len();

// story has nineteen bytes
assert_eq!(19, len);

// We can re-build a str out of ptr and len. This is all unsafe because
// we are responsible for making sure the two components are valid:
let s = unsafe {
    // First, we build a &[u8]...
    let slice = slice::from_raw_parts(ptr, len);

    // ... and then convert that slice into a string slice
    str::from_utf8(slice)
};

assert_eq!(s, Ok(story));
```

Note: This example shows the internals of `&str`. `unsafe` should not be
used to get a string slice under normal circumstances. Use `as_str`
instead.

[§](#invariant)Invariant
------------------------

Rust libraries may assume that string slices are always valid UTF-8.

Constructing a non-UTF-8 string slice is not immediate undefined behavior, but any function
called on a string slice may assume that it is valid UTF-8, which means that a non-UTF-8 string
slice can lead to undefined behavior down the road.

Implementations[§](#implementations)
------------------------------------

[Source](../src/core/str/mod.rs.html#131-3272)[§](#impl-str)

### impl [str](primitive.str.html)

1.0.0 (const: 1.39.0) · [Source](../src/core/str/mod.rs.html#155-157)

#### pub const fn [len](#method.len)(&self) -> [usize](primitive.usize.html)

Returns the length of `self`.

This length is in bytes, not [`char`](primitive.char.html "primitive char")s or graphemes. In other words,
it might not be what a human considers the length of the string.

##### [§](#examples)Examples

```
let len = "foo".len();
assert_eq!(3, len);

assert_eq!("ƒoo".len(), 4); // fancy f!
assert_eq!("ƒoo".chars().count(), 3);
```

1.0.0 (const: 1.39.0) · [Source](../src/core/str/mod.rs.html#175-177)

#### pub const fn [is\_empty](#method.is_empty)(&self) -> [bool](primitive.bool.html)

Returns `true` if `self` has a length of zero bytes.

##### [§](#examples-1)Examples

```
let s = "";
assert!(s.is_empty());

let s = "not empty";
assert!(!s.is_empty());
```

1.87.0 (const: 1.87.0) · [Source](../src/core/str/mod.rs.html#253-255)

#### pub const fn [from\_utf8](#method.from_utf8)(v: &[[u8](primitive.u8.html)]) -> [Result](result/enum.Result.html "enum core::result::Result")<&[str](primitive.str.html), [Utf8Error](str/struct.Utf8Error.html "struct core::str::Utf8Error")>

Converts a slice of bytes to a string slice.

A string slice ([`&str`](primitive.str.html "primitive str")) is made of bytes ([`u8`](primitive.u8.html "primitive u8")), and a byte slice
([`&[u8]`](primitive.slice.html "primitive slice")) is made of bytes, so this function converts between
the two. Not all byte slices are valid string slices, however: [`&str`](primitive.str.html "primitive str") requires
that it is valid UTF-8. `from_utf8()` checks to ensure that the bytes are valid
UTF-8, and then does the conversion.

If you are sure that the byte slice is valid UTF-8, and you don’t want to
incur the overhead of the validity check, there is an unsafe version of
this function, [`from_utf8_unchecked`](str/fn.from_utf8_unchecked.html "fn core::str::from_utf8_unchecked"), which has the same
behavior but skips the check.

If you need a `String` instead of a `&str`, consider
[`String::from_utf8`](../std/string/struct.String.html#method.from_utf8).

Because you can stack-allocate a `[u8; N]`, and you can take a
[`&[u8]`](primitive.slice.html "primitive slice") of it, this function is one way to have a
stack-allocated string. There is an example of this in the
examples section below.

##### [§](#errors)Errors

Returns `Err` if the slice is not UTF-8 with a description as to why the
provided slice is not UTF-8.

##### [§](#examples-2)Examples

Basic usage:

```
// some bytes, in a vector
let sparkle_heart = vec![240, 159, 146, 150];

// We can use the ? (try) operator to check if the bytes are valid
let sparkle_heart = str::from_utf8(&sparkle_heart)?;

assert_eq!("💖", sparkle_heart);
```

Incorrect bytes:

```
// some invalid bytes, in a vector
let sparkle_heart = vec![0, 159, 146, 150];

assert!(str::from_utf8(&sparkle_heart).is_err());
```

See the docs for [`Utf8Error`](str/struct.Utf8Error.html "struct core::str::Utf8Error") for more details on the kinds of
errors that can be returned.

A “stack allocated string”:

```
// some bytes, in a stack-allocated array
let sparkle_heart = [240, 159, 146, 150];

// We know these bytes are valid, so just use `unwrap()`.
let sparkle_heart: &str = str::from_utf8(&sparkle_heart).unwrap();

assert_eq!("💖", sparkle_heart);
```

1.87.0 (const: 1.87.0) · [Source](../src/core/str/mod.rs.html#286-288)

#### pub const fn [from\_utf8\_mut](#method.from_utf8_mut)(v: &mut [[u8](primitive.u8.html)]) -> [Result](result/enum.Result.html "enum core::result::Result")<&mut [str](primitive.str.html), [Utf8Error](str/struct.Utf8Error.html "struct core::str::Utf8Error")>

Converts a mutable slice of bytes to a mutable string slice.

##### [§](#examples-3)Examples

Basic usage:

```
// "Hello, Rust!" as a mutable vector
let mut hellorust = vec![72, 101, 108, 108, 111, 44, 32, 82, 117, 115, 116, 33];

// As we know these bytes are valid, we can use `unwrap()`
let outstr = str::from_utf8_mut(&mut hellorust).unwrap();

assert_eq!("Hello, Rust!", outstr);
```

Incorrect bytes:

```
// Some invalid bytes in a mutable vector
let mut invalid = vec![128, 223];

assert!(str::from_utf8_mut(&mut invalid).is_err());
```

See the docs for [`Utf8Error`](str/struct.Utf8Error.html "struct core::str::Utf8Error") for more details on the kinds of
errors that can be returned.

1.87.0 (const: 1.87.0) · [Source](../src/core/str/mod.rs.html#318-321)

#### pub const unsafe fn [from\_utf8\_unchecked](#method.from_utf8_unchecked)(v: &[[u8](primitive.u8.html)]) -> &[str](primitive.str.html)

Converts a slice of bytes to a string slice without checking
that the string contains valid UTF-8.

See the safe version, [`from_utf8`](str/fn.from_utf8.html "fn core::str::from_utf8"), for more information.

##### [§](#safety)Safety

The bytes passed in must be valid UTF-8.

##### [§](#examples-4)Examples

Basic usage:

```
// some bytes, in a vector
let sparkle_heart = vec![240, 159, 146, 150];

let sparkle_heart = unsafe {
    str::from_utf8_unchecked(&sparkle_heart)
};

assert_eq!("💖", sparkle_heart);
```

1.87.0 (const: 1.87.0) · [Source](../src/core/str/mod.rs.html#343-346)

#### pub const unsafe fn [from\_utf8\_unchecked\_mut](#method.from_utf8_unchecked_mut)(v: &mut [[u8](primitive.u8.html)]) -> &mut [str](primitive.str.html)

Converts a slice of bytes to a string slice without checking
that the string contains valid UTF-8; mutable version.

See the immutable version, [`from_utf8_unchecked()`](str/fn.from_utf8_unchecked.html "fn core::str::from_utf8_unchecked") for documentation and safety requirements.

##### [§](#examples-5)Examples

Basic usage:

```
let mut heart = vec![240, 159, 146, 150];
let heart = unsafe { str::from_utf8_unchecked_mut(&mut heart) };

assert_eq!("💖", heart);
```

1.9.0 (const: 1.86.0) · [Source](../src/core/str/mod.rs.html#375-398)

#### pub const fn [is\_char\_boundary](#method.is_char_boundary)(&self, index: [usize](primitive.usize.html)) -> [bool](primitive.bool.html)

Checks that `index`-th byte is the first byte in a UTF-8 code point
sequence or the end of the string.

The start and end of the string (when `index == self.len()`) are
considered to be boundaries.

Returns `false` if `index` is greater than `self.len()`.

##### [§](#examples-6)Examples

```
let s = "Löwe 老虎 Léopard";
assert!(s.is_char_boundary(0));
// start of `老`
assert!(s.is_char_boundary(6));
assert!(s.is_char_boundary(s.len()));

// second byte of `ö`
assert!(!s.is_char_boundary(2));

// third byte of `老`
assert!(!s.is_char_boundary(8));
```

1.91.0 (const: 1.91.0) · [Source](../src/core/str/mod.rs.html#424-455)

#### pub const fn [floor\_char\_boundary](#method.floor_char_boundary)(&self, index: [usize](primitive.usize.html)) -> [usize](primitive.usize.html)

Finds the closest `x` not exceeding `index` where [`is_char_boundary(x)`](primitive.str.html#method.is_char_boundary "method str::is_char_boundary") is `true`.

This method can help you truncate a string so that it’s still valid UTF-8, but doesn’t
exceed a given number of bytes. Note that this is done purely at the character level
and can still visually split graphemes, even though the underlying characters aren’t
split. For example, the emoji 🧑🔬 (scientist) could be split so that the string only
includes 🧑 (person) instead.

##### [§](#examples-7)Examples

```
let s = "❤️🧡💛💚💙💜";
assert_eq!(s.len(), 26);
assert!(!s.is_char_boundary(13));

let closest = s.floor_char_boundary(13);
assert_eq!(closest, 10);
assert_eq!(&s[..closest], "❤️🧡");
```

1.91.0 (const: 1.91.0) · [Source](../src/core/str/mod.rs.html#481-498)

#### pub const fn [ceil\_char\_boundary](#method.ceil_char_boundary)(&self, index: [usize](primitive.usize.html)) -> [usize](primitive.usize.html)

Finds the closest `x` not below `index` where [`is_char_boundary(x)`](primitive.str.html#method.is_char_boundary "method str::is_char_boundary") is `true`.

If `index` is greater than the length of the string, this returns the length of the string.

This method is the natural complement to [`floor_char_boundary`](primitive.str.html#method.floor_char_boundary "method str::floor_char_boundary"). See that method
for more details.

##### [§](#examples-8)Examples

```
let s = "❤️🧡💛💚💙💜";
assert_eq!(s.len(), 26);
assert!(!s.is_char_boundary(13));

let closest = s.ceil_char_boundary(13);
assert_eq!(closest, 14);
assert_eq!(&s[..closest], "❤️🧡💛");
```

1.0.0 (const: 1.39.0) · [Source](../src/core/str/mod.rs.html#513-516)

#### pub const fn [as\_bytes](#method.as_bytes)(&self) -> &[[u8](primitive.u8.html)]

Converts a string slice to a byte slice. To convert the byte slice back
into a string slice, use the [`from_utf8`](str/fn.from_utf8.html "fn core::str::from_utf8") function.

##### [§](#examples-9)Examples

```
let bytes = "bors".as_bytes();
assert_eq!(b"bors", bytes);
```

1.20.0 (const: 1.83.0) · [Source](../src/core/str/mod.rs.html#558-564)

#### pub const unsafe fn [as\_bytes\_mut](#method.as_bytes_mut)(&mut self) -> &mut [[u8](primitive.u8.html)] [ⓘ](#)

Converts a mutable string slice to a mutable byte slice.

##### [§](#safety-1)Safety

The caller must ensure that the content of the slice is valid UTF-8
before the borrow ends and the underlying `str` is used.

Use of a `str` whose contents are not valid UTF-8 is undefined behavior.

##### [§](#examples-10)Examples

Basic usage:

```
let mut s = String::from("Hello");
let bytes = unsafe { s.as_bytes_mut() };

assert_eq!(b"Hello", bytes);
```

Mutability:

```
let mut s = String::from("🗻∈🌏");

unsafe {
    let bytes = s.as_bytes_mut();

    bytes[0] = 0xF0;
    bytes[1] = 0x9F;
    bytes[2] = 0x8D;
    bytes[3] = 0x94;
}

assert_eq!("🍔∈🌏", s);
```

1.0.0 (const: 1.32.0) · [Source](../src/core/str/mod.rs.html#589-591)

#### pub const fn [as\_ptr](#method.as_ptr)(&self) -> [\*const](primitive.pointer.html) [u8](primitive.u8.html)

Converts a string slice to a raw pointer.

As string slices are a slice of bytes, the raw pointer points to a
[`u8`](primitive.u8.html "primitive u8"). This pointer will be pointing to the first byte of the string
slice.

The caller must ensure that the returned pointer is never written to.
If you need to mutate the contents of the string slice, use [`as_mut_ptr`](primitive.str.html#method.as_mut_ptr "method str::as_mut_ptr").

##### [§](#examples-11)Examples

```
let s = "Hello";
let ptr = s.as_ptr();
```

1.36.0 (const: 1.83.0) · [Source](../src/core/str/mod.rs.html#608-610)

#### pub const fn [as\_mut\_ptr](#method.as_mut_ptr)(&mut self) -> [\*mut](primitive.pointer.html) [u8](primitive.u8.html)

Converts a mutable string slice to a raw pointer.

As string slices are a slice of bytes, the raw pointer points to a
[`u8`](primitive.u8.html "primitive u8"). This pointer will be pointing to the first byte of the string
slice.

It is your responsibility to make sure that the string slice only gets
modified in a way that it remains valid UTF-8.

1.20.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143775 "Tracking issue for const_index")) · [Source](../src/core/str/mod.rs.html#634-636)

#### pub fn [get](#method.get)<I: [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)>>(&self, i: I) -> [Option](option/enum.Option.html "enum core::option::Option")<&I::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

Returns a subslice of `str`.

This is the non-panicking alternative to indexing the `str`. Returns
[`None`](option/enum.Option.html#variant.None "variant core::option::Option::None") whenever equivalent indexing operation would panic.

##### [§](#examples-12)Examples

```
let v = String::from("🗻∈🌏");

assert_eq!(Some("🗻"), v.get(0..4));

// indices not on UTF-8 sequence boundaries
assert!(v.get(1..).is_none());
assert!(v.get(..8).is_none());

// out of bounds
assert!(v.get(..42).is_none());
```

1.20.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143775 "Tracking issue for const_index")) · [Source](../src/core/str/mod.rs.html#667-669)

#### pub fn [get\_mut](#method.get_mut)<I: [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)>>(&mut self, i: I) -> [Option](option/enum.Option.html "enum core::option::Option")<&mut I::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

Returns a mutable subslice of `str`.

This is the non-panicking alternative to indexing the `str`. Returns
[`None`](option/enum.Option.html#variant.None "variant core::option::Option::None") whenever equivalent indexing operation would panic.

##### [§](#examples-13)Examples

```
let mut v = String::from("hello");
// correct length
assert!(v.get_mut(0..5).is_some());
// out of bounds
assert!(v.get_mut(..42).is_none());
assert_eq!(Some("he"), v.get_mut(0..2).map(|v| &*v));

assert_eq!("hello", v);
{
    let s = v.get_mut(0..2);
    let s = s.map(|s| {
        s.make_ascii_uppercase();
        &*s
    });
    assert_eq!(Some("HE"), s);
}
assert_eq!("HEllo", v);
```

1.20.0 · [Source](../src/core/str/mod.rs.html#699-704)

#### pub unsafe fn [get\_unchecked](#method.get_unchecked)<I: [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)>>(&self, i: I) -> &I::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

Returns an unchecked subslice of `str`.

This is the unchecked alternative to indexing the `str`.

##### [§](#safety-2)Safety

Callers of this function are responsible that these preconditions are
satisfied:

* The starting index must not exceed the ending index;
* Indexes must be within bounds of the original slice;
* Indexes must lie on UTF-8 sequence boundaries.

Failing that, the returned string slice may reference invalid memory or
violate the invariants communicated by the `str` type.

##### [§](#examples-14)Examples

```
let v = "🗻∈🌏";
unsafe {
    assert_eq!("🗻", v.get_unchecked(0..4));
    assert_eq!("∈", v.get_unchecked(4..7));
    assert_eq!("🌏", v.get_unchecked(7..11));
}
```

1.20.0 · [Source](../src/core/str/mod.rs.html#734-739)

#### pub unsafe fn [get\_unchecked\_mut](#method.get_unchecked_mut)<I: [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)>>( &mut self, i: I, ) -> &mut I::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

Returns a mutable, unchecked subslice of `str`.

This is the unchecked alternative to indexing the `str`.

##### [§](#safety-3)Safety

Callers of this function are responsible that these preconditions are
satisfied:

* The starting index must not exceed the ending index;
* Indexes must be within bounds of the original slice;
* Indexes must lie on UTF-8 sequence boundaries.

Failing that, the returned string slice may reference invalid memory or
violate the invariants communicated by the `str` type.

##### [§](#examples-15)Examples

```
let mut v = String::from("🗻∈🌏");
unsafe {
    assert_eq!("🗻", v.get_unchecked_mut(0..4));
    assert_eq!("∈", v.get_unchecked_mut(4..7));
    assert_eq!("🌏", v.get_unchecked_mut(7..11));
}
```

1.0.0 · [Source](../src/core/str/mod.rs.html#785-790)

#### pub unsafe fn [slice\_unchecked](#method.slice_unchecked)(&self, begin: [usize](primitive.usize.html), end: [usize](primitive.usize.html)) -> &[str](primitive.str.html)

👎Deprecated since 1.29.0:

use `get_unchecked(begin..end)` instead

Creates a string slice from another string slice, bypassing safety
checks.

This is generally not recommended, use with caution! For a safe
alternative see [`str`](primitive.str.html "primitive str") and [`Index`](ops/trait.Index.html "trait core::ops::Index").

This new slice goes from `begin` to `end`, including `begin` but
excluding `end`.

To get a mutable string slice instead, see the
[`slice_mut_unchecked`](primitive.str.html#method.slice_mut_unchecked "method str::slice_mut_unchecked") method.

##### [§](#safety-4)Safety

Callers of this function are responsible that three preconditions are
satisfied:

* `begin` must not exceed `end`.
* `begin` and `end` must be byte positions within the string slice.
* `begin` and `end` must lie on UTF-8 sequence boundaries.

##### [§](#examples-16)Examples

```
let s = "Löwe 老虎 Léopard";

unsafe {
    assert_eq!("Löwe 老虎 Léopard", s.slice_unchecked(0, 21));
}

let s = "Hello, world!";

unsafe {
    assert_eq!("world", s.slice_unchecked(7, 12));
}
```

1.5.0 · [Source](../src/core/str/mod.rs.html#819-824)

#### pub unsafe fn [slice\_mut\_unchecked](#method.slice_mut_unchecked)( &mut self, begin: [usize](primitive.usize.html), end: [usize](primitive.usize.html), ) -> &mut [str](primitive.str.html)

👎Deprecated since 1.29.0:

use `get_unchecked_mut(begin..end)` instead

Creates a string slice from another string slice, bypassing safety
checks.

This is generally not recommended, use with caution! For a safe
alternative see [`str`](primitive.str.html "primitive str") and [`IndexMut`](ops/trait.IndexMut.html "trait core::ops::IndexMut").

This new slice goes from `begin` to `end`, including `begin` but
excluding `end`.

To get an immutable string slice instead, see the
[`slice_unchecked`](primitive.str.html#method.slice_unchecked "method str::slice_unchecked") method.

##### [§](#safety-5)Safety

Callers of this function are responsible that three preconditions are
satisfied:

* `begin` must not exceed `end`.
* `begin` and `end` must be byte positions within the string slice.
* `begin` and `end` must lie on UTF-8 sequence boundaries.

1.4.0 (const: 1.86.0) · [Source](../src/core/str/mod.rs.html#859-864)

#### pub const fn [split\_at](#method.split_at)(&self, mid: [usize](primitive.usize.html)) -> (&[str](primitive.str.html), &[str](primitive.str.html))

Divides one string slice into two at a byte offset.

The argument, `mid`, should be a byte offset from the start of the
string. It must also be on the boundary of a UTF-8 code point.

The first returned slice contains exactly the first `mid` bytes, and the
second contains all remaining bytes.

To get mutable string slices instead, see the [`split_at_mut`](primitive.str.html#method.split_at_mut "method str::split_at_mut")
method.

##### [§](#panics)Panics

Panics if `mid` is not on a UTF-8 code point boundary, or if it is past
the end of the last code point of the string slice. For a non-panicking
alternative see [`split_at_checked`](primitive.str.html#method.split_at_checked "method str::split_at_checked").

##### [§](#examples-17)Examples

```
let s = "Per Martin-Löf";

let (first, last) = s.split_at(3);

assert_eq!("Per", first);
assert_eq!(" Martin-Löf", last);
```

1.4.0 (const: 1.86.0) · [Source](../src/core/str/mod.rs.html#900-908)

#### pub const fn [split\_at\_mut](#method.split_at_mut)(&mut self, mid: [usize](primitive.usize.html)) -> (&mut [str](primitive.str.html), &mut [str](primitive.str.html))

Divides one mutable string slice into two at a byte offset.

The argument, `mid`, should be a byte offset from the start of the
string. It must also be on the boundary of a UTF-8 code point.

The first returned slice contains exactly the first `mid` bytes, and the
second contains all remaining bytes.

To get immutable string slices instead, see the [`split_at`](primitive.str.html#method.split_at "method str::split_at") method.

##### [§](#panics-1)Panics

Panics if `mid` is not on a UTF-8 code point boundary, or if it is past
the end of the last code point of the string slice. For a non-panicking
alternative see [`split_at_mut_checked`](primitive.str.html#method.split_at_mut_checked "method str::split_at_mut_checked").

##### [§](#examples-18)Examples

```
let mut s = "Per Martin-Löf".to_string();
{
    let (first, last) = s.split_at_mut(3);
    first.make_ascii_uppercase();
    assert_eq!("PER", first);
    assert_eq!(" Martin-Löf", last);
}
assert_eq!("PER Martin-Löf", s);
```

1.80.0 (const: 1.86.0) · [Source](../src/core/str/mod.rs.html#940-948)

#### pub const fn [split\_at\_checked](#method.split_at_checked)(&self, mid: [usize](primitive.usize.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<(&[str](primitive.str.html), &[str](primitive.str.html))>

Divides one string slice into two at a byte offset.

The argument, `mid`, should be a valid byte offset from the start of the
string. It must also be on the boundary of a UTF-8 code point. The
method returns `None` if that’s not the case.

The first returned slice contains exactly the first `mid` bytes, and the
second contains all remaining bytes.

To get mutable string slices instead, see the [`split_at_mut_checked`](primitive.str.html#method.split_at_mut_checked "method str::split_at_mut_checked")
method.

##### [§](#examples-19)Examples

```
let s = "Per Martin-Löf";

let (first, last) = s.split_at_checked(3).unwrap();
assert_eq!("Per", first);
assert_eq!(" Martin-Löf", last);

assert_eq!(None, s.split_at_checked(13));  // Inside “ö”
assert_eq!(None, s.split_at_checked(16));  // Beyond the string length
```

1.80.0 (const: 1.86.0) · [Source](../src/core/str/mod.rs.html#981-989)

#### pub const fn [split\_at\_mut\_checked](#method.split_at_mut_checked)( &mut self, mid: [usize](primitive.usize.html), ) -> [Option](option/enum.Option.html "enum core::option::Option")<(&mut [str](primitive.str.html), &mut [str](primitive.str.html))>

Divides one mutable string slice into two at a byte offset.

The argument, `mid`, should be a valid byte offset from the start of the
string. It must also be on the boundary of a UTF-8 code point. The
method returns `None` if that’s not the case.

The first returned slice contains exactly the first `mid` bytes, and the
second contains all remaining bytes.

To get immutable string slices instead, see the [`split_at_checked`](primitive.str.html#method.split_at_checked "method str::split_at_checked") method.

##### [§](#examples-20)Examples

```
let mut s = "Per Martin-Löf".to_string();
if let Some((first, last)) = s.split_at_mut_checked(3) {
    first.make_ascii_uppercase();
    assert_eq!("PER", first);
    assert_eq!(" Martin-Löf", last);
}
assert_eq!("PER Martin-Löf", s);

assert_eq!(None, s.split_at_mut_checked(13));  // Inside “ö”
assert_eq!(None, s.split_at_mut_checked(16));  // Beyond the string length
```

1.0.0 · [Source](../src/core/str/mod.rs.html#1078-1080)

#### pub fn [chars](#method.chars)(&self) -> [Chars](str/struct.Chars.html "struct core::str::Chars")<'\_> [ⓘ](#)

Returns an iterator over the [`char`](primitive.char.html "primitive char")s of a string slice.

As a string slice consists of valid UTF-8, we can iterate through a
string slice by [`char`](primitive.char.html "primitive char"). This method returns such an iterator.

It’s important to remember that [`char`](primitive.char.html "primitive char") represents a Unicode Scalar
Value, and might not match your idea of what a ‘character’ is. Iteration
over grapheme clusters may be what you actually want. This functionality
is not provided by Rust’s standard library, check crates.io instead.

##### [§](#examples-21)Examples

Basic usage:

```
let word = "goodbye";

let count = word.chars().count();
assert_eq!(7, count);

let mut chars = word.chars();

assert_eq!(Some('g'), chars.next());
assert_eq!(Some('o'), chars.next());
assert_eq!(Some('o'), chars.next());
assert_eq!(Some('d'), chars.next());
assert_eq!(Some('b'), chars.next());
assert_eq!(Some('y'), chars.next());
assert_eq!(Some('e'), chars.next());

assert_eq!(None, chars.next());
```

Remember, [`char`](primitive.char.html "primitive char")s might not match your intuition about characters:

```
let y = "y̆";

let mut chars = y.chars();

assert_eq!(Some('y'), chars.next()); // not 'y̆'
assert_eq!(Some('\u{0306}'), chars.next());

assert_eq!(None, chars.next());
```

1.0.0 · [Source](../src/core/str/mod.rs.html#1135-1137)

#### pub fn [char\_indices](#method.char_indices)(&self) -> [CharIndices](str/struct.CharIndices.html "struct core::str::CharIndices")<'\_> [ⓘ](#)

Returns an iterator over the [`char`](primitive.char.html "primitive char")s of a string slice, and their
positions.

As a string slice consists of valid UTF-8, we can iterate through a
string slice by [`char`](primitive.char.html "primitive char"). This method returns an iterator of both
these [`char`](primitive.char.html "primitive char")s, as well as their byte positions.

The iterator yields tuples. The position is first, the [`char`](primitive.char.html "primitive char") is
second.

##### [§](#examples-22)Examples

Basic usage:

```
let word = "goodbye";

let count = word.char_indices().count();
assert_eq!(7, count);

let mut char_indices = word.char_indices();

assert_eq!(Some((0, 'g')), char_indices.next());
assert_eq!(Some((1, 'o')), char_indices.next());
assert_eq!(Some((2, 'o')), char_indices.next());
assert_eq!(Some((3, 'd')), char_indices.next());
assert_eq!(Some((4, 'b')), char_indices.next());
assert_eq!(Some((5, 'y')), char_indices.next());
assert_eq!(Some((6, 'e')), char_indices.next());

assert_eq!(None, char_indices.next());
```

Remember, [`char`](primitive.char.html "primitive char")s might not match your intuition about characters:

```
let yes = "y̆es";

let mut char_indices = yes.char_indices();

assert_eq!(Some((0, 'y')), char_indices.next()); // not (0, 'y̆')
assert_eq!(Some((1, '\u{0306}')), char_indices.next());

// note the 3 here - the previous character took up two bytes
assert_eq!(Some((3, 'e')), char_indices.next());
assert_eq!(Some((4, 's')), char_indices.next());

assert_eq!(None, char_indices.next());
```

1.0.0 · [Source](../src/core/str/mod.rs.html#1158-1160)

#### pub fn [bytes](#method.bytes)(&self) -> [Bytes](str/struct.Bytes.html "struct core::str::Bytes")<'\_> [ⓘ](#)

Returns an iterator over the bytes of a string slice.

As a string slice consists of a sequence of bytes, we can iterate
through a string slice by byte. This method returns such an iterator.

##### [§](#examples-23)Examples

```
let mut bytes = "bors".bytes();

assert_eq!(Some(b'b'), bytes.next());
assert_eq!(Some(b'o'), bytes.next());
assert_eq!(Some(b'r'), bytes.next());
assert_eq!(Some(b's'), bytes.next());

assert_eq!(None, bytes.next());
```

1.1.0 · [Source](../src/core/str/mod.rs.html#1210-1212)

#### pub fn [split\_whitespace](#method.split_whitespace)(&self) -> [SplitWhitespace](str/struct.SplitWhitespace.html "struct core::str::SplitWhitespace")<'\_> [ⓘ](#)

Splits a string slice by whitespace.

The iterator returned will return string slices that are sub-slices of
the original string slice, separated by any amount of whitespace.

‘Whitespace’ is defined according to the terms of the Unicode Derived
Core Property `White_Space`. If you only want to split on ASCII whitespace
instead, use [`split_ascii_whitespace`](primitive.str.html#method.split_ascii_whitespace "method str::split_ascii_whitespace").

##### [§](#examples-24)Examples

Basic usage:

```
let mut iter = "A few words".split_whitespace();

assert_eq!(Some("A"), iter.next());
assert_eq!(Some("few"), iter.next());
assert_eq!(Some("words"), iter.next());

assert_eq!(None, iter.next());
```

All kinds of whitespace are considered:

```
let mut iter = " Mary   had\ta\u{2009}little  \n\t lamb".split_whitespace();
assert_eq!(Some("Mary"), iter.next());
assert_eq!(Some("had"), iter.next());
assert_eq!(Some("a"), iter.next());
assert_eq!(Some("little"), iter.next());
assert_eq!(Some("lamb"), iter.next());

assert_eq!(None, iter.next());
```

If the string is empty or all whitespace, the iterator yields no string slices:

```
assert_eq!("".split_whitespace().next(), None);
assert_eq!("   ".split_whitespace().next(), None);
```

1.34.0 · [Source](../src/core/str/mod.rs.html#1264-1267)

#### pub fn [split\_ascii\_whitespace](#method.split_ascii_whitespace)(&self) -> [SplitAsciiWhitespace](str/struct.SplitAsciiWhitespace.html "struct core::str::SplitAsciiWhitespace")<'\_> [ⓘ](#)

Splits a string slice by ASCII whitespace.

The iterator returned will return string slices that are sub-slices of
the original string slice, separated by any amount of ASCII whitespace.

This uses the same definition as [`char::is_ascii_whitespace`](primitive.char.html#method.is_ascii_whitespace "method char::is_ascii_whitespace").
To split by Unicode `Whitespace` instead, use [`split_whitespace`](primitive.str.html#method.split_whitespace "method str::split_whitespace").
Note that because of this difference in definition, even if `s.is_ascii()`
is `true`, `s.split_ascii_whitespace()` behavior will differ from `s.split_whitespace()`
if `s` contains U+000B VERTICAL TAB.

##### [§](#examples-25)Examples

Basic usage:

```
let mut iter = "A few words".split_ascii_whitespace();

assert_eq!(Some("A"), iter.next());
assert_eq!(Some("few"), iter.next());
assert_eq!(Some("words"), iter.next());

assert_eq!(None, iter.next());
```

Various kinds of ASCII whitespace are considered
(see [`char::is_ascii_whitespace`](primitive.char.html#method.is_ascii_whitespace "method char::is_ascii_whitespace")):

```
let mut iter = " Mary   had\ta little  \n\t lamb".split_ascii_whitespace();
assert_eq!(Some("Mary"), iter.next());
assert_eq!(Some("had"), iter.next());
assert_eq!(Some("a"), iter.next());
assert_eq!(Some("little"), iter.next());
assert_eq!(Some("lamb"), iter.next());

assert_eq!(None, iter.next());
```

If the string is empty or all ASCII whitespace, the iterator yields no string slices:

```
assert_eq!("".split_ascii_whitespace().next(), None);
assert_eq!("   ".split_ascii_whitespace().next(), None);
```

1.0.0 · [Source](../src/core/str/mod.rs.html#1327-1329)

#### pub fn [lines](#method.lines)(&self) -> [Lines](str/struct.Lines.html "struct core::str::Lines")<'\_> [ⓘ](#)

Returns an iterator over the lines of a string, as string slices.

Lines are split at line endings that are either newlines (`\n`) or
sequences of a carriage return followed by a line feed (`\r\n`).

Line terminators are not included in the lines returned by the iterator.

Note that any carriage return (`\r`) not immediately followed by a
line feed (`\n`) does not split a line. These carriage returns are
thereby included in the produced lines.

The final line ending is optional. A string that ends with a final line
ending will return the same lines as an otherwise identical string
without a final line ending.

An empty string returns an empty iterator.

##### [§](#examples-26)Examples

Basic usage:

```
let text = "foo\r\nbar\n\nbaz\r";
let mut lines = text.lines();

assert_eq!(Some("foo"), lines.next());
assert_eq!(Some("bar"), lines.next());
assert_eq!(Some(""), lines.next());
// Trailing carriage return is included in the last line
assert_eq!(Some("baz\r"), lines.next());

assert_eq!(None, lines.next());
```

The final line does not require any ending:

```
let text = "foo\nbar\n\r\nbaz";
let mut lines = text.lines();

assert_eq!(Some("foo"), lines.next());
assert_eq!(Some("bar"), lines.next());
assert_eq!(Some(""), lines.next());
assert_eq!(Some("baz"), lines.next());

assert_eq!(None, lines.next());
```

An empty string returns an empty iterator:

```
let text = "";
let mut lines = text.lines();

assert_eq!(lines.next(), None);
```

1.0.0 · [Source](../src/core/str/mod.rs.html#1336-1338)

#### pub fn [lines\_any](#method.lines_any)(&self) -> [LinesAny](str/struct.LinesAny.html "struct core::str::LinesAny")<'\_> [ⓘ](#)

👎Deprecated since 1.4.0:

use lines() instead now

Returns an iterator over the lines of a string.

1.8.0 · [Source](../src/core/str/mod.rs.html#1356-1358)

#### pub fn [encode\_utf16](#method.encode_utf16)(&self) -> [EncodeUtf16](str/struct.EncodeUtf16.html "struct core::str::EncodeUtf16")<'\_> [ⓘ](#)

Returns an iterator of `u16` over the string encoded
as native endian UTF-16 (without byte-order mark).

##### [§](#examples-27)Examples

```
let text = "Zażółć gęślą jaźń";

let utf8_len = text.len();
let utf16_len = text.encode_utf16().count();

assert!(utf16_len <= utf8_len);
```

1.0.0 · [Source](../src/core/str/mod.rs.html#1381-1383)

#### pub fn [contains](#method.contains)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> [bool](primitive.bool.html)

Returns `true` if the given pattern matches a sub-slice of
this string slice.

Returns `false` if it does not.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#examples-28)Examples

```
let bananas = "bananas";

assert!(bananas.contains("nana"));
assert!(!bananas.contains("apples"));
```

1.0.0 · [Source](../src/core/str/mod.rs.html#1419-1421)

#### pub fn [starts\_with](#method.starts_with)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> [bool](primitive.bool.html)

Returns `true` if the given pattern matches a prefix of this
string slice.

Returns `false` if it does not.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, in which case this function will return true if
the `&str` is a prefix of this string slice.

The [pattern](str/pattern/index.html "mod core::str::pattern") can also be a [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.
These will only be checked against the first character of this string slice.
Look at the second example below regarding behavior for slices of [`char`](primitive.char.html "primitive char")s.

##### [§](#examples-29)Examples

```
let bananas = "bananas";

assert!(bananas.starts_with("bana"));
assert!(!bananas.starts_with("nana"));
```

```
let bananas = "bananas";

// Note that both of these assert successfully.
assert!(bananas.starts_with(&['b', 'a', 'n', 'a']));
assert!(bananas.starts_with(&['a', 'b', 'c', 'd']));
```

1.0.0 · [Source](../src/core/str/mod.rs.html#1444-1449)

#### pub fn [ends\_with](#method.ends_with)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> [bool](primitive.bool.html) where for<'a> P::[Searcher](str/pattern/trait.Pattern.html#associatedtype.Searcher "type core::str::pattern::Pattern::Searcher")<'a>: [ReverseSearcher](str/pattern/trait.ReverseSearcher.html "trait core::str::pattern::ReverseSearcher")<'a>,

Returns `true` if the given pattern matches a suffix of this
string slice.

Returns `false` if it does not.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#examples-30)Examples

```
let bananas = "bananas";

assert!(bananas.ends_with("anas"));
assert!(!bananas.ends_with("nana"));
```

1.0.0 · [Source](../src/core/str/mod.rs.html#1495-1497)

#### pub fn [find](#method.find)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> [Option](option/enum.Option.html "enum core::option::Option")<[usize](primitive.usize.html)>

Returns the byte index of the first character of this string slice that
matches the pattern.

Returns [`None`](option/enum.Option.html#variant.None "variant core::option::Option::None") if the pattern doesn’t match.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#examples-31)Examples

Simple patterns:

```
let s = "Löwe 老虎 Léopard Gepardi";

assert_eq!(s.find('L'), Some(0));
assert_eq!(s.find('é'), Some(14));
assert_eq!(s.find("pard"), Some(17));
```

More complex patterns using point-free style and closures:

```
let s = "Löwe 老虎 Léopard";

assert_eq!(s.find(char::is_whitespace), Some(5));
assert_eq!(s.find(char::is_lowercase), Some(1));
assert_eq!(s.find(|c: char| c.is_whitespace() || c.is_lowercase()), Some(1));
assert_eq!(s.find(|c: char| (c < 'o') && (c > 'a')), Some(4));
```

Not finding the pattern:

```
let s = "Löwe 老虎 Léopard";
let x: &[_] = &['1', '2'];

assert_eq!(s.find(x), None);
```

1.0.0 · [Source](../src/core/str/mod.rs.html#1541-1546)

#### pub fn [rfind](#method.rfind)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> [Option](option/enum.Option.html "enum core::option::Option")<[usize](primitive.usize.html)> where for<'a> P::[Searcher](str/pattern/trait.Pattern.html#associatedtype.Searcher "type core::str::pattern::Pattern::Searcher")<'a>: [ReverseSearcher](str/pattern/trait.ReverseSearcher.html "trait core::str::pattern::ReverseSearcher")<'a>,

Returns the byte index for the first character of the last match of the pattern in
this string slice.

Returns [`None`](option/enum.Option.html#variant.None "variant core::option::Option::None") if the pattern doesn’t match.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#examples-32)Examples

Simple patterns:

```
let s = "Löwe 老虎 Léopard Gepardi";

assert_eq!(s.rfind('L'), Some(13));
assert_eq!(s.rfind('é'), Some(14));
assert_eq!(s.rfind("pard"), Some(24));
```

More complex patterns with closures:

```
let s = "Löwe 老虎 Léopard";

assert_eq!(s.rfind(char::is_whitespace), Some(12));
assert_eq!(s.rfind(char::is_lowercase), Some(20));
```

Not finding the pattern:

```
let s = "Löwe 老虎 Léopard";
let x: &[_] = &['1', '2'];

assert_eq!(s.rfind(x), None);
```

1.0.0 · [Source](../src/core/str/mod.rs.html#1669-1677)

#### pub fn [split](#method.split)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> [Split](str/struct.Split.html "struct core::str::Split")<'\_, P> [ⓘ](#)

Returns an iterator over substrings of this string slice, separated by
characters matched by a pattern.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

If there are no matches the full string slice is returned as the only
item in the iterator.

##### [§](#iterator-behavior)Iterator behavior

The returned iterator will be a [`DoubleEndedIterator`](iter/trait.DoubleEndedIterator.html "trait core::iter::DoubleEndedIterator") if the pattern
allows a reverse search and forward/reverse search yields the same
elements. This is true for, e.g., [`char`](primitive.char.html "primitive char"), but not for `&str`.

If the pattern allows a reverse search but its results might differ
from a forward search, the [`rsplit`](primitive.str.html#method.rsplit "method str::rsplit") method can be used.

##### [§](#examples-33)Examples

Simple patterns:

```
let v: Vec<&str> = "Mary had a little lamb".split(' ').collect();
assert_eq!(v, ["Mary", "had", "a", "little", "lamb"]);

let v: Vec<&str> = "".split('X').collect();
assert_eq!(v, [""]);

let v: Vec<&str> = "lionXXtigerXleopard".split('X').collect();
assert_eq!(v, ["lion", "", "tiger", "leopard"]);

let v: Vec<&str> = "lion::tiger::leopard".split("::").collect();
assert_eq!(v, ["lion", "tiger", "leopard"]);

let v: Vec<&str> = "AABBCC".split("DD").collect();
assert_eq!(v, ["AABBCC"]);

let v: Vec<&str> = "abc1def2ghi".split(char::is_numeric).collect();
assert_eq!(v, ["abc", "def", "ghi"]);

let v: Vec<&str> = "lionXtigerXleopard".split(char::is_uppercase).collect();
assert_eq!(v, ["lion", "tiger", "leopard"]);
```

If the pattern is a slice of chars, split on each occurrence of any of the characters:

```
let v: Vec<&str> = "2020-11-03 23:59".split(&['-', ' ', ':', '@'][..]).collect();
assert_eq!(v, ["2020", "11", "03", "23", "59"]);
```

A more complex pattern, using a closure:

```
let v: Vec<&str> = "abc1defXghi".split(|c| c == '1' || c == 'X').collect();
assert_eq!(v, ["abc", "def", "ghi"]);
```

If a string contains multiple contiguous separators, you will end up
with empty strings in the output:

```
let x = "||||a||b|c".to_string();
let d: Vec<_> = x.split('|').collect();

assert_eq!(d, &["", "", "", "", "a", "", "b", "c"]);
```

Contiguous separators are separated by the empty string.

```
let x = "(///)".to_string();
let d: Vec<_> = x.split('/').collect();

assert_eq!(d, &["(", "", "", ")"]);
```

Separators at the start or end of a string are neighbored
by empty strings.

```
let d: Vec<_> = "010".split("0").collect();
assert_eq!(d, &["", "1", ""]);
```

When the empty string is used as a separator, it separates
every character in the string, along with the beginning
and end of the string.

```
let f: Vec<_> = "rust".split("").collect();
assert_eq!(f, &["", "r", "u", "s", "t", ""]);
```

Contiguous separators can lead to possibly surprising behavior
when whitespace is used as the separator. This code is correct:

```
let x = "    a  b c".to_string();
let d: Vec<_> = x.split(' ').collect();

assert_eq!(d, &["", "", "", "", "a", "", "b", "c"]);
```

It does *not* give you:

[ⓘ](# "This example is not tested")

```
assert_eq!(d, &["a", "b", "c"]);
```

Use [`split_whitespace`](primitive.str.html#method.split_whitespace "method str::split_whitespace") for this behavior.

1.51.0 · [Source](../src/core/str/mod.rs.html#1710-1718)

#### pub fn [split\_inclusive](#method.split_inclusive)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> [SplitInclusive](str/struct.SplitInclusive.html "struct core::str::SplitInclusive")<'\_, P> [ⓘ](#)

Returns an iterator over substrings of this string slice, separated by
characters matched by a pattern.

Differs from the iterator produced by `split` in that `split_inclusive`
leaves the matched part as the terminator of the substring.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#examples-34)Examples

```
let v: Vec<&str> = "Mary had a little lamb\nlittle lamb\nlittle lamb."
    .split_inclusive('\n').collect();
assert_eq!(v, ["Mary had a little lamb\n", "little lamb\n", "little lamb."]);
```

If the last element of the string is matched,
that element will be considered the terminator of the preceding substring.
That substring will be the last item returned by the iterator.

```
let v: Vec<&str> = "Mary had a little lamb\nlittle lamb\nlittle lamb.\n"
    .split_inclusive('\n').collect();
assert_eq!(v, ["Mary had a little lamb\n", "little lamb\n", "little lamb.\n"]);
```

1.0.0 · [Source](../src/core/str/mod.rs.html#1765-1770)

#### pub fn [rsplit](#method.rsplit)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> [RSplit](str/struct.RSplit.html "struct core::str::RSplit")<'\_, P> [ⓘ](#) where for<'a> P::[Searcher](str/pattern/trait.Pattern.html#associatedtype.Searcher "type core::str::pattern::Pattern::Searcher")<'a>: [ReverseSearcher](str/pattern/trait.ReverseSearcher.html "trait core::str::pattern::ReverseSearcher")<'a>,

Returns an iterator over substrings of the given string slice, separated
by characters matched by a pattern and yielded in reverse order.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#iterator-behavior-1)Iterator behavior

The returned iterator requires that the pattern supports a reverse
search, and it will be a [`DoubleEndedIterator`](iter/trait.DoubleEndedIterator.html "trait core::iter::DoubleEndedIterator") if a forward/reverse
search yields the same elements.

For iterating from the front, the [`split`](primitive.str.html#method.split "method str::split") method can be used.

##### [§](#examples-35)Examples

Simple patterns:

```
let v: Vec<&str> = "Mary had a little lamb".rsplit(' ').collect();
assert_eq!(v, ["lamb", "little", "a", "had", "Mary"]);

let v: Vec<&str> = "".rsplit('X').collect();
assert_eq!(v, [""]);

let v: Vec<&str> = "lionXXtigerXleopard".rsplit('X').collect();
assert_eq!(v, ["leopard", "tiger", "", "lion"]);

let v: Vec<&str> = "lion::tiger::leopard".rsplit("::").collect();
assert_eq!(v, ["leopard", "tiger", "lion"]);
```

A more complex pattern, using a closure:

```
let v: Vec<&str> = "abc1defXghi".rsplit(|c| c == '1' || c == 'X').collect();
assert_eq!(v, ["ghi", "def", "abc"]);
```

1.0.0 · [Source](../src/core/str/mod.rs.html#1814-1816)

#### pub fn [split\_terminator](#method.split_terminator)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> [SplitTerminator](str/struct.SplitTerminator.html "struct core::str::SplitTerminator")<'\_, P> [ⓘ](#)

Returns an iterator over substrings of the given string slice, separated
by characters matched by a pattern.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

Equivalent to [`split`](primitive.str.html#method.split "method str::split"), except that the trailing substring
is skipped if empty.

This method can be used for string data that is *terminated*,
rather than *separated* by a pattern.

##### [§](#iterator-behavior-2)Iterator behavior

The returned iterator will be a [`DoubleEndedIterator`](iter/trait.DoubleEndedIterator.html "trait core::iter::DoubleEndedIterator") if the pattern
allows a reverse search and forward/reverse search yields the same
elements. This is true for, e.g., [`char`](primitive.char.html "primitive char"), but not for `&str`.

If the pattern allows a reverse search but its results might differ
from a forward search, the [`rsplit_terminator`](primitive.str.html#method.rsplit_terminator "method str::rsplit_terminator") method can be used.

##### [§](#examples-36)Examples

```
let v: Vec<&str> = "A.B.".split_terminator('.').collect();
assert_eq!(v, ["A", "B"]);

let v: Vec<&str> = "A..B..".split_terminator(".").collect();
assert_eq!(v, ["A", "", "B", ""]);

let v: Vec<&str> = "A.B:C.D".split_terminator(&['.', ':'][..]).collect();
assert_eq!(v, ["A", "B", "C", "D"]);
```

1.0.0 · [Source](../src/core/str/mod.rs.html#1860-1865)

#### pub fn [rsplit\_terminator](#method.rsplit_terminator)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> [RSplitTerminator](str/struct.RSplitTerminator.html "struct core::str::RSplitTerminator")<'\_, P> [ⓘ](#) where for<'a> P::[Searcher](str/pattern/trait.Pattern.html#associatedtype.Searcher "type core::str::pattern::Pattern::Searcher")<'a>: [ReverseSearcher](str/pattern/trait.ReverseSearcher.html "trait core::str::pattern::ReverseSearcher")<'a>,

Returns an iterator over substrings of `self`, separated by characters
matched by a pattern and yielded in reverse order.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

Equivalent to [`split`](primitive.str.html#method.split "method str::split"), except that the trailing substring is
skipped if empty.

This method can be used for string data that is *terminated*,
rather than *separated* by a pattern.

##### [§](#iterator-behavior-3)Iterator behavior

The returned iterator requires that the pattern supports a
reverse search, and it will be double ended if a forward/reverse
search yields the same elements.

For iterating from the front, the [`split_terminator`](primitive.str.html#method.split_terminator "method str::split_terminator") method can be
used.

##### [§](#examples-37)Examples

```
let v: Vec<&str> = "A.B.".rsplit_terminator('.').collect();
assert_eq!(v, ["B", "A"]);

let v: Vec<&str> = "A..B..".rsplit_terminator(".").collect();
assert_eq!(v, ["", "B", "", "A"]);

let v: Vec<&str> = "A.B:C.D".rsplit_terminator(&['.', ':'][..]).collect();
assert_eq!(v, ["D", "C", "B", "A"]);
```

1.0.0 · [Source](../src/core/str/mod.rs.html#1915-1917)

#### pub fn [splitn](#method.splitn)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, n: [usize](primitive.usize.html), pat: P) -> [SplitN](str/struct.SplitN.html "struct core::str::SplitN")<'\_, P> [ⓘ](#)

Returns an iterator over substrings of the given string slice, separated
by a pattern, restricted to returning at most `n` items.

If `n` substrings are returned, the last substring (the `n`th substring)
will contain the remainder of the string.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#iterator-behavior-4)Iterator behavior

The returned iterator will not be double ended, because it is
not efficient to support.

If the pattern allows a reverse search, the [`rsplitn`](primitive.str.html#method.rsplitn "method str::rsplitn") method can be
used.

##### [§](#examples-38)Examples

Simple patterns:

```
let v: Vec<&str> = "Mary had a little lambda".splitn(3, ' ').collect();
assert_eq!(v, ["Mary", "had", "a little lambda"]);

let v: Vec<&str> = "lionXXtigerXleopard".splitn(3, "X").collect();
assert_eq!(v, ["lion", "", "tigerXleopard"]);

let v: Vec<&str> = "abcXdef".splitn(1, 'X').collect();
assert_eq!(v, ["abcXdef"]);

let v: Vec<&str> = "".splitn(1, 'X').collect();
assert_eq!(v, [""]);
```

A more complex pattern, using a closure:

```
let v: Vec<&str> = "abc1defXghi".splitn(2, |c| c == '1' || c == 'X').collect();
assert_eq!(v, ["abc", "defXghi"]);
```

1.0.0 · [Source](../src/core/str/mod.rs.html#1964-1969)

#### pub fn [rsplitn](#method.rsplitn)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, n: [usize](primitive.usize.html), pat: P) -> [RSplitN](str/struct.RSplitN.html "struct core::str::RSplitN")<'\_, P> [ⓘ](#) where for<'a> P::[Searcher](str/pattern/trait.Pattern.html#associatedtype.Searcher "type core::str::pattern::Pattern::Searcher")<'a>: [ReverseSearcher](str/pattern/trait.ReverseSearcher.html "trait core::str::pattern::ReverseSearcher")<'a>,

Returns an iterator over substrings of this string slice, separated by a
pattern, starting from the end of the string, restricted to returning at
most `n` items.

If `n` substrings are returned, the last substring (the `n`th substring)
will contain the remainder of the string.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#iterator-behavior-5)Iterator behavior

The returned iterator will not be double ended, because it is not
efficient to support.

For splitting from the front, the [`splitn`](primitive.str.html#method.splitn "method str::splitn") method can be used.

##### [§](#examples-39)Examples

Simple patterns:

```
let v: Vec<&str> = "Mary had a little lamb".rsplitn(3, ' ').collect();
assert_eq!(v, ["lamb", "little", "Mary had a"]);

let v: Vec<&str> = "lionXXtigerXleopard".rsplitn(3, 'X').collect();
assert_eq!(v, ["leopard", "tiger", "lionX"]);

let v: Vec<&str> = "lion::tiger::leopard".rsplitn(2, "::").collect();
assert_eq!(v, ["leopard", "lion::tiger"]);
```

A more complex pattern, using a closure:

```
let v: Vec<&str> = "abc1defXghi".rsplitn(2, |c| c == '1' || c == 'X').collect();
assert_eq!(v, ["ghi", "abc1def"]);
```

1.52.0 · [Source](../src/core/str/mod.rs.html#1984-1988)

#### pub fn [split\_once](#method.split_once)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, delimiter: P) -> [Option](option/enum.Option.html "enum core::option::Option")<(&[str](primitive.str.html), &[str](primitive.str.html))>

Splits the string on the first occurrence of the specified delimiter and
returns prefix before delimiter and suffix after delimiter.

##### [§](#examples-40)Examples

```
assert_eq!("cfg".split_once('='), None);
assert_eq!("cfg=".split_once('='), Some(("cfg", "")));
assert_eq!("cfg=foo".split_once('='), Some(("cfg", "foo")));
assert_eq!("cfg=foo=bar".split_once('='), Some(("cfg", "foo=bar")));
```

1.52.0 · [Source](../src/core/str/mod.rs.html#2003-2010)

#### pub fn [rsplit\_once](#method.rsplit_once)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, delimiter: P) -> [Option](option/enum.Option.html "enum core::option::Option")<(&[str](primitive.str.html), &[str](primitive.str.html))> where for<'a> P::[Searcher](str/pattern/trait.Pattern.html#associatedtype.Searcher "type core::str::pattern::Pattern::Searcher")<'a>: [ReverseSearcher](str/pattern/trait.ReverseSearcher.html "trait core::str::pattern::ReverseSearcher")<'a>,

Splits the string on the last occurrence of the specified delimiter and
returns prefix before delimiter and suffix after delimiter.

##### [§](#examples-41)Examples

```
assert_eq!("cfg".rsplit_once('='), None);
assert_eq!("cfg=".rsplit_once('='), Some(("cfg", "")));
assert_eq!("cfg=foo".rsplit_once('='), Some(("cfg", "foo")));
assert_eq!("cfg=foo=bar".rsplit_once('='), Some(("cfg=foo", "bar")));
```

1.2.0 · [Source](../src/core/str/mod.rs.html#2043-2045)

#### pub fn [matches](#method.matches)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> [Matches](str/struct.Matches.html "struct core::str::Matches")<'\_, P> [ⓘ](#)

Returns an iterator over the disjoint matches of a pattern within the
given string slice.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#iterator-behavior-6)Iterator behavior

The returned iterator will be a [`DoubleEndedIterator`](iter/trait.DoubleEndedIterator.html "trait core::iter::DoubleEndedIterator") if the pattern
allows a reverse search and forward/reverse search yields the same
elements. This is true for, e.g., [`char`](primitive.char.html "primitive char"), but not for `&str`.

If the pattern allows a reverse search but its results might differ
from a forward search, the [`rmatches`](primitive.str.html#method.rmatches "method str::rmatches") method can be used.

##### [§](#examples-42)Examples

```
let v: Vec<&str> = "abcXXXabcYYYabc".matches("abc").collect();
assert_eq!(v, ["abc", "abc", "abc"]);

let v: Vec<&str> = "1abc2abc3".matches(char::is_numeric).collect();
assert_eq!(v, ["1", "2", "3"]);
```

1.2.0 · [Source](../src/core/str/mod.rs.html#2077-2082)

#### pub fn [rmatches](#method.rmatches)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> [RMatches](str/struct.RMatches.html "struct core::str::RMatches")<'\_, P> [ⓘ](#) where for<'a> P::[Searcher](str/pattern/trait.Pattern.html#associatedtype.Searcher "type core::str::pattern::Pattern::Searcher")<'a>: [ReverseSearcher](str/pattern/trait.ReverseSearcher.html "trait core::str::pattern::ReverseSearcher")<'a>,

Returns an iterator over the disjoint matches of a pattern within this
string slice, yielded in reverse order.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#iterator-behavior-7)Iterator behavior

The returned iterator requires that the pattern supports a reverse
search, and it will be a [`DoubleEndedIterator`](iter/trait.DoubleEndedIterator.html "trait core::iter::DoubleEndedIterator") if a forward/reverse
search yields the same elements.

For iterating from the front, the [`matches`](primitive.str.html#method.matches "method str::matches") method can be used.

##### [§](#examples-43)Examples

```
let v: Vec<&str> = "abcXXXabcYYYabc".rmatches("abc").collect();
assert_eq!(v, ["abc", "abc", "abc"]);

let v: Vec<&str> = "1abc2abc3".rmatches(char::is_numeric).collect();
assert_eq!(v, ["3", "2", "1"]);
```

1.5.0 · [Source](../src/core/str/mod.rs.html#2121-2123)

#### pub fn [match\_indices](#method.match_indices)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> [MatchIndices](str/struct.MatchIndices.html "struct core::str::MatchIndices")<'\_, P> [ⓘ](#)

Returns an iterator over the disjoint matches of a pattern within this string
slice as well as the index that the match starts at.

For matches of `pat` within `self` that overlap, only the indices
corresponding to the first match are returned.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#iterator-behavior-8)Iterator behavior

The returned iterator will be a [`DoubleEndedIterator`](iter/trait.DoubleEndedIterator.html "trait core::iter::DoubleEndedIterator") if the pattern
allows a reverse search and forward/reverse search yields the same
elements. This is true for, e.g., [`char`](primitive.char.html "primitive char"), but not for `&str`.

If the pattern allows a reverse search but its results might differ
from a forward search, the [`rmatch_indices`](primitive.str.html#method.rmatch_indices "method str::rmatch_indices") method can be used.

##### [§](#examples-44)Examples

```
let v: Vec<_> = "abcXXXabcYYYabc".match_indices("abc").collect();
assert_eq!(v, [(0, "abc"), (6, "abc"), (12, "abc")]);

let v: Vec<_> = "1abcabc2".match_indices("abc").collect();
assert_eq!(v, [(1, "abc"), (4, "abc")]);

let v: Vec<_> = "ababa".match_indices("aba").collect();
assert_eq!(v, [(0, "aba")]); // only the first `aba`
```

1.5.0 · [Source](../src/core/str/mod.rs.html#2161-2166)

#### pub fn [rmatch\_indices](#method.rmatch_indices)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> [RMatchIndices](str/struct.RMatchIndices.html "struct core::str::RMatchIndices")<'\_, P> [ⓘ](#) where for<'a> P::[Searcher](str/pattern/trait.Pattern.html#associatedtype.Searcher "type core::str::pattern::Pattern::Searcher")<'a>: [ReverseSearcher](str/pattern/trait.ReverseSearcher.html "trait core::str::pattern::ReverseSearcher")<'a>,

Returns an iterator over the disjoint matches of a pattern within `self`,
yielded in reverse order along with the index of the match.

For matches of `pat` within `self` that overlap, only the indices
corresponding to the last match are returned.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#iterator-behavior-9)Iterator behavior

The returned iterator requires that the pattern supports a reverse
search, and it will be a [`DoubleEndedIterator`](iter/trait.DoubleEndedIterator.html "trait core::iter::DoubleEndedIterator") if a forward/reverse
search yields the same elements.

For iterating from the front, the [`match_indices`](primitive.str.html#method.match_indices "method str::match_indices") method can be used.

##### [§](#examples-45)Examples

```
let v: Vec<_> = "abcXXXabcYYYabc".rmatch_indices("abc").collect();
assert_eq!(v, [(12, "abc"), (6, "abc"), (0, "abc")]);

let v: Vec<_> = "1abcabc2".rmatch_indices("abc").collect();
assert_eq!(v, [(4, "abc"), (1, "abc")]);

let v: Vec<_> = "ababa".rmatch_indices("aba").collect();
assert_eq!(v, [(2, "aba")]); // only the last `aba`
```

1.0.0 · [Source](../src/core/str/mod.rs.html#2185-2187)

#### pub fn [trim](#method.trim)(&self) -> &[str](primitive.str.html)

Returns a string slice with leading and trailing whitespace removed.

‘Whitespace’ is defined according to the terms of the Unicode Derived
Core Property `White_Space`, which includes newlines.

##### [§](#examples-46)Examples

```
let s = "\n Hello\tworld\t\n";

assert_eq!("Hello\tworld", s.trim());
```

1.30.0 · [Source](../src/core/str/mod.rs.html#2224-2226)

#### pub fn [trim\_start](#method.trim_start)(&self) -> &[str](primitive.str.html)

Returns a string slice with leading whitespace removed.

‘Whitespace’ is defined according to the terms of the Unicode Derived
Core Property `White_Space`, which includes newlines.

##### [§](#text-directionality)Text directionality

A string is a sequence of bytes. `start` in this context means the first
position of that byte string; for a left-to-right language like English or
Russian, this will be left side, and for right-to-left languages like
Arabic or Hebrew, this will be the right side.

##### [§](#examples-47)Examples

Basic usage:

```
let s = "\n Hello\tworld\t\n";
assert_eq!("Hello\tworld\t\n", s.trim_start());
```

Directionality:

```
let s = "  English  ";
assert!(Some('E') == s.trim_start().chars().next());

let s = "  עברית  ";
assert!(Some('ע') == s.trim_start().chars().next());
```

1.30.0 · [Source](../src/core/str/mod.rs.html#2263-2265)

#### pub fn [trim\_end](#method.trim_end)(&self) -> &[str](primitive.str.html)

Returns a string slice with trailing whitespace removed.

‘Whitespace’ is defined according to the terms of the Unicode Derived
Core Property `White_Space`, which includes newlines.

##### [§](#text-directionality-1)Text directionality

A string is a sequence of bytes. `end` in this context means the last
position of that byte string; for a left-to-right language like English or
Russian, this will be right side, and for right-to-left languages like
Arabic or Hebrew, this will be the left side.

##### [§](#examples-48)Examples

Basic usage:

```
let s = "\n Hello\tworld\t\n";
assert_eq!("\n Hello\tworld", s.trim_end());
```

Directionality:

```
let s = "  English  ";
assert!(Some('h') == s.trim_end().chars().rev().next());

let s = "  עברית  ";
assert!(Some('ת') == s.trim_end().chars().rev().next());
```

1.0.0 · [Source](../src/core/str/mod.rs.html#2303-2305)

#### pub fn [trim\_left](#method.trim_left)(&self) -> &[str](primitive.str.html)

👎Deprecated since 1.33.0:

superseded by `trim_start`

Returns a string slice with leading whitespace removed.

‘Whitespace’ is defined according to the terms of the Unicode Derived
Core Property `White_Space`.

##### [§](#text-directionality-2)Text directionality

A string is a sequence of bytes. ‘Left’ in this context means the first
position of that byte string; for a language like Arabic or Hebrew
which are ‘right to left’ rather than ‘left to right’, this will be
the *right* side, not the left.

##### [§](#examples-49)Examples

Basic usage:

```
let s = " Hello\tworld\t";

assert_eq!("Hello\tworld\t", s.trim_left());
```

Directionality:

```
let s = "  English";
assert!(Some('E') == s.trim_left().chars().next());

let s = "  עברית";
assert!(Some('ע') == s.trim_left().chars().next());
```

1.0.0 · [Source](../src/core/str/mod.rs.html#2343-2345)

#### pub fn [trim\_right](#method.trim_right)(&self) -> &[str](primitive.str.html)

👎Deprecated since 1.33.0:

superseded by `trim_end`

Returns a string slice with trailing whitespace removed.

‘Whitespace’ is defined according to the terms of the Unicode Derived
Core Property `White_Space`.

##### [§](#text-directionality-3)Text directionality

A string is a sequence of bytes. ‘Right’ in this context means the last
position of that byte string; for a language like Arabic or Hebrew
which are ‘right to left’ rather than ‘left to right’, this will be
the *left* side, not the right.

##### [§](#examples-50)Examples

Basic usage:

```
let s = " Hello\tworld\t";

assert_eq!(" Hello\tworld", s.trim_right());
```

Directionality:

```
let s = "English  ";
assert!(Some('h') == s.trim_right().chars().rev().next());

let s = "עברית  ";
assert!(Some('ת') == s.trim_right().chars().rev().next());
```

1.0.0 · [Source](../src/core/str/mod.rs.html#2376-2393)

#### pub fn [trim\_matches](#method.trim_matches)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> &[str](primitive.str.html) where for<'a> P::[Searcher](str/pattern/trait.Pattern.html#associatedtype.Searcher "type core::str::pattern::Pattern::Searcher")<'a>: [DoubleEndedSearcher](str/pattern/trait.DoubleEndedSearcher.html "trait core::str::pattern::DoubleEndedSearcher")<'a>,

Returns a string slice with all prefixes and suffixes that match a
pattern repeatedly removed.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a function
or closure that determines if a character matches.

##### [§](#examples-51)Examples

Simple patterns:

```
assert_eq!("11foo1bar11".trim_matches('1'), "foo1bar");
assert_eq!("123foo1bar123".trim_matches(char::is_numeric), "foo1bar");

let x: &[_] = &['1', '2'];
assert_eq!("12foo1bar12".trim_matches(x), "foo1bar");
```

A more complex pattern, using a closure:

```
assert_eq!("1foo1barXX".trim_matches(|c| c == '1' || c == 'X'), "foo1bar");
```

1.30.0 · [Source](../src/core/str/mod.rs.html#2423-2431)

#### pub fn [trim\_start\_matches](#method.trim_start_matches)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> &[str](primitive.str.html)

Returns a string slice with all prefixes that match a pattern
repeatedly removed.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#text-directionality-4)Text directionality

A string is a sequence of bytes. `start` in this context means the first
position of that byte string; for a left-to-right language like English or
Russian, this will be left side, and for right-to-left languages like
Arabic or Hebrew, this will be the right side.

##### [§](#examples-52)Examples

```
assert_eq!("11foo1bar11".trim_start_matches('1'), "foo1bar11");
assert_eq!("123foo1bar123".trim_start_matches(char::is_numeric), "foo1bar123");

let x: &[_] = &['1', '2'];
assert_eq!("12foo1bar12".trim_start_matches(x), "foo1bar12");
```

1.45.0 · [Source](../src/core/str/mod.rs.html#2457-2459)

#### pub fn [strip\_prefix](#method.strip_prefix)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, prefix: P) -> [Option](option/enum.Option.html "enum core::option::Option")<&[str](primitive.str.html)>

Returns a string slice with the prefix removed.

If the string starts with the pattern `prefix`, returns the substring after the prefix,
wrapped in `Some`. Unlike [`trim_start_matches`](primitive.str.html#method.trim_start_matches "method str::trim_start_matches"), this method removes the prefix exactly once.

If the string does not start with `prefix`, returns `None`.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#examples-53)Examples

```
assert_eq!("foo:bar".strip_prefix("foo:"), Some("bar"));
assert_eq!("foo:bar".strip_prefix("bar"), None);
assert_eq!("foofoo".strip_prefix("foo"), Some("foo"));
```

1.45.0 · [Source](../src/core/str/mod.rs.html#2485-2490)

#### pub fn [strip\_suffix](#method.strip_suffix)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, suffix: P) -> [Option](option/enum.Option.html "enum core::option::Option")<&[str](primitive.str.html)> where for<'a> P::[Searcher](str/pattern/trait.Pattern.html#associatedtype.Searcher "type core::str::pattern::Pattern::Searcher")<'a>: [ReverseSearcher](str/pattern/trait.ReverseSearcher.html "trait core::str::pattern::ReverseSearcher")<'a>,

Returns a string slice with the suffix removed.

If the string ends with the pattern `suffix`, returns the substring before the suffix,
wrapped in `Some`. Unlike [`trim_end_matches`](primitive.str.html#method.trim_end_matches "method str::trim_end_matches"), this method removes the suffix exactly once.

If the string does not end with `suffix`, returns `None`.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#examples-54)Examples

```
assert_eq!("bar:foo".strip_suffix(":foo"), Some("bar"));
assert_eq!("bar:foo".strip_suffix("bar"), None);
assert_eq!("foofoo".strip_suffix("foo"), Some("foo"));
```

1.98.0 · [Source](../src/core/str/mod.rs.html#2522-2527)

#### pub fn [strip\_circumfix](#method.strip_circumfix)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern"), S: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>( &self, prefix: P, suffix: S, ) -> [Option](option/enum.Option.html "enum core::option::Option")<&[str](primitive.str.html)> where for<'a> S::[Searcher](str/pattern/trait.Pattern.html#associatedtype.Searcher "type core::str::pattern::Pattern::Searcher")<'a>: [ReverseSearcher](str/pattern/trait.ReverseSearcher.html "trait core::str::pattern::ReverseSearcher")<'a>,

Returns a string slice with the prefix and suffix removed.

If the string starts with the pattern `prefix` and ends with
the pattern `suffix`, and the prefix and suffix don’t overlap, returns
the substring after the prefix and before the suffix, wrapped in `Some`.
Unlike [`trim_start_matches`](primitive.str.html#method.trim_start_matches "method str::trim_start_matches") and [`trim_end_matches`](primitive.str.html#method.trim_end_matches "method str::trim_end_matches"), this method removes both the prefix
and suffix exactly once.

If the string does not start with `prefix`, does not end with `suffix`,
or the prefix and suffix overlap in the string, returns `None`.

Each [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#examples-55)Examples

```
assert_eq!("bar:hello:foo".strip_circumfix("bar:", ":foo"), Some("hello"));
assert_eq!("bar:foo".strip_circumfix("foo", "foo"), None);
assert_eq!("foo:bar;".strip_circumfix("foo:", ';'), Some("bar"));
assert_eq!("foo:bar:baz".strip_circumfix("foo:bar:", ":bar:baz"), None);
```

1.100.0 · [Source](../src/core/str/mod.rs.html#2560-2562)

#### pub fn [trim\_prefix](#method.trim_prefix)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, prefix: P) -> &[str](primitive.str.html)

Returns a string slice with the optional prefix removed.

If the string starts with the pattern `prefix`, returns the substring after the prefix.
Unlike [`strip_prefix`](primitive.str.html#method.strip_prefix "method str::strip_prefix"), this method always returns `&str` for easy method chaining,
instead of returning [`Option<&str>`](option/enum.Option.html "enum core::option::Option").

If the string does not start with `prefix`, returns the original string unchanged.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#examples-56)Examples

```
// Prefix present - removes it
assert_eq!("foo:bar".trim_prefix("foo:"), "bar");
assert_eq!("foofoo".trim_prefix("foo"), "foo");

// Prefix absent - returns original string
assert_eq!("foo:bar".trim_prefix("bar"), "foo:bar");

// Method chaining example
assert_eq!("<https://example.com/>".trim_prefix('<').trim_suffix('>'), "https://example.com/");
```

1.100.0 · [Source](../src/core/str/mod.rs.html#2595-2600)

#### pub fn [trim\_suffix](#method.trim_suffix)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, suffix: P) -> &[str](primitive.str.html) where for<'a> P::[Searcher](str/pattern/trait.Pattern.html#associatedtype.Searcher "type core::str::pattern::Pattern::Searcher")<'a>: [ReverseSearcher](str/pattern/trait.ReverseSearcher.html "trait core::str::pattern::ReverseSearcher")<'a>,

Returns a string slice with the optional suffix removed.

If the string ends with the pattern `suffix`, returns the substring before the suffix.
Unlike [`strip_suffix`](primitive.str.html#method.strip_suffix "method str::strip_suffix"), this method always returns `&str` for easy method chaining,
instead of returning [`Option<&str>`](option/enum.Option.html "enum core::option::Option").

If the string does not end with `suffix`, returns the original string unchanged.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#examples-57)Examples

```
// Suffix present - removes it
assert_eq!("bar:foo".trim_suffix(":foo"), "bar");
assert_eq!("foofoo".trim_suffix("foo"), "foo");

// Suffix absent - returns original string
assert_eq!("bar:foo".trim_suffix("bar"), "bar:foo");

// Method chaining example
assert_eq!("<https://example.com/>".trim_prefix('<').trim_suffix('>'), "https://example.com/");
```

1.30.0 · [Source](../src/core/str/mod.rs.html#2638-2649)

#### pub fn [trim\_end\_matches](#method.trim_end_matches)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> &[str](primitive.str.html) where for<'a> P::[Searcher](str/pattern/trait.Pattern.html#associatedtype.Searcher "type core::str::pattern::Pattern::Searcher")<'a>: [ReverseSearcher](str/pattern/trait.ReverseSearcher.html "trait core::str::pattern::ReverseSearcher")<'a>,

Returns a string slice with all suffixes that match a pattern
repeatedly removed.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#text-directionality-5)Text directionality

A string is a sequence of bytes. `end` in this context means the last
position of that byte string; for a left-to-right language like English or
Russian, this will be right side, and for right-to-left languages like
Arabic or Hebrew, this will be the left side.

##### [§](#examples-58)Examples

Simple patterns:

```
assert_eq!("11foo1bar11".trim_end_matches('1'), "11foo1bar");
assert_eq!("123foo1bar123".trim_end_matches(char::is_numeric), "123foo1bar");

let x: &[_] = &['1', '2'];
assert_eq!("12foo1bar12".trim_end_matches(x), "12foo1bar");
```

A more complex pattern, using a closure:

```
assert_eq!("1fooX".trim_end_matches(|c| c == '1' || c == 'X'), "1foo");
```

1.0.0 · [Source](../src/core/str/mod.rs.html#2682-2684)

#### pub fn [trim\_left\_matches](#method.trim_left_matches)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> &[str](primitive.str.html)

👎Deprecated since 1.33.0:

superseded by `trim_start_matches`

Returns a string slice with all prefixes that match a pattern
repeatedly removed.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#text-directionality-6)Text directionality

A string is a sequence of bytes. ‘Left’ in this context means the first
position of that byte string; for a language like Arabic or Hebrew
which are ‘right to left’ rather than ‘left to right’, this will be
the *right* side, not the left.

##### [§](#examples-59)Examples

```
assert_eq!("11foo1bar11".trim_left_matches('1'), "foo1bar11");
assert_eq!("123foo1bar123".trim_left_matches(char::is_numeric), "foo1bar123");

let x: &[_] = &['1', '2'];
assert_eq!("12foo1bar12".trim_left_matches(x), "foo1bar12");
```

1.0.0 · [Source](../src/core/str/mod.rs.html#2725-2730)

#### pub fn [trim\_right\_matches](#method.trim_right_matches)<P: [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern")>(&self, pat: P) -> &[str](primitive.str.html) where for<'a> P::[Searcher](str/pattern/trait.Pattern.html#associatedtype.Searcher "type core::str::pattern::Pattern::Searcher")<'a>: [ReverseSearcher](str/pattern/trait.ReverseSearcher.html "trait core::str::pattern::ReverseSearcher")<'a>,

👎Deprecated since 1.33.0:

superseded by `trim_end_matches`

Returns a string slice with all suffixes that match a pattern
repeatedly removed.

The [pattern](str/pattern/index.html "mod core::str::pattern") can be a `&str`, [`char`](primitive.char.html "primitive char"), a slice of [`char`](primitive.char.html "primitive char")s, or a
function or closure that determines if a character matches.

##### [§](#text-directionality-7)Text directionality

A string is a sequence of bytes. ‘Right’ in this context means the last
position of that byte string; for a language like Arabic or Hebrew
which are ‘right to left’ rather than ‘left to right’, this will be
the *left* side, not the right.

##### [§](#examples-60)Examples

Simple patterns:

```
assert_eq!("11foo1bar11".trim_right_matches('1'), "11foo1bar");
assert_eq!("123foo1bar123".trim_right_matches(char::is_numeric), "123foo1bar");

let x: &[_] = &['1', '2'];
assert_eq!("12foo1bar12".trim_right_matches(x), "12foo1bar");
```

A more complex pattern, using a closure:

```
assert_eq!("1fooX".trim_right_matches(|c| c == '1' || c == 'X'), "1foo");
```

1.0.0 · [Source](../src/core/str/mod.rs.html#2776-2778)

#### pub fn [parse](#method.parse)<F: [FromStr](str/trait.FromStr.html "trait core::str::FromStr")>(&self) -> [Result](result/enum.Result.html "enum core::result::Result")<F, F::[Err](str/trait.FromStr.html#associatedtype.Err "type core::str::FromStr::Err")>

Parses this string slice into another type.

Because `parse` is so general, it can cause problems with type
inference. As such, `parse` is one of the few times you’ll see
the syntax affectionately known as the ‘turbofish’: `::<>`. This
helps the inference algorithm understand specifically which type
you’re trying to parse into.

`parse` can parse into any type that implements the [`FromStr`](str/trait.FromStr.html "trait core::str::FromStr") trait.

##### [§](#errors-1)Errors

Will return [`Err`](str/trait.FromStr.html#associatedtype.Err "associated type core::str::FromStr::Err") if it’s not possible to parse this string slice into
the desired type.

##### [§](#examples-61)Examples

Basic usage:

```
let four: u32 = "4".parse().unwrap();

assert_eq!(4, four);
```

Using the ‘turbofish’ instead of annotating `four`:

```
let four = "4".parse::<u32>();

assert_eq!(Ok(4), four);
```

Failing to parse:

```
let nope = "j".parse::<u32>();

assert!(nope.is_err());
```

1.23.0 (const: 1.74.0) · [Source](../src/core/str/mod.rs.html#2797-2802)

#### pub const fn [is\_ascii](#method.is_ascii)(&self) -> [bool](primitive.bool.html)

Checks if all characters in this string are within the ASCII range.

An empty string returns `true`.

##### [§](#examples-62)Examples

```
let ascii = "hello!\n";
let non_ascii = "Grüße, Jürgen ❤";

assert!(ascii.is_ascii());
assert!(!non_ascii.is_ascii());
```

[Source](../src/core/str/mod.rs.html#2809-2812)

#### pub const fn [as\_ascii](#method.as_ascii)(&self) -> [Option](option/enum.Option.html "enum core::option::Option")<&[[Char](ascii/enum.Char.html "enum core::ascii::Char")]>

🔬This is a nightly-only experimental API. (`ascii_char` [#110998](https://github.com/rust-lang/rust/issues/110998))

If this string slice [`is_ascii`](primitive.str.html#method.is_ascii "method str::is_ascii"), returns it as a slice
of [ASCII characters](ascii/enum.Char.html "enum core::ascii::Char"), otherwise returns `None`.

[Source](../src/core/str/mod.rs.html#2823-2833)

#### pub const unsafe fn [as\_ascii\_unchecked](#method.as_ascii_unchecked)(&self) -> &[[Char](ascii/enum.Char.html "enum core::ascii::Char")]

🔬This is a nightly-only experimental API. (`ascii_char` [#110998](https://github.com/rust-lang/rust/issues/110998))

Converts this string slice into a slice of [ASCII characters](ascii/enum.Char.html "enum core::ascii::Char"),
without checking whether they are valid.

##### [§](#safety-6)Safety

Every character in this string must be ASCII, or else this is UB.

1.23.0 (const: 1.89.0) · [Source](../src/core/str/mod.rs.html#2854-2856)

#### pub const fn [eq\_ignore\_ascii\_case](#method.eq_ignore_ascii_case)(&self, other: &[str](primitive.str.html)) -> [bool](primitive.bool.html)

Checks that two strings are an ASCII case-insensitive match.

Same as `to_ascii_lowercase(a) == to_ascii_lowercase(b)`,
but without allocating and copying temporaries.

For Unicode-aware case-insensitive matching, consider
[`str::eq_ignore_case_unnormalized`](primitive.str.html#method.eq_ignore_case_unnormalized "method str::eq_ignore_case_unnormalized").

##### [§](#examples-63)Examples

```
assert!("Ferris".eq_ignore_ascii_case("FERRIS"));
assert!("Ferrös".eq_ignore_ascii_case("FERRöS"));
assert!(!"Ferrös".eq_ignore_ascii_case("FERRÖS"));
```

[Source](../src/core/str/mod.rs.html#2905-2909)

#### pub fn [eq\_ignore\_case\_unnormalized](#method.eq_ignore_case_unnormalized)(&self, other: &[str](primitive.str.html)) -> [bool](primitive.bool.html)

🔬This is a nightly-only experimental API. (`casefold` [#157000](https://github.com/rust-lang/rust/issues/157000))

Checks that two strings are a caseless match, according to
[Definition 144](https://www.unicode.org/versions/latest/core-spec/chapter-3/#G53513) in Chapter 3 of the Unicode Standard.

Same as `a.to_casefold_unnormalized() == b.to_casefold_unnormalized()`,
but without allocating. See that method’s documentation,
as well as [`char::to_casefold_unnormalized()`](primitive.char.html#method.to_casefold_unnormalized "method char::to_casefold_unnormalized"),
for more information about case folding.

No [normalization](https://www.unicode.org/faq/normalization.html) (e.g. NFC) is performed, so visually and semantically identical strings
might still compare unequal. For example, `"Å"` (U+00C5 LATIN CAPITAL LETTER A WITH RING ABOVE)
is considered distinct from `"Å"` (A followed by U+030A COMBINING RING ABOVE),
even though Unicode considers them canonically equivalent.

In addition, this method is independent of language/locale,
so the special behavior of I/ı/İ/i in Turkish and Azeri is not handled.

##### [§](#examples-64)Examples

```
#![feature(casefold)]
assert!("Ferris".eq_ignore_case_unnormalized("FERRIS"));
assert!("Ferrös".eq_ignore_case_unnormalized("FERRÖS"));
assert!("ẞ".eq_ignore_case_unnormalized("ss"));
```

No NFC [normalization](https://www.unicode.org/faq/normalization.html) is performed:

```
#![feature(casefold)]
// These two strings are visually and semantically identical...
let comp = "Å";
let decomp = "Å";

// ... but not codepoint-for-codepoint equal.
assert_eq!(comp, "\u{C5}");
assert_eq!(decomp, "A\u{030A}");

// Their case-foldings are likewise unequal:
assert!(!comp.eq_ignore_case_unnormalized(decomp));
```

1.23.0 (const: 1.84.0) · [Source](../src/core/str/mod.rs.html#2933-2937)

#### pub const fn [make\_ascii\_uppercase](#method.make_ascii_uppercase)(&mut self)

Converts this string to its ASCII upper case equivalent in-place.

ASCII letters ‘a’ to ‘z’ are mapped to ‘A’ to ‘Z’,
but all other characters are unchanged.

To return a new uppercased value without modifying the existing one, use
[`to_ascii_uppercase()`](#method.to_ascii_uppercase).

##### [§](#examples-65)Examples

```
let mut s = String::from("Grüße, Jürgen ❤");

s.make_ascii_uppercase();

assert_eq!("GRüßE, JüRGEN ❤", s);
```

1.23.0 (const: 1.84.0) · [Source](../src/core/str/mod.rs.html#2961-2965)

#### pub const fn [make\_ascii\_lowercase](#method.make_ascii_lowercase)(&mut self)

Converts this string to its ASCII lower case equivalent in-place.

ASCII letters ‘A’ to ‘Z’ are mapped to ‘a’ to ‘z’,
but all other characters are unchanged.

To return a new lowercased value without modifying the existing one, use
[`to_ascii_lowercase()`](#method.to_ascii_lowercase).

##### [§](#examples-66)Examples

```
let mut s = String::from("GRÜßE, JÜRGEN ❤");

s.make_ascii_lowercase();

assert_eq!("grÜße, jÜrgen ❤", s);
```

[Source](../src/core/str/mod.rs.html#3023-3028)

#### pub fn [copy\_from\_str](#method.copy_from_str)(&mut self, src: &[str](primitive.str.html))

🔬This is a nightly-only experimental API. (`str_copy_from_str` [#159841](https://github.com/rust-lang/rust/issues/159841))

Copies the string from `src` into `self`, using a memcpy.

The length of `src` must be the same as `self`.

##### [§](#panics-2)Panics

This function will panic if the two strings have different lengths.

##### [§](#examples-67)Examples

```
#![feature(str_copy_from_str)]
let src = "Saludos";
let mut dst = String::from("Grüße, Jürgen");

// Because the strings have to be the same length,
// we slice the destination slice from sixteen bytes
// to seven. It will panic if we don't do this.
dst[..7].copy_from_str(src);

assert_eq!(src, "Saludos");
assert_eq!(dst, "Saludos, Jürgen");
```

Rust enforces that there can only be one mutable reference with no
immutable references to a particular piece of data in a particular
scope. Because of this, attempting to use `copy_from_str` on a
single string will result in a compile failure:

[ⓘ](# "This example deliberately fails to compile")

```
#![feature(str_copy_from_str)]
let mut string = String::from("Abcde");

string[..2].copy_from_str(&string[3..]); // compile fail!
```

To work around this, we can use [`split_at_mut`](primitive.str.html#method.split_at_mut "method str::split_at_mut") to create two distinct
sub-slices from a string:

```
#![feature(str_copy_from_str)]
let mut string = String::from("Abcde");

{
    let (left, right) = string.split_at_mut(2);
    left.copy_from_str(&right[1..]);
}

assert_eq!(string, "decde");
```

1.80.0 (const: 1.80.0) · [Source](../src/core/str/mod.rs.html#3052-3056)

#### pub const fn [trim\_ascii\_start](#method.trim_ascii_start)(&self) -> &[str](primitive.str.html)

Returns a string slice with leading ASCII whitespace removed.

‘Whitespace’ refers to the definition used by
[`u8::is_ascii_whitespace`](primitive.u8.html#method.is_ascii_whitespace "method u8::is_ascii_whitespace"). Importantly, this definition excludes
the U+000B code point even though it has the Unicode [`White_Space`](https://www.unicode.org/reports/tr44/#White_Space) property
and is removed by [`str::trim_start`](primitive.str.html#method.trim_start "method str::trim_start").

##### [§](#examples-68)Examples

```
assert_eq!(" \t \u{3000}hello world\n".trim_ascii_start(), "\u{3000}hello world\n");
assert_eq!("  ".trim_ascii_start(), "");
assert_eq!("".trim_ascii_start(), "");
```

1.80.0 (const: 1.80.0) · [Source](../src/core/str/mod.rs.html#3080-3084)

#### pub const fn [trim\_ascii\_end](#method.trim_ascii_end)(&self) -> &[str](primitive.str.html)

Returns a string slice with trailing ASCII whitespace removed.

‘Whitespace’ refers to the definition used by
[`u8::is_ascii_whitespace`](primitive.u8.html#method.is_ascii_whitespace "method u8::is_ascii_whitespace"). Importantly, this definition excludes
the U+000B code point even though it has the Unicode [`White_Space`](https://www.unicode.org/reports/tr44/#White_Space) property
and is removed by [`str::trim_end`](primitive.str.html#method.trim_end "method str::trim_end").

##### [§](#examples-69)Examples

```
assert_eq!("\r hello world\u{3000}\n ".trim_ascii_end(), "\r hello world\u{3000}");
assert_eq!("  ".trim_ascii_end(), "");
assert_eq!("".trim_ascii_end(), "");
```

1.80.0 (const: 1.80.0) · [Source](../src/core/str/mod.rs.html#3109-3113)

#### pub const fn [trim\_ascii](#method.trim_ascii)(&self) -> &[str](primitive.str.html)

Returns a string slice with leading and trailing ASCII whitespace
removed.

‘Whitespace’ refers to the definition used by
[`u8::is_ascii_whitespace`](primitive.u8.html#method.is_ascii_whitespace "method u8::is_ascii_whitespace"). Importantly, this definition excludes
the U+000B code point even though it has the Unicode [`White_Space`](https://www.unicode.org/reports/tr44/#White_Space) property
and is removed by [`str::trim`](primitive.str.html#method.trim "method str::trim").

##### [§](#examples-70)Examples

```
assert_eq!("\r hello world\n ".trim_ascii(), "hello world");
assert_eq!("  ".trim_ascii(), "");
assert_eq!("".trim_ascii(), "");
```

1.34.0 · [Source](../src/core/str/mod.rs.html#3149-3151)

#### pub fn [escape\_debug](#method.escape_debug)(&self) -> [EscapeDebug](str/struct.EscapeDebug.html "struct core::str::EscapeDebug")<'\_> [ⓘ](#)

Returns an iterator that escapes each char in `self` with [`char::escape_debug`](primitive.char.html#method.escape_debug "method char::escape_debug").

##### [§](#examples-71)Examples

As an iterator:

```
for c in "❤\n!".escape_debug() {
    print!("{c}");
}
println!();
```

Using `println!` directly:

```
println!("{}", "❤\n!".escape_debug());
```

Both are equivalent to:

```
println!("❤\\n!");
```

Using `to_string`:

```
assert_eq!("❤\n!".escape_debug().to_string(), "❤\\n!");
```

1.34.0 · [Source](../src/core/str/mod.rs.html#3187-3189)

#### pub fn [escape\_default](#method.escape_default)(&self) -> [EscapeDefault](str/struct.EscapeDefault.html "struct core::str::EscapeDefault")<'\_> [ⓘ](#)

Returns an iterator that escapes each char in `self` with [`char::escape_default`](primitive.char.html#method.escape_default "method char::escape_default").

##### [§](#examples-72)Examples

As an iterator:

```
for c in "❤\n!".escape_default() {
    print!("{c}");
}
println!();
```

Using `println!` directly:

```
println!("{}", "❤\n!".escape_default());
```

Both are equivalent to:

```
println!("\\u{{2764}}\\n!");
```

Using `to_string`:

```
assert_eq!("❤\n!".escape_default().to_string(), "\\u{2764}\\n!");
```

1.34.0 · [Source](../src/core/str/mod.rs.html#3225-3227)

#### pub fn [escape\_unicode](#method.escape_unicode)(&self) -> [EscapeUnicode](str/struct.EscapeUnicode.html "struct core::str::EscapeUnicode")<'\_> [ⓘ](#)

Returns an iterator that escapes each char in `self` with [`char::escape_unicode`](primitive.char.html#method.escape_unicode "method char::escape_unicode").

##### [§](#examples-73)Examples

As an iterator:

```
for c in "❤\n!".escape_unicode() {
    print!("{c}");
}
println!();
```

Using `println!` directly:

```
println!("{}", "❤\n!".escape_unicode());
```

Both are equivalent to:

```
println!("\\u{{2764}}\\u{{a}}\\u{{21}}");
```

Using `to_string`:

```
assert_eq!("❤\n!".escape_unicode().to_string(), "\\u{2764}\\u{a}\\u{21}");
```

1.98.0 · [Source](../src/core/str/mod.rs.html#3258-3260)

#### pub fn [substr\_range](#method.substr_range)(&self, substr: &[str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<[Range](range/struct.Range.html "struct core::range::Range")<[usize](primitive.usize.html)>>

Returns the range that a substring points to.

Returns `None` if `substr` does not point within `self`.

Unlike [`str::find`](primitive.str.html#method.find "method str::find"), **this does not search through the string**.
Instead, it uses pointer arithmetic to find where in the string
`substr` is derived from.

This is useful for extending [`str::split`](primitive.str.html#method.split "method str::split") and similar methods.

Note that this method may return false positives (typically either
`Some(0..0)` or `Some(self.len()..self.len())`) if `substr` is a
zero-length `str` that points at the beginning or end of another,
independent, `str`.

##### [§](#examples-74)Examples

```
use core::range::Range;

let data = "a, b, b, a";
let mut iter = data.split(", ").map(|s| data.substr_range(s).unwrap());

assert_eq!(iter.next(), Some(Range { start: 0, end: 1 }));
assert_eq!(iter.next(), Some(Range { start: 3, end: 4 }));
assert_eq!(iter.next(), Some(Range { start: 6, end: 7 }));
assert_eq!(iter.next(), Some(Range { start: 9, end: 10 }));
```

[Source](../src/core/str/mod.rs.html#3269-3271)

#### pub const fn [as\_str](#method.as_str)(&self) -> &[str](primitive.str.html)

🔬This is a nightly-only experimental API. (`str_as_str` [#130366](https://github.com/rust-lang/rust/issues/130366))

Returns the same string as a string slice `&str`.

This method is redundant when used directly on `&str`, but
it helps dereferencing other string-like types to string slices,
for example references to `Box<str>` or `Arc<str>`.

Trait Implementations[§](#trait-implementations)
------------------------------------------------

1.65.0 · [Source](../src/core/str/mod.rs.html#3356)[§](#impl-Error-for-%26str)

### impl ![Error](error/trait.Error.html "trait core::error::Error") for &[str](primitive.str.html)

1.51.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143773 "Tracking issue for const_convert")) · [Source](../src/core/convert/mod.rs.html#859-864)[§](#impl-AsMut%3Cstr%3E-for-str)

### impl [AsMut](convert/trait.AsMut.html "trait core::convert::AsMut")<[str](primitive.str.html)> for [str](primitive.str.html)

[Source](../src/core/convert/mod.rs.html#861-863)[§](#method.as_mut)

#### fn [as\_mut](convert/trait.AsMut.html#tymethod.as_mut)(&mut self) -> &mut [str](primitive.str.html)

Converts this type into a mutable reference of the (usually inferred) input type.

[Source](../src/core/bstr/mod.rs.html#282-287)[§](#impl-AsRef%3CByteStr%3E-for-str)

### impl [AsRef](convert/trait.AsRef.html "trait core::convert::AsRef")<[ByteStr](bstr/struct.ByteStr.html "struct core::bstr::ByteStr")> for [str](primitive.str.html)

[Source](../src/core/bstr/mod.rs.html#284-286)[§](#method.as_ref)

#### fn [as\_ref](convert/trait.AsRef.html#tymethod.as_ref)(&self) -> &[ByteStr](bstr/struct.ByteStr.html "struct core::bstr::ByteStr")

Converts this type into a shared reference of the (usually inferred) input type.

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143773 "Tracking issue for const_convert")) · [Source](../src/core/str/mod.rs.html#3276-3281)[§](#impl-AsRef%3C%5Bu8%5D%3E-for-str)

### impl [AsRef](convert/trait.AsRef.html "trait core::convert::AsRef")<[[u8](primitive.u8.html)]> for [str](primitive.str.html)

[Source](../src/core/str/mod.rs.html#3278-3280)[§](#method.as_ref-1)

#### fn [as\_ref](convert/trait.AsRef.html#tymethod.as_ref)(&self) -> &[[u8](primitive.u8.html)]

Converts this type into a shared reference of the (usually inferred) input type.

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143773 "Tracking issue for const_convert")) · [Source](../src/core/convert/mod.rs.html#850-855)[§](#impl-AsRef%3Cstr%3E-for-str)

### impl [AsRef](convert/trait.AsRef.html "trait core::convert::AsRef")<[str](primitive.str.html)> for [str](primitive.str.html)

[Source](../src/core/convert/mod.rs.html#852-854)[§](#method.as_ref-2)

#### fn [as\_ref](convert/trait.AsRef.html#tymethod.as_ref)(&self) -> &[str](primitive.str.html)

Converts this type into a shared reference of the (usually inferred) input type.

[Source](../src/core/clone.rs.html#668-675)[§](#impl-CloneToUninit-for-str)

### impl [CloneToUninit](clone/trait.CloneToUninit.html "trait core::clone::CloneToUninit") for [str](primitive.str.html)

[Source](../src/core/clone.rs.html#671-674)[§](#method.clone_to_uninit)

#### unsafe fn [clone\_to\_uninit](clone/trait.CloneToUninit.html#tymethod.clone_to_uninit)(&self, dest: [\*mut](primitive.pointer.html) [u8](primitive.u8.html))

🔬This is a nightly-only experimental API. (`clone_to_uninit` [#126799](https://github.com/rust-lang/rust/issues/126799))

Performs copy-assignment from `self` to `dest`. [Read more](clone/trait.CloneToUninit.html#tymethod.clone_to_uninit)

[Source](../src/core/marker.rs.html#1130-1137)[§](#impl-ConstParamTy_-for-str)

### impl [ConstParamTy\_](marker/trait.ConstParamTy_.html "trait core::marker::ConstParamTy_") for [str](primitive.str.html)

1.0.0 · [Source](../src/core/fmt/mod.rs.html#2916-2961)[§](#impl-Debug-for-str)

### impl [Debug](fmt/trait.Debug.html "trait core::fmt::Debug") for [str](primitive.str.html)

[Source](../src/core/fmt/mod.rs.html#2917-2960)[§](#method.fmt)

#### fn [fmt](fmt/trait.Debug.html#tymethod.fmt)(&self, f: &mut [Formatter](fmt/struct.Formatter.html "struct core::fmt::Formatter")<'\_>) -> [Result](fmt/type.Result.html "type core::fmt::Result")

Formats the value using the given formatter. [Read more](fmt/trait.Debug.html#tymethod.fmt)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143894 "Tracking issue for const_default")) · [Source](../src/core/str/mod.rs.html#3285-3291)[§](#impl-Default-for-%26str)

### impl [Default](default/trait.Default.html "trait core::default::Default") for &[str](primitive.str.html)

[Source](../src/core/str/mod.rs.html#3288-3290)[§](#method.default)

#### fn [default](default/trait.Default.html#tymethod.default)() -> Self

Creates an empty str

1.28.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143894 "Tracking issue for const_default")) · [Source](../src/core/str/mod.rs.html#3295-3302)[§](#impl-Default-for-%26mut+str)

### impl [Default](default/trait.Default.html "trait core::default::Default") for &mut [str](primitive.str.html)

[Source](../src/core/str/mod.rs.html#3298-3301)[§](#method.default-1)

#### fn [default](default/trait.Default.html#tymethod.default)() -> Self

Creates an empty mutable str

1.0.0 · [Source](../src/core/fmt/mod.rs.html#2964-2968)[§](#impl-Display-for-str)

### impl [Display](fmt/trait.Display.html "trait core::fmt::Display") for [str](primitive.str.html)

[Source](../src/core/fmt/mod.rs.html#2965-2967)[§](#method.fmt-1)

#### fn [fmt](fmt/trait.Display.html#tymethod.fmt)(&self, f: &mut [Formatter](fmt/struct.Formatter.html "struct core::fmt::Formatter")<'\_>) -> [Result](fmt/type.Result.html "type core::fmt::Result")

Formats the value using the given formatter. [Read more](fmt/trait.Display.html#tymethod.fmt)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/str/traits.rs.html#37)[§](#impl-Eq-for-str)

### impl [Eq](cmp/trait.Eq.html "trait core::cmp::Eq") for [str](primitive.str.html)

1.0.0 · [Source](../src/core/hash/mod.rs.html#863-868)[§](#impl-Hash-for-str)

### impl [Hash](hash/trait.Hash.html "trait core::hash::Hash") for [str](primitive.str.html)

[Source](../src/core/hash/mod.rs.html#865-867)[§](#method.hash)

#### fn [hash](hash/trait.Hash.html#tymethod.hash)<H: [Hasher](hash/trait.Hasher.html "trait core::hash::Hasher")>(&self, state: [&mut H](primitive.reference.html))

Feeds this value into the given [`Hasher`](hash/trait.Hasher.html "trait core::hash::Hasher"). [Read more](hash/trait.Hash.html#tymethod.hash)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143775 "Tracking issue for const_index")) · [Source](../src/core/str/traits.rs.html#57-67)[§](#impl-Index%3CI%3E-for-str)

### impl<I> [Index](ops/trait.Index.html "trait core::ops::Index")<I> for [str](primitive.str.html) where I: [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)>,

[Source](../src/core/str/traits.rs.html#61)[§](#associatedtype.Output)

#### type [Output](ops/trait.Index.html#associatedtype.Output) = <I as [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)>>::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

The returned type after indexing.

[Source](../src/core/str/traits.rs.html#64-66)[§](#method.index)

#### fn [index](ops/trait.Index.html#tymethod.index)(&self, index: I) -> &I::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

Performs the indexing (`container[index]`) operation. [Read more](ops/trait.Index.html#tymethod.index)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143775 "Tracking issue for const_index")) · [Source](../src/core/str/traits.rs.html#71-79)[§](#impl-IndexMut%3CI%3E-for-str)

### impl<I> [IndexMut](ops/trait.IndexMut.html "trait core::ops::IndexMut")<I> for [str](primitive.str.html) where I: [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)>,

[Source](../src/core/str/traits.rs.html#76-78)[§](#method.index_mut)

#### fn [index\_mut](ops/trait.IndexMut.html#tymethod.index_mut)(&mut self, index: I) -> &mut I::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

Performs the mutable indexing (`container[index]`) operation. [Read more](ops/trait.IndexMut.html#tymethod.index_mut)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/str/traits.rs.html#19-24)[§](#impl-Ord-for-str)

### impl [Ord](cmp/trait.Ord.html "trait core::cmp::Ord") for [str](primitive.str.html)

Implements ordering of strings.

Strings are ordered [lexicographically](cmp/trait.Ord.html#lexicographical-comparison "trait core::cmp::Ord") by their byte values. This orders Unicode code
points based on their positions in the code charts. This is not necessarily the same as
“alphabetical” order, which varies by language and locale. Sorting strings according to
culturally-accepted standards requires locale-specific data that is outside the scope of
the `str` type.

[Source](../src/core/str/traits.rs.html#21-23)[§](#method.cmp)

#### fn [cmp](cmp/trait.Ord.html#tymethod.cmp)(&self, other: &[str](primitive.str.html)) -> [Ordering](cmp/enum.Ordering.html "enum core::cmp::Ordering")

This method returns an [`Ordering`](cmp/enum.Ordering.html "enum core::cmp::Ordering") between `self` and `other`. [Read more](cmp/trait.Ord.html#tymethod.cmp)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/str/traits.rs.html#28-33)[§](#impl-PartialEq-for-str)

### impl [PartialEq](cmp/trait.PartialEq.html "trait core::cmp::PartialEq") for [str](primitive.str.html)

[Source](../src/core/str/traits.rs.html#30-32)[§](#method.eq)

#### fn [eq](cmp/trait.PartialEq.html#tymethod.eq)(&self, other: &[str](primitive.str.html)) -> [bool](primitive.bool.html)

Equality operator `==`. [Read more](cmp/trait.PartialEq.html#tymethod.eq)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#278-280)[§](#method.ne)

#### fn [ne](cmp/trait.PartialEq.html#method.ne)(&self, other: [&Rhs](primitive.reference.html)) -> [bool](primitive.bool.html)

Inequality operator `!=`. [Read more](cmp/trait.PartialEq.html#method.ne)

[Source](../src/core/bstr/traits.rs.html#141)[§](#impl-PartialEq%3C%26str%3E-for-ByteStr)

### impl [PartialEq](cmp/trait.PartialEq.html "trait core::cmp::PartialEq")<&[str](primitive.str.html)> for [ByteStr](bstr/struct.ByteStr.html "struct core::bstr::ByteStr")

[Source](../src/core/bstr/traits.rs.html#141)[§](#method.eq-1)

#### fn [eq](cmp/trait.PartialEq.html#tymethod.eq)(&self, other: &&[str](primitive.str.html)) -> [bool](primitive.bool.html)

Equality operator `==`. [Read more](cmp/trait.PartialEq.html#tymethod.eq)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#278-280)[§](#method.ne-1)

#### fn [ne](cmp/trait.PartialEq.html#method.ne)(&self, other: [&Rhs](primitive.reference.html)) -> [bool](primitive.bool.html)

Inequality operator `!=`. [Read more](cmp/trait.PartialEq.html#method.ne)

[Source](../src/core/bstr/traits.rs.html#139)[§](#impl-PartialEq%3CByteStr%3E-for-str)

### impl [PartialEq](cmp/trait.PartialEq.html "trait core::cmp::PartialEq")<[ByteStr](bstr/struct.ByteStr.html "struct core::bstr::ByteStr")> for [str](primitive.str.html)

[Source](../src/core/bstr/traits.rs.html#139)[§](#method.eq-2)

#### fn [eq](cmp/trait.PartialEq.html#tymethod.eq)(&self, other: &[ByteStr](bstr/struct.ByteStr.html "struct core::bstr::ByteStr")) -> [bool](primitive.bool.html)

Equality operator `==`. [Read more](cmp/trait.PartialEq.html#tymethod.eq)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#278-280)[§](#method.ne-2)

#### fn [ne](cmp/trait.PartialEq.html#method.ne)(&self, other: [&Rhs](primitive.reference.html)) -> [bool](primitive.bool.html)

Inequality operator `!=`. [Read more](cmp/trait.PartialEq.html#method.ne)

[Source](../src/core/bstr/traits.rs.html#141)[§](#impl-PartialEq%3CByteStr%3E-for-%26str)

### impl [PartialEq](cmp/trait.PartialEq.html "trait core::cmp::PartialEq")<[ByteStr](bstr/struct.ByteStr.html "struct core::bstr::ByteStr")> for &[str](primitive.str.html)

[Source](../src/core/bstr/traits.rs.html#141)[§](#method.eq-3)

#### fn [eq](cmp/trait.PartialEq.html#tymethod.eq)(&self, other: &[ByteStr](bstr/struct.ByteStr.html "struct core::bstr::ByteStr")) -> [bool](primitive.bool.html)

Equality operator `==`. [Read more](cmp/trait.PartialEq.html#tymethod.eq)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#278-280)[§](#method.ne-3)

#### fn [ne](cmp/trait.PartialEq.html#method.ne)(&self, other: [&Rhs](primitive.reference.html)) -> [bool](primitive.bool.html)

Inequality operator `!=`. [Read more](cmp/trait.PartialEq.html#method.ne)

[Source](../src/core/bstr/traits.rs.html#139)[§](#impl-PartialEq%3Cstr%3E-for-ByteStr)

### impl [PartialEq](cmp/trait.PartialEq.html "trait core::cmp::PartialEq")<[str](primitive.str.html)> for [ByteStr](bstr/struct.ByteStr.html "struct core::bstr::ByteStr")

[Source](../src/core/bstr/traits.rs.html#139)[§](#method.eq-4)

#### fn [eq](cmp/trait.PartialEq.html#tymethod.eq)(&self, other: &[str](primitive.str.html)) -> [bool](primitive.bool.html)

Equality operator `==`. [Read more](cmp/trait.PartialEq.html#tymethod.eq)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#278-280)[§](#method.ne-4)

#### fn [ne](cmp/trait.PartialEq.html#method.ne)(&self, other: [&Rhs](primitive.reference.html)) -> [bool](primitive.bool.html)

Inequality operator `!=`. [Read more](cmp/trait.PartialEq.html#method.ne)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/str/traits.rs.html#48-53)[§](#impl-PartialOrd-for-str)

### impl [PartialOrd](cmp/trait.PartialOrd.html "trait core::cmp::PartialOrd") for [str](primitive.str.html)

Implements comparison operations on strings.

Strings are compared [lexicographically](cmp/trait.Ord.html#lexicographical-comparison "trait core::cmp::Ord") by their byte values. This compares Unicode code
points based on their positions in the code charts. This is not necessarily the same as
“alphabetical” order, which varies by language and locale. Comparing strings according to
culturally-accepted standards requires locale-specific data that is outside the scope of
the `str` type.

[Source](../src/core/str/traits.rs.html#50-52)[§](#method.partial_cmp)

#### fn [partial\_cmp](cmp/trait.PartialOrd.html#tymethod.partial_cmp)(&self, other: &[str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<[Ordering](cmp/enum.Ordering.html "enum core::cmp::Ordering")>

This method returns an ordering between `self` and `other` values if one exists. [Read more](cmp/trait.PartialOrd.html#tymethod.partial_cmp)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#1502-1504)[§](#method.lt)

#### fn [lt](cmp/trait.PartialOrd.html#method.lt)(&self, other: [&Rhs](primitive.reference.html)) -> [bool](primitive.bool.html)

Tests less than (for `self` and `other`) and is used by the `<` operator. [Read more](cmp/trait.PartialOrd.html#method.lt)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#1520-1522)[§](#method.le)

#### fn [le](cmp/trait.PartialOrd.html#method.le)(&self, other: [&Rhs](primitive.reference.html)) -> [bool](primitive.bool.html)

Tests less than or equal to (for `self` and `other`) and is used by the
`<=` operator. [Read more](cmp/trait.PartialOrd.html#method.le)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#1538-1540)[§](#method.gt)

#### fn [gt](cmp/trait.PartialOrd.html#method.gt)(&self, other: [&Rhs](primitive.reference.html)) -> [bool](primitive.bool.html)

Tests greater than (for `self` and `other`) and is used by the `>`
operator. [Read more](cmp/trait.PartialOrd.html#method.gt)

1.0.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143800 "Tracking issue for const_cmp")) · [Source](../src/core/cmp.rs.html#1556-1558)[§](#method.ge)

#### fn [ge](cmp/trait.PartialOrd.html#method.ge)(&self, other: [&Rhs](primitive.reference.html)) -> [bool](primitive.bool.html)

Tests greater than or equal to (for `self` and `other`) and is used by
the `>=` operator. [Read more](cmp/trait.PartialOrd.html#method.ge)

[Source](../src/core/str/pattern.rs.html#973-1056)[§](#impl-Pattern-for-%26str)

### impl<'b> [Pattern](str/pattern/trait.Pattern.html "trait core::str::pattern::Pattern") for &'b [str](primitive.str.html)

Non-allocating substring search.

Will handle the pattern `""` as returning empty matches at each character
boundary.

#### [§](#examples-75)Examples

```
assert_eq!("Hello world".find("world"), Some(6));
```

[Source](../src/core/str/pattern.rs.html#983-985)[§](#method.is_prefix_of)

#### fn [is\_prefix\_of](str/pattern/trait.Pattern.html#method.is_prefix_of)(self, haystack: &[str](primitive.str.html)) -> [bool](primitive.bool.html)

🔬This is a nightly-only experimental API. (`pattern` [#27721](https://github.com/rust-lang/rust/issues/27721))

Checks whether the pattern matches at the front of the haystack.

[Source](../src/core/str/pattern.rs.html#989-1015)[§](#method.is_contained_in)

#### fn [is\_contained\_in](str/pattern/trait.Pattern.html#method.is_contained_in)(self, haystack: &[str](primitive.str.html)) -> [bool](primitive.bool.html)

🔬This is a nightly-only experimental API. (`pattern` [#27721](https://github.com/rust-lang/rust/issues/27721))

Checks whether the pattern matches anywhere in the haystack

[Source](../src/core/str/pattern.rs.html#1019-1026)[§](#method.strip_prefix_of)

#### fn [strip\_prefix\_of](str/pattern/trait.Pattern.html#method.strip_prefix_of)(self, haystack: &[str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&[str](primitive.str.html)>

🔬This is a nightly-only experimental API. (`pattern` [#27721](https://github.com/rust-lang/rust/issues/27721))

Removes the pattern from the front of haystack, if it matches.

[Source](../src/core/str/pattern.rs.html#1030-1035)[§](#method.is_suffix_of)

#### fn [is\_suffix\_of](str/pattern/trait.Pattern.html#method.is_suffix_of)<'a>(self, haystack: &'a [str](primitive.str.html)) -> [bool](primitive.bool.html) where Self::[Searcher](str/pattern/trait.Pattern.html#associatedtype.Searcher "type core::str::pattern::Pattern::Searcher")<'a>: [ReverseSearcher](str/pattern/trait.ReverseSearcher.html "trait core::str::pattern::ReverseSearcher")<'a>,

🔬This is a nightly-only experimental API. (`pattern` [#27721](https://github.com/rust-lang/rust/issues/27721))

Checks whether the pattern matches at the back of the haystack.

[Source](../src/core/str/pattern.rs.html#1039-1050)[§](#method.strip_suffix_of)

#### fn [strip\_suffix\_of](str/pattern/trait.Pattern.html#method.strip_suffix_of)<'a>(self, haystack: &'a [str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&'a [str](primitive.str.html)> where Self::[Searcher](str/pattern/trait.Pattern.html#associatedtype.Searcher "type core::str::pattern::Pattern::Searcher")<'a>: [ReverseSearcher](str/pattern/trait.ReverseSearcher.html "trait core::str::pattern::ReverseSearcher")<'a>,

🔬This is a nightly-only experimental API. (`pattern` [#27721](https://github.com/rust-lang/rust/issues/27721))

Removes the pattern from the back of haystack, if it matches.

[Source](../src/core/str/pattern.rs.html#974)[§](#associatedtype.Searcher)

#### type [Searcher](str/pattern/trait.Pattern.html#associatedtype.Searcher)<'a> = [StrSearcher](str/pattern/struct.StrSearcher.html "struct core::str::pattern::StrSearcher")<'a, 'b>

🔬This is a nightly-only experimental API. (`pattern` [#27721](https://github.com/rust-lang/rust/issues/27721))

Associated searcher for this pattern

[Source](../src/core/str/pattern.rs.html#977-979)[§](#method.into_searcher)

#### fn [into\_searcher](str/pattern/trait.Pattern.html#tymethod.into_searcher)(self, haystack: &[str](primitive.str.html)) -> [StrSearcher](str/pattern/struct.StrSearcher.html "struct core::str::pattern::StrSearcher")<'\_, 'b>

🔬This is a nightly-only experimental API. (`pattern` [#27721](https://github.com/rust-lang/rust/issues/27721))

Constructs the associated searcher from
`self` and the `haystack` to search in.

[Source](../src/core/str/pattern.rs.html#1053-1055)[§](#method.as_utf8_pattern)

#### fn [as\_utf8\_pattern](str/pattern/trait.Pattern.html#method.as_utf8_pattern)(&self) -> [Option](option/enum.Option.html "enum core::option::Option")<[Utf8Pattern](str/pattern/enum.Utf8Pattern.html "enum core::str::pattern::Utf8Pattern")<'\_>>

🔬This is a nightly-only experimental API. (`pattern` [#27721](https://github.com/rust-lang/rust/issues/27721))

Returns the pattern as UTF-8 if possible.

1.20.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143775 "Tracking issue for const_index")) · [Source](../src/core/str/traits.rs.html#95-121)[§](#impl-SliceIndex%3Cstr%3E-for-RangeFull)

### impl [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)> for [RangeFull](ops/struct.RangeFull.html "struct core::ops::RangeFull")

Implements substring slicing with syntax `&self[..]` or `&mut self[..]`.

Returns a slice of the whole string, i.e., returns `&self` or `&mut self`. Equivalent to `&self[0 .. len]` or `&mut self[0 .. len]`. Unlike
other indexing operations, this can never panic.

This operation is *O*(1).

Prior to 1.20.0, these indexing operations were still supported by
direct implementation of `Index` and `IndexMut`.

Equivalent to `&self[0 .. len]` or `&mut self[0 .. len]`.

[Source](../src/core/str/traits.rs.html#96)[§](#associatedtype.Output-1)

#### type [Output](slice/trait.SliceIndex.html#associatedtype.Output) = [str](primitive.str.html)

The output type returned by methods.

[Source](../src/core/str/traits.rs.html#98-100)[§](#method.get-1)

#### fn [get](slice/trait.SliceIndex.html#tymethod.get)(self, slice: &[str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#102-104)[§](#method.get_mut-1)

#### fn [get\_mut](slice/trait.SliceIndex.html#tymethod.get_mut)(self, slice: &mut [str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#106-108)[§](#method.get_unchecked-1)

#### unsafe fn [get\_unchecked](slice/trait.SliceIndex.html#tymethod.get_unchecked)(self, slice: [\*const](primitive.pointer.html) [str](primitive.str.html)) -> [\*const](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked)

[Source](../src/core/str/traits.rs.html#110-112)[§](#method.get_unchecked_mut-1)

#### unsafe fn [get\_unchecked\_mut](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)(self, slice: [\*mut](primitive.pointer.html) [str](primitive.str.html)) -> [\*mut](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)

[Source](../src/core/str/traits.rs.html#114-116)[§](#method.index-1)

#### fn [index](slice/trait.SliceIndex.html#tymethod.index)(self, slice: &[str](primitive.str.html)) -> &Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, panicking
if out of bounds.

[Source](../src/core/str/traits.rs.html#118-120)[§](#method.index_mut-1)

#### fn [index\_mut](slice/trait.SliceIndex.html#tymethod.index_mut)(self, slice: &mut [str](primitive.str.html)) -> &mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, panicking
if out of bounds.

1.20.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143775 "Tracking issue for const_index")) · [Source](../src/core/str/traits.rs.html#189-256)[§](#impl-SliceIndex%3Cstr%3E-for-Range%3Cusize%3E)

### impl [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)> for [Range](ops/struct.Range.html "struct core::ops::Range")<[usize](primitive.usize.html)>

Implements substring slicing with syntax `&self[begin .. end]` or `&mut self[begin .. end]`.

Returns a slice of the given string from the byte range
[`begin`, `end`).

This operation is *O*(1).

Prior to 1.20.0, these indexing operations were still supported by
direct implementation of `Index` and `IndexMut`.

#### [§](#panics-3)Panics

Panics if `begin` or `end` does not point to the starting byte offset of
a character (as defined by `is_char_boundary`), if `begin > end`, or if
`end > len`.

#### [§](#examples-76)Examples

```
let s = "Löwe 老虎 Léopard";
assert_eq!(&s[0 .. 1], "L");

assert_eq!(&s[1 .. 9], "öwe 老");

// these will panic:
// byte 2 lies within `ö`:
// &s[2 ..3];

// byte 8 lies within `老`
// &s[1 .. 8];

// byte 100 is outside the string
// &s[3 .. 100];
```

[Source](../src/core/str/traits.rs.html#190)[§](#associatedtype.Output-2)

#### type [Output](slice/trait.SliceIndex.html#associatedtype.Output) = [str](primitive.str.html)

The output type returned by methods.

[Source](../src/core/str/traits.rs.html#192-194)[§](#method.get-2)

#### fn [get](slice/trait.SliceIndex.html#tymethod.get)(self, slice: &[str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#196-198)[§](#method.get_mut-2)

#### fn [get\_mut](slice/trait.SliceIndex.html#tymethod.get_mut)(self, slice: &mut [str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#201-226)[§](#method.get_unchecked-2)

#### unsafe fn [get\_unchecked](slice/trait.SliceIndex.html#tymethod.get_unchecked)(self, slice: [\*const](primitive.pointer.html) [str](primitive.str.html)) -> [\*const](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked)

[Source](../src/core/str/traits.rs.html#229-247)[§](#method.get_unchecked_mut-2)

#### unsafe fn [get\_unchecked\_mut](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)(self, slice: [\*mut](primitive.pointer.html) [str](primitive.str.html)) -> [\*mut](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)

[Source](../src/core/str/traits.rs.html#249-251)[§](#method.index-2)

#### fn [index](slice/trait.SliceIndex.html#tymethod.index)(self, slice: &[str](primitive.str.html)) -> &Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, panicking
if out of bounds.

[Source](../src/core/str/traits.rs.html#253-255)[§](#method.index_mut-2)

#### fn [index\_mut](slice/trait.SliceIndex.html#tymethod.index_mut)(self, slice: &mut [str](primitive.str.html)) -> &mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, panicking
if out of bounds.

1.96.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143775 "Tracking issue for const_index")) · [Source](../src/core/str/traits.rs.html#260-351)[§](#impl-SliceIndex%3Cstr%3E-for-Range%3Cusize%3E-1)

### impl [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)> for [Range](range/struct.Range.html "struct core::range::Range")<[usize](primitive.usize.html)>

[Source](../src/core/str/traits.rs.html#261)[§](#associatedtype.Output-3)

#### type [Output](slice/trait.SliceIndex.html#associatedtype.Output) = [str](primitive.str.html)

The output type returned by methods.

[Source](../src/core/str/traits.rs.html#263-272)[§](#method.get-3)

#### fn [get](slice/trait.SliceIndex.html#tymethod.get)(self, slice: &[str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#274-282)[§](#method.get_mut-3)

#### fn [get\_mut](slice/trait.SliceIndex.html#tymethod.get_mut)(self, slice: &mut [str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#285-310)[§](#method.get_unchecked-3)

#### unsafe fn [get\_unchecked](slice/trait.SliceIndex.html#tymethod.get_unchecked)(self, slice: [\*const](primitive.pointer.html) [str](primitive.str.html)) -> [\*const](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked)

[Source](../src/core/str/traits.rs.html#313-331)[§](#method.get_unchecked_mut-3)

#### unsafe fn [get\_unchecked\_mut](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)(self, slice: [\*mut](primitive.pointer.html) [str](primitive.str.html)) -> [\*mut](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)

[Source](../src/core/str/traits.rs.html#333-339)[§](#method.index-3)

#### fn [index](slice/trait.SliceIndex.html#tymethod.index)(self, slice: &[str](primitive.str.html)) -> &Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, panicking
if out of bounds.

[Source](../src/core/str/traits.rs.html#341-350)[§](#method.index_mut-3)

#### fn [index\_mut](slice/trait.SliceIndex.html#tymethod.index_mut)(self, slice: &mut [str](primitive.str.html)) -> &mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, panicking
if out of bounds.

1.73.0 · [Source](../src/core/str/traits.rs.html#367-403)[§](#impl-SliceIndex%3Cstr%3E-for-(Bound%3Cusize%3E,+Bound%3Cusize%3E))

### impl [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)> for ([Bound](ops/enum.Bound.html "enum core::ops::Bound")<[usize](primitive.usize.html)>, [Bound](ops/enum.Bound.html "enum core::ops::Bound")<[usize](primitive.usize.html)>)

Implements substring slicing for arbitrary bounds.

Returns a slice of the given string bounded by the byte indices
provided by each bound.

This operation is *O*(1).

#### [§](#panics-4)Panics

Panics if `begin` or `end` (if it exists and once adjusted for
inclusion/exclusion) does not point to the starting byte offset of
a character (as defined by `is_char_boundary`), if `begin > end`, or if
`end > len`.

[Source](../src/core/str/traits.rs.html#368)[§](#associatedtype.Output-4)

#### type [Output](slice/trait.SliceIndex.html#associatedtype.Output) = [str](primitive.str.html)

The output type returned by methods.

[Source](../src/core/str/traits.rs.html#371-373)[§](#method.get-4)

#### fn [get](slice/trait.SliceIndex.html#tymethod.get)(self, slice: &[str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&[str](primitive.str.html)>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#376-378)[§](#method.get_mut-4)

#### fn [get\_mut](slice/trait.SliceIndex.html#tymethod.get_mut)(self, slice: &mut [str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&mut [str](primitive.str.html)>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#381-385)[§](#method.get_unchecked-4)

#### unsafe fn [get\_unchecked](slice/trait.SliceIndex.html#tymethod.get_unchecked)(self, slice: [\*const](primitive.pointer.html) [str](primitive.str.html)) -> [\*const](primitive.pointer.html) [str](primitive.str.html)

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked)

[Source](../src/core/str/traits.rs.html#388-392)[§](#method.get_unchecked_mut-4)

#### unsafe fn [get\_unchecked\_mut](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)(self, slice: [\*mut](primitive.pointer.html) [str](primitive.str.html)) -> [\*mut](primitive.pointer.html) [str](primitive.str.html)

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)

[Source](../src/core/str/traits.rs.html#395-397)[§](#method.index-4)

#### fn [index](slice/trait.SliceIndex.html#tymethod.index)(self, slice: &[str](primitive.str.html)) -> &[str](primitive.str.html)

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, panicking
if out of bounds.

[Source](../src/core/str/traits.rs.html#400-402)[§](#method.index_mut-4)

#### fn [index\_mut](slice/trait.SliceIndex.html#tymethod.index_mut)(self, slice: &mut [str](primitive.str.html)) -> &mut [str](primitive.str.html)

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, panicking
if out of bounds.

1.20.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143775 "Tracking issue for const_index")) · [Source](../src/core/str/traits.rs.html#422-472)[§](#impl-SliceIndex%3Cstr%3E-for-RangeTo%3Cusize%3E)

### impl [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)> for [RangeTo](ops/struct.RangeTo.html "struct core::ops::RangeTo")<[usize](primitive.usize.html)>

Implements substring slicing with syntax `&self[.. end]` or `&mut self[.. end]`.

Returns a slice of the given string from the byte range [0, `end`).
Equivalent to `&self[0 .. end]` or `&mut self[0 .. end]`.

This operation is *O*(1).

Prior to 1.20.0, these indexing operations were still supported by
direct implementation of `Index` and `IndexMut`.

#### [§](#panics-5)Panics

Panics if `end` does not point to the starting byte offset of a
character (as defined by `is_char_boundary`), or if `end > len`.

[Source](../src/core/str/traits.rs.html#423)[§](#associatedtype.Output-5)

#### type [Output](slice/trait.SliceIndex.html#associatedtype.Output) = [str](primitive.str.html)

The output type returned by methods.

[Source](../src/core/str/traits.rs.html#425-433)[§](#method.get-5)

#### fn [get](slice/trait.SliceIndex.html#tymethod.get)(self, slice: &[str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#435-443)[§](#method.get_mut-5)

#### fn [get\_mut](slice/trait.SliceIndex.html#tymethod.get_mut)(self, slice: &mut [str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#445-448)[§](#method.get_unchecked-5)

#### unsafe fn [get\_unchecked](slice/trait.SliceIndex.html#tymethod.get_unchecked)(self, slice: [\*const](primitive.pointer.html) [str](primitive.str.html)) -> [\*const](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked)

[Source](../src/core/str/traits.rs.html#450-453)[§](#method.get_unchecked_mut-5)

#### unsafe fn [get\_unchecked\_mut](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)(self, slice: [\*mut](primitive.pointer.html) [str](primitive.str.html)) -> [\*mut](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)

[Source](../src/core/str/traits.rs.html#455-461)[§](#method.index-5)

#### fn [index](slice/trait.SliceIndex.html#tymethod.index)(self, slice: &[str](primitive.str.html)) -> &Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, panicking
if out of bounds.

[Source](../src/core/str/traits.rs.html#463-471)[§](#method.index_mut-5)

#### fn [index\_mut](slice/trait.SliceIndex.html#tymethod.index_mut)(self, slice: &mut [str](primitive.str.html)) -> &mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, panicking
if out of bounds.

1.20.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143775 "Tracking issue for const_index")) · [Source](../src/core/str/traits.rs.html#491-543)[§](#impl-SliceIndex%3Cstr%3E-for-RangeFrom%3Cusize%3E)

### impl [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)> for [RangeFrom](ops/struct.RangeFrom.html "struct core::ops::RangeFrom")<[usize](primitive.usize.html)>

Implements substring slicing with syntax `&self[begin ..]` or `&mut self[begin ..]`.

Returns a slice of the given string from the byte range [`begin`, `len`).
Equivalent to `&self[begin .. len]` or `&mut self[begin .. len]`.

This operation is *O*(1).

Prior to 1.20.0, these indexing operations were still supported by
direct implementation of `Index` and `IndexMut`.

#### [§](#panics-6)Panics

Panics if `begin` does not point to the starting byte offset of
a character (as defined by `is_char_boundary`), or if `begin > len`.

[Source](../src/core/str/traits.rs.html#492)[§](#associatedtype.Output-6)

#### type [Output](slice/trait.SliceIndex.html#associatedtype.Output) = [str](primitive.str.html)

The output type returned by methods.

[Source](../src/core/str/traits.rs.html#494-502)[§](#method.get-6)

#### fn [get](slice/trait.SliceIndex.html#tymethod.get)(self, slice: &[str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#504-512)[§](#method.get_mut-6)

#### fn [get\_mut](slice/trait.SliceIndex.html#tymethod.get_mut)(self, slice: &mut [str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#514-518)[§](#method.get_unchecked-6)

#### unsafe fn [get\_unchecked](slice/trait.SliceIndex.html#tymethod.get_unchecked)(self, slice: [\*const](primitive.pointer.html) [str](primitive.str.html)) -> [\*const](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked)

[Source](../src/core/str/traits.rs.html#520-524)[§](#method.get_unchecked_mut-6)

#### unsafe fn [get\_unchecked\_mut](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)(self, slice: [\*mut](primitive.pointer.html) [str](primitive.str.html)) -> [\*mut](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)

[Source](../src/core/str/traits.rs.html#526-532)[§](#method.index-6)

#### fn [index](slice/trait.SliceIndex.html#tymethod.index)(self, slice: &[str](primitive.str.html)) -> &Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, panicking
if out of bounds.

[Source](../src/core/str/traits.rs.html#534-542)[§](#method.index_mut-6)

#### fn [index\_mut](slice/trait.SliceIndex.html#tymethod.index_mut)(self, slice: &mut [str](primitive.str.html)) -> &mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, panicking
if out of bounds.

1.96.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143775 "Tracking issue for const_index")) · [Source](../src/core/str/traits.rs.html#547-599)[§](#impl-SliceIndex%3Cstr%3E-for-RangeFrom%3Cusize%3E-1)

### impl [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)> for [RangeFrom](range/struct.RangeFrom.html "struct core::range::RangeFrom")<[usize](primitive.usize.html)>

[Source](../src/core/str/traits.rs.html#548)[§](#associatedtype.Output-7)

#### type [Output](slice/trait.SliceIndex.html#associatedtype.Output) = [str](primitive.str.html)

The output type returned by methods.

[Source](../src/core/str/traits.rs.html#550-558)[§](#method.get-7)

#### fn [get](slice/trait.SliceIndex.html#tymethod.get)(self, slice: &[str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#560-568)[§](#method.get_mut-7)

#### fn [get\_mut](slice/trait.SliceIndex.html#tymethod.get_mut)(self, slice: &mut [str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#570-574)[§](#method.get_unchecked-7)

#### unsafe fn [get\_unchecked](slice/trait.SliceIndex.html#tymethod.get_unchecked)(self, slice: [\*const](primitive.pointer.html) [str](primitive.str.html)) -> [\*const](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked)

[Source](../src/core/str/traits.rs.html#576-580)[§](#method.get_unchecked_mut-7)

#### unsafe fn [get\_unchecked\_mut](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)(self, slice: [\*mut](primitive.pointer.html) [str](primitive.str.html)) -> [\*mut](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)

[Source](../src/core/str/traits.rs.html#582-588)[§](#method.index-7)

#### fn [index](slice/trait.SliceIndex.html#tymethod.index)(self, slice: &[str](primitive.str.html)) -> &Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, panicking
if out of bounds.

[Source](../src/core/str/traits.rs.html#590-598)[§](#method.index_mut-7)

#### fn [index\_mut](slice/trait.SliceIndex.html#tymethod.index_mut)(self, slice: &mut [str](primitive.str.html)) -> &mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, panicking
if out of bounds.

1.26.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143775 "Tracking issue for const_index")) · [Source](../src/core/str/traits.rs.html#619-673)[§](#impl-SliceIndex%3Cstr%3E-for-RangeInclusive%3Cusize%3E)

### impl [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)> for [RangeInclusive](ops/struct.RangeInclusive.html "struct core::ops::RangeInclusive")<[usize](primitive.usize.html)>

Implements substring slicing with syntax `&self[begin ..= end]` or `&mut self[begin ..= end]`.

Returns a slice of the given string from the byte range
[`begin`, `end`]. Equivalent to `&self [begin .. end + 1]` or `&mut self[begin .. end + 1]`, except if `end` has the maximum value for
`usize`.

This operation is *O*(1).

#### [§](#panics-7)Panics

Panics if `begin` does not point to the starting byte offset of
a character (as defined by `is_char_boundary`), if `end` does not point
to the ending byte offset of a character (`end + 1` is either a starting
byte offset or equal to `len`), if `begin > end`, or if `end >= len`.

[Source](../src/core/str/traits.rs.html#620)[§](#associatedtype.Output-8)

#### type [Output](slice/trait.SliceIndex.html#associatedtype.Output) = [str](primitive.str.html)

The output type returned by methods.

[Source](../src/core/str/traits.rs.html#622-624)[§](#method.get-8)

#### fn [get](slice/trait.SliceIndex.html#tymethod.get)(self, slice: &[str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#626-628)[§](#method.get_mut-8)

#### fn [get\_mut](slice/trait.SliceIndex.html#tymethod.get_mut)(self, slice: &mut [str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#630-633)[§](#method.get_unchecked-8)

#### unsafe fn [get\_unchecked](slice/trait.SliceIndex.html#tymethod.get_unchecked)(self, slice: [\*const](primitive.pointer.html) [str](primitive.str.html)) -> [\*const](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked)

[Source](../src/core/str/traits.rs.html#635-638)[§](#method.get_unchecked_mut-8)

#### unsafe fn [get\_unchecked\_mut](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)(self, slice: [\*mut](primitive.pointer.html) [str](primitive.str.html)) -> [\*mut](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)

[Source](../src/core/str/traits.rs.html#640-655)[§](#method.index-8)

#### fn [index](slice/trait.SliceIndex.html#tymethod.index)(self, slice: &[str](primitive.str.html)) -> &Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, panicking
if out of bounds.

[Source](../src/core/str/traits.rs.html#657-672)[§](#method.index_mut-8)

#### fn [index\_mut](slice/trait.SliceIndex.html#tymethod.index_mut)(self, slice: &mut [str](primitive.str.html)) -> &mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, panicking
if out of bounds.

1.95.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143775 "Tracking issue for const_index")) · [Source](../src/core/str/traits.rs.html#677-705)[§](#impl-SliceIndex%3Cstr%3E-for-RangeInclusive%3Cusize%3E-1)

### impl [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)> for [RangeInclusive](range/struct.RangeInclusive.html "struct core::range::RangeInclusive")<[usize](primitive.usize.html)>

[Source](../src/core/str/traits.rs.html#678)[§](#associatedtype.Output-9)

#### type [Output](slice/trait.SliceIndex.html#associatedtype.Output) = [str](primitive.str.html)

The output type returned by methods.

[Source](../src/core/str/traits.rs.html#680-682)[§](#method.get-9)

#### fn [get](slice/trait.SliceIndex.html#tymethod.get)(self, slice: &[str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#684-686)[§](#method.get_mut-9)

#### fn [get\_mut](slice/trait.SliceIndex.html#tymethod.get_mut)(self, slice: &mut [str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#688-691)[§](#method.get_unchecked-9)

#### unsafe fn [get\_unchecked](slice/trait.SliceIndex.html#tymethod.get_unchecked)(self, slice: [\*const](primitive.pointer.html) [str](primitive.str.html)) -> [\*const](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked)

[Source](../src/core/str/traits.rs.html#693-696)[§](#method.get_unchecked_mut-9)

#### unsafe fn [get\_unchecked\_mut](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)(self, slice: [\*mut](primitive.pointer.html) [str](primitive.str.html)) -> [\*mut](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)

[Source](../src/core/str/traits.rs.html#698-700)[§](#method.index-9)

#### fn [index](slice/trait.SliceIndex.html#tymethod.index)(self, slice: &[str](primitive.str.html)) -> &Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, panicking
if out of bounds.

[Source](../src/core/str/traits.rs.html#702-704)[§](#method.index_mut-9)

#### fn [index\_mut](slice/trait.SliceIndex.html#tymethod.index_mut)(self, slice: &mut [str](primitive.str.html)) -> &mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, panicking
if out of bounds.

1.26.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143775 "Tracking issue for const_index")) · [Source](../src/core/str/traits.rs.html#723-751)[§](#impl-SliceIndex%3Cstr%3E-for-RangeToInclusive%3Cusize%3E)

### impl [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)> for [RangeToInclusive](ops/struct.RangeToInclusive.html "struct core::ops::RangeToInclusive")<[usize](primitive.usize.html)>

Implements substring slicing with syntax `&self[..= end]` or `&mut self[..= end]`.

Returns a slice of the given string from the byte range [0, `end`].
Equivalent to `&self [0 .. end + 1]`, except if `end` has the maximum
value for `usize`.

This operation is *O*(1).

#### [§](#panics-8)Panics

Panics if `end` does not point to the ending byte offset of a character
(`end + 1` is either a starting byte offset as defined by
`is_char_boundary`, or equal to `len`), or if `end >= len`.

[Source](../src/core/str/traits.rs.html#724)[§](#associatedtype.Output-10)

#### type [Output](slice/trait.SliceIndex.html#associatedtype.Output) = [str](primitive.str.html)

The output type returned by methods.

[Source](../src/core/str/traits.rs.html#726-728)[§](#method.get-10)

#### fn [get](slice/trait.SliceIndex.html#tymethod.get)(self, slice: &[str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#730-732)[§](#method.get_mut-10)

#### fn [get\_mut](slice/trait.SliceIndex.html#tymethod.get_mut)(self, slice: &mut [str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#734-737)[§](#method.get_unchecked-10)

#### unsafe fn [get\_unchecked](slice/trait.SliceIndex.html#tymethod.get_unchecked)(self, slice: [\*const](primitive.pointer.html) [str](primitive.str.html)) -> [\*const](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked)

[Source](../src/core/str/traits.rs.html#739-742)[§](#method.get_unchecked_mut-10)

#### unsafe fn [get\_unchecked\_mut](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)(self, slice: [\*mut](primitive.pointer.html) [str](primitive.str.html)) -> [\*mut](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)

[Source](../src/core/str/traits.rs.html#744-746)[§](#method.index-10)

#### fn [index](slice/trait.SliceIndex.html#tymethod.index)(self, slice: &[str](primitive.str.html)) -> &Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, panicking
if out of bounds.

[Source](../src/core/str/traits.rs.html#748-750)[§](#method.index_mut-10)

#### fn [index\_mut](slice/trait.SliceIndex.html#tymethod.index_mut)(self, slice: &mut [str](primitive.str.html)) -> &mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, panicking
if out of bounds.

1.96.0 (const: [unstable](https://github.com/rust-lang/rust/issues/143775 "Tracking issue for const_index")) · [Source](../src/core/str/traits.rs.html#769-797)[§](#impl-SliceIndex%3Cstr%3E-for-RangeToInclusive%3Cusize%3E-1)

### impl [SliceIndex](slice/trait.SliceIndex.html "trait core::slice::SliceIndex")<[str](primitive.str.html)> for [RangeToInclusive](range/struct.RangeToInclusive.html "struct core::range::RangeToInclusive")<[usize](primitive.usize.html)>

Implements substring slicing with syntax `&self[..= last]` or `&mut self[..= last]`.

Returns a slice of the given string from the byte range [0, `last`].
Equivalent to `&self [0 .. last + 1]`, except if `last` has the maximum
value for `usize`.

This operation is *O*(1).

#### [§](#panics-9)Panics

Panics if `last` does not point to the ending byte offset of a character
(`last + 1` is either a starting byte offset as defined by
`is_char_boundary`, or equal to `len`), or if `last >= len`.

[Source](../src/core/str/traits.rs.html#770)[§](#associatedtype.Output-11)

#### type [Output](slice/trait.SliceIndex.html#associatedtype.Output) = [str](primitive.str.html)

The output type returned by methods.

[Source](../src/core/str/traits.rs.html#772-774)[§](#method.get-11)

#### fn [get](slice/trait.SliceIndex.html#tymethod.get)(self, slice: &[str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#776-778)[§](#method.get_mut-11)

#### fn [get\_mut](slice/trait.SliceIndex.html#tymethod.get_mut)(self, slice: &mut [str](primitive.str.html)) -> [Option](option/enum.Option.html "enum core::option::Option")<&mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")>

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, if in
bounds.

[Source](../src/core/str/traits.rs.html#780-783)[§](#method.get_unchecked-11)

#### unsafe fn [get\_unchecked](slice/trait.SliceIndex.html#tymethod.get_unchecked)(self, slice: [\*const](primitive.pointer.html) [str](primitive.str.html)) -> [\*const](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked)

[Source](../src/core/str/traits.rs.html#785-788)[§](#method.get_unchecked_mut-11)

#### unsafe fn [get\_unchecked\_mut](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)(self, slice: [\*mut](primitive.pointer.html) [str](primitive.str.html)) -> [\*mut](primitive.pointer.html) Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable pointer to the output at this location, without
performing any bounds checking. [Read more](slice/trait.SliceIndex.html#tymethod.get_unchecked_mut)

[Source](../src/core/str/traits.rs.html#790-792)[§](#method.index-11)

#### fn [index](slice/trait.SliceIndex.html#tymethod.index)(self, slice: &[str](primitive.str.html)) -> &Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a shared reference to the output at this location, panicking
if out of bounds.

[Source](../src/core/str/traits.rs.html#794-796)[§](#method.index_mut-11)

#### fn [index\_mut](slice/trait.SliceIndex.html#tymethod.index_mut)(self, slice: &mut [str](primitive.str.html)) -> &mut Self::[Output](slice/trait.SliceIndex.html#associatedtype.Output "type core::slice::SliceIndex::Output")

🔬This is a nightly-only experimental API. (`slice_index_methods`)

Returns a mutable reference to the output at this location, panicking
if out of bounds.

[Source](../src/core/marker.rs.html#261-273)[§](#impl-StructuralPartialEq-for-str)

### impl [StructuralPartialEq](marker/trait.StructuralPartialEq.html "trait core::marker::StructuralPartialEq") for [str](primitive.str.html)

[Source](../src/core/bstr/mod.rs.html#386-393)[§](#impl-TryFrom%3C%26ByteStr%3E-for-%26str)

### impl<'a> [TryFrom](convert/trait.TryFrom.html "trait core::convert::TryFrom")<&'a [ByteStr](bstr/struct.ByteStr.html "struct core::bstr::ByteStr")> for &'a [str](primitive.str.html)

[Source](../src/core/bstr/mod.rs.html#387)[§](#associatedtype.Error)

#### type [Error](convert/trait.TryFrom.html#associatedtype.Error) = [Utf8Error](str/struct.Utf8Error.html "struct core::str::Utf8Error")

The type returned in the event of a conversion error.

[Source](../src/core/bstr/mod.rs.html#390-392)[§](#method.try_from)

#### fn [try\_from](convert/trait.TryFrom.html#tymethod.try_from)(s: &'a [ByteStr](bstr/struct.ByteStr.html "struct core::bstr::ByteStr")) -> [Result](result/enum.Result.html "enum core::result::Result")<Self, Self::[Error](convert/trait.TryFrom.html#associatedtype.Error "type core::convert::TryFrom::Error")>

Performs the conversion.

[Source](../src/core/bstr/mod.rs.html#397-404)[§](#impl-TryFrom%3C%26mut+ByteStr%3E-for-%26mut+str)

### impl<'a> [TryFrom](convert/trait.TryFrom.html "trait core::convert::TryFrom")<&'a mut [ByteStr](bstr/struct.ByteStr.html "struct core::bstr::ByteStr")> for &'a mut [str](primitive.str.html)

[Source](../src/core/bstr/mod.rs.html#398)[§](#associatedtype.Error-1)

#### type [Error](convert/trait.TryFrom.html#associatedtype.Error) = [Utf8Error](str/struct.Utf8Error.html "struct core::str::Utf8Error")

The type returned in the event of a conversion error.

[Source](../src/core/bstr/mod.rs.html#401-403)[§](#method.try_from-1)

#### fn [try\_from](convert/trait.TryFrom.html#tymethod.try_from)(s: &'a mut [ByteStr](bstr/struct.ByteStr.html "struct core::bstr::ByteStr")) -> [Result](result/enum.Result.html "enum core::result::Result")<Self, Self::[Error](convert/trait.TryFrom.html#associatedtype.Error "type core::convert::TryFrom::Error")>

Performs the conversion.

Auto Trait Implementations[§](#synthetic-implementations)
---------------------------------------------------------

[§](#impl-Sized-for-str)

### impl ![Sized](marker/trait.Sized.html "trait core::marker::Sized") for [str](primitive.str.html)

[§](#impl-Freeze-for-str)

### impl [Freeze](marker/trait.Freeze.html "trait core::marker::Freeze") for [str](primitive.str.html)

[§](#impl-RefUnwindSafe-for-str)

### impl [RefUnwindSafe](panic/trait.RefUnwindSafe.html "trait core::panic::RefUnwindSafe") for [str](primitive.str.html)

[§](#impl-Send-for-str)

### impl [Send](marker/trait.Send.html "trait core::marker::Send") for [str](primitive.str.html)

[§](#impl-Sync-for-str)

### impl [Sync](marker/trait.Sync.html "trait core::marker::Sync") for [str](primitive.str.html)

[§](#impl-Unpin-for-str)

### impl [Unpin](marker/trait.Unpin.html "trait core::marker::Unpin") for [str](primitive.str.html)

[§](#impl-UnsafeUnpin-for-str)

### impl [UnsafeUnpin](marker/trait.UnsafeUnpin.html "trait core::marker::UnsafeUnpin") for [str](primitive.str.html)

[§](#impl-UnwindSafe-for-str)

### impl [UnwindSafe](panic/trait.UnwindSafe.html "trait core::panic::UnwindSafe") for [str](primitive.str.html)

Blanket Implementations[§](#blanket-implementations)
----------------------------------------------------

[Source](../src/core/any.rs.html#141-145)[§](#impl-Any-for-T)

### impl<T> [Any](any/trait.Any.html "trait core::any::Any") for T where T: 'static + ?[Sized](marker/trait.Sized.html "trait core::marker::Sized"),

[Source](../src/core/any.rs.html#142-144)[§](#method.type_id)

#### fn [type\_id](any/trait.Any.html#tymethod.type_id)(&self) -> [TypeId](any/struct.TypeId.html "struct core::any::TypeId")

Gets the `TypeId` of `self`. [Read more](any/trait.Any.html#tymethod.type_id)

[Source](../src/core/borrow.rs.html#212-217)[§](#impl-Borrow%3CT%3E-for-T)

### impl<T> [Borrow](borrow/trait.Borrow.html "trait core::borrow::Borrow")<T> for T where T: ?[Sized](marker/trait.Sized.html "trait core::marker::Sized"),

[Source](../src/core/borrow.rs.html#214-216)[§](#method.borrow)

#### fn [borrow](borrow/trait.Borrow.html#tymethod.borrow)(&self) -> [&T](primitive.reference.html)

Immutably borrows from an owned value. [Read more](borrow/trait.Borrow.html#tymethod.borrow)

[Source](../src/core/borrow.rs.html#221-225)[§](#impl-BorrowMut%3CT%3E-for-T)

### impl<T> [BorrowMut](borrow/trait.BorrowMut.html "trait core::borrow::BorrowMut")<T> for T where T: ?[Sized](marker/trait.Sized.html "trait core::marker::Sized"),

[Source](../src/core/borrow.rs.html#222-224)[§](#method.borrow_mut)

#### fn [borrow\_mut](borrow/trait.BorrowMut.html#tymethod.borrow_mut)(&mut self) -> [&mut T](primitive.reference.html)

Mutably borrows from an owned value. [Read more](borrow/trait.BorrowMut.html#tymethod.borrow_mut)