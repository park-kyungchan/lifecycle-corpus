---
title: "How to sum a timeseries (with start/end filters) in function?"
source_url: "https://community.palantir.com/t/4301"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "405e1d3adb35ec71c7060daa6c4edca6b168d161610a109c364bd9908d48a108"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How to sum a timeseries (with start/end filters) in function?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-06-23T17:00:10.070Z updated=2025-06-23T17:00:10.070Z -->

I have a time series that I need to access from a function. I want to perform multiple operation on this timeseries: min, max, sum, etc.

Is it possible ? How can I get the min/max/sum of a time-series filtered to some time window ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-06-30T19:32:00.399Z updated=2025-06-30T19:32:00.399Z -->

> Is it possible ? How can I get the min/max/sum of a time-series filtered to some time window ?

Assuming that you’ve [configured your ontology to use time series object types](https://www.palantir.com/docs/foundry/time-series/time-series-setup/) there are some nice examples [here](https://www.palantir.com/docs/foundry/time-series/time-series-in-functions/) of how to aggregate within a time range. I’ve copied the code examples below:

```
@function
def aircraft_altimeter_mean(aircraft: Aircraft) -> float:
    """Get the mean of altimeter readings for a given Ontology aircraft object."""
    df = aircraft.altimeter.to_polars(all_time=True)
    return df.select(pl.col("value").mean()).item()

```

```
  @Function()
  public async getAverageTemperatureOverRange(
      machine: MachineRoot,
      start: Timestamp,
      end: Timestamp): Promise<Double | undefined>
  {
      const latest = await machine.temperatureId?.timeRange({min: start, max: end})
          .aggregate()
          .overEntireRange()
          .mean()
          .compute();
      return latest?.mean;
  }

```

If you’re using these functions in Workshop, etc. and the data scale is too large for a typescript function checkout the [object set APIs](https://www.palantir.com/docs/foundry/functions/api-object-sets#computing-aggregations)

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-07-01T05:32:46.494Z updated=2025-07-01T05:32:46.494Z -->

Thanks for the answer. I was specifically asking for a “sum”. ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=14)
