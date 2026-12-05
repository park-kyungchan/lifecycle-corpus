---
title: "Palantir Information Security"
source_url: "https://www.palantir.com/information-security/"
publisher: "Palantir (palantir.com)"
kind: "site"
date_published: "2023-02-24"
date_copied: "2026-12-05"
content_type: "contentful __NEXT_DATA__ -> markdown"
raw_sha256: "959ec6a689280beb2ad9c88b555c9c48899d71b71bbe2ba958c00631a8be598a"
extractor: "tools/pages.py site 48504e6575046e380d17d4886ee186243cc6472f86ebaefbc3ce1df46228409c"
authenticity: "host www.palantir.com (Contentful space xrfr7uokpv1b)"
use_restriction: "none"
notes: "Rendered from __NEXT_DATA__ props.pageProps.page; publisher prose and links preserved."
---
# Palantir Information Security

At Palantir, we’re passionate about solving real-world problems. Our software has been used to stop terrorist attacks, develop new medicines, gain an edge in global financial markets, combat child trafficking, and more.

### InfoSec at Palantir

At Palantir, we’re passionate about solving real-world problems. Our software has been used to stop terrorist attacks, develop new medicines, gain an edge in global financial markets, combat child trafficking, and more.

### Given the critical work performed on our platforms, information security is our lifeblood.

### Our industry-leading InfoSec team works tirelessly to stay ahead of adversaries by hunting for sophisticated threats, thwarting changes in their tactics, and immediately eradicating risks.

## The Information Security Program at Palantir has three core objectives.

### 01/

### **Make Palantir safer.**

### 02/

### **Make our customers safer.**

### 03/

### **Make the world safer.**

### Compliance and Accreditation

Our customers rely on Palantir to power their most critical work, and we’re
dedicated to building platforms they can trust. Our cloud offerings are managed,
standardized, tested, and externally audited, with robust access controls that scale
to meet customer demand.

Palantir is an active member of the [Vendor Security Alliance](https://www.vendorsecurityalliance.org/), an organization
improving information security across vendors and PaaS and SaaS solution
providers, and a partner with [SpecterOps](https://blog.palantir.com/palantir-specterops-partnership-288d06f7136d), a leader in red team operations.

For more information on compliance, accreditation, and trust, please visit our [Trust Portal](https://palantir.safebase.us/).

**Compliance Overview**

Our cloud platform’s infrastructure, applications, and operations have been
developed to comply and align with some of the most rigorous legal and regulatory
requirements in industries today, including:

SSAE 18/ISAE 3000 Service Organization Control (SOC):

- SOC 1, Type 2
- SOC 2, Type 2 (Security, Confidentiality, and Availability)
- SOC 3

International Organization for Standardization (ISO), including but not limited to:

- ISO 27001
- ISO 27017
- ISO 27018
- ISO 9001

NIST 800-53 and NIST 800-171, including control sets for the following baselines:

- FedRAMP High
- FISMA High
- Impact Level 2 DoD SRG
- Impact Level 5 DoD SRG
- Impact Level 6 DoD SRG
- CMMC

And others, including:

- Cyber Essentials Plus
- NCSC Cloud Security Principles
- NHS Digital Data Security and Protection Toolkit
- GDPR
- Web Content Accessibility Guidelines (WCAG) 2.2, Section 508 and EN 301 549
- Esquema Nacional de Seguridad (ENS)
- Trusted Information Security Assessment Exchange (TISAX)

Additionally, Palantir has extensive experience helping our customers meet specific regulatory and industry requirements. Our software provides functionality that customers can configure and operate to meet requirements such as those arising from:

- SOC 1 / ISAE 3402
- GxP
- CCPA
- CJIS
- HIPAA
- ITAR

For more information on compliance, accreditation reports, and trust, please visit our [Trust Portal](https://palantir.safebase.us/).

### Open Source Contribution

As part of our commitment to make the world safer, our InfoSec team embraces an [open-source first policy](https://blog.palantir.com/palantir-and-open-source-software-815a9bd40392) to help the larger InfoSec community better guard against attacks on their own software.

**Our software and internal tools are built around open-source tools, and we contribute prolifically to the open-source community through bug fixes, improvements, and developer tooling. **

We're also proud to partner with SpecterOps, a cybersecurity company that shares our commitment to OSS. We frequently tell the stories behind our open-source contributions on our company blog. The posts below offer a good starting point:

Blog Posts

- [Windows Privilege Abuse: Auditing and Detection](https://blog.palantir.com/windows-privilege-abuse-auditing-detection-and-defense-3078a403d74e?source=---------3------------------)
- [Tampering with Windows Event Tracing: Background, Offense, and Defense](https://medium.com/palantir/tampering-with-windows-event-tracing-background-offense-and-defense-4be7ac62ac63?source=---------5------------------)
- [Auditing with osquery Part Two: Configuration and Implementation](https://medium.com/palantir/auditing-with-osquery-part-two-configuration-and-implementation-87a8bba0ef48?source=---------6------------------)
- [Auditing with osquery Pary One: Introduction to the Linux Audit Framework](https://medium.com/palantir/auditing-with-osquery-part-one-introduction-to-the-linux-audit-framework-217967cec406?source=---------7------------------)
- [Alerting and Detection Strategy Framework](https://medium.com/palantir/alerting-and-detection-strategy-framework-52dc33722df2?source=---------17------------------)
- [Osquery Across the Enterprise](https://medium.com/palantir/osquery-across-the-enterprise-3c3c9d13ec55?source=---------18------------------)
- [Windows Event Forwarding for Network Defense](https://medium.com/palantir/windows-event-forwarding-for-network-defense-cb208d5ff86f?source=---------20------------------)

Github Repositories

- [Windows Event Forwarding Guidance](https://github.com/palantir/windows-event-forwarding)
- [Osquery Configuration](https://github.com/palantir/osquery-configuration)
- [Alerting and Detection Strategy (ADS) Framework](https://github.com/palantir/alerting-detection-strategy-framework)

### Penetration Testing

We perform biannual penetration tests to ensure our backing infrastructure and operations meets the highest security standards.

**Current or prospective customers can reach out to Palantir to learn more about our security assessments. Customers who would like to perform their own penetration tests can do so under certain conditions, provided the tests are scheduled at least seven days before the start of an engagement.**

The following types of customer-initiated security-assessment activities are permitted:

- Port scanning and banner grabbing.
- Fuzzing, automated vulnerability scanners, or manually run tools against your own Palantir deployment infrastructure.
- Fuzzing, automated vulnerability scanners, or manually run tools against your own Palantir deployment web applications.
- Testing alerting and detection strategies in your tenant, assuming dedicated tenancy.
- Attempting to break out from process sandboxing or containerization

The following types of security assessment activities are strictly prohibited:

- Attempting to perform any denial of service attacks.
- Targeting resources or data unrelated to your tenant.
- Social engineering, phishing, or other employee-targeted attacks.
- Performing attacks against non-tenant infrastructure, resources, personnel, or data.
- Moving beyond proof of concepts for code execution, container escape, or lateral movement scenarios.

## **Reporting Security Issues**

If you've identified a potential security flaw in our infrastructure or software, please [let us know](https://www.palantir.com/responsible-disclosure) within 24 hours using [GPG encryption](https://www.palantir.com/.well-known/security.txt). We'll triage the issue and get back to you within three business days.

## **Careers**

The Information Security team is Palantir's first line of defense. We're engineers, analysts, and operators committed to making the world a safer place — and we're hiring.

[See Open Positions](https://www.palantir.com/careers/#open-positions)
