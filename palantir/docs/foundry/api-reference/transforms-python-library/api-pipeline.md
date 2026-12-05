---
title: "Documentation | transforms.api > Pipeline"
source_url: "https://www.palantir.com/docs/foundry/api-reference/transforms-python-library/api-pipeline/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# transforms.api.Pipeline

## *class* transforms.api.Pipeline {#transforms.api.Pipeline}

An object for grouping a collection of [`Transform`](/docs/foundry/api-reference/transforms-python-library/api-transform/#transforms.api.Transform) objects.

### add\_transforms(\*transforms) {#transforms.api.Pipeline.add\_transforms}

Register the given [`Transform`](/docs/foundry/api-reference/transforms-python-library/api-transform/#transforms.api.Transform) objects to the pipeline instance.

* **Parameters:**
  **\*transforms** ([*Transform*](/docs/foundry/api-reference/transforms-python-library/api-transform/#transforms.api.Transform)) – The transforms to register.
* **Raises:**
  * **ValueError** – If multiple [`Transform`](/docs/foundry/api-reference/transforms-python-library/api-transform/#transforms.api.Transform) objects write     to the same [`Output`](/docs/foundry/api-reference/transforms-python-library/api-output/#transforms.api.Output) alias.
  * **ValueError** – If multiple [`Transform`](/docs/foundry/api-reference/transforms-python-library/api-transform/#transforms.api.Transform) objects have the same compute function reference.

### discover\_transforms(\*modules) {#transforms.api.Pipeline.discover\_transforms}

Recursively find and import modules, registering every module-level transform.

This method recursively finds and imports modules starting at the given module’s `__path__`. Each module found is imported and any attribute that is an instance of [`Transform`](/docs/foundry/api-reference/transforms-python-library/api-transform/#transforms.api.Transform) as constructed by the transforms decorators will be registered to the pipeline.

```python
>>> import myproject
>>> p = Pipeline()
>>> p.discover_transforms(myproject)
```

* **Parameters:**
  **\*modules** (*module*) – The modules to start searching from.

:::callout{theme="success"}
Each module found is imported. Try to avoid executing code at the module-level.
:::

### *property* transforms {#transforms.api.Pipeline.transforms}

The list of transforms registered to the pipeline.

* **Type:**
  List\[[Transform](/docs/foundry/api-reference/transforms-python-library/api-transform/#transforms.api.Transform)]
