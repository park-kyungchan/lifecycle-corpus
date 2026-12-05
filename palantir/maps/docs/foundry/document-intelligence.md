Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/document-intelligence

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/document-intelligence/core-concepts.md · Documentation | AIP Document Intelligence > Core concepts · copied 2026-12-05 · 45 lines
  - 11 Traditional extraction · 17 Preprocessing · 23 Evaluations · 31 Deployment paths · 35 › Python transform · 39 › Python functions
- palantir/docs/foundry/document-intelligence/deploy-to-python-functions.md · Documentation | AIP Document Intelligence > Deploy extraction strategies to Python functions · copied 2026-12-05 · 198 lines
  - 13 Setup · 31 Helper functions · 115 Your extraction strategy · 121 Chunking and embedding functions
- palantir/docs/foundry/document-intelligence/deploy-to-python-transforms.md · Documentation | AIP Document Intelligence > Deploy extraction strategies to Python transforms · copied 2026-12-05 · 523 lines
  - 13 Using the deployed template · 26 › Incremental processing · 30 › Customizing the prompt · 43 › Custom image preprocessing · 51 › Run on a subset of media items · 62 › Improve runtime performance · 75 › Find logs · 79 › Row-level vs. document-level chunking · 98 › Create embeddings without chunking · 102 Template examples · 106 › Traditional extraction: Raw text
  - 182 › Traditional extraction: OCR · 258 › Traditional extraction: Layout-aware OCR · 352 › Generative AI extraction: Basic · 384 › Generative AI extraction: With OCR preprocessing · 416 › Generative AI extraction: Layout-aware · 451 › Generative AI extraction: Layout-aware with table cropping · 486 › Chunk extracted text and generate embeddings
- palantir/docs/foundry/document-intelligence/document-to-text.md · Documentation | AIP Document Intelligence > Document-to-text media transformations · copied 2026-12-05 · 257 lines
  - 51 Operation signature parameters · 66 › Parameter considerations · 72 Python examples · 76 › Transform · 175 › Function
- palantir/docs/foundry/document-intelligence/overview.md · Documentation | AIP Document Intelligence > Overview · copied 2026-12-05 · 54 lines
  - 15 Features · 33 Getting started
