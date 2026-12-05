---
title: "Documentation | Detailed card index > Dataset SQL"
source_url: "https://www.palantir.com/docs/foundry/quiver/card-dataset-sql/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Dataset SQL

The Dataset SQL card allows you to write SQL queries against datasets in your analysis. The card uses SparkSQL syntax, functions, and operators.

The [Ontology SQL](/docs/foundry/quiver/card-ontology-sql/) card is the recommended approach for writing SQL against object sets. Use the Dataset SQL card as a fallback for cases when Ontology SQL is not suitable, such as for certain operations that are not supported by Ontology SQL.

The Dataset SQL card accepts any dataset card as input. You can also pass scalar values such as dates, numbers, strings, and Booleans as inputs to parameterize your queries.

The Dataset SQL card also supports AIP-powered SQL generation. You can describe the analysis you want to perform in natural language, and the card will generate a SQL query for you.

## Input type

Dataset, date, number, string, Boolean

## Output type

Dataset

## Usage information

| Functionality                                           | Availability |
| ------------------------------------------------------- | ------------ |
| [Standard Quiver card](/docs/foundry/quiver/core-concepts/#cards)        | Supported    |
| [Transform table transform](/docs/foundry/quiver/cards-transform-table/) | Unsupported  |
