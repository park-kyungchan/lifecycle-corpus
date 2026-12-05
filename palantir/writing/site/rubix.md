---
title: "Rubix"
source_url: "https://www.palantir.com/rubix/"
publisher: "Palantir (palantir.com)"
kind: "site"
date_published: "2025-04-10"
date_copied: "2026-12-05"
content_type: "contentful __NEXT_DATA__ -> markdown"
raw_sha256: "b1975b2aa566d49d29330e9e2a9c66dd06f432bb398e1de0687b0ecd84c58ce3"
extractor: "tools/pages.py site 48504e6575046e380d17d4886ee186243cc6472f86ebaefbc3ce1df46228409c"
authenticity: "host www.palantir.com (Contentful space xrfr7uokpv1b)"
use_restriction: "none"
notes: "Rendered from __NEXT_DATA__ props.pageProps.page; publisher prose and links preserved."
---
# Rubix

Rubix: A hardened Kubernetes infrastructure platform, engineered for mission-critical programs across diverse infrastructure form factors.

### Rubix

Powered by Apollo™

## Palantir's hardened Kubernetes platform, engineered for mission-critical programs across diverse form factors.

# Advancing Federal Missions

The backbone of Palantir's FedRAMP High, DOD DISA IL-5/IL-6, and CMMC authorizations.

Powering workloads across DoD, Intel, Law Enforcement, Civil, and Health agencies, from cloud to tactical edge.

## Simplify Kubernetes Operations

This powerful integration significantly reduces operational costs and complexity.

Rubix leverages Palantir’s Apollo to revolutionize Day-2 operations with autonomous deployments, cross-network operations, and dynamic software packaging for restricted or offline environments.

# Why Rubix

## Designed for Day-2 Operations

Rubix is a battle-tested, highly opinionated version of open-source technology, perfected over years of iteration by Palantir for superior scalability and reliability.

Designed for scalable day-2 operations, Rubix ensures your infrastructure remains robust, secure, and efficient, all while being manageable by a small team.

## Informed Technology Choices

Day-2 operational challenges should guide your technology choices from day 0. Rubix, powered by Apollo, meets these challenges head-on, transforming your Kubernetes operations and reducing costs.

Discover how Rubix and Apollo can simplify infrastructure management and enhance operational efficiency.

## Optimized Kubernetes Platform

Rubix is hardened and fine-tuned to enhance security, stability, and performance. It meets stringent accreditation standards by default, ensuring a secure and compliant infrastructure.

## Build Once, Run Anywhere

Rubix provides developers with a reliable and uniform infrastructure across different environments and providers, ensuring their software operates seamlessly.

## Efficient Operations, Minimal Overhead

Rubix allows the deployment, operation, and maintenance of numerous environments with a minimal number of operators, significantly reducing operational overhead.

### Rubix App Platform

Rubix App Platform is a carefully configured Linux and Kubernetes system designed for security, stability, and scalability.

### Open-Source Flexibility

### Rubix App Platform is not a custom or proprietary Linux or Kubernetes distribution.

### Instead, it uses open-source or commercial off-the-shelf (COTS) Linux and Kubernetes distributions, configured to meet stringent security and compliance standards.

### Linux & Kubernetes Synergy

### To ensure optimal performance and security, Rubix App Platform requires both the Linux OS and Kubernetes distribution to be used together.

### Everywhere Deployment

### Supports a variety of infrastructure providers, including AWS, Azure, GCP, VMWare vSphere, Oracle Cloud, and bare metal.

### Compliance & Security

### The Kubernetes compliance operator helps harden and secure both the OS and Kubernetes.

### Deployment & Orchestration

### Leverages [Palantir Apollo](https://www.palantir.com/docs/apollo)’s first-class deployment and orchestration tools to manage infrastructure and software across varying complex environments.

### Rubix Control Plane

The Rubix control plane offers scalable security and development infrastructure in austere environments, with config translation.

### FIPS-Validated Envoy

### Utilizes FIPS validated end-to-end encryption for both ingress and intra-environment network traffic.

### Secure-by-Default Networking

### Deny-by-default firewalls, operating on the principles of least-privileged access, ensure only explicitly permitted traffic is allowed.

### Secure Integration & Connectivity

### Seamlessly supports trusted ingress and egress to known destinations and dynamic networks (e.g., Starlink), with BCAP integration.

### Simplified APIs

### Streamlined API for managing Kubernetes network policies, ingress, and egress proxies, providing an intuitive and secure framework for implementing development practices.

### Open, Best-in-Class Networking

### Leverages industry-standard, open-source container networking components like Cilium, Envoy, Cert-Manager, and Vault to deliver robust network security and PKI management.

### Dynamic Cloud Provisioning

### Rubix offers dynamic Terraform controls for on-demand provisioning of cloud-based blob storage across major cloud providers. By default, all cloud resources are created with compliance-enforced controls.

### Ensuring Tactical Reliability

### In tactical environments, Rubix employs advanced resource prioritization to safeguard critical infrastructure. Its high fault tolerance ensures rapid recovery from hardware failures, maintaining operational integrity under challenging conditions.

### Data Security and Redundancy

### Rubix control plane ensures that all data and storage interfaces are protected with robust encryption and data redundancy, ensuring fault tolerance and data integrity.

### Dynamic Cloud Scaling

### The Rubix control plane provides compute isolation and guarantees for all applications deployed via Rubix, whether in the cloud or at the edge. Applications can dynamically scale GPU and CPU resources across cloud environments.

### Reliable Performance

### The Rubix control plane is highly available without interruptions during major version upgrades. It is continuously updated to ensure safe and reliable feature delivery.

# More Features

## Immutable Node Assumption

Rubix App Platform operates under the assumption that nodes are immutable. Patches and updates to the kernel, OS, and Kubernetes node are applied by updating the host image and restarting the host. This approach ensures that all nodes remain consistent and secure, minimizing the risk of configuration drift and vulnerabilities.

## Application and Service Availability

Rubix uses Kubernetes PodDisruptionBudgets (PDBs) to manage application availability. The RCP enforces limited node drainage delays, forcibly evicting blocking pods after a set time to ensure updates and patches are applied without major impact on service availability.
