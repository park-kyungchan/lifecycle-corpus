---
title: "Documentation | Settings > Muting, pausing, and expiration"
source_url: "https://www.palantir.com/docs/foundry/automate/muting-pausing-expiration/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Muting, pausing, and expiration

Automations can be [muted](#muting-an-automation), [paused](#pausing-an-automation), or [configured to expire](#automation-expiration).

## Muting an automation

Automations can be muted by users or automatically by the system. When an automation is muted, the condition continues to be evaluated and [activity](/docs/foundry/automate/history/) is still recorded. However, no effects will be triggered. The automation can be unmuted at any time by a user with an `Editor` role on the automation.

### Auto-mute

When the **Auto-mute this automation** setting is enabled, the automation will automatically mute when all effects fail for at least 80% of the past 30 events.

![Auto-mute setting in the automation configuration.](/docs/resources/foundry/automate/auto-mute.png)

## Pausing an automation

While an automation is paused, scheduled and live triggers do not run. You can still run the automation manually or retry events; the interface warns that scheduled and live triggers remain disabled. Pausing also interrupts active executions. A user with an `Editor` role on the automation can resume it at any time.

:::callout{theme="warning"}
Expired, trashed, and otherwise disabled automations continue to block all execution, including manual runs.
:::

![Expiration date configuration](/docs/resources/foundry/automate/muting-pausing-configuration.png)

## Automation expiration

Automations can be configured to have an expiration date or to run indefinitely. The longest permitted expiration date is six months from the present time. The expiration date can be updated at any time by a user with an `Editor` role on the automation.

The expiration date can be viewed and modified in the **Summary** tab of the automation edit wizard. Click on an automation to view the automation overview panel and then select **Edit automation**. Then, open the **Summary** tab to access the expiration date configuration.

![Expiration date configuration](/docs/resources/foundry/automate/summary-expiration-date-config.png)
