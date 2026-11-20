---
title: "Polars README: an analytical query engine written in Rust"
source_url: "https://github.com/pola-rs/polars"
publisher: "Polars (pola-rs/polars)"
date_published: "not shown in the file"
date_copied: "2026-11-20"
note: "Repository README as published; nothing rewritten. Fetched with Scrapling extract get --ai-targeted from the raw file. The README states design and features; it publishes no comparative benchmark numbers."
---

[Polars logo](https://pola.rs)
==============================

[![crates.io Latest Release](https://img.shields.io/crates/v/polars.svg)](https://crates.io/crates/polars)
[![PyPi Latest Release](https://img.shields.io/pypi/v/polars.svg)](https://pypi.org/project/polars/)
[![NPM Latest Release](https://img.shields.io/npm/v/nodejs-polars.svg)](https://www.npmjs.com/package/nodejs-polars)
[![R-multiverse Latest Release](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fcommunity.r-multiverse.org%2Fapi%2Fpackages%2Fpolars&query=%24.Version&label=r-multiverse)](https://community.r-multiverse.org/polars)
[![DOI Latest Release](https://zenodo.org/badge/DOI/10.5281/zenodo.7697217.svg)](https://doi.org/10.5281/zenodo.7697217)

**Documentation**:
[Python](https://docs.pola.rs/api/python/stable/reference/index.html)
-
[Rust](https://docs.rs/polars/latest/polars/)
-
[Node.js](https://pola-rs.github.io/nodejs-polars/index.html)
-
[R](https://pola-rs.github.io/r-polars/index.html)
-
[SQL](https://docs.pola.rs/api/python/stable/reference/sql/index.html)
|
**Agents**:
[Skill](https://github.com/polars-inc/skills/tree/main/polars)
-
[MCP](https://docs.pola.rs/user-guide/misc/polars_llms/)
|
[User guide](https://docs.pola.rs/)
|
[Discord](https://discord.gg/4UfP5cfBE7)

## Polars: Extremely fast Query Engine for DataFrames and SQL
Polars is an analytical query engine written in Rust. Write your queries with the DataFrame API, in
SQL, or mix both: they run through the same optimizer and the same engine. It is designed to be
fast, easy to use and expressive. Key features are:
- \*\*Fast\*\*: written from the ground up in Rust with multi-threaded, vectorized (SIMD) execution
- \*\*Spill to disk\*\*: Operations that exceed available RAM can spill to disk
- \*\*Expressive API\*\*: compose complex queries with powerful expressions
- \*\*Extensible\*\*: extend Polars natively with custom code through
[I/O and Expression plugins](https://docs.pola.rs/user-guide/plugins/)
- \*\*GPU support\*\*: optionally accelerate queries on NVIDIA GPUs
- \*\*Interoperable\*\*: uses the
[Apache Arrow Columnar Format](https://arrow.apache.org/docs/format/Columnar.html) for zero-copy
data sharing
To learn more, read the [user guide](https://docs.pola.rs/).
## Polars in action
### DataFrame API
Queries are composed from expressions or SQL. This lazy query gets optimized out of the box and runs
in parallel across all available cores:
```python
import polars as pl
df = (
pl.scan\_parquet("orders.parquet")
.filter(pl.col("status") == "shipped")
.group\_by("customer\_id")
.agg(
pl.col("amount").sum().alias("total"),
pl.len().alias("n\_orders"),
)
.sort("total", descending=True)
.collect()
)
```
### SQL
```python
import polars as pl
df = pl.sql("""
WITH totals AS (
SELECT customer\_id, SUM(amount) AS total, COUNT(\*) AS n\_orders
FROM read\_parquet('orders.parquet')
WHERE status = 'shipped'
GROUP BY customer\_id
)
SELECT c.name, t.total, t.n\_orders, RANK() OVER (ORDER BY t.total DESC) AS rank
FROM totals t
JOIN read\_parquet('customers.parquet') c USING (customer\_id)
ORDER BY t.total DESC
""").collect()
```
### Mix both
DataFrames and LazyFrames in scope can be queried by name, and the result of a SQL query is a
regular `LazyFrame`, so you can switch between SQL and expressions freely:
```python
orders = pl.scan\_parquet("orders.parquet")
df = (
pl.sql("SELECT customer\_id, SUM(amount) AS total FROM orders GROUP BY customer\_id")
.filter(pl.col("total") > 1\_000)
.collect()
)
```
Read more in the [SQL user guide](https://docs.pola.rs/user-guide/sql/intro/).
## Performance
Polars is very fast. In fact, it is one of the best performing query engines available, for both
DataFrame and SQL workloads. See the [PDS-H benchmarks](https://www.pola.rs/benchmarks.html)
results.
## Installation
### Python
Install the latest Polars version with:
```sh
pip install polars
```
See the [User Guide](https://docs.pola.rs/user-guide/installation/#feature-flags) for more details
on optional dependencies
**Compile Polars from source**
If you want a bleeding edge release you should compile Polars from source. Advanced users can also
compile for maximum performance for their architecture.
This can be done by going through the following steps in sequence:
1. Install the latest [Rust compiler](https://www.rust-lang.org/tools/install)
2. Install [maturin](https://maturin.rs/): `pip install maturin`
3. `cd py-polars` and choose one of the following:
- `make build`, slow binary with debug assertions and limited symbols, fast compile times
- `make build-debug`, same as `make build`, but with all symbols, produces large binaries
- `make build-release`, fast binary without debug assertions, minimal debug symbols, long compile
times
- `make build-nodebug-release`, same as build-release but without any debug symbols, slightly
faster to compile
- `make build-debug-release`, same as build-release but with full debug symbols, slightly slower
to compile
- `make build-dist-release`, fastest binary, extreme compile times
By default the binary is compiled with optimizations turned on for a modern CPU. Specify `LTS\_CPU=1`
with the command if your CPU is older and does not support e.g. AVX2.
Note that the Rust crate implementing the Python bindings is called `py-polars` to distinguish from
the wrapped Rust crate `polars` itself. However, both the Python package and the Python module are
named `polars`, so you can `pip install polars` and `import polars`.
Check the [Installation guide](https://docs.pola.rs/user-guide/installation/) for more advanced
installations. For example when you expect more than 2^32 (~4.2 billion) rows, run on an old CPU
(e.g. dating from before 2011), or on an `x86-64` build of Python on Apple Silicon under Rosetta.
## Contributing
Want to contribute? Read our [contributing guide](https://docs.pola.rs/development/contributing/)
and check the issue tracker for accepted issues.
Contributors new to the codebase can look for the `good first issue` label to get familiar with the
project.
You can [join the Polars Discord server](https://discord.gg/4UfP5cfBE7) for any help along the way.
## Distributed Polars
Running into hardware limitations executing your queries? Read how you can
[horizontally scale your Polars query on a cluster](https://docs.nanook.pola.rs/).
## License
Polars is licensed under the [MIT License](LICENSE) (SPDX: `MIT`).
