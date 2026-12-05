---
title: "Documentation | Connecting external clients > Jupyter® in local notebooks"
source_url: "https://www.palantir.com/docs/foundry/iceberg/local-jupyter/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Creating Iceberg tables from a local notebook

Iceberg's open table format allows you to read and write Foundry Iceberg tables using external engines.

The below code example uses [PyIceberg ↗](https://py.iceberg.apache.org/) to create a Foundry table from a Jupyter® notebook running on your computer. You can create a Foundry table with any external engine that supports Iceberg REST catalogs.

Identifiers in PyIceberg and SQL more broadly are dot-separated. Foundry honors this convention in mapping Iceberg namespaces to Compass paths. For example, an Iceberg namespace identifier `Namespace.Project.Dir.Table` maps to a Compass path `Namespace/Project/Dir/Table`.

```python
from pyiceberg.catalog import load_rest
from getpass import getpass
import pyarrow.parquet as pq

# Create catalog client to create, load, and explore Iceberg tables in Foundry
catalog = load_rest(
    'foundry',
    {
        'uri': 'https://<your_foundry_url>/iceberg',
        'token': getpass('Foundry token:')
    }
)

# Read local Parquet file into Arrow table
df = pq.read_table('/<local_filepath>/example_data.parquet')

# Create a new Iceberg table in Foundry
table = catalog.create_table(
    'Namespace.Project.Folder.example_data',
    schema = df.schema
)

# List Iceberg tables - your new empty Foundry table will appear
catalog.list_tables('Namespace.Project.Folder.')

# Use `append` to insert the local PyArrow table into the Foundry Iceberg table
table.append(df)

# Use `scan()` to load the Iceberg table from Foundry - for example to read into a Pandas dataframe
table.scan().to_pandas()
```

***

*Jupyter®, JupyterLab®, and the Jupyter® logos are trademarks or registered trademarks of NumFOCUS.*

All third-party trademarks (including logos and icons) referenced remain the property of their respective owners. No affiliation or endorsement is implied.
