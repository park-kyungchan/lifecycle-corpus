---
title: "Foundry announcements, November 2026 (excerpt: Ontology SQL GA; SuperRepo remote preview; media upload actions on global branches)"
url: "https://www.palantir.com/docs/foundry/announcements/"
publisher: "Palantir (Foundry documentation, Announcements)"
date_published: "2026-11-12 (Ontology SQL GA); 2026-11-10 (SuperRepo remote preview); 2026-11-10 (media upload on global branches), as each entry states"
date_copied: "2026-11-19"
notes: "Ontology SQL makes object types, interfaces and many-to-many links queryable in SQL and publishable as versioned functions callable from Actions and OSDK (adds a query path beside palantir extra/07:18-118); SuperRepo remote preview runs local OSDK code against the live Ontology read-only and refuses data on a schema mismatch between the repository's ONTOLOGY component and the target (extends palantir extra/08:21-86 and 19:23-40, schema as code); action edits on a global branch are for testing and never merged into main (adds to extra/03 and extra/05)."
---

Excerpt: the three Ontology entries of the November 2026 announcements page, in page order. Other November entries are left out (AIP models, Pipeline Builder, Dataset Preview, Search Around V2 in Vertex, streaming ingestion, Audit Explorer).

## Ontology SQL and SQL functions are GA

Date published: 2026-11-12

The Ontology SQL capability allows you to query the Ontology through a subset of the Spark SQL dialect. This feature is now generally available on all enrollments as of the week of 9 November.

### Key features

- Ontology SQL is Foundry's SQL engine for querying Ontology object types, interfaces and many-to-many links. Queries execute directly against object storage using an in-memory compute path for fast response times on supported query shapes, with more complex queries automatically routed to Spark.

- Ontology SQL functions are parameterized SQL queries over the Ontology that you can publish as Foundry functions. Use them across the platform, including in Workshop, Actions, Automate, and the Ontology SDK.

### SQL Studio

SQL Studio is Foundry's dedicated application for writing and running SQL queries.

SQL Studio provides an interactive, AI-assisted interface for SQL analysis of tabular data and Ontology objects. Screenshot uses notional data.

Publish your query as a SQL function, and manage it from Ontology Manager.

Explore your function across its published versions in Ontology Manager.

Ontology SQL is also available throughout north-of-Ontology applications such as Workshop, Insight, Quiver, and AIP products.

### What's coming next

Ontology SQL is under active development. In the near term, we are looking to:

- Improve our support for Spark SQL functions

- Implement execution optimizations to reduce query latency

- Provide better observability on planning and execution

### We want to hear from you

As we continue to develop Ontology SQL and SQL functions, we want to hear about your experiences and welcome your feedback. Share your thoughts with Palantir Support channels or our Developer Community ↗.

## Preview SuperRepo applications with live Ontology data using remote preview

Date published: 2026-11-10

You can now use REMOTE_ONLY mode in SuperRepo preview to run your OSDK React application and functions locally against live objects and links in the Ontology. Access is read-only and uses your own permissions.

Before, preview used seed data, requiring you to manually create and maintain realistic synthetic data or copy objects from your Ontology that you would never deploy into production. With remote preview, you can instead develop against live data without the need to maintain files backing seed objects.

### Get started using remote preview in SuperRepo

To begin using remote preview, update the Foundry CLI to version 0.351.0 or later with foundry update self. Next, add the following configuration to foundry.yml, replacing the example RID below with your Ontology’s RID:

```yaml
preview:
ontology:
mode: REMOTE_ONLY
ontologyRid: ri.ontology.main.ontology.00000000-0000-0000-0000-000000000000
```

### How remote preview works

When in REMOTE_ONLY mode, SuperRepo preview reads live objects from your Ontology without using the embedded Ontology. Instead, SuperRepo routes all object, link, search, aggregation, and object set requests to the Ontology specified in the ontologyRid: block of foundry.yml.

Configure the foundry.yml file in your SuperRepo to run previews against live objects and links in the Ontology.

SuperRepo makes requests using standard Foundry project and role-based permissions, so remote preview returns only the objects you can access. Additionally, remote preview checks each object type defined or imported in your ONTOLOGY component against the type with the same API name in the target Ontology. If the schemas differ, remote preview reports a Foundry schema mismatch error and serves no data until they match.

Learn more about remote preview by reviewing the SuperRepo documentation.

### Share your feedback

Your feedback helps us prioritize what to build next. Share your thoughts through Palantir Support channels or in our Developer Community ↗ using the superrepo ↗ tag.

## Test media upload workflows on global branches

Date published: 2026-11-10

Media upload actions can now run on a global branch, allowing you to test changes without affecting main. Previously, workflows that used media upload actions could not be tested end to end because these actions were unsupported on branches.

With global branching, when an action uploads an image, video, audio file, or document, Foundry writes it to the backing media set on your branch. This allows you to validate Workshop and Ontology workflows that use media reference properties while keeping test media isolated from main and other branches.

When an object type that references a media set is first indexed on a global branch, Foundry automatically adds the media set to that branch. The new media set branch starts empty and does not copy media items from main or another branch. For previously indexed object types, open the object type or a referencing action type in Ontology Manager, then select Add media set to branch.

Uploads and other action edits made on a branch are intended for testing and are not merged into main.

Add the media set to the current global branch from Ontology Manager.

Learn more about uploading media on a branch.

### Your feedback matters

Share your feedback through Palantir Support or the Developer Community ↗.
