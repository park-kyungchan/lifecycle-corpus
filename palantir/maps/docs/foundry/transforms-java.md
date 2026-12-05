Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/transforms-java

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/transforms-java/advanced-configuration.md · Documentation | Basic transforms > Advanced configuration · copied 2026-12-05 · 41 lines
  - 13 Maximum build duration
- palantir/docs/foundry/transforms-java/getting-started.md · Documentation | Java > Getting started · copied 2026-12-05 · 41 lines
- palantir/docs/foundry/transforms-java/incremental-transforms.md · Documentation | Java > Incremental transforms · copied 2026-12-05 · 473 lines
  - 74 Write an incremental transform · 87 › Interpret your input · 102 › Read the input · 164 › Transform the data · 175 › Write the output · 231 › Putting it all together · 302 Write an incremental low-level transform using files · 306 › Choose the read range and write mode · 321 › Putting the low-level transform together · 378 Best practices · 380 › Switch between snapshot and incremental
  - 389 Advanced features · 397 › Ignore incremental deletes · 427 › Ignore schema change
- palantir/docs/foundry/transforms-java/local-development.md · Documentation | Java > Set up local development · copied 2026-12-05 · 61 lines
  - 13 Setting up local development for Java transforms repositories · 15 › Clone the repository · 28 › Limitations · 33 › Preview · 37 Set up the development environment · 39 › Prerequisites · 52 › Configure the IDE · 58 › Limitations
- palantir/docs/foundry/transforms-java/overview.md · Documentation | Java > Overview · copied 2026-12-05 · 20 lines
- palantir/docs/foundry/transforms-java/share-code.md · Documentation | Java > Share code across repositories · copied 2026-12-05 · 104 lines
  - 13 Prerequisites · 19 Permissions Setup · 23 Gradle Setup · 25 › For the Dependent Repository · 98 Conclusion
- palantir/docs/foundry/transforms-java/spark-syntax.md · Documentation | Java > Syntax cheat sheet · copied 2026-12-05 · 362 lines
  - 15 Common Patterns · 160 String Operations · 220 Number Operations · 245 Date & Timestamp Operations · 283 Array and Struct Operations · 302 Aggregation Operations · 323 Advanced Operations
- palantir/docs/foundry/transforms-java/transforms-examples.md · Documentation | Basic transforms > Examples · copied 2026-12-05 · 245 lines
  - 11 High-Level Transforms · 17 › Automatic registration · 68 › Manual registration · 125 Low-level transforms · 129 › Automatic registration · 185 › Manual registration
- palantir/docs/foundry/transforms-java/transforms-pipelines.md · Documentation | Basic transforms > Transforms and pipelines · copied 2026-12-05 · 172 lines
  - 24 › Transform type · 53 Registration Type · 60 › Entry Point · 93 › Adding transforms to a pipeline · 122 Transform Context
- palantir/docs/foundry/transforms-java/unit-tests.md · Documentation | Basic transforms > Unit tests · copied 2026-12-05 · 62 lines
  - 16 Testing with Spark
- palantir/docs/foundry/transforms-java/unstructured-files.md · Documentation | Basic transforms > Read and write unstructured files · copied 2026-12-05 · 276 lines
  - 22 Parallel processing with Spark · 24 › Uncompressing dataset files & writing to an output filesystem · 78 › Uncompressing dataset files & writing to an output DataFrame · 223 Combining dataset files
- palantir/docs/foundry/transforms-java/user-defined-functions.md · Documentation | Java > User-defined functions · copied 2026-12-05 · 542 lines
  - 18 Create a user-defined function (UDF) · 26 › Set up local developer environment (recommended) · 51 › Set up Code Repositories environment · 66 › Define a user-defined function · 82 Implement a user-defined function · 97 › Implement a row map user-defined function · 117 › Implement a flat map user-defined function · 203 › Write examples for row map user-defined functions · 261 › Save changes
  - 274 Deploy a user-defined function · 278 › Publish to Pipeline Builder (recommended) · 309 › Publish to a deployment repository · 319 User-defined function definition YAML · 351 Schema definition YAML · 433 Custom types · 500 Troubleshooting · 504 › Code generation is not running · 515 › Can I unregister a UDF? · 519 › Local environment: Unsupported class file major version
  - 532 › I cannot run the generateEddieLockfile task in Task Runner
