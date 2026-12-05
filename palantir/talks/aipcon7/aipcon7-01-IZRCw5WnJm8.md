---
event: aipcon7
index: 1
video_id: IZRCw5WnJm8
title: "Redefining Wealth Management | Citi Wealth at AIPCon 7"
url: https://www.youtube.com/watch?v=IZRCw5WnJm8
duration: 8:05
session_type: customer-talk
speakers:
  - name: Joseph Bonanno
    role: Global Head of Data Analytics & Innovation, Citi Wealth
products: [Foundry, Ontology]
organizations: [Citi Wealth, Palantir, DocuSign]
summary: "Joseph Bonanno of Citi Wealth describes how Palantir Foundry and the Ontology bring together client and securities reference data that is fragmented across 55 to 100 systems. In a demo he shows automated account opening, where a process that took nine days now takes seconds, and an end-to-end process view of 8 activities across 19 systems. He presents the global federated client master (GFCM) that synchronizes client data across legacy systems, and AI-driven next best actions for financial advisers. He states that speed to market for onboarding, KYC checks and new securities has decreased by at least 90%."
keywords: [citi wealth, wealth management, foundry, ontology, account opening, kyc, docusign, global federated client master, data synchronization, next best action, financial advisers, intelligent automation]
source: palantir/raw/talks/aipcon7/aipcon7-01-IZRCw5WnJm8.md
corrections: 12
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Redefining Wealth Management | Citi Wealth at AIPCon 7

## TL;DR
- Citi Wealth operates in over 100 countries, serves over a million million-dollar households, and moves 5 trillion dollars a day.
- A client's data sits in 55 to 100 different systems, and an address change requires a human to update 55 systems.
- Account opening, which would take nine days, now takes seconds with Palantir streaming events to KYC systems and DocuSign.
- Citi Wealth can now see the end-to-end process for the first time: 8 activities, each with over a hundred processes across 19 systems.
- The global federated client master (GFCM) synchronizes client data across old systems, and 50 people on a process became one person.
- Speed to market for onboarding accounts, KYC checks and new securities has decreased by at least 90%.

## Outline
1. [00:02-01:09] Introduction to Citi Wealth
2. [01:09-01:49] Fragmented systems and partnering with Palantir
3. [01:49-02:52] Reference data in Foundry and the Ontology cockpit
4. [02:52-03:52] Automating account opening
5. [03:52-05:00] End-to-end process visibility
6. [05:00-06:13] Global federated client master
7. [06:13-07:16] AI-driven adviser tools
8. [07:16-08:05] Impact and closing

## Transcript

### [00:02-01:09] Introduction to Citi Wealth

[00:02] **Joseph Bonanno:** Hey guys, good afternoon. Hard to top the Shelby, but I'll do my best. Three things before I get started. One, I joined Citi Wealth about nine months ago. Two, I came here to revolutionize and disrupt wealth management as we know it. If you are one of my competitors, you should fear us because I am about to crush you. Full stop. Okay. So, first let me tell you a little bit about Citi. In terms of the brand, how long we've been around, it's been a couple hundred years of this business. We are super global. We're in over a 100 different countries.

[00:32] **Joseph Bonanno:** We service some of the world's change makers. I'll call them the billionaires of the world that have families in different jurisdictions, investments all over the place, and run businesses and companies across the globe. We also have over a million clients, million-dollar households, all over the world as well. We move money around the planet, 5 trillion dollars a day, equal to sort of Germany's GDP. But the reality is it's super fragmented. Our systems are archaic, slow, and honestly this story is less about sort of analytics and anomaly detection. It's more about what I'll call intelligent automation, optimization, and synchronization at scale.

### [01:09-01:49] Fragmented systems and partnering with Palantir

[01:09] **Joseph Bonanno:** You're a client of ours. Your DNA sits in like 55 to 100 different systems. So your first name, your last name, your birthday, investment objectives, risk tolerance, you name it, is all fragmented. And guess what? If you make an address change, like literally log online, it goes to a human who has to log into 55 systems to update it. That's not going to work. Okay, but in comes Palantir, and I only work with cutting edge partners. And I'm as arrogant as, you know, some of the Palantir folks were day one. To be honest with you, they said, "Listen, we're going to tell you things that you don't want to hear." Similar to what Alex said in the beginning, and if you don't want to work with us, we're not the right partner. I said, "Game on. Let's go." So anyway, let me get to the reality of what's going on here. So, less about slides, more demo than anything else. So, effectively,

### [01:49-02:52] Reference data in Foundry and the Ontology cockpit

[01:49] **Joseph Bonanno:** we're starting with all of our reference data. So, think about client data, securities in our world. So, think of Apple, technology. It's in this sector, industry. We have real-time prices, corporate actions, stock splits, and all that fun stuff. We're putting all that into the DNA of Foundry and our Ontology. What you see in front of you is a bit of a cockpit. So, I can see real time as customers open up accounts, as new securities come in the market, or, you know, an event like a stock split is taking place.

[02:20] **Joseph Bonanno:** But really, let me dig into all the stuff that's happening. So what you see here as well is a bit of how many accounts are getting opened on the fly, people making deposits, moving money. At the lower right-hand corner, you see us bringing together that client DNA in a single place. My team alone is probably in 14 countries. So even getting them to synchronize and align to do analytics and cool things like AI, it's a bit tough. I'm going to click into the experience now around opening an account.

### [02:52-03:52] Automating account opening

[02:52] **Joseph Bonanno:** What you'll see on the page is a bunch of things happening. So, when you log into a system and you put in all of your information, effectively what's happening is a bunch of signals are taking place and we're automating each and every process of the account opening life cycle. But today that's manual, humans going in system by system by system. I'll show you a deeper example in a second. Imagine you're that client and you come online. You upload your passport. You fill out like the seven questions.

[03:19] **Joseph Bonanno:** It comes to a person. Well, behind the scenes, a couple things. One, we have to validate your address to make sure it's a legal address. And in the US, we might have to send it to a database. Palantir is actually shooting and streaming events real time and then coming back and saying, "Yes," it's also streaming events to our KYC systems to make sure this isn't like a terrorist known location or something or other. It's also then invoking potentially a DocuSign to actually send out to the client systematically. So when the client signals back, it comes back and it's lifting the data off the passport and any inund [?] different countries all across the globe.

### [03:52-05:00] End-to-end process visibility

[03:52] **Joseph Bonanno:** So this sort of process would take like nine days. Now it takes like seconds. So it's pretty instantaneous, and that's just one example. Let me show you a little bit more. I'm now going to show you the end-to-end process going across the top. What you'll see is a bunch of activities. So you see one through eight, and what you see going down in the bottom is all these services that I just mentioned. So within each of the activities there could be over a hundred processes across 19 different systems.

[04:22] **Joseph Bonanno:** So the green checks means, hey, it's processing real time, and anytime there's an issue, maybe the passport didn't get read correctly or maybe the person's waiting on, you know, clicking on the DocuSign, we're getting alerted, and ultimately until it's complete. What's really cool here though is this is the first time ever anyone's even seen the end-to-end process. It took Palantir to come in to actually, the two people that sit next to each other didn't even realize, like, oh wow, I didn't know that if you put this extra data upstream or you had this drop-down it impacted me. So now we can see side by side all of the processes and effectively we took, you know, nine days into minutes and, you know,

### [05:00-06:13] Global federated client master

[05:00] **Joseph Bonanno:** 50 people sometimes into like one single person. We've replaced pretty much all the makers. We still have some checkers. But this automation at scale, we're looking at every single workflow possible. And this allows us to build even new capabilities and new online services. What you see here, we call it the GFCM. It's our global federated client master. So think of that as my DNA. All the things I just said, first name, last name, birthday, investment objectives, risk tolerance. We're deeply integrated into all of our systems. Think of this like iCloud with your iPhone. It's the easiest analogy, right? So, you log in, you have your iPhone, you have

[05:37] **Joseph Bonanno:** an iPad, you have a MacBook, you go on vacation, and maybe you log into some third party, you know, iCloud. You make one change. This thing synchronizes it all. And guess what? Some of these old school systems, it's like, hey, this many characters, it only can handle blah blah blah blah blah. Well, Palantir orchestrates that entire synchronization process, which is pretty slick. So for us, having people go through system by system is, you know, gone, and those days are over, and as of, you know, Palantir synchronizing it is the cool thing here. Let me show you a little bit more about how we bring this data together in depth because it's pretty

### [06:13-07:16] AI-driven adviser tools

[06:13] **Joseph Bonanno:** complicated given that we're in 100 countries and if you're that family that has global DNA and your kids have an account with us in the US and you have a family office in Singapore, we're bringing it together. What's really cool on the right-hand side is the power that I can now bring. So if you think about a financial adviser who has a thousand clients, how do I know that you have Facebook that's downgraded, Obama [?], CD coming due, it's your birthday, and guess what? You live in California, maybe there's a wildfire going on. Well, I can actually stream all these events and prioritize and rank every single one and effectively say to the financial adviser, "Here's who you should talk to and here's what you should talk to them about today." And oh, by the

[06:50] **Joseph Bonanno:** way, we're invoking AI models to write messages in elementary school, middle school, and high school versions. And depending how you respond in different languages, I can actually track and trace. So when you watch Netflix and you watch Rocky, it's 1980s Sylvester Stallone action, it learns. And maybe it's Rocky 2 or maybe it's Rambo, maybe not. But effectively, I know what to serve you up less and what not to serve you. So over on the right, you'll see a bunch of next best actions for an individual client as an example.

### [07:16-08:05] Impact and closing

[07:16] **Joseph Bonanno:** These processes, to be honest with you, have allowed us to decrease speed to market by at least 90%. When it comes to onboarding accounts, doing KYC checks, bringing new securities into the marketplace. It's reduced massive friction in the system, in the ecosystem there. I'm taking us from defense and broken band-aids, bubble gum, and duct tape to offense. And how do we use this data to inform our advisers and make them go faster? It's like Superman or Superwoman.

[07:44] **Joseph Bonanno:** I'm just giving them a cape to actually know what to talk to their clients about. So, like I said, and like Alex said, I came to dominate, crush, and annihilate. So if you're JP Morgan, Merrill Lynch, Morgan Stanley, sorry. All's done.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Time at Citi Wealth | About nine months | 00:02 |
| Age of the business | A couple hundred years | 00:02 |
| Countries served | Over 100 | 00:02 |
| Client households | Over a million million-dollar households | 00:32 |
| Money moved | 5 trillion dollars a day | 00:32 |
| Systems holding a client's data | 55 to 100 | 01:09 |
| Countries where the speaker's team is located | About 14 | 02:20 |
| Account opening time | Nine days before, seconds now | 03:52 |
| End-to-end process | 8 activities, over a hundred processes within each, across 19 systems | 03:52 |
| Process effort | Nine days into minutes; 50 people into one person | 04:22 |
| Global federated client master | GFCM, deeply integrated into Citi Wealth systems | 05:00 |
| Speed to market | Decreased by at least 90% | 07:16 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:02 | City Wealth | Citi Wealth | high | Title and description give Citi Wealth. |
| 00:02 | a little bit about City | a little bit about Citi | high | Company name; same as title. |
| 01:09 | Palunteer (x2) | Palantir | high | Company name misheard. |
| 03:19 | Palunteer | Palantir | high | Company name misheard. |
| 03:19 | docu sign | DocuSign | high | Product name; e-signature service. |
| 03:19 | inund | inund [?] | low | Unintelligible; raw wording kept and flagged. |
| 04:22 | docu sign | DocuSign | high | Product name; e-signature service. |
| 04:22 | Palunteer | Palantir | high | Company name misheard. |
| 05:37 | Palanteer | Palantir | high | Company name misheard. |
| 05:37 | Palunteer | Palantir | high | Company name misheard. |
| 06:13 | Obama | Obama [?] | low | Likely a misrecognition of a financial term, but the correct word is not certain; raw wording kept and flagged. |
| 07:44 | Maril Lynch | Merrill Lynch | high | Bank name; named alongside JP Morgan and Morgan Stanley. |
