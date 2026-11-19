[Skip to main content](#main-content)

[Infallible](#)
---------------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../core/index.html)

[core](../../core/index.html)1.100.0
------------------------------------

(0ef1bc386 2026-11-09)

[In core::convert](index.html)
------------------------------

[core](../index.html)::[convert](index.html)

Type Alias Infallible Copy item path
====================================

1.34.0 · [Source](../../src/core/convert/mod.rs.html#915)

```
pub type Infallible = !;
```

Expand description

The error type for errors that can never happen.

Since this is an alias to the never type, a value of this type can never actually exist.
This can be useful for generic APIs that use [`Result`](../result/enum.Result.html "enum core::result::Result") and parameterize the error type,
to indicate that the result is always [`Ok`](../result/enum.Result.html#variant.Ok "variant core::result::Result::Ok").

For example, the [`TryFrom`](trait.TryFrom.html "trait core::convert::TryFrom") trait (conversion that returns a [`Result`](../result/enum.Result.html "enum core::result::Result"))
has a blanket implementation for all types where a reverse [`Into`](trait.Into.html "trait core::convert::Into") implementation exists.

[ⓘ](# "This example is not tested")

```
impl<T, U> TryFrom<U> for T where U: Into<T> {
    type Error = Infallible;

    fn try_from(value: U) -> Result<Self, Infallible> {
        Ok(U::into(value))  // Never returns `Err`
    }
}
```

Note: Since [`!`](../primitive.never.html "primitive never") (the “never” type) was stabilized in Rust 1.100.0, it is
preferred to use `!` directly unless targeting older Rust versions. `Infallible` may be
deprecated in a future Rust version.