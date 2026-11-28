# Palantir Official Documentation Routing Index (`llms.txt`-style)

> **Start Here for AI Agents:** Palantir's official, engineer-reviewed LLM overview is saved locally at [extra/00-foundry-platform-summary-llm.md](extra/00-foundry-platform-summary-llm.md) ([official URL](https://www.palantir.com/docs/foundry/getting-started/foundry-platform-summary-llm/), 44 KB, updated July 2, 2026) — covering the Foundry data/object layers, Ontology, Apollo, AIP, OSDK, and integration patterns in one dense agent-ready document.

> Comprehensive agent routing index for Palantir Foundry, Ontology, AIP, OSDK, Architecture Center, and Apollo documentation. Combines verified local files in `docs/palantir/` with the official navigation trees extracted from `__NEXT_DATA__.props.pageProps.sidebarNavProps` (sources `12`–`19` and Apollo) and verified against `palantir.com` endpoints.

## 1. Official Endpoint & Sitemap Verification

Tested empirically on 2026-11-14:

| Endpoint | HTTP Status | Final URL / Content-Type | Real Routing File? | Notes |
| --- | --- | --- | --- | --- |
| `https://www.palantir.com/llms.txt` | 200 (redirect) | `https://www.palantir.com/404` (`text/html`, 435 KB) | **No** (HTML 404 fallback) | Palantir does not publish a root `llms.txt` |
| `https://www.palantir.com/docs/llms.txt` | 200 (redirect) | `https://www.palantir.com/docs/404` (`text/html`, 265 KB) | **No** (HTML 404 fallback) | Next.js `/docs` catch-all 404 page |
| `https://www.palantir.com/docs/foundry/llms.txt` | 200 (redirect) | `https://www.palantir.com/docs/404` (`text/html`, 265 KB) | **No** (HTML 404 fallback) | Next.js `/docs` catch-all 404 page |
| `https://www.palantir.com/robots.txt` | 200 | `text/plain` (175 B) | **Yes** | Declares both `sitemap.xml` and `docs/sitemap.xml` |
| `https://www.palantir.com/sitemap.xml` | 200 | `application/xml` (114 KB) | **Yes** | Marketing & top-level site URLs |
| `https://www.palantir.com/docs/sitemap.xml` | 200 | `application/xml` (985 KB, 5,000 `<loc>` entries) | **Yes** (capped at 5,000 URLs; includes `/jp/`, `/zh/`, `/kr/`) | Truncated by 5,000-URL cap; omits some English Foundry/Apollo pages |
| `https://www.palantir.com/docs/foundry/getting-started/foundry-platform-summary-llm/` | 200 | Next.js doc page (`markdown`: 42.8 KB) | **Yes** (official LLM summary) | Discovered inside `sidebarNavProps`: Palantir-engineer-reviewed Foundry summary written specifically for LLMs and AI agents |

**Canonical Extraction Pattern for Agents:** Every `/docs/...` page is Next.js SSR HTML containing `<script id="__NEXT_DATA__">`. `props.pageProps.markdown` yields the authoritative raw Markdown source directly, and `props.pageProps.sidebarNavProps` yields the complete English navigation tree for that category (722 Foundry links across `12`–`19`, plus ~85 Apollo links).

## 2. Local Corpus Map (`docs/palantir/`)

### Core Downloaded Sources (`11`–`19` + Citation Map)

| Local File | Official Source URL | Purpose |
| --- | --- | --- |
| [11-palantir-platforms.md](11-palantir-platforms.md) | [https://www.palantir.com/platforms/](https://www.palantir.com/platforms/) | Palantir Platforms landing page (AIP, Foundry, Apollo, Gotham, Ontology) |
| [12-foundry-platform-overview.md](12-foundry-platform-overview.md) | [https://www.palantir.com/docs/foundry/platform-overview/overview/](https://www.palantir.com/docs/foundry/platform-overview/overview/) | Foundry Platform Overview (architecture, Ontology, AIP agents proposing decisions) |
| [13-architecture-center-platforms.md](13-architecture-center-platforms.md) | [https://www.palantir.com/docs/foundry/architecture-center/platforms/](https://www.palantir.com/docs/foundry/architecture-center/platforms/) | Architecture Center: AIP, Foundry, and Apollo |
| [14-foundry-ontology-overview.md](14-foundry-ontology-overview.md) | [https://www.palantir.com/docs/foundry/ontology/overview/](https://www.palantir.com/docs/foundry/ontology/overview/) | Ontology building overview (objects, properties, links, interfaces, kinetic elements) |
| [15-architecture-center-ontology-system.md](15-architecture-center-ontology-system.md) | [https://www.palantir.com/docs/foundry/architecture-center/ontology-system/](https://www.palantir.com/docs/foundry/architecture-center/ontology-system/) | Architecture Center: The Ontology System & agent/user dynamic security |
| [16-object-backend-overview.md](16-object-backend-overview.md) | [https://www.palantir.com/docs/foundry/object-backend/overview/](https://www.palantir.com/docs/foundry/object-backend/overview/) | Object Backend (OSv2) architecture: OMS, OSS, Actions, Funnel, Functions |
| [17-aip-overview.md](17-aip-overview.md) | [https://www.palantir.com/docs/foundry/aip/overview/](https://www.palantir.com/docs/foundry/aip/overview/) | AIP overview (Logic, Chatbot Studio, Evals, Agent Stack) |
| [18-aip-features.md](18-aip-features.md) | [https://www.palantir.com/docs/foundry/aip/aip-features/](https://www.palantir.com/docs/foundry/aip/aip-features/) | AIP features & application capability matrix |
| [19-ontology-sdk-overview.md](19-ontology-sdk-overview.md) | [https://www.palantir.com/docs/foundry/ontology-sdk/overview/](https://www.palantir.com/docs/foundry/ontology-sdk/overview/) | Ontology SDK (OSDK) overview: type-safety, scoped tokens, SuperRepo Ontology-as-code |
| [_citation_map.md](_citation_map.md) | - | Translation map from REVIEW-INTEGRATION-2.md / NOTES.md legacy T/12..19 citations to cleaned files |

### Deep-Dive Architecture Docs (`docs/palantir/extra/`)

| Local File | Official Source URL | Purpose |
| --- | --- | --- |
| [extra/00-foundry-platform-summary-llm.md](extra/00-foundry-platform-summary-llm.md) | [https://www.palantir.com/docs/foundry/getting-started/foundry-platform-summary-llm/](https://www.palantir.com/docs/foundry/getting-started/foundry-platform-summary-llm/) | Official Palantir-engineer-reviewed Foundry summary for LLMs and AI agents (44 KB) |
| [extra/01-ontology-core-concepts.md](extra/01-ontology-core-concepts.md) | [https://www.palantir.com/docs/foundry/ontology/core-concepts/](https://www.palantir.com/docs/foundry/ontology/core-concepts/) | Ontology Core concepts: object types, properties, shared properties, link types, action types, functions, security |
| [extra/02-interfaces-overview.md](extra/02-interfaces-overview.md) | [https://www.palantir.com/docs/foundry/interfaces/interface-overview/](https://www.palantir.com/docs/foundry/interfaces/interface-overview/) | Interfaces overview: polymorphism, interface vs object type, permissions |
| [extra/03-action-types-consistency-isolation.md](extra/03-action-types-consistency-isolation.md) | [https://www.palantir.com/docs/foundry/action-types/consistency-guarantees/](https://www.palantir.com/docs/foundry/action-types/consistency-guarantees/) | Action types: ACID guarantees, write modes, conflict checks, isolation levels |
| [extra/04-action-types-action-log.md](extra/04-action-types-action-log.md) | [https://www.palantir.com/docs/foundry/action-types/action-log/](https://www.palantir.com/docs/foundry/action-types/action-log/) | Action log: background, configuration, Action log Ontology & schema |
| [extra/05-object-edits-how-applied.md](extra/05-object-edits-how-applied.md) | [https://www.palantir.com/docs/foundry/object-edits/how-edits-applied/](https://www.palantir.com/docs/foundry/object-edits/how-edits-applied/) | Object edits: how user edits & datasource edits merge, entity version control |
| [extra/06-object-indexing-funnel-batch-pipelines.md](extra/06-object-indexing-funnel-batch-pipelines.md) | [https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines/](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines/) | Object Data Funnel batch pipelines: Changelog, Merge changes, Indexing, Hydration |
| [extra/07-object-set-service-limitations.md](extra/07-object-set-service-limitations.md) | [https://www.palantir.com/docs/foundry/ontologies/oss-limitations/](https://www.palantir.com/docs/foundry/ontologies/oss-limitations/) | Object Set Service (OSS): OSv2 query execution flow, strategy comparison, size limits |
| [extra/08-superrepo-core-concepts-osdk.md](extra/08-superrepo-core-concepts-osdk.md) | [https://www.palantir.com/docs/foundry/superrepo/core-concepts/](https://www.palantir.com/docs/foundry/superrepo/core-concepts/) | SuperRepo core concepts: Ontology-as-code, local OSDK regeneration, edit-and-preview loop |
| [extra/09-aip-evals-create-suite.md](extra/09-aip-evals-create-suite.md) | [https://www.palantir.com/docs/foundry/aip-evals/create-suite/](https://www.palantir.com/docs/foundry/aip-evals/create-suite/) | AIP Evals: creating evaluation suites, manual & object-set test cases, deterministic & LLM-judge evaluators |
| [extra/10-apollo-plans-and-constraints.md](extra/10-apollo-plans-and-constraints.md) | [https://www.palantir.com/docs/apollo/core/plans-and-constraints/](https://www.palantir.com/docs/apollo/core/plans-and-constraints/) | Apollo: Orchestration Engine, Plans, Plan Lifecycle, Rollbacks, Suppressions, Constraints |

## 3. Official Palantir Documentation Routes by Domain

### Domain A: Architecture Center & Platform Overview
Local files: [extra/00-foundry-platform-summary-llm.md](extra/00-foundry-platform-summary-llm.md), [11-palantir-platforms.md](11-palantir-platforms.md), [12-foundry-platform-overview.md](12-foundry-platform-overview.md), [13-architecture-center-platforms.md](13-architecture-center-platforms.md), [15-architecture-center-ontology-system.md](15-architecture-center-ontology-system.md).

#### Architecture Center
- [Overview](https://www.palantir.com/docs/foundry/architecture-center/overview/)
- [AIP, Foundry, and Apollo](https://www.palantir.com/docs/foundry/architecture-center/platforms/)
- [The Ontology system](https://www.palantir.com/docs/foundry/architecture-center/ontology-system/)
- [The Multimodal Data Plane](https://www.palantir.com/docs/foundry/architecture-center/multimodal-data-plane/)
- [Interoperability](https://www.palantir.com/docs/foundry/architecture-center/interoperability/)
- [The Rubix substrate](https://www.palantir.com/docs/foundry/architecture-center/rubix/)
- [AIP architecture overview](https://www.palantir.com/docs/foundry/architecture-center/aip-architecture/)

#### Getting Started & Platform Overview
- [Overview](https://www.palantir.com/docs/foundry/getting-started/overview/)
- [Introductory concepts](https://www.palantir.com/docs/foundry/getting-started/introductory-concepts/)
- [Log in to the platform](https://www.palantir.com/docs/foundry/getting-started/login/)
- [Orientation and navigation](https://www.palantir.com/docs/foundry/getting-started/orientation-and-nav/)
- [Projects and resources](https://www.palantir.com/docs/foundry/getting-started/projects-and-resources/)
- [Authentication](https://www.palantir.com/docs/foundry/getting-started/authentication/)
- [Delivering a use case](https://www.palantir.com/docs/foundry/getting-started/delivering-a-use-case/)
- [Application reference](https://www.palantir.com/docs/foundry/getting-started/application-reference/)
- [Next steps by user role](https://www.palantir.com/docs/foundry/getting-started/next-steps-by-role/)
- [Training application](https://www.palantir.com/docs/foundry/getting-started/training-application/)
- [Start with examples](https://www.palantir.com/docs/foundry/getting-started/start-with-examples/)
- [Foundry platform summary for LLMs](https://www.palantir.com/docs/foundry/getting-started/foundry-platform-summary-llm/)
- **Getting help**
  - [Overview](https://www.palantir.com/docs/foundry/getting-help/overview/)
  - [File a support ticket](https://www.palantir.com/docs/foundry/getting-help/file-support-ticket/)
  - [Issues application](https://www.palantir.com/docs/foundry/getting-help/issues/)
  - [Debug with Chrome DevTools](https://www.palantir.com/docs/foundry/getting-help/debug-using-devtools/)
  - [Supported browsers and endpoint requirements](https://www.palantir.com/docs/foundry/getting-help/supported-browsers-network-requirements/)
  - [HTTP errors](https://www.palantir.com/docs/foundry/getting-help/http-error-codes/)
- **Platform overview**
  - [Overview](https://www.palantir.com/docs/foundry/platform-overview/overview/)
  - [Architecture](https://www.palantir.com/docs/foundry/platform-overview/architecture/)
  - [Interoperability](https://www.palantir.com/docs/foundry/platform-overview/interoperability/)
  - [AIP capabilities](https://www.palantir.com/docs/foundry/platform-overview/aip-capabilities/)
  - [Development lifecycle](https://www.palantir.com/docs/foundry/platform-overview/development-life-cycle/)
- **Guides and workflows**
  - [Overview](https://www.palantir.com/docs/foundry/guides-and-workflows/overview/)
  - [Manage B2B and B2C collaboration](https://www.palantir.com/docs/foundry/guides-and-workflows/b2b-b2c-collaboration/)

### Domain B: Ontology Core (Objects, Properties, Links, Interfaces, Design, Scenarios)
Local files: [14-foundry-ontology-overview.md](14-foundry-ontology-overview.md), [extra/01-ontology-core-concepts.md](extra/01-ontology-core-concepts.md), [extra/02-interfaces-overview.md](extra/02-interfaces-overview.md).

- [Overview](https://www.palantir.com/docs/foundry/ontology/overview/)
- [Why create an Ontology?](https://www.palantir.com/docs/foundry/ontology/why-ontology/)
- [Models in the Ontology](https://www.palantir.com/docs/foundry/ontology/models/)
- [Core concepts](https://www.palantir.com/docs/foundry/ontology/core-concepts/)
- [Ontology-aware applications](https://www.palantir.com/docs/foundry/ontology/applications/)
- [Release notes ↗](https://www.palantir.com/docs/foundry/announcements/release-notes/?filters=ontology)
- **Ontologies**
  - [Overview](https://www.palantir.com/docs/foundry/ontologies/ontologies-overview/)
  - **Branching the ontology**
    - [Overview](https://www.palantir.com/docs/foundry/ontologies/branching-ontology/)
    - [Review ontology proposals](https://www.palantir.com/docs/foundry/ontologies/review-ontology-proposals/)
    - [Ontology branches [Legacy]](https://www.palantir.com/docs/foundry/ontologies/ontology-branches-legacy/)
  - [Shared ontologies](https://www.palantir.com/docs/foundry/ontologies/shared-ontologies/)
  - [Migrating between ontologies](https://www.palantir.com/docs/foundry/ontologies/ontology-migration/)
  - **Usage**
    - [Ontology volume](https://www.palantir.com/docs/foundry/ontologies/volume-usage/)
    - [Ontology indexing compute](https://www.palantir.com/docs/foundry/ontologies/compute-usage/)
    - [Ontology query compute](https://www.palantir.com/docs/foundry/ontologies/query-compute-usage/)
    - [Object Set Service limitations](https://www.palantir.com/docs/foundry/ontologies/oss-limitations/)
- **Object and link types**
  - [Types reference](https://www.palantir.com/docs/foundry/object-link-types/type-reference/)
  - **Object types**
    - [Overview](https://www.palantir.com/docs/foundry/object-link-types/object-types-overview/)
    - [Create an object type](https://www.palantir.com/docs/foundry/object-link-types/create-object-type/)
    - [Edit object types](https://www.palantir.com/docs/foundry/object-link-types/edit-object-type/)
    - [Enable Gotham integration](https://www.palantir.com/docs/foundry/object-link-types/enable-gotham-integration/)
    - [Create Ontology objects from Gaia](https://www.palantir.com/docs/foundry/object-link-types/create-ontology-objects-from-gaia/)
    - [Metadata reference](https://www.palantir.com/docs/foundry/object-link-types/object-type-metadata/)
  - **Properties**
    - [Overview](https://www.palantir.com/docs/foundry/object-link-types/properties-overview/)
    - [Edit object type properties](https://www.palantir.com/docs/foundry/object-link-types/edit-properties/)
    - [Add value formatting](https://www.palantir.com/docs/foundry/object-link-types/value-formatting/)
    - [Add conditional formatting](https://www.palantir.com/docs/foundry/object-link-types/conditional-formatting/)
    - [Metadata reference](https://www.palantir.com/docs/foundry/object-link-types/property-metadata/)
    - [Edit-only properties](https://www.palantir.com/docs/foundry/object-link-types/edit-only-properties/)
    - [Required properties](https://www.palantir.com/docs/foundry/object-link-types/required-properties/)
    - [Mandatory control properties](https://www.palantir.com/docs/foundry/object-link-types/mandatory-control-properties/)
    - [Base types](https://www.palantir.com/docs/foundry/object-link-types/base-types/)
    - [Property reducers](https://www.palantir.com/docs/foundry/object-link-types/property-reducers/)
    - [Derived properties](https://www.palantir.com/docs/foundry/object-link-types/derived-properties/)
  - **Structs**
    - [Overview](https://www.palantir.com/docs/foundry/object-link-types/structs-overview/)
    - [Create a struct type](https://www.palantir.com/docs/foundry/object-link-types/create-struct-type/)
    - [Edit struct types](https://www.palantir.com/docs/foundry/object-link-types/edit-struct-type/)
    - [Automapping struct types](https://www.palantir.com/docs/foundry/object-link-types/struct-automapping/)
    - [Structs and shared properties](https://www.palantir.com/docs/foundry/object-link-types/struct-shared-properties/)
    - [Designate struct main fields](https://www.palantir.com/docs/foundry/object-link-types/struct-main-fields/)
  - **Shared properties**
    - [Overview](https://www.palantir.com/docs/foundry/object-link-types/shared-property-overview/)
    - [Create shared properties](https://www.palantir.com/docs/foundry/object-link-types/create-shared-property/)
    - [Edit shared properties](https://www.palantir.com/docs/foundry/object-link-types/edit-shared-property/)
    - [Use shared properties on object types](https://www.palantir.com/docs/foundry/object-link-types/use-shared-property/)
    - [Metadata reference](https://www.palantir.com/docs/foundry/object-link-types/shared-property-metadata/)
  - **Link types**
    - [Overview](https://www.palantir.com/docs/foundry/object-link-types/link-types-overview/)
    - [Create a link type](https://www.palantir.com/docs/foundry/object-link-types/create-link-type/)
    - [Edit link types](https://www.palantir.com/docs/foundry/object-link-types/edit-link-types/)
    - [Metadata reference](https://www.palantir.com/docs/foundry/object-link-types/link-type-metadata/)
  - [Allow users to edit objects and links](https://www.palantir.com/docs/foundry/object-link-types/allow-editing/)
  - **Value types**
    - [Overview](https://www.palantir.com/docs/foundry/object-link-types/value-types-overview/)
    - [Create a value type](https://www.palantir.com/docs/foundry/object-link-types/create-value-type/)
    - [Use value types](https://www.palantir.com/docs/foundry/object-link-types/use-value-type/)
    - [Value type versions](https://www.palantir.com/docs/foundry/object-link-types/value-types-versions/)
    - [Value type permissions](https://www.palantir.com/docs/foundry/object-link-types/value-types-permissions/)
    - [Value type constraints](https://www.palantir.com/docs/foundry/object-link-types/value-type-constraints/)
  - **Metadata**
    - [Type classes](https://www.palantir.com/docs/foundry/object-link-types/metadata-typeclasses/)
    - [Render hints](https://www.palantir.com/docs/foundry/object-link-types/metadata-render-hints/)
    - [Statuses](https://www.palantir.com/docs/foundry/object-link-types/metadata-statuses/)
  - [Object type groups](https://www.palantir.com/docs/foundry/object-link-types/type-groups/)
  - [Add Ontology types to a Marketplace product](https://www.palantir.com/docs/foundry/object-link-types/marketplace-ontology-types/)
- **Interfaces**
  - [Overview](https://www.palantir.com/docs/foundry/interfaces/interface-overview/)
  - [Create an interface](https://www.palantir.com/docs/foundry/interfaces/create-interface/)
  - [Implement an interface](https://www.palantir.com/docs/foundry/interfaces/implement-interface/)
  - [Edit an interface definition](https://www.palantir.com/docs/foundry/interfaces/edit-interface-definition/)
  - [Edit an interface implementation](https://www.palantir.com/docs/foundry/interfaces/edit-interface-implementation/)
  - [Interface link types](https://www.palantir.com/docs/foundry/interfaces/interface-link-types-overview/)
  - [Interface action type constraints](https://www.palantir.com/docs/foundry/interfaces/interface-action-type-constraints/)
  - [Extend an interface](https://www.palantir.com/docs/foundry/interfaces/extend-interface/)
  - [Metadata reference](https://www.palantir.com/docs/foundry/interfaces/interface-metadata/)
- [Ontology design: Best practices](https://www.palantir.com/docs/foundry/ontology/ontology-best-practices/)
- [Ontology design: Structural guidance](https://www.palantir.com/docs/foundry/ontology/ontology-structural-guidance/)
- [Ontology design: Anti-patterns](https://www.palantir.com/docs/foundry/ontology/ontology-anti-patterns/)
- [Ontology design: Validation](https://www.palantir.com/docs/foundry/ontology/ontology-design-validation/)
- **Semantic search**
  - [Overview](https://www.palantir.com/docs/foundry/ontology/overview-semantic-search/)
  - [Document processing](https://www.palantir.com/docs/foundry/ontology/document-processing/)
  - [Choose multimodal and embedding models](https://www.palantir.com/docs/foundry/ontology/aip-multimodal-and-embedding-models/)
  - [Ontology augmented generation](https://www.palantir.com/docs/foundry/ontology/ontology-augmented-generation/)
  - [Use Palantir-provided models to create a semantic search workflow](https://www.palantir.com/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow/)
  - [Use custom models to create a semantic search workflow](https://www.palantir.com/docs/foundry/ontology/using-custom-models-to-create-a-semantic-search-workflow/)
- [Search syntax](https://www.palantir.com/docs/foundry/ontology/search-syntax/)
- [Derived properties](https://www.palantir.com/docs/foundry/ontology/derived-properties/)
- [Derived properties reference](https://www.palantir.com/docs/foundry/ontology/derived-properties-reference/)
- [Overview](https://www.palantir.com/docs/foundry/ontology/overview-ontology-scenario/)
- [Temporary scenarios](https://www.palantir.com/docs/foundry/ontology/temporary-scenario/)
- [Store scenario metadata as objects](https://www.palantir.com/docs/foundry/ontology/persisted-scenario/)
- [Merge scenarios](https://www.palantir.com/docs/foundry/ontology/merge-scenario/)
- [Use scenarios with OSDK](https://www.palantir.com/docs/foundry/ontology/osdk-scenario/)

### Domain C: Object Backend, Data Funnel, Permissions & Object Edits (OSv2 / OSS)
Local files: [16-object-backend-overview.md](16-object-backend-overview.md), [extra/05-object-edits-how-applied.md](extra/05-object-edits-how-applied.md), [extra/06-object-indexing-funnel-batch-pipelines.md](extra/06-object-indexing-funnel-batch-pipelines.md), [extra/07-object-set-service-limitations.md](extra/07-object-set-service-limitations.md).

- **Overview and getting started**
  - [Overview](https://www.palantir.com/docs/foundry/object-backend/overview/)
  - [Breaking changes between OSv1 and OSv2](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes/)
  - [Migrate from OSv1 to OSv2](https://www.palantir.com/docs/foundry/object-backend/osv1-osv2-migration/)
  - [Aggregation considerations](https://www.palantir.com/docs/foundry/object-backend/aggregation-considerations/)
- **Object permissioning**
  - [Overview](https://www.palantir.com/docs/foundry/object-permissioning/overview/)
  - [Ontology permissions](https://www.palantir.com/docs/foundry/object-permissioning/ontology-permissions/)
  - [Legacy ontology permissions](https://www.palantir.com/docs/foundry/object-permissioning/ontology-permissions-legacy/)
  - [Managing object security](https://www.palantir.com/docs/foundry/object-permissioning/managing-object-security/)
  - [Configuring restricted-view-backed object types](https://www.palantir.com/docs/foundry/object-permissioning/configuring-rv-access-controls/)
  - [Multi-datasource object types (MDOs)](https://www.palantir.com/docs/foundry/object-permissioning/multi-datasource-objects/)
  - [Object security policies](https://www.palantir.com/docs/foundry/object-permissioning/object-security-policies/)
- **Indexing**
  - [Overview](https://www.palantir.com/docs/foundry/object-indexing/overview/)
  - [Funnel batch pipelines](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines/)
  - [Funnel streaming pipelines](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines/)
  - [Direct datasources](https://www.palantir.com/docs/foundry/object-indexing/direct-datasources/)
  - [Data restrictions](https://www.palantir.com/docs/foundry/object-indexing/data-restrictions/)
  - [FAQ](https://www.palantir.com/docs/foundry/object-indexing/faq/)
- **Object edits and materializations**
  - [Overview](https://www.palantir.com/docs/foundry/object-edits/overview/)
  - [How user edits are applied](https://www.palantir.com/docs/foundry/object-edits/how-edits-applied/)
  - [Enable user edit history](https://www.palantir.com/docs/foundry/object-edits/user-edit-history/)
  - [Permission checks for Actions](https://www.palantir.com/docs/foundry/object-edits/permission-checks/)
  - [Manage schema changes](https://www.palantir.com/docs/foundry/object-edits/schema-migrations/)
  - [Materializations](https://www.palantir.com/docs/foundry/object-edits/materializations/)
- **Object databases**
  - [Object Storage v1 (Phonograph) [Planned deprecation]](https://www.palantir.com/docs/foundry/object-databases/object-storage-v1/)

### Domain D: Actions & Functions
Local files: [extra/03-action-types-consistency-isolation.md](extra/03-action-types-consistency-isolation.md), [extra/04-action-types-action-log.md](extra/04-action-types-action-log.md).

- **Action types**
  - [Overview](https://www.palantir.com/docs/foundry/action-types/overview/)
  - [Getting started](https://www.palantir.com/docs/foundry/action-types/getting-started/)
  - [Explore other action types](https://www.palantir.com/docs/foundry/action-types/explore-action-types/)
  - [Use actions in the platform](https://www.palantir.com/docs/foundry/action-types/use-actions/)
  - [Test run](https://www.palantir.com/docs/foundry/action-types/test-run/)
  - [Rules](https://www.palantir.com/docs/foundry/action-types/rules/)
  - **Parameters**
    - [Overview](https://www.palantir.com/docs/foundry/action-types/parameter-overview/)
    - [Set parameter default value](https://www.palantir.com/docs/foundry/action-types/parameters-default-value/)
    - [Filter results of a parameter dropdown](https://www.palantir.com/docs/foundry/action-types/parameters-filter/)
    - [Object dropdown security considerations](https://www.palantir.com/docs/foundry/action-types/dropdown-security/)
    - [Override parameter configurations](https://www.palantir.com/docs/foundry/action-types/parameters-override/)
    - [Performance considerations](https://www.palantir.com/docs/foundry/action-types/parameter-performance-considerations/)
  - [Submission criteria](https://www.palantir.com/docs/foundry/action-types/submission-criteria/)
  - [Actions on interfaces](https://www.palantir.com/docs/foundry/action-types/actions-on-interfaces/)
  - [Actions on structs](https://www.palantir.com/docs/foundry/action-types/actions-on-structs/)
  - **Function-backed actions**
    - [Overview](https://www.palantir.com/docs/foundry/action-types/function-actions-overview/)
    - [Getting started](https://www.palantir.com/docs/foundry/action-types/function-actions-getting-started/)
    - [Batched execution](https://www.palantir.com/docs/foundry/action-types/function-actions-batched-execution/)
  - **Side effects**
    - [Overview](https://www.palantir.com/docs/foundry/action-types/side-effects-overview/)
    - [Notifications](https://www.palantir.com/docs/foundry/action-types/notifications/)
    - [Set up a notification](https://www.palantir.com/docs/foundry/action-types/set-up-notification/)
    - [Webhooks](https://www.palantir.com/docs/foundry/action-types/webhooks/)
    - [Set up a webhook](https://www.palantir.com/docs/foundry/action-types/set-up-webhook/)
  - [Trigger schedule build](https://www.palantir.com/docs/foundry/action-types/trigger-schedule-build/)
  - [Configure sections](https://www.palantir.com/docs/foundry/action-types/configure-sections/)
  - [Upload media](https://www.palantir.com/docs/foundry/action-types/upload-media/)
  - [Upload attachments](https://www.palantir.com/docs/foundry/action-types/upload-attachments/)
  - [Scale and property limits](https://www.palantir.com/docs/foundry/action-types/scale-property-limits/)
  - [Inline edits](https://www.palantir.com/docs/foundry/action-types/inline-edits/)
  - [Permissions](https://www.palantir.com/docs/foundry/action-types/permissions/)
  - [Read and write authorizations](https://www.palantir.com/docs/foundry/action-types/read-write-authorizations/)
  - [Consistency and isolation](https://www.palantir.com/docs/foundry/action-types/consistency-guarantees/)
  - [Debug conflict errors](https://www.palantir.com/docs/foundry/action-types/debug-conflict-errors/)
  - [Monitoring](https://www.palantir.com/docs/foundry/action-types/monitoring/)
  - [Undo or revert Actions](https://www.palantir.com/docs/foundry/action-types/action-reverts/)
  - [Branching action types](https://www.palantir.com/docs/foundry/action-types/branching-action-types/)
  - [Action metrics](https://www.palantir.com/docs/foundry/action-types/action-metrics/)
  - [Action log](https://www.palantir.com/docs/foundry/action-types/action-log/)
  - [Add action types to a Marketplace product](https://www.palantir.com/docs/foundry/action-types/marketplace-action-types/)
- **Functions**
  - [Overview](https://www.palantir.com/docs/foundry/functions/overview/)
  - [Feature support by language](https://www.palantir.com/docs/foundry/functions/language-feature-support/)
  - [Getting started](https://www.palantir.com/docs/foundry/functions/getting-started/)
  - [Types reference](https://www.palantir.com/docs/foundry/functions/types-reference/)
  - [Branching functions](https://www.palantir.com/docs/foundry/functions/branching-functions/)
  - [Navigating VS Code](https://www.palantir.com/docs/foundry/functions/navigating-vscode/)
  - **Function management**
    - [Function versioning](https://www.palantir.com/docs/foundry/functions/functions-versioning/)
    - [Manage published functions](https://www.palantir.com/docs/foundry/functions/manage-functions/)
    - [Functions in Marketplace](https://www.palantir.com/docs/foundry/functions/marketplace-functions/)
    - [Function monitoring](https://www.palantir.com/docs/foundry/functions/monitoring/)
    - [Instrumentation and telemetry](https://www.palantir.com/docs/foundry/functions/instrumentation-telemetry/)
    - [Permissions](https://www.palantir.com/docs/foundry/functions/permissions/)
  - **Function consumption**
    - [Use functions in the platform](https://www.palantir.com/docs/foundry/functions/use-functions/)
    - [Function metrics](https://www.palantir.com/docs/foundry/functions/function-metrics/)
    - [Optimize performance](https://www.palantir.com/docs/foundry/functions/optimize-performance/)
    - [Version range dependencies](https://www.palantir.com/docs/foundry/functions/version-range-dependencies-for-functions/)
  - **Language-agnostic features**
    - [Ontology edits](https://www.palantir.com/docs/foundry/functions/edits-overview/)
    - [Publish and call query functions through API gateway](https://www.palantir.com/docs/foundry/functions/query-functions/)
    - [Configure notifications](https://www.palantir.com/docs/foundry/functions/configure-notifications/)
    - [Make API calls from functions](https://www.palantir.com/docs/foundry/functions/api-calls/)
    - [Use platform APIs with the Foundry platform SDK](https://www.palantir.com/docs/foundry/functions/platform-sdk/)
    - [Deploy functions](https://www.palantir.com/docs/foundry/functions/functions-deployed/)
    - [User-facing errors](https://www.palantir.com/docs/foundry/functions/user-facing-error/)
    - [Streaming functions](https://www.palantir.com/docs/foundry/functions/streaming-functions/)
    - [Functions settings](https://www.palantir.com/docs/foundry/functions/functions-settings/)
  - **TypeScript v2**
    - [Getting started](https://www.palantir.com/docs/foundry/functions/typescript-v2-getting-started/)
    - [Local Ontology SDKs](https://www.palantir.com/docs/foundry/functions/local-sdks/)
    - [Migrate from TypeScript v1 to TypeScript v2](https://www.palantir.com/docs/foundry/functions/typescript-v2-migration/)
    - [Ontology edits](https://www.palantir.com/docs/foundry/functions/typescript-v2-ontology-edits/)
    - [Staged writes](https://www.palantir.com/docs/foundry/functions/typescript-v2-staged-writes/)
  - **Python**
    - [Getting started](https://www.palantir.com/docs/foundry/functions/python-getting-started/)
    - [Local Ontology SDKs](https://www.palantir.com/docs/foundry/functions/local-sdks/)
    - [Functions on objects](https://www.palantir.com/docs/foundry/functions/python-functions-on-objects/)
    - [Create a custom aggregation](https://www.palantir.com/docs/foundry/functions/python-functions-create-custom-aggregation/)
    - [Ontology edits](https://www.palantir.com/docs/foundry/functions/python-ontology-edits/)
    - [Staged writes](https://www.palantir.com/docs/foundry/functions/python-staged-writes/)
    - [Use Python functions in Pipeline Builder](https://www.palantir.com/docs/foundry/functions/python-functions-builder/)
    - [Use Python functions in Workshop](https://www.palantir.com/docs/foundry/functions/python-functions-workshop/)
    - [Local development](https://www.palantir.com/docs/foundry/functions/python-functions-local-development/)
  - **TypeScript v1**
    - [Getting started](https://www.palantir.com/docs/foundry/functions/typescript-v1-getting-started/)
    - [Decorators](https://www.palantir.com/docs/foundry/functions/decorators/)
    - [Ontology edits](https://www.palantir.com/docs/foundry/functions/api-ontology-edits/)
    - [Generate unique IDs for new objects](https://www.palantir.com/docs/foundry/functions/edits-generate-id/)
    - [Error types](https://www.palantir.com/docs/foundry/functions/typescript-error-types/)
    - [Handle undefined values](https://www.palantir.com/docs/foundry/functions/undefined-values/)
    - [Debug functions](https://www.palantir.com/docs/foundry/functions/debug/)
    - [Import resources into Code Repositories](https://www.palantir.com/docs/foundry/functions/resource-imports-sidebar/)
    - [Add NPM dependencies](https://www.palantir.com/docs/foundry/functions/add-dependencies/)
    - [Use webhooks](https://www.palantir.com/docs/foundry/functions/webhooks/)
  - **Functions on objects**
    - [Overview](https://www.palantir.com/docs/foundry/functions/functions-on-objects/)
    - [Getting started](https://www.palantir.com/docs/foundry/functions/foo-getting-started/)
    - [Object identifiers](https://www.palantir.com/docs/foundry/functions/object-identifiers/)
    - [Create a custom aggregation (TSv1)](https://www.palantir.com/docs/foundry/functions/create-custom-aggregation/)
    - [Import object, interface, and link types](https://www.palantir.com/docs/foundry/functions/ontology-imports/)
    - [Objects and links (TSv1)](https://www.palantir.com/docs/foundry/functions/api-objects-links/)
    - [Object sets (TSv1)](https://www.palantir.com/docs/foundry/functions/api-object-sets/)
    - [Attachments](https://www.palantir.com/docs/foundry/functions/attachments/)
    - [Media](https://www.palantir.com/docs/foundry/functions/media/)
  - **Models**
    - [Functions on models](https://www.palantir.com/docs/foundry/functions/functions-on-models/)
    - [Function interfaces](https://www.palantir.com/docs/foundry/functions/function-interfaces/)
    - [Language models in TypeScript v2 and Python functions](https://www.palantir.com/docs/foundry/functions/language-models-python-tsv2/)
    - [Language models in TypeScript v1 functions](https://www.palantir.com/docs/foundry/functions/language-models/)
    - [Legacy language models in functions](https://www.palantir.com/docs/foundry/functions/language-models-legacy/)
  - **Aliases**
    - [Custom aliases](https://www.palantir.com/docs/foundry/functions/custom-aliases/)
    - [Model aliases](https://www.palantir.com/docs/foundry/functions/model-aliases/)
    - [Source aliases](https://www.palantir.com/docs/foundry/functions/source-aliases/)
  - **Unit testing (TSv1)**
    - [Getting started](https://www.palantir.com/docs/foundry/functions/unit-test-getting-started/)
    - [Create stub objects](https://www.palantir.com/docs/foundry/functions/unit-test-stub-objects/)
    - [Verify Ontology edits](https://www.palantir.com/docs/foundry/functions/unit-test-ontology-edits/)
    - [Stub object searches and aggregations](https://www.palantir.com/docs/foundry/functions/unit-test-object-searches/)
    - [Mock dates, timestamps, and UUIDs](https://www.palantir.com/docs/foundry/functions/unit-test-dates-timestamps/)
    - [Mock users and groups](https://www.palantir.com/docs/foundry/functions/unit-test-users-groups/)
    - [Debug](https://www.palantir.com/docs/foundry/functions/unit-test-debugging/)

### Domain E: OSDK, Ontology MCP, SuperRepo & Developer Toolchain
Local files: [19-ontology-sdk-overview.md](19-ontology-sdk-overview.md), [extra/08-superrepo-core-concepts-osdk.md](extra/08-superrepo-core-concepts-osdk.md).

- [Overview](https://www.palantir.com/docs/foundry/dev-toolchain/overview/)
- [Release notes ↗](https://www.palantir.com/docs/foundry/announcements/release-notes/?filters=dev-toolchain)

#### Foundry APIs and SDKs
- **Ontology SDK**
  - [Overview](https://www.palantir.com/docs/foundry/ontology-sdk/overview/)
  - **Java**
    - [Java OSDK](https://www.palantir.com/docs/foundry/ontology-sdk/java-osdk/)
  - **Python**
    - [Python OSDK](https://www.palantir.com/docs/foundry/ontology-sdk/python-osdk/)
    - [Python OSDK migration guide](https://www.palantir.com/docs/foundry/ontology-sdk/python-osdk-migration/)
  - **TypeScript**
    - [TypeScript OSDK](https://www.palantir.com/docs/foundry/ontology-sdk/typescript-osdk/)
    - [TypeScript OSDK migration guide](https://www.palantir.com/docs/foundry/ontology-sdk/typescript-osdk-migration/)
    - [Unit testing TypeScript OSDK code](https://www.palantir.com/docs/foundry/ontology-sdk/typescript-osdk-testing/)
    - [Integration testing TypeScript OSDK code](https://www.palantir.com/docs/foundry/ontology-sdk/typescript-osdk-integration-testing/)
    - [Subscribe to Ontology changes with the TypeScript OSDK](https://www.palantir.com/docs/foundry/ontology-sdk/typescript-subscriptions/)
    - [Add an OSDK to a bootstrapped repository](https://www.palantir.com/docs/foundry/ontology-sdk/add-osdk-to-bootstrapped-repository/)
  - [Generate OSDK for other languages](https://www.palantir.com/docs/foundry/ontology-sdk/generate-osdk-for-other-languages/)
  - [Subscribe to Ontology changes via WebSocket](https://www.palantir.com/docs/foundry/ontology-sdk/websocket-subscriptions/)
  - [Unsupported types for OSDK](https://www.palantir.com/docs/foundry/ontology-sdk/unsupported-types/)
- **Ontology MCP**
  - [Overview](https://www.palantir.com/docs/foundry/ontology-mcp/overview/)
  - [Sample architecture](https://www.palantir.com/docs/foundry/ontology-mcp/sample-architecture/)
  - [Getting started](https://www.palantir.com/docs/foundry/ontology-mcp/getting-started/)
  - [Authentication and authorization](https://www.palantir.com/docs/foundry/ontology-mcp/authentication-and-authorization/)
  - [MCP tools and agent configuration](https://www.palantir.com/docs/foundry/ontology-mcp/mcp-tools-and-agent-configuration/)
  - [Debugging with MCP Inspector](https://www.palantir.com/docs/foundry/ontology-mcp/debugging-with-mcp-inspector/)
  - [Example MCP workflows](https://www.palantir.com/docs/foundry/ontology-mcp/example-mcp-workflows/)
- **Palantir MCP**
  - [Overview](https://www.palantir.com/docs/foundry/palantir-mcp/overview/)
  - [Installation](https://www.palantir.com/docs/foundry/palantir-mcp/installation/)
  - [Getting started](https://www.palantir.com/docs/foundry/palantir-mcp/getting-started/)
  - [Example MCP workflows](https://www.palantir.com/docs/foundry/palantir-mcp/example-mcp-workflows/)
  - [Available tools](https://www.palantir.com/docs/foundry/palantir-mcp/available-tools/)
  - [Tool search](https://www.palantir.com/docs/foundry/palantir-mcp/tool-search/)
  - [Security](https://www.palantir.com/docs/foundry/palantir-mcp/security/)
- **FoundryTS**
  - [Overview](https://www.palantir.com/docs/foundry/foundryts/overview/)
  - **API Reference** *(API reference pages omitted; see parent overview)*

#### Custom application building
- **SuperRepo**
  - [Overview](https://www.palantir.com/docs/foundry/superrepo/overview/)
  - [Core concepts](https://www.palantir.com/docs/foundry/superrepo/core-concepts/)
  - **Development**
    - [Create a SuperRepo](https://www.palantir.com/docs/foundry/superrepo/create-a-superrepo/)
    - [Foundry CLI](https://www.palantir.com/docs/foundry/superrepo/foundry-cli/)
  - [Tutorial: Develop with a SuperRepo](https://www.palantir.com/docs/foundry/superrepo/tutorial-develop-with-a-superrepo/)
  - **Deployment**
    - [Prepare for your first deployment](https://www.palantir.com/docs/foundry/superrepo/prepare-first-deploy/)
  - [Advanced workflows](https://www.palantir.com/docs/foundry/superrepo/advanced-workflows/)
  - [Coming in the future](https://www.palantir.com/docs/foundry/superrepo/in-development/)
  - [FAQ](https://www.palantir.com/docs/foundry/superrepo/faq/)
- **Developer Console**
  - [Overview](https://www.palantir.com/docs/foundry/developer-console/overview/)
  - **Core concepts**
    - [Hosting an application on Foundry](https://www.palantir.com/docs/foundry/developer-console/deploy-custom-application-on-foundry/)
    - [Application restrictions](https://www.palantir.com/docs/foundry/developer-console/application-restrictions/)
    - [Permissions](https://www.palantir.com/docs/foundry/developer-console/permissions/)
    - [Ontology MCP](https://www.palantir.com/docs/foundry/developer-console/ontology-mcp/)
    - [Application metrics](https://www.palantir.com/docs/foundry/developer-console/application-metrics/)
    - [Install an application with Marketplace](https://www.palantir.com/docs/foundry/developer-console/marketplace-installation/)
    - [Branching Developer Console applications](https://www.palantir.com/docs/foundry/developer-console/branching-integration/)
    - [Standalone OAuth clients (legacy)](https://www.palantir.com/docs/foundry/developer-console/oauth-clients/)
  - **How-to guides**
    - [Create a new application](https://www.palantir.com/docs/foundry/developer-console/create-application/)
    - [Bootstrap a TypeScript application](https://www.palantir.com/docs/foundry/developer-console/how-to-bootstrapping-typescript/)
    - [Bootstrap a Python application](https://www.palantir.com/docs/foundry/developer-console/how-to-bootstrapping-python/)
    - [Bootstrap a Java application](https://www.palantir.com/docs/foundry/developer-console/how-to-bootstrapping-java/)
    - [Bootstrap a back-end TypeScript application](https://www.palantir.com/docs/foundry/developer-console/how-to-bootstrapping-server-side-typescript/)
    - [Add OSDK to an existing application](https://www.palantir.com/docs/foundry/developer-console/how-to-add-to-existing-typescript/)
    - [Create an offline-capable application with the embedded ontology](https://www.palantir.com/docs/foundry/developer-console/create-embedded-ontology-application/)
    - [Create an application in a different organization](https://www.palantir.com/docs/foundry/developer-console/how-to-create-backend-service-app-different-org/)
    - [Manage Node.js version in a Foundry code repository](https://www.palantir.com/docs/foundry/developer-console/manage-node-version-in-foundry-code-repository/)
- **Pro-code agents**
  - [Overview](https://www.palantir.com/docs/foundry/agents/overview/)
  - [Use cases for pro-code agents](https://www.palantir.com/docs/foundry/agents/use-cases/)
  - **Core concepts**
    - [Scoped permissions for pro-code agents](https://www.palantir.com/docs/foundry/agents/scoped-permissions/)
    - [Pro-code agent templates](https://www.palantir.com/docs/foundry/agents/agent-templates/)
    - [Develop pro-code agents on a global branch](https://www.palantir.com/docs/foundry/agents/branching/)
    - [Connect pro-code agents to external systems](https://www.palantir.com/docs/foundry/agents/sources/)
    - [Publish and call a pro-code agent](https://www.palantir.com/docs/foundry/agents/publish-and-call/)
  - **How-to guides**
    - [Build a pro-code agent in Foundry](https://www.palantir.com/docs/foundry/agents/create-agent/)
    - [Build a pro-code agent with Continue](https://www.palantir.com/docs/foundry/agents/build-agent-continue/)
- **Compute modules**
  - [Overview](https://www.palantir.com/docs/foundry/compute-modules/overview/)
  - [Getting started](https://www.palantir.com/docs/foundry/compute-modules/get-started/)
  - **SDKs**
    - [Python SDK](https://www.palantir.com/docs/foundry/compute-modules/python-sdk/)
    - [Java SDK](https://www.palantir.com/docs/foundry/compute-modules/java-sdk/)
    - [TypeScript SDK](https://www.palantir.com/docs/foundry/compute-modules/typescript-sdk/)
  - **Configuration**
    - [Execution modes](https://www.palantir.com/docs/foundry/compute-modules/execution-modes/)
    - [Containers](https://www.palantir.com/docs/foundry/compute-modules/containers/)
    - [Probes](https://www.palantir.com/docs/foundry/compute-modules/probes/)
    - [Scaling](https://www.palantir.com/docs/foundry/compute-modules/scaling/)
    - [Sources](https://www.palantir.com/docs/foundry/compute-modules/sources/)
    - [Volumes](https://www.palantir.com/docs/foundry/compute-modules/volumes/)
    - [Functions](https://www.palantir.com/docs/foundry/compute-modules/functions/)
  - [OSDK integration](https://www.palantir.com/docs/foundry/compute-modules/osdk-integration/)
  - [Create a custom compute module client (Advanced)](https://www.palantir.com/docs/foundry/compute-modules/advanced-custom-client/)
  - [Debugging](https://www.palantir.com/docs/foundry/compute-modules/debugging/)
  - [Compute module history](https://www.palantir.com/docs/foundry/compute-modules/history/)
  - [Usage and pricing](https://www.palantir.com/docs/foundry/compute-modules/usage/)
- **Custom Endpoints**
  - [Overview](https://www.palantir.com/docs/foundry/custom-endpoints/overview/)
  - [Core concepts](https://www.palantir.com/docs/foundry/custom-endpoints/core-concepts/)
  - [Create an endpoint set](https://www.palantir.com/docs/foundry/custom-endpoints/create-endpoint-set/)
  - [Define custom endpoints](https://www.palantir.com/docs/foundry/custom-endpoints/define-endpoints/)
  - [Publish and deploy an endpoint set](https://www.palantir.com/docs/foundry/custom-endpoints/publish/)
  - [Use custom endpoints in your applications](https://www.palantir.com/docs/foundry/custom-endpoints/use-custom-endpoints/)

#### Developer workspaces
- **Code Workspaces**
  - [Overview](https://www.palantir.com/docs/foundry/code-workspaces/overview/)
  - [Code viewer](https://www.palantir.com/docs/foundry/code-workspaces/code-viewer/)
  - [Getting started](https://www.palantir.com/docs/foundry/code-workspaces/getting-started/)
  - [Interact with data](https://www.palantir.com/docs/foundry/code-workspaces/data/)
  - [Interact with external systems](https://www.palantir.com/docs/foundry/code-workspaces/external-systems/)
  - [Interact with the Ontology](https://www.palantir.com/docs/foundry/code-workspaces/ontology/)
  - [Train and interact with models](https://www.palantir.com/docs/foundry/code-workspaces/training-models/)
  - [JupyterLab®](https://www.palantir.com/docs/foundry/code-workspaces/jupyterlab/)
  - [RStudio® Workbench](https://www.palantir.com/docs/foundry/code-workspaces/rstudio/)
  - [Palantir-provided models](https://www.palantir.com/docs/foundry/code-workspaces/palantir-provided-models/)
  - [Security](https://www.palantir.com/docs/foundry/code-workspaces/security/)
  - [FAQ](https://www.palantir.com/docs/foundry/code-workspaces/code-workspaces-faq/)
  - [Troubleshooting](https://www.palantir.com/docs/foundry/code-workspaces/troubleshooting/)
  - [Compute usage](https://www.palantir.com/docs/foundry/code-workspaces/compute-usage/)
- **VS Code workspaces**
  - [Overview](https://www.palantir.com/docs/foundry/vs-code/overview/)
  - [Choose between local development and VS Code workspaces](https://www.palantir.com/docs/foundry/vs-code/local-vs-workspace-guide/)
  - [Benefits of VS Code workspaces](https://www.palantir.com/docs/foundry/vs-code/benefits/)
  - [Global Branching](https://www.palantir.com/docs/foundry/vs-code/global-branching/)
  - [AI development tools](https://www.palantir.com/docs/foundry/vs-code/ai-development-tools/)
  - [Troubleshooting](https://www.palantir.com/docs/foundry/vs-code/troubleshooting/)
- **Palantir extension for Visual Studio Code**
  - [Overview](https://www.palantir.com/docs/foundry/palantir-extension-for-visual-studio-code/overview/)
  - [Feature list](https://www.palantir.com/docs/foundry/palantir-extension-for-visual-studio-code/extension-features/)
  - [Preview transforms](https://www.palantir.com/docs/foundry/palantir-extension-for-visual-studio-code/transforms-preview/)
  - [Active Preview](https://www.palantir.com/docs/foundry/palantir-extension-for-visual-studio-code/active-preview/)
  - [Debug transforms](https://www.palantir.com/docs/foundry/palantir-extension-for-visual-studio-code/debug-transforms/)
  - [Build transforms](https://www.palantir.com/docs/foundry/palantir-extension-for-visual-studio-code/transforms-build/)
  - [Code-defined input filtering](https://www.palantir.com/docs/foundry/palantir-extension-for-visual-studio-code/code-defined-filtering/)
  - [Transforms type hints](https://www.palantir.com/docs/foundry/palantir-extension-for-visual-studio-code/transforms-type-hints/)
  - [Python libraries](https://www.palantir.com/docs/foundry/palantir-extension-for-visual-studio-code/python-libraries/)
  - [Environment debugger](https://www.palantir.com/docs/foundry/palantir-extension-for-visual-studio-code/environment-debugger/)
  - [Security considerations for local development](https://www.palantir.com/docs/foundry/palantir-extension-for-visual-studio-code/security-considerations/)

#### Functionality
- **Global Branching**
  - [Overview](https://www.palantir.com/docs/foundry/global-branching/overview/)
  - [Core concepts](https://www.palantir.com/docs/foundry/global-branching/core-concepts/)
  - [Integrations](https://www.palantir.com/docs/foundry/global-branching/integrations/)
  - [Branch security](https://www.palantir.com/docs/foundry/global-branching/branch-security/)
  - [Resource protection and approval policies](https://www.palantir.com/docs/foundry/global-branching/resource-protection-and-approval-policies/)
  - **Navigation**
    - [Global Branching application](https://www.palantir.com/docs/foundry/global-branching/application/)
    - [Branch taskbar](https://www.palantir.com/docs/foundry/global-branching/branch-taskbar/)
- **Cross-application interactivity**
  - [Overview](https://www.palantir.com/docs/foundry/cross-app-interactivity/overview/)
  - **App Pairing**
    - [App Pairing widget](https://www.palantir.com/docs/foundry/cross-app-interactivity/app-pairing/)
  - **Drag and drop**
    - [Overview](https://www.palantir.com/docs/foundry/cross-app-interactivity/drag-and-drop-overview/)
    - [Drag and drop between Ontology SDK applications](https://www.palantir.com/docs/foundry/cross-app-interactivity/osdk-drag-and-drop/)
    - [Create a drag-and-drop integration point](https://www.palantir.com/docs/foundry/cross-app-interactivity/tutorial/)
    - [Drag and drop between Foundry and Gotham](https://www.palantir.com/docs/foundry/cross-app-interactivity/enrichment-reference/)
    - [Implement drag and drop between Foundry and Gotham](https://www.palantir.com/docs/foundry/cross-app-interactivity/enrichment-tutorial/)
    - [Design guidelines](https://www.palantir.com/docs/foundry/cross-app-interactivity/design-guidelines/)
  - **Commands**
    - [Overview](https://www.palantir.com/docs/foundry/cross-app-interactivity/commands-overview/)
  - **Media types reference**
    - [Objects](https://www.palantir.com/docs/foundry/cross-app-interactivity/objects/)
    - [Object sets](https://www.palantir.com/docs/foundry/cross-app-interactivity/object-sets/)

### Domain F: AIP, Agent Stack & AIP Evals
Local files: [17-aip-overview.md](17-aip-overview.md), [18-aip-features.md](18-aip-features.md), [extra/09-aip-evals-create-suite.md](extra/09-aip-evals-create-suite.md).

- [Overview](https://www.palantir.com/docs/foundry/aip/overview/)
- [AIP features](https://www.palantir.com/docs/foundry/aip/aip-features/)
- [Get started with AIP](https://www.palantir.com/docs/foundry/aip/getting-started-with-aip/)
- [Best practices for LLM prompt engineering](https://www.palantir.com/docs/foundry/aip/best-practices-prompt-engineering/)
- [Supported LLMs](https://www.palantir.com/docs/foundry/aip/supported-llms/)
- [LLM-provider compatible APIs](https://www.palantir.com/docs/foundry/aip/llm-provider-compatible-apis/)
- [AI ethics and governance](https://www.palantir.com/docs/foundry/aip/ethics-governance/)
- [AIP security and privacy](https://www.palantir.com/docs/foundry/aip/aip-security/)
- [Compute usage with AIP](https://www.palantir.com/docs/foundry/aip/aip-compute-usage/)
- [Ontology and AIP observability](https://www.palantir.com/docs/foundry/aip/aip-observability/)
- **Administration**
  - [Enable AIP features](https://www.palantir.com/docs/foundry/aip/enable-aip-features/)
  - [Control LLM data access with Markings](https://www.palantir.com/docs/foundry/aip/control-llm-data-access-with-markings/)
  - [LLM capacity management](https://www.palantir.com/docs/foundry/aip/llm-capacity-management/)
  - [LLM enrollment rate limits](https://www.palantir.com/docs/foundry/aip/llm-enrollment-rate-limits/)
- **Bring your own model**
  - [Bring your own model to AIP](https://www.palantir.com/docs/foundry/aip/bring-your-own-model/)
  - [Models backed by external sources (REST API)](https://www.palantir.com/docs/foundry/aip/rest-api-backed-models/)
  - [Models backed by compute modules](https://www.palantir.com/docs/foundry/aip/compute-module-backed-models/)
  - [Self-host models with AIP](https://www.palantir.com/docs/foundry/aip/self-host-models/)
  - [Build a proxy or federation layer with AIP](https://www.palantir.com/docs/foundry/aip/build-a-proxy-or-federation-layer/)
  - [Register an LLM using function interfaces [Legacy]](https://www.palantir.com/docs/foundry/aip/chat-completion-function-interface-quickstart/)
  - [Use registered LLM [Legacy]](https://www.palantir.com/docs/foundry/aip/use-registered-llm/)
- [Release notes ↗](https://www.palantir.com/docs/foundry/announcements/release-notes/?filters=aip)

#### Agent Stack
- [Overview](https://www.palantir.com/docs/foundry/aip/agent-stack/)
- **Agent Builder**
  - [Overview](https://www.palantir.com/docs/foundry/agent-builder/overview/)
  - [Core concepts](https://www.palantir.com/docs/foundry/agent-builder/core-concepts/)
  - [Getting started](https://www.palantir.com/docs/foundry/agent-builder/getting-started/)
- **Agent Manager**
  - [Overview](https://www.palantir.com/docs/foundry/agent-manager/overview/)
  - [Investigate a session](https://www.palantir.com/docs/foundry/agent-manager/session-debugging/)
- **Agent SDK**
  - [Overview](https://www.palantir.com/docs/foundry/agent-sdk/overview/)
  - [Getting started](https://www.palantir.com/docs/foundry/agent-sdk/getting-started/)
  - [Customize agents](https://www.palantir.com/docs/foundry/agent-sdk/customize-agent/)
  - [Advanced customization](https://www.palantir.com/docs/foundry/agent-sdk/advanced-customization/)

#### Applications
- **AI FDE**
  - [Overview](https://www.palantir.com/docs/foundry/ai-fde/overview/)
  - [Navigation](https://www.palantir.com/docs/foundry/ai-fde/navigation/)
  - [Modes and capabilities](https://www.palantir.com/docs/foundry/ai-fde/modes-and-capabilities/)
  - [AIP skills](https://www.palantir.com/docs/foundry/ai-fde/aip-skills/)
  - [Admin configuration](https://www.palantir.com/docs/foundry/ai-fde/admin-configuration/)
  - [Pre-fill sessions with URL parameters](https://www.palantir.com/docs/foundry/ai-fde/prefill-sessions/)
  - [Security and governance](https://www.palantir.com/docs/foundry/ai-fde/security-and-governance/)
  - [Best practices](https://www.palantir.com/docs/foundry/ai-fde/best-practices/)
- **AIP Evolve**
  - [Overview](https://www.palantir.com/docs/foundry/aip-evolve/overview/)
- **AIP Analyst**
  - [Overview](https://www.palantir.com/docs/foundry/aip-analyst/overview/)
  - [Capabilities](https://www.palantir.com/docs/foundry/aip-analyst/capabilities/)
  - [Using AIP Analyst](https://www.palantir.com/docs/foundry/aip-analyst/using-aip-analyst/)
  - [Analysis resources](https://www.palantir.com/docs/foundry/aip-analyst/analysis-resources/)
  - [Compute usage](https://www.palantir.com/docs/foundry/aip-analyst/compute-usage/)
  - [Workshop widget](https://www.palantir.com/docs/foundry/aip-analyst/workshop-widget/)
  - [Embed AIP Analyst](https://www.palantir.com/docs/foundry/aip-analyst/embed/)
  - [Admin configuration](https://www.palantir.com/docs/foundry/aip-analyst/admin-configuration/)
- **Boardroom**
  - [Overview](https://www.palantir.com/docs/foundry/boardroom/overview/)
  - [Create a boardroom](https://www.palantir.com/docs/foundry/boardroom/create-a-boardroom/)
  - [Boardroom modes](https://www.palantir.com/docs/foundry/boardroom/modes/)
  - [Configure a boardroom](https://www.palantir.com/docs/foundry/boardroom/configure-a-boardroom/)
  - [Use skills and templates](https://www.palantir.com/docs/foundry/boardroom/skills-and-templates/)
- **AIP Assist**
  - [Overview](https://www.palantir.com/docs/foundry/assist/overview/)
  - [AIP Assist best practices](https://www.palantir.com/docs/foundry/assist/aip-best-practices/)
  - **Power AIP Assist with custom content sources**
    - [Overview](https://www.palantir.com/docs/foundry/assist/aip-assist-custom-docs-overview/)
    - [Register custom content sources](https://www.palantir.com/docs/foundry/assist/aip-assist-registering-content/)
    - [Serve custom content sources to users](https://www.palantir.com/docs/foundry/assist/adding-documentation-to-aip-assist/)
    - [Deploy custom source-backed AIP Chatbots](https://www.palantir.com/docs/foundry/assist/agents-in-aip-assist/)
    - [Custom content source best practices](https://www.palantir.com/docs/foundry/assist/custom-documentation-best-practices/)
  - [AIP Assist application integrations](https://www.palantir.com/docs/foundry/assist/application-integrations/)
  - [Suggested actions in AIP Assist](https://www.palantir.com/docs/foundry/assist/aip-assist-suggested-actions/)
- **AIP Chatbot Studio**
  - [Overview](https://www.palantir.com/docs/foundry/chatbot-studio/overview/)
  - [Core concepts](https://www.palantir.com/docs/foundry/chatbot-studio/core-concepts/)
  - [Getting started](https://www.palantir.com/docs/foundry/chatbot-studio/getting-started/)
  - [Application state](https://www.palantir.com/docs/foundry/chatbot-studio/application-state/)
  - **Retrieval context**
    - [Context types](https://www.palantir.com/docs/foundry/chatbot-studio/retrieval-context/)
    - [Citations](https://www.palantir.com/docs/foundry/chatbot-studio/citations/)
  - **Tools**
    - [Overview](https://www.palantir.com/docs/foundry/chatbot-studio/tools/)
    - [Use commands as tools in AIP Chatbot Studio](https://www.palantir.com/docs/foundry/chatbot-studio/commands-as-tools/)
  - [Chatbots as Functions](https://www.palantir.com/docs/foundry/chatbot-studio/chatbots-as-functions/)
  - [Session logging](https://www.palantir.com/docs/foundry/chatbot-studio/session-logging/)
  - [Distribute AIP Chatbots using Marketplace](https://www.palantir.com/docs/foundry/chatbot-studio/marketplace/)
  - [Use AIP Chatbots through Foundry APIs](https://www.palantir.com/docs/foundry/chatbot-studio/foundry-apis/)
- **AIP Document Intelligence**
  - [Overview](https://www.palantir.com/docs/foundry/document-intelligence/overview/)
  - [Core concepts](https://www.palantir.com/docs/foundry/document-intelligence/core-concepts/)
  - [Deploy extraction strategies to Python transforms](https://www.palantir.com/docs/foundry/document-intelligence/deploy-to-python-transforms/)
  - [Deploy extraction strategies to Python functions](https://www.palantir.com/docs/foundry/document-intelligence/deploy-to-python-functions/)
  - [Document-to-text media transformations](https://www.palantir.com/docs/foundry/document-intelligence/document-to-text/)
- **AIP Evals**
  - [Overview](https://www.palantir.com/docs/foundry/aip-evals/overview/)
  - [Evaluation suites for Logic functions](https://www.palantir.com/docs/foundry/aip-evals/getting-started/)
  - [Create an evaluation suite](https://www.palantir.com/docs/foundry/aip-evals/create-suite/)
  - [Use intermediate parameters to evaluate block output](https://www.palantir.com/docs/foundry/aip-evals/intermediate-parameters/)
  - [Evaluate Ontology edits](https://www.palantir.com/docs/foundry/aip-evals/ontology-edits/)
  - [Run an evaluation suite](https://www.palantir.com/docs/foundry/aip-evals/run-suite/)
  - [Run experiments](https://www.palantir.com/docs/foundry/aip-evals/experiments/)
  - [Write run results to a dataset](https://www.palantir.com/docs/foundry/aip-evals/results-dataset/)
  - [Analyze run results](https://www.palantir.com/docs/foundry/aip-evals/analyze-run-results/)
  - [View results in metrics dashboard](https://www.palantir.com/docs/foundry/aip-evals/metrics-dashboard/)
- **AIP Logic**
  - [Overview](https://www.palantir.com/docs/foundry/logic/overview/)
  - [Core concepts](https://www.palantir.com/docs/foundry/logic/core-concepts/)
  - [Getting started](https://www.palantir.com/docs/foundry/logic/getting-started/)
  - [Blocks](https://www.palantir.com/docs/foundry/logic/blocks/)
  - [Automate AIP Logic](https://www.palantir.com/docs/foundry/logic/aip-logic-integration-automate/)
  - [Staged writes](https://www.palantir.com/docs/foundry/logic/staged-writes/)
  - [Compute usage](https://www.palantir.com/docs/foundry/logic/compute-usage/)
  - [AIP Logic metrics](https://www.palantir.com/docs/foundry/logic/logic-metrics/)
  - [Execution mode settings](https://www.palantir.com/docs/foundry/logic/execution-mode-settings/)
  - [Branching AIP Logic](https://www.palantir.com/docs/foundry/logic/branching-logic/)
  - [FAQ](https://www.palantir.com/docs/foundry/logic/faq/)
- **AIP Model Catalog**
  - [Overview](https://www.palantir.com/docs/foundry/model-catalog/overview/)
  - [Model deprecation](https://www.palantir.com/docs/foundry/model-catalog/model-deprecation/)
- **Realtime audio**
  - [Overview](https://www.palantir.com/docs/foundry/realtime-audio/overview/)
  - [Build a voice-enabled OSDK application](https://www.palantir.com/docs/foundry/realtime-audio/build-a-voice-enabled-osdk-application/)
- **AIP Threads**
  - [Overview](https://www.palantir.com/docs/foundry/threads/overview/)
  - [Getting started](https://www.palantir.com/docs/foundry/threads/getting-started/)

### Domain G: Apollo (Continuous Delivery & Infrastructure Orchestration)
Local file: [extra/10-apollo-plans-and-constraints.md](extra/10-apollo-plans-and-constraints.md).

- [Introduction](https://www.palantir.com/docs/apollo/core/introduction/)
- [Overview](https://www.palantir.com/docs/apollo/core/overview/)
- [How Apollo works](https://www.palantir.com/docs/apollo/core/how-apollo-works/)
- [Supported browsers](https://www.palantir.com/docs/apollo/core/supported-browsers/)
- [What's new](https://www.palantir.com/docs/apollo/core/whats-new/)
- **Core concepts**
  - [Environments](https://www.palantir.com/docs/apollo/core/environments/)
  - [Entities](https://www.palantir.com/docs/apollo/core/entities/)
  - [Products, Releases, and Versions](https://www.palantir.com/docs/apollo/core/products-releases-versions/)
  - [Release Channels](https://www.palantir.com/docs/apollo/core/release-channels/)
  - [Modules](https://www.palantir.com/docs/apollo/core/modules/)
  - [Plans and Constraints](https://www.palantir.com/docs/apollo/core/plans-and-constraints/)
  - [Teams](https://www.palantir.com/docs/apollo/core/teams/)
  - [Spoke Control Plane](https://www.palantir.com/docs/apollo/core/spoke-control-plane/)
  - [Apollo Agents](https://www.palantir.com/docs/apollo/core/agents/)
  - [Liveness and Readiness](https://www.palantir.com/docs/apollo/core/liveness-and-readiness/)
- **Security**
  - [Authentication](https://www.palantir.com/docs/apollo/core/authentication/)
  - [Authorization](https://www.palantir.com/docs/apollo/core/authorization/)
- **Best practices**
  - [Publishing versioned Helm charts](https://www.palantir.com/docs/apollo/core/publishing-versioned-helm-charts/)
  - [Helm rollout strategies and timeouts](https://www.palantir.com/docs/apollo/core/helm-rollouts/)
  - [Troubleshooting in Kubernetes clusters](https://www.palantir.com/docs/apollo/core/troubleshooting-in-cluster/)

#### Workflows
- **Managing Teams**
  - [Teams](https://www.palantir.com/docs/apollo/managing-teams/overview/)
  - [Create a new team](https://www.palantir.com/docs/apollo/managing-teams/create-new-team/)
  - [View or edit existing teams](https://www.palantir.com/docs/apollo/managing-teams/view-edit-existing-teams/)
  - [Team contacts](https://www.palantir.com/docs/apollo/managing-teams/team-contacts/)
- **Managing Environments**
  - [Overview](https://www.palantir.com/docs/apollo/managing-environments/overview/)
  - [Spoke Environment prerequisites](https://www.palantir.com/docs/apollo/managing-environments/spoke-environment-prerequisites/)
  - [Create and connect a new Apollo Environment](https://www.palantir.com/docs/apollo/managing-environments/connect-new-environment/)
  - [Editing Environment management settings](https://www.palantir.com/docs/apollo/managing-environments/editing-environment-management-settings/)
  - [Configure Environment settings](https://www.palantir.com/docs/apollo/managing-environments/environment-settings/)
  - [Configure Environment connection settings](https://www.palantir.com/docs/apollo/managing-environments/environment-connection-settings/)
  - [Configure Environment edit source](https://www.palantir.com/docs/apollo/managing-environments/environment-edit-source/)
  - [Create maintenance window overrides](https://www.palantir.com/docs/apollo/managing-environments/create-maintenance-window-overrides/)
  - [Suppression windows and canceling Plans](https://www.palantir.com/docs/apollo/managing-environments/suppression-windows-and-cancelling-plans/)
  - [Environment Config](https://www.palantir.com/docs/apollo/managing-environments/environment-config/)
  - [Deleting an Environment](https://www.palantir.com/docs/apollo/managing-environments/delete-environment/)
  - [Best practices for deploying software to new Environments](https://www.palantir.com/docs/apollo/managing-environments/best-practices/)
- **Managing Products**
  - [Overview](https://www.palantir.com/docs/apollo/managing-products/overview/)
  - [Create a new Product](https://www.palantir.com/docs/apollo/managing-products/create-a-new-product/)
  - [Creating Helm chart Releases](https://www.palantir.com/docs/apollo/managing-products/publishing-helm-charts/)
  - [Tracking Product Releases](https://www.palantir.com/docs/apollo/managing-products/tracking-product-releases/)
  - [Product maintenance windows](https://www.palantir.com/docs/apollo/managing-products/product-maintenance-window/)
  - [Ramped rollouts](https://www.palantir.com/docs/apollo/managing-products/ramped-rollouts/)
  - [Edit Product display metadata](https://www.palantir.com/docs/apollo/managing-products/product-display-metadata/)
  - [Deleting Products and Releases](https://www.palantir.com/docs/apollo/managing-products/delete-product-and-product-release/)
- **Managing Changes**
  - [Overview](https://www.palantir.com/docs/apollo/managing-changes/overview/)
  - [Change Requests](https://www.palantir.com/docs/apollo/managing-changes/change-requests/)
  - [Change Types](https://www.palantir.com/docs/apollo/managing-changes/change-types/)
  - [Required Approvers](https://www.palantir.com/docs/apollo/managing-changes/required-approvers/)
- **Managing Entities**
  - [Overview](https://www.palantir.com/docs/apollo/managing-entities/overview/)
  - [Adding and Managing Entities](https://www.palantir.com/docs/apollo/managing-entities/add-and-edit-entities/)
  - [Uninstalling and unmanaging Entities](https://www.palantir.com/docs/apollo/managing-entities/uninstalling-and-unmanaging-entities/)
  - [Reporting Entities](https://www.palantir.com/docs/apollo/managing-entities/report-entities/)
  - [Setting config overrides](https://www.palantir.com/docs/apollo/managing-entities/set-config-overrides/)
  - [Stopping and Starting Entities](https://www.palantir.com/docs/apollo/managing-entities/stopping-and-starting-entities/)
  - [Issuing commands](https://www.palantir.com/docs/apollo/managing-entities/user-issued-commands/)
  - [Prevent Product Release upgrades for an Entity](https://www.palantir.com/docs/apollo/managing-entities/prevent-product-release-upgrades-for-an-entity/)
- **Managing Kubernetes namespaces**
  - [Overview](https://www.palantir.com/docs/apollo/managing-k8s-namespaces/overview/)
  - [Create and delete a Kubernetes namespace](https://www.palantir.com/docs/apollo/managing-k8s-namespaces/create-delete-k8s-namespace/)
  - [Install an Entity in a Kubernetes namespace](https://www.palantir.com/docs/apollo/managing-k8s-namespaces/install-entity-in-k8s-namespace/)
- **Managing Labels**
  - [Overview](https://www.palantir.com/docs/apollo/managing-labels/overview/)
  - [Create labels](https://www.palantir.com/docs/apollo/managing-labels/create-labels/)
  - [Entity labels](https://www.palantir.com/docs/apollo/managing-labels/entity-labels/)
  - [Environment labels](https://www.palantir.com/docs/apollo/managing-labels/environment-labels/)
  - [Product Release labels](https://www.palantir.com/docs/apollo/managing-labels/product-release-labels/)
  - [Team labels](https://www.palantir.com/docs/apollo/managing-labels/team-labels/)
- **Managing Modules**
  - [Overview](https://www.palantir.com/docs/apollo/managing-modules/overview/)
  - [Create, edit, and delete a Module](https://www.palantir.com/docs/apollo/managing-modules/create-module/)
  - [Install a Module](https://www.palantir.com/docs/apollo/managing-modules/install-module/)
  - [Update a Module installation](https://www.palantir.com/docs/apollo/managing-modules/update-module-installation/)
  - [Composite Modules](https://www.palantir.com/docs/apollo/managing-modules/composite-modules/)
  - [Store Module definitions in Git repositories](https://www.palantir.com/docs/apollo/managing-modules/git-module/)
- **Managing Secrets**
  - [Overview](https://www.palantir.com/docs/apollo/managing-secrets/overview/)
  - [Add, edit, and delete secrets](https://www.palantir.com/docs/apollo/managing-secrets/add-edit-delete-secrets/)
  - [Reference and use secrets](https://www.palantir.com/docs/apollo/managing-secrets/reference-and-use-secrets/)
- **Managing Release Channels**
  - [Overview](https://www.palantir.com/docs/apollo/managing-release-channels/overview/)
  - [Create a custom Release Channel](https://www.palantir.com/docs/apollo/managing-release-channels/create-custom-release-channel/)
  - [Configure a Release promotion pipeline](https://www.palantir.com/docs/apollo/managing-release-channels/configure-promotion-pipeline/)
  - [Manual promotion](https://www.palantir.com/docs/apollo/managing-release-channels/manual-promotion/)
- **Recalling Releases**
  - [Overview](https://www.palantir.com/docs/apollo/recalling-releases/overview/)
  - [Issue, edit, and revert a recall](https://www.palantir.com/docs/apollo/recalling-releases/recall-release/)
  - [Recall ranges](https://www.palantir.com/docs/apollo/recalling-releases/recall-ranges/)
  - [Roll-off strategies](https://www.palantir.com/docs/apollo/recalling-releases/roll-off-strategies/)
- **Managing Vulnerabilities**
  - [Overview](https://www.palantir.com/docs/apollo/managing-vulnerabilities/overview/)
  - [Vulnerability scanning](https://www.palantir.com/docs/apollo/managing-vulnerabilities/vulnerability-scanning/)
  - [Vulnerability suppressions](https://www.palantir.com/docs/apollo/managing-vulnerabilities/vulnerability-suppressions/)
  - [Package-based suppressions](https://www.palantir.com/docs/apollo/managing-vulnerabilities/package-based-suppressions/)
  - [Add security information to promotion evaluation](https://www.palantir.com/docs/apollo/managing-vulnerabilities/promotion-evaluation-security/)
  - [Remediating vulnerabilities](https://www.palantir.com/docs/apollo/managing-vulnerabilities/remediating-vulnerabilities/)
  - [Upgrade Entities to CVE-recalled Releases](https://www.palantir.com/docs/apollo/managing-vulnerabilities/cve-recalled-releases-upgrades/)
  - [Base image vulnerability management](https://www.palantir.com/docs/apollo/managing-vulnerabilities/base-image-vulnerability-management/)
- **Managing Artifact Registries**
  - [Overview](https://www.palantir.com/docs/apollo/managing-artifact-registries/overview/)
  - [Create a new Artifact Registry](https://www.palantir.com/docs/apollo/managing-artifact-registries/create-artifact-registry/)
  - [Assign an Artifact Registry to an Environment](https://www.palantir.com/docs/apollo/managing-artifact-registries/assign-artifact-registry/)
  - [Mirrored Artifact Registries](https://www.palantir.com/docs/apollo/managing-artifact-registries/mirrored-artifact-registries/)
- **Managing Notifications**
  - [Notifications](https://www.palantir.com/docs/apollo/managing-notifications/overview/)
  - [User notifications](https://www.palantir.com/docs/apollo/managing-notifications/user-notifications/)
  - [Team notifications](https://www.palantir.com/docs/apollo/managing-notifications/team-notifications/)
- **Export and Import**
  - [Export and Import](https://www.palantir.com/docs/apollo/export-import/overview/)
  - **Export Pipelines**
    - [Create and modify an export pipeline](https://www.palantir.com/docs/apollo/export-import/create-pipeline/)
    - [Data selection rules](https://www.palantir.com/docs/apollo/export-import/data-selection-rules/)
    - [Resource selection](https://www.palantir.com/docs/apollo/export-import/resource-selection/)
    - [Label requirements](https://www.palantir.com/docs/apollo/export-import/export-label-requirements/)
    - [Checkpoint Bundles](https://www.palantir.com/docs/apollo/export-import/checkpoint-bundle/)
    - [Bundle chunking](https://www.palantir.com/docs/apollo/export-import/bundle-chunking/)
    - [Bundle layer deduplication](https://www.palantir.com/docs/apollo/export-import/bundle-layer-deduplication/)
    - [Bundle preview](https://www.palantir.com/docs/apollo/export-import/bundle-preview/)
    - [Target Hub versions](https://www.palantir.com/docs/apollo/export-import/target-hub-versions/)
  - [Create and export a Bundle](https://www.palantir.com/docs/apollo/export-import/create-export-bundle/)
  - [Import a Bundle](https://www.palantir.com/docs/apollo/export-import/import-bundle/)
  - [Guidelines for exporting and importing data](https://www.palantir.com/docs/apollo/export-import/guidelines-for-export-and-import/)
  - [Exporting Environments](https://www.palantir.com/docs/apollo/export-import/exporting-environments/)
  - [Bundle security](https://www.palantir.com/docs/apollo/export-import/bundle-security/)
  - [Apollo CLI commands for Bundles](https://www.palantir.com/docs/apollo/export-import/apollo-cli-for-bundle/)
  - [Change requests on Environment import](https://www.palantir.com/docs/apollo/export-import/change-requests-on-environment-import/)
- **Debugging**
  - [Terminal](https://www.palantir.com/docs/apollo/debugging/terminal/)
  - [Terminal profiles](https://www.palantir.com/docs/apollo/debugging/terminal-profiles/)
  - [Just-in-time access](https://www.palantir.com/docs/apollo/debugging/jit-access/)

#### Walkthroughs
- [Publish to Apollo from CI](https://www.palantir.com/docs/apollo/core/ci-publish-setup/)
- [Connect a Spoke Environment](https://www.palantir.com/docs/apollo/core/connect-spoke/)
- [Set up a local Kubernetes cluster](https://www.palantir.com/docs/apollo/core/set-up-local-kubernetes-cluster/)

### Domain H: Ontology-Aware Applications (Summary)
From `ontology` sidebar under *Applications*:

- **Object Explorer** — [Overview](https://www.palantir.com/docs/foundry/object-explorer/overview/) *(UI/vertical subpages omitted; see live sidebar)*
- **Object Monitors [Sunset]** — [Overview](https://www.palantir.com/docs/foundry/object-monitors/overview/) *(UI/vertical subpages omitted; see live sidebar)*
- **Object Views** — [Overview](https://www.palantir.com/docs/foundry/object-views/overview/) *(UI/vertical subpages omitted; see live sidebar)*
- **Ontology Manager**
  - [Overview](https://www.palantir.com/docs/foundry/ontology-manager/overview/)
  - [Navigation](https://www.palantir.com/docs/foundry/ontology-manager/navigation/)
  - [Viewing usage](https://www.palantir.com/docs/foundry/ontology-manager/view-usage/)
  - [Migrate to project-based permissions](https://www.palantir.com/docs/foundry/ontology-manager/migrate-to-project-based-permissions/)
  - [Ontology roles migration [Legacy]](https://www.palantir.com/docs/foundry/ontology-manager/ontology-roles-migration/)
  - **Change management**
    - [Save changes to the Ontology](https://www.palantir.com/docs/foundry/ontology-manager/save-changes/)
    - [Review and restore changes](https://www.palantir.com/docs/foundry/ontology-manager/restore-changes/)
  - [Export, edit, and import an Ontology](https://www.palantir.com/docs/foundry/ontology-manager/export-import/)
  - [Ontology cleanup](https://www.palantir.com/docs/foundry/ontology-manager/cleanup/)
- **Vertex** — [Overview](https://www.palantir.com/docs/foundry/vertex/overview/) *(UI/vertical subpages omitted; see live sidebar)*
- **Machinery**
  - [Overview](https://www.palantir.com/docs/foundry/machinery/overview/)
  - [Core concepts](https://www.palantir.com/docs/foundry/machinery/core-concepts/)
  - [Draw a graph](https://www.palantir.com/docs/foundry/machinery/draw-a-graph/)
  - [Connect data to Machinery](https://www.palantir.com/docs/foundry/machinery/connect-data/)
  - [Process mining](https://www.palantir.com/docs/foundry/machinery/process-mining/)
  - [Analyze and monitor a process](https://www.palantir.com/docs/foundry/machinery/analyze-and-monitor/)
- **Foundry Rules** — [Overview](https://www.palantir.com/docs/foundry/foundry-rules/overview/) *(UI/vertical subpages omitted; see live sidebar)*
- **Map** — [Overview](https://www.palantir.com/docs/foundry/map/overview/) *(UI/vertical subpages omitted; see live sidebar)*
- **Vulcan**
  - [Overview](https://www.palantir.com/docs/foundry/vulcan/overview/)
  - [Tools](https://www.palantir.com/docs/foundry/vulcan/tool-overview/)
  - [Schema reference](https://www.palantir.com/docs/foundry/vulcan/schema-reference/)
  - [Embed Vulcan in a Workshop module](https://www.palantir.com/docs/foundry/vulcan/widget/)
- **Dynamic Scheduling** — [Overview](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-overview/) *(UI/vertical subpages omitted; see live sidebar)*
