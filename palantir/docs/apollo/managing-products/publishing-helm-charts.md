---
title: "Documentation | Managing Products > Creating Helm chart Releases"
source_url: "https://www.palantir.com/docs/apollo/managing-products/publishing-helm-charts/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Creating Helm chart Releases

For Products that do not yet exist in Apollo, you must [create a new Product](/docs/apollo/managing-products/create-a-new-product/) before you can create a Product Release. There are two ways you can create Product Releases in Apollo:

* Follow the [Product publishing workflow](#product-publishing-workflow)
* [Use the Apollo CLI](#use-the-apollo-cli)

## Product publishing workflow

1. Navigate to the **Products** page in Apollo and select the Helm chart Product you want to create a Release for. <br><br>
   ![The entry point to the create Product Release workflow.](/docs/resources/apollo/managing-products/create-product-release-entry-point.png) <br><br>

2. Select **Create new Release**. The Release creation form opens with the **Group ID** and **Artifact ID** fields pre-filled from the Product's metadata. <br><br>
   ![The create Product Release workflow before any fields have been inputted.](/docs/resources/apollo/managing-products/create-product-release-form-empty.png) <br><br>

3. In the **Release version** field, enter the version number for this Release. Versions must follow semantic versioning format (for example, `1.2.3` or `1.2.3-rc1`).

4. Under **Product type**, select **Helm chart**.

5. Under **Publish type**, select whether the chart is hosted in an **OCI repository** or a **Helm repository**.

6. Complete the remaining fields:

<img src="./media/create-product-release-helm-chart-details.png" alt="The create Product Release workflow helm chart details" width=600>

* In **Helm chart name**, enter the name of the chart as it appears in the repository (for example, `wordpress`).

* In **Helm chart version**, enter the version of the chart as it appears in the repository (for example, `32.1.13`).

* In **Helm repository URL**, enter the URL of the repository hosting the chart:
  * For OCI repositories, the URL must begin with `oci://` (for example, `oci://docker.example.com/charts`).
  * For Helm repositories, the URL must begin with `https://` (for example, `https://charts.bitnami.com/bitnami`).

* Optionally, in **OCI artifacts**, add one or more OCI artifact URIs that Apollo should associate with this Release (for example, `docker.example.com/charts/my-chart:1.0.0`).

7. Select **Create release**.

After the Release is created, a confirmation message appears. Select **View Product Release** to navigate to the new Release's detail page.

![The success confirmation screen showing the 'Your Product Release has been successfully created' message.](/docs/resources/apollo/managing-products/create-product-release-complete.png)

## Use the Apollo CLI

### Prerequisites

* You should [download and set up the Apollo CLI](/docs/apollo/apollo-getting-started/apollo-cli-getting-started/).
* Use Apollo CLI version 0.814.0 or later to include Helm chart configuration files when creating a Product Release. Older versions support the same Product TGZ workflow but do not include the configuration files.
* An existing Helm chart, located in a Helm chart repository of your choice.
* An Apollo Bearer Token or a client ID and client secret for authentication.
* A reference to your Helm chart repository. For the purposes of this documentation, we will be using Bitnami and can apply the following secrets via `kubectl`. The namespace in the secrets must be the same as the namespace where the Helm charts will be installed.

```yaml
# secret for docker.io registry
apiVersion: v1
kind: Secret
metadata:
  labels:
    apollo.palantir.com/artifact-store: "docker.io"
  name: docker-io-registry
  namespace: default
stringData:
  # the following two methods can be provided for auth:
  #   username/password auth
  #   note: username must be provided if and only if password is provided.
  username: <username>
  password: <password>
  #   cert auth
  #   note: cert must be provided if and only if key is provided.
  cert: <PEM encoded bytes>
  key: <PEM encoded bytes>
  ca: <PEM encoded bytes>
type: Opaque
---
# secret for bitnami image repository
apiVersion: v1
kind: Secret
metadata:
  labels:
    apollo.palantir.com/artifact-store: "charts.bitnami.com"
  name: bitnami-repository
  namespace: default
stringData:
  # the following two methods can be provided for auth:
  #   username/password auth
  #   note: username must be provided if and only if password is provided.
  username: <username>
  password: <password>
  #   cert auth
  #   note: cert must be provided if and only if key is provided.
  cert: <PEM encoded bytes>
  key: <PEM encoded bytes>
  ca: <PEM encoded bytes>
type: Opaque
```

### Package a Helm chart for Apollo

Apollo thinks of the software it manages as Products. To package an existing Helm Chart for Apollo, we will need to do the following:

* Create an Apollo Product tarball
  * This Product tarball will also contain metadata that tells Apollo which group, Product, and version this application belongs to.
  * It will also include the chart's default configuration and the schema.
* Create a Product Release in Apollo from your Product tarball

:::callout{theme="neutral"}
We will be publishing only metadata about the Product with Apollo, which enables the Orchestration Engine to issue Plans for Installations of the Product in any Spoke Environment. You would have to ensure that the image for the Product is in your company’s image repository and that each Spoke has access to repository to pull the image.
:::

For this example, we will use WordPress, a popular open-source content management system.

### Create an Apollo Product tarball

You can create an Apollo Product tarball within your repository when deploying your own application or separately when using a public image.

For Helm charts, the layout for an Apollo Product tarball looks as follows:

```text
wordpress-32.1.13
└── deployment              # Required Apollo metadata
    ├── manifest.yml        # URL of associated container image(s) are included here
    ├── values.yaml         # Helm chart values file
    └── values.schema.json  # Optional: Helm chart values schema
```

When the chart provides a `values.schema.json` file, Apollo uses it to validate [configuration overrides](/docs/apollo/managing-entities/set-config-overrides/).

All of our files are contained in a directory named `wordpress`. The `deployment/manifest.yml` file contains metadata required by the Apollo platform; this file should contain the following:

```yaml
manifest-version: "1.0"
product-group: <group ID>
product-name: <product name>
product-version: <version> # This version is used for downloading the artifact
                           # It can be distinct from the Helm Chart version,
                           # but it's recommended to keep them the same.
product-type: helm-chart.v1
extensions:
  helm-chart:
    helm-chart-name: <name of helm chart in the helm chart repo>
    #will be used to preset the version in the Apollo Control Center
    helm-chart-version: <version of the helm chart>
    helm-repository-url: <URL of the helm chart repo>
```

The group ID, Product name, and version should be carefully chosen; they will be used to construct an Apache Maven coordinate and the `product-version` field must be an Apollo orderable version (see [Products, Versions, and Releases](/docs/apollo/core/products-releases-versions/) for more details). The orderable version format is slightly more restrictive than Semantic Versioning but is required for Apollo to coordinate upgrades of your Product.

You can use the Apollo CLI to create an Apollo Product TGZ. The following command creates a TGZ containing the manifest, `values.yaml`, and `values.schema.json` when the chart provides a schema:

`product-release helm-chart init --as-tgz --maven-coordinate=[maven-coordinate] --repository-url=[helm-repository-url] --name=[helm-chart-name] --version=[helm-chart-version] --output-dir=[output-directory]`

Here is an example invocation:

```bash
./apollo-cli product-release helm-chart init --as-tgz --maven-coordinate="com.palantir.example:wordpress:32.1.13" --repository-url="oci://registry-1.docker.io/bitnamicharts/wordpress" --name=wordpress --version=32.1.13 --output-dir="./chart"
```

The command creates `./chart/wordpress-32.1.13.config.tgz`. Creating a Product Release from this TGZ includes its bundled configuration files.

### Server-side apply

Apollo supports server-side apply (SSA) for Helm charts. [SSA ↗](https://kubernetes.io/docs/reference/using-api/server-side-apply/) is a native Kubernetes feature that tracks which controllers have changed which fields on an object. It surfaces conflicts when two controllers try to manage the same fields, making it easier for controllers to collaborate on managing a single object.

To opt in, set the `helm-server-side-apply` manifest extension to the string value `"true"` in your Product Release's `deployment/manifest.yml`:

```yaml
extensions:
  helm-server-side-apply: "true"
```

If this extension is omitted or set to `"false"`, Apollo uses client-side apply.

#### Resolve field ownership conflicts

When a Plan fails with a field manager conflict, decide which controller should manage the field:

* If another controller should manage the field, update your Helm chart to stop writing to the conflicting field, then publish and deploy a Product Release referencing the updated chart.
* If your Helm chart should manage the field, run a command with **Forcibly resolve Kubernetes field manager conflicts** enabled to overwrite and take ownership of conflicting fields. This option is supported on **Enforce config**, **Enforce config and version**, and **Install Helm chart** commands. If another controller continues writing to the field, you may need to update it to prevent recurring conflicts.

<img alt="The Enforce config and version dialog with Forcibly resolve Kubernetes field manager conflicts selected." src="./media/helm-server-side-apply-conflicts.png" width=650>

### Setting dependencies across Product Releases

Apollo’s first-class concept of [Product dependencies](/docs/apollo/apollo-product-specification/product-dependencies/) ensures that upgrades only happen when all the required pre-requisites (that is, dependencies) are met, and obligations to consumers are maintained.

This allows fast-moving Product Teams to release software independently, without having to sequence or coordinate upgrades with other Product Teams.

Product dependencies are embedded in the manifest of the Product Release in the extensions section under the `product-dependencies`.

```yaml
extensions:
  product-dependencies: # An unordered list of product dependencies
     # (required) The dependency's product-group (as per its manifest)
   - product-group: <group ID>
     # (required) The dependency's product-name (as per its SLS manifest)
     product-name: <product name>
     # (required) An orderable version indicating the lowest allowed
     # version (inclusive) for this dependency
     minimum-version: <min version>
     # (required) A version matcher indicating the highest allowed
     # version (inclusive) for this dependency
     maximum-version: <max version>
     # (optional) An orderable version indicating the recommended version
     # for this dependency. If omitted, this will be equal to the minimum-version
     recommended-version: <recommended version>
     # (optional) Whether the dependency is optional. Defaults to false.
     optional: false
```

Example for a populated manifest for an example helm-charts product:

```yaml
manifest-version: '1.0'
product-group: com.palantir.example
product-name: wordpress
product-version: 32.1.13
product-type: helm-chart.v1
extensions:
  helm-chart:
    helm-chart-name: wordpress
    helm-chart-version: 32.1.13
    helm-repository-url: oci://registry-1.docker.io/bitnamicharts/wordpress
  product-dependencies:
    - product-group: com.palantir.foo
      product-name: foo
      minimum-version: 1.3.5
      maximum-version: 1.x.x
      optional: false
    - product-group: com.palantir.bar
      product-name: bar
      minimum-version: 2.7.0
      maximum-version: 2.x.x
      optional: true
```

### Optional dependencies

To learn more about how to interact with optional dependencies, see [Apollo Product Spec - Product Dependencies](/docs/apollo/apollo-product-specification/product-dependencies/#optional-dependencies).

### Artifacts Manifest extension

If [vulnerability scanning](/docs/apollo/managing-vulnerabilities/overview/) is enabled on your Apollo Hub, you must indicate to Apollo what container images are used in your Helm Chart. You can do this using the `artifacts` manifest extension. To learn more, see [Container image specification](/docs/apollo/apollo-product-specification/container-images/).

### Access token

You will need either a Bearer Token or a client ID and client secret to publish Products using the Apollo CLI.

[Learn more about configuring authentication for the Apollo CLI](/docs/apollo/apollo-getting-started/apollo-cli-getting-started/#authentication).

### Publish your Helm Chart to Apollo

Once you have packaged the Helm chart, use `product-release create` to publish it to Apollo. The Helm chart must remain available in the repository specified by the manifest so Apollo can deploy it.

To create a Product Release from the TGZ generated by `product-release helm-chart init --as-tgz`, run:

```bash
./apollo-cli product-release create --apollo-url="$APOLLO_URL" --apollo-token="$APOLLO_TOKEN" --product-tgz="./chart/wordpress-32.1.13.config.tgz"
```

The `--product-tgz` flag publishes the manifest and any bundled `values.yaml` and `values.schema.json` files. You can replace `--apollo-token` with `--apollo-client-id` and `--apollo-client-secret` to authenticate with a service account.

If you are creating a Product Release in an enrollment outside your primary organization, add `--space-id="<space-RID>"` to the command.

You can also create a Product Release from separate manifest and configuration files. First, download and unpack the chart, then generate the manifest without `--as-tgz`:

```bash
helm pull oci://registry-1.docker.io/bitnamicharts/wordpress --version=32.1.13 --untar

./apollo-cli product-release helm-chart init --chart-path="./wordpress" --repository-url="oci://registry-1.docker.io/bitnamicharts/wordpress" --maven-coordinate="com.palantir.example:wordpress:32.1.13" --output-dir="./chart"
```

Provide the chart's `values.yaml` file using `--default-config`:

```bash
./apollo-cli product-release create --apollo-url="$APOLLO_URL" --apollo-token="$APOLLO_TOKEN" --manifest="./chart/manifest.yml" --default-config="./wordpress/values.yaml"
```

The WordPress 32.1.13 chart does not include a `values.schema.json` file.
If your chart includes a [schema file ↗](https://helm.sh/docs/topics/charts/#schema-files), also add `--config-schema`:

```bash
./apollo-cli product-release create --apollo-url="$APOLLO_URL" --apollo-token="$APOLLO_TOKEN" --manifest="./chart/manifest.yml" --default-config="./my-chart/values.yaml" --config-schema="./my-chart/values.schema.json"
```

This CLI can be easily incorporated into your CI process to publish future versions of your Helm Chart.
