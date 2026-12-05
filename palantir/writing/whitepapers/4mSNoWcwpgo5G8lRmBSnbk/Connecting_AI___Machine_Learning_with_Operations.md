---
title: "Connecting AI and Machine Learning with Operations"
source_url: "https://www.palantir.com/assets/xrfr7uokpv1b/4mSNoWcwpgo5G8lRmBSnbk/2d33af8f6c717377197aae56d683f82d/Connecting_AI___Machine_Learning_with_Operations.pdf"
publisher: "Palantir (palantir.com)"
kind: "whitepaper"
date_published: "not shown in the document"
date_copied: "2026-12-05"
content_type: "application/pdf -> pdftotext -layout"
raw_sha256: "e46d7e7901de6bae93bbaee463aa40c0fa368e456825715796c49436a2c8d746"
extractor: "pdftotext version 24.02.0 -layout; pages split at form feeds and marked <!-- page N -->; white space at line ends dropped"
authenticity: "host www.palantir.com/assets/xrfr7uokpv1b (Palantir Contentful space)"
use_restriction: "Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data contained herein is notional."
notes: "pdfinfo Title: Connecting AI and Machine Learning with Operations _v4; CreationDate: Thu Apr 7 09:22:14 2022 UTC; ModDate: Thu May 26 12:57:00 2022 UTC; Pages: 16."
---
# Connecting AI and Machine Learning with Operations

<!-- page 1 -->

                                                                                                                             ↳ 2022




Connecting AI
and Machine
Learning with
Operations




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this
document is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data
contained herein is notional.

<!-- page 2 -->

The Operational Connectivity Gap
Organizations are looking to leverage artificial intelligence (AI)
and machine learning (ML) to accelerate and improve decision-
making. But the reality of operationalizing AI/ML is complex, and
the typical return on investment rarely lives up to expectations.

While organizations have embraced myriad
technologies to build tailored AI/ML, the journey from
development sandbox to impactful operational tool
for users remains precarious – often replete with
disconnected systems, data, and teams.

Many organizations lack the overarching framework to ensure
that data, AI/ML models, and organizational capital can be
captured and used across current and future use cases —
resulting in fragmentation. One-off AI/ML models are developed
to address a specific business need via a point-solution, but
rarely operationalized for broader or more sustainable
consumption across the organization and its processes.
Operationalizing AI/ML is difficult without a solution that
provides: a trustworthy data foundation, full-fidelity feedback
loops between consumers and model builders, safe
mechanisms for writing back to source systems, shared security
and lineage frameworks spanning data, analytics, operational
teams – and much more. These discrete capabilities additionally
need to scale and interoperate with existing technology
investments.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this
document is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data
contained herein is notional.                                                                                                2

<!-- page 3 -->

Foundry Enables Operational
Connectivity for AI/ML
Foundry is a highly interoperable platform that connects the
organization’s data, analytics, and operations teams, along with
their respective software systems. A key facilitator of this
connectivity is the Foundry Ontology — a common foundation
for data, logic, and models, specific to the organization.

The Ontology goes beyond business objects and relationships,
capturing advanced data semantics (spatial, relational,
temporal), “actions” (capturing complex chains of write-
operations and system integrations), and granular permissions —
all exposed via both UIs and secure APIs. An Ontology is quick to
bootstrap, and typically grows over time with new use cases,
capturing new data sources, objects, relationships, interactions,
and processes.

For data science and AI/ML teams, this enables collaboration
with business and operational teams on a shared substrate.
Models — and their features — can be bound directly to the
primitives and processes that drive the business; they can then
be governed, released, and injected directly into core
applications and systems — without additional adaptors or glue-
code — and served in-platform (batch, streaming, or query-
driven) or externally. As operators, business processes, and
systems make decisions and take action, they write back into
the Ontology, providing unprecedented feedback loops to model
monitoring, evaluation, re-training, and MLOps.

For business partners, Foundry enables quick iteration towards
outcomes. The Ontology and other best-in-class tooling make it
easy to get started and deliver AI/ML-enabled operational
outcomes — whether through new applications or
augmentations to existing systems. Subsequent use cases can
leverage an ever-increasing set of data, model assets, and inter-
operations throughout the enterprise, decreasing time-to-value
for new projects.



Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document
is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data contained
herein is notional.                                                                                                                 3

<!-- page 4 -->

Action-   OPERATIONAL USERS                                                   BUSINESS ANALYSTS                                       SYSTEMS OF ACTION
centric                                                                                                                               RESOURCE PLANNING              OTIF DELIVERIES


Workflows

                                                                                                                                      CAPACITY PLANNER               RESOURCE PLANNING




                       User Decision Capture                                     Live Scenario Evaluation                              Real-Time Decision Sync



Objects,
Relations,                                                     Predicts                                                 Fills

Actions
                             F O R EC A ST                                                                                                    TR A
                                                                                         I N VE N TO R Y                                                  N S A CT I O N


                                                                                             Supplies

                                  Operates                                Manufactures
                                                                                                                                                             Delivers
                                                SM                                                                                STO R E
                                                     A RT F A CTO R Y

                                                       Assembles                                                                  Delivers

         AS
              S E M BLY L I N E                                                            P R O D U CT                                                                                TR U C K




                                             Bi-Directional Data Sync                                              Bi-Directional Model Sync



Data [+]                                         DATA TEAMS                                                         ANALYTICS TEAMS
Models



                                      DATA                                                                    ML/AI                LP                     STATISTICAL
                                                     PLATFORMS             ERP
                                     LAKES                                                                  MODELING            MODELING                   TOOLING




                                      IOT               CRM             GEOSPATIAL                            RISK              PROPENSITY                   MORE
                                                                                                             MODELS               MODELS                      ...




                                                                                                                                                  Fig. Foundry’s closed-
                                                                                                                                                  loop architecture
                                                                                                                                                  connects data, analytics,
                                                                                                                                                  and operations and
                                                                                                                                                  powers enterprise-wide
                                                                                                                                                  decision making




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this
document is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data
contained herein is notional.                                                                                                                                                                     4

<!-- page 5 -->

A Three-Step Framework for
Connecting AI/ML to Operations
with Palantir Foundry

   01

   Integrate your existing data assets and models with Foundry's
   tooling for building, evaluating, managing, and deploying models

   Leverage automated software-defined integrations, with lineage from data to
   decision, to rapidly connect data and models outside of Foundry. Augmenting
   and amplifying existing data and model investments in hours, not months.




   02

   Bind models to the Ontology and deploy them to frontline users

   Move your models out of the lab and onto the frontlines of the organization,
   enabling technical and non-technical users alike to interact with model levers,
   test "what-if" scenarios, run large scale simulations, and make decisions
   through entirely customizable user-facing applications.




   03

   Close the loop with operators and write back decisions to source
   systems with complete lineage and auditability → enable
   continuous learning

   Continuously improve models, through the rich operational feedback
   generated by end user decisions and validation. Orchestrate granular feedback
   to existing enterprise systems, including source systems and systems of action.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this
document is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data
contained herein is notional.                                                                                                5

<!-- page 6 -->

                                                                                                                             ↳ CASE STUDY




The following sections use a notional enterprise (“Titan
Logistics”, operator of a multimodal logistic network) to illustrate
how a team of data scientists can begin operationalizing their
models through the Foundry platform. The preventative
maintenance workflow described is a synthesis of many real-
world implementations that Foundry has enabled – across
shipping and logistics, energy, heavy manufacturing, aerospace,
mining, medical manufacturing, defense, and
telecommunications.




“Titan Logistics” → Case Study
Closing the Loop
The data science team at Titan Logistics has historically used a
collection of industry-standard tools (e.g., AWS SageMaker,
DataRobot) for creating their AI/ML models. The team has built
fault detection models that leverage the latest techniques from
industry and academia. Each day, their business counterparts
exported spreadsheets of model outputs for maintenance
engineers. Engineers would then review recommendations in
conjunction with context from other applications — a time-
consuming and error-prone process — before committing
decisions to a legacy scheduling system. On the frontlines of the
business, the engineers then need to cross-check the modeling
outputs with various maintenance schedules, and often perform
ad-hoc analysis based on their real-world experience. Moreover,
the models often bake in stale historical assumptions, requiring
the engineers to manually correct the same discrepancies every
time the data science team delivers a fresh set of outputs.

For the data science team, developing models is also a fairly
manual process – involving the collation of insights from various
data extracts and the need to perform ad-hoc experiments.
While the team had been able to use raw datasets to create a
performant model, they still faced friction and limitations
around:



Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this
document is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data
contained herein is notional.                                                                                                          6

<!-- page 7 -->

                                                                                                                                          ↳ CASE STUDY




   •      Manual data curation and feature engineering

   •      Limited flexibility of models to handle new parts/
          equipment

   •      No connectivity between different analytics silos (model
          chaining, large scale simulation, etc.)

   •      Absence of user-facing application for operator interaction

   •      Lack of broader operational context to support accurate
          decision making at the operational level

   •      No write-back — not improving models from user insights

Fortunately, Titan has just deployed Foundry – unlocking the
ability to effectively address these shortcomings and streamline                                                             Fig. Titan’s systems and
the operationalization of the models. We'll examine each step on                                                             interactions across the
the journey, ultimately concluding with the impact on Titan                                                                  model lifecycle

Logistics’ operations.




       → External Data & Tooling

       → Foundry Tooling & Processes

Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this
document is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data
contained herein is notional.                                                                                                                           7

<!-- page 8 -->

                                                                                                                                           ↳ CASE STUDY




01

Integrate existing data assets and models
with Foundry's tooling for building,
evaluating, managing, and deploying models
Data Integration

The team's first step is to connect Foundry to various data
sources, building fully-automated data synchronization                                                                       Via a suite of native
pipelines from thousands of sensors and legacy data systems                                                                  connectors and
(e.g., ERP, MES, geospatial, sensor data, imagery, semi-                                                                     automation, Foundry

structured sources) into the Foundry Ontology. They set up                                                                   enables bi-directional
                                                                                                                             connection to
granular permission structures for robust security control and
                                                                                                                             operational and
data health checks to enforce data quality as part of this                                                                   transactional systems
process.                                                                                                                     (e.g. ERP, CRM, MES,
                                                                                                                             Asset Config, Edge),
For preventative maintenance, Titan maintenance engineers                                                                    allowing decisions
need to inform decision-making within each team at the facility                                                              made in Foundry to
continuously. This cadence requires the integration of data                                                                  propagate holistically

points from siloed teams and systems (e.g., live triage status,                                                              throughout the data
                                                                                                                             landscape.
equipment cost, current schedule status). By combining all of
the relevant data sources into the Foundry Ontology, data
scientists can craft models that reflect the complexity of the
engineers’ daily environment – and easily incorporate new data
sources as they become available or salient.

Through version datasets and the Foundry Ontology (complete
with security, lineage, and data health), the data science team
now has a data management layer (i.e., feature store) for
machine learning that allows discovery of features and efficient
creation of machine learning pipelines.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this
document is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data
contained herein is notional.                                                                                                                         8

<!-- page 9 -->

                                                                                                                                             ↳ CASE STUDY




Model Integration
                                                                                                                             Foundry also offers a
As a next step, the Titan data scientists utilize Foundry’s out-of-
                                                                                                                             suite of interoperable
the-box integrations to quickly connect to AWS SageMaker and                                                                 connectors that let you
other ML-managed services. The Foundry Ontology provides a                                                                   bring your models into
rich data integration layer for these model building services                                                                Foundry. The
                                                                                                                             integration can be via
during model creation, allowing for a streamlined development
                                                                                                                             native platform
lifecycle. Once models have been created and packaged (e.g., as
                                                                                                                             integrations (AWS
live endpoints or as containers), Foundry provides a range of                                                                Sagemaker ↗, Azure
operational AI and ML capabilities intended to complement                                                                    ML, DataRobot ↗,
model building:                                                                                                              Databricks, etc.) or by
                                                                                                                             importing your model
   •      Full versioning, branching, reproducibility, security, and                                                         artifact directly into
          lineage for integrated models                                                                                      Foundry (as code,
                                                                                                                             libraries, or trained
   •      Multiple applications for cross-functional collaboration                                                           models). Support for all
          with data and operations teams                                                                                     major open-source
                                                                                                                             frameworks such as
   •      Foundry Model Management framework, which provides a                                                               PyTorch, TensorFlow,
          gateway for context, relevant data sources, metadata,                                                              and SKLearn and
                                                                                                                             interoperability
          upfront and ongoing evaluation of model candidates, and
                                                                                                                             standards (ONNX)
          connection to the Ontology                                                                                         make this seamless.

   •      Collective awareness of production environments,
          individual model health, and granular feedback-driven
          metrics – enabling rich and structured iteration

The extensive support for versioning and branching of data and                                                               Regardless of your
models enabled their data scientists to quickly pivot from a                                                                 model creation story,

data-centric (model fixed with iterations focused on improving                                                               Foundry allows you to
                                                                                                                             expose consistent
data) to model-centric (data fixed with iterations focused on
                                                                                                                             semantics and
enhancing the model) throughout development. The ability to                                                                  standardized inference
pivot in both dimensions quickly accelerates analytic                                                                        methods, making them
improvements while maintaining engineering rigor throughout                                                                  easily consumable by
experimentation.                                                                                                             other users, pipelines,
                                                                                                                             and operational
Additionally, the Titan team was able to build new analytics to                                                              applications.
complement models integrated from third-party sources
through Foundry’s end-to-end model development capabilities.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this
document is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data
contained herein is notional.                                                                                                                           9

<!-- page 10 -->

                                                                                                                                    ↳ CASE STUDY




02

Bind models to the Ontology and deploy
models to frontline users
Bind Models to the Ontology

With the Foundry Ontology now providing rich data to model
builders and model iteration across various model-building
tools, Titan’s data scientists are ready to operationalize their
models with frontline users. This is known as “Ontology binding”
within Foundry. which links a given model — whether developed
within Foundry or externally — to specific elements within the
Ontology.

In this case, the preventative maintenance model is linked with
various attributes on the Plant, Factory, Inventory, Supplier, Part,
and Customer objects. Whenever the model is called from an
operational application, it will feed inputs from these Ontology
attributes. Whenever the model returns a set of values, they will
be mapped accordingly back onto specified attributes within the
Ontology. This creates a type system for models in the same way
that type systems are instrumental to data systems and
programming languages.

With the relevant models now bound to the Foundry Ontology, all
teams within Titan Logistics — whether analytical, data-oriented,
or business-oriented — can leverage models in a consistent,
governed fashion. It’s no longer the burden of the application
builder to figure out how to stitch the model into user-facing
workflows. Models can be invoked through their Ontology
bindings; across hundreds of applications in a consistent
fashion.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document
is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data contained
herein is notional.                                                                                                                           10

<!-- page 11 -->

                                                                                                                                             ↳ CASE STUDY




Use Ontology to Build Workflows and Operational
Applications

Building on the Ontology means Titan Logistics has access to a
rich set of building blocks for quickly assembling workflows and                                                             A Scenario enables the
read-write operational applications (versus simple read-only                                                                 creation and
dashboards). These include the semantic primitives (Objects,                                                                 comparison of "what-if"

Relations) and kinetic primitives (Actions, Functions, Models)                                                               analyses. They’re "forks"
                                                                                                                             or "branches" of the
designed to be woven together for frontline users. In Titan’s case,
                                                                                                                             data in your Ontology
their IT teams developed a dynamic, real-time application within                                                             generated by applying
weeks – leveraging one of Foundry’s no/low-code application                                                                  one or more Actions
building frameworks – and rolled it to maintenance engineers                                                                 and evaluating a set of
within days. This application baked in the data integrations set                                                             models.

up in the first phase, along with models from the data science
team - leveraging the fact that those models had already been
“bound” to the Ontology – and therefore required no manual
configuration to inject into application contexts.
                                                                                                                             Vertex is a system
Maintenance engineers (and other end users) can now access                                                                   modeling and
the full range of enterprise-governed data and models via                                                                    simulation platform
                                                                                                                             that provides a visual
intuitive applications, which require no data science or technical
                                                                                                                             interface to investigate
background. Critically, they can test different maintenance
                                                                                                                             interactions between
strategies in near real-time, e.g., including different usage                                                                entities, processes, and
assumptions for essential parts’ failure risk (time on flight or rail,                                                       the resulting flow of
temperature, pressure) and explore full-fidelity "what-if"                                                                   resources across the

analyses dynamically through out-of-the-box Foundry                                                                          digital twin of your
                                                                                                                             organization.
capabilities – such as Scenarios and Vertex.




                                                                                                                             Fig. Example
                                                                                                                             application interface
                                                                                                                             that can be built with
                                                                                                                             no code tooling on top
                                                                                                                             of models




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this
document is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data
contained herein is notional.                                                                                                                            11

<!-- page 12 -->

                                                                                                                             ↳ CASE STUDY




The maintenance engineers can combine subject matter
expertise with contextual data (from the Ontology), model
automation, and processing speed. This fusion of human and
machine empowers them to make more informed trade-offs
between preventative part change and failure risk by having all
information pertaining to data and models within a single
interface.

Titan's maintenance engineers also defined and implemented
automatic alerting from live data to monitor failures across
thousands of sensors. They used point-and-click tools to define
business logic on top of data feeds — generating alerts when the
risk became critical on specific parts. Foundry’s tooling allows
for patterns of interest to be visually identified, analyzed with
low-code AutoML capabilities, and then exported to Jupyter-
style notebooks for rich collaboration between the operational
and data science teams.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this
document is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data
contained herein is notional.                                                                                                          12

<!-- page 13 -->

                                                                                                                                                  ↳ CASE STUDY




03

Close the loop with operators and write
back decisions to source systems with
complete lineage and auditability → enable
continuous learning
Capture Decisions

Titan’s engineers are now wielding the Ontology through their
intuitive applications to identify the optimal schedules for                                                                        This extensible
various types of maintenance. Closing the loop would not be                                                                         orchestration paradigm
possible without a shared foundation, that surfaced the most                                                                        enables Foundry to

relevant, up-to-date, and contextualized information. Critically,                                                                   serve as connective
                                                                                                                                    tissue, linking
as engineers make decisions, they are captured back in the
                                                                                                                                    historically siloed,
Ontology — in accordance with governance paradigms — and                                                                            disconnected systems
with a full lineage trail that encompasses both data and model                                                                      to power intelligent,
inputs.                                                                                                                             more informed
                                                                                                                                    operations.
For example, the team was alerted that a high-priority part’s
failure risk had just increased, based on recent sensor data and
usage patterns, in conjunction with its age. They were able to pull
the schedule for the plane quickly, and run different scheduling
what-if analysis to confirm a recommended replacement for the
plane while it undergoes maintenance — minimizing the effect of
the change on Titan’s network. The maintenance shop schedule
was also amended, swapping out a lower-priority maintenance
task to reduce the risk of downtime and delay.

This decision was captured back in the Ontology, and
automatically pushed to their maintenance system of record,
cueing the appropriate staff, equipment, and part transfer
orders.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document
is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data contained
herein is notional.                                                                                                                                          13

<!-- page 14 -->

                                                                                                                                           ↳ CASE STUDY




                                                                                                                             Fig. Demo Maintenance
                                                                                                                             Scheduling application
                                                                                                                             interface that can be
                                                                                                                             built with no code
                                                                                                                             tooling.

                                                                                                                             Powered behind the
                                                                                                                             scenes by tightly-
                                                                                                                             integrated anomaly and
                                                                                                                             fault detection,
                                                                                                                             forecasts, and
                                                                                                                             optimization models.

Automatically Write-back to Source Systems

With Foundry's extensive suite of bidirectional connectors, all
decisions made by maintenance engineers are recorded and
written back to both the Ontology and to source systems.

A complete log of decisions and states is maintained in Foundry
to ensure auditability and complete transparency. Decisions are
always non-destructive since underlying data is brought in
through system integrations and versioned.

As usage expands, Foundry acts as the connective tissue
between disparate data and modeling tools — enabling
seamless, collaborative decision-making across Titan Logistics.
Decisions taken by the maintenance engineers can now be
leveraged across various teams as novel data, fueling workflows
in ways previously unimagined.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this
document is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data
contained herein is notional.                                                                                                                         14

<!-- page 15 -->

                                                                                                                                             ↳ CASE STUDY




Use Model Feedback to Train and Improve Models

The gaps that prevented Titan Logistics from effectively
leveraging models have been connected through Foundry. High-
quality model outputs (e.g., recommendation, prediction, etc.)
are available to engineers and other end-users to improve daily
decision-making and outcomes, including monitoring risk on
each part based on continuously-tuned survival/risk models.
High-dimensionality scenarios (accelerated usage, higher
temperature, etc.) can be run across single schedules or
complex workflows.

As end user actions are taken in operational contexts, the
decisions are captured back into the Ontology, and made
seamlessly available for model monitoring, as well as to labeling
and training environments. This feedback loop ensures that data
scientists are able to quickly evolve models to meet ever-
changing real-world conditions. Enterprise AI/ML efforts are now
powering closed-loop operations across the enterprise at Titan
Logistics.




                                                                                                                             Fig. Foundry Model
                                                                                                                             Management: Enabling
                                                                                                                             ongoing evaluation and
                                                                                                                             monitoring of deployed
                                                                                                                             and candidate models,
                                                                                                                             as well as multi-
                                                                                                                             stakeholder approval
                                                                                                                             and release processes
                                                                                                                             for deploying
                                                                                                                             improvements into
                                                                                                                             operations.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this
document is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data
contained herein is notional.                                                                                                                          15

<!-- page 16 -->

Getting in Touch
We’d love to discuss how Foundry can help your organization get
critical AI/ML efforts connected into operations. Please reach
out to business@palantir.com.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this
document is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data
contained herein is notional.                                                                                                16
