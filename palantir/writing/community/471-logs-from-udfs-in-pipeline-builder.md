---
title: "Logs from UDFs in Pipeline Builder"
source_url: "https://community.palantir.com/t/471"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "44a862da1b42cf119e1292064c9d9e4a9aaf954d53fe4650fad062fc2c8c204e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 6 regular posts); usernames omitted."
---
# Logs from UDFs in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-20T13:35:32.484Z updated=2024-06-20T13:35:32.484Z -->

I have a Java Map UDF running in a streaming pipeline. In my Java code, I have a `SafeLogger` that I use to output some debugging data. However, when I download the logs from the build screen, I do not see any logs from my UDF in the downloaded file.

Is there anything else I need to configure to get logs from my UDF?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-28T12:23:27.328Z updated=2024-06-28T12:23:27.328Z -->

It sounds like you have set up everything that is necessary to log output from your UDF in a builder pipeline. Based on my testing, it appears that logs are properly being displayed when run as part of a batch pipeline, but not as part of a streaming pipeline.

This is not expected and is a bug that we are currently investigating. In the meantime, if you would like to confirm that logging is correctly set up within your UDF, you can run it as part of a batch pipeline and see if the logs appear there. If so, then once this is fixed, you can expect them to appear in your streaming pipeline logs as well.

Thanks for surfacing this issue, and we will let you know once it has been resolved!

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-08-15T20:01:40.484Z updated=2024-08-15T20:01:40.484Z -->

Hi, could you share more detail about how you’re constructing this logger?  I was able to see logs from a UDF running as part of a batch pipeline with the following setup:

- Adding: `implementation 'com.palantir.safe-logging:logger' ` under the `dependencies` section of the subproject’s `build.gradle` file

- Constructing the logger as: `private static final SafeLogger log = SafeLoggerFactory.get(MyMapUdfImpl.class); `

- Logging as: `log.warn("Hello world");` from inside my UDF logic

If you try the above and it still doesn’t work, any other details you can share about how I may be able to reproduce this behavior would be much appreciated!

---

<!-- post 8 group=Palantirians admin=False moderator=False created=2024-08-23T17:14:52.579Z updated=2024-08-23T17:14:52.579Z -->

I don’t believe UDF logs are surfaced in preview, you would need to deploy the pipeline to view the logs.
