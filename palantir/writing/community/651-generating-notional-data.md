---
title: "Generating notional data"
source_url: "https://community.palantir.com/t/651"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c06217af6eeffcc89f4cd70cfc9136f85addff989c7571937de86cd5c8ac18be"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Generating notional data

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-08T20:27:21.217Z updated=2024-07-08T20:27:21.217Z -->

I need to generate notional tabular data (100k+ rows). Pipeline builder seems to have a cap of 1k rows when generating notional data (https://www.palantir.com/docs/foundry/pipeline-builder/datasets-generated/). Does anyone have any suggestions on how to generate more notional data in a programatic way?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-07-08T21:00:21.557Z updated=2024-07-08T21:00:21.557Z -->

In Code Repository you can write a transform that leverages a fake data library to help create this data programmatically.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-08T21:30:58.729Z updated=2024-07-08T21:30:58.729Z -->

thanks! is this the library you had in mind? https://www.palantir.com/docs/foundry/code-examples/notional-data-generation-transforms/

It seems like the dependencies are dated and behind other required libraries used in my repository.

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2024-07-08T22:03:39.245Z updated=2024-07-08T22:03:39.245Z -->

> https://www.palantir.com/docs/foundry/code-examples/notional-data-generation-transforms/

No specific library in mind. Here is an example using [Faker](https://github.com/joke2k/faker)

```
from faker import Faker
from transforms.api import transform, Output

fake = Faker()

def generate_row(fake):
    return {
        "name": fake.name(),
        "address": fake.address(),
        "email": fake.email(),
        "job": fake.job(),
        "birthdate": fake.date_of_birth(minimum_age=22, maximum_age=90)
    }

@transform(
    output=Output("<Output_Location>"),  # replace with the path to your output dataset
)
def my_transform(ctx, output):
    data = [generate_row(fake) for _ in range(100)]
    df = ctx.spark_session.createDataFrame(data)
    output.write_dataframe(df);
```
