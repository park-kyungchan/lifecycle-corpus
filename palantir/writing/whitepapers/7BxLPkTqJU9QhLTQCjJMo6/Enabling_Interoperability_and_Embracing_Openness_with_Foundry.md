---
title: "Enabling Interoperability and Embracing Openness with Foundry"
source_url: "https://www.palantir.com/assets/xrfr7uokpv1b/7BxLPkTqJU9QhLTQCjJMo6/eed1457949dc2d1cd6b6e71936c0aa9c/Enabling_Interoperability_and_Embracing_Openness_with_Foundry.pdf"
publisher: "Palantir (palantir.com)"
kind: "whitepaper"
date_published: "not shown in the document"
date_copied: "2026-12-05"
content_type: "application/pdf -> pdftotext -layout"
raw_sha256: "f1c0de7ea32580053dc1985a35ec09487bff26fec4ab5e27140963724acf4519"
extractor: "pdftotext version 24.02.0 -layout; pages split at form feeds and marked <!-- page N -->; white space at line ends dropped"
authenticity: "host www.palantir.com/assets/xrfr7uokpv1b (Palantir Contentful space)"
use_restriction: "Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary and provided for informational purposes only and shall not create a warranty of any kind. Any data contained herein is notional."
notes: "pdfinfo Title: Enabling Interoperability and Embracing Openness with Foundry _v5; CreationDate: Wed Apr 6 21:05:21 2022 UTC; ModDate: Wed Apr 6 21:05:21 2022 UTC; Pages: 11."
---
# Enabling Interoperability and Embracing Openness with Foundry

<!-- page 1 -->

Enabling
Interoperability
and Preven ng
Lock-In with
Foundry
          ti

<!-- page 2 -->

               Since incep on, Palan r has built technology that allows
               companies to leverage the power of their organiza on's diverse
               and ever-growing data and analy cs investments to deliver
               game-changing outcomes.

               Foundry is Palan r's highly-available, con nuously delivered,
               fully managed platform that spans a wide range of capabili es
               from bidirec onal data integra on, exible analy cs,
               visualiza on, model-building, opera onal-decision making, and
               decision capture.

               Foundry was designed from the ground up to embrace open
               architecture, mul ple industry standards, and open-source
               protocols, frameworks, apis, languages, technologies, and other
               so ware to deliver an interoperable and extensible platform
               that helps remove the risks of lock-in typically seen in
               tradi onal so ware products. This white paper will look at each
               layer of Foundry and how it enables interoperability and helps to
               prevent lock-in while s ll delivering a seamless experience
               where data history, security, and privacy are protected and
               maintained.



                                                                                                                                                                  Fig— Foundry is the
                                                                                                                                                                  open and interoperable
                                                                                                                                                                  opera ng system for
                                                                                                                                                                  modern enterprises




               Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary
               and provided for informational purposes only and shall not create a warranty of any kind. Any data contained herein is notional.                                            2
ft
     ti
     ti
          ti
                   ti
                        ti
                             ft
                                  ti
                                   ti
                                        ti
                                        ti
                                                        ti
                                                             ti
                                                                  fl
                                                                       ti
                                                                               ti
                                                                                            ti
                                                                                                 ti
                                                                                                                 ti

<!-- page 3 -->

                                              Overview

                                              At Palan r, we are rm believers in open architecture - we build
                                              so ware that interoperates with our customers' exis ng tools                                                                                       As an open system that
                                              and enables them to innovate quickly by adop ng new                                                                                                uses open data
                                              technologies as they become available. This approach ensures                                                                                       formats, Palan r is

                                              that our so ware becomes more secure and performant as                                                                                             interoperable and
                                                                                                                                                                                                 extensible to
                                              open-source technologies evolve — helping to reduce vendor
                                                                                                                                                                                                 accommodate an
                                              lock-in, increasing exibility and interoperability, and enabling IT                                                                                evolving technology
                                              organiza ons to develop applica ons against Foundry APIs with                                                                                      landscape.
                                              their desired programming suite. Foundry customers bene t
                                              from so ware innova on and can make las ng and vendor-
                                              agnos c investments in technology, people, and skills.

                                              This "as open as possible" strategy takes shape in two ways:

                                                                                                                                                                                                 Organiza ons o en nd
                                                      •                  Foundry aims to be 100% compa ble with open-source or
                                                                                                                                                                                                 themselves spending
                                                                         commodity so ware, libraries, protocols, frameworks, APIs,
                                                                                                                                                                                                 as much me
                                                                         data formats, and tooling where suitable industry                                                                       managing rela onships
                                                                         standards exist.                                                                                                        between systems as
                                                                                                                                                                                                 they do building or
                                                      •                  When Foundry's di eren ated feature set goes beyond any                                                                 using the systems
                                                                         widely supported standards, we provide open APIs and                                                                    themselves.
                                                                         speci ca ons for all func onality, including all data and
                                                                                                                                                                                                 Palan r so ware
                                                                         metadata managed by the platform.
                                                                                                                                                                                                 integrates and
                                                                                                                                                                                                 orchestrates these data
                                                                                                                                                                                                 systems into a single
                                                                                                                                                                                                 collabora ve platform.




                                              Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary
                                              and provided for informational purposes only and shall not create a warranty of any kind. Any data contained herein is notional.                                             3
ft
     ti
          fi
               ti
                    ti
                         ti
                          ft
                          ti
                               ti
                                ti
                                    ft
                                         ti
                                                ft
                                                     ti
                                                          ti
                                                               ft
                                                                    ft
                                                                          fi
                                                                               fi
                                                                                    ff
                                                                                         fl
                                                                                              ti
                                                                                                   ti
                                                                                                        ti
                                                                                                             ti
                                                                                                                  ti
                                                                                                                       ti
                                                                                                                            ti
                                                                                                                                  ti
                                                                                                                                               fi

<!-- page 4 -->

                               Foundry enables interoperability and helps to prevent lock-in at
                               every layer of the Foundry stack — from data inges on to
                               decision orchestra on. But rst, let’s examine a few founda onal
                               elements of the so ware stack along with their bene ts.


                               Rubix → Today’s customers have more choice than ever with on-
                               premise and cloud-service provider (CSP) o erings. Many would
                               like the exibility to move from the data center to a CSP or                                                                                        You can read more
                               between CSPs. Foundry was architected for portability to                                                                                           about how Rubix
                                                                                                                                                                                  powers exibility and
                               address this requirement. All Foundry microservices (100+) run
                                                                                                                                                                                  interoperability for
                               on our uni ed substrate for applica ons and compute called
                                                                                                                                                                                  Foundry on the
                               Rubix. Rubix is designed to host, manage, and scale Foundry. It                                                                                    Palan r blog
                               is built on top of Kubernetes (de-facto container orchestra on
                               standard). In concert with Apollo (our so ware management
                               product), Rubix allows Foundry to run seamlessly on-premise or
                               in any of the major cloud service providers.

                               Authen ca on and Permissioning → Another area of
                               considera on for most organiza ons is how to provide a secure
                               single sign-on experience (SSO) with support for mul -factor
                               authen ca on (MFA) and harmonize organiza onal roles with a
                               permissions structure. Foundry is out-of-the-box compa ble
                               and na vely integrates with SAML 2.0 iden ty providers (IdP)
                               such as Azure AD/ADFS, Okta, PingFederate, DISA GCDS and
                               more. Proper IdP integra on gives security administrators a
                               single source of control for both general and ne-grained data
                               access control leveraging your company’s security infrastructure
                               investment.




                               Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary
                               and provided for informational purposes only and shall not create a warranty of any kind. Any data contained herein is notional.                                          4
↘︎
     ti
          fl
               ti
                ti
                     ti
                          fl
                               ti
                                fi
                                     ti
                                          ti
                                                ft
                                                 ti
                                                            ti
                                                                   fi
                                                                           ti
                                                                                  ti
                                                                                            ft
                                                                                                 ti
                                                                                                      ff
                                                                                                           fi
                                                                                                                ti
                                                                                                                     ti
                                                                                                                          fi
                                                                                                                               ti
                                                                                                                                    ti
                                                                                                                                         ti
                                                                                                                                              ti

<!-- page 5 -->

In the next sec ons, we’ll look at each ‘layer’ of Foundry and how
they enable interoperability and help to avoid lock-in.




               05— Decision
               Orchestra on                                                                                                                        Decisions
                                                                                                                                                   writeback to
                                                                                                                                                   Ontology
                                                                                                                                                   and source
               04— Applica ons                                                                                                                     systems




               03— Ontology




               02— Model Integra on




               01— Data Integra on




Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary
and provided for informational purposes only and shall not create a warranty of any kind. Any data contained herein is notional.                                  5
ti
     ti
          ti
                ti
                     ti

<!-- page 6 -->

                               01— Data Integra on

                               The most valuable asset in any organiza on's data and analy cs
                               platform is the data itself. Foundry services in this layer can                                                                                    Palan r is designed to
                               accommodate any number of varied and disparate data sources,                                                                                       maximize the value you
                               support batch/streaming input, enable development and                                                                                              can derive from your

                               management of pipelines to clean and augment data, version                                                                                         data. By using open
                                                                                                                                                                                  data formats and
                               and track lineage, and much more. Several capabili es enable
                                                                                                                                                                                  providing several
                               interoperability and help to prevent lock-in while integra ng and                                                                                  op ons to export any
                               democra zing access to data:                                                                                                                       data or analysis that
                                                                                                                                                                                  exists in the system,
                                   •     The storage layer uses open data formats (Parquet, Avro,                                                                                 Palan r ensures
                                         etc.) that are 100% compa ble with industry-standard                                                                                     unfe ered ownership of
                                         tools (Spark, Flink, etc.) ensuring availability and use                                                                                 your data.
                                         across the widest spectrum possible.

                                   •     Data connectors (200+ out-of-the-box) support many
                                         source systems (batch/streaming) out-of-the-box and has
                                         an extensible plugin framework that allows us to interface                                                                               Can I easily connect to
                                         with unique upstream/downstream sources.                                                                                                 my legacy ERP and
                                                                                                                                                                                  CRM systems?
                                   •     All code/logic leverages open languages (Python, Java,
                                         SQL, TypeScript, etc.) employing either na ve (Code                                                                                      Yes, with Foundry’s out
                                                                                                                                                                                  of the box read/write
                                         Authoring) or external IDEs. All code is version controlled in
                                                                                                                                                                                  connectors for SAP,
                                         a secure Git repository, making code available for external
                                                                                                                                                                                  Salesforce, Oracle, and
                                         consump on and reuse.                                                                                                                    more, you’re able to
                                                                                                                                                                                  turn your ERP and
                                   •     Transforms and custom workers can query external APIs                                                                                    CRM data into smarter
                                         for use cases such as geocoding, audio transcrip on, text                                                                                opera ons in hours and
                                         extrac on, etc., then record those responses as part of a                                                                                days — not months.
                                         dataset.
                                                                                                                                                                                  Impact— Within two
                                                                                                                                                                                  weeks of installing the
                                   •     Raw and derived datasets are accessible via direct
                                                                                                                                                                                  ERP Suite, a global
                                            lesystem access (FoundryFS), standard protocols
                                                                                                                                                                                  energy company was
                                         (ODBC/JDBC), out-of-the-box export services, REST APIs                                                                                   able to unlock
                                         and webhooks.                                                                                                                            approximately $50
                                                                                                                                                                                  million in working
                                   •     Rich set of REST APIs for interac ng with the build system                                                                               capital
                                         (create build, trigger build, etc.), managing data health
                                         (trigger alerts, etc.), exploring metadata and data lineage
                                         (synchronize with external data catalog, etc.).


                               Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary
                               and provided for informational purposes only and shall not create a warranty of any kind. Any data contained herein is notional.                                             6
fi
     ti
          tt
               ti
               ti
               ti
                    ti
                         ti
                              ti
                                                            ti
                                                                 ti
                                                                            ti
                                                                                           ti
                                                                                                ti
                                                                                                             ti
                                                                                                                  ti
                                                                                                                           ti
                                                                                                                                     ti

<!-- page 7 -->

                              02— Model Integra on

                              Model development and integra on in Foundry is a rst-class
                              feature spanning the en re MLOps lifecycle. It integrates                                                                                          Your data becomes
                              Machine Learning, Ar                                             cial Intelligence, Sta s cal, and                                                  exibly available to
                              Mathema cal models with other components of the Foundry                                                                                            power your enterprise,

                              ecosystem allowing models to be opera onalized and                                                                                                 whether you’re chaining
                                                                                                                                                                                 models, building
                              connected to business outcomes. This layer's core capabili es
                                                                                                                                                                                 applica ons, or making
                              include the ability to develop, discover, manage, and deploy                                                                                       decisions in the eld.
                              single/chained models. Enabling this while working
                              synergis cally with a broad set of standards, tools and vendor
                              ecosystems is made possible as a result of several elements:

                                   •              Use of open languages (Python, Java, R, SQL) and latest AI/
                                                  ML learning frameworks (SciKit Learn, TensorFlow, PyTorch,                                                                     Foundry provides the
                                                                                                                                                                                 matrix for end-to-end
                                                  etc.) enabling you to take advantage of recent advances in
                                                                                                                                                                                 MLOps, propelling AI/
                                                  AI/ML quickly.
                                                                                                                                                                                 ML out of the
                                                                                                                                                                                 experimental vacuum
                                   •              Integra ons with major 3rd party AI/ML platforms (AWS
                                                                                                                                                                                 and into the real world.
                                                  SageMaker, AzureML, Data Robot, etc.) enable you to use
                                                  exis ng model development and build pipelines or exploit
                                                  the latest advances they provide (AutoML, etc.).

                                   •              Flexible integra on of models within Foundry or external
                                                  model builders allows seamless management of models in
                                                  a single des na on (Modeling Library, Model Objec ves).

                                   •              Robust set of REST APIs for interac ng with Models and
                                                  Model Objec ve informa on, such as metrics, model
                                                  architecture, metadata, and editable documenta on.
                                                  Models can be exported to open formats like ONNX.

                                   •              Deploy models (internal and external) as a REST endpoint
                                                  for external systems to access or into opera onal
                                                  applica ons and work ows. Promote to produc on
                                                  environments at the Edge or in the Cloud through Foundry.




                              Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary
                              and provided for informational purposes only and shall not create a warranty of any kind. Any data contained herein is notional.                                              7
fl
     ti
          ti
               ti
                    ti
                         ti
                              ti
                                   ti
                                        ti
                                             fi
                                                  ti
                                                       ti
                                                            ti
                                                                 fl
                                                                      fi
                                                                           ti
                                                                                ti
                                                                                     ti
                                                                                          ti
                                                                                                ti
                                                                                                     ti
                                                                                                          ti
                                                                                                               ti
                                                                                                                    ti
                                                                                                                         ti
                                                                                                                              ti
                                                                                                                                   fi
                                                                                                                                   ti
                                                                                                                                        ti

<!-- page 8 -->

                         03— Ontology

                         Foundry integrates all relevant data sources, behavior, and
                         models into an enterprise-wide seman c layer called the                                                                                            Data is not self-
                         Ontology. The ontology captures the full seman cs of your                                                                                          organizing – it tends
                         business/domain (mul -modal objects and rela onships), as                                                                                          toward disorder and

                         well as the kine cs (behavior, models). Ontologies enable the                                                                                      entropy. The an dote to
                                                                                                                                                                            this challenge is an
                         rich, rapid, and secure assembly of increasingly sophis cated
                                                                                                                                                                            enterprise-wide
                         work ows and applica ons built internally or externally. To                                                                                        seman c layer that
                         ensure there are no technical barriers to por ng or synchronizing                                                                                  e ec vely translates
                         into other systems:                                                                                                                                raw data into a
                                                                                                                                                                            recognizable language
                              •         Ontology de ni ons are stored internally in JSON format.                                                                            for end users. Foundry
                                        The ontology can be directly downloaded from the                                                                                    provides this seman c
                                        Ontology Management Applica on (OMA).                                                                                               layer through its unique
                                                                                                                                                                            data model, or
                              •         The ability to import/export in mul ple open formats (RDF                                                                           "ontology".

                                        XML/TTL, OWL, etc.) na vely and use custom export
                                        transforms facilitates tool interoperability (e.g. Erwin,
                                        Collibra). It also allows the use of industry-standard
                                        ontologies or custom seman c representa ons.

                              •         REST APIs support full CRUD capabili es on the ontology
                                        and high-level opera ons (aggrega on, grouping, ltering,
                                        etc.), allowing ontology informa on to be queried and
                                        accessed at scale across the enterprise.

                              •         Permissions are automa cally inferred from users'
                                        creden als, and di erent users with di erent permissions
                                        will see di erent results based on those di erences. This
                                        enforcement allows a consistent applica on of security
                                        policies inside and outside the platform.




                         Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary
                         and provided for informational purposes only and shall not create a warranty of any kind. Any data contained herein is notional.                                              8
ff
     ti
          fl
               ti
                    ti
                         ff
                              fi
                                   ti
                                        ti
                                        ti
                                             ti
                                                  ff
                                                       ti
                                                            ti
                                                                 ti
                                                                      ti
                                                                           ti
                                                                                ti
                                                                                     ti
                                                                                      ti
                                                                                           ti
                                                                                                ti
                                                                                                     ti
                                                                                                     ff
                                                                                                          ti
                                                                                                               ti
                                                                                                                    ff
                                                                                                                     ti
                                                                                                                          ti
                                                                                                                               ti
                                                                                                                                    ti
                                                                                                                                         fi
                                                                                                                                              ti

<!-- page 9 -->

               04— Applica ons

               Foundry includes a comprehensive suite of analy cs and
               visualiza on applica ons that are highly con gurable for data-                                                                                     Developers can use our
               driven decision-making. Point-and-click, no-code analysis tools                                                                                    platform to quickly and
               allow less technical users to drill down and analyze massive-                                                                                      easily build

               scale data. Foundry also provides an environment for developing                                                                                    applica ons that
                                                                                                                                                                  leverage the relevant
               highly consumable web applica ons and user interfaces
                                                                                                                                                                  data in their source
               (including no-code op ons) within the platform. Facets of                                                                                          systems, without the
               interoperability in this layer center around maximizing the                                                                                        added burden of
               openness of these na ve tools and integra on with exis ng                                                                                          systems integra on —
               development tools used in your enterprise:                                                                                                         and with or without new
                                                                                                                                                                  lines of code.
                    •        Foundry uses Javascript, advanced CSS, and the crea on
                             of custom widgets (React) in the low-code/no-code web
                             applica on builders to maximize IT skill reuse.

                    •        Map func ons u lize open formats (vector, raster) and
                             integrate with commercial and open-source map/ le
                             servers (MapBox, OpenStreetMap, etc.).

                    •        Out-of-the-box integra on with business intelligence (BI)
                             tools such as PowerBI, Tableau, Qliksense, Spot re, etc.

                    •        Third-Party Authoriza on framework allows external client
                             applica ons to register with the platform and fully leverage
                             Foundry's granular security paradigm.

                    •        Custom web applica ons can easily take advantage of the
                             REST APIs. Foundry has REST APIs available for accessing
                             data, lineage, objects metadata, etc., and other informa on
                             from the Foundry ecosystem.

                    •        Custom webhooks and writeback procedures can be
                             authored directly in Foundry's applica ons to support
                             process automa on and writeback to external systems.




               Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary
               and provided for informational purposes only and shall not create a warranty of any kind. Any data contained herein is notional.                                             9
ti
     ti
     ti
          ti
               ti
                        ti
                              ti
                                   ti
                                        ti
                                             ti
                                                  ti
                                                       ti
                                                       ti
                                                            ti
                                                                 ti
                                                                      ti
                                                                           ti
                                                                                ti
                                                                                     fi
                                                                                          fi
                                                                                               ti
                                                                                                    ti
                                                                                                         ti
                                                                                                              ti
                                                                                                                   ti

<!-- page 10 -->

                         05— Decision Orchestra on

                         This layer provides the technical bridge between analy cs and
                         opera onal work ows, enabling enhanced decision-making.
                         Within this layer, end-users interact with the analy c/model
                         outputs that surfaced due to the opera onal applica ons and
                         work ows. Their discrete decisions (and other results) will
                         feedback through the lower layers (ontology etc.) to create a
                         living and constantly-improving digital asset. In our experience,
                         we have found that this "closed the loop" is the cornerstone of
                         true digital transforma on. Several salient features provide
                         interoperability with the relevant enterprise assets typically used
                         in the decision-making process:

                            •         The ability to na vely run simula ons across all types of
                                      models (open-source and 3rd party solvers etc.) and, in
                                      some cases, integrate with external infrastructure (HPC,
                                      Quantum).

                            •         Complete lineage from data to decision allows the
                                      organiza on to ask, "what was the state of the world?"
                                      Platform tools and REST APIs make this readily accessible.

                            •         Foundry's Ac ons framework provides a structured, secure,
                                      and auditable mechanism for publishing decisions (and
                                      other data) to external systems.

                            •         Na ve connectors enable safe propaga on of results and
                                      decisions to opera onal systems (e.g., ERP, Asset Con g)
                                      and data lakes/warehouses.

                            •         Scenarios de ned in an analy cal explora on and
                                      simula on (e.g., in Vertex) can be packaged, constrained,
                                      and surfaced to more opera onal users (e.g., using
                                      Workshop).




                         Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary
                         and provided for informational purposes only and shall not create a warranty of any kind. Any data contained herein is notional.                   10
ti
     fl
          ti
               ti
                    ti
                                ti
                                 fi
                                      ti
                                           fl
                                                ti
                                                     ti
                                                             ti
                                                                  ti
                                                                       ti
                                                                            ti
                                                                                   ti
                                                                                        ti
                                                                                             ti
                                                                                                          ti
                                                                                                               ti
                                                                                                                    fi
                                                                                                                         ti

<!-- page 11 -->

                    Tying it all together

                    With over                            een years experience helping customers tackle their
                    most complex problems across a wide range of on-premise and                                                                                        Today, the world’s most
                    cloud-na ve environments, one thing is clear: the exibility,                                                                                       important ins tu ons
                    modularity, and interoperability of Foundry has been cri cal to                                                                                    use Foundry’s secure,

                    our customer's long-term success. A solid founda on in open                                                                                         exible, and
                                                                                                                                                                       interoperable
                    standards and services focused on interoperability makes it
                                                                                                                                                                       founda ons to build
                    easy to integrate and amplify your exis ng data investments                                                                                        safer cars, secure
                    while enabling long-term autonomy and ensuring your exibility                                                                                      global supply chains,
                    to seamlessly adopt new technologies as they become available.                                                                                     accelerate cancer
                                                                                                                                                                       research, and more.
                    With the help of Foundry, our customers are able to:

                                   •             Move from on-premise to cloud and between CSPs.

                                   •             Leverage exis ng and in-demand so ware skill sets.

                                   •             Move data, models, etc. seamlessly wherever you need
                                                 them.

                                   •             Protect their IP and ability to reuse (from data to
                                                 visualiza on).

                                   •             Capture decisions and writeback to source systems.




                    Copyright © 2022 Palantir Technologies Inc. and/or affiliates (“Palantir”). All rights reserved. The information in this document is proprietary
                    and provided for informational purposes only and shall not create a warranty of any kind. Any data contained herein is notional.                                             11
fl
     ti
          ti
               ti
                    fi
                         ti
                              ft
                                       ti
                                            ti
                                                                         ft
                                                                              ti
                                                                                                    ti
                                                                                                         fl
                                                                                                               fl
                                                                                                                    ti
