---
event: developers
index: 1
video_id: 8aBPbQgqU5U
title: "Pipeline Monitoring | How to Start Monitoring Data Health in Palantir Foundry"
url: https://www.youtube.com/watch?v=8aBPbQgqU5U
duration: 5:58
session_type: tutorial
speakers:
  - name: Unknown speaker 1
products: [Foundry, Ontology]
organizations: []
summary: A tutorial on starting pipeline monitoring in Palantir Foundry with dataset health checks. The presenter reads an existing time-since-last-updated check that has been critical for 133 days on a flights dataset, then adds a job status check on a clean dataset that escalates to critical after three failed jobs. The video covers how to subscribe to a health check for Foundry notifications and email, and the option to create an issue automatically when a check fails.
keywords: [health checks, data health, pipeline monitoring, foundry, dataset, job status check, thresholds, critical alert, notifications, subscriptions, issues, stale data, build history]
source: palantir/raw/talks/developers/developers-01-8aBPbQgqU5U.md
corrections: 0
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Pipeline Monitoring | How to Start Monitoring Data Health in Palantir Foundry

## TL;DR
- Data health checks automatically alert you when something goes wrong with a dataset or pipeline, so end users are not the first to notice stale data.
- The flights dataset shows a critical failure on the time since last updated check, after 133 days of staleness; the check started firing moderately after seven days and escalated to critical after nine days.
- The health tab on a dataset gives current health status plus historical health indicators for traceability and root causing.
- A job status check can be added with a simple save; a threshold can escalate it to critical, in the demo after three job failures.
- Creating a health check yourself subscribes you automatically; subscribers can follow all failures or only critical ones and receive a Foundry notification and an email.
- A health check can be configured to create an issue automatically and assign it to a designated person.

## Outline
1. [00:15-01:33] Why pipeline health checks matter
2. [01:33-02:51] Reading the existing health checks on the flights dataset
3. [02:51-04:06] Adding a job status check with an escalation threshold
4. [04:06-05:25] Notifications: subscriptions and automatic issues
5. [05:25-05:58] Wrap-up

## Transcript
### [00:15-01:33] Why pipeline health checks matter

[00:15] **Unknown speaker 1:** Reliable applications require reliable pipelines. You may have built a production pipeline, but how can you ensure that it continues to run smoothly and in line with your expectations without having to manually check it every day, or every hour, or worse? Data health checks can automatically alert you when something goes wrong with your dataset or your pipeline, so there's no more waking up to an unexpected or unanticipated email from an end user who's looking at stale data, because now you'll be immediately notified as to when and where something goes wrong. When thinking about the health of a dataset or pipeline, there are many factors that come into play. Examples include: did the recent build, when was the last time it was updated? If it's an Ontology backing dataset, you may also need to think about whether the sync succeeded, and did it do so in an expected time frame? And there are many, many more. Now, if we were to brute force this process, we could do things such as manually inspecting the build history, looking at the contents of the dataset, the dates, etc. But instead, we can avoid this process entirely by relying on these checks automatically evaluating. Let's jump onto Foundry and have a look at what this looks like on one of the datasets that you may have seen in a previous video called...

### [01:33-02:51] Reading the existing health checks on the flights dataset

[01:33] **Unknown speaker 1:** Now, here we are looking at the flights dataset. On the left pane, I can already see a section titled health checks. From here, I can see an overview of the health checks on this dataset, which include answers to some of the questions I asked a few minutes ago. Now, I can already see that something is wrong, indicated by the critical failure on the time since last updated check. So for additional clarity, let's click view details to see more about this. From there, we've been brought to the health tab on the dataset, which gives us a more detailed breakdown of the dataset's health. So now, not only can I see the current health status, but also indicators representing the historical health of this dataset, allowing for better traceability and root causing. So normally, a dataset critically alerting after 133 days of staleness would lead me to drop absolutely everything to fix it, but in this case, we're just looking at a training pipeline that hasn't been modified in a while, so I'll at least finish off this video before doing something about it. But if we look into the configuration of this check, I can actually see that this alert started firing after seven days in a moderate fashion, and then it escalated to critical after nine days. So if this was in fact a production pipeline, we definitely would have done something about it by now.

### [02:51-04:06] Adding a job status check with an escalation threshold

[02:51] **Unknown speaker 1:** So now that you know what a health check looks like, let's add our own on a clean version of this dataset. Here at the bottom, we can see a health check helper, which shows the different categories of checks that we can add to our dataset. Let's begin by adding a job status check. Now, a dataset's job or build can fail for many reasons, anywhere from computational memory and resource related problems to, well, poorly written code, though I hope that's not the case for you. For the most simple configuration, we can just hit save straight away. We could also add a description to help others understand this check in the future. But now, if the build fails, the check will flare up. Let's assume that this is a pretty important pipeline, so we'll definitely need to add some thresholds to determine critical urgency, which will allow us to prioritize the different health checks when they fire. For example, if a build fails once, it could be the result of a transient network failure, but it also could mean that bad code has been merged. So for this case, we'll set it to escalate to critical after three attempts, meaning that after the third job failure, we will get a critical alert coming through our notification system.

### [04:06-05:25] Notifications: subscriptions and automatic issues

[04:06] **Unknown speaker 1:** Now, health checks can't do very much if no one's aware of them, so one final thing we have to be careful about is who will get notified if this check fails, and there are two main ways of doing this. First, you can subscribe to a health. Here we can see this I symbol that says all failures, which actually indicates that we're already subscribed to this, and that's because if you create any health check yourself, you're automatically subscribed. Now, for the purposes of demonstration, I'll unsubscribe and then re-subscribe. When you're not subscribed to a health check, you'll see the option to click, and from here, you can either subscribe to all of the failures or just the critical ones. Being subscribed means you get a Foundry notification and an email when your check fails, though technically you can modify your notifications in your account settings. Additionally, if we go back to the configuration of this health check, you may have seen the option to automatically create an issue when this check fails. If we check this, it will create an issue and assign it to a designated person or...

### [05:25-05:58] Wrap-up

[05:25] **Unknown speaker 1:** You'll hear more about issue management in a later video, so keep your eyes... So now we've added a check on this dataset, and I hope that gives you a better understanding of what health checks look like and how they can keep your production pipelines running nice and... If you want to learn more about health checks, check out the documentation on Foundry. Otherwise, stay tuned for more videos. Thanks for watching.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Staleness shown on the flights dataset time since last updated check | 133 days, critical failure | 02:12 |
| Time before the check's alert started firing in a moderate fashion | 7 days | 02:12 |
| Time before the check's alert escalated to critical | 9 days | 02:51 |
| Job status check escalation threshold set in the demo | critical after 3 attempts (third job failure) | 04:06 |
| Who is subscribed automatically | the creator of a health check | 04:06 |
| Subscription options | all failures, or only critical ones | 04:44 |
| Subscription delivers | a Foundry notification and an email | 04:44 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| None stated. | | | | |
