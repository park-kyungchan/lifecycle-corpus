---
event: devcon3
index: 3
video_id: f0x3m8BMNB0
title: "Product Launch: AIP Deployment at Scale | DevCon 3"
url: https://www.youtube.com/watch?v=f0x3m8BMNB0
duration: 18:57
session_type: product-launch
speakers:
  - name: Xinyi Wang
  - name: Raj Krishnan
products: [Foundry, AIP, AI FDE, Ontology, Workshop, OSDK, Apollo, DevOps, Marketplace]
organizations: [Palantir]
summary: Xinyi Wang and Raj Krishnan from the Marketplace team describe a journey of workflow building from level zero (editing in prod) through branching and multiple environments to level three, product delivery into many production environments. A live demo ships a dark mode change to a transcription app by cutting version 22 in DevOps, verifying it in staging, publishing it to Apollo and seeing it upgrade automatically in a second production environment. They highlight the new packaging UI (half the clicks, a third of the time, coming to enterprise users in July), the generally available environments tab, and security features such as code scanning and binary signing. The talk closes with a roadmap that includes patching V2 in July, default values, automated Apollo installs and upgrades, and public APIs for DevOps.
keywords: [devops, apollo, marketplace, product delivery, release management, packaging, staging, environments tab, branching, code scanning, binary signing, upgrades, foundry, ci/cd]
source: palantir/raw/talks/devcon3/devcon3-03-f0x3m8BMNB0.md
corrections: 16
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Product Launch: AIP Deployment at Scale | DevCon 3

## TL;DR
- The presenters describe four levels of workflow building: level 0 edits straight in one production environment, level 1 adds branching, level 2 adds separate dev and prod environments promoted with DevOps, and level 3 is product delivery into many production environments.
- Palantir uses Apollo, a continuous delivery platform, to deploy software into private networks, classified environments and disconnected environments such as satellites and trucks; this power is being brought to products built in Foundry.
- In the live demo, version 22 of the Scribbler app (adding dark mode) is packaged in DevOps, upgraded in staging, published to Apollo, and then upgraded automatically from version 21 in a second production environment.
- The new DevOps packaging UI needs about half the clicks and a third of the time, is coming to enterprise users in July, and is available now to dev tier enrollments; the environments tab for release management is now generally available.
- Security features include declarative project security, code scanning and binary signing; attesting to these guarantees in a supply chain security manifest is planned.
- Upcoming work: patching V2 in July, default values in DevOps, automated installs and upgrades for Apollo, larger product size limits, "crossdraw" [?] linked products, and public APIs for DevOps.

## Outline
1. [00:05-01:07] Introduction and agenda
2. [01:07-03:33] Motivation: levels of workflow building
   2.1 [01:40-02:17] Level 0: one production environment, edits straight in prod
   2.2 [02:17-02:55] Level 1: branching
   2.3 [02:55-03:33] Level 2: separate dev and prod environments with DevOps; level 3 introduced
3. [03:33-05:18] Level three: product delivery and Apollo
4. [05:18-08:47] Demo: the Scribbler application and a dark mode request
5. [08:47-11:04] Demo: creating a release in DevOps
   5.1 [08:47-09:25] Overview of the release flow
   5.2 [10:00-11:04] New packaging UI and publishing version 22
6. [11:04-12:24] Demo: verifying the release in staging
7. [12:24-14:10] Demo: publishing to Apollo and the upgrade in the production environment
8. [14:10-15:49] New DevOps features: packaging and the environments tab
9. [15:49-17:39] Security and product distribution via Apollo
10. [17:39-18:57] What is coming next and Q&A

## Transcript

### [00:05-01:07] Introduction and agenda

[00:05] **Xinyi Wang:** Hello. Thank you. Thank you, Enrag [?], for the introduction. I am Xinyi. This is Raj. We work on the Marketplace team. We are the team that's responsible for helping you scale the deployment of your workflows. You might have encountered our products using DevOps for release management, or you might be in Canary sessions today and tomorrow installing from Marketplace. Today we are going to show you some new product features and also give you a preview of the latest in B2B product delivery.

[00:40] **Xinyi Wang:** So here is what you can expect in the next 15 minutes. We're going to start off with a bit of motivation: when and why you should care about DevOps and product distribution. Next, we will do a live demo of the latest in B2B product delivery. We'll then zoom in and highlight a few features from the demo. And then finally, we'll end with a recap of what's coming next and some time for a Q&A.

### [01:07-03:33] Motivation: levels of workflow building

[01:07] **Xinyi Wang:** So, starting off with a bit of motivation. As you've seen in the pri [?] demos prior, Foundry is incredibly good at zero to one. You can build an entire end-to-end workflow in a matter of hours, as you will do in the hackathon. But as builders, you know that your application building doesn't stop when you have your first set of users. You have bugs to fix. You have features to add. Maybe you even have migrations to run. How do you do all of that without disrupting your users or compromising the stability of your production workflows?

[01:40] **Xinyi Wang:** So, we see workflow building as a journey through several different levels. I'm going to call it out up front that you don't have to go through all the levels. We've seen plenty of incredibly impactful workflows at zero and one. But we just want to show you what is possible within the platform today. So, let's walk through this journey together. Starting at level zero, you just have one production environment and you're making edits straight in prod. You don't have users yet and you're just trying to move fast, break things, and get it done. This is probably what you'll be doing in the hackathon or in the pilot phases of your projects.

[02:17] **Xinyi Wang:** Now, moving on to level one, you still have one production environment, but you're using branching to manage your changes. Maybe because you want more stability or maybe because you have more devs working together. Branching comes very naturally to devs. When you create a branch, you get a mini environment to yourself and you can make crosscutting changes across pipeline, Ontology, Workshop and have all of them reviewed and tested by someone else before you merge it into your production environment at once. Now moving beyond branching to level two, you start seeing more separation between dev and prod.

[02:55] **Xinyi Wang:** You set up different environments and you use DevOps to promote releases between them. This is useful if you want to dev against different data sources or if you want isolated test environments. It is more maintenance and setup than just using branching alone, but it gives you an additional level of stability and release management for your workflows that need it. And finally on to level three, product delivery. Instead of just going from dev to prod, you now have many production environments. You're not just building a workflow. You are delivering a product

### [03:33-05:18] Level three: product delivery and Apollo

[03:33] **Xinyi Wang:** to multiple customers. So, traditionally we've thought about software development as applications and services written in code. But when you're building in Foundry, you are also building software. You are encoding business logic. You are automating processes and you're delivering value just like any other coded application. And so in level three, we're building the infrastructure that lets you distribute and deploy your workflows into multiple production environments like any other software product. We'll now hand it over to Raj to tell us more. Thank you.

[04:11] **Raj Krishnan:** So, switching over, deploying products into disparate environments is something Palantir has had a lot of experience with, using Apollo, which is a continuous delivery platform. It's what enables us to deploy software beyond the public cloud and going all the way into private networks, classified environments, and even disconnected environments like satellites and trucks. Using multiple production environments usually seems counterintuitive, especially if you're coming from the B2C world where you have one instance that is serving all your customers. However, when you're working with institutions that have a lot of requirements, such as where their data lives, be it geographically, the networks they're a part of, or other

[04:49] **Raj Krishnan:** things, you want to be able to deliver your products where your customers need it to be. And for this we are bringing the power of Apollo to the products that you built in Foundry, the products that can be built with all the tools you have been seeing today, from the OSDK and Ontology as code through to aft [?] and other things in the Ontology, and all of it is something that you build once and deploy wherever you need to go. Sweet, and let's jump back for the demo and hand it off to Xinyi. Thank you.

### [05:18-08:47] Demo: the Scribbler application and a dark mode request

[05:18] **Xinyi Wang:** Cool. Okay, starting with the demo. Let's see. Okay, can we move over to my screen? Cool. So, here is the application that we are going to be delivering. It is a transcription widget with a bit of a twist. It records what you're saying in real time, but it also has help from a domain-specific corpus.

[05:51] **Xinyi Wang:** So, as you can see, I have trained it on terms related to AIP and DevCon. And so I can say something like, hey, remind me to learn more about AI FDE and the latest features in DevOps. Oh no, I didn't quite transcribe it very well, but it did pick out AI FDE. And then I can click on it and it gives me a definition. It might have picked this up, but this should have.

[06:27] **Xinyi Wang:** Cool. Okay. So, but you can imagine, let's go back to AI FDE. So you can imagine how this is useful in scenarios where precision and context is critical and where you might be talking about vocabulary and acronyms that a generic transcription service might not be able to pick up. So, we built this app last week and Raj saw it and thought it would be really useful for his use case as well. So I'll hand it over to Raj to show you how he has customized this product for his own use case, and then afterwards we'll walk through the steps to deploy a change from my dev environment into his

[07:05] **Raj Krishnan:** production environment. Sweet. Switching laptops. So what I did here is instead of using it for acronyms, I decided I actually want it to be a cheat sheet as I'm throwing out ideas for how I want to edit photos and also dots on, like, okay, this is the set of steps I need to do to actually go through the process of it. And what we find is that it gets pretty good at being able to identify these things. So I'm repurposing the application that was built for a completely different use case but using the same building blocks. So I can just go, I took a photo of the Golden Gate Bridge and this was done with extremely warm tones. Maybe I can go for a vintage effect. I'm not sure. Just throwing

[07:42] **Raj Krishnan:** ideas out there. It's something that will go on and it'll transcribe it and suggest things that I can do to actually get, yeah, like steps that I should go through to edit the photos as I wanted to. So I can just catalog my ideas there and get back to it rather than actually iterating through this whole process. And pretty convenient, except I wish it was in dark mode because it does not go with my laptop. Oh, dark mode.

[08:07] **Xinyi Wang:** Luckily, I have read Raj's mind and have implemented his feature request. And so, switching back to my laptop, now you're looking at my dev environment. You can see dev in the URL. And this is a slightly different version of the application. It now has a dark mode toggle. So I can click on it and switch it and enable dark mode. You can see I've also updated the CSS a little bit and so all of the other screens look nice as well. And so this is a change that I've made in dev. I have already cut a new tagged build. And now let's get this release onto Raj's environment.

### [08:47-11:04] Demo: creating a release in DevOps

[08:47] **Xinyi Wang:** Can we switch over to slides for a bit? Cool. Okay. So for this next part of the demo, we're going to be going between several different screens. And so before we do that, I'll walk you through an overview of what we're going to do, and then we'll actually show this in action. So here's a preview of the changes going in sequence, from left to right on the diagram. First we'll be creating a new release in DevOps and then we'll verify it in my staging environment. Notice that dev and staging are both environments that I have access to. And then we'll see the release published into an Apollo

[09:25] **Xinyi Wang:** hub. And then finally, the Apollo hub is connected to multiple downstream environments, including Raj's production environment where the updated app should show up. Now, switching back to my computer. So, I've already implemented a feature, but a release has not been made yet. And so, starting here in my dev environment, I have also already merged my code. And so to start creating a new release I go to DevOps and hit start a new version.

[10:00] **Xinyi Wang:** It is in the background. This is taking the latest from my code repository and then creating a transferable version of that resource. If you're using DevOps today, this might look a little different to you. This is actually the new packaging UI that we will be releasing to enterprise users in July. As you can see, it is a lot more streamlined, and one of the new features within this UI is that I can now group my inputs by linked products.

[10:29] **Xinyi Wang:** I have a lot of inputs in this case. So the application is the product that I'm trying to package and release, but this product has a lot of inputs because it relies on Ontology entities and functions. And so on the left-hand side you can see all of them as inputs. And what I could do is group it by linked products to make sure that all of my inputs will actually be satisfied by my Ontology. And in this case, you can see they are all, and so I am good to publish. So I can say dark mode in my change log and then go ahead with the publish.

### [11:04-12:24] Demo: verifying the release in staging

[11:04] **Xinyi Wang:** Now if you give it a sec, now we have version 22. And so this is good to go. Once I have a new version of my product, the first thing I want to do is to verify in my staging environment, because you just want to make sure it works. It doesn't mess up any of your data. And so to get to my staging environment I can simply go to the environments tab in DevOps. And so you can see I have an installation in my staging environment and there is an upgrade available. I can click into it and it is now updating automatically

[11:44] **Xinyi Wang:** to the version that I've just released. This should go through relatively quickly. I can follow. Ah, it is done. And if I take a look at the job history, you can see it is successful. And so if I just go back to my staging application, that this was what I was first demoing on, you can see there is no dark mode yet. But if I give it a refresh, dark mode should now show up. Hooray. There is now dark mode. I should test it and just want to make sure audio recording is still working. And it looks like it is okay. Now it is good to

### [12:24-14:10] Demo: publishing to Apollo and the upgrade in the production environment

[12:24] **Xinyi Wang:** go. So once it looks good on staging, I am ready to publish it into Apollo. Now let's take a look in Apollo. I already have Apollo pulled up, and I can simply search for my product. It is called Scribbler app. And you can see that the new version that we've just cut is already in Apollo. You can also see it has already completed its security scan that Raj will talk more about in a sec. And it's also being evaluated for promotion. You can also see that there are a few options that you have within Apollo to manage the release of this version.

[13:01] **Xinyi Wang:** I am able to manually promote it through pipelines or I can recall it. And then there are a few more options in the page as well. And so now that this release is in Apollo, we'll have Raj talk us through how it looks on his environment.

[13:01] **Raj Krishnan:** Sweet. Jumping back to my screen. So this installed using a Marketplace product. I'm just going to refresh it and hope that it's shown up, but I'm not sure. Oh, okay. It already has. So, I want to walk through what is, we should switch to Raj's screen. Yeah.

[13:33] **Raj Krishnan:** Oops. Yeah, I accidentally just refreshed it so we don't get the old version back. But yeah, so I hit refresh and this showed up. But I want to show what's happened in the background. So I had version 21 installed, which was what we were using in the past. But on refreshing we see that the upgrade to version 22 has evidently gone through, as we saw in the app. And what it's done in the background is that Foundry has triggered a job, similar to what we saw in the staging environment, which has taken us from version 21 to 22 and picked up the changes in here. And this is something that should just happen autonomously and you don't need to be thinking about

[14:10] **Raj Krishnan:** deployment. It should just get delivered for you. And so fixing the last problem, let's go back to dark mode. Great. Back to Xinyi to talk through some of the features.

### [14:10-15:49] New DevOps features: packaging and the environments tab

[14:10] **Xinyi Wang:** Cool. Okay. Now back to slides. Okay, so that was the end-to-end demo. We will now highlight a few of the new features you've seen and also talk through what's coming next.

[14:35] **Xinyi Wang:** So, first off, the most exciting change for those of you who are using DevOps today. We hear your feedback. Packaging is too many clicks. It feels slow. It feels clunky. So, we have completely revamped the packaging experience based on your feedback. Packaging is now faster than ever with far fewer clicks. In this example, I am packaging a new version of my product. And as you can see, I can do the same operation in about half the number of clicks and in a third of the time. It's an incredible improvement to usability and productivity, and we're really excited to have you try it out. This

[15:13] **Xinyi Wang:** is coming to enterprise users in July, but if you have a dev tier enrollment, you can try it out today. And also if you are, after your hackathon, wanting to package up your products on the DevCon stack, you can also try out this new experience. The second improvement to DevOps that I want to touch on is the environments tab for release management. If you were here at the last DevCon, you would have heard us tease this. This is now generally available. It makes managing installations across environments so much easier and so much more legible. So that's all the exciting stuff in DevOps.

### [15:49-17:39] Security and product distribution via Apollo

[15:49] **Xinyi Wang:** I will now hand it over to Raj to talk about product distribution via Apollo.

[15:49] **Raj Krishnan:** Thanks, Xinyi. And as I heard from Xinyi earlier, when you're building in Foundry, you are building software, and security and trust are critical here. You want every component to be verified, whether through code review, repository governance or automated code scanning. While these aren't always the things you want to be focusing on as builders, they're essential for shipping secure, compliant software. Our goal is to make these features available for you in Foundry for all the products you build while staying out of your way. We have introduced tools to manage your project security declaratively,

[16:27] **Raj Krishnan:** introduce code scanning and enable binary signing to prevent tampering of any product bundles built within the platform. And looking ahead, we want to start attesting to these security guarantees when publishing a product and embedding them as part of the supply chain security manifest so that it can be picked up by downstream systems for verification. In short, we want you to focus on building the product and Foundry will take care of helping you ship secure software. And once I'm actually done building it, you want to step over to installation.

[17:00] **Raj Krishnan:** Deploying it smoothly into each of your customers' environments. The Marketplace Apollo integration really streamlines this process and handles dependencies, configuration and more. And it pretty much ensures seamless installations every single time. And as you start to scale beyond the first installation, you might have multiple customers and these might span cloud environments, classified networks or even edge devices. This starts to get super overwhelming, and this is where Apollo comes in and really starts to shine, because it makes the management of multi-environment systems a complete breeze, as it offers release channels,

### [17:39-18:57] What is coming next and Q&A

[17:39] **Raj Krishnan:** promotion pipelines and other features which get convenient when you have a thousand or more installations, as we do for some of our products. These are capabilities that we have built with over a decade of operating experience, and we're getting them out of the box for you when you're using Apollo. So the things in the previous slide and this are things that we are iterating on in a closed beta with a few customers right now, and stay tuned for updates. Back to Xinyi.

[17:39] **Xinyi Wang:** Oh, thank you, Raj. So to wrap up this presentation, here is a preview of what's coming next, and a few things on the horizon that didn't quite make it into the demo, but we're super excited about. As I mentioned, patching V2 is releasing in July.

[18:18] **Xinyi Wang:** We're also adding the ability to configure default values in DevOps. This means fewer configurations on installation and more automatic upgrades. We're also enabling automated installs and upgrades for Apollo. We're working on increasing product size limits. We're enabling crossdraw [?] linked products. And finally, we're working on public APIs for DevOps so you can manage upgrades and installations as part of your own CI/CD setup.

[18:48] **Xinyi Wang:** That is all of our prepared content. Time for a Q&A. Thank you.

## Key facts

| Fact | Value | Time |
|---|---|---|
| Time budget for the talk | 15 minutes | 00:40 |
| Workflow building levels described | Levels 0 to 3 | 01:40 |
| Apollo deploys into | Private networks, classified environments, disconnected environments such as satellites and trucks | 04:11 |
| Demo app | Transcription widget (Scribbler app) with a domain-specific corpus | 05:18 |
| Version released in demo | Version 22 (dark mode); production had version 21 | 11:04 |
| Packaging UI availability | Enterprise users in July; dev tier enrollment today | 10:00, 15:13 |
| Packaging improvement | About half the clicks and a third of the time | 14:35 |
| Environments tab for release management | Generally available | 15:13 |
| Security features | Declarative project security, code scanning, binary signing | 15:49 |
| Installations for some Palantir products | A thousand or more | 17:39 |
| Operating experience behind Apollo | Over a decade | 17:39 |
| Patching V2 | Releasing in July | 18:18 |
| Roadmap | Default values in DevOps, automated installs and upgrades for Apollo, increased product size limits, "crossdraw" [?] linked products, public APIs for DevOps | 18:18 |

## Corrections log

| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:05 | Enrag | Enrag [?] | low | Introducer name not certain from context |
| 00:05 | Ciney | Xinyi | medium | Speaker named Xinyi Wang in the video description; ASR garble of the self-introduction |
| 01:07 | pri | pri [?] | low | Unclear word before "demos prior"; kept raw |
| 04:11 | Palunt | Palantir | high | Company name |
| 04:11 | desperate environments | disparate environments | high | Context: different customer environments |
| 04:49 | ontogy as code | Ontology as code | high | Palantir term |
| 04:49 | aft | aft [?] | low | Unclear product name between OSDK and Ontology; kept raw |
| 04:49 | Vinnie | Xinyi | medium | Handoff back to co-presenter Xinyi |
| 05:51 | AFD | AI FDE | medium | Product acronym from the spoken phrase "AI FDE" just before; also at 06:27 |
| 08:07 | Roger's | Raj's | high | Environment belongs to presenter Raj; also at 09:25 and 13:01 |
| 13:01 | Paulo | Apollo | high | Product name, preceded by "published into Apollo" |
| 14:10 | Sydney | Xinyi | medium | Handoff to co-presenter Xinyi |
| 15:49 | Zini | Xinyi | medium | Raj refers to co-presenter Xinyi (text at 15:49) |
| 15:49 | Siri | Xinyi | medium | Thanks to co-presenter Xinyi |
| 17:39 | Zeni | Xinyi | medium | Handoff to co-presenter Xinyi |
| 18:18 | crossdraw | crossdraw [?] | low | Unclear word in "crossdraw linked products"; kept raw |
