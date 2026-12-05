---
title: "Documentation | Available connectors > Agent-level filesystem"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/filesystem/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Agent-level filesystem

Files stored on disk on an [agent](/docs/foundry/data-connection/core-concepts/#agents) can be synced into Foundry using the filesystem source type.

This source type can be used to sync data from a [Network File System ↗](https://en.wikipedia.org/wiki/Network_File_System) (NFS) or [Network-attached storage ↗](https://en.wikipedia.org/wiki/Network-attached_storage) (NAS) to Foundry, by mounting the NFS or NAS on the agent host and configuring the root directory appropriately.

## Supported capabilities

| Capability  | Status |
|--- |--- |
| Exploration | 🟢 Generally available |
| Bulk import | 🟢 Generally available |
| Incremental | 🟢 Generally available |
| [File exports](/docs/foundry/data-connection/export-overview/#file-exports) | 🟢 Generally available |

## Configuration

| Parameter  | Required? | Default | Description |
|--- |--- |--- |--- |
| `rootDirectory` | Y | | Root directory containing data. |
| `fileMustNotChangeDuration` | N | `PT2.0S` | Amount of time (in [ISO-8601 ↗](https://docs.oracle.com/javase/8/docs/api/java/time/Duration.html#parse-java.lang.CharSequence)) a file must remain constant before being considered for upload. <br>Note: If possible, use the more efficient `lastModifiedBefore` processor. |

**Example:**

```yaml
myDirectorySource:
    type:           directory
    rootDirectory:  /foo/bar
```

:::callout{theme="warning"}
Data Connection excludes all symbolic links, regardless of whether the links are to files or to folders.
:::
