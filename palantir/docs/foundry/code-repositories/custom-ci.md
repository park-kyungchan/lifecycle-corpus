---
title: "Documentation | Advanced workflows > Custom CI"
source_url: "https://www.palantir.com/docs/foundry/code-repositories/custom-ci/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Custom CI

You can extend the continuous integration (CI) checks that run in your repository by adding [custom CI jobs](#add-custom-ci-jobs-beta) or [custom Gradle tasks](#create-custom-gradle-tasks).

## Add custom CI jobs \[Beta]

:::callout{theme="neutral" title="Beta"}
Custom CI jobs are in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development. Functionality may change during active development.
:::

In a Foundry code repository, the `ci.yml` file defines the default CI jobs that Foundry manages. To add your own jobs to checks, define them in a `ci.additions.yml` file.

With custom CI jobs, you can:

* Add jobs to checks that each run a list of shell commands.
* Set environment variables for all jobs, including the default jobs, or for a single custom job.
* Connect all jobs, including the default jobs, to external systems using the egress policies and secrets of [Data Connection sources](/docs/foundry/data-connection/set-up-source/).

:::callout{theme="warning"}
You can include repositories with custom CI jobs in [Marketplace products](/docs/foundry/devops/core-concepts/#product). These jobs are not guaranteed to run after installation and may cause CI checks to fail.
:::

### Create a custom CI job

To add a job, create a file named `ci.additions.yml` at the root of your repository. Repository upgrades never overwrite this file.

Before you run the following example, [prepare and import a source](#use-sources-in-jobs) with the API name `MySource` and a secret named `password`. The example defines an environment variable, declares the source, and adds a job that prints the value of `GREETING` and verifies that the `password` secret is available.

```yaml
env:
  GREETING: Hello from a custom CI job

sources:
  - MySource

jobs:
  print-greeting:
    timeout: 5 minutes
    steps:
      - echo "$GREETING"
      - test -n "$MySource_password"
```

The `test -n "$MySource_password"` step fails if the `MySource_password` environment variable is empty or unset. This confirms that the secret is available without printing its value to the logs.

Commit the file to run checks. In the [**Checks** tab](/docs/foundry/code-repositories/navigation/#checks-tab), each job appears separately with its own status and logs.

### File reference

The `ci.additions.yml` file supports the following top-level keys. All keys are optional. If the file contains any other top-level key, checks fail.

| Key | Description |
| --- | --- |
| `env` | Environment variables available to every job, including the jobs defined in `ci.yml`. Each key is a variable name and each value is the variable's value. |
| `jobs` | The jobs to run. Each key is a job name and each value defines the job. |
| `sources` | The API names of the sources that jobs can use. For more information, review [Use sources in jobs](#use-sources-in-jobs). |

Each job in `jobs` supports the following fields:

| Field | Description |
| --- | --- |
| `steps` | Required. A list of shell commands to run in order. Each step runs in a separate `bash` process from the root of the repository, so variables that you export in one step are not available in later steps. If a step returns a non-zero exit code, the job fails and the remaining steps do not run. |
| `timeout` | Optional. The maximum duration of the job, for example `10 minutes`. If the job exceeds this duration, it fails. If you omit `timeout`, the job has no individual limit, but the entire CI run is still subject to a platform-configured timeout that is shared across all jobs and defaults to 60 minutes. |
| `env` | Optional. Environment variables available only to this job, in the same format as the top-level `env` key. If a job-level variable has the same name as a top-level variable, the job-level value takes precedence. |

#### Rules

Checks fail if `ci.additions.yml` does not follow these rules:

* Names in `env` and `jobs` must not already be defined in `ci.yml`. You can add new names, but you cannot change the configuration that Foundry manages.
* Jobs must not set `order`.

Custom jobs run after all jobs defined in `ci.yml`, in the order in which they appear in `ci.additions.yml`. If `ci.yml` orders its jobs with `order` and one of those jobs fails, the custom jobs do not run.

### Use sources in jobs

Jobs can connect to external systems through [Data Connection sources](/docs/foundry/data-connection/set-up-source/). When you declare a source in `ci.additions.yml`, checks apply the source's [egress policies](/docs/foundry/administration/configure-egress/) to all jobs, including the default jobs, and provide the source's secrets as environment variables.

#### Prepare the source

Before a job can use a source, configure the following settings on the source in Data Connection:

1. Navigate to **Connection settings > Code import configuration**, toggle on **Allow this source to be imported into code repositories**, and make sure that the source has an API name. Jobs reference the source by this name.
2. Navigate to **Connection settings > Export configuration** and toggle on **Enable exports to this source without markings validations**.

:::callout{theme="warning"}
Checks do not validate the markings of data in the repository, and jobs can send that data to external systems. Review the [permissions for custom CI jobs](/docs/foundry/data-connection/permissions/#custom-ci-jobs-in-code-repositories) and the [permissions required to enable exports](/docs/foundry/data-connection/export-overview/#enable-exports-for-source) before you enable this setting.
:::

#### Import the source into the repository

Import the source into the repository that contains `ci.additions.yml`. For example:

* In Python transforms repositories, use the **External systems** side panel. For more information, review [Import a source into code](/docs/foundry/data-connection/external-transforms/#prerequisite-import-a-source-into-code).
* In functions repositories, use the [**Resource imports** side panel](/docs/foundry/functions/resource-imports-sidebar/).

Importing a source requires `Editor` permission on the source.

#### Declare the source

List the API names of the sources that jobs can use in the top-level `sources` key, as shown in the [custom CI job example](#create-a-custom-ci-job).

Each declared source must be imported into the repository and have an API name. Jobs cannot use sources that are imported into the repository but not declared in `ci.additions.yml`.

#### Access source secrets

Checks provide each secret of a declared source as an environment variable named `<source API name>_<secret name>`. For example, if a source with the API name `MySource` has a secret named `password`, jobs can read the secret from the `MySource_password` environment variable.

:::callout{theme="warning"}
Source secret variables take precedence over variables with the same name in `env`. If two sources produce the same variable name, jobs receive only one of the values. Make sure that each combination of source API name and secret name is unique.
:::

### Available tools

Jobs run in a minimal Linux environment that includes the following tools:

* `bash` and common command-line utilities, such as `grep`, `sed`, `find`, `xargs`, `tar`, `gzip`, `bzip2`, and `base64`
* `git`
* `python3` and the Python standard library
* A Java Development Kit (JDK), located at `$JAVA_HOME`

Tools such as `curl` and `ssh` are not available. To make HTTP requests, use Python, for example with the [`urllib.request` module ↗](https://docs.python.org/3/library/urllib.request.html).

## Create custom Gradle tasks

You can create custom checks as [Gradle ↗](https://gradle.org/) tasks. Add these tasks to the appropriate inner `build.gradle` files in the language subfolders. The following example defines a Gradle task that prints `Hello World` when it runs. The `doLast` method creates a task action that runs when the task executes, rather than at configuration time.

```gradle
// Define custom task
task customTask {
    doLast {
        println "Hello World"
    }
}
```

To run a task during CI checks, a CI task must depend on it. Define this dependency in the same `build.gradle` file. In the following example, the `check` task runs after `customTask` in CI, and the `Hello World` message appears in the CI logs.

```gradle
// Add CI dependency on custom task
project.tasks.check.dependsOn customTask
```

To run a task at the end of the task list, use the following syntax instead.

```gradle
// Execute custom task after CI checks are published
project.tasks.publish.configure { finalizedBy customTask }
```

To add dependencies, use the following CI tasks: `project.tasks.check`, `project.tasks.test`, and `project.tasks.publish`. Do not use or rely on other CI tasks, such as internal tasks, because they are not guaranteed and may change.

For more information about Gradle build scripts, review the [Gradle documentation ↗](https://docs.gradle.org/current/userguide/tutorial_using_tasks.html).

:::callout{theme="warning"}
Do not add custom checks to the `ci.yml` file, because [repository upgrades](/docs/foundry/code-repositories/repository-upgrades/) overwrite it. To run additional commands during checks, use [custom CI jobs](#add-custom-ci-jobs-beta) instead.
:::
