---
title: "Palantir Apollo Technical White Paper"
source_url: "https://www.palantir.com/assets/xrfr7uokpv1b/3B5KbQ9ujsiDCX4Tnfz3Hy/8d3ee9a6911665f036ce3d28c19cfa0d/PalantirApolloTechnicalWhitePaper.pdf"
publisher: "Palantir (palantir.com)"
kind: "whitepaper"
date_published: "not shown in the document"
date_copied: "2026-12-05"
content_type: "application/pdf -> pdftotext -layout"
raw_sha256: "86a8dac6c9aa7d1258b0b8658996a488cb7c511ddda8070ab9c2a8c442523b23"
extractor: "pdftotext version 24.02.0 -layout; pages split at form feeds and marked <!-- page N -->; white space at line ends dropped"
authenticity: "host www.palantir.com/assets/xrfr7uokpv1b (Palantir Contentful space)"
use_restriction: "Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or guarantee of any kind. Unless otherwise specified, all data contained herein is notional."
notes: "pdfinfo CreationDate: Fri Apr 8 14:55:51 2022 UTC; ModDate: Fri Apr 8 14:55:51 2022 UTC; Pages: 17."
---
# Palantir Apollo Technical White Paper

<!-- page 1 -->

Palantir
—Apollo
                                                                                                           SOLUTION OVERVIEW                                               PALANTIR
                                                                                                                                                                           TECHNOLOGIES
                                                                                                           —WHITEPAPER
                                                                                                                                                                           PALANTIR.COM

                                                                                                                                                                           COPYRIGHT © 2022




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or   1
guarantee of any kind. Unless otherwise specified, all data contained herein is notional.

<!-- page 2 -->

                                                                                        Palantir Apollo
                                                                                        —Solution Overview


           Introduction                                                                                                                                                                                                            03

           Problem Statement                                                                                                                                                                                                       03

           Why Apollo?                                                                                                                                                                                                             05

           Components of the Apollo Platform                                                                                                                                                                                       06

           Security and Governance                                                                                                                                                                                                 14

           Interoperability                                                                                                                                                                                                        16

           Apollo in Action                                                                                                                                                                                                        17




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or        2
guarantee of any kind. Unless otherwise specified, all data contained herein is notional.

<!-- page 3 -->

                                                                                        Introduction


                                                                                        From on-premise data centers to edge hardware and across clouds, Apollo
An Operating System
                                                                                        enables the secure, autonomous delivery of your software to any
for Continuous                                                                          environment, anywhere on Earth.
Deployment à
                                                                                        With Apollo, teams have a single pane of glass to monitor deployment health,
                                                                                        coordinate the delivery of new features, customize platform configurations,
                                                                                        and rapidly remediate issues.

                                                                                        Each layer of the Apollo platform serves to ease and expedite the journey of
                                                                                        code from keyboard to operations; engineers write code once that works for
                                                                                        all environments. This way, developers can focus on building new
                                                                                        capabilities, not the nuance of deployment and management.

                                                                                        Maximize the reach of your software infrastructure with the flexibility of
                                                                                        Apollo.




                                                                                        Problem Statement

An Exponential                                                                          Historically, enterprise software was designed for and deployed to a single
                                                                                        environment – on-premise data centers. Every organization had one (or a
Expansion of                                                                            few) and it represented the totality of their computing footprint. Once software
                                                                                        was installed, upgrades were infrequent because of the manual work and
Deployment
                                                                                        support burden required.
Environments à
                                                                                        By 2016, the rise of cloud computing had changed this deployment paradigm
                                                                                        dramatically. Companies rapidly embraced the SaaS model and micro-
                                                                                        service architecture for the ease of only having to operate and deploy
                                                                                        updates to a single production environment — powered by hyper-scale
                                                                                        commercial cloud providers. “The Cloud” was discussed as a singular entity,
                                                                                        with a singular grip on enterprise software.

                                                                                        However, six years later, and there is no single cloud. Instead, organizations
                                                                                        are looking up and seeing a sky full of clouds: some public, some private and
                                                                                        many that are hybridized. Several macro-level trends are combining to drive
                                                                                        this expansion of delivery environments and change how software is
                                                                                        deployed.

                                                                                        Here are some of those macro-level changes à




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or   3
guarantee of any kind. Unless otherwise specified, all data contained herein is notional.

<!-- page 4 -->

                                                                                        Problem Statement

MACRO-LEVEL TREND                                                                        DESCRIPTION


Commercial Cloud Fragmentation                                                          As organizations transitioned their software infrastructure to a cloud-first
                                                                                        paradigm, they were met with ballooning fees from hyper-scalers. As the cloud
                                                                                        infrastructure market becomes more saturated and competitive, customers are
                                                                                        resisting vendor lock-in and opting for software that supports a multi-cloud
                                                                                        paradigm.

Sovereign Clouds                                                                        Increasingly, government customers are requiring their software to run in purpose-
                                                                                        built government-only or classified clouds that live separately from standard public
                                                                                        cloud infrastructure; France, Germany, Canada, Australia, UK, U.S., and others
                                                                                        are creating unique rules around how to deploy software for these environments.
                                                                                        In some cases, these have been formalized into rigorous accreditations, such as
                                                                                        the FedRAMP and DoD IL programs in the U.S. and Protected B in Canada.

Data Residency Restrictions                                                             In response to stringent data residency legislation, such as GDPR, CCPA, and
                                                                                        GxP, companies are requiring data to be hosted in-country – whether in physical
                                                                                        data centers, private clouds, or region-specific public clouds – to assure
                                                                                        regulatory compliance.

Need for On-Premise                                                                     An increasing number of companies are adopting cloud principles but need to
                                                                                        stay on-premise for security, privacy, or financial reasons – but they still want the
                                                                                        advantages of cloud speed delivery.

Rise of the Edge & IoT                                                                  Distributed computing is still in its infancy, but already organizations are having
                                                                                        to adapt their deployment models to account for the unique challenges of
                                                                                        delivering software to disaggregated, low-connectivity environments. This boom
                                                                                        in physical infrastructure and hardware must be met with sophisticated solutions
                                                                                        for software management.




                                                                                                                                                                        Taken together, this expansion of
                                                                                                                                                                        delivery environments has narrowed the
                                                                                                                                                                        opportunities available to companies
                                                                                                                                                                        relying on traditional SaaS architectures.
                                                                                                                                                                        Organizations need flexible deployment
                                                                                                                                                                        capabilities to capture emergent
                                                                                                                                                                        opportunities, enabling them to evolve
                                                                                                                                                                        alongside their customers and support
                                                                                                                                                                        robust product growth — all while
                                                                                                                                                                        maintaining the speed and convenience
                                                                                                                                                                        customers have come to expect from the
                                                                                                                                                                        SaaS model.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or   4
guarantee of any kind. Unless otherwise specified, all data contained herein is notional.

<!-- page 5 -->

                                                                                        Why Apollo?


                                                                                        To keep up with expanding delivery environments, some organizations build
Requirements to do
                                                                                        continuous integration/continuous delivery (CI/CD) capabilities in-house. While
CD at Scale à                                                                           this is altogether possible, doing so pulls valuable resources away from
                                                                                        innovation and continued feature development, as time is spent stitching
An end-to-end CD platform                                                               together a set of open-source CI/CD tools that were designed for a singular
                                                                                        cloud world.
A change movement engine
                                                                                        Instead, organizations need an integrated, end-to-end solution that can evolve in
An OS that aligns incentives
                                                                                        tandem with their business strategy. This is Apollo: capable of deploying your
                                                                                        software wherever it’s needed, whenever you need it.



REQUIREMENTS FOR CD AT SCALE                                                             PALANTIR APOLLO


01

An end-to-end Continuous                                                                No matter how remote, how many separate environments you have, or how
Deployment (CD) platform                                                                complex your fleet is, Apollo will ensure all your latest features can get to any
for centrally managing                                                                  and all environments.
heterogenous versions of
software across independent
environments, regardless of
what and where those
environments are



02

A change management engine                                                              Apollo allows you to translate operational needs into specifications codified in the
for orchestrating software                                                              platform, and then does the hard work for you of figuring out what, where, and
upgrades and changes safely                                                             how everything across your fleet should be safely upgraded. It allows you to
across connected &                                                                      deploy with speed and stability, giving your customers both the newest features
disconnected environments                                                               and 24/7 reliability, and giving your engineers rapid feedback loops.




03

An operating system for your                                                             Apollo gives you a 360° visibility into what is deployed where and a toolkit to
engineers and operators to                                                               rapidly respond to issues, and aligns incentives and practices across
manage your software platforms                                                           developers, operators, and security professionals.
across your fleet




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or   5
guarantee of any kind. Unless otherwise specified, all data contained herein is notional.

<!-- page 6 -->

                                                                                        Components of the
                                                                                        Apollo Platform
                                                                                        So — how does it all work? Apollo is made up of a few key components.
01—
                                                                                        — The Apollo Platform consists of an Apollo Hub deployed centrally and the
The Building Blocks                                                                       Apollo Deployment Platform deployed per managed environment.
of the Apollo CD                                                                        — The Apollo Hub is the central environment that maintains the status and
Platform à                                                                                unique requirements of each deployment environment and proposes plans to
                                                                                          Apollo Deployment Platform for each of the environments it manages.
                                                                                                         — The Main Apollo Hub is the SaaS hub which manages all of your
Apollo Platform                                                                                            connected environments.
Apollo Hub                                                                                               — Remote Apollo hubs are Apollo Hubs that are designed for usage
                                                                                                           within remote or isolated networks to manage remote environments.
Apollo Deployment Platform                                                                                 Remote Hubs are kept in sync with the Main Hub using the Apollo
Apollo SDK                                                                                                 bundle.
                                                                                        — The Apollo Deployment Platform runs alongside managed software in each
Apollo Catalog
                                                                                          environment and sits on top of Kubernetes (but also supports a container-less
                                                                                          world). The Deployment Platform’s primary function is to deploy and manage
                                                                                          your software in the environment you would like to manage. To do that, it
                                                                                          communicates with an Apollo hub to report the current state of managed
                                                                                          software and receives work plans from it to execute.
                                                                                        — The Apollo SDK defines a standard framework to communicate metadata
                                                                                          about each piece of software you want to manage. No code changes are
                                                                                          required. The metadata provided via this framework is one of several ways
                                                                                          that developers interact with and are able to customize the Apollo Platform to
                                                                                          fit your business needs.


FIGURE 01
The Apollo Ecosystem at a glance.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or   6
guarantee of any kind. Unless otherwise specified, all data contained herein is notional.

<!-- page 7 -->

                                                                                        Components of the
                                                                                        Apollo Platform
                                                                                        — The Apollo Catalog is a metadata layer that bridges the gap between what’s
01—
                                                                                          contained in your artifact store and your managed environments, connected
The Building Blocks                                                                       or otherwise. The Catalog acts as a source of truth for all available software
                                                                                          packages, so that it knows when new versions/patches are available and
of the Apollo CD                                                                          where to find them within your artifact store. This model gives your
Platform [Cont.] à                                                                        organization the comfort and security of knowing that your code and
                                                                                          software always stays within your existing source control and artifact
                                                                                          repositories.
Apollo Platform
                                                                                                         — This is where Apollo seamlessly integrates to your existing build
Apollo Hub                                                                                                 systems / CI tooling. Developers simply merge changes into a given
                                                                                                           product repository and your CI build runs as usual, building a
Apollo Deployment Platform                                                                                 distribution containing the contents of the artifact and sending it to
                                                                                                           your existing artifact repository.
Apollo SDK
                                                                                                                          — For example, you might use Github Enterprise as your
Apollo Catalog                                                                                                              version control system. A user merges a change into a Git
                                                                                                                            repository, your CircleCI build runs, builds the distribution,
                                                                                                                            and sends the artifact to Artifactory.
                                                                                                         — To start managing a product with Apollo, all you need to do is add a
                                                                                                           step to build process that pushes the release metadata to a service
                                                                                                           running in the Apollo Hub. Your code and software always stay
                                                                                                           within your existing source control and artifact repositories; the
                                                                                                           Apollo Catalog simply gets the maven coordinates of the new
                                                                                                           release and other metadata defined in the Apollo SDK.




                                                                                        The Apollo Orchestration Engine is at the heart of the Apollo platform, residing
02—
                                                                                        in the main Apollo Hub, and is what allows for autonomous orchestration and
The Apollo                                                                              central management of change across heterogenous environments. It does the
                                                                                        hard work for you of figuring out what, where, and how everything across your
Orchestration                                                                           fleet should safely upgrade, and allows you to deploy with speed and stability.
Platform                                                                                — Thanks to the Apollo Catalog, the Orchestration Engine knows as soon as
                                                                                          new versions and configuration changes are available. It computes what
Safe, granular coordination                                                               upgrades and actions should be performed based on the observed state
of upgrades across all                                                                    reported by the Deployment Platform Services, available versions,
environments à                                                                            preconfigured environment and service constraints, and any commands
                                                                                          issued by the environment owners. It does so by evaluating where the target
                                                                                          and observed state disagree and recommending change to converge the
                                                                                          current state with the target state.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or   7
guarantee of any kind. Unless otherwise specified, all data contained herein is notional.

<!-- page 8 -->

                                                                                        Components of the
                                                                                        Apollo Platform
                                                                                        — Changes are proposed in the form of an Apollo Plan, consisting of a Plan
02—
                                                                                          Type and the necessary information for the plan to be actuated (such as the
The Apollo                                                                                configuration change being made or the version of software an environment
                                                                                          needs to upgrade to). Before the plan is executed, both the product
Orchestration                                                                             constraints (such as the appropriate dependencies installed) or environment
Platform                                                                                  constraints (such as specific downtime windows) must be met.
                                                                                        — Once all of these conditions are met, the orchestration platform autonomously
Safe, granular coordination                                                               instructs an environment's deployment platform services to execute a given
of upgrades across all                                                                    Apollo Plan.
environments [Cont.] à                                                                  — This happens autonomously, after desired constraints and specifications
                                                                                          are configured.
                                                                                        Apollo’s Orchestration Platform is especially powerful because it enables you to
                                                                                        encode business and operational needs into the way it performs changes. The
                                                                                        customizations and features give you unmatched flexibility in managing your
                                                                                        software. The features of the Apollo Orchestration Platform include:



FEATURE                                                                                  DESCRIPTION


Canary Analysis                                                                          Developers can benefit from dramatically shortened feedback loops by releasing
                                                                                         new features to canary environments directly from the develop branch, which
                                                                                         can be defined and customized to fit the target environment. Customers benefit
                                                                                         from increased testing and rapid, safe feature releases.

Adjudication                                                                             Apollo automatically adjudicates releases by observing performance metrics and
                                                                                         error states; then, gradually rolls out passing releases to the fleet, starting with
                                                                                         internal installations and eventually reaching more conservative, mission-critical
                                                                                         environments.
                                                                                         For certain services and environments, it’s pertinent to optimize for the latest
                                                                                         features as soon as they’re available, while others cannot risk de-bugging or
                                                                                         downtime. With Apollo, each environment can be assigned an individual risk
                                                                                         tolerance level to account for this balance.


Dependency Resolution                                                                   Developers can specify the dependencies and compatible version range for
                                                                                        each service they deploy in the Apollo SDK. Apollo orchestrates upgrades in
                                                                                        accordance with these compatibilities. Apollo also understands which releases
                                                                                        require database migrations and chooses upgrade paths compatible with such
                                                                                        constraints, instead of simply fast-tracking to the latest release which would
                                                                                        leave the database in an incompatible state.
                                                                                        — This means that even complex upgrades and migrations are hands-off for
                                                                                          developers: they merely indicate the presence of a service or database
                                                                                          migration in their release metadata and Apollo takes care of rolling out the
                                                                                          release in a safe way.

Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or   8
guarantee of any kind. Unless otherwise specified, all data contained herein is notional.

<!-- page 9 -->

                                                                                        Components of the
                                                                                        Apollo Platform
 FEATURE                                                                                  DESCRIPTION



Blue/Green Deployment                                                                    Apollo employs a zero-downtime upgrade strategy by deploying a second
                                                                                         instance of an application and slowly shifting traffic from the old instance to the
                                                                                         new one. Apollo’s release adjudication mechanism starts collecting performance
                                                                                         and error signal as soon as the first node has been upgraded, yielding early
                                                                                         indicators for the quality of a release. In this sense, blue/green deployment is not
                                                                                         only a zero-downtime rollout mechanic, but also an extra safety net that allows
                                                                                         Apollo to further accelerate the feedback loop for developers.


Release Channels                                                                        Environment owners can subscribe to a specific ‘release channel’ in accordance
                                                                                        with their individual risk tolerance and appetite for new features. For example,
                                                                                        environments subscribed to the ‘develop’ release channel might get new
                                                                                        features the moment they’re available. As Apollo gathers data on the deployment
                                                                                        of this feature to 'develop' environments, it adjudicates whether a release is
                                                                                        ready for promotion to the next release channel, e.g., ‘stable.’ Apollo comes with
                                                                                        a set of predefined release channels and automated adjudication sequence
                                                                                        between them, but it also allows you to create release channels and define the
                                                                                        adjudication sequence according to your needs.



Maintenance & Suppression Windows                                                       Developers and operators can specify when their products and environments
                                                                                        should and should not take upgrades.

                                                                                        — Developers and operators can define these windows at both the product and
                                                                                          the environment level to encode certain operational constraints. They establish
                                                                                          when changes should actually roll out to the fleet. For example, developers
                                                                                          may want changes to a risky product to rollout only when there are people
                                                                                          online and available to field any issues. On the other hand, environment
                                                                                          owners may want to ensure that large upgrades only happen after hours on a
                                                                                          critical production environment so users aren’t affected.
                                                                                        — To improve release safety, Apollo also automatically creates suppression
                                                                                          windows when customized failure thresholds are met, such as surprisingly high
                                                                                          disk space or memory usage by several services in an environment.


Recalling                                                                                If a particular release of an application has been identified as buggy, unstable, or
                                                                                         slow, Apollo can recall the release and force the upgrade or downgrade to a
                                                                                         known good version across all environments.

                                                                                         — Recalls can be done by administrators and developers, or by Apollo itself:
                                                                                           Apollo adjudication system monitors the health of each component over time
                                                                                           (for instance by observing error logs and performance metrics) and
                                                                                           automatically recalls releases that appear unhealthy.


Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or   9
guarantee of any kind. Unless otherwise specified, all data contained herein is notional.

<!-- page 10 -->

                                                                                        Components of the
                                                                                        Apollo Platform
                                                                                        The Apollo Control Panel is the user interface of Apollo that developers and
03 —
                                                                                        operators interact with to perform workflows related to management,
The Apollo Control                                                                      configuration, operations, and remediation of their software.
Panel                                                                                   It enables the evaluation of rollouts through a powerful suite of tools to help
                                                                                        operators and developers understand the risks associated with each rollout,
Understand and manage                                                                   surface problems, and ship code better.
software deployment                                                                     Here are common workflows developers and operators love using Apollo.
across all services and
environments à



FEATURE                                                                                  DESCRIPTION


Management                                                                              Create and modify settings for:
                                                                                        — Teams: membership, contact information, product ownership, who is on call
                                                                                        — Products: ownership, adjudication configuration, soak time for blue/green
                                                                                          configuration, default canary environments, maintenance windows
                                                                                        — Environments: accreditation/compliance regime (affects how approvals and
                                                                                          change management works within the system), ownership, operational
                                                                                          responsibility (if ‘on’ then the responsible product teams will get paged for all
                                                                                          products installed in the environment), maintenance windows, default release
                                                                                          channel


Configuration                                                                           Manage service configurations on one or many environments
                                                                                        — Edit the deployability properties of your installations (set a separate release
                                                                                          channel, dependency overrides, update specific maintenance windows, etc.)
                                                                                        — Service configuration can either be changed at the product level (across all
                                                                                          installations), or at the environment level. At the per product level, developers
                                                                                          can bulk edit existing installation configurations by seeing where they are
                                                                                          deployed across the fleet, with what overrides, and edit multiple at once.
                                                                                        — Configuration changes go through adjudication just like new features. This
                                                                                          enables you to meet various audit requirements, quickly debug, and improve
                                                                                          the stability of your deployed software.
                                                                                        — The ability to compare, preview, and bulk edit installation configurations and
                                                                                          the adjudication of all configuration changes takes significant error and
                                                                                          overhead out of managing configuration.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or   10
guarantee of any kind. Unless otherwise specified, all data contained herein is notional.

<!-- page 11 -->

                                                                                        Components of the
                                                                                        Apollo Platform
 FEATURE                                                                                  DESCRIPTION



Operations                                                                               Ensure actuation of configuration changes to individual environments and to the
                                                                                         entire fleet:
                                                                                         — Apollo will compute what changes should take place, try to perform them,
                                                                                           and then report back if they were successful or why not. It calculates this
                                                                                           based on information from health checks, metrics, logs, configuration, and its
                                                                                           catalog of releases. Sometimes, changes are not successful for good
                                                                                           reason; a human may need to take action to safely unblock an upgrade.
                                                                                         — If you need to investigate further, the Apollo Control Panel helps you remove
                                                                                           blockers to rollout to installations across fleet. Developers can check to
                                                                                           ensure progress being made. One way Apollo helps with this is by reporting
                                                                                           a ‘stale’ status in the UI. It indicates that a release is on a ‘stable’ release
                                                                                           channel but hasn’t rolled out in more than five days. Some examples of what
                                                                                           could cause this:
                                                                                                          — A dependency isn’t on an acceptable version for this product to be
                                                                                                            upgraded and its upgrade has also been blocked. The path forward
                                                                                                            is to reach out to the given environment or product owners (whose
                                                                                                            identity and contact information can be found in the UI) to get
                                                                                                            dependency upgraded.
                                                                                                          — There’s an active suppression window on the environment.
                                                                                                            Environment owners should be contacted in order to determine if this
                                                                                                            upgrade can be pushed through, or if the suppression window
                                                                                                            should be honored.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or   11
guarantee of any kind. Unless otherwise specified, all data contained herein is notional.

<!-- page 12 -->

                                                                                        Components of the
                                                                                        Apollo Platform
 FEATURE                                                                                  DESCRIPTION



Remediation                                                                              Respond to production issues by tracking monitors and recalling bad product
                                                                                         versions allowing your operators to take the appropriate actions to remediate.
                                                                                         — Handle potentially complex tasks with ease – Apollo’s visibility into how
                                                                                           your software is deployed enables your operators to easily take action either
                                                                                           across your fleet or a particular installation and quickly remediate issues in
                                                                                           your production environments. Some common remediation actions include:
                                                                                                          — Graceful service restarts
                                                                                                          — Upgrade to latest version of product – There might just be a known
                                                                                                            bug for which there is already a fix
                                                                                                          — Recalling configuration and software versions
                                                                                         — Recall – When you’ve found a bad product version, a recalled version will
                                                                                           never be installed. If an environment is running one, then it will be
                                                                                           transferred to a roll-off version defined by its roll-off strategy:
                                                                                                          — Stay on current version – often the first step in a high priority
                                                                                                            incident. Pauses all new installations and blue/green upgrades from
                                                                                                            accepting this version but keeps current ones on it as we investigate
                                                                                                            an issue.
                                                                                                          — Stay on current version with exceptions – can define specific
                                                                                                            environments that will get the newer than or equal to strategy.
                                                                                                            Helpful when testing hypotheses, when only seeing issues in
                                                                                                            specific environments. Usually, a temporary measure when
                                                                                                            debugging.
                                                                                                          — Any version newer than recalled version – often used in high priority
                                                                                                            incidents when rolling back isn’t an option, and installations will stay
                                                                                                            in place until that version is available.
                                                                                                          — Any version equal to or newer than x.x version – roll back fleet to a
                                                                                                            previously known safe version.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or   12
guarantee of any kind. Unless otherwise specified, all data contained herein is notional.

<!-- page 13 -->

                                                                                        Components of the
                                                                                        Apollo Platform
                                                                                        With Apollo’s integration with popular observability and DevOps services such
04—
                                                                                        as Prometheus, DataDog, and PagerDuty, Apollo is able to seamlessly integrate
Apollo Observability                                                                    with your organization’s existing observability tooling and incident response
                                                                                        processes. In addition, Apollo also offers its own suite of observability tooling
Platform                                                                                that allows your organization to quickly bootstrap an observability platform if
                                                                                        needed.
An optional observability
platform for logging,                                                                   — Break silos between Dev and DevOps – With Apollo Monitors, your
                                                                                          developers are able to codify what conditions should alert across all your
metrics, monitoring and                                                                   environments where a given product is deployed, breaking down a traditional
alerting of production                                                                    information silo that exists between Dev and DevOps teams.
services à                                                                              — Customize your alerting framework – With Apollo’s concept of Teams and
                                                                                          Products, organizations are able to easily customize how alerts are triaged
                                                                                          and routed to the appropriate team in a central place. So even if you have
                                                                                          one team on PagerDuty and another one utilizing Slack or even JIRA, Apollo
                                                                                          meets those teams where they are and ensures that they’re able to receive
                                                                                          the alerts they need.
                                                                                        — Investigate using the Apollo Control Panel – When a monitor fires an
                                                                                          alert, users can go into the Monitors view for an environment to see what is
                                                                                          actively firing and follow it to the Events view to see events related to the
                                                                                          alert. Users can also view related logs and the latest results of queried health
                                                                                          checks. From here, developers or operators may want to dive deeper into
                                                                                          specific logs.
                                                                                        — Debug – Apollo has its own log exploration tool for analyzing product logs
                                                                                          shipped to Apollo. It allows you to view logs, build charts, explore traffic, and
                                                                                          diagnose.
                                                                                                         — View request, service, and other log content and drill down by Trace
                                                                                                           and Error IDs, types of logs, environments, and products
                                                                                                         — Build charts from request or service logs based on fields of interest
                                                                                                           with arbitrary filtering and grouping
                                                                                                         — Visualize and explore aggregated traffic between services with
                                                                                                           dependency graph views to trace issues across multiple services
                                                                                        Apollo can also enhance your existing observability platform. Industry standard
                                                                                        observability tools are pretty good for looking at trends from metrics across your
                                                                                        environments, and standard incident response platforms are good at notifying a
                                                                                        set of people and following a schedule. However, a great incident response
                                                                                        platform not only intelligently notifies the right people at the right time, but also
                                                                                        arms them with the right information during all stages of the response process.
                                                                                        The centralization that Apollo provides, allowing system changes to be viewed at
                                                                                        various levels alongside metrics and alerts, makes it far easier to answer
                                                                                        questions such as, “was a metric spike due to a configuration change, an
                                                                                        upgrade, or something environment-specific?” Intelligent, developer-defined
                                                                                        notification also optimizes and streamlines the incident response process.

Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or   13
guarantee of any kind. Unless otherwise specified, all data contained herein is notional.

<!-- page 14 -->

                                                                                        Security and Governance


                                                                                        Apollo integrates best-in-class security and governance controls into the same
Drive business growth
                                                                                        platform where software is delivered and managed.
and fortify software                                                                    This aligns incentives between developers, operators and security professionals
security à                                                                              — enabling organizations to ship code safer and further and driving business
                                                                                        growth in the new disaggregated, digital risk-laden world.




                                                                                        Apollo is built with the intention to deploy software to mission critical
Compliance-aware
                                                                                        environments where privacy and security are of utmost concern, such as
change management à                                                                     government and regulatory-heavy environments. These environments require
                                                                                        strict controls which necessitate organizations to implement heavy processes
                                                                                        and incur far more operational overhead, and often necessitate parallel
                                                                                        engineering efforts which quickly start to lag behind public cloud offerings.
                                                                                        — Apollo enables you to unlock access to new business opportunities faster and
                                                                                          more efficiently than ever before. It does the hard work so you don’t have to
                                                                                          — with its compliance-aware change and operator access management,
                                                                                          your organization can auto-enforce the specific controls needed for any given
                                                                                          environment. It also has a fully auditable history.
                                                                                        — Apollo is key to Palantir’s ability to accredit and maintain Foundry & Gotham
                                                                                          SaaS for mission critical National Security Systems (IL5, IL6, and higher). To
                                                                                          earn these authorizations, organizations must comply with very strict change
                                                                                          management and security controls. Palantir uses Apollo to meet a large
                                                                                          subset of them.




 FIGURE 02
 US Government Software Authorization
 Levels. Palantir is authorized for Mission
 Critical National Security Systems (IL5) by
 the U.S. Department of Defense.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or   14
guarantee of any kind. Unless otherwise specified, all data contained herein is notional.

<!-- page 15 -->

                                                                                        Security and Governance


Encode security                                                                         Apollo makes security and quality first-class concepts in continuous deployment,
                                                                                        turning InfoSec, Quality, and governance compliance into a DevOps problem
policies à                                                                              solved through Apollo. By encoding security and quality principals and controls
                                                                                        into the Apollo Platform, developers no longer have to break out of their flow to
                                                                                        rely on memory, emails, and runbooks to comply with InfoSec and Quality
                                                                                        policies, and InfoSec/Quality teams no longer have to worry about security or
                                                                                        quality being treated as an afterthought. As a result, they can focus on identifying
                                                                                        new ways of fortifying your organization from the next attack and raising the
                                                                                        quality bar, not enforcing established policies.
                                                                                        — An example of Apollo’s functionality as an integrated DevSecOps platform is
                                                                                          encoding InfoSec or compliance regime vulnerability remediation SLAs into
                                                                                          the platform. Apollo has an optional service that is deployed in the main
                                                                                          Apollo Hub which communicates with whichever industry standard scanner
                                                                                          you use to scan new container images added to your registry. This service
                                                                                          will be notified when containers fail scans, and it will automatically recall
                                                                                          products with known vulnerabilities in Apollo. If a developer’s product gets
                                                                                          recalled, they’ll be able to view this in the Apollo Control Panel and can click
                                                                                          on a link in the recall message to see the results of the scan.
                                                                                        — Your InfoSec organization can define SLAs for remediating these
                                                                                          vulnerabilities based on the severity of the CVE, e.g., 24 hours to patch an
                                                                                          emergency CVE vs. 60 days to patch a medium CVE. This clock starts when
                                                                                          a fix or mitigation is made available by the vendor, not when the issue
                                                                                          happens to be discovered. Developers can also file suppression requests
                                                                                          with InfoSec if they believe the failed scan is a false positive or the
                                                                                          vulnerability is reasonable to leave unremediated. These features are
                                                                                          valuable because they help you strike a balance between strict security
                                                                                          controls and agility; if there is no available fix yet or there is a valid reason
                                                                                          against it, engineering progress is not unreasonably blocked.




Software Supply Chain                                                                   Apollo should also form an integral part of any Software Supply Chain Security
                                                                                        strategy. An important component of a Supply Chain Security strategy is a
Security strategy à                                                                     comprehensive software bill of materials (SBOM). Since the Apollo Catalog
                                                                                        knows what you are deploying, and through the information provided via the
                                                                                        Apollo SDK framework knows the dependencies for a given piece of software,
                                                                                        the Apollo Catalog is a key enabler for quickly building out SBOMs. Supply
                                                                                        Chain Security is about more than just what’s in a package though — a critical
                                                                                        component is also about what has gone where. The Apollo Platform gives you
                                                                                        both: you have access to not only your entire SBOM, but you also know exactly
                                                                                        where every part of it is deployed.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or   15
guarantee of any kind. Unless otherwise specified, all data contained herein is notional.

<!-- page 16 -->

                                                                                        Interoperability


Seamless integration                                                                    Apollo was built to be both end-to-end and extensible, connecting seamlessly
                                                                                        with existing version control, CI, and artifact repository tools in organizations’
with existing version                                                                   technical landscapes. Organizations can plug-and-play, selecting whichever
control à                                                                               platforms work best for pertinent workflows. For example, operators can use
                                                                                        GitHub for version control, CircleCI for CI builds, and Artifactory as their artifact
                                                                                        repository.
                                                                                        Apollo’s interoperability extends not only to existing technical infrastructure, but
                                                                                        also into the future as software transitions to a multi-cloud world. Apollo is cloud-
                                                                                        agnostic, liberating organizations from vendor lock-in and providing unparalleled
                                                                                        flexibility to meet changing needs and regulatory requirements.
                                                                                        Palantir Apollo can help organizations maximize the cost-efficiency of their cloud
                                                                                        investments, while maintaining optionality for the future.




FIGURE 03
Infrastructure-agnostic architecture: Apollo
connects with existing infrastructure and
tooling today, and enables a flexible future.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or   16
guarantee of any kind. Unless otherwise specified, all data contained herein is notional.

<!-- page 17 -->

                                                                                        Apollo in Action


                                                                                        We can attest to the utility and efficacy of Apollo because we use it to deploy
The Platform Behind
                                                                                        instances of Foundry and Gotham worldwide, across a wide range of hosting
our Platform à                                                                          environments.
                                                                                        Each platform is made up of hundreds of individual services, each owned by a
                                                                                        development team that writes and releases product features continuously and
                                                                                        independently. This approach allows us to roll out updates across services
                                                                                        asynchronously, meaning we can meet our customers where they are, wherever
                                                                                        they are.
                                                                                        Apollo enables this concurrent development without adding significant overhead
                                                                                        or requiring specialized workflows: our software developers write code, Apollo
                                                                                        deploys it, and our centralized operations team monitor the whole fleet from a
                                                                                        single pane of glass.



FIGURE 04
By the numbers: Apollo’s reach across
                                                                                        250+                                                                                300+
environments and services.                                                              engineering teams at Palantir                                                       deployment environments, across
                                                                                        deploying with Apollo                                                               on-premise, public, and private
                                                                                                                                                                            clouds
                                                                                        250+
                                                                                        services managed and shipped




                                                                                       This level of visibility into fleet-wide deployment health and continuity is critical
Log4j Remediation à
                                                                                       for optimizing day-to-day operations, but it becomes existentially important
                                                                                       during times of crisis.
                                                                                       With a click, Apollo autonomously remediated log4j vulnerabilities for Palantir
                                                                                       and our customers – managing thousands of production service upgrades
                                                                                       across 200+ environments, including on-premise data centers, edge hardware
                                                                                       and classified networks.


                                                                                       All within hours.

                                                                                       While the severity and scope of log4j was unprecedented, such vulnerabilities
                                                                                       are becoming more norm than exception. Apollo provides a single pane of glass
                                                                                       for organizations to operate their infrastructure and strengthen their incident
                                                                                       response plans at scale and pace.




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty or   17
guarantee of any kind. Unless otherwise specified, all data contained herein is notional.
