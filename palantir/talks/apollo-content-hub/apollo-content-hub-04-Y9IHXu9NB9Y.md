---
event: apollo-content-hub
index: 4
video_id: Y9IHXu9NB9Y
title: "Evolving Beyond Linear CI/CD with Palantir Apollo"
url: https://www.youtube.com/watch?v=Y9IHXu9NB9Y
duration: 1:57
session_type: hype-reel
speakers:
  - name: Unknown speaker 1
products: [Apollo]
organizations: []
summary: A short narrated overview argues that traditional linear CI/CD pipelines cannot keep up with Kubernetes, continuous deployment and fragmented infrastructure, causing manual work and pipeline skew. It presents Palantir Apollo as replacing linear pipelines by defining everything once at the service, environment and platform level. Developers declare API dependencies, roll-out strategy and SLOs next to the code, while environments declare maintenance windows and compliance requirements. Release channels let environments subscribe to product-team-defined roll-out paths, and Apollo acts as a central brain that enforces controls with a fully auditable history.
keywords: [apollo, ci/cd, continuous deployment, kubernetes, pipeline skew, release channels, rollback, slo, maintenance windows, compliance, auditable history, software deployment]
source: palantir/raw/talks/apollo-content-hub/apollo-content-hub-04-Y9IHXu9NB9Y.md
corrections: 0
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Evolving Beyond Linear CI/CD with Palantir Apollo

## TL;DR
- Traditional linear CI/CD leaves engineers manually adding new deployment environments and policies to every pipeline and suffering the effects of pipeline skew.
- Apollo eliminates linear pipelines by defining everything once at the service, environment and platform level.
- Developers declare a service's API dependencies, roll-out strategy for upgrades and SLOs for release promotion evaluation next to the code.
- Environments are configured with maintenance windows and compliance requirements, and Apollo ensures continuous, autonomous updates and rollback without unexpected impact to availability.
- Release channels are customizable roll-out paths defined by product teams; new environments subscribe to a channel that defines when they get new releases of each installed service.
- Apollo enforces the controls tied to each environment, whether there is one production environment or thousands, with a fully auditable history.

## Outline
1. [00:10-00:42] The problem with linear CI/CD
2. [00:42-01:12] Apollo's approach: define once at service, environment and platform level
3. [01:12-01:38] Release channels and central enforcement
4. [01:38-01:57] Closing

## Transcript

### [00:10-00:42] The problem with linear CI/CD

[00:10] **Unknown speaker 1:** Dated software deployment tooling is holding businesses back from growing, and engineering teams from innovating, at their fullest potential. Evolutions in platform architectures, Kubernetes, continuous deployment, and a fragmenting infrastructure and cloud world have introduced a new level of complexity. The linear nature of traditional CI/CD has left engineers in an inefficient nightmare of manually tacking on new deployment environments and policies to every pipeline, navigating complex inter-service dependencies and platform configurations, and weathering the crippling effects of pipeline skew.

### [00:42-01:12] Apollo's approach: define once at service, environment and platform level

[00:42] **Unknown speaker 1:** Apollo solves this by eliminating linear pipelines and defining everything once at the service, environment, and platform level. Developers can declare a service's API dependencies, the roll-out strategy to use during upgrades and SLOs for release promotion evaluation next to the code itself. Environments can be configured with maintenance windows and compliance requirements, then Apollo takes both sets of input and ensures continuous and autonomous updates and rollback to the environments without causing unexpected impact to availability.

### [01:12-01:38] Release channels and central enforcement

[01:12] **Unknown speaker 1:** Then there are release channels, customizable software roll-out paths defined by product teams that model unique risk tolerances and roll-out strategies. New environments can subscribe to a given release channel that defines when they will get new product releases for each installed service. Apollo is the central brain that auto-enforces the specific controls and requirements tied to every unique environment, no matter if there's one production environment or thousands, all with a fully auditable history.

### [01:38-01:57] Closing

[01:38] **Unknown speaker 1:** It's the modern approach to software deployment that maximizes flexibility, efficiency and control. It resolves mounting complexity and scales alongside your business. It's software of tomorrow, delivered today.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Apollo replaces linear pipelines | Everything defined once at service, environment and platform level | 00:42 |
| Developer-declared inputs | API dependencies, roll-out strategy for upgrades, SLOs for release promotion evaluation | 00:42 |
| Environment-declared inputs | Maintenance windows and compliance requirements | 00:42 |
| Apollo update behavior | Continuous, autonomous updates and rollback without unexpected impact to availability | 00:42 |
| Release channels | Customizable roll-out paths defined by product teams; environments subscribe to them | 01:12 |
| Scale of environments | One production environment or thousands, with a fully auditable history | 01:12 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
None stated.
