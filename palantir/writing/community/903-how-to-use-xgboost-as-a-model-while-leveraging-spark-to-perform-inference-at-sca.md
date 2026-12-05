---
title: "How to use XGBoost as a model while leveraging Spark to perform inference at scale?"
source_url: "https://community.palantir.com/t/903"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "dd88c7e227ba63e0812bacfb7f1feb82bdc6e0a2a7511cb171d7f0bc54a1b4f6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to use XGBoost as a model while leveraging Spark to perform inference at scale?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-08-01T16:57:24.704Z updated=2024-08-01T16:57:24.704Z -->

I’ve developed a XGBoost model in Foundry, but it’s using Pandas dataframe and seems to be not that efficient on large volume of data.

How can I perform inference on very large dataset, potentially by leveraging spark for the XGBoost to execute the inference ?

Would there be a template for an XGBoost model in particular, as an example or a starting point ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-05T12:38:40.682Z updated=2024-08-05T12:38:40.682Z -->

You could write a UDF that can run distributed on the Spark workers.

```

model = load_model()

@pandas_udf(returnType=DoubleType(), functionType=PandasUDFType.SCALAR)
def predict(*cols):
    pandas_df = pd.concat(cols, axis=1)
    pandas_df.columns = COLUMNS 

    # string -> categorical (required by XGBoost)
    for col in CATEGORICAL_COLUMNS: 
        pandas_df[col]=pandas_df[col].astype("category")
   
    yhat = model.predict_proba(pandas_df)
    return pd.Series(yhat[:,1])  

df = df.withColumn("yhat", predict(*[F.col(col) for col in COLUMNS])        

```

Also, I just checked and it seems that XGBoost have some APIs to work directly in spark. Worth checking out. https://xgboost.readthedocs.io/en/stable/tutorials/spark_estimator.html
