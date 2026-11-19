---
title: "Ontology SDK > Overview"
source_url: "https://www.palantir.com/docs/foundry/ontology-sdk/overview"
raw_html: "sources/19-www-palantir-com-docs-foundry-ontology-sdk-overview.html"
text_file: "text/19-www-palantir-com-docs-foundry-ontology-sdk-overview.txt"
category: "Ontology SDK (OSDK)"
prev_page: "Overview (https://www.palantir.com/docs/foundry/dev-toolchain/overview/)"
next_page: "Java > Java OSDK (https://www.palantir.com/docs/foundry/ontology-sdk/java-osdk/)"
summary: "The Ontology Software Development Kit (OSDK) allows you to access the full power of the Ontology directly from your development environment. The..."
---
![OSDK overview header image.](https://www.palantir.com/docs/resources/foundry/ontology-sdk/osdk-overview-hero.png)

# Ontology SDK (OSDK)

The Ontology Software Development Kit (OSDK) allows you to access the full power of the Ontology directly from your development environment. The OSDK supports npm for TypeScript, pip or Conda for Python, Maven for Java, and OpenAPI spec for any other language.

By treating Foundry as your backend, you can leverage the Ontology's robust ability to perform high-scale queries and Foundry writeback alongside granular governance controls to accelerate the process of securely developing applications that can power your organization.

To create and manage OSDK applications, use [Developer Console](https://www.palantir.com/docs/foundry/developer-console/overview/). This section covers SDK-specific reference documentation.

![The demo app setup page shows example code and documentation.](https://www.palantir.com/docs/resources/foundry/ontology-sdk/osdk-demo-app.png)

## OSDK benefits

The OSDK was built to provide several primary benefits:

* **Accelerated development:** With the OSDK, you can quickly start developing applications backed by the Foundry Ontology. By enabling ergonomic access to Ontology APIs, the OSDK allows you to read and write back to the Ontology with minimal code.
* **Strong type-safety:** The functions and types generated for the OSDK are based on just the subset of the Ontology relevant to you. Types and functions are generated from your Ontology, allowing you to query and explore your Ontology directly in your editor.
* **Centralized maintenance:** As the Ontology is built and managed centrally in Foundry, you can focus on application building and decrease the typical maintenance burden required to build a data foundation.
* **Secure by design:** The OSDK uses a token that is scoped only to the ontological entities you want your application to access, in addition to the user's own permissions to the data.

> **Warning: Read-time enforcement only**
> Row and column access controls (including [restricted views](https://www.palantir.com/docs/foundry/security/restricted-views/), [object security policies](https://www.palantir.com/docs/foundry/object-permissioning/object-security-policies/), and [property security policies](https://www.palantir.com/docs/foundry/security/property-security-markings/)) filter what a user can read through the OSDK. Users can never read data they are not authorized to see. These controls do not extend to the OSDK response payload or to anything your application does with the data. To keep data protected as it flows downstream, pair these controls with a [marking](https://www.palantir.com/docs/foundry/security/markings/) or [Classification-based Access Control](https://www.palantir.com/docs/foundry/security/classification-based-access-controls/). For the full model, see [Access control propagation](https://www.palantir.com/docs/foundry/security/access-control-propagation/).

Additionally, TypeScript bindings for frontend development provide a convenient way for developers to quickly build React applications on top of Foundry.

![The Developer Console interface displays the Application SDK overview panel.](https://www.palantir.com/docs/resources/foundry/ontology-sdk/osdk-overview.png)

The generated code uses metadata about your Ontology, including property names and descriptions. You can view this metadata directly in your editor.

## Getting started

If you define your Ontology in code rather than in the UI, consider creating a [SuperRepo](https://www.palantir.com/docs/foundry/superrepo/overview/) instead of following the steps below. A SuperRepo suits an Ontology and application that evolve together and that you want versioned and released as a single artifact. In a SuperRepo, your object types, links, and actions are declared with [Ontology-as-code](https://www.palantir.com/docs/foundry/superrepo/core-concepts/#ontology-as-code) in the same repository as your [functions](https://www.palantir.com/docs/foundry/functions/overview/) and frontend. The OSDK is generated locally and regenerated whenever those definitions change, so you can extend the Ontology and consume the new types within a single edit-and-preview loop, without republishing an SDK version between each change.

To build an application with the OSDK:

1. [Create a new application](https://www.palantir.com/docs/foundry/developer-console/create-application/) in Developer Console
2. Bootstrap your application using one of the language-specific guides:
   * [TypeScript](https://www.palantir.com/docs/foundry/developer-console/how-to-bootstrapping-typescript/) (or [add OSDK to an existing TypeScript application](https://www.palantir.com/docs/foundry/developer-console/how-to-add-to-existing-typescript/))
   * [Python](https://www.palantir.com/docs/foundry/developer-console/how-to-bootstrapping-python/)
   * [Java](https://www.palantir.com/docs/foundry/developer-console/how-to-bootstrapping-java/)
3. Optionally, [host your application on Foundry](https://www.palantir.com/docs/foundry/developer-console/deploy-custom-application-on-foundry/)

If you have an existing application that was bootstrapped without an OSDK, refer to [Add an OSDK to a bootstrapped repository](https://www.palantir.com/docs/foundry/ontology-sdk/add-osdk-to-bootstrapped-repository/) for integration instructions.

You can also use the OSDK within [compute modules](https://www.palantir.com/docs/foundry/compute-modules/osdk-integration/) to interact with Foundry ontology objects from containerized applications.

## SDK references

This section contains language-specific API reference documentation:

* [Java OSDK](https://www.palantir.com/docs/foundry/ontology-sdk/java-osdk/)
* [Python OSDK](https://www.palantir.com/docs/foundry/ontology-sdk/python-osdk/)
* [Python OSDK migration guide](https://www.palantir.com/docs/foundry/ontology-sdk/python-osdk-migration/)
* [TypeScript OSDK](https://www.palantir.com/docs/foundry/ontology-sdk/typescript-osdk/)
* [TypeScript OSDK migration guide](https://www.palantir.com/docs/foundry/ontology-sdk/typescript-osdk-migration/)
* [Unit testing TypeScript OSDK code](https://www.palantir.com/docs/foundry/ontology-sdk/typescript-osdk-testing/)
* [Subscribe to Ontology changes with the TypeScript OSDK](https://www.palantir.com/docs/foundry/ontology-sdk/typescript-subscriptions/)
* [Generate OSDK for other languages](https://www.palantir.com/docs/foundry/ontology-sdk/generate-osdk-for-other-languages/)
* [Subscribe to Ontology changes via WebSocket](https://www.palantir.com/docs/foundry/ontology-sdk/websocket-subscriptions/)

## Related documentation

* [Developer Console overview](https://www.palantir.com/docs/foundry/developer-console/overview/): Create and manage OSDK applications
* [OSDK React applications](https://www.palantir.com/docs/foundry/ontology-sdk-react-applications/overview/): Build React applications with OSDK
* [Development environment](https://www.palantir.com/docs/foundry/ontology-sdk-react-applications/development/): Set up your development workflow
* [SuperRepo](https://www.palantir.com/docs/foundry/superrepo/overview/): Define your Ontology, functions, and application in one pro-code repository, with the OSDK generated from your code definitions
* [Install a Developer Console application with Marketplace](https://www.palantir.com/docs/foundry/developer-console/marketplace-installation/): Package and deploy OSDK applications across Foundry environments
* [Palantir MCP](https://www.palantir.com/docs/foundry/palantir-mcp/overview/): Work with the Ontology SDK directly from your IDE using AI-assisted development tools

## Table of Contents

- [Ontology SDK (OSDK)](#ontology-sdk-osdk)

## Page Navigation

- **Previous:** Overview (https://www.palantir.com/docs/foundry/dev-toolchain/overview/)
- **Next:** Java > Java OSDK (https://www.palantir.com/docs/foundry/ontology-sdk/java-osdk/)
