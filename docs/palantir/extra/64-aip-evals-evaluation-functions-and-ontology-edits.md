---
title: "Evaluation functions and Ontology edits"
source_url: "https://www.palantir.com/docs/foundry/aip-evals/ontology-edits/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-11-20"
note: "Publisher text of the page body only; site navigation, sidebar, footer, previous/next links and the contents list removed; nothing rewritten (code samples keep the page's copy-button text 'Copied!' and line-number digits as the extractor returned them). Fetched with Scrapling extract get --ai-targeted."
---

# Evaluation functions and Ontology edits

Evaluation functions and Ontology edits
=======================================

When an evaluation suite is run, each test case is executed in its own Ontology simulation. Ontology edits made during a test case (such as creating, editing, or deleting objects) apply only to the simulation. This ensures that the actual Ontology remains unchanged during testing and evaluation.

Custom evaluation functions for Ontology edits
----------------------------------------------

For AIP Logic functions that result in Ontology edits, users must configure custom evaluation functions in TypeScript or use [intermediate parameters](/docs/foundry/aip-evals/intermediate-parameters/). Custom evaluation functions must return either Boolean or numeric types. One evaluation function may also return multiple metrics by returning a `struct` consisting of Boolean or numeric types.

When you add an evaluator in AIP Evals for a function that outputs Ontology edits, you can select **Evaluate intermediate outputs**. This option is only available for AIP Logic functions. Alternatively, select **Use a custom evaluation function** to select a published function. With the guide provided below, explore various kinds of Ontology edits and learn how to effectively use TypeScript functions for their evaluation.

### Created objects

In the case of Ontology edits that involve creating objects, the created object only exists in the simulated Ontology. As such, these created objects cannot be configured as a test case parameter for passing in directly. Instead, search for it using an identifiable property and check its properties.

```
Copied!

1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
@Function()
public async checkTicketWasCreated(
    expectedRequester: string,
    expectedDate: LocalDate,
    expectedClassification: string,
): Promise<boolean> {
    const matches = Objects.search().supportTicket()
        .filter(ticket => ticket.ticketRequester.exactMatch(expectedRequester))
        .filter(ticket => ticket.ticketCreationDate.exactMatch(expectedDate))
        .all();

    if (matches.length !== 1) {
        return false;
    }

    return matches[0].classification === expectedClassification;
}
```

### Edited objects

For object edit output types, the edited object already exists in the real Ontology. In the simulated Ontology, you can pass it directly into the function and check its properties, as illustrated below:

```
Copied!

1
2
3
4
5
6
7
@Function()
public checkTicketClassification(
    ticket: SupportTicket,
    expectedClassification: string,
): boolean {
    return ticket.classification === expectedClassification;
}
```

### Deleted objects

In the case of Ontology edits that involve deleting objects, the object is expected to be deleted in the simulated Ontology, so it cannot be passed into the evaluation function. To verify that the object was actually deleted, pass an identifiable property of the object and search for it to ensure that there are no results.

```
Copied!

1
2
3
4
5
6
7
@Function()
public async checkTicketWasDeleted(ticketId: string): Promise<boolean> {
    const count = await Objects.search().supportTicket()
        .filter(ticket => ticket.ticketId.exactMatch(ticketId))
        .count();
    return count === 0;
}
```
