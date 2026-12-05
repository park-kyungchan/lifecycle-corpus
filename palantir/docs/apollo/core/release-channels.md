---
title: "Documentation | Core concepts > Release Channels"
source_url: "https://www.palantir.com/docs/apollo/core/release-channels/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
![releases overview](/docs/resources/apollo/core/header_releases.png)

# Release Channels

## Overview

**Release Channels** group [Product Releases](/docs/apollo/core/products-releases-versions/) and [Module Releases](/docs/apollo/core/modules/#module-releases) based on common attributes such as their stability and their labels. Environment operators subscribe Entities in [Environments](/docs/apollo/core/environments/) to Release Channels. During its resolved maintenance window, Apollo will upgrade the Entity to the most recent Release on the Release Channel that passes all [constraints](/docs/apollo/core/plans-and-constraints/#constraints).

Apollo has a set of default Release Channels and additionally supports [custom Release Channels](/docs/apollo/managing-release-channels/create-custom-release-channel/).

## Entity Release Channels

Apollo determines the Release Channel an Entity tracks using the following order of precedence:

1. The Entity's own Release Channel override, set in the [Environment settings](/docs/apollo/managing-environments/environment-settings/#set-default-release-channel).
2. The Release Channel of the [Module installation](/docs/apollo/core/modules/#release-channels) that manages the Entity, if the installation overrides the Environment's default.
3. The Environment's default Release Channel.

## Release Channel promotion

A Release can be added to a Release Channel in one of three ways:

* A Release can be automatically added to a default Release Channel when it is published to Apollo.
* [Release Channel contributors](/docs/apollo/core/authorization/) can manually add Releases to Release Channels if the Release satisfies the [label requirements](/docs/apollo/managing-labels/product-release-labels/#label-requirements-for-release-promotion) for the Release Channel.
* Product and Module editors can configure Release promotion pipelines that will automatically add Releases to successive Release Channels during configured [maintenance windows](/docs/apollo/core/plans-and-constraints/#maintenance-window-constraint) if they meet necessary [label](/docs/apollo/managing-labels/product-release-labels/#label-requirements-for-release-promotion) and [health](/docs/apollo/managing-release-channels/configure-promotion-pipeline/#health-requirements-for-release-promotion) requirements. *Only* Product Release pipelines can be configured with health requirements for promotion.

### Default Release Channels

There are three default Release Channels in Apollo that a Release may automatically be added to when published: `DEV`, `RELEASE_CANDIDATE`, and `RELEASE`. Releases are added based on the format of their version number, which determines the version type:

* Releases with version type `Release` are added to the `DEV`, `RELEASE_CANDIDATE` and `RELEASE` Release Channels.
* Releases with version type `Release Candidate` are added to the `DEV` and `RELEASE_CANDIDATE` Release Channels.
* Releases with versions of other types are added to the `DEV` Release Channel.

Learn more about [Product Release version types](/docs/apollo/apollo-product-specification/product-versions/).

### Manual Release Channel promotion

Release Channel contributors can manually add Releases to their Release Channel. This is useful when manual testing or validation is required before promoting a Release to Release Channels that are upstream in the promotion pipeline. Manual promotion can also be useful when responding to a support or stability incident in which you need to override the configured Release Channel promotion pipeline.

Learn more about the [manual promotion workflow](/docs/apollo/managing-release-channels/manual-promotion/).

### Release promotion pipeline configuration

Product and Module editors can configure Release promotion pipelines that define the promotion of Releases from one default or custom Release Channel to other Release Channels. They can set:

* The sequence of Release Channels that a Release must go through to reach the terminal Release Channel.
* The criteria that need to be satisfied at each stage of the promotion pipeline.

Learn more about [how to configure a Release promotion pipeline](/docs/apollo/managing-release-channels/configure-promotion-pipeline/).

### Default promotion pipelines

Hub administrators can configure a default promotion pipeline for the Hub that serves as a starting point for new Products and Modules.

When the first Release of a new Product or Module is published, Apollo populates that Product or Module's promotion pipeline from the relevant Hub default. Changes to a Hub's default promotion pipeline do not apply retroactively to Products or Modules that already have a promotion pipeline configured. Hub administrators can [apply the default to existing Products](/docs/apollo/managing-release-channels/configure-promotion-pipeline/#apply-the-default-to-existing-products) with no pipeline set.

Learn more about [configuring default promotion pipelines](/docs/apollo/managing-release-channels/configure-promotion-pipeline/#default-promotion-pipelines).

### Promotion timeouts

Apollo enforces several timeouts to prevent promotions from remaining in progress indefinitely.

* **Soak duration timeout:** During canary soaking, if twice the configured soak duration passes without the health conditions being met, the promotion is canceled. Weekend time is excluded from this calculation. For example, if the soak duration is 24 hours, the promotion times out after 48 hours of weekday time without healthy canaries. This timeout is disabled if the version being soaked is the latest Release on the source channel that has not been recalled, since there is no newer Release to promote.
* **Waiting for canaries timeout:** If canary Entities are unable to reach the version that is promoting, the promotion is canceled after seven days.
* **Overall promotion timeout:** If a promotion has been running for more than 30 calendar days, it is canceled. Unlike the other timeouts, this is a wall-clock timeout that does not exclude weekends. This can occur if a promotion is stuck waiting for label requirements or maintenance windows to be satisfied.
