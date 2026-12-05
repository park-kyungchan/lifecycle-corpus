---
title: "Is it possible to do a cosine similarity between two vectors (or dot product) in pipeline builder with two arrays?"
source_url: "https://community.palantir.com/t/287"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "35b90eba9e036665e9139919038c9534fe54c78871bbe8e714ab5597791a99dd"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 5 regular posts); usernames omitted."
---
# Is it possible to do a cosine similarity between two vectors (or dot product) in pipeline builder with two arrays?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-30T15:17:46.666Z updated=2024-05-30T15:17:46.666Z -->

I have two vectors as columns and would like to compute cosine similarity between the two. There is an array cartersian product but not exactly what I need.

Perhaps there is a way to define a user function that can replicate a dot product (and then cosine similarity would be relatively straightforward) but I wasn’t able to figure out how to approach.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-30T16:04:11.745Z updated=2024-05-30T16:04:33.087Z -->

You should be able to write a UDF to do this - see docs [https://www.palantir.com/docs/foundry/transforms-java/user-defined-functions/](https://www.palantir.com/docs/foundry/transforms-java/user-defined-functions/)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-30T17:02:09.392Z updated=2024-05-30T17:02:09.392Z -->

Didn’t know you could write your own UDFs and publish - thank you!

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-11T13:26:35.433Z updated=2024-06-11T13:26:35.433Z -->

[Python functions](https://www.palantir.com/docs/foundry/code-repositories/python-functions/) have recently been enabled so you could also opt to do this in Python instead - the workflow is quite a bit easier too.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-06-13T18:11:50.259Z updated=2024-06-13T18:12:08.682Z -->

Python functions was definitely the easiest solution given the new update! Easy to just spin up a repo (https://www.palantir.com/docs/foundry/code-repositories/python-functions/)

```
from functions.api import Array, Float, function
from numpy import dot
from numpy.linalg import norm

#
# This code defines a function called vector_cosine_similarity that takes two input arguments
# event_embedding and query_embedding, both of which are arrays of floating-point numbers.
# The function calculates the cosine similarity between these two input vectors by computing
# the dot product of the vectors and dividing it by the product of their norms (magnitudes).
# The cosine similarity is a measure of similarity between two vectors, with a value ranging
# from -1 (completely dissimilar) to 1 (identical).
#
@function
def vector_cosine_similarity(event_embedding: Array[Float], query_embedding: Array[Float]) -> Float:
    return dot(event_embedding, query_embedding) / (norm(event_embedding) * norm(query_embedding))

```

thanks for the help, both!
