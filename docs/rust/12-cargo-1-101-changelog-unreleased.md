---
title: "Cargo changelog: Cargo 1.101 (2026-12-24), unreleased section"
url: "https://doc.rust-lang.org/nightly/cargo/CHANGELOG.html#cargo-1101-2026-12-24"
publisher: "The Rust Project (Cargo team)"
date_published: "2026-11-11 (last 'docs(changelog): 1.101.0 update' commit 106402ed in rust-lang/cargo, per GitHub commit search); planned release 2026-12-24"
date_copied: "2026-11-19"
notes: "Pre-release notes for the next Cargo: fixes the cargo::unused_dependencies lint annotation (rust/08:84-97), adds CACHEDIR.TAG to a build directory created as a side effect (rust/08:115-147), fixes a false dead_code_pub_in_binary warning under cargo check --all-targets (rust/09:68), stabilizes profile.trim-paths, makes the git CLI the default fetcher, stops OUT_DIR leaking into cargo run. No Rust 1.100.x point release exists at the copy (RELEASES.md top entry 1.100.0)."
---

Excerpt: the section "Cargo 1.101 (2026-12-24)" of the Cargo changelog on the nightly documentation. Cargo 1.101 is not released on the copy date; the date in the heading is the planned release. The section can change until release.

## Cargo 1.101 (2026-12-24)

3d7cf6e9…rust-1.101.0

### Added

- 🎉 Two new configs are added: build.profile and install.profile.
These override the default profile Cargo compiles with.
docs
#17215

- 🎉 Stabilize profile.trim-paths.
This profile setting sanitizes absolute paths embedded in build outputs,
such as paths in panic messages and debuginfo,
for privacy and reproducibility.
(RFC 3127)
docs
#17488

### Changed

- ❗️ Prevent OUT_DIR env var from leaking into cargo run.
OUT_DIR is set only for build script execution and compilation of the crate,
but has been accidentally leaked since 1.77.0.
#17503

- ❗️ Cargo now fetches with the git CLI by default when git is installed,
for better compatibility, especially for SSH fetches.
When git is not found,
Cargo falls back to the built-in Git support with a warning,
as we may fully drop the support in the future.
#17329
#17568

- Warn when [lib] sets both proc-macro = true and a non-proc-macro crate-type.
This will become a hard error in the future.
#17641

- Don’t process includes for credentials.toml files.
This was unintentionally processed.
#17569

- Don’t load registry config from credentials.toml.
This was unintentionally processed.
#17599

- Moving a workspace no longer rebuilds a member package
that includes files from elsewhere in the workspace,
such as via include_str!.
Cargo now records these paths relative to the workspace root.
#17573
#17575

- Cargo now bypasses rustup proxy also when RUSTUP_TOOLCHAIN is an absolute path,
such as when invoked by rust-analyzer.
Previously this optimization didn’t apply to the absolute path case.
#17562

- Absolute paths of path dependencies no longer affect the -Cmetadata hash
when profile trim-paths is enabled.
This makes binaries more reproducible.
#17624

- On Windows, Cargo now delay-loads system DLLs that most commands don’t use,
for faster startup.
#17623

- Lint names in diagnostics are now formatted as hyperlinks to their docs.
#17538

- cargo-search: results are now formatted as hyperlinks to their crates.io pages.
#17668

### Fixed

- Build scripts are no longer rebuilt spuriously
when package files share the same modification time,
such as in Nix builds.
#17521

- Fixed profile overrides not inheriting strip from their profile.
#17678

- Fixed a regression since 1.96 that
Cargo treats HTTP 410/451 responses from sparse registries as fatal errors.
#17665

- Fixed cargo check --all-targets falsely warning about the dead_code_pub_in_binary lint
for public items in library unit tests.
#17608

- Fixed the cargo::unused_dependencies lint annotating ] instead of the dependency name
when it is written as a table.
#17625

- Fixed a build directory created as a side effect of creating something inside it
not getting a CACHEDIR.TAG for excluding from backups.
#17560

- On Windows, processes spawned by Cargo can now break away from Cargo’s job object.
#17527

- Avoid panic on malformed protocol URLs in package ID spec parsing.
#17548

- cargo-install: no longer fails to install a binary package without dependencies from a directory source.
#17552

### Nightly only

- Nightly Cargo no longer uplifts rlibs into the target directory as final artifacts.
We plan to fully stop uplifting rlibs in future stable releases,
as a step toward some more aggressive change like splitting rlib and metadata
for some disk usage and build performance optimization.
#17621

- 🔥 -Zmem-stats: New unstable flag to show peak memory usage of each unit
in the Cargo timing report.
#17531
#17631

- 🔥 -Zhint-min-opt-level: New unstable hints.min-opt-level manifest field
for a package to request a minimum optimization level.
(RFC 3924)
docs
#17368

- builtin-dependencies: Add SourceKind::Builtin
#17513

- builtin-dependencies: Support package ID specs for builtin packages,
like builtin://.#core.
#17539
#17564

- feature-metadata: mirror package features in features_v2 for cargo metadata output
#17517

- native-completions: show all the packages having the feature
#17574

- -Zbuild-std: Add build.build-std.when and build.build-std.crates config keys.
They have no effect yet.
#17602

- -Zprerelease: support [patch]
#17613

- -Zprofile-hint-mostly-unused: write docs as end-user documentation.
#17549

### Documentation

- Use latest resolver and edition in examples.
#17644

- Give an example of checking for stale lockfile in CI.
#17546

### Internal

- Pull Cargo’s config system into its own layer,
in preparation for cargo-util-config.
#17606
#17614

- Use build-rs for Cargo’s own build scripts
#17637

- Embed man pages without a tarball
#17640

- Clean the out directory of a unit before compilation
#17675

- Don’t initialize windows-specific code on all platforms
#17615

- Simplify dependency source validation
#17506

- Replace cfg(any()) with cfg(false)
#17633

- build-rs: Rename cargo_target_family to cargo_cfg_target_family.
#17636

- build-rs: cargo_cfg_target_env now returns Option.
#17632

- ci: Remove Windows rustup PATH workaround
#17667

- ci: trusted publishing for Cargo crates
#17426

- cargo-platform: Implement Serialize/Deserialize for Cfg & CfgExpr
#17598

- cargo-util-schemas: Support targets without a filesystem,
like wasm32-unknown-unknown.
#17600

- cargo-util-schemas: manifest schema fixes for opt-level and metabuild.
#17660

- cargo-test-macro: Probe stable cargo through rustup
#17666

- test: Mark requiring ssh for tests shelling out to it
#17563

- test: Improve testsuite file permissions cleanup
#17547

- Update dependencies.
#17484
#17532
#17553
#17572
#17578
#17669
#17670
