---
title: "Cargo 1.100.0 Lints, Configuration, Build Cache Layout v2 & Dependency Cooldowns"
description: "Official Cargo Book reference for [lints.cargo] (unused_dependencies, unused_workspace_dependencies, missing_lints_inheritance), build-dir layout v2, [registry] global-min-publish-age, and [build] warnings / CARGO_BUILD_WARNINGS."
date: "2026-11-18"
source_urls:
  - "https://doc.rust-lang.org/cargo/reference/lints.html"
  - "https://doc.rust-lang.org/cargo/reference/manifest.html"
  - "https://doc.rust-lang.org/cargo/reference/workspaces.html"
  - "https://doc.rust-lang.org/cargo/reference/config.html"
  - "https://doc.rust-lang.org/cargo/reference/build-cache.html"
  - "https://blog.rust-lang.org/2026/03/13/call-for-testing-build-dir-layout-v2/"
  - "https://doc.rust-lang.org/cargo/reference/external-tools.html"
  - "https://doc.rust-lang.org/cargo/reference/resolver.html"
  - "https://doc.rust-lang.org/cargo/reference/environment-variables.html"
  - "https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/"
raw_sources:
  - "sources/rust/1100-cargo-lints.md"
  - "sources/rust/1100-cargo-manifest.md"
  - "sources/rust/1100-cargo-workspaces.md"
  - "sources/rust/1100-cargo-config.md"
  - "sources/rust/1100-cargo-build-cache.md"
  - "sources/rust/1100-blog-build-dir-v2.md"
  - "sources/rust/1100-cargo-external-tools.md"
  - "sources/rust/1100-cargo-resolver.md"
  - "sources/rust/1100-cargo-env.md"
  - "sources/rust/1100-blog-1.100.0.md"
category: "Primary Source — Official Cargo 1.100.0 Reference"
summary: "Exact Cargo Book documentation for the Cargo lint system ([lints.cargo]), build directory layout v2 ([build] build-dir), dependency publish-age cooldowns ([registry] global-min-publish-age), and Cargo warning level control ([build] warnings)."
---

# Cargo 1.100.0 Lints, Configuration & Build Cache

> [!NOTE]
> **Provenance**: Compiled strictly from the official Cargo Book chapters (`lints.html`, `manifest.html`, `workspaces.html`, `config.html`, `build-cache.html`, `external-tools.html`, `resolver.html`, `environment-variables.html`) and Rust blog announcements (`Rust-1.100.0`, `call-for-testing-build-dir-layout-v2`) captured in `sources/rust/1100-*`.

---

## 1. Cargo Lint System (`[lints.cargo]` / `[workspace.lints.cargo]`)

Stabilized in Rust/Cargo `1.100.0` (`cargo#17298`).

### 1.1 Manifest Configuration & Workspace Inheritance
- Configure Cargo lints under `[lints.cargo]` in a package's `Cargo.toml` or under `[workspace.lints.cargo]` in the workspace root `Cargo.toml`.
- Keys **omit the `cargo::` prefix** (e.g., `unused_dependencies = "deny"`). Always use underscores (`snake_case`); hyphenated lint names were deprecated with a warning in Cargo `1.99`.
- Shorthand `unused_dependencies = "deny"` expands to `{ level = "deny", priority = 0 }`. Assign `priority = -1` to group entries so individual lints (`priority = 0`) override groups cleanly.
- **Explicit workspace inheritance required**: Workspace members must opt in via:
  ```toml
  [lints]
  workspace = true
  ```
  If `[workspace.lints]` is defined and a member omits `[lints]`, Cargo's warn-by-default `missing_lints_inheritance` lint fires. To opt out intentionally, add an empty `[lints]` table.

### 1.2 Cargo Lint Groups (`cargo/reference/lints.html`)

| Group | Description | Default Level |
| --- | --- | --- |
| `cargo::default` | All lints on by default (`correctness`, `suspicious`, `style`, `complexity`, `perf`) | `warn`/`deny` |
| `cargo::correctness` | Code that is outright wrong or useless | `deny` |
| `cargo::style` | Code that should be written in a more idiomatic way | `warn` |
| `cargo::suspicious` | Code that is most likely wrong or useless | `warn` |
| `cargo::pedantic` | Strict lints or lints with occasional false positives | `allow` |
| `cargo::restriction` | Lints preventing the use of specific Cargo features | `allow` |

### 1.3 Built-In Cargo Lints (All 15 Lints)

| Lint | Group | Default Level | Min `package.rust-version` | What It Checks |
| --- | --- | --- | --- | --- |
| `text_direction_codepoint_in_comment` | `correctness` | `deny` | `1.79.0` | Unicode bidirectional codepoints in manifest comments (CVE-2021-42574) |
| `text_direction_codepoint_in_literal` | `correctness` | `deny` | `1.79.0` | Unicode bidirectional codepoints in manifest literals (CVE-2021-42574) |
| `blanket_hint_mostly_unused` | `suspicious` | `warn` | `1.79.0` | `[profile.*.package."*"] hint-mostly-unused = true` applied globally |
| `missing_lints_inheritance` | `suspicious` | `warn` | `1.79.0` | Workspace member lacks `[lints]` table while `[workspace.lints]` exists |
| `redundant_homepage` | `style` | `warn` | `1.79.0` | `package.homepage` duplicates another field (e.g., `repository`) |
| `unknown_lints` | `suspicious` | `warn` | `1.79.0` | Unknown lint names in `[lints.cargo]` |
| `unused_dependencies` | `style` | `warn` | `1.79.0` | Dependencies not used by any Cargo target |
| `unused_workspace_dependencies` | `suspicious` | `warn` | `1.79.0` | Entries in `[workspace.dependencies]` never inherited by any member |
| `unused_workspace_package_fields` | `suspicious` | `warn` | `1.79.0` | Fields in `[workspace.package]` never inherited by any member |
| `manual_readme` | `pedantic` | `allow` | `1.79.0` | `package.readme = "README.md"` that Cargo infers automatically |
| `non_kebab_case_bins` | `pedantic` | `allow` | `1.79.0` | Binary target names that are not kebab-case |
| `non_kebab_case_features` | `restriction` | `allow` | — | Feature names that are not kebab-case |
| `non_kebab_case_packages` | `restriction` | `allow` | — | Package names that are not kebab-case |
| `non_snake_case_features` | `restriction` | `allow` | — | Feature names that are not snake-case |
| `non_snake_case_packages` | `restriction` | `allow` | — | Package names that are not snake-case |

### 1.4 `unused_dependencies`: Target-Selection Rules, `[dev-dependencies]`, & `cfg(false)`
Because Cargo declares dependencies at the package level across multiple build targets (`[lib]`, `[[bin]]`, build scripts), Cargo checks a dependency table **only when every target that may use that table is selected and built in the invocation** (and only for selected packages, not unselected `path` dependencies):

- `cargo check` -> lints `[build-dependencies]` and `[dependencies]`.
- `cargo check --all-targets` -> lints `[build-dependencies]` and `[dependencies]`, **not** `[dev-dependencies]`.
- `cargo check --bin foo` -> lints `[build-dependencies]` only, **not** `[dependencies]` (even if `foo` is the sole binary target).
- `cargo check -p foo` -> does **not** lint any dependency tables of a `path` dependency `bar` (even if `bar` only has `[lib]`).
- **`[dev-dependencies]` are never checked** because Cargo has no mechanism to guarantee every development target (`tests`, `benches`, `examples`, doctests, `#[cfg(test)]`) is built.
- **Known false positives & workaround**:
  1. Depending on a transitive crate solely to activate a Cargo feature.
  2. Pinning the version of a transitive dependency in `Cargo.toml`. **Official workaround** (`lints.html#unused_dependencies`): move the version-pinned dependency into `[target."cfg(false)".dependencies]`.

---

## 2. Build Directory Layout v2 (`[build] build-dir` & `CARGO_BUILD_BUILD_DIR`)

Stabilized in Cargo `1.100.0` (`cargo#17354`, tracking `#15010`).

### 2.1 Target-Dir vs. Build-Dir Split & Configuration
Cargo separates output into two directories (both defaulting to `target/` at the workspace root):

| Concept | Purpose | `.cargo/config.toml` | Environment Variables | CLI Flag |
| --- | --- | --- | --- | --- |
| **target-dir** | Final build artifacts (`bin` executables, libs, `examples/`, `doc/`, `package/`, `--timings`) | `[build] target-dir` | `CARGO_BUILD_TARGET_DIR` or `CARGO_TARGET_DIR` | `--target-dir` |
| **build-dir** | Intermediate build artifacts internal to Cargo and `rustc` | `[build] build-dir` (defaults to `build.target-dir`) | `CARGO_BUILD_BUILD_DIR` | — |

`build.build-dir` supports path templating (`config.html#buildbuild-dir`):
- `{workspace-root}` — root of the current workspace
- `{cargo-cache-home}` — `CARGO_HOME`
- `{workspace-path-hash}` — hash of the manifest path

### 2.2 Old Layout vs. Cargo `1.100.0` Layout v2
- **Pre-1.100.0 layout**: Organized `<build-dir>/<profile>/` by file/content type (`.fingerprint/<pkg>-<HASH>/`, `build/<pkg>-<HASH>/`, `deps/<pkg>-<HASH>*`, `examples/`) with the hash embedded in filenames. Because the hash was not applied uniformly across all files, differing `--features` or shared `build-dir`s across Git worktrees suffered collisions, extra rebuilds, or missed rebuilds.
- **Cargo `1.100.0` layout v2**: Organizes `<build-dir>/<profile>/` (or `<build-dir>/<target-tuple>/<profile>/` when `--target` is passed) around **package name and build unit**, moving the build-configuration hash into the parent directory:

```text
build-dir/
├── CACHEDIR.TAG
└── debug/                          # profile dir (or <tuple>/debug/ with --target)
    ├── .cargo-lock                 # coarse file lock protecting this location
    ├── build/
    │   └── <pkg>/                  # package name
    │       ├── [BUILD_SCRIPT_BIN_HASH]/
    │       │   ├── fingerprint/*   # build cache tracking
    │       │   └── out/*           # build script executable
    │       ├── [BUILD_SCRIPT_RUN_HASH]/
    │       │   ├── fingerprint/*   # build cache tracking
    │       │   ├── out/*           # build script OUT_DIR
    │       │   └── run/*           # build script run cache
    │       └── [HASH]/
    │           ├── fingerprint/*   # build cache tracking
    │           └── out/*           # compiled library/binary and debuginfo
    └── incremental/...             # managed by rustc
```
- **Unchanged**: Final artifact locations inside `target-dir` (`target/debug/`, `target/release/`, `target/<tuple>/<profile>/`, `target/debug/examples/`, `target/doc/`, `target/package/`).
- **Locking note**: `.cargo-lock` remains a per-profile coarse lock in `1.100.0`; layout v2 unblocks future granular locking (`cargo#4282`), stale unit GC (`cargo#5026`), and cross-workspace caching (`cargo#5931`).

### 2.3 Breakage Modes & Supported Alternatives
The `build-dir` layout is internal and unstable. Scripts or tests assuming the old layout break in three known ways (`call-for-testing-build-dir-layout-v2`, `CHANGELOG.html`):
1. **Inferring a `[[bin]]` path from a `[[test]]` binary path in `deps/`**: Breaks because `deps/` no longer exists. **Fix**: use `std::env::var_os("CARGO_BIN_EXE_<name>")` (Cargo 1.94+) or compile-time `env!("CARGO_BIN_EXE_<name>")`.
2. **Build scripts walking up from `OUT_DIR` or `current_exe()` to find `target-dir`** (`cargo#13663`): Breaks because `OUT_DIR` moved from `build/<pkg>-<RUN_HASH>/out` to `build/<pkg>/<RUN_HASH>/out`, and `build-dir` may differ from `target-dir`.
3. **External tools scanning `deps/`, `.fingerprint/`, or intermediate `rustc` outputs** (`cargo#13672`): **Fix**: invoke `cargo build --message-format=json` and read `"reason": "compiler-artifact"` messages (`external-tools.html#json-messages`).

---

## 3. Dependency Cooldowns (`[registry] global-min-publish-age` & `CARGO_RESOLVER_INCOMPATIBLE_PUBLISH_AGE`)

Stabilized in Cargo `1.100.0` (RFC 3923, `cargo#17335`).

### 3.1 Configuration Keys & Environment Variables
```toml
# .cargo/config.toml
[registry]
# Default: "0"
# Allowed: integer + "seconds" | "minutes" | "hours" | "days" | "weeks" | "months", or "0"
global-min-publish-age = "3 days"

# Optional per-registry override (defaults to registry.global-min-publish-age):
# [registries.<name>]
# min-publish-age = "7 days"

[resolver]
# Allowed: "deny" (default) | "allow"
incompatible-publish-age = "deny"
```
Environment overrides (`config.html`, `environment-variables.html`):
- `CARGO_REGISTRY_GLOBAL_MIN_PUBLISH_AGE`
- `CARGO_REGISTRIES_<name>_MIN_PUBLISH_AGE`
- `CARGO_RESOLVER_INCOMPATIBLE_PUBLISH_AGE`

*(Note: Unstable nightly `registry.min-publish-age` was removed before stabilization in `cargo#17353`; use `registry.global-min-publish-age` or `registries.<name>.min-publish-age`.)*

### 3.2 Resolver Semantics & Urgent Override
- With `incompatible-publish-age = "deny"` (default), the resolver ignores registry versions whose `pubtime` is newer than the configured minimum publish age **unless they already exist in `Cargo.lock`** (preserving `--locked` reproducibility).
- Versions without a `pubtime` field in the registry index are never held back.
- **`cargo install` ignores minimum publish age** for both the installed crate and its dependencies (pin explicitly with `cargo install foo@1.2.3`; as of Cargo `1.100.0` `#17388`, `cargo install` also uses the `.crate` tarball's `Cargo.lock` by default).
- **Exact `cargo update` output** (`blog-1.100.0.md`):
  ```text
  $ cargo update
      Updating crates.io index
       Locking 2 packages to highest compatible version as of min-publish-age
        Adding cc v1.11.0 (available: v1.18.0, published 3 hours ago)
        Adding clap 4.6.7 (available: 4.6.9, published 2 days ago)
  ```
- **Single-update override** (`resolver.html#publish-age`): Setting `CARGO_RESOLVER_INCOMPATIBLE_PUBLISH_AGE=allow` with `cargo update <pkg> --precise <version>` pulls in that version and its transitive dependencies bypassing the age check and records them in `Cargo.lock`:
  ```text
  $ CARGO_RESOLVER_INCOMPATIBLE_PUBLISH_AGE=allow cargo update clap --precise 4.6.9
      Updating crates.io index
      Updating clap 4.6.7 -> clap 4.6.9 (published 2 days ago, minimum age 3 days)
  ```

---

## 4. `[build] warnings` & `CARGO_BUILD_WARNINGS`

Stabilized in Cargo `1.97.0` (`cargo#16796`, `config.html#buildwarnings`).

```toml
# .cargo/config.toml
[build]
warnings = "warn"   # "warn" (default) | "allow" | "deny"
```
- **Environment variable**: `CARGO_BUILD_WARNINGS` (`"warn"`, `"allow"`, `"deny"`).
- **Behavior**:
  - `"warn"` (default): emits local package lint warnings without failing the build.
  - `"allow"`: suppresses adjustable lint warnings (useful temporarily during refactoring: `CARGO_BUILD_WARNINGS=allow cargo check`).
  - `"deny"`: fails the build when a local crate emits lint warnings (combine with `--keep-going` to collect diagnostics across all workspace crates).
- **Why prefer `CARGO_BUILD_WARNINGS=deny` over `RUSTFLAGS=-Dwarnings`**: Changing Cargo's `build.warnings` config does **not** invalidate the underlying build cache (`Rust-1.97.0`).
- **Scope limit**: Only affects adjustable lint warnings in local packages; non-lint warnings and dependency warnings (visible with `-vv`) are unaffected.
