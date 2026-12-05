---
title: "Documentation | Managing Notifications > Team notifications"
source_url: "https://www.palantir.com/docs/apollo/managing-notifications/team-notifications/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Team notifications

Notifications are designed for teams to easily receive notifications for all their resources that they own. You can configure a Slack or email [team contact](/docs/apollo/managing-teams/team-contacts/) in the team settings page, and select the type of notifications you want to receive.

When the team is set as the contact team on Products or Environments, the team will receive notifications for these resources that match the notification preferences configured for that contact team.

![Set up team contact](/docs/resources/apollo/managing-notifications/setup-team-contact.png)

:::callout{theme="warning"}
While you can add a PagerDuty contact for a team, PagerDuty is not supported for notifications.
:::

## Non-owned resources

If you would like to receive notifications for a resource that is not owned by your team, navigate to the notifications settings page for that resource and select the **For Team** tab. Then select the team and contact you would like to receive notifications.

![Set up non-owned resource](/docs/resources/apollo/managing-notifications/subscribe-team-contact.png)

## Set up email allowlist

Any email destination that you would like to send notifications for requires the domain to be added to the [Control Panel email allowlist](../../foundry/email/email-allowlisting.md).
Without this step, emails will not leave the platform.
