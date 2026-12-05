---
title: "Introducing new features for an improved code experience in AIP Assist"
source_url: "https://community.palantir.com/t/349"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "168f1da6b48379aed4379d43beb29b92ed4434af5f1acea70217ba84597057ee"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Introducing new features for an improved code experience in AIP Assist

---

<!-- post 1 group=Palantirians admin=True moderator=True created=2024-06-05T07:26:53.179Z updated=2024-06-05T07:26:53.179Z -->

## [Introducing new features for an improved code experience in AIP Assist](https://www.palantir.com/docs/foundry/announcements/2024-05/#introducing-new-features-for-an-improved-code-experience-in-aip-assist)

We are excited to introduce two new features in AIP Assist that improve the developer experience and increase efficiency. The new **code** tool helps answer complex coding questions, and a **TypeScript compiler** is now in use to improve TypeScript code and flag issues with initially proposed code. This is now available on all enrollments.

### Get accurate, Palantir-specific code

With the new AIP Assist code tool, we are now able to return answers with accurate, Palantir-specific code for several applications and features. For example, you can ask an Ontology-focused question (“how can I write an Ontology edit function?”), or ask about a specific language (“how can I parse raw files in parallel in a Python transform?”). Previously, AIP Assist could provide answers using generic, non-Palantir code that presented general use cases. With these improvements, developers will be able to receive accurate, specific code that directly supports their workflow in Code Repositories.

On introduction, the code tool in AIP Assist supports the following languages:

- 

Python

- 

TypeScript

- 

SQL

- 

PySpark

- 

[Contour expression language](https://www.palantir.com/docs/foundry/contour/expressions-overview/)

[![cas1](https://canada1.discourse-cdn.com/palantir/optimized/1X/c2fd9bc851bf02a47bea7e19e253d7f91dbb63f5_2_281x500.png)cas1450×798 152 KB](https://canada1.discourse-cdn.com/palantir/original/1X/c2fd9bc851bf02a47bea7e19e253d7f91dbb63f5.png)

*The new code tool improves code responses in AIP Assist.*

The new code tool will continue to improve the developer experience in AIP Assist as Palantir engineers update and expand our collections of code examples; the examples, [now available in our documentation](https://www.palantir.com/docs/foundry/code-examples/notional-data-generation-transforms/), will provide use case guidance and inspiration for solving complex problems and transformations.

### Fix compiler errors in the moment

AIP Assist is now also integrated with the TypeScript compiler to flag issue with type mismatches, unhandled promises, and more. Once AIP Assist generates an initial code in response to questions, the code will pass through the compiler to find errors and allow users to commit changes directly in the Assist interface.

[![cas2](https://canada1.discourse-cdn.com/palantir/optimized/1X/60eed967907424f754d56fa35b371e26f5dcb1e8_2_690x407.png)cas23362×1984 486 KB](https://canada1.discourse-cdn.com/palantir/original/1X/60eed967907424f754d56fa35b371e26f5dcb1e8.png)

*Compile Typescript errors directly in AIP Assist.*

As the TypeScript compiler works, AIP Assist receives feedback that iteratively refines the generated code. The compiler adjusts types, adds missing type definitions, corrects promise handling, and ensures the code adheres to TypeScript’s strict typing. Each iteration is re-checked by the compiler until the code compiles without errors.

AIP Assist not only solves immediate problems with code, but also provides insight into developers on how to avoid similar issues in the future.

Learn more about [the AIP features](https://www.palantir.com/docs/foundry/code-repositories/aip-features/) you can use to improve your developer experience.
