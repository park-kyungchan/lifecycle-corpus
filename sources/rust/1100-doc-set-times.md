[Skip to main content](#main-content)

[set\_times](#)
---------------

[![logo](../../static.files/rust-logo-9a9549ea.svg)](../../std/index.html)

[std](../../std/index.html)1.100.0
----------------------------------

(0ef1bc386 2026-11-09)

[set\_times](#)
---------------

### [Sections](#)

* [Platform-specific behavior](#platform-specific-behavior "Platform-specific behavior")
* [Errors](#errors "Errors")
* [Examples](#examples "Examples")

[In std::fs](index.html)
------------------------

[std](../index.html)::[fs](index.html)

Function set\_times Copy item path
==================================

1.99.0 · [Source](../../src/std/fs.rs.html#470-472)

```
pub fn set_times<P: AsRef<Path>>(path: P, times: FileTimes) -> Result<()>
```

Expand description

Changes the timestamps of the file or directory at the specified path.

This function will attempt to set the access and modification times
to the times specified. If the path refers to a symbolic link, this function
will follow the link and change the timestamps of the target file.

[§](#platform-specific-behavior)Platform-specific behavior
----------------------------------------------------------

This function currently corresponds to the `utimensat` function on Unix platforms, the
`setattrlist` function on Apple platforms, and the `SetFileTime` function on Windows.

[§](#errors)Errors
------------------

This function will return an error if the user lacks permission to change timestamps on the
target file or symlink. It may also return an error if the OS does not support it.

[§](#examples)Examples
----------------------

```
use std::fs::{self, FileTimes};
use std::time::SystemTime;

fn main() -> std::io::Result<()> {
    let now = SystemTime::now();
    let times = FileTimes::new()
        .set_accessed(now)
        .set_modified(now);
    fs::set_times("foo.txt", times)?;
    Ok(())
}
```