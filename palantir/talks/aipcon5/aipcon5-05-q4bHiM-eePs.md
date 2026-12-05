---
event: aipcon5
index: 5
video_id: q4bHiM-eePs
title: "A Forward-deployed Approach to Clinical Workflows | Tampa General at AIPCon 5"
url: https://www.youtube.com/watch?v=q4bHiM-eePs
duration: 12:55
session_type: customer-talk
speakers:
  - name: Peggy Duggan
    role: Chief Medical Officer, Tampa General Hospital
  - name: Laura Haubner
    role: Chief Quality Officer, Tampa General Hospital
products: [Palantir, Foundry]
organizations: [Tampa General Hospital, Palantir]
summary: Tampa General Hospital's Chief Medical Officer and Chief Quality Officer describe a sepsis program rebuilt on Palantir Foundry in six weeks after the prior vendor was discontinued. Palantir engineers worked side by side with rapid response team nurses to build a sepsis hub that identifies and treats sepsis, using vitals, suspected infection, organ dysfunction and unstructured data. A demo walks through patient escalation, sepsis alert placement and a treatment-pathway timeline. TGH reports sepsis mortality at half the national figure and a 15% shorter length of stay, and is extending the approach to other clinical conditions.
keywords: [sepsis, clinical workflows, forward deployed, rapid response team, healthcare, tampa general hospital, early warning, unstructured data, treatment pathway, mortality, length of stay, foundry]
source: palantir/raw/talks/aipcon5/aipcon5-05-q4bHiM-eePs.md
corrections: 17
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# A Forward-deployed Approach to Clinical Workflows | Tampa General at AIPCon 5

## TL;DR
- Tampa General Hospital (TGH) is a six hospital system with a thousand bed academic hospital, three community hospitals and two specialty hospitals.
- TGH's rapid response team, made up of critical care nurses, is estimated to save about 300 lives a year through sepsis monitoring.
- Scoping, onboarding and deploying the production sepsis workflows on Palantir was completed within six weeks.
- Palantir engineers worked side by side with rapid response team nurses, who saw their suggestions implemented in Foundry in real time.
- The sepsis hub combines vital signs, suspected infection, organ dysfunction and unstructured data, and shows treatment progress on a timeline.
- TGH reports sepsis mortality at half the national figure and a 15% reduction in length of stay, and is extending the approach to other clinical conditions.

## Outline
1. [00:05-01:36] Introduction to Tampa General
2. [01:36-04:09] The sepsis crisis
   2.1 [01:36-02:34] What sepsis is and why it is preventable
   2.2 [02:34-03:54] The 2022 early warning system and the rapid response team
   2.3 [03:54-04:09] Loss of the original partner
3. [04:09-05:51] Rapid deployment solution
4. [05:51-08:43] Sepsis monitoring hub demo
   4.1 [06:27-07:43] Sepsis criteria, trends and unstructured data
   4.2 [07:43-08:43] Data pipeline and placing a sepsis alert
5. [08:43-10:27] Treatment and data insights
6. [10:27-12:55] Impact and future expansion

## Transcript

### [00:05-01:36] Introduction to Tampa General

[00:05] **Peggy Duggan:** Well, good morning, everyone. We're super excited to be here and talk about the work we do with Palantir, here specifically in the healthcare space. I'm Dr. Peggy Duggan, the Chief Medical Officer at Tampa General Hospital. With me is Dr. Laura Haubner, who will come along a little later in the discussion and show our demonstration. So we're here to talk to you about a sepsis program that we've built out in a very short span of time with our partners, Palantir, that's saving lives every day at Tampa General Hospital. But before we get there, let's tell you a little bit about where we work. Tampa General is a large academic health system in West Central Florida. We're our only academic health system in our region, which creates a real burden and importance for us to be there for the patients who need us. We're a six hospital system: a thousand bed academic hospital, three community hospitals, and two specialty hospitals, and a full suite of ambulatory services across the State of Florida, from walk-in clinics, urgent cares, primary care, to complex outpatient patient care. So everything you can imagine a patient needs, they can receive at Tampa General. What I love about the partnership with Palantir is the alignment with our shared purpose and our vision. So at Tampa General we say we heal, we teach, and we innovate, and we care for everyone every day. Our vision is that we will be the safest and most innovative academic health system in America. Both of those things align beautifully with the work we're doing with Palantir.

### [01:36-04:09] The sepsis crisis

[01:36] **Peggy Duggan:** So we're going to talk about sepsis, and I'm going to explain a little bit, especially to the non-healthcare people, what sepsis is. Sepsis is a severe immune response to a bloodborne infection. What that means is, when you have a blood infection in your body, your systems go into overdrive to try to protect you from that infection. It's a bit of a war inside of you, and everything is being shunted to prevent that infection from worsening, but it's starving the rest of your body from the things that it needs. So less oxygen to organs, less blood supply, and then the organs start to fail and shut down. What that means for a patient is the very thing your body's trying to do can also cause harm and can actually lead to death. And a pretty significant number of people die annually, about 350,000, and 1.7 million across the country are affected every year. It is the single most preventable cause of death in US hospitals, and hence the purpose and why it's so important for us to focus on. So in 2022, TGH launched an early warning system to detect the subtle signs of sepsis, because the other thing about sepsis is, when we know it, we know how to treat it. What's difficult is identifying sepsis. There's many parameters we look at. Most times in the hospital, physicians and nurses are looking at pieces of data statically and assimilating it throughout the day. What we're seeing with our, when you see that, is we're often missing the early signs of sepsis, and with sepsis, early intervention is what saves lives. That's what makes the difference. The other thing that's important with sepsis: we know how to treat it, but you have to do it right. And that means, for simplicity's sake, let's say there's 10 things you have to provide to a patient to treat their sepsis. You have to do it in the correct order. So you can't do three, seven, and 10 before you do one. Those things will lead to poor outcomes, which leads to organ dysfunction and leads to death and failure. So what we did was put together a sepsis team led by what's called the rapid response team. The rapid response team is a group of critical care nurses that are constantly monitoring our patients across our thousand bed hospital, looking for early signs of sepsis, and they've made a tremendous impact in the lives of our patients. By conservative [?] we estimate that we save about 300 lives a year, people going home to their families who otherwise would not. But we had a problem. Our original partner who set up our sepsis program with us was no longer going to be able to support it, and we had learned how important this was for our team members, for our physicians, and for our patients. This tool that allowed them to make a better diagnosis and treat the patient more quickly was quickly going away. So we turned to our Palantir partners and said, can you help us?

### [04:09-05:51] Rapid deployment solution

[04:09] **Peggy Duggan:** And this is where speed to value comes in. We knew we couldn't go a day without this. We know how important it was for our patients, and so we sat with Palantir and identified the opportunity. The entire process, from scoping the initial work to onboarding the [?] and deploying the production workflows, was complete within six, within six weeks, with plenty of time to implement prior to our loss of our prior service. So what we call this is a forward deployed approach to clinical workflows, and you see here one of our rapid response team nurses using the platform in real time. So the solution: the engineers work side by side with our rapid response team nurses, not to just rebuild what we had, but to look at what we had, spend time with them, look at the workflows, and build improvements in what they were looking for and what they felt would make their lives better. The rapidity really comes from taking down the barriers of leaders getting in the way of what we're trying to get done and letting our frontline teams work directly with the Palantir engineers to build the product for their use. And that's what allowed us to be so quick. Using Foundry enabled that team to see in real time their suggestions being put into play, and if it wasn't working the way they thought it would, they can completely and continuously iterate over time to really drive change and improvement. And here's Dr. Laura Haubner, who's going to show you how this works day to day.

### [05:51-08:43] Sepsis monitoring hub demo

[05:51] **Laura Haubner:** Thank you, Peggy. So good morning, everyone. Barely. And I'm here to give you a demonstration about the product. Key information, as you heard, is that what's important is both identifying and then treating, and doing that timely to save lives. So this is coming from the seat of the rapid response team nurse. This is the sepsis hub that we utilize, and it is based on sepsis, what we call sepsis criteria, three key areas: the patient's vital signs, and both the combination and ranges of those and their abnormalities; a suspected source of infection; and also evidence of organ dysfunction. You can see here that we are able to identify just what is triggering that criteria and when it happened, and in addition, the trends, which is really key. Take patient Naomi Kim here, who has escalated to the top of the sepsis concern list. In addition to those three areas, or in addition to the vitals that I showed you on the previous slide, also it's bringing in unstructured data. That's a game changer for us. Prior to this, we relied on structured data, and then our team, a very highly skilled team, had to spend a lot of time hunting and pecking through the chart to look for information that supported the diagnosis, given some of the key vital signs or other lab values behind this. Before I go further, this is really all the work that's been done. This is our sepsis data pipeline. You can see the complexity of this, and that is what's bringing all that information together to our nurses to be able to pull that, paint that picture, and start making a decision about whether this patient truly has sepsis and needs to quickly get onto the pathway. Again, back to their workspace, with this they are able to now start thinking about, well, is this real? What do we need to do? Involving the providers, the doctor's, the patient's physician, and asking, do you agree that a sepsis alert should be placed? They place that in the system as you just saw, and with that, now that initiates a treatment pathway and our ability to start monitoring that and get this essential treatment timely to the patient.

### [08:43-10:27] Treatment and data insights

[08:43] **Laura Haubner:** Let's go fast forward an hour. An hour later now, we see the treatment pathway detailed in a nice timeline. This was actually a really special request from our team, because previously they relied on long alarms and alerts that told them time was expiring for a specific treatment, or they had missed the ideal timeline and they had to catch up. Now they can anticipate and see what's coming. In addition, you can zero in on the red line, which is the IV fluids, one of the key elements of the treatment. They can also make modifications. In this case, with this patient, the physician felt we needed to be sure we had certain criteria related to the blood pressure and monitor that more closely, to really customize the care for the patient. They're able to identify that physician's request and also document it in the record, so to make it understood what's key about this is that not only are we treating the patient, we're also able to take all this information and all this feedback, tie the alerts and the actions to what's happening, and keep feeding the system that learns it. So in the end, not only are we treating the patient, we're also improving on our sepsis hub and ensuring that we develop more accuracy, less false alarms, making this workflow even more ideal. Again, just like in ident we [?] the pipeline you saw for identifying the sepsis in the patient, there is a very complex pipeline of data also for the treatment algorithm.

### [10:27-12:55] Impact and future expansion

[10:27] **Laura Haubner:** So now we can go back to the patient and see that the criteria have been met. The nurse was able to go to the bedside, initiate the IV fluids in the way that the physician had authorized, make that change, and note that. Again, this is overcoming really the previous limitations we had of the electronic health record and our care delivery processes, and helps us better understand the work being done when it needs to be done. Please recognize that again, our previous algorithms did not give us this much insight into the work that we were doing. So for this common condition of sepsis, and being the leading cause of death for patients in the hospital, a preventable cause of death, we're improving the ability to make what's often a very difficult diagnosis, make it more readily, and then implement a series of treatments and additional testing more effectively. So all the while that we're doing that, the end user's actions and the patient's journey are being measured against the course of all the patients. So what you really have is an improvement multiplier. With every patient we treat, we improve the care of the next patient. That's really the power of this, and we've seen great results from it. Our mortality from sepsis is half of what's quoted nationally across all health systems. We're getting patients home faster to their families and back to their lives. We've reduced the length of stay, the time they spend in the hospital, by 15% for patients with sepsis, and we're confident now that we're continually learning, those results are going to get only better. So we're now taking this approach to other clinical conditions and helping our team really be successful in the care that they're giving, and that's really their commitment to their work and to the patients in our community that they serve. Thank you. I'm really honored and so appreciative of the partnership we have with Palantir and the great things to come.

## Key facts

| Fact | Value | Time |
|---|---|---|
| TGH hospital system | Six hospitals: one thousand bed academic hospital, three community hospitals, two specialty hospitals | 00:43 |
| Annual US sepsis deaths | About 350,000 | 01:56 |
| Annual US sepsis cases | 1.7 million affected each year | 01:56 |
| Early warning system launch | 2022 | 02:34 |
| Estimated lives saved by rapid response team | About 300 per year | 03:54 |
| Time from scoping to production workflows | Six weeks | 04:32 |
| Sepsis mortality at TGH | Half of the nationally quoted figure | 11:40 |
| Length of stay reduction for sepsis patients | 15% | 11:40 |
| Platform named | Foundry | 05:14 |

## Corrections log

| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:05 | palente | Palantir | high | Product/company name; context is the healthcare partnership and title |
| 00:05 | paler | Palantir | high | Company name misrecognized |
| 00:05 | Dugen | Duggan | medium | Spelling taken from video description (Peggy Duggan) |
| 00:05 | Dr Laura hobner | Dr. Laura Haubner | high | Spelling taken from video description |
| 00:05 | tamper General Hospital | Tampa General Hospital | high | Hospital name stated elsewhere in the talk |
| 00:43 | palente tier | Palantir | high | Company name misrecognized |
| 02:34 | tgh | TGH | high | Acronym for Tampa General Hospital |
| 02:34 | nurs ners | nurses | high | Garbled word |
| 03:54 | our paler partners | our Palantir partners | high | Company name misrecognized |
| 04:32 | paler | Palantir | high | Company name misrecognized |
| 05:14 | paler Engineers | Palantir engineers | high | Company name misrecognized |
| 07:43 | Pat The Physician | the patient's physician | medium | Garbled phrase; follows "the doctor's" |
| 10:21 | electronic health work uh record | electronic health record | high | Standard term; false start removed |
| 12:17 | pal Ander | Palantir | high | Company name misrecognized |
| 03:54 | by conservative we estimate | by conservative [?] we estimate | low | Likely "by conservative estimates"; wording kept uncertain |
| 04:32 | onboarding the and deploying | onboarding the [?] and deploying | low | Missing noun not recoverable |
| 10:21 | in ident we | in ident we [?] | low | Unclear phrase; kept raw |
