Keyboard shortcuts
------------------

Press `←` or `→` to navigate between chapters

Press `S` or `/` to search in the book

Press `?` to show this help

Press `Esc` to hide this help

* Auto
* Light
* Rust
* Coal
* Navy
* Ayu

cargo-mutants
=============

[Welcome to cargo-mutants](#welcome-to-cargo-mutants)
=====================================================

cargo-mutants is a mutation testing tool for Rust. It helps you improve your
program’s quality by finding places where bugs can be inserted without
causing any tests to fail.

**The goal of cargo-mutants is to be *easy* to run on any Rust source tree, and
to tell you something *interesting* about areas where bugs might be lurking or
the tests might be insufficient.** ([More about these goals](#goals).)

To get started:

1. [Install cargo-mutants](#installation).
2. [Run `cargo mutants`](#getting-started) in your Rust source tree.

For more resources see the repository at
<https://github.com/sourcefrog/cargo-mutants>.

[Cautions](#cautions)
=====================

cargo-mutants is generally as safe to run as `cargo test`, but there are two important safety considerations:

[Test side effects](#test-side-effects)
---------------------------------------

cargo-mutants introduces machine-generated modifications that simulate bugs.

If your tests have external side effects (like file operations), these modifications could cause unintended consequences. For example, while cargo-mutants won’t add new file deletion calls, it might modify existing deletion paths in your code. A bug in such code could potentially delete unintended directories.

Most test suites are designed to limit side effects to temporary test resources, even when buggy. However, to minimize risk:

1. Maintain frequent remote backups
2. Run in an isolated environment (container, CI, or VM)
3. Avoid using production credentials in tests

[Source tree modifications](#source-tree-modifications)
-------------------------------------------------------

By default, cargo-mutants works on a copy of your source tree and only writes to a `mutants.out` directory.

However, when using [`--in-place`](#testing-in-place), it modifies your original source directory. While these changes are normally reverted after testing, sudden interruptions may leave mutations in place.

When using `--in-place`, either:

1. Use a dedicated disposable checkout, or
2. Review all diffs carefully before committing

You can detect mutations by searching for this marker:

```
/* ~ changed by cargo-mutants ~ */
```

[Installation](#installation)
=============================

Install cargo-mutants from source:

```
cargo install --locked cargo-mutants
```

You can also use `cargo binstall` from [cargo-binstall](https://github.com/cargo-bins/cargo-binstall), or install binaries from GitHub releases.

[Supported Rust versions](#supported-rust-versions)
---------------------------------------------------

Building cargo-mutants requires a reasonably recent stable (or nightly or beta) Rust toolchain.
The supported version is visible in <https://crates.io/crates/cargo-mutants>.

After installing cargo-mutants, you should be able to use it to run tests under
any toolchain, even toolchains that are far too old to build cargo-mutants, using the standard `+` option to `cargo`:

```
cargo +1.48 mutants
```

[Getting started](#getting-started)
===================================

Just run `cargo mutants` in a Rust source directory, and it will point out
functions that may be inadequately tested.

[Prerequisites](#prerequisites)
-------------------------------

For cargo-mutants to give useful results, your tree must already
have reliable non-flaky tests that run under either `cargo test` or `cargo nextest`.

If the tests are flaky, meaning that they can pass or fail depending on factors other than the source tree, then the cargo-mutants results will be meaningless.

Cross-compilation is not currently supported, so the tree must be buildable for the host platform.

Build tools other than Cargo are not supported today, but could in principle be added.

[Example](#example)
-------------------

```
; cargo mutants
Found 14 mutants to test
Copy source to scratch directory ... 0 MB in 0.0s
Unmutated baseline ... ok in 1.6s build + 0.3s test
Auto-set test timeout to 20.0s
src/lib.rs:386: replace <impl Error for Error>::source -> Option<&(dyn std::error::Error + 'static)>
 with Default::default() ... NOT CAUGHT in 0.6s build + 0.3s test
src/lib.rs:485: replace copy_symlink -> Result<()> with Ok(Default::default()) ...
 NOT CAUGHT in 0.5s build + 0.3s test
14 mutants tested in 0:08: 2 missed, 9 caught, 3 unviable
```

In v0.5.1 of the `cp_r` crate, the `copy_symlink` function was reached by a test
but not adequately tested, and the `Error::source` function was not tested at all.

[Using the results](#using-the-results)
=======================================

[Tests fail in an clean tree?](#tests-fail-in-an-clean-tree)
------------------------------------------------------------

If tests fail in a clean copy of the tree, there might be an (intermittent)
failure in the source directory, or there might be some problem that stops them
passing when run from a different location. Fix this first: cargo-mutants can’t do anything until you have a tree where `cargo test` passes reliably when copied to a temporary directory.

[Mutant outcomes](#mutant-outcomes)
-----------------------------------

Assuming tests pass in a clean copy of the tree, cargo-mutants proceeds to generate every mutant it can, subject to any configured filters, and then runs `cargo build` and `cargo test` on each of them.

Each mutant results in one of the following outcomes:

* **caught** — A test failed with this mutant applied. This is a good sign about
  test coverage.
* **missed** — No test failed with this mutation applied, which seems to
  indicate a gap in test coverage. Or, it may be that the mutant is
  undistinguishable from the correct code. You may wish to add a better test, or
  mark that the function should be skipped.
* **unviable** — The attempted mutation doesn’t compile. This is inconclusive about test coverage and
  no action is needed, but indicates an opportunity for cargo-mutants to either
  generate better mutants, or at least not generate unviable mutants.
* **timeout** — The mutation caused the test suite to run for a long time, until it was eventually killed. You might want to investigate the cause and potentially mark the function to be skipped.

By default only missed mutants and timeouts are printed to stdout, because they’re the most actionable. Others can be shown with the `--caught` and `--unviable` options.

[What to do about missed mutants?](#what-to-do-about-missed-mutants)
--------------------------------------------------------------------

Each missed mutant is a sign that there *might* be a gap in test coverage. What
to do about them is up to you, bearing in mind your goals and priorities for
your project, but here are some suggestions:

First, look at the overall list of missed mutants: there might be patterns such
as a cluster of related functions all having missed mutants. Probably some will
stand out as potentially more important to the correct function of your program.

You should first look for any mutations where it’s very *surprising* that they
were not caught by any tests, given what you know about the codebase. For
example, if cargo-mutants reports that replacing an important function with
`Ok(())` is not caught then that seems important to investigate.

You should then look at the tests that you would think *would* catch the mutant:
that might be unit tests within the relevant module, or some higher-level
public-API or integration test, depending on how your project’s tests are
structured.

If you can’t find any tests that you think should have caught the mutant, then
perhaps you should add some. The right thing here is *not* necessarily to
directly assert that the mutated behavior doesn’t happen. For example, if the
mutant changed a private function, you don’t necessarily want to add a test for
that private function, but instead ask yourself what public-API behavior would
break if the private function was buggy, and then add a test for that.

Try to avoid writing tests that are too tightly targeted to the mutant, which is
really just an *example* of something that could be wrong, and instead write
tests that assert the *correct* behavior at the right level of abstraction,
preferably through a public interface.

If it’s not clear why the tests aren’t already failing, it may help to manually
inject the same mutation into your working tree and then run the tests under a
debugger, or add trace statements to the test. (The `--diff` option or looking
in the `mutants.out` directory will show you exactly what change cargo-mutants
made.)

You may notice some messages about missed mutants in functions that you feel are
not very important to test, such as `Debug` implementations. You can use the
`--exclude-re` options to filter out these mutants, or mark them as
skipped with `#[mutants::skip]`. (Or, you might decide that you do want to add
unit tests for the `Debug` representation, but perhaps as a lower priority than
investigating mutants in more important code.)

In some cases cargo-mutants will generate a mutant that is effectively the same as the original code, and so not really incorrect. cargo-mutants tries to avoid doing this, but if it does happen then you can mark the function as skipped.

[Iterating on mutant coverage](#iterating-on-mutant-coverage)
-------------------------------------------------------------

After you’ve changed your program to address some of the missed mutants, you can
run `cargo mutants` again with the [`--file` option](#filtering-files) to re-test
only functions from the changed files.

[Hard-to-test cases](#hard-to-test-cases)
-----------------------------------------

Some functions don’t cause a test suite failure if emptied, but also cannot be
removed. For example, functions to do with managing caches or that have other
performance side effects.

Ideally, these should be tested, but doing so in a way that’s not flaky can be
difficult. cargo-mutants can help in a few ways:

* It helps to at least highlight to the developer that the function is not
  covered by tests, and so should perhaps be treated with extra care, or tested
  manually.
* A [`#[mutants::skip]` annotation](#skipping-untestable-code) can be added to suppress warnings
  and explain the decision.
* Sometimes these effects can be tested by making the side-effect observable
  with, for example, a counter of the number of memory allocations or cache
  misses/hits.

[Hangs and timeouts](#hangs-and-timeouts)
=========================================

Some mutations to the tree can cause the test suite to hang. For example, in
this code, cargo-mutants might try changing `should_stop` to always return
`false`, but this will cause the program to hang:

```
#![allow(unused)]
fn main() {
    while !should_stop() {
      // something
    }
}
```

In general you will want to skip functions which cause a hang when mutated,
either by [marking them with an attribute](#skipping-untestable-code) or in the [configuration
file](#filtering-functions-and-mutants).

[Timeouts](#timeouts)
---------------------

To avoid hangs, cargo-mutants will kill the build or test after a timeout and
continue to the next mutant.

By default, the timeouts are set automatically, relative to the times taken to
build and test the unmodified tree (baseline).

The default test timeout is 5 times the baseline test time, with a minimum of 20 seconds.

The minimum of 20 seconds for the test timeout can be overridden by the
`--minimum-test-timeout` option or the `CARGO_MUTANTS_MINIMUM_TEST_TIMEOUT`
environment variable, measured in seconds.

You can set an explicit timeouts with the `--timeout` option, also measured in seconds.

You can also set the test timeout as a multiple of the duration of the baseline test, with the `--timeout-multiplier` option and the `timeout_multiplier` configuration key.
The multiplier only has an effect if the baseline is not skipped and if `--timeout` is not specified.

[Build timeouts](#build-timeouts)
---------------------------------

`const` expressions may be evaluated at compile time. In the same way that mutations can cause tests to hang, mutations to const code may potentially cause the compiler to enter an infinite loop.

rustc imposes a time limit on evaluation of const expressions. This is controlled by the `long_running_const_eval` lint, which by default will interrupt compilation: as a result the mutants will be seen as unviable.

If this lint is configured off in your program, or if you use the `--cap-lints=true` option to turn off all lints, then the compiler may hang when constant expressions are mutated.

In this case you can use the `--build-timeout` or `--build-timeout-multiplier` options, or their corresponding configuration keys, to impose a limit on overall build time. However, because build time can be quite variable there’s some risk of this causing builds to be flaky, and so it’s off by default.

You might also choose to skip mutants that can cause long-running const evaluation.

[Exceptions](#exceptions)
-------------------------

The multiplier timeout options cannot be used when the baseline is skipped
(`--baseline=skip`), or when the build is in-place (`--in-place`). If no
explicit timeouts is provided in these cases, then there is no build timeout and the test timeout default of 300 seconds will be used.

[Exit codes](#exit-codes)
=========================

cargo-mutants returns an exit code that can be used by scripts or CI.

* **0**: Success! Every viable mutant that was tested was caught by a test.
* **1**: Usage error: bad command-line arguments etc.
* **2**: Found some mutants that were not covered by tests.
* **3**: Some tests timed out: possibly the mutations caused an infinite loop,
  or the timeout is too low.
* **4**: The baseline tests are already failing or hanging before any mutations are applied, so no mutations were tested.
* **5**: The new side of the `--in-diff` diff doesn’t match the text in the tree. Make sure you’re using a diff from some other tree to the tree you’re testing.
* **6**: The `--in-diff` diff is not a valid diff.
* **70**: Some internal error occurred.

For more detailed machine-readable information, use the [`mutants.out` directory](#the-mutantsout-directory).

[The `mutants.out` directory](#the-mutantsout-directory)
========================================================

A `mutants.out` directory is created in the original source directory. You can put the output directory elsewhere with the `--output` option
or using `CARGO_MUTANTS_OUTPUT` environment variable or via `output` directive in the config file.

On each run, any existing `mutants.out` is renamed to `mutants.out.old`, and any
existing `mutants.out.old` is deleted.

The output directory contains:

* A `lock.json`, on which an [fs2 lock](https://docs.rs/fs2) is held while
  cargo-mutants is running, to avoid two tasks trying to write to the same
  directory at the same time. `lock.json` contains the start time, cargo-mutants
  version, username, and hostname. `lock.json` is left in `mutants.out` when the
  run completes, but the lock on it is released.
* A `mutants.json` file describing all the generated mutants.
  This file is completely written before testing begins.
* An `outcomes.json` file describing the results of all tests,
  summary counts of each outcome, and the cargo-mutants version.
* A `diff/` directory, containing a diff file for each mutation, relative to the unmutated baseline.
  `mutants.json` includes for each mutant the name of the diff file.
* A `logs/` directory, with one log file for each mutation plus the baseline
  unmutated case. The log contains the diff of the mutation plus the output from
  cargo. `outcomes.json` includes for each mutant the name of the log file.
* `caught.txt`, `missed.txt`, `timeout.txt`, `unviable.txt`, each listing mutants with the corresponding outcome.
* `previously_caught.txt` accumulates a list of mutants caught in previous runs with [`--iterate`](#iterating-on-missed-mutants).

The contents of the directory and the format of these files is subject to change in future versions.

These files are incrementally updated while cargo-mutants runs, so other programs can read them to follow progress.

There is generally no reason to include this directory in version control, so it is recommended that you add `/mutants.out*` to your `.gitignore` file or equivalent. This will exclude both `mutants.out` and `mutants.out.old`.

[Skipping untestable code](#skipping-untestable-code)
=====================================================

Some functions may be inherently hard to cover with tests, for example if:

* Generated mutants cause tests to hang.
* You’ve chosen to test the functionality by human inspection or some higher-level integration tests.
* The function has side effects or performance characteristics that are hard to test.
* You’ve decided the function is not important to test.

There are three ways to skip mutating some code:

1. [Marking the function with an attribute](#skipping-mutations-with-an-attribute) within the source file.
2. [Filtering by path](#filtering-files) in the config file or command line.
3. [Filtering by function and mutant name](#filtering-functions-and-mutants) in the config file or command line.

The results of all these filters can be previewed using the `--list` option.

[Which filtering method to use?](#which-filtering-method-to-use)
----------------------------------------------------------------

* If some particular functions are hard to test with cargo-mutants, use an attribute, so that the skip is visible in the code.
* If a whole module is untestable, use a filter by path in the config file, so that the filter’s stored in the source tree and covers any new code in that module.
* If you want to permanently ignore a class of functions, such as `Debug` implementations, use a regex filter in the config file.
* If you want to run cargo-mutants just once, focusing on a subset of files, functions, or mutants, use command line options to filter by name or path.

[Skipping mutations with an attribute](#skipping-mutations-with-an-attribute)
=============================================================================

To mark items as skipped, so they are not mutated:

1. Add a Cargo dependency on the [mutants](https://crates.io/crates/mutants)
   crate, version “0.0.3” or later. (This must be a regular `dependency` not a
   `dev-dependency`, because the annotation will be on non-test code.)
2. Mark items with `#[mutants::skip]`, or with `mutants::skip` nested inside a
   `cfg_attr` (e.g. `#[cfg_attr(test, mutants::skip)]`).

The `mutants` crate is tiny and the attribute has no effect on the compiled
code. It only flags the item for cargo-mutants.

**Note:** `cargo-mutants` does not evaluate the `cfg_attr` condition; the
inner `mutants::skip` is always honoured regardless of whether the condition
would hold during compilation.

You may want to also add a comment explaining why the item is skipped.

For example:

```
#![allow(unused)]
fn main() {
use std::time::{Duration, Instant};

/// Returns true if the program should stop
#[cfg_attr(test, mutants::skip)] // Returning false would cause a hang
fn should_stop() -> bool {
    true
}

pub fn controlled_loop() {
    let start = Instant::now();
    for i in 0.. {
        println!("{}", i);
        if should_stop() {
            break;
        }
        if start.elapsed() > Duration::from_secs(60 * 5) {
            panic!("timed out");
        }
    }
}

mod test {
    #[test]
    fn controlled_loop_terminates() {
        super::controlled_loop()
    }
}
}
```

[Scope](#scope)
---------------

`#[mutants::skip]` can be placed on:

* **Functions** — applies to all mutations within that function.
* **`impl` blocks** — applies to all methods within the block.
* **`trait` blocks** — applies to all default method implementations.
* **`mod` blocks** — applies to all items within the module.
* **Files** (as an inner attribute `#![mutants::skip]`) — applies to the entire file.
* **`const` and `static` items** — applies to mutations generated from
  inside the initializer expression. This also covers associated constants
  declared inside `impl` and `trait` blocks.
* **Expressions** that can syntactically carry an outer attribute, including
  `match`, struct literal (`Foo { ... }`), call (`foo(...)`), method-call
  (`x.foo(...)`), and unary expressions (`!x`, `-x`) — applies to the
  expression and everything nested inside it.

[Excluding specific mutations with an attribute](#excluding-specific-mutations-with-an-attribute)
-------------------------------------------------------------------------------------------------

If `#[mutants::skip]` is too broad (it disables *all* mutations on a function)
you can use `#[mutants::exclude_re("pattern")]` to exclude only mutations
whose name matches a regex, while keeping the rest.

`#[mutants::exclude_re]` is available in the [mutants](https://crates.io/crates/mutants)
crate from version `0.0.5` onwards.

The regex is matched against the full mutant name (the same string shown by
`cargo mutants --list`), using the same syntax as `--exclude-re` on the command
line.

For example, to keep all mutations on an `i32`-returning function except the
“replace … -> i32 with 0” return-value mutation:

```
#![allow(unused)]
fn main() {
#[mutants::exclude_re("with 0")]
fn do_something(x: i32) -> i32 {
    x + 1
}
}
```

Multiple attributes can be applied to exclude several patterns:

```
#![allow(unused)]
fn main() {
#[mutants::exclude_re("with 0")]
#[mutants::exclude_re("with 1")]
fn compute(a: i32, b: i32) -> i32 {
    a + b
}
}
```

As with `mutants::skip`, cargo-mutants also recognises `mutants::exclude_re`
when it is nested inside a `cfg_attr`. The cfg condition is *not* evaluated —
the attribute is always honoured regardless of whether the condition would
hold during compilation.

```
#![allow(unused)]
fn main() {
#[cfg_attr(test, mutants::exclude_re("replace .* -> bool"))]
fn is_valid(&self) -> bool {
    // ...
    true
}
}
```

### [Scope](#scope-1)

`#[mutants::exclude_re]` can be placed on:

* **Functions** — applies to all mutations within that function.
* **`impl` blocks** — applies to all methods within the block.
* **`trait` blocks** — applies to all default method implementations.
* **`mod` blocks** — applies to all items within the module.
* **Files** (as an inner attribute `#![mutants::exclude_re("...")]`) — applies to the entire file.
* **Expressions** that can syntactically carry an outer attribute, including
  `match`, struct literal (`Foo { ... }`), call (`foo(...)`), method-call
  (`x.foo(...)`), and unary expressions (`!x`, `-x`) — applies to the mutations
  generated for that expression and any expressions nested inside it.

Patterns from outer scopes are inherited: if an `impl` block excludes a pattern,
all methods inside also exclude that pattern, in addition to any patterns on the
methods themselves.

[Skipping function calls](#skipping-function-calls)
===================================================

Using the `--skip-calls` argument and config key you can tell cargo-mutants not to mutate the arguments to calls to specific named functions and methods.

For example:

```
cargo mutants --skip-calls=skip_this,and_this
```

or in `.cargo/mutants.toml`

```
skip_calls = ["skip_this", "and_this"]
```

The command line arguments are added to the values specified in the configuration.

The names given in the option and argument are matched against the final component of the path in each call, disregarding any type parameters. For example, the default value of `with_capacity` will match `std::vec::Vec::<String>::with_capacity(10)`.

This is separate from [skipping mutation of the body of a function](#skipping-mutations-with-an-attribute), and only affects the generation of mutants within the call expression, typically in its arguments.

By default, calls to functions called `with_capacity` are not mutated. The defaults can be turned off using `--skip-calls-defaults=false`.

[`with_capacity`](#with_capacity)
---------------------------------

The motivating example for this feature is Rust’s `with_capacity` function on `Vec` and other collections, which preallocates capacity for a slight performance gain.

```
#![allow(unused)]
fn main() {
    let mut v = Vec::with_capacity(4 * n);
}
```

cargo-mutants normally mutates expressions in function calls, and in this case it will try mutating the capacity expression to `4 / n` etc.

These mutations would change the program behavior. Assuming the original calculation is correct the mutation then the mutation will likely be wrong.

However, many authors may feel that preallocating the estimated memory needs is worth doing but not worth specifically writing tests or assertions for, and so they would like to skip generating mutants in any calls to these functions.

[Filtering files](#filtering-files)
===================================

Two options (each with short and long names) control which files are mutated:

* `-f GLOB`, `--file GLOB`: Mutate only functions in files matching the glob.
* `-e GLOB`, `--exclude GLOB`: Exclude files that match the glob.

These options may be repeated.

If any `-f` options are given, only source files that match are
considered; otherwise all files are considered. This list is then further
reduced by exclusions.

Globs are treated differently depending on whether they contain a path separator or not.
`/` matches the path separator on both Unix and Windows. `\\` matches the path separator on Windows and is an escape character on Unix.

If the glob contains a path separator then it matches against the path from the root of the source
tree. For example, `src/*/*.rs` will match (and exclude or exclude) all files in subdirectories of `src`. Matches on paths can use `**` to match zero or more directory components: `src/**/*.rs` will match all `.rs` files in `src` and its subdirectories.

If the glob does not contain a path separator, it matches against file and directory names, in any directory. For example, `t*.rs` will match all files whose name start with `t` and ends with `.rs`, in any directory.
in any directory. `--exclude console` excludes all files within directories called “console”, but not files called “console.rs”.

Note that the glob must contain `.rs` (or a matching wildcard) to match
source files with that suffix. For example, `-f network` will match
`src/network/mod.rs` but it will *not* match `src/network.rs`.

Files that are excluded are still parsed (and so must be syntactically
valid), and `mod` statements in them are followed to discover other
source files. So, for example, you can exclude `src/main.rs` but still
test mutants in other files referenced by `mod` statements in `main.rs`.

Since Rust does not currently allow attributes such as `#[mutants::skip]` on `mod` statements or at module scope filtering by filename is the only way to skip an entire module.

The results of filters can be previewed with the `--list-files` and `--list`
options.

Examples:

* `cargo mutants -f visit.rs -f change.rs` – test mutants only in files
  called `visit.rs` or `change.rs` (in any directory).
* `cargo mutants -e console.rs` – test mutants in any file except `console.rs`.
* `cargo mutants -f src/db/*.rs` – test mutants in any file in this directory. This could also be written as `-f src/db`, or (if all the source is in `src`) as `-f db`.

[Configuring filters by filename](#configuring-filters-by-filename)
-------------------------------------------------------------------

Files may also be filtered with the `exclude_globs` and `examine_globs` options in `.cargo/mutants.toml`.

Exclusions in the config file may be particularly useful when there are modules that are
inherently hard to automatically test, and the project has made a decision to accept lower
test coverage for them.

From cargo-mutants 23.11.2 onwards, if the command line options are given then the corresponding config file option is ignored.
This allows you to use the config file to test files that are normally expected to pass, and then
to use the command line to test files that are not yet passing.

For example:

```
exclude_globs = ["src/main.rs", "src/cache/*.rs"] # like -e
examine_globs = ["src/important/*.rs"] # like -f: test *only* these files
```

[Filtering functions and mutants](#filtering-functions-and-mutants)
===================================================================

You can filter mutants by name, using the `--re` and `--exclude-re` command line
options and the corresponding `examine_re` and `exclude_re` config file options.

These options are useful if you want to run cargo-mutants just once, focusing on a subset of functions or mutants.

These options filter mutants by the full name of the mutant, which includes the
function name, file name, and a description of the change, as shown in the output of `cargo mutants --list`.

For example, one mutant name might be:

```
src/outcome.rs:157: replace <impl Serialize for ScenarioOutcome>::serialize -> Result<S::Ok, S::Error> with Ok(Default::default())
```

Within this name, your regex can match any substring, including for example:

* The filename
* The trait, `impl Serialize`
* The struct name, `ScenarioOutcome`
* The function name, `serialize`
* The mutated return value, `with Ok(Default::default())`, or any part of it.

The regex matches a substring, but can be anchored with `^` and `$` to require that
it match the whole name.

The regex syntax is defined by the [`regex`](https://docs.rs/regex/latest/regex/)
crate.

These filters are applied after [filtering by filename](#filtering-files), and `--re` is applied before
`--exclude-re`.

Examples:

* `-E 'impl Debug'` – don’t test `impl Debug` methods, because coverage of them
  might be considered unimportant.
* `-F 'impl Serialize' -F 'impl Deserialize'` – test implementations of these
  two traits.

[Configuring filters by name](#configuring-filters-by-name)
-----------------------------------------------------------

Mutants can be filtered by name in the `.cargo/mutants.toml` file. The `exclude_re` and `examine_re` keys are each a list of strings.

This can be helpful
if you want to systematically skip testing implementations of certain traits, or functions
with certain names.

From cargo-mutants 27.0.0 onwards, the command line options are combined with filters specified in the configuration file.

For example:

```
exclude_re = ["impl Debug"] # same as -E
```

[Controlling cargo-mutants](#controlling-cargo-mutants)
=======================================================

`cargo mutants` takes various options to control how it runs.

These options, can, in general, be passed on the command line, set in a [`.cargo/mutants.toml`
file in the source tree](#config-file), or passed in `CARGO_MUTANTS_` environment variables. Not every
method of setting an option is available for every option, however, as some would not
make sense or be useful.

[Execution order](#execution-order)
-----------------------------------

By default, mutants are run in a randomized order, so as to surface results from
different parts of the codebase earlier. This can be disabled with
`--no-shuffle`, in which case mutants will run in order by file name and within each file in the order they appear in
the source.

[Source directory location](#source-directory-location)
-------------------------------------------------------

`-d`, `--dir`: Test the Rust tree in the given directory, rather than the source tree
enclosing the working directory where cargo-mutants is launched.

`--manifest-path`: Also selects the tree to test, but takes a path to a Cargo.toml file rather than a directory. (This is less convenient but compatible with other Cargo commands.)

[Config file](#config-file)
===========================

Many options for cargo-mutants can be set in a config file. By default, the config file is read from
`.cargo/mutants.toml` in the source tree root.

It’s recommended that the config file be checked in to the source tree with values that will
allow developers to run `cargo mutants` with no other options.

`--no-config` can be used to disable reading the configuration file.

`--config FILE` can be used to read configuration from a custom file instead of the default location.
This is useful for having different configurations for different scenarios (e.g., CI/CD, development,
specific testing requirements).

For a full list of keys, see <https://github.com/sourcefrog/cargo-mutants/blob/main/src/config.rs>.

An example config file with detailed comments can be found at
[`examples/custom_config.toml`](https://github.com/sourcefrog/cargo-mutants/blob/main/examples/custom_config.toml).

[Merging config and command-line options](#merging-config-and-command-line-options)
-----------------------------------------------------------------------------------

When options are specified in both the config file and the command line, for scalar options, the command line options take precedence.

For options that take a list of values, values from the configuration file are appended
to values from the command line.

[Config file schema](#config-file-schema)
-----------------------------------------

A [JSON Schema](https://json-schema.org/) describes the fields in the config file and can be used
by many text editors to provide autocompletion and validation.

A recent version of the schema is available at <https://json.schemastore.org/cargo-mutants-config.json>.

To generate the schema, run:

```
cargo mutants --emit-schema=config > config-schema.json
```

[Display and output](#display-and-output)
=========================================

cargo-mutants writes a list of missed or timed-out mutants to stderr, and optionally mutants that were caught (with `--caught`) or failed to build (with `--unviable`) to stdout. It writes error or debug messages to stderr.

The following options control what is printed to stdout and stderr.

`-v`, `--caught`: Also print mutants that were caught by tests.

`-V`, `--unviable`: Also print mutants that failed `cargo build`.

`--no-times`: Don’t print elapsed times. (This is intended mostly to make the output more stable for testing.)

[Colors](#colors)
-----------------

`--colors=always|never|auto`: Control whether to use colors in output. The default is `auto`, which will write colors if the output is a terminal that supports colors. Color support is detected independently for stdout and stderr, so you should still see colors on stderr if stdout is redirected.

The same values can be set with the `CARGO_TERM_COLOR` environment variable, which is respected by many Cargo commands.

cargo-mutants also respects the `NO_COLOR` and [`CLICOLOR_FORCE`](https://bixense.com/clicolors/) environment variables. If they are set to a value other than `0` then colors will be disabled or enabled regardless of any other settings.

[Debug trace](#debug-trace)
---------------------------

`-L`, `--level`, and `$CARGO_MUTANTS_TRACE_LEVEL`: set the verbosity of trace output to stderr. The default is `info`, and it can be increased to `debug` or `trace`.

[Listing generated mutants](#listing-generated-mutants)
=======================================================

`--list`: Show what mutants could be generated, without running them.

`--diff`: With `--list`, also include a diff of the source change for each mutant in text output.

`--json`: With `--list`, show the list in json for easier processing by other programs. Diffs are always included in JSON output.
(The same format is written to `mutants.out/mutants.json` when running tests.)

`--check`: Run `cargo check` on all generated mutants to find out which ones are viable, but don’t actually run the tests. (This is primarily useful when debugging cargo-mutants.)

[Workspace and package support](#workspace-and-package-support)
===============================================================

cargo-mutants supports testing Cargo workspaces that contain multiple packages.

The entire workspace tree is copied to the temporary directory (unless `--in-place` is used).

In workspaces with multiple packages, there are two considerations:

1. Which packages to generate mutants in, and
2. Which tests to run on those mutants.

[Selecting packages to mutate](#selecting-packages-to-mutate)
-------------------------------------------------------------

By default, cargo-mutants selects packages to mutate using [similar heuristics to other Cargo commands](https://doc.rust-lang.org/cargo/reference/workspaces.html).

These rules work from the “starting directory”, which is the directory selected by `--dir` or the current working directory.

* If `--workspace` is given, all packages in the workspace are mutated.
* If `--package` is given, the named packages are mutated.
* If the starting directory is in a package, that package is mutated. Concretely, this means: if the starting directory or its parents contain a `Cargo.toml` containing a `[package]` section.
* If the starting directory’s parents contain a `Cargo.toml` with a `[workspace]` section but no `[package]` section, then the directory is said to be in a “virtual workspace”. If the `[workspace]` section has a `default-members` key then these packages are mutated. Otherwise, all packages are mutated.

Selection of packages can be combined with [`--file`](#filtering-files) and other filters.

You can also use the `--file` options to restrict cargo-mutants to testing only files
from some subdirectory, e.g. with `-f "utils/**/*.rs"`. (Remember to quote globs
on the command line, so that the shell doesn’t expand them.) You can use `--list` or
`--list-files` to preview the effect of filters.

[Selecting tests to run](#selecting-tests-to-run)
-------------------------------------------------

For each baseline and mutant scenario, cargo-mutants selects some tests to see if the mutant is caught.
These selections turn into `--package` or `--workspace` arguments to `cargo test`.

There are different behaviors for the baseline tests (before mutation), which run once for all packages, and then for the tests applied to each mutant.

These behaviors can be controlled by the `--test-workspace` and `--test-package` command line options and the corresponding configuration options.

By default, the baseline runs the tests from all and only the packages for which mutants will be generated. That is, if the whole workspace is being tested, then it runs `cargo test --workspace`, and otherwise runs tests for each selected package.

By default, each mutant runs only the tests from the package that’s being mutated.

If the `--test-workspace=true` argument or `test_workspace` configuration key is set, then all tests from the workspace are run for the baseline and against each mutant.

If the `--test-package` argument or `test_package` configuration key is set then the specified packages are tested for the baseline and all mutants.

As for other options, the command line arguments have priority over the configuration file.

Like `--package`, the argument to `--test-package` can be a comma-separated list, or the option can be repeated.

[Passing options to Cargo](#passing-options-to-cargo)
=====================================================

cargo-mutants runs `cargo test` to build and run tests. (With `--check`, it runs
`cargo check`.) Additional options can be passed in three different ways: to all
`cargo` commands; to `cargo test` only; and to the test binaries run by `cargo test`.

There is not yet a way to pass options only to `cargo build` but not to `cargo test`.

[Feature flags](#feature-flags)
-------------------------------

The `--features`, `--all-features`, and `--no-default-features` flags can be given to cargo-mutants and they will be passed down to cargo invocations.

For example, this can be useful if you have tests that are only enabled with a feature flag:

```
cargo mutants -- --features=fail/failpoints
```

These feature flags can also be configured in `.cargo/mutants.toml`:

```
features = ["fail/failpoints", "other-feature"]
all_features = true
no_default_features = true
```

When both command line and config options are specified, the command line flags take precedence for boolean options (`all_features` and `no_default_features`), while features from both sources are combined.

[Arguments to all `cargo` commands](#arguments-to-all-cargo-commands)
---------------------------------------------------------------------

To pass more arguments to every Cargo invocation, use `--cargo-arg`, or the `additional_cargo_args` configuration key.
`--cargo-arg` can be repeated.

For example

```
cargo mutants -- --cargo-arg=--release
```

or in `.cargo/mutants.toml`:

```
additional_cargo_args = ["--all-features"]
```

[Arguments to `cargo test`](#arguments-to-cargo-test)
-----------------------------------------------------

Command-line options following a `--` delimiter are passed through to
`cargo test` (or to [nextest](#cargo-mutants-with-nextest), if you’re using that).

For example, this can be used to pass `--all-targets` which (unobviously)
excludes doctests. (If the doctests are numerous and slow, and not relied upon to catch bugs, this can improve performance.)

```
cargo mutants -- --all-targets
```

Alternatively, you can use the explicit `--cargo-test-arg` option, which can be repeated:

```
cargo mutants --cargo-test-arg=--all-targets --cargo-test-arg=--lib
```

Both formats can be used together if needed:

```
cargo mutants --cargo-test-arg=--lib -- --all-targets
```

These options can also be configured statically with the `additional_cargo_test_args` key in `.cargo/mutants.toml`:

```
additional_cargo_test_args = ["--jobs=1"]
```

When both command-line options and configuration are specified, arguments from `--cargo-test-arg`, then arguments after `--`, and finally configuration file arguments are all combined in that order.

[Arguments to test binaries](#arguments-to-test-binaries)
---------------------------------------------------------

You can use a second double-dash to pass options through to the test targets:

```
cargo mutants -- -- --test-threads 1 --nocapture
```

(However, this may interact poorly with using `additional_cargo_test_args` in the configuration file,
as the argument lists are currently appended without specially handling the `--` separator.)

[Copying the tree](#copying-the-tree)
=====================================

By default, cargo-mutants copies your tree to a temporary directory before mutating and building it. This behavior is turned of by the [`--in-place`](#testing-in-place) option, which builds mutated code in the original source directory.

When the [`--jobs`](#parallelism) option is used, one build directory is created per job.

Some filters are applied while copying the tree, which can be configured by options.

[Troubleshooting tree copies](#troubleshooting-tree-copies)
-----------------------------------------------------------

If the baseline tests fail in the copied directory it is a good first debugging step to try building with `--in-place`.

[`.git` and other version control directories](#git-and-other-version-control-directories)
------------------------------------------------------------------------------------------

By default, files or directories matching these patterns are not copied, because they can be large and typically are not needed to build the source:

```
.git
.hg
.jj
.bzr
.svn
_darcs
.pijul
```

If your tree’s build or tests require the VCS directory then it can be copied with `--copy-vcs=true` or by setting `copy_vcs = true` in `.cargo/mutants.toml`.

[`.gitignore`](#gitignore)
--------------------------

The `--gitignore=true` command line option or `gitignore = true` in `.cargo/mutants.toml` enables gitignore filtering, meaning that files matching gitignore patterns will be excluded from copying from the source tree to the build directory.

This option will make copying slightly faster (and use less temporary space) if your tree contains a large number of ignored files that aren’t needed to build the source for mutation testing.

gitignore filtering is only used within trees containing a `.git` directory.

The filter, based on the [`ignore` crate](https://docs.rs/ignore/), also respects global git ignore configuration in the home directory, as well as `.gitignore` files within the tree.

The `target/` directory is excluded by default, regardless of gitignore settings, to avoid copying large build artifacts that are typically not needed for mutation testing. This can be overridden with `--copy-target=true` if your tests depend on existing build artifacts, or by setting `copy_target = true` in `.cargo/mutants.toml`.

Note that if you set `--gitignore=true` and `--copy-target=true` and your `target/` is excluded by gitignore files (which is common) then it will not be copied.

The default for gitignore filtering is off. Prior to cargo-mutants 25.0.2, `gitignore` was on by default.

[`mutants.out`](#mutantsout)
----------------------------

`mutants.out` and `mutants.out.old` are never copied, even if they’re not covered by `.gitignore`.

[cargo-mutants with nextest](#cargo-mutants-with-nextest)
=========================================================

[nextest](https://nexte.st) is a tool for running Rust tests, as a replacement for `cargo test`.

You can use nextest to run your tests with cargo-mutants, instead of `cargo test`, by either passing the `--test-tool=nextest` option, or setting `test_tool = "nextest"` in `.cargo/mutants.toml`.

[Controlling nextest](#controlling-nextest)
-------------------------------------------

You can pass additional arguments to nextest through the same [options and configuration keys as for Cargo](#passing-options-to-cargo).

For example, to select a [nextest profile](https://nexte.st/docs/configuration/?h=profile#profiles) (which is separate from a Cargo build profile):

```
cargo mutants --cargo-arg=--profile=mutants
```

By default, nextest will fail fast, which is highly preferable when testing mutants. If your nextest configuration turns fail-fast off, it’s recommended that you turn it back using a profile or argument.

[How nextest works](#how-nextest-works)
---------------------------------------

In the context of cargo-mutants the most important difference between cargo-test and nextest is that nextest runs each test in a separate process, and it can run tests from multiple test targets in parallel. (Nextest also has some nice UI improvements and other features, but they’re not relevant here.)

This means that nextest can stop faster if a single test fails, whereas cargo test will continue running all the tests within the test binary.

This is beneficial for cargo-mutants, because it only needs to know whether at least one test caught the mutation, and so exiting as soon as there’s a failure is better.

However, [nextest currently allows straggling tests to run to completion](https://github.com/nextest-rs/nextest/discussions/2482), even when one test has already failed. In a tree with fast unit tests and slow integration tests this can mean that nextest is actually slower than the default test runner.

[When to use nextest](#when-to-use-nextest)
-------------------------------------------

There are at least two reasons why you might want to use nextest:

1. Some Rust source trees only support testing under nextest, and their tests fail under `cargo test`: in that case, you have to use this option! In particular, nextest’s behavior of running each test in a separate process gives better isolation between tests.
2. Some trees might be faster under nextest than under `cargo test`, because they have a lot of tests that fail quickly, and the startup time is a small fraction of the time for the average test. This may or may not be true for your tree, so you can try it and see. Some trees, including cargo-mutants itself, are slower under nextest.

[nextest and doctests](#nextest-and-doctests)
---------------------------------------------

**Caution:** [nextest currently does not run doctests](https://github.com/nextest-rs/nextest/issues/16), so behaviors that are only caught by doctests will show as missed when using nextest. (cargo-mutants could separately run the doctests, but currently does not.)

[Baseline tests](#baseline-tests)
=================================

Normally, cargo-mutants builds and runs your tree in a temporary directory before applying any mutations. This makes sure that your tests are in fact all passing, including in the copy of the tree that cargo-mutants will mutate.

Baseline tests can be skipped by passing the `--baseline=skip` command line option. (There is no config option for this.)

If you use `--baseline=skip`, you must make sure that the tests are actually passing, otherwise the results of cargo-mutants will be meaningless. cargo-mutants will probably report that all or most mutations were caught, but the test failures were not because of the mutations.

[Performance effects](#performance-effects)
-------------------------------------------

The performance gain from skipping the baseline is one run of the full test suite, plus one incremental build. When the baseline is run, its build is typically slow because it must do the initial build of the tree, but when it is skipped, the first mutant will have to do a full (rather than incremental) build instead.

This means that, in a run that tests many mutants, the relative performance gain from skipping the baseline will be relatively small. However, it may still be useful to skip baseline tests in some specific situations.

[Timeouts](#timeouts-1)
-----------------------

Normally, cargo-mutants uses the baseline test to establish an appropriate `timeout` for the test suite. If you skip the baseline, you should set `--timeout` manually.

[Use cases for skipping baseline tests](#use-cases-for-skipping-baseline-tests)
-------------------------------------------------------------------------------

`--baseline=skip` might be useful in these situations:

1. You are running cargo-mutants in a CI or build system that separately runs the tests before cargo-mutants. In this case, you can be confident that the tests are passing, and you can save time by skipping the baseline. In particular, if you are [sharding](#sharding) work in CI, this avoids running the baseline on each shard.
2. You’re repeatedly running `cargo-mutants` with different options, without changing the source code, perhaps with different `--file` or `--exclude` options.
3. You’re developing `cargo-mutants` itself, and running it repeatedly on a tree that doesn’t change.

[Testing in place](#testing-in-place)
=====================================

By default, cargo-mutants copies your code to a temporary directory, where it applies mutations and then runs tests there.

With the `--in-place` option, it will instead mutate and test your code in the original source directory.

`--in-place` is currently incompatible with the [`--jobs` option](#parallelism), because running multiple jobs requires making multiple copies of the tree.

[Cautions](#cautions-1)
-----------------------

If you use `--in-place` then you shouldn’t edit the code, commit, or run your own tests while tests are running, because cargo-mutants will be modifying the code at the same time.

cargo-mutants will try to restore the code to its original state after testing each mutant, but it’s possible that it might fail to do so if it’s interrupted or panics.

When using `--in-place`, either:

1. Use a dedicated disposable checkout, or
2. Review all diffs carefully before committing

You can detect mutations by searching for this marker:

```
/* ~ changed by cargo-mutants ~ */
```

[Why test in place?](#why-test-in-place)
----------------------------------------

Some situations where `--in-place` might be useful are:

* You’re running cargo-mutants in CI with a source checkout that exists solely for testing, so it would be a waste of time and space to copy it.
* You’ve previously built the tree into `target` and want to avoid rebuilding it: the Rust toolchain currently doesn’t reuse build products after cargo-mutants copies the tree, but it will reuse them with `--in-place`.
* The source tree is extremely large, and making a copy would use too much disk space, or take time that you don’t want to spend. (In most cases copying the tree takes negligible time compared to running the tests, but if it contains many binary assets it might be significant.)
* Your tree only works when built at a specific filesystem path, or it refers to other directories that cargo-mutants doesn’t understand how to copy.
* You’re investigating or debugging a problem where the tests don’t pass in a copy of the tree. (Please report this as a bug if you can describe how to reproduce it.)

[Iterating on missed mutants](#iterating-on-missed-mutants)
===========================================================

When you’re working to improve test coverage in a tree, you might use a process like this:

1. Run `cargo-mutants` to find code that’s untested, possibly filtering to some selected files.
2. Think about why some mutants are missed, and then write tests that will catch them.
3. Run cargo-mutants again to learn whether your tests caught all the mutants, or if any remain.
4. Repeat until everything is caught.

You can speed up this process by using the `--iterate` option. This tells cargo-mutants to skip mutants that were either caught or unviable in a previous run, and to accumulate the results.

You can run repeatedly with `--iterate`, adding tests each time, until all the missed mutants are caught (or skipped.)

[How it works](#how-it-works)
-----------------------------

When `--iterate` is given, cargo-mutants reads `mutants.out/caught.txt`, `previously_caught.txt`, and `unviable.txt` before renaming that directory to `mutants.out.old`. If those files don’t exist, the lists are assumed to be empty.

Mutants are then tested as usual, but excluding all the mutants named in those files. `--list --iterate` also applies this exclusion and shows you which mutants will be tested.

Mutants are matched based on their file name, line, column, and description, just as shown in `--list` and in those files. As a result, if you insert or move text in a source file, some mutants may be re-tested.

After testing, all the previously caught, caught, and unviable are written into `previously_caught.txt` so that they’ll be excluded on future runs.

`previously_caught.txt` is only written when `--iterate` is given.

[Caution](#caution)
-------------------

`--iterate` is a heuristic, and makes the assumption that any new changes you make won’t reduce coverage, which might not be true. After you think you’ve caught all the mutants, you should run again without `--iterate` to make sure.

[Strict lints](#strict-lints)
=============================

Because cargo-mutants builds versions of your tree with many heuristically injected errors, it may not work well in trees that are configured to treat warnings as errors.

For example, mutants that delete code are likely to cause some parameters to be seen as unused, which will cause problems with trees that configure `#[deny(unused)]`. This will manifest as an excessive number of mutants being reported as “unviable”.

There are a few possible solutions:

1. Define a feature flag for mutation testing, and use `cfg_attr` to enable strict warnings only when not testing mutants.
2. Use the `cargo mutants --cap-lints=true` command line option, or the `cap_lints = true` config option.

`--cap_lints=true` also disables rustc’s detection of long-running const expression evaluation, so may cause some builds to fail. If that happens in your tree, you can set a [build timeout](#hangs-and-timeouts).

[Mutation patterns](#mutation-patterns)
=======================================

cargo mutants generates mutants by inspecting the existing
source code and applying a set of rules to generate new code
that is likely to compile but have different behavior.

Mutants each have a “genre”, each of which is described below.

[Functions that are excluded from mutation](#functions-that-are-excluded-from-mutation)
---------------------------------------------------------------------------------------

Some functions are automatically excluded from mutation:

* Functions marked with `#[cfg(test)]` or in files marked with `#![cfg(test)]`
* Test functions: functions with attributes whose path ends with `test`, including `#[test]`, `#[tokio::test]`, `#[sqlx::test]`, and similar testing framework attributes
* Functions marked with `#[mutants::skip]`
* `unsafe` functions

You can also explicitly [skip functions](#skipping-untestable-code) or [filter which functions are mutated](#filtering-functions-and-mutants).

[Replace function body with value](#replace-function-body-with-value)
---------------------------------------------------------------------

The `FnValue` genre of mutants replaces a function’s body with a value that is guessed to be of the right type.

This checks that the tests:

1. Observe any side effects of the original function.
2. Distinguish return values.

More mutation genres and patterns will be added in future releases.

| Return type | Mutation pattern |
| --- | --- |
| `()` | `()` (return unit, with no side effects) |
| signed integers | `0, 1, -1` |
| unsigned integers | `0, 1` |
| floats | `0.0, 1.0, -1.0` |
| `NonZeroI*` | `1.try_into().unwrap(), (-1).try_into().unwrap()` |
| `NonZeroU*` | `1.try_into().unwrap()` |
| `NonZero<T>` | `1.try_into().unwrap(), (-1).try_into().unwrap()`: negative values are omitted if `T` seems to be unsigned |
| `bool` | `true`, `false` |
| `String` | `String::new()`, `"xyzzy".into()` |
| `&'_ str` . | `""`, `"xyzzy"` |
| `&T` | `Box::leak(Box::new(...))` |
| `&mut T` | `Box::leak(Box::new(...))` |
| `&[T]` | `Vec::leak(...)` |
| `&mut [T]` | `Vec::leak(...)` |
| `Result<T>` | `Ok(...)` , [and an error if configured](#generating-error-values) |
| `Option<T>` | `Some(...)`, `None` |
| `Box<T>` | `Box::new(...)` |
| `Vec<T>` | `vec![]`, `vec![...]` |
| `Arc<T>` | `Arc::new(...)` |
| `Rc<T>` | `Rc::new(...)` |
| `BinaryHeap`, `BTreeSet`, `HashSet`, `LinkedList`, `VecDeque` | empty and one-element collections |
| `BTreeMap`, `HashMap` | empty map and the product of all key and value replacements |
| `Cow<'_, T>` | `Cow::Borrowed(t)`, `Cow::Owned(t.to_owned())` |
| `[T; L]` | `[r; L]` for all replacements of T |
| `&[T]`, `&mut [T]` | Leaked empty and one-element vecs |
| `&T` | `&...` (all replacements for T) |
| `HttpResponse` | `HttpResponse::Ok().finish` |
| `(A, B, ...)` | `(a, b, ...)` for the product of all replacements of A, B, … |
| `impl Iterator` | Empty and one-element iterators of the inner type |
| (any other) | `Default::default()` |

`...` in the mutation patterns indicates that the type is recursively mutated.
For example, `Result<bool>` can generate `Ok(true)` and `Ok(false)`.
The recursion can nest for types like `Result<Option<String>>`.

Some of these values may not be valid for all types: for example, returning
`Default::default()` will work for many types, but not all. In this case the
mutant is said to be “unviable”: by default these are counted but not printed,
although they can be shown with `--unviable`.

[Binary operators](#binary-operators)
-------------------------------------

Binary operators are replaced with other binary operators in expressions
like `a == 0`.

| Operator | Replacements |
| --- | --- |
| `==` | `!=` |
| `!=` | `==` |
| `&&` | `||` |
| `||` | `&&`, |
| `<` | `==`, `>` |
| `>` | `==`, `<` |
| `<=` | `>` |
| `>=` | `<` |
| `+` | `-`, `*` |
| `-` | `+`, `/` |
| `*` | `+`, `/` |
| `/` | `%`, `*` |
| `%` | `/`, `+` |
| `<<` | `>>` |
| `>>` | `<<` |
| `&` | `|`,`^` |
| `|` | `&`, `^` |
| `^` | `&`, `|` |
| `&=` | `|=` |
| `|=` | `&=` |
| `^=` | `|=`, `&=` |
| `+=`, `-=`, `*=`, `/=`, `%=`, `<<=`, `>>=` | assignment corresponding to the operator above |

Equality operators are not currently replaced with comparisons like `<` or `<=`
because they are
too prone to generate false positives, for example when unsigned integers are compared to 0.

The bitwise assignment operators `&=` and `|=` are not mutated to `^=` because in code that accumulates bits (e.g., `bitmap |= new_bits`), `|=` and `^=` produce the same result when starting from zero, making such mutations uninformative.

[Unary operators](#unary-operators)
-----------------------------------

Unary operators are deleted in expressions like `-a` and `!a`.
They are not currently replaced with other unary operators because they are too prone to
generate unviable cases (e.g. `!1.0`, `-false`).

[Match arms](#match-arms)
-------------------------

Entire match arms are deleted in match expressions when a wildcard pattern is present in one of the arms.
Match expressions without a wildcard pattern would be too prone to unviable mutations of this kind.

[Match arm guards](#match-arm-guards)
-------------------------------------

Match arm guard expressions are replaced with `true` and `false`.

[Struct literal fields](#struct-literal-fields)
-----------------------------------------------

Individual fields are deleted from struct literals that have a base (default) expression,
such as `..Default::default()` or `..base_value`.

For example, in this code:

```
#![allow(unused)]
fn main() {
let cat = Cat {
    name: "Felix",
    coat: Coat::Tuxedo,
    ..Default::default()
};
}
```

cargo-mutants will generate two mutants: one deleting the `name` field and one deleting
the `coat` field. This checks that tests verify that each field is set correctly and not
just relying on the default values.

Struct literals without a base expression are not mutated in this way, because deleting
a required field would make the code fail to compile.

[Generating error values](#generating-error-values)
===================================================

cargo-mutants can be configured to generate mutants that return an error value from functions that return a Result.

This will flag cases where no test fails if the function returns an error: that might happen if there are *only* tests for the error cases and not for the Ok case.

Since crates can choose to use any type for their error values,
cargo-mutants must be told how to construct an appropriate error.

The `--error` command line option and the `error_value` configuration option specify an error value to use.

These options can be repeated or combined, which might be useful
if there are multiple error types in the crate. On any one mutation site, probably only one of the error values will be viable, and cargo-mutants will discover that and use it.

The error value can be any Rust expression that evaluates to a value of the error type. It should not include the `Err` wrapper, because cargo-mutants will add that.

For example, if your crate uses `anyhow::Error` as its error type, you might use `--error '::anyhow::anyhow!("error")'`.

If you have your own error type, you might use `--error 'crate::MyError::Generic'`.

Since the correct error type is a property of the source tree, the configuration should typically go into `.cargo/mutants.toml` rather than being specified on the command line:

```
error_values = ["::anyhow::anyhow!(\"mutated\")"]
```

To see only the mutants generated by this configuration, you
can use a command like this:

```
cargo r mutants -F anyhow -vV -j4
```

[Mutating code using macros](#mutating-code-using-macros)
=========================================================

cargo-mutants will mutate the contents of `#[proc_macro]` functions defined in the current crate, and run tests to see if those mutations are caught.

cargo-mutants does not currently mutate calls to macros, or the expansion of a macro, or the definition of declarative `macro_rules` macros. As a result on code that is mostly produced by macro expansion it may not find many mutation opportunities.

[Improving performance](#improving-performance)
===============================================

Most of the runtime for cargo-mutants is spent in running the program test suite
and in running incremental builds: both are done once per viable mutant.

So, anything you can do to make the `cargo build` and `cargo test` suite faster
will have a multiplicative effect on `cargo mutants` run time, and of course
will also make normal development more pleasant.

<https://matklad.github.io/2021/09/04/fast-rust-builds.html> has good general advice on making Rust builds and tests faster.

[Avoid doctests](#avoid-doctests)
---------------------------------

Rust doctests are pretty slow, because every doctest example becomes a separate
test binary. If you’re using doctests only as testable documentation and not to
assert correctness of the code, you can skip them with `cargo mutants -- --all-targets`.

[Choosing a cargo profile](#choosing-a-cargo-profile)
-----------------------------------------------------

[Cargo profiles](https://doc.rust-lang.org/cargo/reference/profiles.html) provide a way to configure compiler settings including several that influence build and runtime performance.

By default, cargo-mutants will use the default profile selected for `cargo test`, which is also called `test`. This includes debug symbols but disables optimization.

You can select a different profile using the `--profile` option or the `profile` configuration key.

You may wish to define a `mutants` profile in `Cargo.toml`, such as:

```
[profile.mutants]
inherits = "test"
debug = "none"
```

and then configure this as the default in `.cargo/mutants.toml`:

```
profile = "mutants"
```

Turning off debug symbols will make the builds faster, at the expense of possibly giving less useful output when a test fails. In general, since mutants are expected to cause tests to fail, debug symbols may not be worth cost.

If your project’s tests take a long time to run then it may be worth experimenting with increasing the `opt` level or other optimization parameters in the profile, to trade off longer builds for faster test runs.

cargo-mutants now shows the breakdown of build versus test time which may help you work out if this will help: if the tests are much slower than the build it’s worth trying more more compiler optimizations.

[Ramdisks](#ramdisks)
---------------------

cargo-mutants causes the Rust toolchain (and, often, the program under test) to read and write *many* temporary files. Setting the temporary directory onto a ramdisk can improve performance significantly. This is particularly important with parallel builds, which might otherwise hit disk bandwidth limits.

See your OS’s documentation for how to configure a ramdisk.

To temporarily configure a ramdisk on Linux as an experiment:

```
sudo mkdir /ram
sudo mount -t tmpfs /ram /ram
sudo chmod 1777 /ram
env TMPDIR=/ram cargo mutants
```

Some Rust build directories can be multiple gigabytes in size, and if you use `cargo mutants -j` there will be several directories of that size. Be careful that the ramdisk does not use so much memory that it causes the system to swap.

[Using faster linkers](#using-faster-linkers)
---------------------------------------------

Because cargo-mutants does many incremental builds, link time is important, especially if the test suite is relatively fast.

Using a non-default linker can give a significant performance improvement. The exact amount will depend on the project.

Using the [Mold linker](https://github.com/rui314/mold) on Unix can give a 20% performance improvement, depending on the tree.

On Linux, the [Wild linker](https://github.com/davidlattimore/wild) can give a significant performance improvement, potentially even better than Mold. On one tree, using Wild cut the time to run cargo-mutants by more than half.

[Fail-fast tests](#fail-fast-tests)
===================================

When cargo-mutants runs the test suite, it only needs to find out if any tests fail, and so it’s desirable that the test suite stop on the first failure.

In `cargo test` there are separate fail-fast configurations at two levels: the whole target and the individual test.

By default, `cargo test` will stop running test targets after the first one fails. Do not pass `--no-fail-fast` to `cargo test` under cargo-mutants.

Rust nightly releases after 1.92.0-nightly (2025-09-18) accept a `--fail-fast` option to the test harness. (This is distinct from the `--fail-fast` option to `cargo test`.) This causes the test target to stop after the first individual test fails. This can significantly improve cargo-mutants performance in the common case where there are many tests in a single target or some of them are slow.

If you have a sufficiently recent toolchain you can enable this in the [`cargo_test_args`](#passing-options-to-cargo):

```
cargo mutants -- -- -Zunstable-options --fail-fast
```

*Note*: There are two `--` separators: the first delimits the arguments from `cargo mutants` to be passed to `cargo test` and the second delimits the arguments from `cargo test` so they are passed to the test target.

[Parallelism](#parallelism)
===========================

After the initial test of the unmutated tree, cargo-mutants can run multiple
builds and tests of the tree in parallel on a single machine. Separately, you can
[shard](#sharding) work across multiple machines.

**Caution:** `cargo build` and `cargo test` internally spawn many threads and processes and can be very resource hungry. Don’t set `--jobs` too high, or your machine may thrash, run out of memory, or overheat.

[Background](#background)
-------------------------

Even though cargo builds, rustc, and Rust’s test framework launch multiple
processes or threads, they typically spend some time waiting for straggler tasks, during which time some CPU cores are idle. For example, a cargo build commonly ends up waiting for a single-threaded linker for several seconds.

Running one or more build or test tasks in parallel can use up this otherwise wasted capacity.
This can give significant performance improvements, depending on the tree under test and the hardware resources available.

[Timeouts](#timeouts-2)
-----------------------

Because tests may be slower with high parallelism, or may exhibit more variability in execution time, you may see some spurious timeouts, and you may need to set `--timeout` manually to allow enough safety margin. (User feedback on this is welcome.)

[Non-hermetic tests](#non-hermetic-tests)
-----------------------------------------

If your test suite is non-hermetic – for example, if it talks to an external database – then running multiple jobs in parallel may cause test flakes. `cargo-mutants` is just running multiple copies of `cargo test` simultaneously: if that doesn’t work in your tree, then you can’t use this option.

[Choosing a job count](#choosing-a-job-count)
---------------------------------------------

You should set the number of jobs very conservatively, starting at `-j2` or `-j3`.

Higher settings are only likely to be helpful on very large machines, perhaps with >100 cores and >256GB RAM.

Unlike with `make`, setting `-j` proportionally to the number of cores is unlikely to work out well, because so the Rust build and test tools already parallelize very aggressively.

The best setting will depend on many factors including the behavior of your
program’s test suite, the amount of memory on your system, and your system’s
behavior under high load. Ultimately you’ll need to experiment to find the best setting.

To tune the number of jobs, you can watch `htop` or some similar program while the tests are running, to see whether cores are fully utilized or whether the system is running out of memory. On laptop or desktop machines you might also want to watch the temperature of the CPU.

As well as using more CPU and RAM, higher `-j` settings will also use more disk space in your temporary directory: Rust `target` directories can commonly be 2GB or more, and there will be one per parallel job, plus whatever temp files your test suite might create.

[Interaction with `--test-threads`](#interaction-with---test-threads)
---------------------------------------------------------------------

The Rust test framework exposes a `--test-threads` option controlling how many threads run inside a test binary. cargo-mutants doesn’t set this, but you can set it from the command line, along with other parameters to the test binary. You might need to set this if your test suite is non-hermetic with regard to global process state.

Limiting the number of threads inside a single test binary would tend to make that binary less resource-hungry, and so *might* allow you to set a higher `-j` option.

Reducing the number of test threads to increase `-j` seems unlikely to help performance in most trees.

[Jobserver](#jobserver)
=======================

The GNU Jobserver protocol enables a build system to limit the total number of concurrent jobs at any point in time.

By default, cargo-mutants starts a jobserver configured to allow one job per CPU. This limit applies across all the subprocesses spawned by cargo-mutants, including all parallel jobs. This allows you to use `--jobs` to run multiple test suites in parallel, without causing excessive load on the system from running too many compiler tasks in parallel.

`--jobserver=false` disables running the jobserver.

`--jobserver-tasks=N` sets the number of tasks that the jobserver will allow to run concurrently.

The Rust test framework does not currently use the jobserver protocol, so it won’t affect tests, only builds. However, the jobserver can be observed by tests
and build scripts in `CARGO_MAKEFLAGS`.

[Sharding](#sharding)
=====================

In addition to [running multiple jobs locally](#parallelism), cargo-mutants can also run jobs on multiple machines, to get an overall result faster by using more CPU cores.

Each job tests a subset of mutants, selected by a shard. Shards are described as `k/n`, where `n` is the number of shards and `k` is the index of the shard, from 0 to `n-1`.

There is no runtime coordination between shards: they each independently discover the available mutants and then select a subset based on the `--shard` option.

When `--list` and `--shard` are used together, only the mutants in the selected shard are listed.

If any shard fails then that would indicate that some mutants were missed, or there was some other problem.

[Consistency across shards](#consistency-across-shards)
-------------------------------------------------------

**CAUTION:**
All shards must be run with the same arguments, and the same sharding denominator `n`, or the results will be meaningless, as they won’t agree on how to divide the work.

Sharding can be combined with filters or shuffling, as long as the filters are set consistently in all shards. Sharding can also combine with `--in-diff`, again as long as all shards see the same diff.

[Setting up sharding](#setting-up-sharding)
-------------------------------------------

Your CI system or other tooling is responsible for launching multiple shards, and for collecting the results. You’re responsible for choosing the number of shards (see below).

For example, in GitHub Actions, you could use a matrix job to run multiple shards:

```
# Example of using a GitHub Actions matrix to shard the mutants run into 8 parts.

# See https://github.com/sourcefrog/cargo-mutants/blob/main/.github/workflows/tests.yml for a full example.

# Only run this on PRs or main branch commits that could affect the results,
# so we don't waste time on doc-only changes. Adjust these paths and branch names
# to suit your project.
on:
  pull_request:
    paths:
      - ".cargo/*.toml"
      - ".github/workflows/tests.yml"
      - "Cargo.*"
      - "mutants_attrs/**"
      - "src/**"
      - "testdata/**"
      - "tests/**"
  push:
    branches:
      - main
    # Actions doesn't support YAML references, so it's repeated here
    paths:
      - ".cargo/*.toml"
      - ".github/workflows/tests.yml"
      - "Cargo.*"
      - "mutants_attrs/**"
      - "src/**"
      - "testdata/**"
      - "tests/**"

jobs:
  # Before testing mutants, run the build and tests on all platforms.
  # You probably already have CI configuration like this, so don't duplicate it,
  # merge cargo-mutants into your existing workflow.
  test:
    strategy:
      matrix:
        os: [macOS-latest, ubuntu-latest, windows-latest]
        version: [stable, nightly]
    runs-on: ${{ matrix.os }}
    steps:
      - uses: actions/checkout@v6
      - uses: dtolnay/rust-toolchain@master
        with:
          toolchain: ${{ matrix.version }}
          components: rustfmt
      - uses: swatinem/rust-cache@v2
      - name: rustfmt
        run: cargo fmt --all -- --check
      - name: Build
        run: cargo build --all-targets
      - name: Test
        run: cargo test --workspace
  cargo-mutants:
    runs-on: ubuntu-latest
    # Often you'll want to only run this after the build is known to pass its basic tests,
    # to avoid wasting time, and to allow using --baseline=skip.
    needs: [test]
    strategy:
      fail-fast: false # Collect all mutants even if some are missed
      matrix:
        shard: [0, 1, 2, 3, 4, 5, 6, 7]
    steps:
      - uses: actions/checkout@v6
      - uses: dtolnay/rust-toolchain@master
      - uses: Swatinem/rust-cache@v2
      - uses: taiki-e/install-action@v2
        name: Install cargo-mutants using install-action
        with:
          tool: cargo-mutants
      # Set an appropriate timeout for your tree here.
      # The denominator of the shard count must be the number of shards.
      - name: Mutants
        run: |
          cargo mutants --no-shuffle -vV --shard ${{ matrix.shard }}/8 --baseline=skip --timeout 300 --in-place
      - name: Archive mutants.out
        uses: actions/upload-artifact@v7
        if: always()
        with:
          path: mutants.out
          name: mutants-shard${{matrix.shard}}.out
```

Note that the number of shards is set to match the `/8` in the `--shard` argument.

[Skipping the baseline](#skipping-the-baseline)
-----------------------------------------------

[Sharding works with `--baseline=skip`](#baseline-tests), to avoid the cost of running the baseline on every shard. But, if you do this, then you must ensure that the tests suite is passing in the baseline, for example by checking it in a previous CI step.

[Sharding algorithm](#sharding-algorithm)
-----------------------------------------

The `--sharding` command line and config option controls the algorithm by which mutants are distributed across shards.

* `slice` (the default): The first `n / k` mutants are assigned to shard 0, and so on. Because each shard successively builds related versions of the code, incremental builds may be faster, particularly in trees with many packages.
* `round-robin`: Mutant `i` is assigned to shard `i % n`. This distributes the mutants evenly across shards and is likely to cause shards to finish at similar times.

[Performance of sharding](#performance-of-sharding)
---------------------------------------------------

Each mutant does some constant upfront work:

* Any CI setup including starting the machine, getting a checkout, installing a Rust toolchain, and installing cargo-mutants
* An initial clean build of the code under test
* A baseline run of the unmutated code (unless this is skipped)

Then, for each mutant in its shard, it does an incremental build and runs all the tests.

Each shard runs the same number of mutants, +/-1. Typically this will mean they each take roughly the same amount of time, although it’s possible that some shards are unlucky in drawing mutants that happen to take longer to test.

A rough model for the overall execution time for all of the shards, allowing for this work occurring in parallel, is

```
SHARD_STARTUP + (CLEAN_BUILD + TEST) + (N_TOTAL_MUTANTS / N_SHARDS) * (INCREMENTAL_BUILD + TEST)
```

The total cost in CPU seconds can be modelled as:

```
N_SHARDS * (SHARD_STARTUP + CLEAN_BUILD + TEST) + N_MUTANTS * (INCREMENTAL_BUILD + TEST)
```

As a result, if you use many shards the cost of the initial build will dominate, and the overall time will converge towards the time for a clean build, a baseline test, and the test of one mutant.

[Choosing a number of shards](#choosing-a-number-of-shards)
-----------------------------------------------------------

Because there’s some constant overhead for every shard there will be diminishing returns and increasing ineffiency if you use too many shards. (In the extreme cases where there are more shards than mutants, some of them will find they have nothing to do and immediately exit.)

As a rule of thumb, you should probably choose `n` such that each worker runs at least 10 mutants, and possibly much more. 8 to 32 shards might be a good place to start.

The optimal setting probably depends on how long your tree takes to build from zero and incrementally, how long the tests take to run, and the performance of your CI system.

If your CI system offers a choice of VM sizes you might experiment with using smaller or larger VMs and more or less shards: the optimal setting probably also depends on your tree’s ability to exploit larger machines.

You should also think about cost and capacity constraints in your CI system, and the risk of starving out other users.

cargo-mutants has no internal scaling constraints to prevent you from setting `n` very large, if cost, efficiency and CI capacity are not a concern.

[Sampling mutants](#sampling-mutants)
-------------------------------------

An option like `--shard 1/100` can be used to run 1% of all the generated mutants for testing cargo-mutants, to get a sense of whether it works or to see how it performs on some tree.

[Testing code changed in a diff](#testing-code-changed-in-a-diff)
=================================================================

If you’re working on a large project or one with a long test suite, you may not want to test the entire codebase every time you make a change. You can use `cargo-mutants --in-diff` to test only mutants generated from recently changed code.

The `--in-diff DIFF_FILE` option tests only mutants that overlap with regions changed in the diff.

The diff is expected to either have a prefix of `b/` on the new filename, which is the format produced by `git diff`, or no prefix.

Some ways you could use `--in-diff`:

1. Before submitting code, check your uncommitted changes with `git diff`.
2. In CI, or locally, check the diff between the current branch and the base branch of the pull request.

Changes to non-Rust files, or files from which no mutants are produced, are ignored.

`--in-diff` is applied on the output of other filters including `--package` and `--regex`. For example, `cargo mutants --in-diff --package foo` will only test mutants in the `foo` package that overlap with the diff.

[Caution](#caution-1)
---------------------

`--in-diff` makes tests faster by covering the mutants that are most likely to be missed in the changed code. However, it’s certainly possible that edits in one region cause code in a different region or a different file to no longer be well tested. Incremental tests are helpful for giving faster feedback, but they’re not a substitute for a full test run.

The diff is only matched against the code under test, not the test code. So, a diff that only deletes or changes test code won’t cause any mutants to run, even though it may have a very material effect on test coverage.

[Example](#example-1)
---------------------

In this diff, we’ve added a new function `two` to `src/lib.rs`, and the existing code is unaltered. With `--in-diff`, `cargo-mutants` will only test mutants that affect the function `two`.

```
```diff
--- a/src/lib.rs    2023-11-12 13:05:25.774658230 -0800
+++ b/src/lib.rs    2023-11-12 12:54:04.373806696 -0800
@@ -2,6 +2,10 @@
     "one".to_owned()
 }

+pub fn two() -> String {
+    format!("{}", 2)
+}
+
 #[cfg(test)]
 mod test_super {
     use super::*;
@@ -10,4 +14,9 @@
     fn test_one() {
         assert_eq!(one(), "one");
     }
+
+    #[test]
+    fn test_two() {
+        assert_eq!(two(), "2");
+    }
 }
```

[Integrations](#integrations)
=============================

[Shell completion](#shell-completion)
-------------------------------------

The `--completions SHELL` emits completion scripts for the given shell.

The right place to install these depends on your shell and operating system.

For example, for Fish[1](#footnote-fishconf):

```
cargo mutants --completions fish >~/.config/fish/conf.d/cargo-mutants-completions.fish
```

[vim-cargomutants](#vim-cargomutants)
-------------------------------------

[`vim-cargomutants`](https://github.com/yining/vim-cargomutants) provides commands
view cargo-mutants results, see the diff of mutations, and to launch cargo-mutants
from within vim.

---

1. This command installs them to `conf.d` instead of `completions` because you may have completions for several `cargo` plugins. [↩](#fr-fishconf-1)

[Continuous integration](#continuous-integration)
=================================================

You might want to use cargo-mutants in your continuous integration (CI) system, to ensure that no uncaught mutants are merged into your codebase.

There are at least two complementary ways to use cargo-mutants in CI:

1. [Check for mutants produced in the code changed in a pull request](#incremental-tests-of-pull-requests). This is typically *much* faster than testing all mutants, and is a good way to ensure that newly merged code is well tested, and to facilitate conversations about how to test the PR.
2. Checking that all mutants are caught, on PRs or on the development branch.

[Recommendations for CI](#recommendations-for-ci)
-------------------------------------------------

* Use the [`--in-place`](#testing-in-place) option to avoid copying the tree.

[Installing into CI](#installing-into-ci)
-----------------------------------------

The recommended way to install cargo-mutants is using [install-action](https://github.com/taiki-e/install-action), which will fetch a binary from cargo-mutants most recent GitHub release, which is faster than building from source. You could alternatively use [baptiste0928/cargo-install](https://github.com/baptiste0928/cargo-install) which will build it from source in your worker and cache the result.

[Example workflow](#example-workflow)
-------------------------------------

Here is an example of a GitHub Actions workflow that runs mutation tests and uploads the results as an artifact. This will fail if it finds any uncaught mutants.

The recommended way to install cargo-mutants is using [install-action](https://github.com/taiki-e/install-action), which will fetch a binary from cargo-mutants most recent GitHub release, which is faster than building from source. You could alternatively use [baptiste0928/cargo-install](https://github.com/baptiste0928/cargo-install) which will build it from source in your worker and cache the result.

```
# Example of how to configure a GitHub Actions workflow to run `cargo mutants`
# on every push to main and every pull request that changes the code.

# You could run this standalone or merge it into a workflow that runs other tests.

name: cargo-mutants

env:
  CARGO_TERM_COLOR: always

on:
  push:
    branches:
      - main
  pull_request:
    # Only test PR if it changes something that's likely to affect the results, because
    # mutant tests can take a long time. Adjust these paths to suit your project.
    paths:
      - ".cargo/mutants.toml"
      - ".github/workflows/tests.yml"
      - "Cargo.*"
      - "src/**"
      - "testdata/**"
      - "tests/**"

jobs:
  cargo-mutants:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - uses: taiki-e/install-action@v2
        with:
          tool: cargo-mutants
      - run: cargo mutants -vV --in-place
      - uses: actions/upload-artifact@v7
        if: always()
        with:
          name: mutants-out
          path: mutants.out
```

The workflow used by cargo-mutants on itself can be seen at
<https://github.com/sourcefrog/cargo-mutants/blob/main/.github/workflows/tests.yml>, but this is different from what you will typically want to use, because it runs cargo-mutants from HEAD.

[Annotations](#annotations)
---------------------------

cargo-mutants will emit GitHub Actions structured annotations when it detects that it’s running within an action. (Specifically, when `$GITHUB_ACTION` is set.)

This behavior can be forced on with the `--annotations=github` option, or off with `--annotations=none`.

[Incremental tests of pull requests](#incremental-tests-of-pull-requests)
=========================================================================

You can use `--in-diff` to test only the code that has changed in a pull request. This can be useful for incremental testing in CI, where you want to test only the code that has changed since the last commit.

For example, you can use the following workflow to test only the code that has changed in a pull request:

```
# An example of how to run cargo-mutants on only the sections of code that have changed in a pull request,
# using the `--in-diff` feature of cargo-mutants.
#
# This can give much faster feedback on pull requests, but can miss some problems that
# would be found by running mutants on the whole codebase.

name: Tests

permissions:
  contents: read

env:
  CARGO_TERM_COLOR: always

on:
  push:
    branches:
      - main
  pull_request:

jobs:
  incremental-mutants:
    runs-on: ubuntu-latest
    if: github.event_name == 'pull_request'
    steps:
      - uses: actions/checkout@v6
        with:
          fetch-depth: 0
      - name: Relative diff
        run: |
          git branch -av
          git diff origin/${{ github.base_ref }}.. | tee git.diff
      - uses: Swatinem/rust-cache@v2
      - uses: taiki-e/install-action@v2
        name: Install cargo-mutants using install-action
        with:
          tool: cargo-mutants
      - name: Mutants
        run: |
          cargo mutants --no-shuffle -vV --in-diff git.diff
      - name: Archive mutants.out
        uses: actions/upload-artifact@v7
        if: always()
        with:
          name: mutants-incremental.out
          path: mutants.out
```

[How cargo-mutants works](#how-cargo-mutants-works)
===================================================

The basic approach is:

* Build a list of mutations:

  + Run `cargo metadata` to find directories containing Rust source files.
  + Walk all source files and parse each one looking for functions.
  + Skip functions that should not be mutated for any of several reasons:
    because they’re tests, because they have a `#[mutants::skip]` attribute,
    etc.
  + For each function, depending on its return type, generate every mutation
    pattern that produces a result of that type.
* Make a copy of the source tree into a scratch directory, excluding
  version-control directories like `.git` and the `/target` directory. The same directory is reused across all the mutations to benefit from incremental builds.

  + After copying the tree, cargo-mutants scans the top-level `Cargo.toml` and any
    `.cargo/config.toml` for relative dependencies. If there are any, the paths are
    rewritten to be absolute, so that they still work when cargo is run in the
    scratch directory.
  + Before applying any mutations, check that `cargo test` succeeds in the
    scratch directory: perhaps a test is already broken, or perhaps the tree
    doesn’t build when copied because it relies on relative paths to find
    dependencies, etc. This is called the “baseline” test.
  + If running more than one parallel job, make the appropriate number of
    additional scratch directories.
* For each mutation:

  + Apply the mutation to the scratch tree by patching the affected file.
  + Run `cargo test --no-run`: if this fails, the mutant is unviable, and that’s ok.
  + Run `cargo test` in the tree, saving output to a log file.
  + If the the tests fail, that’s good: the mutation was somehow
    caught.
  + If the tests succeed, that might mean test coverage was
    inadequate, or it might mean we accidentally generated a no-op mutation.
  + Revert the mutation to return the tree to its clean state.

The file is parsed using the [`syn`](https://docs.rs/syn) crate, but mutations
are applied textually, rather than to the token stream, so that unmutated code
retains its prior formatting, comments, line numbers, etc. This makes it
possible to show a text diff of the mutation and should make it easier to
understand any error messages from the build of the mutated code.

For more details, see [DESIGN.md](https://github.com/sourcefrog/cargo-mutants/blob/main/DESIGN.md).

[Goals](#goals)
===============

**The goal of cargo-mutants is to be *easy* to run on any Rust source tree, and
to tell you something *interesting* about areas where bugs might be lurking or
the tests might be insufficient.**

The detailed goals in this section are intended to generally guide development
priorities and tradeoffs. For example, the goal of *ease* means that we will
generally prefer to automatically infer reasonable default behavior rather than
requiring the user to configure anything at first. The goal of being
*interesting* means that we will generally only enable by default features that
seem reasonably likely to say something important about test quality to at least
some users.

[Ease](#ease)
-------------

Being *easy* to use means:

* cargo-mutants requires no changes to the source tree or other setup: just
  install and run. So, if it does not find anything interesting to say about a
  well-tested tree, it didn’t cost you much. (This worked out really well:
  `cargo install cargo-mutants && cargo mutants` will do it.)
* There is no chance that running cargo-mutants will change the released
  behavior of your program (other than by helping you to fix bugs!), because you
  don’t need to change the source to use it.
* cargo-mutants should be reasonably fast even on large Rust trees. The overall
  run time is, roughly, the product of the number of viable mutations multiplied
  by the time to run the test suite for each mutation. Typically, one `cargo mutants` run will give you all the information it can find about missing test
  coverage in the tree, and you don’t need to run it again as you iterate on
  tests, so it’s relatively OK if it takes a while.

  (There is currently very little overhead beyond the cost to do an incremental
  build and run the tests for each mutant, but that can still take a while for
  large trees that produce many mutants especially if their test suite takes a
  while.)
* cargo-mutants should run correctly on any Rust source trees that are built and
  tested by Cargo, that will build and run their tests in a copy of the tree,
  and that have hermetic tests.
* cargo-mutants shouldn’t crash or hang, even if it generates mutants that cause
  the software under test to crash or hang.
* The results should be reproducible, assuming the build and test suite is
  deterministic.
* cargo-mutants should avoid generating unviable mutants that don’t compile,
  because that wastes time. However, when it’s uncertain whether the mutant will
  build, it’s worth trying things that *might* find interesting results even if
  they might fail to build. (It does currently generate *some* unviable
  mutants, but typically not too many, and they don’t have a large effect on
  runtime in most trees.)
* Realistically, cargo-mutants may generate some mutants that aren’t caught by
  tests but also aren’t interesting, or aren’t feasible to test. In those cases
  it should be easy to permanently dismiss them (e.g. by adding a
  `#[mutants::skip]` attribute or a config file.)

[Interestingness](#interestingness)
-----------------------------------

Showing *interesting results* mean:

* cargo-mutants should tell you about places where the code could be wrong and
  the test suite wouldn’t catch it. If it doesn’t find any interesting results
  on typical trees, there’s no point. Aspirationally, it will even find useful
  results in code with high line coverage, when there is code that is reached by
  a test, but no test depends on its behavior.
* In superbly-tested projects cargo-mutants may find nothing to say, but hey, at
  least it was easy to run, and hopefully the assurance that the tests really do
  seem to be good is useful data.
* *Most*, ideally all, findings should indicate something that really should be
  tested more, or that may already be buggy, or that’s at least worth looking at.
* It should be easy to understand what the output is telling you about a
  potential bug that wouldn’t be caught. (This seems true today.) It might take
  some thought to work out *why* the existing tests don’t cover it, or how to
  check it, but at least you know where to begin.
* As much as possible cargo-mutants should avoid generating trivial mutants,
  where the mutated code is effectively equivalent to the original code, and so
  it’s not interesting that the test suite doesn’t catch the change.
* For trees that are thoroughly tested, you can use `cargo mutants` in CI to
  check that they remain so.

[How is mutation testing different to coverage measurement?](#how-is-mutation-testing-different-to-coverage-measurement)
========================================================================================================================

Coverage measurements tell you which lines of code (or other units) are reached
while running a test. They don’t tell you whether the test really *checks*
anything about the behavior of the code.

For example, a function that writes a file and returns a `Result` might be
covered by a test that checks the return value, but not by a test that checks
that the file was actually written. cargo-mutants will try mutating the function
to simply return `Ok(())` and report that this was not caught by any tests.

Historically, rust coverage measurements have required manual setup of several
OS and toolchain-dependent tools, although this is improving. Because
`cargo-mutants` just runs `cargo` it has no OS-specific or tight toolchain
integrations, and so is simple to install and run on any Rust source tree.
cargo-mutants also needs no special tools to view or interpret the results.

Coverage tools also in some cases produce output that is hard to interpret, with
lines sometimes shown as covered or not due to toolchain quirks that aren’t easy
to map to direct changes to the test suite. cargo-mutants produces a direct list
of changes that are not caught by the test suite, which can be quickly reviewed
and prioritized.

One drawback of mutation testing is that it runs the whole test suite once per
generated mutant, so it can be slow on large trees with slow test suites. There
are [some techniques to speed up cargo-mutants](#improving-performance), including
[running multiple tests in parallel](#parallelism).

[How is mutation testing different to fuzzing?](#how-is-mutation-testing-different-to-fuzzing)
==============================================================================================

Fuzzing is a technique for finding bugs by feeding pseudo-random inputs to a
program, and is particularly useful on programs that parse complex or untrusted
inputs such as binary file formats or network protocols.

Mutation testing makes algorithmically-generated changes to a copy of the
program source, and measures whether the test suite catches the change.

The two techniques are complementary. Although some bugs might be found by
either technique, fuzzing will tend to find bugs that are triggered by complex
or unusual inputs, whereas mutation testing will tend to point out logic that
might be correct but that’s not tested.

[Limitations, caveats, known bugs, and future enhancements](#limitations-caveats-known-bugs-and-future-enhancements)
====================================================================================================================

[Cases where cargo-mutants *can’t* help](#cases-where-cargo-mutants-cant-help)
------------------------------------------------------------------------------

cargo-mutants can only help if the test suite is hermetic: if the tests are
flaky or non-deterministic, or depend on external state, it will draw the wrong
conclusions about whether the tests caught a bug.

If you rely on testing the program’s behavior by manual testing, or by an
integration test not run by `cargo test`, then cargo-mutants can’t know this,
and will only tell you about gaps in the in-tree tests. It may still be helpful
to run mutation tests on only some selected modules that do have in-tree tests.

Running cargo-mutants on your code won’t, by itself, make your code better. It
only helps suggest places you might want to improve your tests, and that might
indirectly find bugs, or prevent future bugs. Sometimes the results will point
out real current bugs. But it’s on you to follow up. (However, it’s really easy
to run, so you might as well look!)

cargo-mutants typically can’t do much to help with crates that primarily
generate code using macros or build scripts, because it can’t “see” the code
that’s generated. (You can still run it, but it’s may generate very few
mutants.)

[Stability](#stability)
-----------------------

cargo-mutants behavior, output formats, command-line syntax, json output
formats, etc, may change from one release to the next.

[Limitations and known bugs](#limitations-and-known-bugs)
---------------------------------------------------------

cargo-mutants currently only supports mutation testing of Rust code that builds
using `cargo` and where the tests are run using `cargo test`. Support for other tools such as Bazel or Nextest could in principle be added.

cargo-mutants sees the AST of the tree but doesn’t fully “understand” the types, so sometimes generates unviable mutants or misses some opportunities to generate interesting mutants.

cargo-mutants reads `CARGO_ENCODED_RUSTFLAGS` and `RUSTFLAGS` environment variables, and sets `CARGO_ENCODED_RUSTFLAGS`. It does not read `.cargo/config.toml` files, and so any rust flags set there will be ignored.

cargo-mutants does not yet understand conditional compilation, such as
`#[cfg(target_os = "linux")]`. It will report functions for other platforms as
missed, when it should know to skip them.

### [Support for other build tools](#support-for-other-build-tools)

cargo-mutants currently only works with Cargo, but could in principle be extended to work with other build tools such as Bazel.

cargo-mutants contains two main categories of code, which are mostly independent:

1. Code for reading Rust source code, parsing it, and mutating it: this is not
   specific to Cargo.
2. Code for finding the modules to mutate and their source files, finding the tree to copy, adjusting paths after it is copied, and finally running builds and tests. This is very Cargo-specific, but should not be too hard to generalize.

The main precondition for supporting Bazel is a realistic test case: preferably an open source Rust tree built with Bazel, or at least a contributor with a Bazel-based Rust tree who is willing to help test and debug and to produce some test cases.

(See <https://github.com/sourcefrog/cargo-mutants/issues/77> for more discussion.)

[How to help](#how-to-help)
===========================

[Sponsoring development](#sponsoring-development)
-------------------------------------------------

Making a donation is a great way to show that cargo-mutants is useful to you, and to encourage and support future development.

[You can make a recurring or one-time donation via GitHub Sponsors](https://github.com/sponsors/sourcefrog), or [one-time donation directly via Stripe](https://donate.stripe.com/fZu6oH6ry9I6epVfF7dfG00).

For larger donations I’m open to prioritizing features or bug fixes.

[Bug reports](#bug-reports)
---------------------------

Experience reports in [GitHub Discussions](https://github.com/sourcefrog/cargo-mutants/discussions) or issues are very welcome:

* Did it find a bug or important coverage gap?
* Did it fail to build and test your tree? (Some cases that aren’t supported yet
  are already listed in this doc or the bug tracker.)

It’s especially helpful if you can either point to an open source tree that will
reproduce the problem (or success) or at least describe how to reproduce it.

If you are interested in contributing a patch, please read [CONTRIBUTING.md](https://github.com/sourcefrog/cargo-mutants/blob/main/CONTRIBUTING.md).

[Stability](#stability-1)
=========================

[Reproducibility within a single version](#reproducibility-within-a-single-version)
-----------------------------------------------------------------------------------

The results of running `cargo mutants` should be deterministic and reproducible assuming that the build and test process for the code under test is also deterministic. Any nondeterminism is a bug.

By default, the order in which mutants are tested is randomized. If the tests are hermetic, this should make no difference other than the order in which the output is presented. This can be disabled with `--no-shuffle`.

If multiple parallel jobs are run, the results should be the same as running the same number of serial jobs, except for the order of the output.

[Reproducibility across versions](#reproducibility-across-versions)
-------------------------------------------------------------------

cargo-mutants behavior may change between versions, although we will attempt to minimize disruption and to document any changes in the [changelog](#cargo-mutants-changelog).

In particular the following changes can be expected:

* Addition of new mutation patterns, so that later versions generate new mutants.
* Removal or changes of existing mutation patterns if they turn out to generate too many unviable mutants or too few interesting mutants.
* Changes to the built-in heuristics controlling what code is skipped or mutated. For example, an earlier version failed to skip functions marked with `#![cfg(test)]` and this was fixed in a later version.
* Addition of new information to the JSON output files. Removal of existing files or fields will be avoided where possible.
* Changes to the presentation of mutant names in the console and in JSON.
* Changes to console output and progress.
* `cfg` and `cfg_attr` predicates are not currently evaluated: `cfg(windows)` code will still be mutated on Unix, and `cfg_attr(any(), mutants::skip)` will still be skipped. This is [considered to be a bug](https://github.com/sourcefrog/cargo-mutants/issues/50) and will change in future.

As a result of all these, a tree that passes all mutants in one version may fail some in a later version, and vice versa.

[cargo-mutants changelog](#cargo-mutants-changelog)
===================================================

[Unreleased](#unreleased)
-------------------------

* New: `#[mutants::exclude_re("pattern")]` attribute to exclude specific mutations by regex, without disabling all mutations on the function. The attribute can be placed on functions, `impl` blocks, `trait` blocks, modules, files, and on expressions that can carry an attribute (such as `match`, struct literals, call expressions, method calls, and unary expressions). Multiple patterns can be applied. Also supported within `cfg_attr`. Requires the [mutants](https://crates.io/crates/mutants) crate version `0.0.5` or later.
* Fixed: `#[mutants::skip]` (and `#[cfg_attr(..., mutants::skip)]`) is now honoured when placed on `const` and `static` items, including associated constants in `impl` and `trait` blocks. Previously the attribute was silently ignored on these items and operator mutants inside the initializer expression were still generated ([#508](https://github.com/sourcefrog/cargo-mutants/issues/508)).
* Fixed: Apply `--re` and `--exclude-re` name filters to struct-field deletion mutants.
* Fixed: Shorter temporary directory names on Windows, to reduce the risk of running into the 260-character path limit.
* Fixed: Support for Illumos, by updating to `fs4`.

[27.1.0](#2710)
---------------

Released 2026-06-02.

* Fixed: Support the new TOML 1.1 syntax that’s supported by Cargo in Rust 1.94. Thanks to @Coruscant11.
* New: Mutate `NonZero<T>` into `1`, and also into `-1` when `T` is or may be signed. Previously, only types like `NonZeroUsize` were mutated.
* Docs: Clarify that `#[mutants::skip]` is honoured at every scope where attributes can be placed, not only on functions: `impl` blocks, `trait` declarations, modules, files (as `#![mutants::skip]`), and expressions that can carry an outer attribute. Only the documentation was misleading; the behaviour is unchanged.
* Fixed: Set the mtime on files copied using reflinks to the scratch directory, so that they’re not deleted prematurely by tools that delete old files from `/tmp`.

[27.0.0](#2700)
---------------

Released 2026-03-07.

* Changed: Command line values for `--file`, `--exclude`, `--examine-re`, and `--exclude-re` are now combined with, rather than replacing, values given in the configuration file, consistently with every other option that takes a list. (Use `--config=OTHER` or `--no-config` to avoid using values in the configuration.) Thanks to @sandersaares for pointing this out.
* New: `--Zmutate-file` lists the mutants generated from a single Rust source file in text or JSON, without reading or requiring a containing package. This is intended as an aid for developing and debugging mutation patterns.

[26.2.0 - 2026-01-31](#2620---2026-01-31)
-----------------------------------------

* New: Mutation diffs are included in JSON listings and `mutants.json`.
* Fixed: Mutate `NonZeroUsize` into e.g. `1.try_into().unwrap()`: the previously generated mutants were always unviable. Thanks to @sandersaares.

[26.1.2 - 2026-01-15](#2612---2026-01-15)
-----------------------------------------

* No content changes, just iterating on release automation.

[26.1.1 - 2026-01-15](#2611---2026-01-15)
-----------------------------------------

* Switch to using release-plz for release automation.

[26.1.0 - 2026-01-15](#2610---2026-01-15)
-----------------------------------------

* New: Added a `name` field in the JSON representation of mutants. Thanks to @0xLoopTheory.
* Changed: Minimum supported Rust version increased to 1.88.
* Fixed: Fix build on musl by disabling, for now, reflink copies.
* Fixed: Don’t error on diffs that contain only git file moves, by moving to Flickzeug. Thanks to @eirnym.

[26.0.0 2025-12-07](#2600-2025-12-07)
-------------------------------------

* Changed: The default is now *not* to shuffle mutants: they run in the deterministic order they are generated in the source tree. This should give somewhat better locality of reference due to consecutively testing changes in each package or module. The previous behavior can be restored with `--shuffle`.
* New: `--cargo-test-arg` option to pass additional arguments to `cargo test`.
* New: `--sharding` option to control how mutants are distributed across multiple machines, with choices of `slice` or `round-robin`.
* Changed: The default sharding strategy is now `slice`; previously it was `round-robin`. Sliced sharding gives each worker better locality of reference due to testing changes to related packages, but may make the runtime more uneven between workers if some packages are slower to test than others.
* Changed: Tree copying now attempts to use reflinks (copy-on-write) for faster copying on supported filesystems (Btrfs, XFS, APFS), with automatic fallback to regular copying.
* Book: Recommend using the `-Zunstable-options --fail-fast` argument to test targets to speed up mutation testing, on recent nightly toolchains.
* Fixed: Don’t error if the `--in-diff` patch file contains non-UTF-8 data in non-Rust files, or contains messages about binary files or git index changes.
* New: `start_time` and `end_time` fields in `outcomes.json`.
* New: Delete individual fields from struct literals that have a base (default) expression like `..Default::default()` or `..base_value`. This checks that tests verify each field is set correctly and not just relying on default values.
* New: `cargo_mutants_version` field in `outcomes.json`.
* Changed: Functions with attributes whose path ends with `test` are now skipped, not just those with the plain `#[test]` attribute. This means functions with `#[tokio::test]`, `#[sqlx::test]`, and similar testing framework attributes are automatically excluded from mutation testing.
* Changed: The bitwise assignment operators `&=` and `|=` are no longer mutated to `^=`. In code that accumulates bits into a bitmap starting from zero (e.g., `bitmap |= new_bits`), `|=` and `^=` produce the same result, making such mutations uninformative.

[25.3.1 2025-08-10](#2531-2025-08-10)
-------------------------------------

* Fixed: cargo-mutants’ own tests were failing on nightly due to a change in the format of messages emitted by tests.

[25.3.0 2025-08-10](#2530-2025-08-10)
-------------------------------------

* New: A specific clearer error if a valid non-empty diff changes no Rust source files, and so matches no mutants. Thanks to @brunoerg.
* New: cargo-mutants can emit GitHub Actions structured annotations for missed mutants, which appear as warnings outside of the log text. This behavior is on by default when the `GITHUB_ACTION` environment variable is set, can be forced on with `--annotations=github` and forced off with `--annotations=none`.

[25.2.2 2025-07-18](#2522-2025-07-18)
-------------------------------------

* Changed: The mutant name of “replace match guard” mutations now includes the original match guard, for example `replace match guard path.path.is_ident("str") with true in type_replacements`. Similarly, the “delete match arm” mutation includes the pattern of the arm, for example `delete match arm BinOp::BitOr(_) in ...`.
* Internal: Automatically publish cargo-mutants to crates.io from GitHub Actions.

[25.2.1 2025-07-10](#2521-2025-07-10)
-------------------------------------

* Fixed: Updated to `syn` 2.0.104, which understands new Rust syntax including impl trait precise capturing.

[25.2.0 2025-06-30](#2520-2025-06-30)
-------------------------------------

* New: `gitignore` config key in `.cargo/mutants.toml` to control whether `.gitignore` patterns are respected when copying source trees, corresponding to `--gitignore`.
* Changed: The mutant name for mutations of `match` statements and guard expressions now includes the enclosing function name, for example `replace match guard with true in find_path_attribute`.

[25.1.0 2025-06-05](#2510-2025-06-05)
-------------------------------------

* **Changed**: The `--gitignore` option now defaults to `false`, meaning `.gitignore` patterns are no longer respected when copying source trees by default. The `/target` directory is still excluded by default through explicit filtering. To restore the previous behavior, use `--gitignore=true`.
* New: Mutate `>` to `>=` and `<` to `<=`.
* Changed: Mutate `&T` to `Box::leak(Box::new(...))`, instead of a reference to a value, so that mutants aren’t unviable due to returning references to temporary values.
* New: `--copy-target` option allows copying the `/target` directory to build directories. By default, the target directory is excluded to avoid copying large build artifacts, but `--copy-target=true` can be used if tests depend on existing build artifacts.
* New: Feature-related options can now be configured in `.cargo/mutants.toml`: `features`, `all_features`, and `no_default_features`. Command line arguments take precedence over config file settings for boolean options, while features from both sources are combined.
* New: Produce a json schema for the config file with `--emit-schema=config` to support schema-guided editing. The schema has been proposed to SchemaStore so many editors should in future support it automatically.
* New: The config file path can be specified with the `--config` option, overriding the default of `.cargo/mutants.toml`. (The pre-existing `--no-config` option turns it off.)

[25.0.1 2025-02-08](#2501-2025-02-08)
-------------------------------------

* New: Additional mutation patterns: delete `match` arms if there is a default arm, and replace `if` guards from match arms with `true` and `false`.
* Changed: Show more type parameters in mutant names, like `impl From<&str> for Foo` rather than `impl From for Foo`.
* Fixed: Support crates that use a non-default Cargo registry. Previously, `cargo metadata` failed with “registry index was not found.”
* Improved: Warn if `--jobs` is set higher than 8, which is likely to be too high.
* Improved: Don’t warn about expected/harmless exit codes from Nextest.

[25.0.1-pre3 2025-01-05](#2501-pre3-2025-01-05)
-----------------------------------------------

* Fixed: Build arm64 binaries for macOS.

[25.0.1-pre2 2025-01-05](#2501-pre2-2025-01-05)
-----------------------------------------------

* Fixed: Build binaries into releases.

[25.0.1-pre1 2025-01-05](#2501-pre1-2025-01-05)
-----------------------------------------------

* Internal: Change to `taiki-e/create-gh-release-action`

[25.0.0 2025-01-04](#2500-2025-01-04)
-------------------------------------

* Better estimation of time remaining, based on the time taken to test mutants so far, excluding the time for the baseline.
* New: `--copy-vcs` option and config option will copy `.git` and other VCS directories, to accommodate trees whose tests depend on the contents or presence of the VCS directory.
* New: Add `.jj` to the list of known VCS directories. These are excluded by default when copying the tree, but can be included using `--copy-vcs=true`.
* Fixed: `cargo --package` options now include the version number of the targeted package, like `foo@0.1.2`. This avoids cargo failing with an error that the package name is ambiguous in trees whose dependencies include multiple versions of one of the packages being tested.

[24.11.2](#24112)
-----------------

* Changed: `.gitignore` (and other git ignore files) are only consulted when copying the tree if it is contained within a directory with a `.git` directory.
* Fixed: `.gitignore` files above the git root directory are no longer read. In particular this fixes the problem where `.gitignore *` in the home directory would prevent copying any source trees.

[24.11.1](#24111)
-----------------

* Changed: The arguments of calls to functions or methods named `with_capacity` are not mutated by default. This can be turned off with `--skip-calls-defaults=false` on the command line or `skip_calls_defaults = false` in `.cargo/mutants.toml`.
* New: `--skip-calls=NAME,NAME` on the command line or `skip_calls = [NAMES..]` in `.cargo/mutants.toml` allows configuring other functions whose calls should never be mutated.
* Changed: The mutant name for trait impls now includes the path of the trait as it occurs in the source file: for example `impl fmt::Display for Foo`.

[24.11.0](#24110)
-----------------

* New: `--test-workspace` and `--test-package` arguments and config options support projects whose tests live in a different package.
* New: Mutate `proc_macro` targets and functions.
* New: Write diffs to dedicated files under `mutants.out/diff/`. The filename is included in the mutant json output.
* New: The package tarball on `crates.io` now includes all the test data, so that the tests can be run on the unpacked tarball. This may be helpful for people packaging `cargo-mutants` for distributions, and keeps an accurate record of the whole tree separate from the git history.

[24.9.0](#2490)
---------------

* Fixed: Avoid generating empty string elements in `ENCODED_RUSTFLAGS` when `--cap-lints` is set. In some situations these could cause a compiler error complaining about the empty argument.
* New: `--profile` option allows selecting a Cargo profile. In particular, it’s recommended that you can use `--profile=mutants` and configure a custom profile in your `Cargo.toml` to optimize the build for mutants, by turning off debug symbols.
* New: `--iterate` option skips mutants that were previously caught or unviable.
* New: cargo-mutants starts a GNU jobserver, shared across all children, so that running multiple `--jobs` does not spawn an excessive number of compiler processes. The jobserver is on by default and can be turned off with `--jobserver false`.
* Fixed: Don’t error on diffs containing a “Binary files differ” message.

[24.7.1](#2471)
---------------

* Changed: No build timeouts by default. Previously, cargo-mutants set a default build timeout based on the baseline build, but experience showed that this would sometimes make builds flaky, because build times can be quite variable. If mutants cause builds to hang, then you can still set a timeout using `--build-timeout` or `--build-timeout-multiplier`.
* Fixed: Don’t error if the `--in-diff` file is empty.
* Changed: cargo-mutants no longer passes `--cap-lints=allow` to rustc. This was previously done so that mutants would not unnecessarily be unviable due to triggering compiler warnings in trees configured to deny some lints, but it had the undesirable effect of disabling rustc’s detection of long running const evaluations. If your tree treats some lints as errors then the previous behavior can be restored with `--cap-lints=true` (or the equivalent config option), or you can use `cfg_attr` and a feature flag to accept those warnings when testing under cargo-mutants.

[24.7.0](#2470)
---------------

* Fixed: The auto-set timeout for building mutants is now 2 times the baseline build time times the number of jobs, with a minimum of 20 seconds. This was changed because builds of mutants contend with each other for access to CPUs and may be slower than the baseline build.

[24.5.0](#2450)
---------------

* Fixed: Follow `path` attributes on `mod` statements.
* New: `--build-timeout` and `--build-timeout-multiplier` options for setting timeouts for the `build` and `check` cargo phases.
* Changed: `--timeout-multiplier` now overrides `timeout_multiplier` from `.cargo/mutants.toml`.
* Changed: `--timeout` and `--timeout-multiplier` are now conflicting options.

[24.4.0](#2440)
---------------

* Changes: Baselines and mutants are now built with `cargo test --no-run` rather than `cargo build --tests` as previously. This avoids wasted build effort if the `dev` and `test` Cargo profiles are not the same, and may better distinguish build failures from test failures. With `--test-tool=nextest`, the corresponding `cargo nextest run --no-run` is used.
* Fixed: `.ignore` files can no longer affect source tree copying, so test files listed in a `.ignore` (e.g. `*.snap` for Insta snapshots) are now correctly copied into temporary build directories.
* Fixed: Don’t visit files marked with `#![cfg(test)]` (or other inner attributes that generally cause code to be skipped.)
* Fixed: Paths to module files nested within `mod` blocks are now correctly resolved.
* Added: Document stability policy in the manual.
* New: Generate mutations that delete the `!` and `-` unary operators.

[24.3.0](#2430)
---------------

* Fixed: `cargo install cargo-mutants` without `--locked` was failing due to breaking API changes in some unstable dependencies.
* Changed: In globs, `*` no longer matches path separators, only parts of a filename. For example, `src/*.rs` will now only match files directly in `src/`, not in subdirectories. To include subdirectories, use `**` as in `src/**/*.rs`.

  And, patterns that do not contain a path separator match directories at any level, and all files within them. For example, `-f db` will match `src/db.rs` and `src/db/mod.rs` and all files in `src/db/` or in `other/db`.

  This may break existing configurations but is considered a bug fix because it brings the behavior in line with other tools and allows more precise expressions.
* Changed: Minimum Rust version (to build cargo-mutants, not to use it) increased to 1.74.
* Changed: Removed the count of `failure` from `mutants.out/outcomes.json`: it was already the case that every outcome received some other classification, so the count was always zero.

[24.2.1](#2421)
---------------

* New: `--features`, `--no-default-features` and `--all-features` options are passed through to Cargo.
* Changed: Minimum Rust version (to build cargo-mutants, not to use it) increased to 1.73.
* New: Warn if nextest returns an exit code indicating some failure other than test failure, such as an internal error in nextest.
* New: json output includes the exit code of subprocesses, and the signal if it was killed by a signal.
* Changed: Set `INSTA_FORCE_PASS=0` (in addition to previously `INSTA_UPDATE=no`) when running tests, so that tests that use the [Insta](https://insta.rs/) library don’t write updates back into the source directory, and so don’t falsely pass.
* New: `--timeout-multiplier` option allows setting the timeout for mutants to be a multiple of the baseline timeout, rather than a fixed time.

[24.2.0](#2420)
---------------

* New: Colored output can be enabled in CI or other noninteractive situations by passing `--colors=always`, or setting `CARGO_TERM_COLOR=always`, or `CLICOLOR_FORCE=1`. Colors can similarly be forced off with `--colors=never`, `CARGO_TERM_COLOR=never`, or `NO_COLOR=1`.

[24.1.2](#2412)
---------------

* New: `--in-place` option tests mutations in the original source tree, without copying the tree. This is faster and uses less disk space, but it’s incompatible with `--jobs`, and you must be careful not to edit or commit the source tree while tests are running.

[24.1.1](#2411)
---------------

* New: Mutate `+, -, *, /, %, &, ^, |, <<, >>` binary ops, and their corresponding assignment ops like `+=`.
* New: `--baseline=skip` option to skip running tests in an unmutated tree, when they’re already been checked externally.
* Changed: Stop generating mutations of `||` and `&&` to `!=` and `||`, because it seems to raise too many low-value false positives that may be hard to test.
* Fixed: Colors in command-line help and error messages.

[24.1.0](#2410)
---------------

* New! `cargo mutants --test-tool nextest`, or `test_tool = "nextest"` in `.cargo/mutants.toml` runs tests under [Nextest](https://nexte.st/). Some trees have tests that only work under Nextest, and this allows them to be tested. In other cases Nextest may be significantly faster, because it will exit soon after the first test failure.
* Fixed: Fixed spurious “Patch input contains repeated filenames” error when `--in-diff` is given a patch that deletes multiple files.

[23.12.2](#23122)
-----------------

* New: A `--shard k/n` allows you to split the work across n independent parallel `cargo mutants` invocations running on separate machines to get a faster overall solution on large suites. You, or your CI system, are responsible for launching all the shards and checking whether any of them failed.
* Improved: Better documentation about `-j`, with stronger recommendations not to set it too high.
* New: Binary releases on GitHub through cargo-dist.

[23.12.1](#23121)
-----------------

* Improved progress bars and console output, including putting the outcome of each mutant on the left, and the overall progress bar at the bottom. Improved display of estimated remaining time, and other times.
* Fixed: Correctly traverse `mod` statements within package top source files that are not named `lib.rs` or `main.rs`, by following the `path` setting of each target within the manifest.
* Improved: Don’t generate function mutants that have the same AST as the code they’re replacing.

[23.12.0](#23120)
-----------------

An exciting step forward: cargo-mutants can now generate mutations smaller than a whole function. To start with, several binary operators are mutated.

* New: Mutate `==` to `!=` and vice versa.
* New: Mutate `&&` to `||` and vice versa, and mutate both of them to `==` and `!=`.
* New: Mutate `<`, `<=`, `>`, `>=`.
* Changed: If no mutants are generated then `cargo mutants` now exits successfully, showing a warning. (Previously it would exit with an error.) This works better with `--in-diff` in CI, where it’s normal that some changes may not have any mutants.
* Changed: Include column numbers in text listings of mutants and output to disambiguate smaller-than-function mutants, for example if there are several operators that can be changed on one line. This also applies to the names used for regex matching, so may break some regexps that match the entire line (sorry). The new option `--line-col=false` turns them both off in `--list` output.
* Changed: In the mutants.json format, replaced the `function`, `line`, and `return_type` fields with a `function` submessage (including the name and return type) and a `span` indicating the entire replaced region, to better handle smaller-than-function mutants. Also, the `function` includes the line-column span of the entire function.

[23.11.2](#23112)
-----------------

* Changed: If `--file` or `--exclude` are set on the command line, then they replace the corresponding config file options. Similarly, if `--re` is given then the `examine_re` config key is ignored, and if `--exclude-re` is given then `exclude_regex` is ignored. (Previously the values were combined.) This makes it easier to use the command line to test files or mutants that are normally not tested.
* Improved: By default, files matching gitignore patterns (including in parent directories, per-user configuration, and `info/exclude`) are excluded from copying to temporary build directories. This should improve performance in some large trees with many files that are not part of the build. This behavior can be turned off with `--gitignore=false`.
* Improved: Run `cargo metadata` with `--no-deps`, so that it doesn’t download and compute dependency information, which can save time in some situations.
* Added: Alternative aliases for command line options, so you don’t need to remember if it’s “regex” or “re”: `--regex`, `--examine-re`, `--examine-regex` (all for names to include) and `--exclude-regex`.
* Added: Accept `--manifest-path` as an alternative to `-d`, for consistency with other cargo commands.

[23.11.1](#23111)
-----------------

* New `--in-diff FILE` option tests only mutants that are in the diff from the
  given file. This is useful to avoid testing mutants from code that has not changed,
  either locally or in CI.

[23.11.0](#23110)
-----------------

* Changed: `cargo mutants` now tries to match the behavior of `cargo test` when run within a workspace. If run in a package directory, it tests only that package. If run in a workspace that is not a package (a “virtual workspace”), it tests the configured default packages, or otherwise all packages. This can all be overridden with the `--package` or `--workspace` options.
* New: generate key-value map values from types like `BTreeMap<String, Vec<u8>>`.
* Changed: Send trace messages to stderr rather stdout, in part so that it won’t pollute json output.

[23.10.0](#23100)
-----------------

* The baseline test (with no mutants) now tests only the packages in which
  mutants will be generated, subject to any file or regex filters. This
  should both make baseline tests faster, and allow testing workspaces in
  which some packages have non-hermetic tests.

[23.9.1](#2391)
---------------

* Mutate the known collection types `BinaryHeap`, `BTreeSet`, `HashSet`,
  `LinkedList`, and `VecDeque` to generate empty and one-element collections
  using `T::new()` and `T::from_iter(..)`.
* Mutate known container types like `Arc`, `Box`, `Cell`, `Mutex`, `Rc`,
  `RefCell` into `T::new(a)`.
* Mutate unknown types that look like containers or collections `T<A>` or
  `T<'a, A>'` and try to construct them from an `A` with `T::from_iter`,
  `T::new`, and `T::from`.
* Minimum Rust version updated to 1.70.
* Mutate `Cow<'_, T>` into `Owned` and `Borrowed` variants.
* Mutate functions returning `&[T]` and `&mut [T]` to return leaked vecs
  of values.
* Mutate `(A, B, C, ...)` into the product of all replacements for
  `a, b, c, ...`
* The combination of options `--list --diff --json` is now supported, and emits
  a `diff` key in the JSON.
* Mutate `-> impl Iterator<Item = A>` to produce empty and one-element iterators
  of the item type.

[23.9.0](#2390)
---------------

* Fixed a bug causing an assertion failure when cargo-mutants was run from a
  subdirectory of a workspace. Thanks to Adam Chalmers!
* Generate `HttpResponse::Ok().finish()` as a mutation of an Actix `HttpResponse`.

[23.6.0](#2360)
---------------

* Generate `Box::leak(Box::new(...))` as a mutation of functions returning
  `&mut`.
* Add a concept of mutant “genre”, which is included in the json listing of
  mutants. The only genre today is `FnValue`, in which a function body is
  replaced by a value. This will in future allow filtering by genre.
* Recurse into return types, so that for example `Result<bool>` can generate
  `Ok(true)` and `Ok(false)`, and `Some<T>` generates `None` and every generated
  value of `T`. Similarly for `Box<T>`, `Vec<T>`, `Rc<T>`, `Arc<T>`.
* Generate specific values for integers: `[0, 1]` for unsigned integers,
  `[0, 1, -1]` for signed integers; `[1]` for NonZero unsigned integers and
  `[1, -1]` for NonZero signed integers.
* Generate specific values for floats: `[0.0, 1.0, -1.0]`.
* Generate (fixed-length) array values, like `[0; 256], [1; 256]` using every
  recursively generated value for the element type.

[23.5.0](#2350)
---------------

*“Pickled crab”*

Released 2023-05-27

* `cargo mutants` can now successfully test packages that transitively depend on
  a different version of themselves, such as `itertools`. Previously,
  cargo-mutants used the cargo `--package` option, which is ambiguous in this
  case, and now it uses `--manifest-path` instead.
* Mutate functions returning `&'_ str` (whether a lifetime is named or not) to
  return `"xyzzy"` and `""`.
* Switch to CalVer numbering.

[1.2.3](#123)
-------------

Released 2023-05-05

* Mutate functions returning `String` to `String::new()` rather than `"".into()`: same
  result but a bit more idiomatic.
* New `--leak-dirs` option, for debugging cargo-mutants.
* Update to [syn 2.0](https://github.com/dtolnay/syn/releases/tag/2.0.0), adding support for new Rust syntax.
* Minimum supported Rust version increased to 1.65 due to changes in dependencies.
* New `--error` option, to cause functions returning `Result` to be mutated to return the
  specified error.
* New `--no-config` option, to disable reading `.cargo/mutants.toml`.

[1.2.2](#122)
-------------

Released 2023-04-01

* Don’t mutate `unsafe` fns.
* Don’t mutate functions that never return (i.e. `-> !`).
* Minimum supported Rust version increased to 1.64 due to changes in dependencies.
* Some command-line options can now also be configured through environment variables:
  `CARGO_MUTANTS_JOBS`, `CARGO_MUTANTS_TRACE_LEVEL`.
* New command line option `--minimum-test-timeout` and config file variable `minimum_test_timeout`
  join existing environment variable `CARGO_MUTANTS_MINIMUM_TEST_TIMEOUT`, to allow
  boosting the minimum, especially for test environments with poor or uneven throughput.
* Changed: Renamed fields in `outcomes.json` from `cargo_result` to `process_status` and from `command` to `argv`.
* Warn if no mutants were generated or if all mutants were unviable.

[1.2.1](#121)
-------------

Released 2023-01-05

* Converted most of the docs to a book available at <https://mutants.rs/>.
* Fixed: Correctly find submodules that don’t use mmod.rs`naming, e.g. when descending from`src/foo.rs`to`src/foo/bar.rs`. Also handle module names that are raw identifiers using`r#`. (Thanks to @kpreid for the report.)

[1.2.0](#120)
-------------

*Thankful mutants!*

* Fixed: Files that are excluded by filters are also excluded from `--list-files`.
* Fixed: `--exclude-re` and `--re` can match against the return type as shown in
  `--list`.
* New: A `.cargo/mutants.toml` file can be used to configure standard filters
  and cargo args for a project.

[1.1.1](#111)
-------------

Released 2022-10-31

*Spooky mutants!*

* Fixed support for the Mold linker, or for other options passed via `RUSTFLAGS` or `CARGO_ENCODED_RUSTFLAGS`. (See the instructions in README.md).
* Source trees are walked by following `mod` statements rather than globbing the directory. This is more correct if there are files that are not referenced by `mod` statements. Once attributes on modules are stable in Rust (<https://github.com/rust-lang/rust/issues/54727>) this opens a path to skip mods using attributes.

[1.1.0](#110)
-------------

Released 2022-10-30

*Fearless concurrency!*

* cargo-mutants can now run multiple cargo build and test tasks in parallel, to make better use of machine resources and find mutants faster, controlled by `--jobs`.
* The minimum Rust version to build cargo-mutants is now 1.63.0. It can still be used to test code under older toolchains.

[1.0.3](#103)
-------------

Released 2022-09-29

* cargo-mutants is now finds no uncaught mutants in itself! Various tests were added and improved, particularly around handling timeouts.
* New: `--re` and `--exclude-re` options to filter by mutant name, including the path. The regexps match against the strings printed by `--list`.

[1.0.2](#102)
-------------

Released 2022-09-24

* New: `cargo mutants --completions SHELL` to generate shell completions using `clap_complete`.
* Changed: `cargo-mutants` no longer builds in the source directory, and no longer copies the `target/` directory to the scratch directory. Since `cargo-mutants` now sets `RUSTFLAGS` to avoid false failures from warnings, it is unlikely to match the existing build products in the source directory `target/`, and in fact building there is just likely to cause rebuilds in the source. The behavior now is as if `--no-copy-target` was always passed. That option is still accepted, but it has no effect.
* Changed: `cargo-mutants` finds all possible mutations before doing the baseline test, so that you can see earlier how many there will be.
* New: Set `INSTA_UPDATE=no` so that tests that use the [Insta](https://insta.rs/) library don’t write updates back into the source directory, and so don’t falsely pass.

[1.0.1](#101)
-------------

Released 2022-09-12

* Fixed: Don’t try to mutate functions within test targets, e.g. within `tests/**/*.rs`.
* New: `missed.txt`, `caught.txt`, `timeout.txt` and `unviable.txt` files are written in to the output directory to make results easier to review later.
* New: `--output` creates the specified directory if it does not exist.
* Internal: Switched from Argh to Clap for command-line parsing. There may be some small changes in CLI behavior and help formatting.

[1.0.0](#100)
-------------

Released 2022-08-21

A 1.0 release to celebrate that with the addition of workspace handling, cargo-mutants gives useful results on many Rust projects.

* New: Supports workspaces containing multiple packages. Mutants are generated for all relevant targets in all packages, and mutants are subject to the tests of their own package. `cargo mutants --list-files --json` and `cargo mutants --list --json` now includes package names for each file or mutant.
* Improved: Generate mutations in `cdylib`, `rlib`, and ever other `*lib` target. For example, this correctly exercises Wasm projects.
* Improved: Write `mutants.out/outcomes.json` after the source-tree build and baseline tests so that it can be observed earlier on.
* Improved: `mutants.out/outcomes.json` includes the commands run.

[0.2.11](#0211)
---------------

Released 2022-08-20

* New `--exclude` command line option to exclude source files from mutants generation, matching a glob.
* New: `CARGO_MUTANTS_MINIMUM_TEST_TIMEOUT` sets a minimum timeout for cargo tests, in seconds. This can be used to allow more time on slow CI builders. If unset the default is still 20s.
* Added: A new `mutants.out/debug.log` with internal debugging information.
* Improved: The time for check, build, and test is now shown separately in progress bars and output, to give a better indication of which is taking more time in the tree under test. Also, times are show in seconds with one decimal place, and they are styled more consistently.
* Improved: More consistent use of ‘unviable’ and other terms for outcomes in the UI.

[0.2.10](#0210)
---------------

Released 2022-08-07

cargo-mutants 0.2.10 comes with improved docs, and the new `-C` option can be used to pass options like `--release` or `--all-features` to `cargo`.

* Added: `--cargo-arg` (or `-C` for short) allows passing arguments to cargo commands (check, build, and test), for example to set `--release` or `--features`.
* Improved: Works properly if run from a subdirectory of a crate, or if `-d` points to a
  subdirectory of a crate.
* Improved: Various docs.
* Improved: Relative dependencies within the source tree are left as relative paths, and will be built within the scratch directory. Relative dependencies outside the source tree are still rewritten as absolute paths.

[0.2.9](#029)
-------------

Released 2022-07-30

* Faster: `cargo mutants` no longer runs `cargo check` before building, in cases where the build products are wanted or tests will be run. This saves a significant amount of work in build phases; in some trees `cargo mutants` is now 30% faster. (In trees where most of the time is spent running tests the effect will be less.)
* Fixed: Open log files in append mode to fix messages from other processes
  occasionally being partly overwritten.
* Improved: `cargo mutants` should now give useful results in packages that use `#![deny(unused)]` or other mechanisms to reject warnings. Mutated functions often ignore some parameters, which would previously be rejected by this configuration without proving anything interesting about test coverage. Now, `--cap-lints=allow` is passed in `RUSTFLAGS` while building mutants, so that they’re not falsely rejected and the tests can be exercised.
* Improved: The build dir name includes the root package name.
* Improved: The progress bar shows more information.
* Improved: The final message shows how many mutants were tested and how long it took.

[0.2.8](#028)
-------------

Released 2022-07-18

* New: Summarize the overall number of mutants generated, caught, missed, etc, at the end.
* Fixed: Works properly with crates that have relative `path` dependencies in `Cargo.toml` or `.cargo/config.toml`, by rewriting them to absolute paths in the scratch directory.

[0.2.7](#027)
-------------

Released 2022-07-11

* New: You can skip functions by adding `#[cfg_attr(test, mutants::skip)`, in which case the `mutants` crate can be only a `dev-dependency`.
* Improved: Don’t generate pointless mutations of functions with an empty body (ignoring comments.)
* Improved: Remove extra whitespace from the display of function names and return types: the new formatting is closer to the spacing used in idiomatic Rust.
* Improved: Show the last line of compiler/test output while running builds, so that it’s more clear where time is being spent.
* Docs: Instructions on how to check for missed mutants from CI.

[0.2.6](#026)
-------------

Released 2022-04-17

* Improved: Find source files by looking at `cargo metadata` output, rather than
  assuming they’re in `src/**/*.rs`. This makes `cargo mutants` work properly
  on trees where it previously failed to find the source.
* New `--version` option.
* New: Write a `lock.json` into the `mutants.out` directory including the start
  timestamp, cargo-mutants version, hostname and username. Take a lock on this
  file while `cargo mutants` is running, so that it doesn’t crash or get
  confused if two tasks try to write to the same directory at the same time.
* New: Restored a `--list-files` option.
* Changed: Error if no mutants are generated, which probably indicates a bug
  or configuration error(?)

[0.2.5](#025)
-------------

Released 2022-04-14

* New `--file` command line option to mutate only functions in source files
  matching a glob.
* Improved: Don’t attempt to mutate functions called `new` or implementations of
  `Default`. cargo-mutants can not yet generate good mutations for these so they
  are generally false positives.
* Improved: Better display of `<impl Foo for Bar>::foo` and similar type paths.
* New: `--output` directory to write `mutants.out` somewhere other than the
  source directory.

[0.2.4](#024)
-------------

Released 2022-03-26

* Fix: Ignore errors setting file mtimes during copies, which can cause failures on
  Windows if some files are readonly.
* Fix: Log file names now include only the source file relative path, the line
  number, and a counter, so they are shorter, and shouldn’t cause problems on
  filesystems with length limits.
* Change: version-control directories like `.git` are not copied with the source
  tree: they should have no effect on the build, so copying them is just a
  waste.
* Changed/improved json logs in `mutants.out`:

  + Show durations as fractional seconds.
  + Outcomes include a “summary” field.

[0.2.3](#023)
-------------

Released 2022-03-23

* Switch from Indicatif to [Nutmeg](https://github.com/sourcefrog/nutmeg) to
  draw progress bars and output. This fixes a bug where terminal output
  line-wraps badly, and adds a projection for the total estimated time to
  completion.
* Change: Mutants are now tested in random order by default, so that repeated
  runs are more likely to surface interesting new findings early, rather
  than repeating previous results. The previous behavior of testing mutants
  in the deterministic order they’re encountered in the tree can be restored
  with `--no-shuffle`.

[0.2.2](#022)
-------------

Released 2022-02-16

* The progress bar now shows which mutant is being tested out of how many total.
* The automatic timeout is now set to the minimum of 20 seconds, or 5x the time
  of the tests in a baseline tree, to reduce the incidence of false timeouts on
  machines with variable throughput.
* Ctrl-c (or `SIGINT`) interrupts the program during copying the tree.
  Previously it was not handled until the copy was complete.
* New `--no-copy-target` option.

[0.2.1](#021)
-------------

Released 2022-02-10

* Arguments to `cargo test` can be passed on the command line after `--`. This
  allows, for example, skipping doctests or setting the number of test threads.
  <https://github.com/sourcefrog/cargo-mutants/issues/15>

[0.2.0](#020)
-------------

Released 2022-02-06

* A new `--timeout SECS` option to limit the runtime of any `cargo test`
  invocation, so that mutations that cause tests to hang don’t cause
  `cargo mutants` to hang.

  A default timeout is set based on the time to run tests in an unmutated tree.
  There is no timeout by default on the unmutated tree.

  On Unix, the `cargo` subprocesses run in a new process group. As a consequence
  ctrl-c is explicitly caught and propagated to the child processes.
* Show a progress bar while looking for mutation opportunities, and show the
  total number found.
* Show how many mutation opportunities were found, before testing begins.
* New `--shuffle` option tests mutants in random order.
* By default, the output now only lists mutants that were missed or that timed
  out. Mutants that were caught, and mutants that did not build, can be printed
  with `--caught` and `--unviable` respectively.

[0.1.0](#010)
-------------

Released 2021-11-30

* Logs and other information are written into `mutants.out` in the source
  directory, rather than `target/mutants`.
* New `--all-logs` option prints all Cargo output to stdout, which is verbose
  but useful for example in CI, by making all the output directly available in
  captured stdout.
* The output distinguishes check or build failures (probably due to an unviable
  mutant) from test failures (probably due to lacking coverage.)
* A new file `mutants.out/mutants.json` lists all the generated mutants.
* Show function return types in some places, to make it easier to understand
  whether the mutants were useful or viable.
* Run `cargo check --tests` and `cargo build --tests` in the source directory to
  freshen the build and download any dependencies, before copying it to a
  scratch directory.
* New `--check` option runs `cargo check` on generated mutants to see if they
  are viable, without actually running the tests. This is useful in tuning
  cargo-mutants to generate better mutants.
* New `--no-times` output hides times (and tree sizes) from stdout, mostly to
  make the output deterministic and easier to match in tests.
* Mutate methods too!

[0.0.4](#004)
-------------

Released 2021-11-10

* Fixed `cargo install cargo-mutants` (sometimes?) failing due to the `derive`
  feature not getting set on the `serde` dependency.
* Show progress while copying the tree.
* Respect the `$CARGO` environment variable so that the same toolchain is used
  to run tests as was used to invoke `cargo mutants`. Concretely,
  `cargo +nightly mutants` should work correctly.

[0.0.3](#003)
-------------

Released 2021-11-06

* Skip functions or modules marked `#[test]`, `#[cfg(test)]` or
  `#[mutants::skip]`.
* Early steps towards type-guided mutations:

  + Generate mutations of `true` and `false` for functions that return `bool`
  + Empty and arbitrary strings for functions returning `String`.
  + Return `Ok(Default::default())` for functions that return `Result<_, _>`.
* Rename `--list-mutants` to just `--list`.
* New `--list --json`.
* Colored output makes test names and mutations easier to read (for me at
  least.)
* Return distinct exit codes for different situations including that uncaught
  mutations were found.

[0.0.2](#002)
-------------

* Functions that should not be mutated can be marked with `#[mutants::skip]`
  from the [`mutants`](https://crates.io/crates/mutants) helper crate.

[0.0.1](#001)
-------------

First release.