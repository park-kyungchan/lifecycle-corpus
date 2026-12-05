---
title: "Is it expected for PB to not fail when the input schema changes, and the pipeline has not been redeployed?"
source_url: "https://community.palantir.com/t/244"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d434cd15e99456c89ea19200f4c03ed12fa6af326567c1f6ad126078051a79a3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Is it expected for PB to not fail when the input schema changes, and the pipeline has not been redeployed?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-17T17:30:59.037Z updated=2024-05-20T08:50:46.348Z -->

Summary of Issue:

- We have two input columns of type string. For the sample, we have two rows of data.

- In PB, we then add a constant column to aggregate across, and create two arrays.

- We then use the multi column expression to convert both arrays into comma separated strings.

- When sample_column changes from type string to type decimal, we would expect this to cause a failure in the build.

- PB does show a schema error, but the build succeeds.

Question: is this behavior expected?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-17T17:35:45.012Z updated=2024-05-20T16:58:35.606Z -->

Hey @user! Thanks for reaching out. The builds that are succeeding are being kicked off outside of builder (specifically via build schedules). This means they’re using the latest pipeline logic that successfully deployed. I think raw builds and build schedules will try to run on whatever input data is passed in from upstream. I would not be surprised at all if there is type coercion that’s happening behind the scenes. For pipeline builder itself, we ensure that new deployments of the pipeline are type compatible with the upstream data!

We also have a set of features to configure data expectations on the outputs of a pipeline builder pipeline: [https://www.palantir.com/docs/foundry/pipeline-builder/dataexpectations-overview/](https://www.palantir.com/docs/foundry/pipeline-builder/dataexpectations-overview/)

One quick workaround that you until we enable full data expectations on inputs is to create a dummy pipeline that outputs a dataset with data expectations on it, and then use the output from that as the input to your pipeline!
