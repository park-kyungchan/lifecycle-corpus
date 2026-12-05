---
title: "Custom on-disk configuration for CData based Data Connections"
source_url: "https://community.palantir.com/t/756"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "dba40bba672307b379b858090530515e661bd0281f55505cd2cc12fc88976768"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Custom on-disk configuration for CData based Data Connections

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-18T05:00:59.774Z updated=2024-07-18T05:00:59.774Z -->

Hi There,

I’m trying to create an LDAP connection with a custom schema. The LDAP Connector available on Foundry uses CData drivers.

I need to extend the fields ingested by the LDAP connection to include custom fields. As per the documentation [1], I need to generate xml-like schema files with extension *.rsd and store it locally on my agent.

I would like to be able to manage the schema definition through the Data Connectivity UI instead of having to maintain *.rsd files on local disk. Additionally I would like to be able to use this using a cloud-based direct connection in future. Is there any way in the data source or sync configuration can be used to generate the required on-disk config files?

Alternatively, is there a way for me to specify the extra fields as specified in [1] without having to manipulate files on the local disk of my agent?

[1] https://cdn.cdata.com/help/RJJ/jdbc/pg_ldapTables.htm

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-30T10:46:16.860Z updated=2024-10-30T10:46:16.860Z -->

We don’t currently support passing on-disk files to the CData connectors. I’ve logged a feature request around supporting settings that currently may only be configured by providing local files to expose these settings via the connector configuration UI. This will either look like a file that you upload, or simply specifying the required data via input in the data connection application.
