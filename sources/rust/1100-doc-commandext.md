[Skip to main content](#main-content)

[CommandExt](#)
---------------

[![logo](../../../../static.files/rust-logo-9a9549ea.svg)](../../../../std/index.html)

[std](../../../../std/index.html)1.100.0
----------------------------------------

(0ef1bc386 2026-11-09)

[CommandExt](#)
---------------

### [Required Methods](#required-methods)

* [async\_pipes](#tymethod.async_pipes "async_pipes")
* [creation\_flags](#tymethod.creation_flags "creation_flags")
* [desktop](#tymethod.desktop "desktop")
* [force\_quotes](#tymethod.force_quotes "force_quotes")
* [inherit\_handles](#tymethod.inherit_handles "inherit_handles")
* [raw\_arg](#tymethod.raw_arg "raw_arg")
* [show\_window](#tymethod.show_window "show_window")
* [spawn\_with\_attributes](#tymethod.spawn_with_attributes "spawn_with_attributes")
* [startupinfo\_force\_feedback](#tymethod.startupinfo_force_feedback "startupinfo_force_feedback")
* [startupinfo\_fullscreen](#tymethod.startupinfo_fullscreen "startupinfo_fullscreen")
* [startupinfo\_untrusted\_source](#tymethod.startupinfo_untrusted_source "startupinfo_untrusted_source")

### [Dyn Compatibility](#dyn-compatibility)

### [Implementors](#implementors)

[In std::os::windows::process](index.html)
------------------------------------------

[std](../../../index.html)::[os](../../index.html)::[windows](../index.html)::[process](index.html)

Trait CommandExt Copy item path
===============================

1.16.0 · [Source](../../../../src/std/os/windows/process.rs.html#168-386)

```
pub trait CommandExt {
    // Required methods
    fn creation_flags(&mut self, flags: u32) -> &mut Command;
    fn desktop<S: AsRef<OsStr>>(&mut self, desktop: S) -> &mut Command;
    fn show_window(&mut self, cmd_show: u16) -> &mut Command;
    fn force_quotes(&mut self, enabled: bool) -> &mut Command;
    fn raw_arg<S: AsRef<OsStr>>(
        &mut self,
        text_to_append_as_is: S,
    ) -> &mut Command;
    fn async_pipes(&mut self, always_async: bool) -> &mut Command;
    fn spawn_with_attributes(
        &mut self,
        attribute_list: &ProcThreadAttributeList<'_>,
    ) -> Result<Child>;
    fn startupinfo_fullscreen(&mut self, enabled: bool) -> &mut Command;
    fn startupinfo_untrusted_source(&mut self, enabled: bool) -> &mut Command;
    fn startupinfo_force_feedback(
        &mut self,
        enabled: Option<bool>,
    ) -> &mut Command;
    fn inherit_handles(&mut self, inherit_handles: bool) -> &mut Command;
}
```

ⓘ *This trait cannot be implemented outside `std`.*

Available on **Windows** only.

Expand description

Windows-specific extensions to the [`process::Command`](../../../process/struct.Command.html "struct std::process::Command") builder.

Required Methods[§](#required-methods)
--------------------------------------

1.16.0 · [Source](../../../../src/std/os/windows/process.rs.html#175)

#### fn [creation\_flags](#tymethod.creation_flags)(&mut self, flags: [u32](../../../primitive.u32.html)) -> &mut [Command](../../../process/struct.Command.html "struct std::process::Command")

Sets the [process creation flags](https://docs.microsoft.com/en-us/windows/win32/procthread/process-creation-flags) to be passed to `CreateProcess`.

These will always be ORed with `CREATE_UNICODE_ENVIRONMENT`.

[Source](../../../../src/std/os/windows/process.rs.html#184)

#### fn [desktop](#tymethod.desktop)<S: [AsRef](../../../convert/trait.AsRef.html "trait std::convert::AsRef")<[OsStr](../../../ffi/struct.OsStr.html "struct std::ffi::OsStr")>>(&mut self, desktop: S) -> &mut [Command](../../../process/struct.Command.html "struct std::process::Command")

🔬This is a nightly-only experimental API. (`windows_process_extensions_desktop` [#158852](https://github.com/rust-lang/rust/issues/158852))

Places the child process on the desktop named `desktop` by setting the
`lpDesktop` field of the [STARTUPINFO](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/ns-processthreadsapi-startupinfow) passed to `CreateProcess`.

The name may be a desktop or a `window-station\desktop` path.

1.100.0 · [Source](../../../../src/std/os/windows/process.rs.html#192)

#### fn [show\_window](#tymethod.show_window)(&mut self, cmd\_show: [u16](../../../primitive.u16.html)) -> &mut [Command](../../../process/struct.Command.html "struct std::process::Command")

Sets the field `wShowWindow` of [STARTUPINFO](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/ns-processthreadsapi-startupinfow) that is passed to `CreateProcess`.
Allowed values are the ones listed in
<https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-showwindow>

[Source](../../../../src/std/os/windows/process.rs.html#208)

#### fn [force\_quotes](#tymethod.force_quotes)(&mut self, enabled: [bool](../../../primitive.bool.html)) -> &mut [Command](../../../process/struct.Command.html "struct std::process::Command")

🔬This is a nightly-only experimental API. (`windows_process_extensions_force_quotes` [#82227](https://github.com/rust-lang/rust/issues/82227))

Forces all arguments to be wrapped in quote (`"`) characters.

This is useful for passing arguments to [MSYS2/Cygwin](https://github.com/msys2/MSYS2-packages/issues/2176) based
executables: these programs will expand unquoted arguments containing
wildcard characters (`?` and `*`) by searching for any file paths
matching the wildcard pattern.

Adding quotes has no effect when passing arguments to programs
that use [msvcrt](https://msdn.microsoft.com/en-us/library/17w5ykft.aspx). This includes programs built with both
MinGW and MSVC.

1.62.0 · [Source](../../../../src/std/os/windows/process.rs.html#268)

#### fn [raw\_arg](#tymethod.raw_arg)<S: [AsRef](../../../convert/trait.AsRef.html "trait std::convert::AsRef")<[OsStr](../../../ffi/struct.OsStr.html "struct std::ffi::OsStr")>>(&mut self, text\_to\_append\_as\_is: S) -> &mut [Command](../../../process/struct.Command.html "struct std::process::Command")

Append literal text to the command line without any quoting or escaping.

This is useful for passing arguments to applications that don’t follow
the standard C run-time escaping rules, such as `cmd.exe /c`.

##### [§](#batch-files)Batch files

Note the `cmd /c` command line has slightly different escaping rules than batch files
themselves. If possible, it may be better to write complex arguments to a temporary
`.bat` file, with appropriate escaping, and simply run that using:

```
let output = Command::new("cmd").args(["/c", &format!("\"{temp_bat_file}\"")]).output();
```

##### [§](#example)Example

Run a batch script using both trusted and untrusted arguments.

```
#[cfg(windows)]
// `my_script_path` is a path to known bat file.
// `user_name` is an untrusted name given by the user.
fn run_script(
    my_script_path: &str,
    user_name: &str,
) -> Result<std::process::Output, std::io::Error> {
    use std::io::{Error, ErrorKind};
    use std::os::windows::process::CommandExt;
    use std::process::Command;

    // Create the command line, making sure to quote the script path.
    // This assumes the fixed arguments have been tested to work with the script we're using.
    let mut cmd_args = format!(r#""{my_script_path}" "--features=[a,b,c]""#);

    // Make sure the user name is safe. In particular we need to be
    // cautious of ascii symbols that cmd may interpret specially.
    // Here we only allow alphanumeric characters.
    if !user_name.chars().all(|c| c.is_alphanumeric()) {
        return Err(Error::new(ErrorKind::InvalidInput, "invalid user name"));
    }

    // now we have validated the user name, let's add that too.
    cmd_args.push_str(" --user ");
    cmd_args.push_str(user_name);

    // call cmd.exe and return the output
    Command::new("cmd.exe")
        .arg("/c")
        // surround the entire command in an extra pair of quotes, as required by cmd.exe.
        .raw_arg(&format!("\"{cmd_args}\""))
        .output()
}
```

[Source](../../../../src/std/os/windows/process.rs.html#300)

#### fn [async\_pipes](#tymethod.async_pipes)(&mut self, always\_async: [bool](../../../primitive.bool.html)) -> &mut [Command](../../../process/struct.Command.html "struct std::process::Command")

🔬This is a nightly-only experimental API. (`windows_process_extensions_async_pipes` [#98289](https://github.com/rust-lang/rust/issues/98289))

When [`process::Command`](../../../process/struct.Command.html "struct std::process::Command") creates pipes, request that our side is always async.

By default [`process::Command`](../../../process/struct.Command.html "struct std::process::Command") may choose to use pipes where both ends
are opened for synchronous read or write operations. By using
`async_pipes(true)`, this behavior is overridden so that our side is
always async.

This is important because if doing async I/O a pipe or a file has to be
opened for async access.

The end of the pipe sent to the child process will always be synchronous
regardless of this option.

##### [§](#example-1)Example

[ⓘ](# "This example is not tested")

```
#![feature(windows_process_extensions_async_pipes)]
use std::os::windows::process::CommandExt;
use std::process::{Command, Stdio};


Command::new(program)
    .async_pipes(true)
    .stdin(Stdio::piped())
    .stdout(Stdio::piped())
    .stderr(Stdio::piped());
```

[Source](../../../../src/std/os/windows/process.rs.html#347-350)

#### fn [spawn\_with\_attributes](#tymethod.spawn_with_attributes)( &mut self, attribute\_list: &[ProcThreadAttributeList](struct.ProcThreadAttributeList.html "struct std::os::windows::process::ProcThreadAttributeList")<'\_>, ) -> [Result](../../../io/type.Result.html "type std::io::Result")<[Child](../../../process/struct.Child.html "struct std::process::Child")>

🔬This is a nightly-only experimental API. (`windows_process_extensions_raw_attribute` [#114854](https://github.com/rust-lang/rust/issues/114854))

Executes the command as a child process with the given
[`ProcThreadAttributeList`](struct.ProcThreadAttributeList.html "struct std::os::windows::process::ProcThreadAttributeList"), returning a handle to it.

This method enables the customization of attributes for the spawned
child process on Windows systems.
Attributes offer extended configurability for process creation,
but their usage can be intricate and potentially unsafe.

##### [§](#note)Note

By default, stdin, stdout, and stderr are inherited from the parent
process.

##### [§](#example-2)Example

[ⓘ](# "This example is not tested")

```
#![feature(windows_process_extensions_raw_attribute)]
use std::os::windows::io::AsRawHandle;
use std::os::windows::process::{CommandExt, ProcThreadAttributeList};
use std::process::Command;

let parent = Command::new("cmd").spawn()?;
let parent_process_handle = parent.as_raw_handle();

const PROC_THREAD_ATTRIBUTE_PARENT_PROCESS: usize = 0x00020000;
let mut attribute_list = ProcThreadAttributeList::build()
    .attribute(PROC_THREAD_ATTRIBUTE_PARENT_PROCESS, &parent_process_handle)
    .finish()
    .unwrap();

let mut child = Command::new("cmd").spawn_with_attributes(&attribute_list)?;
```

[Source](../../../../src/std/os/windows/process.rs.html#356)

#### fn [startupinfo\_fullscreen](#tymethod.startupinfo_fullscreen)(&mut self, enabled: [bool](../../../primitive.bool.html)) -> &mut [Command](../../../process/struct.Command.html "struct std::process::Command")

🔬This is a nightly-only experimental API. (`windows_process_extensions_startupinfo` [#141010](https://github.com/rust-lang/rust/issues/141010))

When true, sets the `STARTF_RUNFULLSCREEN` flag on the [STARTUPINFO](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/ns-processthreadsapi-startupinfoa) struct before passing it to `CreateProcess`.

[Source](../../../../src/std/os/windows/process.rs.html#362)

#### fn [startupinfo\_untrusted\_source](#tymethod.startupinfo_untrusted_source)(&mut self, enabled: [bool](../../../primitive.bool.html)) -> &mut [Command](../../../process/struct.Command.html "struct std::process::Command")

🔬This is a nightly-only experimental API. (`windows_process_extensions_startupinfo` [#141010](https://github.com/rust-lang/rust/issues/141010))

When true, sets the `STARTF_UNTRUSTEDSOURCE` flag on the [STARTUPINFO](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/ns-processthreadsapi-startupinfoa) struct before passing it to `CreateProcess`.

[Source](../../../../src/std/os/windows/process.rs.html#371)

#### fn [startupinfo\_force\_feedback](#tymethod.startupinfo_force_feedback)(&mut self, enabled: [Option](../../../option/enum.Option.html "enum std::option::Option")<[bool](../../../primitive.bool.html)>) -> &mut [Command](../../../process/struct.Command.html "struct std::process::Command")

🔬This is a nightly-only experimental API. (`windows_process_extensions_startupinfo` [#141010](https://github.com/rust-lang/rust/issues/141010))

When specified, sets the following flags on the [STARTUPINFO](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/ns-processthreadsapi-startupinfoa) struct before passing it to `CreateProcess`:

* If `Some(true)`, sets `STARTF_FORCEONFEEDBACK`
* If `Some(false)`, sets `STARTF_FORCEOFFFEEDBACK`
* If `None`, does not set any flags

[Source](../../../../src/std/os/windows/process.rs.html#385)

#### fn [inherit\_handles](#tymethod.inherit_handles)(&mut self, inherit\_handles: [bool](../../../primitive.bool.html)) -> &mut [Command](../../../process/struct.Command.html "struct std::process::Command")

🔬This is a nightly-only experimental API. (`windows_process_extensions_inherit_handles` [#146407](https://github.com/rust-lang/rust/issues/146407))

If this flag is set to `true`, each inheritable handle in the calling
process is inherited by the new process. If the flag is `false`, the
handles are not inherited.

The default value for this flag is `true`.

**Note** that inherited handles have the same value and access rights
as the original handles. For additional discussion of inheritable handles,
see the [Remarks](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-createprocessw#remarks) section of the `CreateProcessW` documentation.

Dyn Compatibility[§](#dyn-compatibility)
----------------------------------------

This trait is **not** [dyn compatible](https://doc.rust-lang.org/1.100.0/reference/items/traits.html#dyn-compatibility).

*In older versions of Rust, dyn compatibility was called "object safety".*

Implementors[§](#implementors)
------------------------------

1.16.0 · [Source](../../../../src/std/os/windows/process.rs.html#389-452)[§](#impl-CommandExt-for-Command)

### impl [CommandExt](trait.CommandExt.html "trait std::os::windows::process::CommandExt") for [Command](../../../process/struct.Command.html "struct std::process::Command")