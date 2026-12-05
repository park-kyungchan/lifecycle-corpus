---
title: "Using LLMs in Code Repository"
source_url: "https://community.palantir.com/t/4330"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a91c99a02976d8d234326a450ca914c5721a46a46ab63fea3126815a1fb06753"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 4 regular posts); usernames omitted."
---
# Using LLMs in Code Repository

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-26T13:54:54.548Z updated=2025-06-26T13:55:11.384Z -->

Hi,

Could you give me examples about how to use LLMs in Code Repository? (both for Spark transforms and lightweight transforms)

Baris

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-06-26T14:52:10.848Z updated=2025-06-26T14:53:46.233Z -->

Here is one lightweight transform code-snippet (a while ago) that you might use:

```
# from pyspark.sql import functions as F
from transforms.api import transform, Input, Output, lightweight
import polars as pl
import pandas as pd
from concurrent.futures import ThreadPoolExecutor, as_completed
from palantir_models.transforms import OpenAiGptChatLanguageModelInput
from palantir_models.models import OpenAiGptChatLanguageModel
from language_model_service_api.languagemodelservice_api_completion_v3 import GptChatCompletionRequest
from language_model_service_api.languagemodelservice_api import ChatMessage, ChatMessageRole
from ratelimit import limits, sleep_and_retry

#rate limiting constants
rate_limit_number_calls = 500
rate_limit_period = 60

@lightweight()
@transform(
    output=Output("/path/to/output_dataset"),
    source_df=Input("/path/to/input_dataset"),
    model=OpenAiGptChatLanguageModelInput("ri.language-model-service..language-model.gpt-4-o-mini"),
)
def compute_sentiment(ctx, source_df, model: OpenAiGptChatLanguageModel, output):
    # Decorator to rate limit API calls
    @sleep_and_retry
    @limits(calls=rate_limit_number_calls, period=rate_limit_period)
    def rate_limited_get_completions(review_content: str) -> str:
        return get_completions(review_content)

    # API call to get_completions
    def get_completions(review_content: str) -> str:
        system_prompt = "Write a 2 sentence poem inspired by the city name .random_word"
        request = GptChatCompletionRequest(
            [ChatMessage(ChatMessageRole.SYSTEM, system_prompt), ChatMessage(ChatMessageRole.USER, review_content)]
        )
        resp = model.create_chat_completion(request)
        return resp.choices[0].message.content
        
    # Convert source DataFrame to a DataFrame object for further processing
    df = source_df.polars(lazy=True)
    llm_input_cols = df.collect()['random_word'].to_list()
    print(llm_input_cols)

    # Function to manage API calls with threading
    def process_api_calls(llm_input_cols):
        results = []
        with ThreadPoolExecutor(max_workers=10) as executor:
            # Submit all the API calls at once, and let the ThreadPoolExecutor manage the concurrency
            future_to_row = {executor.submit(rate_limited_get_completions, row): row for row in llm_input_cols}

            for future in as_completed(future_to_row):
                try:
                    data = future.result()
                    # Process your result here
                    results.append(data)
                except Exception as exc:
                    print(f'Generated an exception: {exc}')
        return results

    # Call the function to process API calls with rate limiting
    results = process_api_calls(llm_input_cols)

    #add to dataframe
    sentiment_df = pl.DataFrame({
        'random_word': llm_input_cols,
        'sentiment': results
    })

    return output.write_table(sentiment_df)

```

And you can generate some notional data (in spark here) with:

```
from pyspark.sql import types as T
from transforms.api import transform_df, Input, Output
import nltk
import uuid
import random
from nltk.corpus import words
from faker import Faker
import pandas as pd

@transform_df(
    Output("/path/to/generate_notional_data"),
)
def compute(ctx, source_df):
    # Initialize Faker
    fake = Faker()

    # Generate fake data
    data = []
    for _ in range(1000):
        data.append({
            'name': fake.name(),
            'address': fake.address(),
            'email': fake.email(),
            'age': fake.random_int(min=18, max=80)
        })

    # Convert to Pandas DataFrame
    pdf = pd.DataFrame(data)

    # Define schema for Spark DataFrame
    schema = T.StructType([
        T.StructField('name', T.StringType(), True),
        T.StructField('address', T.StringType(), True),
        T.StructField('email', T.StringType(), True),
        T.StructField('age', T.IntegerType(), True)
    ])

    # Convert Pandas DataFrame to Spark DataFrame
    return ctx.spark_session.createDataFrame(pdf, schema)

```

---

<!-- post 5 group=Palantirians admin=False moderator=True created=2026-09-22T13:13:10.589Z updated=2026-09-22T13:13:10.589Z -->

Updated code snippets with more generic wrappers.

extract of the `meta.yml`

```
  run:
  - python
  - transforms {{ PYTHON_TRANSFORMS_VERSION }}
  - transforms-expectations
  - transforms-preview
  - transforms-verbs
  - foundry-transforms-lib-python
  - language-model-service-api
  - polars
  - ratelimit
  - nltk
  - faker
  - palantir_models

```

Fake data generation

```
from pyspark.sql import types as T
from transforms.api import transform_df, Input, Output
import uuid
import random
from faker import Faker
import pandas as pd

@transform_df(
    Output("/path/to/fake_data"),
)
def compute(ctx):
    # Initialize Faker
    fake = Faker()

    # Generate fake data
    data = []
    for _ in range(1000):
        data.append({
            'name': fake.name(),
            'address': fake.address(),
            'email': fake.email(),
            'age': fake.random_int(min=18, max=80)
        })

    # Convert to Pandas DataFrame
    pdf = pd.DataFrame(data)

    # Define schema for Spark DataFrame
    schema = T.StructType([
        T.StructField('name', T.StringType(), True),
        T.StructField('address', T.StringType(), True),
        T.StructField('email', T.StringType(), True),
        T.StructField('age', T.IntegerType(), True)
    ])

    # Convert Pandas DataFrame to Spark DataFrame
    return ctx.spark_session.createDataFrame(pdf, schema)

```

Generic wrapper

```
from concurrent.futures import ThreadPoolExecutor
from typing import Optional

import polars as pl
from ratelimit import limits, sleep_and_retry
from transforms.api import Input, Output, transform

from palantir_models.models import GenericChatCompletionLanguageModel
from palantir_models.transforms import GenericChatCompletionLanguageModelInput
from language_model_service_api.languagemodelservice_api_completion_v3 import (
    DialogChatMessage,
    DialogRole,
    GenericChatCompletionRequest,
)

MAX_WORKERS = 10
BATCH_SIZE = 100

# Set this against the selected model's actual project quota.
CALLS_PER_MINUTE = 500

SYSTEM_PROMPT = (
    "Write a two-sentence poem inspired by the city named "
    "in the user message. Return only the poem."
)

@transform.using(
    output=Output("/path/to/output_llm_generated_generic"),
    source_df=Input("/path/to/fake_data"),
    model=GenericChatCompletionLanguageModelInput(
        "ri.language-model-service..language-model.gpt-5-6-luna" # Start typing ri.language-model-service..language-model.
    ),
)
def compute_poems(source_df, model: GenericChatCompletionLanguageModel, output):
    df = (
        source_df.polars(lazy=True)
        .select(pl.col("address").alias("random_word"))
        .collect()
    )

    @sleep_and_retry
    @limits(calls=CALLS_PER_MINUTE, period=60)
    def request_poem(city: str) -> str:
        request = GenericChatCompletionRequest(
            messages=[
                DialogChatMessage(
                    role=DialogRole.SYSTEM,
                    content=SYSTEM_PROMPT,
                ),
                DialogChatMessage(
                    role=DialogRole.USER,
                    content=city,
                ),
            ]
        )

        response = model.create_chat_completion(
            request,
            max_rate_limit_retries=4,
        )

        content = response.completion
        if content is None or not content.strip():
            raise ValueError("The model returned no text.")

        return content.strip()

    def generate_poem(city: Optional[str]) -> Optional[str]:
        if city is None or not city.strip():
            return None
        return request_poem(city)

    poems = []
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        # Bound queued work while preserving input/result alignment.
        for batch in df.iter_slices(n_rows=BATCH_SIZE):
            cities = batch.get_column("random_word").to_list()
            poems.extend(executor.map(generate_poem, cities))

    output.write_table(
        df.with_columns(pl.Series("poem", poems, dtype=pl.String))
    )

```

Model specific wrapper

```
from concurrent.futures import ThreadPoolExecutor
from typing import Optional

import polars as pl
from ratelimit import limits, sleep_and_retry
from transforms.api import Input, Output, transform

from palantir_models.models import OpenAiGptChatLanguageModel
from palantir_models.transforms import OpenAiGptChatLanguageModelInput
from language_model_service_api.languagemodelservice_api import (
    ChatMessage,
    ChatMessageRole,
)
from language_model_service_api.languagemodelservice_api_completion_v3 import (
    GptChatCompletionRequest,
)

MAX_WORKERS = 10
BATCH_SIZE = 100

# Configure this against your project's actual model quota.
CALLS_PER_MINUTE = 500

SYSTEM_PROMPT = (
    "Write a two-sentence poem inspired by the city named "
    "in the user message. Return only the poem."
)

@transform.using(
    output=Output("/path/to/output_llm_generated"),
    source_df=Input("/path/to/fake_data"),
    model=OpenAiGptChatLanguageModelInput(
        "ri.language-model-service..language-model.gpt-5-6-luna"
    ),
)
def compute_poems(source_df, model: OpenAiGptChatLanguageModel, output):
    df = (
        source_df.polars(lazy=True)
        .select(pl.col("address").alias("random_word"))
        .collect()
    )

    @sleep_and_retry
    @limits(calls=CALLS_PER_MINUTE, period=60)
    def request_poem(city: str) -> str:
        request = GptChatCompletionRequest(
            [
                ChatMessage(ChatMessageRole.SYSTEM, SYSTEM_PROMPT),
                ChatMessage(ChatMessageRole.USER, city),
            ]
        )
        response = model.create_chat_completion(request)

        if not response.choices:
            raise ValueError("The model returned no completion choices.")

        content = response.choices[0].message.content
        if content is None or not content.strip():
            raise ValueError("The model returned no text.")

        return content.strip()

    def generate_poem(city: Optional[str]) -> Optional[str]:
        if city is None or not city.strip():
            return None
        return request_poem(city)

    poems = []
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        # Limit queued work; map preserves input order within each batch.
        for batch in df.iter_slices(n_rows=BATCH_SIZE):
            cities = batch.get_column("random_word").to_list()
            poems.extend(executor.map(generate_poem, cities))

    output.write_table(
        df.with_columns(
            pl.Series("poem", poems, dtype=pl.String)
        )
    )

```

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/18a1a82b0ae42235c7f01742c41871ed627abba6_2_690x456.png)image841×557 45.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/18a1a82b0ae42235c7f01742c41871ed627abba6.png)
