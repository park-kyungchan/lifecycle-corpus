---
title: "Can a python transforms automatically pick up the latest version of a library?"
source_url: "https://community.palantir.com/t/283"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "dc6f381c0ae78104dfb7026e9a5ac351079d443472982b1e90afc7c9057fdf5f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Can a python transforms automatically pick up the latest version of a library?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-05-30T07:30:28.124Z updated=2024-05-30T07:30:44.705Z -->

I’m having a library and I want that when a change to this library is made, for this change to be picked up automatically by my production pipeline - python transforms written in a code repository.

Is it possible ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-05-30T07:30:55.185Z updated=2024-05-30T07:30:55.185Z -->

To my understanding, this is not possible and that’s a a feature and not a bug: a library change won’t impact a production pipeline without a manual intervention (by triggering the checks on the backing repository). Dependencies are resolved statically at checks time.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-30T08:27:10.717Z updated=2024-05-30T08:27:10.717Z -->

> le and that’s a a feature and not a bug: a library change won’t impact a production pipeline without a manual intervention (by triggering the checks on the backing repository). Dependencies

Hey Vincent, you’re right on. Once a python transform generates an environment, we create a lockfile containing the full environment specifications of environment, to guarantee consistency between runs.

If you want to get newer dependencies you can follow one of two ways:

- explicitely declare the new version of the library you want using the libraries tab or by manipulating directly the “meta.yaml file”

- by corrupting the hash at the bottom of the lockfile (which is a hidden file in the repository), this will trigger a new environment computation which, unless not possible, will pick the newest compatible available releases of the specified libraries.
