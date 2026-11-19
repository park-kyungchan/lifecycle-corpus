[![Logo](../_static/logo.svg)](../index.html)

[The Linux Kernel](../index.html)
=================================

7.4.0-rc3

### Contents

Working with the development community

* [Development process](../process/development-process.html)
* [Submitting patches](../process/submitting-patches.html)
* [Code of conduct](../process/code-of-conduct.html)
* [Maintainer handbook](../maintainer/index.html)
* [All development-process docs](../process/index.html)

Internal API manuals

* [Core API](../core-api/index.html)
* [Driver APIs](../driver-api/index.html)
* [Subsystems](../subsystem-apis.html)
* [Locking](../locking/index.html)

Development tools and processes

* [Licensing rules](../process/license-rules.html)
* [Writing documentation](../doc-guide/index.html)
* [Development tools](../dev-tools/index.html)
* [Testing guide](../dev-tools/testing-overview.html)
* [Hacking guide](../kernel-hacking/index.html)
* [Tracing](../trace/index.html)
* [Fault injection](../fault-injection/index.html)
* [Livepatching](../livepatch/index.html)
* [Rust](index.html)
  + [Code documentation](index.html#code-documentation)
    - [Quick Start](quick-start.html)
    - [General Information](#)
    - [Coding Guidelines](coding-guidelines.html)
    - [Arch Support](arch-support.html)
    - [Testing](testing.html)

User-oriented documentation

* [Administration](../admin-guide/index.html)
* [Build system](../kbuild/index.html)
* [Reporting issues](../admin-guide/reporting-issues.html)
* [Userspace tools](../tools/index.html)
* [Userspace API](../userspace-api/index.html)

Firmware-related documentation

* [Firmware](../firmware-guide/index.html)
* [Firmware and Devicetree](../devicetree/index.html)

Architecture-specific documentation

* [CPU architectures](../arch/index.html)

Other documentation

* [Unsorted documentation](../staging/index.html)

Translations

* [Translations](../translations/index.html)

### This Page

* [Show Source](../_sources/rust/general-information.rst.txt)

English

* [Chinese (Simplified)](../translations/zh_CN/rust/general-information.html)

General Information[¶](#general-information "Permalink to this heading")
========================================================================

This document contains useful information to know when working with
the Rust support in the kernel.

`no_std`[¶](#no-std "Permalink to this heading")
------------------------------------------------

The Rust support in the kernel can link only [core](https://doc.rust-lang.org/core/),
but not [std](https://doc.rust-lang.org/std/). Crates for use in the
kernel must opt into this behavior using the `#![no_std]` attribute.

Code documentation[¶](#code-documentation "Permalink to this heading")
----------------------------------------------------------------------

Rust kernel code is documented using `rustdoc`, its built-in documentation
generator.

The generated HTML docs include integrated search, linked items (e.g. types,
functions, constants), source code, etc. They may be read at:

> <https://rust.docs.kernel.org>

For linux-next, please see:

> <https://rust.docs.kernel.org/next/>

There are also tags for each main release, e.g.:

> <https://rust.docs.kernel.org/6.10/>

The docs can also be easily generated and read locally. This is quite fast
(same order as compiling the code itself) and no special tools or environment
are needed. This has the added advantage that they will be tailored to
the particular kernel configuration used. To generate them, use the `rustdoc`
target with the same invocation used for compilation, e.g.:

```
make LLVM=1 rustdoc
```

To read the docs locally in your web browser, run e.g.:

```
xdg-open Documentation/output/rust/rustdoc/kernel/index.html
```

To learn about how to write the documentation, please see [Coding Guidelines](coding-guidelines.html).

Extra lints[¶](#extra-lints "Permalink to this heading")
--------------------------------------------------------

While `rustc` is a very helpful compiler, some extra lints and analyses are
available via `clippy`, a Rust linter. To enable it, pass `CLIPPY=1` to
the same invocation used for compilation, e.g.:

```
make LLVM=1 CLIPPY=1
```

Please note that Clippy may change code generation, thus it should not be
enabled while building a production kernel.

Abstractions vs. bindings[¶](#abstractions-vs-bindings "Permalink to this heading")
-----------------------------------------------------------------------------------

Abstractions are Rust code wrapping kernel functionality from the C side.

In order to use functions and types from the C side, bindings are created.
Bindings are the declarations for Rust of those functions and types from
the C side.

For instance, one may write a `Mutex` abstraction in Rust which wraps
a `struct mutex` from the C side and calls its functions through the bindings.

Abstractions are not available for all the kernel internal APIs and concepts,
but it is intended that coverage is expanded as time goes on. “Leaf” modules
(e.g. drivers) should not use the C bindings directly. Instead, subsystems
should provide as-safe-as-possible abstractions as needed.

```
                                                rust/bindings/
                                               (rust/helpers/)

                                                   include/ -----+ <-+
                                                                 |   |
  drivers/              rust/kernel/              +----------+ <-+   |
    fs/                                           | bindgen  |       |
   .../            +-------------------+          +----------+ --+   |
                   |    Abstractions   |                         |   |
+---------+        | +------+ +------+ |          +----------+   |   |
| my_foo  | -----> | | foo  | | bar  | | -------> | Bindings | <-+   |
| driver  |  Safe  | | sub- | | sub- | |  Unsafe  |          |       |
+---------+        | |system| |system| |          | bindings | <-----+
     |             | +------+ +------+ |          |  crate   |       |
     |             |   kernel crate    |          +----------+       |
     |             +-------------------+                             |
     |                                                               |
     +------------------# FORBIDDEN #--------------------------------+
```

The main idea is to encapsulate all direct interaction with the kernel’s C APIs
into carefully reviewed and documented abstractions. Then users of these
abstractions cannot introduce undefined behavior (UB) as long as:

1. The abstractions are correct (“sound”).
2. Any `unsafe` blocks respect the safety contract necessary to call the
   operations inside the block. Similarly, any `unsafe impl`s respect the
   safety contract necessary to implement the trait.

### Bindings[¶](#bindings "Permalink to this heading")

By including a C header from `include/` into
`rust/bindings/bindings_helper.h`, the `bindgen` tool will auto-generate the
bindings for the included subsystem. After building, see the `*_generated.rs`
output files in the `rust/bindings/` directory.

For parts of the C header that `bindgen` does not auto generate, e.g. C
`inline` functions or non-trivial macros, it is acceptable to add a small
wrapper function to `rust/helpers/` to make it available for the Rust side as
well.

### Abstractions[¶](#abstractions "Permalink to this heading")

Abstractions are the layer between the bindings and the in-kernel users. They
are located in `rust/kernel/` and their role is to encapsulate the unsafe
access to the bindings into an as-safe-as-possible API that they expose to their
users. Users of the abstractions include things like drivers or file systems
written in Rust.

Besides the safety aspect, the abstractions are supposed to be “ergonomic”, in
the sense that they turn the C interfaces into “idiomatic” Rust code. Basic
examples are to turn the C resource acquisition and release into Rust
constructors and destructors or C integer error codes into Rust’s `Result`s.

Conditional compilation[¶](#conditional-compilation "Permalink to this heading")
--------------------------------------------------------------------------------

Rust code has access to conditional compilation based on the kernel
configuration:

```
#[cfg(CONFIG_X)]       // Enabled               (`y` or `m`)
#[cfg(CONFIG_X="y")]   // Enabled as a built-in (`y`)
#[cfg(CONFIG_X="m")]   // Enabled as a module   (`m`)
#[cfg(not(CONFIG_X))]  // Disabled
```

For other predicates that Rust’s `cfg` does not support, e.g. expressions with
numerical comparisons, one may define a new Kconfig symbol:

```
config RUSTC_HAS_FILE_AS_C_STR
        def_bool RUSTC_VERSION >= 109100
```

©The kernel development community.
|
Powered by [Sphinx 5.3.0](https://www.sphinx-doc.org/)
& [Alabaster 0.7.16](https://alabaster.readthedocs.io)
|
[Page source](../_sources/rust/general-information.rst.txt)