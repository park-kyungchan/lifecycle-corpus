---
title: "Designing for Deletion: Tactics for Building an Effective Framework"
source_url: "https://www.palantir.com/assets/xrfr7uokpv1b/1vVMtC2km80oV596Gd4wHi/2e0bed7f7c9c899ef2086b3eced949da/Designing_for_Deletion-_Tactics_for_Building_an_Effective_Framework.pdf"
publisher: "Palantir (palantir.com)"
kind: "whitepaper"
date_published: "not shown in the document"
date_copied: "2026-12-05"
content_type: "application/pdf -> pdftotext (no -layout)"
raw_sha256: "6064c42f9afea2d6c91aaea2cbf985da0c29f921f5d689b6ab27bdc3305c4f51"
extractor: "pdftotext version 24.02.0; pages split at form feeds and marked <!-- page N -->"
authenticity: "host www.palantir.com/assets/xrfr7uokpv1b (Palantir Contentful space)"
use_restriction: "Copyright © 2022 Palantir Technologies Inc. (\"Palantir\"). All right reserved. The information in this document is proprietary and confidential, and includes certain Palantir trade secrets. Unauthorized disclosure to any third party is strictly prohibited. The content provided herein is provided for informational purposes only and shall not create a warranty of any kind."
notes: "pdfinfo CreationDate: Tue Mar 1 18:31:54 2022 UTC; ModDate: Tue Mar 1 18:31:57 2022 UTC; Pages: 9."
---
# Designing for Deletion: Tactics for Building an Effective Framework

<!-- page 1 -->

Designing for Deletion:

Palantir Technologies
→ palantir.com

Tactics for Building an Effective
Framework

March 2022

→ palantir.com

Copyright © 2022
Palantir Technologies Inc.
All Rights Reserved.

Copyright © 2022 Palantir Technologies Inc. ("Palantir"). All right reserved. The information in this document is proprietary and confidential, and includes
certain Palantir trade secrets. Unauthorized disclosure to any third party is strictly prohibited. The content provided herein is provided for informational
purposes only and shall not create a warranty of any kind.

<!-- page 2 -->

Designing for Deletion:

Palantir Technologies
→ palantir.com

Tactics for Building an Effective
Framework

Palantir Explained №6
Whitepaper — March 2022

TAKEAWAY

INTRODUCTION

—— At Palantir, we strive to
build the world’s leading
platforms to fascilitate
data-driven decision-making and enable intelligent
business outcomes. We are
commited to providing our
customers with cutting-edge
tools that enable them to
comply with applicable data
protection obligations and
help them elevate industry
standards as privacy leaders
in their respective fields.

As individuals become increasingly concerned with how,
where, and for what purpose their personal data is stored, deletion has emerged as a central theme within the data protection
discourse. Although privacy laws typically include provisions on
topics such as necessity, purpose limitation, data minimisation
and, in the case of the EU General Data Protection Regulation
(GDPR), the 'right to be forgotten,' many organisations struggle
to translate legal and normative expectations into practice.
In this white paper, we explain what deletion means, why it matters, and what challenges exist in setting up a world-class approach. We share what we’ve learned from
working with some of the most important institutions around the world, and highlight
best practices that help our customers meet their deletion obligations in their dayto-day work.

Copyright © 2022 Palantir Technologies Inc. ("Palantir"). All right reserved. The information in this document is proprietary and confidential, and includes
certain Palantir trade secrets. Unauthorized disclosure to any third party is strictly prohibited. The content provided herein is provided for informational
purposes only and shall not create a warranty of any kind.

<!-- page 3 -->

Designing for Deletion:
Tactics for Building an Effective Framework
Palantir Explained №6
Whitepaper — March 2022

SECTION 01

What Deletion
Means →

TAKEAWAY

—— Understanding what
data an organisation
holds, how it’s structured,
and how it is processed in
accordance with specific
regulatory requirements is
a complex task.

SECTION 02

What Deletion
is Not →

TAKEAWAY

—— Two concepts that
are commonly invoked
in the context of deletion
but are not ambiguous
with it are Archiving and
Anonymisation.

Deletion is the process of making data less accessible in a system over time. The
term process is important here. Deletion typically happens in stages: First, front-end
user access is removed. Then, as soon as an organisation has verified which data is
eligible, deletion of qualifying data can begin. Finally, the organisation must then wait
for the deletion process to complete, which can take time, depending on the deletion process chosen. At the same time, organisations must design a technical and
organisational process capable of accomodating human and machine error along
the way. This also means that organisations must ensure deletion remains reversible
for a certain predefined period of time.
The end goal is deletion though this can take different forms: 'Hard deletion', which
makes data irreversibly inaccessible, or 'soft deletion' which means the data still
lives on the database but has been rendered inaccessible. There is no one-size-fitsall approach to deletion. How 'deleted' data needs to be in practice depends on the
context of processing, as well as the sensitivity at hand. Often, it is neither technically possible nor operationally feasible to hard delete data all at once.
Understanding what data an organisation holds, how it’s structured, and how it is
processed in accordance with specific regulatory requirements is a complex task.
Ultimately what matters most has less to do with the deletion process than ensuring
the result: when data is deleted, it must no longer be possible to process it.

Deletion vs. Archiving: It is important to thoroughly define what data ought to be
deleted as opposed to archived. In some cases archiving data instead of deleting it
might be necessary to meet regulatory requirements. Archiving data can also serve
as an intermediary step before deleting data, or what the UK Information Commissioner’s Office (ICO) has described as putting information 'beyond use.' Archived
data will, however, typically be subject to the same data protection requirements
as production data, even if removing frontend access to the data reduces the risk
associated with processing that data. However, if the stated purpose is to make data
irreversibly irretrievable, deletion is the only viable route. It is important to understand whether removing frontend access to data is sufficient or whether data ought
to be purged from source systems entirely.
Deletion vs. Anonymisation: Anonymisation is not the same as deletion. The EU
GDPR, for instance, requires controllers to have a legal basis for turning personal
data into anonymised data. There are also substantial risks to anonymising data,
such as when an organisation claims to have anonymised data (i.e., it is no longer
possible to re-identify the person behind the data), but in fact only pseudonoymised
the data (i.e., the data, either in and of itself, or in combination with other data, is
still able to uniquely identify a person). In the latter case, the pseudonoymised data
remains subject to the same data protection requirements as directly identifiable
data. While anonymisation, or rather de-identificaton, is an important tool in the data
protection toolkit - and you can learn more about the variety of ways in which our
enterprise platform Palantir Foundry facilitates anonymisation here - it is not equivalent to deletion and hence also cannot be pursued as an alternative.

Copyright © 2022 Palantir Technologies Inc. ("Palantir"). All right reserved. The information in this document is proprietary and confidential, and includes
certain Palantir trade secrets. Unauthorized disclosure to any third party is strictly prohibited. The content provided herein is provided for informational
purposes only and shall not create a warranty of any kind.

<!-- page 4 -->

Designing for Deletion:
Tactics for Building an Effective Framework
Palantir Explained №6
Whitepaper — March 2022

SECTION 03

Why Deletion
Matters →

TAKEAWAY

—— Disjointed or incomplete
deletion practices not only
expose an organisation to
the risk of serious legal and
financial consequences,
but can also jeopardise
trust with other businesses,
stakeholders, and the
general public.

SECTION 04

What Makes Deletion
Challenging →

TAKEAWAY

—— Both a technical and an
organisational challenge,
there is no one-size-fits all
approach to deletion. Above
all, it requires knowledge of at
least the processing purpose,
nature, and sensitivity of data
at hand.

Deletion is an important aspect of data minimisation and storage limitation, which
are core principles in most data protection frameworks. Many data protection laws
specifically outline the responsibility of controllers to limit the processing of personal data to that which is necessary and proportional to achieve a legitimate processing purpose. These laws often also afford individuals, often referred to as 'data
subjects', with certain deletion rights. A notable example of this kind of right is
found in the GDPR, where data subjects have the right to request the erasure of
personal data
Deletion also plays an important role in auditing and accountability. It is in an organisation’s best interest to be able to consistently monitor and report what needs to be
deleted, by whom, and at what cadence. When working with our partners, we recommend they establish a clear understanding of what these expectations are as early
as possible to ensure the deletion process is structured to meet these demands.
Disjointed or incomplete deletion practices not only expose an organisation to the
risk of serious legal and financial consequences, but can also jeopardise trust with
other businesses, stakeholders, and the general public. In certain cases, storing data
longer than necessary can have lasting and devastating consequences for individuals, as the mere presence of an individual’s data in a system can have significant
legal effects, such as in the context of law enforcement.

Both a technical and an organisational challenge, there is no one-size-fits all
approach to deletion. Above all, it requires knowledge of at least the processing purpose, nature, and sensitivity of data at hand. Deletion also typically doesn’t happen
all at once. More commonly, it is a process whereby data progressively becomes less
and less accessible to users, ranging from removing data access on the frontend to
making data irreversibly irretrievable on the backend.
There are several important questions businesses must consider when preparing for
deletion. Beyond understanding what data needs to deleted when and by whom, it
is also important to clarify to what extent deletion needs to be approved by individuals or can be automated. Organisations also need to consider how metadata about
deletion will be captured and retained as they typically need to provide at least some
proof of process upon request to demonstrate regulatory requirements have been
met, such as when responding to data subject requests.
As organisations begin to plan and design deletion procedures, we recommend
they involve relevant teams for review and implementation as early as possible.
Ideally this process should be thoughtfully considered at the beginning of each new
processing operation; however, organisations should also structure their deletion
workflows such that they can flexibly accommodate both ad hoc ingestions and also
deletion requests, such as the 'right to be forgotten' requests under the EU GDPR.

Copyright © 2022 Palantir Technologies Inc. ("Palantir"). All right reserved. The information in this document is proprietary and confidential, and includes
certain Palantir trade secrets. Unauthorized disclosure to any third party is strictly prohibited. The content provided herein is provided for informational
purposes only and shall not create a warranty of any kind.

<!-- page 5 -->

Designing for Deletion:
Tactics for Building an Effective Framework
Palantir Explained №6
Whitepaper — March 2022

SECTION 05

Best Practices
for Deletion →
Questions to ask when
creating or evaluating your
deletion processes:

When considering how to structure or amend your own deletion processes, we
recommend first working through the following regulatory, logistical, and technical
questions to ensure a holistic evaluation.

Regulatory Considerations:
01

What are the regulatory frameworks surrounding the data? Does deletion unilaterally apply to the entire datasource or solely certain properties thereof? Do
different rules apply to data being processed in different jurisdictions?

02

Could there be cases where ad-hoc entries could be exempt from deletion
due to exceptions? Does some data need to be archived instead?

03

How can we capture metadata about deletion and provide a proof of concept
to demonstrate relevant regulatory requirements, such as data subject deletion requests, can be met?

Logistical Planning for Deletion at Ingestion:
01

Seeking to minimize sensitive data handling and reduce risk exposure, what
datasets need to be ingested to begin with? Is the data ingested incrementally
or wholesale?

02

How are the datasets structured? Are they joined with any other data sources?
If so, what legal and data handling requirements apply to those data sources?

03

Would ad hoc deletion requests affect the integrity of the core dataset? If so,
how will subdataset level deletion be organised? How should downstream
datasets be configured to take future deletions into consideration?

TAKEAWAY

—— The intricacy of deletion
means that thorough
processes need to be put in
place. We recommend tackling such questions as early
as possible as it is incrementally harder to implement
deletion guidelines after data
infrastructures are created
in a new system. We suggest
approaching the process in
a tiered approach, while
involving the right teams from
across the organisation such
as legal, IT administrators and
privacy experts, along the way.

Technical Implementation:
01

Does the deletion require manual user approval, or should it be automated
based on a given propriety (e.g., temporal requirement for data retention
based on ingestion date)?

02

If the deletion is manual, which metadata needs to be captured to identify
what (e.g., retention date) and who (e.g., ad hoc request) triggered the deletion, and if the deletion was successfully completed in practice? Define which
teams/roles will need to be in charge of data deletion and how reporting ought
to be conducted.

03

Is the deletion purpose to prevent users from being able to access the
information (soft delete) or does it need to be wiped from the source system
entirely (hard delete)?

04

What steps can be taken to make the process replicable and future proof?

Copyright © 2022 Palantir Technologies Inc. ("Palantir"). All right reserved. The information in this document is proprietary and confidential, and includes
certain Palantir trade secrets. Unauthorized disclosure to any third party is strictly prohibited. The content provided herein is provided for informational
purposes only and shall not create a warranty of any kind.

<!-- page 6 -->

Designing for Deletion:
Tactics for Building an Effective Framework
Palantir Explained №6
Whitepaper — March 2022

SECTION 06

Sample Deletion
Workflow →

01

Data Regulatory
Frameworks:

Define what your organisation will
be held accountable for by law (EU/
UK GDPR, California Consumer
Privacy Act (CCPA), etc).

02

Datasource
Infrastructure:

Identify how data sources are
structured to optimise the deletion
process in order to meet regulatory
requirements.

03

Dataset
Structure(s):

Understand how datasets are
structured and whether different
retention dates may apply to data at
the sub-dataset level.

04

Data
Integration(s):

Understand both the cadence of
ingestion and schemas of data
sources and whether or not data is
merged with other sources.

05

Data
Retention:

06

Data
Governance:

Determine what criteria will make
data eligible for deletion, the frequency
at which deletions will need to be run,
and under what circumstances data
may need to be retained longer.
Designate a dedicated team who will
be put in charge of deletion processes.
Further pinpoint what type of auditing
metadata will be required to fulfill
oversight requirements.

Copyright © 2022 Palantir Technologies Inc. ("Palantir"). All right reserved. The information in this document is proprietary and confidential, and includes
certain Palantir trade secrets. Unauthorized disclosure to any third party is strictly prohibited. The content provided herein is provided for informational
purposes only and shall not create a warranty of any kind.

<!-- page 7 -->

Designing for Deletion:
Tactics for Building an Effective Framework
Palantir Explained №6
Whitepaper — March 2022

SECTION 07

Deleting
Data from Palantir
Platforms →

TAKEAWAY

—— Ensuring a robust
detection protocol will make
deletion processes faster,
simpler, and more secure.
We understand that deletion can take many different
forms, and we work with each
and every partner to define
the infrastructure that will
support the process and
transgress the data lineage
of all the data processed
through our platforms.

Deletion has many nuances and we are dedicated to working with every partner to
define the right models to support deletion processes. One critical aspect of developing custom workflows is ensuring their sustainability and replicability as needs
change over time.
However, we recognise that deletion is only one piece of the puzzle. With organisations oftentimes integrating sources from various, disparate data systems, the
concept of data detection becomes all the more important to make sure deletion
is in fact, adequately applied across all applicable data points. To this end, we have
developed technical features aimed at easing the burden often felt by governance
teams that have to rely on technical teams to find data across databases. These
tools scan existing or new integrations for specific regex content and can not only
automatically apply access control markings to sensitive datasets, but can also
enable platform administrators to be notified of these findings in an automated
fashion.
Ensuring a robust detection protocol will make deletion processes faster, simpler,
and more secure. We understand that deletion can take many different forms, and
we work with each and every partner to define the infrastructure that will support
the process and transgress the data lineage of all the data processed through our
platforms.
Governance teams must be able to work through deletion processes while still
retaining oversight on which personnel have access to what data across a given
organisation. This has proven to be particularly critical for healthcare organisations
during the COVID-19 pandemic as they worked together to bring data from various different systems and make it available to a variety of decision makers across
organisations. Such practices can be facilitated by purpose based access controls,
a central tenant of our work that we’ve outlined on our blog.

Copyright © 2022 Palantir Technologies Inc. ("Palantir"). All right reserved. The information in this document is proprietary and confidential, and includes
certain Palantir trade secrets. Unauthorized disclosure to any third party is strictly prohibited. The content provided herein is provided for informational
purposes only and shall not create a warranty of any kind.

<!-- page 8 -->

Designing for Deletion:
Tactics for Building an Effective Framework
Palantir Explained №6
Whitepaper — March 2022

SECTION 08

Case Study:
What Deletion Looks
Like in (hypothetical)
Practice →

To illustrate the deletion process in action, we can outline a notional example of a
standard implementation project that we could work on with one of our partners.
Let's assume that our partner here is a large European business in the financial
industry. This customer needs to process personal data in accordance with the
requirements of the GDPR, and therefore must be able to regularly delete personal
data in both a streamlined and ad hoc fashion, to accommodate both normal deletion procedures as well as individual 'right to be forgotten' (RTBF) requests. Note
that the data not only needs to be removed from source systems, but deletion must
also propagate to systems downstream.
To ensure our partner can meet deletion requirements in practice, we agree to pursue a multi-stage approach including both automation and human review strategies
within the core workflow. The success of this approach relies on striking the right
balance between the two: using automation contributes to ensuring the consistency
and completeness of deletion, while building in human review and approvals adds
appropriate checks and balances throughout.
The stages are as follows:
01

Triage RTBF requests with eligibility logic for each application. Deletion
requests are processed based on rules and/or restrictions with handling
data. For instance, some data may not be deleted due to a legal hold, or other
account information may not be deleted if it was active.

02

Locate and review impacted data for deletion. This step is critical for facilitating the review and data owner approval of all data that will be affected by
the deletion process in their respective data systems. For complex pipelines,
this means ensuring that the impact of deletion on any data upstream and/or
downstream is analysed and approved by the relevant subject matter experts
before the data can be removed.

03

Orchestrate the write-back to core source systems as soon as all the reviews
are completed. Note that this requires connection to all the source systems
with carefully tailored write permissions. Relevant scripts are then automated
to sequentially conduct deletions throughout source systems and thus fully
remove any artefacts still referencing the yet-to-be-deleted data.

04

Enable continuous monitoring of existing data by conducting regular searches
on the tables with data deleted to flag if any data re-enters the system. This
may occur for many reasons, e.g., the deletion was not successful, other
source systems still contain the content that was supposed to be deleted, etc.

05

Document RTBF requests and subsequent deletion processes. This can then
be used to provide regulators and auditors with the opportunity to review the
effectiveness of deletion processes across the platform.

Copyright © 2022 Palantir Technologies Inc. ("Palantir"). All right reserved. The information in this document is proprietary and confidential, and includes
certain Palantir trade secrets. Unauthorized disclosure to any third party is strictly prohibited. The content provided herein is provided for informational
purposes only and shall not create a warranty of any kind.

<!-- page 9 -->

Designing for Deletion:
Tactics for Building an Effective Framework
Palantir Explained №6
Whitepaper — March 2022

SECTION 09

Conclusion →

—— Defining and implementing the right deletion framework
isn’t simple. For many organisations working across complex
jurisdictions, deleting data consistently and completely often
requires far more than a five stage process. However, defining
and implementing a deletion framework enables organisations
to reduce their overall risk exposure and to continuously
review and improve upon existing procedures, thus ensuring
any lessons learnt are fed back into the process by design. At
Palantir, we’re dedicated to collaborating with our customers
across industries to help define the right models for supporting
thorough, compliant deletion processes.
Whether working in Foundry or Gotham, we are proud to
provide our customers with cutting-edge tools that enable
them to comply with applicable data protection obligations
and become established privacy leaders in their industries. To
learn more about how Palantir helps customers transform their
business and meet their data protection requirements, please
reach out to us at business@palantir.com.

Copyright © 2022 Palantir Technologies Inc. ("Palantir"). All right reserved. The information in this document is proprietary and confidential, and includes
certain Palantir trade secrets. Unauthorized disclosure to any third party is strictly prohibited. The content provided herein is provided for informational
purposes only and shall not create a warranty of any kind.
