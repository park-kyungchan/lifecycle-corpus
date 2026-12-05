---
title: "What are the different ways to pull Foundry logs in QRadar ? Splunk?"
source_url: "https://community.palantir.com/t/1004"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "86250aaa3cc720f24630c302d33a1c9ef8735757b50691405f08de42379ec0f2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# What are the different ways to pull Foundry logs in QRadar ? Splunk?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-08-12T13:27:11.024Z updated=2026-11-12T08:47:34.963Z -->

I want to forward [the logs from Foundry](https://www.palantir.com/docs/foundry/security/audit-logs-overview/) to QRadar or Splunk for analysis ?

What are the way(s) to expose the logs from Foundry to QRadar ?

What are the way(s) to expose the logs from Foundry to Splunk ?

To what I see:

- [External Transforms](https://www.palantir.com/docs/foundry/data-integration/external-transforms-source-based/#import-and-configure-the-external_systems-decorator) to push rows to the API exposed by those systems

- [Foundry S3 API](https://www.palantir.com/docs/foundry/data-integration/foundry-s3-api/) to expose an S3-like API for those systems to pull data themselves

- [BI Connector](https://www.palantir.com/docs/foundry/analytics-connectivity/overview/), for those systems to be able to have a JDBC connector to pull the data they need from Foundry

- [of course - analyse those logs directly in Foundry ![:wink:](https://emoji.discourse-cdn.com/apple/wink.png?v=16) ]

EDIT: A newer way to export the logs to Splunk is for Splunk to pull the logs from Foundry. See [https://www.palantir.com/docs/foundry/security/audit-logs-overview#audit-ingest-directly-to-siem](https://www.palantir.com/docs/foundry/security/audit-logs-overview#audit-ingest-directly-to-siem)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-08-15T08:51:45.615Z updated=2024-08-15T08:51:45.615Z -->

We are exporting our logs to Splunk in production using external transforms and their API.

It works very well and the script is very simple. It was a requirement for us to push the data, so it was definitely the best solution in our case.

I hope this is useful and if you need help with the script please reach out!

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-10-31T16:38:55.015Z updated=2024-10-31T16:38:55.015Z -->

Sure!

```
EVENTS_RESPONSE_SCHEMA = {
    "start": pl.Datetime,
    "end": pl.Datetime,
    "response": pl.Utf8,
    "data": pl.Utf8,
}

def send_events(splunk_source, events_df, output):
    client = splunk_source.get_https_connection().get_client()
    token = splunk_source.get_secret("additionalSecretToken")

    events_df = events_df.polars()

    if events_df.is_empty():
        return

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Splunk {token}",
    }

    rows = []
    for row in events_df.iter_rows():
        event = row[0]
        current_time = datetime.now()

        json_data = {
            "event": event,
            "source": SOURCE,
        }

        response = client.post(SPLUNK_URL, headers=headers, json=json_data)

        row = (
            current_time,  # start
            datetime.now(),  # end
            json.dumps(response.json()),  # response
            json.dumps(json_data),  # data
        )

        rows.append(row)

    exports = pl.DataFrame(rows, schema=EVENTS_RESPONSE_SCHEMA, orient="row")
    output.write_table(exports)```
```
