---
title: "How to create a dedicated Org for users do their training on Foundry?"
source_url: "https://community.palantir.com/t/2804"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3b1d608ab9a47c925d6d60171c65ae11f1d509a506320b380256d39c33b8feda"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to create a dedicated Org for users do their training on Foundry?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-02-06T16:58:23.472Z updated=2025-02-06T16:58:23.472Z -->

I have users on Foundry who are getting onboarded, and during their onboarding, they need to be able to create project, install examples via the Examples (Build with AIP) application, create Objects, etc.

As they get trained, they might create projects without granting access to others, or simple create Objects and I don’t want those objects to be displayed in dropdown where actually development work is performed for my production use-cases.

To prevents my users to pollute the ontology while they do their training, what can I do ? Can I create a dedicated org for them to do their training ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-02-06T16:58:27.100Z updated=2025-02-06T17:02:42.359Z -->

In order for users to train in a separate area, one option is indeed to create a dedicated Training organization.

For example, it is possible to:

- **Add an additional domain** (e.g. training-myfoundry-[…].com) (Requires Palantir support involvement)

- **Create a new organization** (“Training” organization)

See [https://www.palantir.com/docs/foundry/security/orgs-and-spaces#creating-new-organizations](https://www.palantir.com/docs/foundry/security/orgs-and-spaces#creating-new-organizations)

- **Create a new SAML integration**, to the same provider usually used, which ties this domain with this org => (“Users connecting via  will be added to ”)

See [https://www.palantir.com/docs/foundry/authentication/saml-getting-started](https://www.palantir.com/docs/foundry/authentication/saml-getting-started)

- **You can disallow cross-org visibility** (that’s the default) between those 2 organizations so that when a user is in the training org, they can only see the resources belonging to this organization

[https://www.palantir.com/docs/foundry/security/cross-organization-collaboration#configure-collaborations](https://www.palantir.com/docs/foundry/security/cross-organization-collaboration#configure-collaborations)

As you want (as an admin of the platform) to have access to this organization, you will want to add yourself as an admin and a guest of this org.

See [https://www.palantir.com/docs/foundry/platform-security-management/manage-orgs-and-spaces#guest-membership](https://www.palantir.com/docs/foundry/platform-security-management/manage-orgs-and-spaces#guest-membership)

This way, when your users will connect to the base domain, they will get directed to the main org where actual development work and production workflow are running, and when they will connect via the training URL they will be redirected to the training organization.
