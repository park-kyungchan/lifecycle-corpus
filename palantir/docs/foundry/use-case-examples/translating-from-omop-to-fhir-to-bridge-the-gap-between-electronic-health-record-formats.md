---
title: "Documentation | Health care > Translate from OMOP to FHIR to bridge the gap between electronic health record formats"
source_url: "https://www.palantir.com/docs/foundry/use-case-examples/translating-from-omop-to-fhir-to-bridge-the-gap-between-electronic-health-record-formats/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Translating from OMOP to FHIR to bridge the gap between electronic health record formats

> Industry Sector: **Health Care**
>
> Business Function: **Research & Development**

Flexibly convert between Observational Medical Outcomes Partnership (OMOP) and Fast Healthcare Interoperability Resources (FHIR) formats for healthcare data to allow researchers and clinicians to access the data in the format that is most valuable and familiar to them.

## Challenge

Having flexibility between Clinical Data Management (CDM) systems for Electronic Health Record (EHR) data is essential to healthcare organizations as it bridges the gap between analytical Real World Evidence (RWE) workflows and operational clinical ones. Of the many CDMs out there, OMOP and FHIR are widely used, yet have very different formats and serve fairly different purposes. Users who are familiar interacting with FHIR may not be familiar with OMOP, and vice versa.

## Solution

The OMOP to FHIR mapping allows us to convert between the two out of the box, via a series of templatized Foundry transforms.

![Translating from OMOP to FHIR to Bridge the Gap Between Electronic Health Record Formats](/docs/resources/foundry/use-case-examples/diagram-translating-from-omop-to-fhir-to-bridge-the-gap-between-electronic-health-record-formats.jpg)

### Stakeholders and user groups

* Researchers
* Clinical Practitioners

## Impact

A large medical research agency was able to collect EHR data from a large number of hospitals and safely convert it to OMOP and then to FHIR using this approach, from which it was used in a wide range of RWE and clinical workflows.

## How it works

The OMOP-to-FHIR connector is a series of transforms that map the OMOP specification into the FHIR specification (links below). There is some loss of fidelity between the two formats, but it provides a good basis for understanding the OMOP data and can be further refined as necessary.

* OMOP - Maintained by OHDSI (https://www.ohdsi.org/data-standardization/the-common-data-model/)
* FHIR - Maintained by HL7 (https://www.hl7.org/fhir/overview.html)

Want more information on this use case? Looking to implement something similar? [Get started with Palantir. ↗](https://www.palantir.com/contact/get-started/)
