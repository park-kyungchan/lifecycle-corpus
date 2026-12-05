---
title: "How can I filter to audit logs for user-generated requests?"
source_url: "https://community.palantir.com/t/2863"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "66fc16cf9627be64d7a375ae86ba505bfe1e26cb64428be4b57808fd2a08fb93"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I filter to audit logs for user-generated requests?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-12T14:27:45.138Z updated=2025-02-12T14:27:45.138Z -->

Audit logs are emitted for each request to Palantir services. Sometimes, when a user makes a request to a service, the service may make addition requests to downstream services as part of fulfilling the request. This means that a single user-initiated action may result in multiple audit logs, one for each request in the request chain.

In many cases, I might want to view only the audit log for the user-initiated request, since this gives the most concise view of what action the user performed on which resources, and what the response was.

How can I filter to only the audit logs emitted for user-initiated requests?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-12T14:30:12.554Z updated=2025-02-12T14:30:12.554Z -->

User-initiated requests will generate audit logs with a non-empty `origins` field. This field contains the origin and any forwarded origins of a user-initiated request. If an audit log has an empty `origins` field, the associated request was not a user-initiated request.

```
allLogs.filter { log -> log.origins.size() > 0 }

```

Some subset of user-initiated requests will be made via an API gateway. This is a service that routes and handles requests to other Palantir services. In those cases, the audit log for the user-initiated request would have the category `apiGatewayRequest` and may not contain all the information about the request and response. To find audit logs that give information about what action the user performed on which resources, and what the response was, filter down to the audit logs generated for the requests made by the API gateway while fulfilling the user-initiated request. These will be the audit logs that have the same `traceId` as the original audit log and have a `userAgent` starting with the `service` in the original audit log.

To find more audit logs associated with an audit log with `category` `apiGatewayRequest`, `traceId` `123` and `service` `my-service`:

```
allLogs.filter { log -> log.traceId.equals("123") && log.service.equals("my-service") }

```

For all audit logs for user-initiated requests or API gateway initiated requests:

```
userInitiatedRequestLogs = allLogs.filter { log -> log.origins.size() > 0 }
apiGatewayRequestTraces = allLogs.filter { log -> log.categories.contains("apiGatwayRequest") }.select(service, traceId)
apiGatewayRequestLogs = apiGatewayRequestTraces.join(allLogs, where A.traceId=B.traceId && A.userAgent.startsWith(B.service))
logs = userInitiatedRequests.union(apiGatewayRequestLogs)

```

View more documentation at:

- [https://www.palantir.com/docs/foundry/security/audit-logs-overview/#audit3-logs](https://www.palantir.com/docs/foundry/security/audit-logs-overview/#audit3-logs) for information on the `origins`, `traceId`, `service`, `userAgent`, and `categories` audit log fields.

- [https://www.palantir.com/docs/foundry/security/audit-log-categories/](https://www.palantir.com/docs/foundry/security/audit-log-categories/) for information on the `apiGatewayRequest` audit category
