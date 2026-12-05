---
title: "Cleaning Up Old Certificates from SAML Identity Provider Metadata"
source_url: "https://community.palantir.com/t/3334"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c45d95de13021b3ba7708ace4d09de16c527c36dd93b0771638d4e709cf2bf1f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Cleaning Up Old Certificates from SAML Identity Provider Metadata

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-28T23:42:48.838Z updated=2025-03-28T23:42:48.838Z -->

When the certificate associated with my SAML identity provider metadata is about to expire, I generate a new metadata XML file with a fresh certificate and upload it in Control Panel. I then observe that the list of certificates associated with the identity provider contains both the old and the new certificate.

Is there a way to “clean up” (delete) the old certificate after it expires, or should I not worry about this, since the continued presence of the old certificate does not do any harm?
