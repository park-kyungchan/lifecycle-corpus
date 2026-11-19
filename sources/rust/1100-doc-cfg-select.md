[Skip to main content](#main-content)

[cfg\_select](#)
----------------

[![logo](../static.files/rust-logo-9a9549ea.svg)](../core/index.html)

[core](../core/index.html)1.100.0
---------------------------------

(0ef1bc386 2026-11-09)

[cfg\_select](#)
----------------

### [Sections](#)

* [Example](#example "Example")

[In crate core](index.html)
---------------------------

[core](index.html)

Macro cfg\_select Copy item path
================================

1.95.0 · [Source](../src/core/macros/mod.rs.html#237-239)

```
pub macro cfg_select($($tt:tt)*) {
    ...
}
```

Expand description

Selects code at compile-time based on `cfg` predicates.

This macro evaluates, at compile-time, a series of `cfg` predicates,
selects the first that is true, and emits the code guarded by that
predicate. The code guarded by other predicates is not emitted.

An optional trailing `_` wildcard can be used to specify a fallback. If
none of the predicates are true, a [`compile_error`](macro.compile_error.html "macro core::compile_error") is emitted.

[§](#example)Example
--------------------

```
cfg_select! {
    unix => {
        fn foo() { /* unix specific functionality */ }
    }
    target_pointer_width = "32" => {
        fn foo() { /* non-unix, 32-bit functionality */ }
    }
    _ => {
        fn foo() { /* fallback implementation */ }
    }
}
```

The `cfg_select!` macro can also be used in expression position, with or without braces on the
right-hand side:

```
let _some_string = cfg_select! {
    unix => "With great power comes great electricity bills",
    _ => { "Behind every successful diet is an unwatched pizza" }
};
```