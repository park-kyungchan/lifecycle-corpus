---
title: "Documentation | Supported private link providers > GCP Private Service Connect"
source_url: "https://www.palantir.com/docs/foundry/private-link/gcp-private-service-connect/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Google Cloud Platform (GCP) Private Service Connect

[Google Private Service Connect ↗](https://cloud.google.com/vpc/docs/private-service-connect) provides private connectivity to Foundry by ensuring traffic occurs from the customer Virtual Private Cloud (VPC) to the Foundry VPC using the Google backbone and avoids the public Internet. Google Private Service Connect supports connections between different virtual private network (VPC) regions. Google Private Service Connect is a Google service.

## Ingress to Foundry for Google Cloud Platform (GCP) Private Service Connect

Traffic can occur from the customer Virtual Private Cloud (VPC) to the Foundry VPC using the Google backbone network. Private Link traffic and open Internet traffic to Foundry are supported at the same time by configuring additional IP whitelists using the [Ingress Configuration in Control Panel](/docs/foundry/administration/configure-ingress/).

### Set up GCP Private Service Connect ingress

1. Send your [Google Cloud project ID ↗](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifiers) to Palantir Support.
2. Palantir Support will send back the service attachment ID of your Foundry instance, in the form `projects/<SERVICE_PROJECT>/regions/<REGION>/serviceAttachments/<SERVICE_NAME>`.
3. [Create a Private Service Connect endpoint ↗](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services#create-endpoint) in your VPC that targets the Foundry service attachment.
4. Send the [endpoint ID ↗](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services#endpoint-details) (the `selfLinkWithId` value) to Palantir Support.
5. Foundry accepts the endpoint connection request. If Foundry did not auto-approve the request, contact Palantir Support to approve it.
6. Configure DNS in your VPC so that the Foundry domain resolves to the internal IP address of the endpoint, for example, with an A record in a [Cloud DNS private zone ↗](https://docs.cloud.google.com/dns/docs/zones#create-private-zone).
7. If the Foundry domain is *owned by you* (that is, *not* a Palantir-owned domain such as `*.palantirfoundry.com`), follow the additional steps in the documentation on [customer-owned domain private links](/docs/foundry/private-link/customer-owned-domain-private-link/).

## Egress from Foundry for GCP Private Service Connect

Traffic can also occur from the Foundry Virtual Private Cloud (VPC) to the customer VPC using the Google global private network.

If your Foundry instance is hosted on GCP, a Private Service Connect endpoint is not needed for Google APIs and services such as [BigQuery](/docs/foundry/available-connectors/bigquery/), [Google Cloud Storage](/docs/foundry/available-connectors/google-cloud-storage/), [Google Pub/Sub](/docs/foundry/available-connectors/pubsub/), and other `*.googleapis.com` APIs. Traffic to these services [already remains within Google's network ↗](https://docs.cloud.google.com/vpc/docs/access-apis-external-ip). These connections may still require [additional egress configuration](/docs/foundry/administration/configure-egress/#google-cloud-platform-gcp-egress).

### Set up GCP Private Service Connect egress

1. Request the Foundry GCP project ID from Palantir Support.
2. [Publish your service ↗](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-producer) with a service attachment, and add the Foundry GCP project ID to its [consumer accept list ↗](https://docs.cloud.google.com/vpc/docs/manage-security-private-service-connect-producers#consumer-lists).
3. Send the following details to Palantir Support.
   * **Service attachment ID:** In the form `projects/<SERVICE_PROJECT>/regions/<REGION>/serviceAttachments/<SERVICE_NAME>`.
   * **Custom DNS domains (conditional):** Any custom domains your service uses, such as those used by Snowflake or Databricks on GCP.
4. Palantir creates a Private Service Connect endpoint that targets your service attachment and sends you the endpoint ID.
5. In the Google Cloud console, verify that the Foundry endpoint is listed as **Accepted** on your service attachment, and accept the endpoint if it is pending.
