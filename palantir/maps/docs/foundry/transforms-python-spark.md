Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/transforms-python-spark

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/transforms-python-spark/incremental-examples.md · Documentation | Incremental transforms > Examples · copied 2026-12-05 · 454 lines
  - 91 › Append · 153 › Merge and append · 175 › Merge and replace · 207 › Merge and append with varying schemas · 289 › Leverage incremental transforms to join large datasets · 352 › Handle schema or logic changes · 362 › Develop incremental code on a branch · 366 › Summary of examples · 382 Incremental Python errors · 386 › Catalog transaction errors
- palantir/docs/foundry/transforms-python-spark/incremental-media-sets.md · Documentation | Incremental transforms > Incremental media sets · copied 2026-12-05 · 183 lines
  - 44 Requirements for incremental computation · 61 Incremental read modes · 96 Incremental write modes · 129 Incremental transforms and branches · 133 Incremental transforms and transactionless media sets · 137 Abort incremental transforms · 145 Limit batch size of incremental inputs
- palantir/docs/foundry/transforms-python-spark/incremental-transaction-limits.md · Documentation | Incremental transforms > Limit batch size of incremental inputs · copied 2026-12-05 · 217 lines
  - 79 Create a build schedule to keep outputs up to date · 105 View job transaction ranges · 129 Understand read ranges for inputs with transaction limits · 199 Requirements and limitations
- palantir/docs/foundry/transforms-python-spark/output-column-metadata.md · Documentation | Python (Spark) > Output column metadata · copied 2026-12-05 · 71 lines
  - 15 Updating column descriptions in Code Repository Transforms · 22 › Example: Write column descriptions in Code Repository Transforms · 41 Column typeclasses · 50 › Example: Read and write column descriptions and typeclasses in Code Repository Transforms
- palantir/docs/foundry/transforms-python-spark/overview.md · Documentation | Python (Spark) > Overview · copied 2026-12-05 · 27 lines
- palantir/docs/foundry/transforms-python-spark/palantir-provided-models.md · Documentation | AIP > Use Palantir-provided language models within transforms · copied 2026-12-05 · 151 lines
  - 15 › Prerequisites · 19 › Repository setup · 25 › Transform setup · 47 › Use language models to generate completions · 79 › Embeddings · 108 › Single-node transforms · 147 › Use vision language models to extract PDF document content
- palantir/docs/foundry/transforms-python-spark/pyspark-aggregation.md · Documentation | PySpark reference > Aggregation and pivot tables · copied 2026-12-05 · 146 lines
  - 11 Aggregation Syntax · 35 › Examples · 60 Pivot Tables · 80 Aggregation Functions
- palantir/docs/foundry/transforms-python-spark/pyspark-columns.md · Documentation | PySpark reference > Concept: Columns · copied 2026-12-05 · 341 lines
  - 20 Table of Contents · 30 Getting the schema · 32 › `DataFrame.columns` · 40 `DataFrame.dtypes` · 48 Select · 50 › `DataFrame.select(*cols)` · 136 Create, update · 138 › `DataFrame.withColumn(name, column)` · 175 Rename, alias · 177 › `DataFrame.withColumnRenamed(name, rename)` · 212 Drop · 214 › `DataFrame.drop(*cols)` · 281 Cast · 283 › `Column.cast(type)` · 309 When, otherwise
- palantir/docs/foundry/transforms-python-spark/pyspark-coming-from-python.md · Documentation | PySpark reference > Coming from Python · copied 2026-12-05 · 47 lines
  - 15 › Examples · 45 › When you need custom Python logic
- palantir/docs/foundry/transforms-python-spark/pyspark-dates.md · Documentation | PySpark reference > Dates and timestamps · copied 2026-12-05 · 105 lines
  - 11 1. Add or subtract dates · 13 › Add or subtract days to date · 18 › Add months to date · 22 › Get number of days or months between two dates · 27 › Get the last day of the month · 31 › Get date of the next dayOfWeek · 35 2. Date values · 37 › Get the year, month, day, minute, second · 46 › Get business quarter from date · 50 › Get day or week of year from date · 55 3. Formatting
  - 57 › Date & time format syntax · 68 › Converting from string · 75 › Converting to string · 81 › Casting from `long` to `timestamp` · 102 › Truncating
- palantir/docs/foundry/transforms-python-spark/pyspark-filtering.md · Documentation | PySpark reference > Filtering · copied 2026-12-05 · 265 lines
  - 11 Filter, where · 13 › `DataFrame.filter(expression)` · 39 › Constants (Literals) · 50 Logical operations · 112 Like, rlike · 119 › `Column.like(sql_like)` · 147 › `Column.rlike(regex)` · 166 Starts with, ends with, contains · 168 › `Column.startswith(string)` · 176 › `Column.endswith(string)` · 184 › `Column.contains(string)` · 192 Substring · 194 › `Column.substr(startPos, length)`
  - 226 Is in · 228 › `Column.isin(*cols)` · 250 Between · 252 › `Column.between(lowerBound, upperBound)`
- palantir/docs/foundry/transforms-python-spark/pyspark-joins.md · Documentation | PySpark reference > Joins · copied 2026-12-05 · 77 lines
  - 13 Simple left join · 25 › Colliding names · 34 Joining on multiple fields · 44 Advanced arbitrary join constraints · 57 Cross join (Cartesian product)
- palantir/docs/foundry/transforms-python-spark/pyspark-logging.md · Documentation | PySpark reference > Logging · copied 2026-12-05 · 165 lines
  - 13 Code Workbook · 26 Code Repositories · 48 › Logging from inside a Python UDF · 74 Examples · 80 › DataFrame Columns · 98 › Verifying join behavior · 123 › Spark Query Plan · 146 › Viewing Data
- palantir/docs/foundry/transforms-python-spark/pyspark-math.md · Documentation | PySpark reference > Math · copied 2026-12-05 · 93 lines
  - 15 Rounding · 27 Logarithms · 33 Random · 41 Trigonometry · 72 Angles · 77 Misc
- palantir/docs/foundry/transforms-python-spark/pyspark-other.md · Documentation | PySpark reference > Other · copied 2026-12-05 · 63 lines
  - 11 Collections · 19 Sorting · 24 Binary · 31 Dealing with null values · 37 Columns · 51 JSON · 58 Checkpoints
- palantir/docs/foundry/transforms-python-spark/pyspark-overview.md · Documentation | PySpark reference > Overview · copied 2026-12-05 · 117 lines
  - 31 Understanding PySpark Code · 33 › Starter Code Basics · 55 › Named Columns · 65 › Chaining Transforms · 99 › Window functions · 103 › Writing PySpark in Foundry
- palantir/docs/foundry/transforms-python-spark/pyspark-queries.md · Documentation | PySpark reference > Concept: Queries · copied 2026-12-05 · 57 lines
  - 11 › Distinct, drop duplicates · 30 › Drop null values · 46 › Limit rows · 50 › Sorting
- palantir/docs/foundry/transforms-python-spark/pyspark-strings.md · Documentation | PySpark reference > Strings · copied 2026-12-05 · 66 lines
  - 17 Converting between cases · 23 Concatenating, splitting · 29 Substrings · 36 Trimming, padding · 44 Regex · 49 Misc
- palantir/docs/foundry/transforms-python-spark/pyspark-style-guide.md · Documentation | PySpark reference > Style guide · copied 2026-12-05 · 600 lines
  - 19 Prefer implicit column selection to direct access, except for disambiguation · 48 › Caveats · 55 Operate on `Column` objects, not `DataFrame` objects · 59 › Define `Column` objects first · 83 › Write helper functions that take and return Column objects · 106 › Delay attaching columns to the DataFrame · 110 › Never overwrite columns on the DataFrame
  - 125 › Never pass columns as strings into transform functions · 144 Avoid iterating over columns in favor of list comprehension · 163 Refactor complex logical operations · 208 Use `select` statements to specify a schema contract · 291 Empty columns · 308 Using comments · 347 UDFs (user-defined functions) · 351 Collect (and related functions) · 366 Joins · 445 Chaining of expressions
  - 545 › Rationale · 555 Multi-line expressions · 590 Other Considerations and Recommendations
- palantir/docs/foundry/transforms-python-spark/pyspark-syntax-cheat-sheet.md · Documentation | PySpark reference > Syntax cheat sheet · copied 2026-12-05 · 380 lines
  - 34 Common Patterns · 165 String Operations · 225 [Number Operations](/docs/foundry/transforms-python-spark/pyspark-math/) · 250 [Date & Timestamp Operations](/docs/foundry/transforms-python-spark/pyspark-dates/) · 288 [Array and Struct Operations](/docs/foundry/transforms-python-spark/pyspark-other/#collections)
  - 316 [Aggregation Operations](/docs/foundry/transforms-python-spark/pyspark-aggregation/) · 336 [Window operations](/docs/foundry/transforms-python-spark/pyspark-window/) · 359 Advanced Operations
- palantir/docs/foundry/transforms-python-spark/pyspark-udfs.md · Documentation | PySpark reference > Concept: User-defined functions · copied 2026-12-05 · 84 lines
  - 15 › Motivation · 23 Example · 58 Reading from Multiple Columns · 82 Debugging UDFs
- palantir/docs/foundry/transforms-python-spark/pyspark-window.md · Documentation | PySpark reference > Window · copied 2026-12-05 · 76 lines
  - 13 Motivating Example · 60 Window Functions
- palantir/docs/foundry/transforms-python-spark/read-files-repository.md · Documentation | Python (Spark) > Read files in a repository · copied 2026-12-05 · 65 lines
- palantir/docs/foundry/transforms-python-spark/transforms-python-foundry-connectors.md · Documentation | Python (Spark) > Foundry connectors · copied 2026-12-05 · 135 lines
  - 15 FoundryConnector · 17 › *class* `transforms.foundry.connectors.FoundryConnector`(*service\_config*, *auth\_header*, *filesystem\_id=None*, *fallback\_branches=None*, *resolver=None*) · 37 › `input`(*alias=None*, *rid=None*, *branch=None*, *end\_txrid=None*, *start\_txrid=None*, *schema\_version=None*)
  - 74 › `output`(*alias=None*, *rid=None*, *branch=None*, *txrid=None*, *filesystem\_id=None*) · 107 › `run`(transform) · 118 › `auth_header` · 125 › `fallback_branches` · 132 › `spark_session`
- palantir/docs/foundry/transforms-python-spark/velox-overview.md · Documentation | Python (Spark) > Accelerate Spark with Velox · copied 2026-12-05 · 44 lines
  - 17 Quick start · 42 Configure memory for accelerated Spark
