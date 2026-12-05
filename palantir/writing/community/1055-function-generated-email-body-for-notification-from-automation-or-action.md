---
title: "Function-generated Email Body for Notification from Automation or Action"
source_url: "https://community.palantir.com/t/1055"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0bbd6b4fc54a5b74985825de00239887e63564b21a08d5d2cf8c2e46610b3a6c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Function-generated Email Body for Notification from Automation or Action

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-16T15:25:44.748Z updated=2024-08-16T15:25:44.748Z -->

Hi there!

I am working on a function that generates the content for an email body, to be used in either a notification effect from an automation or in a notification effect for an action.  Platform documentation outlines the process for a “Notification Builder” function, but I wasn’t sure if an automation (or action) function-generated email body could also just take in an HTML string? When I wrote a version of the function below, the function doesn’t populate as an option to select.  It is published to master branch and tagged.

```
export function getExampleEmailBody (object: ObjectType): string {
    return (`  
    <h2>Example header</h2>
    <table style="width:100%;border:1px solid black;border-collapse:collapse;">
      <tr>
        <th style="border:1px solid black;padding:5px;text-align:right;">Object Property 1</th>
        <td style="border:1px solid black;padding:5px;">${object.objectProperty1}</td>
      <tr>
        <th style="border:1px solid black;padding:5px;text-align:right;">Object Property 2</th>
        <td style="border:1px solid black;padding:5px;">${object.objectProperty2}</td>
      </tr>
    </table>
        `);
}

```

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-16T15:55:28.455Z updated=2024-08-16T15:55:28.455Z -->

Hi @user , only functions that output the `Notification` type ([docs](https://www.palantir.com/docs/foundry/functions/configure-notifications/#defining-a-custom-notification)) can be used. However, you can use HTML as the content of the email notification, e.g.:

```
@Function()
public exampleHtmlNotification(object: ObjectType): Notification {
    const emailBody = `
        <h2>Example header</h2>
        <table style="width:100%;border:1px solid black;border-collapse:collapse;">
          <tr>
            <th style="border:1px solid black;padding:5px;text-align:right;">Object Property 1</th>
            <td style="border:1px solid black;padding:5px;">${object.objectProperty1}</td>
          <tr>
            <th style="border:1px solid black;padding:5px;text-align:right;">Object Property 2</th>
            <td style="border:1px solid black;padding:5px;">${object.objectProperty2}</td>
          </tr>
        </table>
    `;

    return Notification.builder()
        .shortNotification(ShortNotification.builder()
            .heading("Notification heading")
            .content("Notification content")
            .build())
        .emailNotificationContent(EmailNotificationContent.builder()
            .subject("Email subject")
            .body(emailBody)
            .build())
        .build();
}

```
