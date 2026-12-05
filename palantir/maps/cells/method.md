Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Method (`method`)

How to design an Ontology well: design principles, structural guidance, anti-patterns, validation on real questions, and field practice.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

## `method.anti-patterns`: Which recurring anti-patterns should an Ontology design be checked against?

- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:15-28 · docs copy, copied 2026-11-20 · § Ontology design: Anti-patterns
- also: palantir/docs/foundry/ontology/ontology-anti-patterns.md:579-581 · docs copy, copied 2026-11-20 · § Solution

## `method.consumer-application`: Which application should serve an Ontology's users: a walk-up explorer, an analysis, a dashboard or a built application?

- decides: palantir/docs/foundry/ontology/applications.md:44-44 · docs copy, copied 2026-11-20 · § Object Explorer
- decides: palantir/docs/foundry/ontology/applications.md:70-70 · docs copy, copied 2026-11-20 · § Slate
- decides: palantir/docs/foundry/ontology/applications.md:95-108 · docs copy, copied 2026-11-20 · § Map
- decides: palantir/docs/foundry/ontology/applications.md:123-124 · docs copy, copied 2026-11-20 · § Workflow style
- decides: palantir/docs/foundry/ontology/applications.md:132-133 · docs copy, copied 2026-11-20 · § Configuration model

## `method.denormalization`: Should a fact be copied onto linked object types for convenience?

- decides: palantir/docs/foundry/ontology/ontology-structural-guidance.md:20-24 · docs copy, copied 2026-11-20 · § Ontology design: Structural guidance
- decides: palantir/docs/foundry/ontology/ontology-structural-guidance.md:35-40 · docs copy, copied 2026-11-20 · § Anti-patterns
- decides: palantir/docs/foundry/ontology/ontology-structural-guidance.md:73-76 · docs copy, copied 2026-11-20 · § Best practices
- also: palantir/docs/foundry/ontology/derived-properties-reference.md:146-146 · docs copy, copied 2026-11-28 · § Scale and performance by aggregation

## `method.department-silos`: Should each department get its own version of an entity that several departments share?

- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:139-139 · docs copy, copied 2026-11-20 · § Solution
- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:161-192 · docs copy, copied 2026-11-20 · § Problems

## `method.god-object`: When does one object type hold several entities, and how is it split?

- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:199-213 · docs copy, copied 2026-11-20 · § Solution
- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:227-262 · docs copy, copied 2026-11-20 · § Problems

## `method.kitchen-sink`: Which columns of a source become properties, and which stay out of the object type?

- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:82-82 · docs copy, copied 2026-11-20 · § Solution
- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:108-132 · docs copy, copied 2026-11-20 · § Problems
- said (latest): palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:85-85 · talk transcript, devcon5 · § [07:26-11:25] Interfaces · confirmed by palantir/docs/foundry/ontology/ontology-anti-patterns.md

## `method.model-reality`: How is a source dataset turned into object types that model the domain rather than its tables?

- decides: palantir/docs/foundry/ontology/ontology-best-practices.md:54-58 · docs copy, copied 2026-11-20 · § 1. Domain-driven design
- decides: palantir/docs/foundry/ontology/ontology-best-practices.md:99-105 · docs copy, copied 2026-11-20 · § Best practices
- also: palantir/docs/foundry/ontology/ontology-best-practices.md:68-88 · docs copy, copied 2026-11-20 · § Example
- said (latest): palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:67-67 · talk transcript, devcon5 · § [03:04-07:26] Four Ontology design principles · confirmed by palantir/docs/foundry/ontology/ontology-best-practices.md

## `method.naming`: How should object types, properties and links be named, and how is naming kept consistent?

- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:503-518 · docs copy, copied 2026-11-20 · § Solution
- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:541-574 · docs copy, copied 2026-11-20 · § Solution
- decides: palantir/docs/foundry/ontology/ontology-structural-guidance.md:260-272 · docs copy, copied 2026-11-20 · § Best practices
- decides: palantir/docs/foundry/ontology/ontology-structural-guidance.md:290-296 · docs copy, copied 2026-11-20 · § Best practices

## `method.principles`: Which design principles apply, in which order of priority, and when may one be compromised?

- decides: palantir/docs/foundry/ontology/ontology-best-practices.md:20-34 · docs copy, copied 2026-11-20
- decides: palantir/docs/foundry/ontology/ontology-best-practices.md:36-48 · docs copy, copied 2026-11-20
- decides: palantir/docs/foundry/ontology/ontology-best-practices.md:284-295 · docs copy, copied 2026-11-20 · § Best practices
- said (latest): palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:67-71 · talk transcript, devcon5 · § [03:04-07:26] Four Ontology design principles · confirmed by palantir/docs/foundry/ontology/ontology-best-practices.md

## `method.rule-of-three`: When should duplicated object types or logic be refactored into a shared one?

- decides: palantir/docs/foundry/ontology/ontology-best-practices.md:111-120 · docs copy, copied 2026-11-20 · § 2. Do not repeat yourself (rule of three)
- decides: palantir/docs/foundry/ontology/ontology-best-practices.md:157-162 · docs copy, copied 2026-11-20 · § Best practices
- said (latest): palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:69-69 · talk transcript, devcon5 · § [03:04-07:26] Four Ontology design principles · confirmed by palantir/docs/foundry/ontology/ontology-best-practices.md

## `method.scheduling`: How should a scheduling or resource allocation workflow model its resources, constraints and dependencies on the Ontology?

- decides: palantir/docs/foundry/dynamic-scheduling/scheduling-overview.md:28-32 · docs copy, copied 2026-11-28 · § Dynamic scheduling

## `method.stable-core`: May a core object type in production be changed, and how is it extended safely?

- decides: palantir/docs/foundry/object-link-types/metadata-statuses.md:29-33 · docs copy, copied 2026-11-28 · § `Promoted` status (object types only)
- decides: palantir/docs/foundry/ontology/ontology-best-practices.md:168-177 · docs copy, copied 2026-11-20 · § 3. Open for extension, closed for modification
- decides: palantir/docs/foundry/ontology/ontology-best-practices.md:207-221 · docs copy, copied 2026-11-20 · § Impact of anti-patterns
- also: palantir/docs/foundry/ontology/ontology-best-practices.md:179-205 · docs copy, copied 2026-11-20 · § Example
- said (latest): palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:71-71 · talk transcript, devcon5 · § [03:04-07:26] Four Ontology design principles · confirmed by palantir/docs/foundry/ontology/ontology-best-practices.md

## `method.system-silos`: Should each source system get its own object type for the same real-world entity?

- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:33-33 · docs copy, copied 2026-11-20 · § Ontology design: Anti-patterns
- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:53-60 · docs copy, copied 2026-11-20 · § Problems
- decides: palantir/docs/foundry/ontology/ontology-best-practices.md:60-66 · docs copy, copied 2026-11-20 · § Anti-patterns
- also: palantir/docs/foundry/ontology/ontology-anti-patterns.md:72-75 · docs copy, copied 2026-11-20 · § Solution
- also: palantir/writing/blog/ontology-oriented-software-development-68d7353fdb12.md:355-355 · publisher writing: blog, copied 2026-11-20 · § Ontology-Oriented Software Development
- said (latest): palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:135-137 · talk transcript, devcon5 · § [19:33-22:55] Layered security and entity resolution · not documented yet

## `method.tool-fit`: Which mechanism fits which logic: an action, a pipeline, a function or an automation?

- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:269-271 · docs copy, copied 2026-11-20 · § Solution
- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:298-315 · docs copy, copied 2026-11-20 · § Problems
- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:351-356 · docs copy, copied 2026-11-20 · § Solution

## `method.validation`: Is a structural review enough to validate an Ontology, and how is a task-based drill run?

- decides: palantir/docs/foundry/ontology/ontology-design-validation.md:15-19 · docs copy, copied 2026-11-20 · § Ontology design: Validation
- decides: palantir/docs/foundry/ontology/ontology-design-validation.md:68-76 · docs copy, copied 2026-11-20 · § Ontology design: Validation
- also: palantir/docs/foundry/ontology/ontology-design-validation.md:34-40 · docs copy, copied 2026-11-20 · § Ontology design: Validation
- also: palantir/docs/foundry/ontology/ontology-design-validation.md:81-85 · docs copy, copied 2026-11-20 · § Ontology design: Validation
- also: palantir/docs/foundry/ontology/ontology-design-validation.md:105-118 · docs copy, copied 2026-11-20 · § Ontology design: Validation
- also: palantir/docs/foundry/ontology/ontology-design-validation.md:123-135 · docs copy, copied 2026-11-20 · § Ontology design: Validation
- also: palantir/docs/foundry/ontology/ontology-design-validation.md:139-147 · docs copy, copied 2026-11-20 · § Timed drill-down

## `method.validation-loop`: How do validation observations become Ontology changes, and how often is the Ontology validated?

- decides: palantir/docs/foundry/ontology/ontology-design-validation.md:87-100 · docs copy, copied 2026-11-20 · § Ontology design: Validation
- decides: palantir/docs/foundry/ontology/ontology-design-validation.md:214-220 · docs copy, copied 2026-11-20 · § Timed drill-down

## `method.validation-questions`: Where do the questions that validate an Ontology come from?

- decides: palantir/docs/foundry/ontology/ontology-design-validation.md:45-63 · docs copy, copied 2026-11-20 · § Ontology design: Validation
- also: palantir/docs/foundry/ontology/ontology-design-validation.md:152-152 · docs copy, copied 2026-11-20 · § Timed drill-down
