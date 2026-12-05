Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/private-link

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/private-link/aws-private-link.md · Documentation | Supported private link providers > AWS Private Link · copied 2026-12-05 · 62 lines
  - 13 Ingress to Foundry for AWS PrivateLink · 17 › Set up ingress to Foundry for AWS PrivateLink · 35 Egress from Foundry for AWS PrivateLink · 46 FAQ · 48 › I get an "Unable to verify service name" error when creating a VPC Endpoint. · 52 › Can Palantir give me an AWS federated token? · 56 › Is it possible to connect my non-Foundry VPC to Foundry's VPC via VPC Peering?
  - 60 › Is it possible to set up a cross-region Private Link between my non-Foundry VPC and my Foundry instance?
- palantir/docs/foundry/private-link/azure-private-link.md · Documentation | Supported private link providers > Azure Private link · copied 2026-12-05 · 60 lines
  - 13 Choosing between ingress, egress, or both · 25 Ingress to Foundry for Azure Private Link · 29 Set up ingress to Foundry for Azure Private Link · 48 Egress from Foundry for Azure Private Link · 52 › Set up egress from Foundry for Azure Private Link
- palantir/docs/foundry/private-link/customer-owned-domain-private-link.md · Documentation | Private links (VPC connectivity) > Customer-owned domain with Private Link · copied 2026-12-05 · 20 lines
- palantir/docs/foundry/private-link/gcp-private-service-connect.md · Documentation | Supported private link providers > GCP Private Service Connect · copied 2026-12-05 · 41 lines
  - 13 Ingress to Foundry for Google Cloud Platform (GCP) Private Service Connect · 17 › Set up GCP Private Service Connect ingress · 27 Egress from Foundry for GCP Private Service Connect · 33 › Set up GCP Private Service Connect egress
- palantir/docs/foundry/private-link/overview.md · Documentation | Private links (VPC connectivity) > Overview · copied 2026-12-05 · 35 lines
  - 24 Private link supported capabilities
