---
title: "Distribution analysis"
source_url: "https://community.palantir.com/t/1005"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0333f291c00d7349c4af8f4e503b0416f94a6811c9b6def9c7fd041ce9d95ee9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Distribution analysis

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-12T13:51:43.484Z updated=2024-08-12T13:51:43.484Z -->

I am trying to identify the distribution of different subsets of data. Different materials/items have different behaviour in waste across restaurants. I am trying to identify what form of distribution those different items follow. Are they normally distributed, left skewed, poisson, weibull, binomial …

Has someone done this in Foundry before? Any pointers, ideas? Ideally i can do this in Builder? Anyone used some ML models to try and help w this?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-08-12T19:53:43.552Z updated=2024-08-12T19:53:43.552Z -->

Hey @user I’ll let other people answer on the ML models but something basic you could do in builder is utilize the mean, mode, standard deviation boards aggregations and then use those to calculate your distributions.

For example, using these definitions:

- **Normal Distribution**: The mean and mode are approximately equal, and the data is symmetrically distributed around the mean.

- **Left Skew (Negative Skew)**: The mode is greater than the mean, indicating a longer left tail.

- **Right Skew (Positive Skew)**: The mean is greater than the mode, indicating a longer right tail.

code:

```
if abs(mean_value - mode_value) < 0.5 * stddev_value:
    distribution_type = "Normal Distribution"
elif mean_value < mode_value:
    distribution_type = "Left Skew (Negative Skew)"
elif mean_value > mode_value:
    distribution_type = "Right Skew (Positive Skew)"
else:
    distribution_type = "Unknown Distribution"

```

This might be more basic than what you’re looking for but could be a start depending on what distributions you care about
