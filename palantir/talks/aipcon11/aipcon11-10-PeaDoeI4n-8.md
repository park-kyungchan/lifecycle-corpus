---
event: aipcon11
index: 10
video_id: PeaDoeI4n-8
title: "Palantir Sovereign AI For NVIDIA’s Supply Chain | AIPCon 11"
url: https://www.youtube.com/watch?v=PeaDoeI4n-8
duration: 16:46
session_type: interview
speakers:
  - name: Chad Wahlquist
  - name: Jeff Whitmer
    role: Runs the boards and systems supply chain at NVIDIA (VP of System Supply Chain per the video description)
products: [Ontology, cuOpt, Nemotron, Omniverse]
organizations: [NVIDIA, Palantir]
summary: Palantir's Chad Wahlquist interviews NVIDIA's Jeff Whitmer about running NVIDIA's boards and systems supply chain on Palantir. Whitmer describes the wafer-out-to-first-token mission, the Ontology as a digital twin of the supply chain, and planners running far more scenarios with cuOpt and Nemotron models. They discuss owning NVIDIA's decision data (sovereignty), the speed of the forward deployed engineers, and supplier-visible weekly performance metrics replacing quarterly business reviews.
keywords: [supply chain, ontology, digital twin, nvidia, wafer to first token, time of ownership, scenarios, cuopt, nemotron, sovereignty, forward deployed engineers, supplier transparency, contract manufacturing, planners]
source: palantir/raw/talks/aipcon11/aipcon11-10-PeaDoeI4n-8.md
corrections: 16
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Palantir Sovereign AI For NVIDIA’s Supply Chain | AIPCon 11

## TL;DR
- NVIDIA's supply chain mission is measured from wafer out to first token, tracked with a metric called time of ownership.
- NVIDIA is using the Palantir Ontology as a digital twin of its supply chain, extending the Omniverse factory digital twin to ecosystem partners.
- Planners can manually run about a dozen scenarios today; NVIDIA wants to run millions, combining the Ontology, cuOpt and Nemotron models.
- Planner decisions that differ from recommendations are captured and used to fine-tune Nemotron models, and NVIDIA owns that loop.
- Palantir forward deployed engineers were effectively indistinguishable from NVIDIA staff within one week of the workshop kickoff.
- NVIDIA plans to give suppliers transparent dashboards and move from quarterly business reviews to weekly performance metrics and allocations.

## Outline
1. [00:03-02:17] Managing AI supply chains and the wafer-to-first-token mission
2. [02:17-04:41] Ontology as a digital twin of the supply chain, and scaling planners
   2.1 [02:17-03:29] Ontology monitoring and critical constraints
   2.2 [03:29-04:41] Humans plus AI, and running millions of scenarios
3. [04:41-07:40] Orchestrating intelligence, codifying decisions, and sovereignty
4. [07:40-09:56] Compute, speed, and strategic supply chain risk
5. [09:56-11:54] Forward deployed engineering
6. [11:54-13:37] Supplier transparency and contract manufacturing
7. [13:37-16:46] Ecosystem scale, reliability, and closing

## Transcript
### [00:03-02:17] Managing AI supply chains and the wafer-to-first-token mission

[00:03] **Chad Wahlquist:** Well, Jeff, thanks for joining me. This is a beautiful studio here at NVIDIA. What do you do at NVIDIA?

[00:03] **Jeff Whitmer:** At NVIDIA, I run the boards and systems supply chain, and my role is to make sure all the material keeps moving through the supply chain, a very complex supply chain.

[00:03] **Chad Wahlquist:** Yeah. Well, that world has changed just a little bit with the AI demand. I think everybody in Silicon Valley and around the world now is dependent on you and the supply chain. I mean, this is a huge problem set for you. I guess maybe you could explain what that means. Like, what's the scale? How have things changed for you?

[00:03] **Jeff Whitmer:** Yeah, I think the AI infrastructure supply chain is going through unprecedented challenges. One, we have to deal with a massive scale. The products are very complex and the number of suppliers is growing exponentially, and as a result of that we have to keep the supply moving. I think one of the things that Jensen's got us really focused on, and the mission, is that we want to measure wafer out to first token. I mean, not just our supply chain, not just getting our revenue, but actually making sure our customers can deploy it, and we're only part of the product. The other ecosystem partners are providing other components. The data centers have to be installed. So he's got us focused not on the mission of just running a supply chain within NVIDIA's four walls, but also making sure that we can get it out. So we measure everything. We're trying to find how we go faster. We measure what we call time of ownership, which is a way that we can track how fast our silicon moves through the supply chain, and by measuring that we can actually see where the bottlenecks are. Why did this take longer? And then we can do that, but not just stop after we ship a product, but measure it all the way through to where our customers are deploying it, to first token. With that clear mission, you know, you just are really going to focus on whatever the constraints are, whatever our customer needs, and how do we get more capacity and compute capacity installed in the world.

[01:44] **Chad Wahlquist:** Yeah, I think the multivariate problem has exploded in an enormous way, and so the complexities. But I like that you guys are also going all the way out to make sure that it's not just I sold the chip, it's that that chip is out there producing tokens, adding value. And I think that's the fun thing that we talk about, Palantir. We can take those tokens and make them very valuable, too. So the whole AI supply chain is what we're thinking about here, and the cool part now is we can actually run NVIDIA's supply chain on Palantir to help get that whole life cycle. So it's really a great process. So maybe we shift to that.


### [02:17-04:41] Ontology as a digital twin of the supply chain, and scaling planners

[02:17] **Jeff Whitmer:** And we have tried various platforms. We have been preparing our data because we knew a day would come when AI would help us. And so when Palantir came on board and demonstrated the Ontology approach, we felt that was a novel idea that could almost give us a digital supply chain for the supply chain, and not just in our factory but through our ecosystem partners as well. That framework allowed us to think about how we can take the success of the Omniverse digital twin at the factory and also make a digital twin in the supply chain. So when we look at the way our planners have to, they hear about a problem and then they have to go and stitch together all of the data. They have to look at their spreadsheets, they have to get on meetings and phone calls just to find out what exactly the problem is. But we really need the Ontology to help monitor. All of that information is being monitored by the Ontology. It can identify really, really quickly the critical constraint, and once we know what the critical constraint is, then we can use the experienced people to make the right decision. So we really want the Ontology, we want the system, the technology, to do the stitching of all of that information so that our experienced planners can actually make the best decisions.

[03:29] **Chad Wahlquist:** Yeah. So the way I think about this too, what you're saying, is how do I make your experienced planners able to do 10 times more work, because they're great. The sheer scale has now become a problem that is not scalable through humans, and so how do I give them the systems to go and do that? I think that's where the Ontology is really the humans plus AI together is how you scale. So it really comes back to your planners being able to have basically an Iron Man suit to go do things, and they're working the exceptions, the high-value strategic things, where now we can automate maybe some of the lower-value other things so they can really focus.

[03:29] **Jeff Whitmer:** Yeah. Well, one of the things unique about NVIDIA is that our technology resides in our silicon. We're a one-to-many. Right, instead of getting orders and then going and ordering parts, we're actually driving as much pos silicon [?] as possible. So our planners have to make a lot of decisions. Where is that material? What's constrained? Where's the factory? How's the performance? And where do they make that decision? Today they pull together the information, maybe they can run a dozen scenarios manually, but we believe that they need to run millions of scenarios because of the consequential impact. And so we're just reaching a point of scale and complexity where the traditional methodologies, of people using their tools and technologies that have been around a long time to do it, we just need to 10x or 100x the possible scenarios.


### [04:41-07:40] Orchestrating intelligence, codifying decisions, and sovereignty

[04:41] **Chad Wahlquist:** Yeah, that's incredible, to be able to run multiple MRP, material resource planning, scenarios in parallel at massive scale to understand the knock-on effect. That is a game changer for those planners. Which is interesting, because it's not just a stochastic LLM or AI problem, and it's not just a deterministic one. It's actually the marrying of the cuOpt model, the NVIDIA cuOpt model, and even the Nemotron models. I'm bringing all of these things together to then orchestrate the intelligence, orchestrate this process, and I think that's really the shift here. I'm bringing all these different types of intelligence at NVIDIA and your planners' best, right? Like, that's really what's driving this.

[05:18] **Jeff Whitmer:** I think what's incredible is by having the Ontology set up for a very complex supply chain with a lot of impact, and then using cuOpt to do the simulation math and algorithms to help understand all the trade-offs and the consequences, and then being able to explain it, explain it in simple English and the reasoning why. And better yet, when an experienced planner makes a decision that isn't aligned with the recommendation, how it can learn from it and be able to capture that. We call it codifying the knowledge we have at NVIDIA that's unique about the decisions we're trying to make. And how do we learn from that, and how do we then scale that across all of our planning organizations all over the world.

[05:58] **Chad Wahlquist:** Which is your alpha. That feedback loop is the entire alpha that NVIDIA has, that knowledge base, and you don't want to give it away. You want to own that entire process, the feedback loop and everything else. Which is cool, because part of this we also took that knowledge loop and used it to fine-tune the different Nemotron models as well. So the cool part is you guys have fine-tuned these open-source models. Now we're fine-tuning these with your own alpha, and you guys own it and you can do what you want. I think that whole cycle is pretty cool.

[06:34] **Jeff Whitmer:** Yeah, we're finding that, you know, the supply chain across companies, across industries, there's common terminology, there's common measurements, but every company has a unique use of how they decide things, what they do under what conditions. That's unique to us. Our data is also very sensitive as well. You know, people really want to know what's happening at NVIDIA, what's happening in the AI industry, and so rumors leak out of our supply chain, and then people draw conclusions. So it's really sensitive information, but at the same time we want this decision insight all in NVIDIA, and being able to control that and maintain control is really important to operations.

[07:10] **Chad Wahlquist:** Yeah. Having Palantir run on NVIDIA hardware and NVIDIA data centers with NVIDIA models that you own, that entire loop, it's yours. And I think that the ability to have the security and sovereignty and infrastructure is a key part of how you can move fast. It's like, how do you move fast and safe? I think that's the combination we've found here together, really Palantir and NVIDIA. We can give the sovereignty and owning your alpha, but also do it in a secure, scale, production-ready way.


### [07:40-09:56] Compute, speed, and strategic supply chain risk

[07:40] **Jeff Whitmer:** Yeah. And like I said, we've been preparing for the day that AI can really help us by getting that data into what we call our ops data platform, and the sheer volume of that data is growing exponentially. And so we also need the compute power, because we've all done optimizations, we've all used industry-standard tools, and they're phenomenal, but they take a long time to run. We really need the speed and performance to actually make decisions in near real time. And so you need to combine the AI sovereignty, you need to take the NVIDIA technology of compute, and we need to scale it up at a scale the industry's never seen. It's a kind of problem that could not be solved this way before. We're glad to lean into it because we need the help to 10x our planners' productivity.

[08:16] **Chad Wahlquist:** Yeah, I know at Palantir we're very excited about that as well. So maybe we switch a little bit of topics to also the impact, and what you're seeing.

[08:16] **Jeff Whitmer:** Yeah, I think right now we have to put everything in a priority order. Right now our commits have to be sacred. Like you said, other companies are dependent on it, and so we have to make our decisions so that we can be reliable and people can depend on it. At the same time, that typically meant in supply chain, well, buffer, buffer, de-risk, but we don't have that luxury either, in that the demand for our product is so high that we're constantly being pushed to be aggressive but not too aggressive, and how do you figure that out? So by instrumenting our supply chain with the Ontology and monitoring the data in real time, not only can we monitor how fast things are moving, again to our KPI, our time of ownership, but we can identify what the bottleneck is, and then we can deploy our engineering resource and we can watch that shrink and shrink and shrink. Now we are squeezing inventory out, which is by definition putting in more risk if something were to go wrong, but if we can then react quickly if it goes wrong, we're quite capable there too. But getting to where the issue is, how many emails spent over the weekend trying to figure out what exactly is going on, and by the time you get to the afternoon, the emails, the morning emails' data is out of sync as well. So our ability to know where the problem is, coordinate across experts, and deploy, then we can take on the risk of not buffering the inventory. So Palantir gives us that kind of visibility that we can see. Now, we're early on, but we're really excited. We've, like I said, we've tried other platforms, we've tried this before. We've never really seen the speed at which this is actually coming together. So yeah, everybody's quite optimistic.


### [09:56-11:54] Forward deployed engineering

[09:56] **Chad Wahlquist:** Yeah. And maybe that's a cool thing too, also, just thinking about how we work together. The forward deployed engineers that we've brought are good friends of mine, so I've heard some of the stories. Maybe your perspective too, just of that whole forward deployed engineering model and working together with engineers that are understanding your pain very specifically. Has that been a difference maker as well?

[09:56] **Jeff Whitmer:** I would say it's a game changer. Like I said, being in the industry a long time, you're exposed to a lot of technology and ideas, and then POCs [?] are a very common way of understanding each other, not talking at too high a level. It was incredible to me to see the speed at which, one, we could scope the problem, because our role was to scope it with the data we knew we had. We knew that this wouldn't work if we weren't prepared or we didn't have the data, so we did our homework to make sure that it was achievable. But we set some very lofty goals to achieve. When the forward deployed engineers showed up, their ability to understand the scope, to generate the right questions, their ability to articulate in NVIDIA language, it was shocking to me, because usually it can take maybe six months or a year of working together with outside companies to understand it. But within weeks, within one week of the workshop kicking off, the Palantir employees, I couldn't tell who was a Palantir employee or who was an NVIDIA employee, because they were speaking our language, they understood it. And obviously they were able to build models way faster than my team had ever seen. And they're really excited about it, because part of it is we actually don't know what we need once you get through this hurdle. Usually it's like, oh, you're right, there's another variable I forgot to mention. How quickly the team can pivot at that configuration has been really impressive.

[11:16] **Chad Wahlquist:** It's hard on large enterprises, you know. Your data says one thing, your code says another, the expert says a thing, the document says a different thing, and a lot of the time is spent deconflicting that. And so, yeah, we've come up with a lot of fun ways to basically help the human-computer component of this in understanding. Are there other things that you think you would want to talk about here?


### [11:54-13:37] Supplier transparency and contract manufacturing

[11:54] **Jeff Whitmer:** I think the one other area where we're seeing tremendous opportunity to change the game is how contract manufacturing works. We have a lot of partners, we have a lot of factories building our products, but at the end of the day, business as is, it's performance-based: QBRs, you know, split of business share, all the traditional methods that people use. If I perform, you get good scores in the QBR, you get new business awards. With Palantir we're looking at the ability to make that dashboard completely transparent so all of our suppliers can see their own performance, and then they know the metric by which we're allocating our material based off performance. And so I see us moving away from the traditional methods of quarterly business reviews and business share allocations, into a weekly business performance review, weekly performance metrics, weekly allocation of m [?]. And so the speed at which the suppliers will improve with the visibility, and how the business will grow when they perform. I don't think we've ever had the technology that allows us to share our internal view with them. And Palantir's shown me some methodologies by which our suppliers will have access. They'll be able to see their site-by-site performance. They'll see where they're performing. They'll see benchmarks against other sites building the same product. I don't think we've ever seen that before, and I'm excited about how that can be a game changer in an outsourced manufacturing environment like NVIDIA.


### [13:37-16:46] Ecosystem scale, reliability, and closing

[13:37] **Chad Wahlquist:** Yeah. I think that closing that feedback loop, the OODA loop there. We've got the NVIDIA chips, the Palantir Ontology working together, but it's about how do I orchestrate that intelligence, but it's also the Nemotron models and the open-weight models and fine-tuning those with your alpha, the cuOpt and optimization models. We've really taken the best of NVIDIA and the best of Palantir all together in this one thing, which is cool, because like we said, the whole weight of the AI industry is on your shoulders, coming, that product out the door to everybody, because without the GPUs, no one's doing anything.

[13:37] **Jeff Whitmer:** Yeah. Well, and Jensen's so focused on the ecosystem, right? NVIDIA plays a critical part. We have critical technology. We're trying to deploy it as fast as possible, but there's a lot of partners involved as well. And so we also see how Palantir and this Ontology can help move to an AI pace of infrastructure buildout. Like I said, Jensen talks about the largest infrastructure buildout in human history, and our products are not simple. I mean, a black rack [?] could have 600,000 parts, and any one part not showing up on time slows down the entire deployment. And so when you have that kind of scale across so many partners, across so many suppliers, again lead times increase, inventory increases, all to buffer so you can be reliable. And so companies can make decisions on it when they get their units that matter for their quarter, their companies. And we've got a responsibility to be the most reliable supply chain you can build your company upon, and we take it seriously, and we're excited about leveraging Palantir to help us figure out how to do that. Our technology is bleeding edge and has all kinds of challenges obtaining the technology, the materials. And so at the end of the day, just everybody having a visible part of the supply chain, where supply chain is something people can trust and not some sort of wizardry. Let me double order, all of the techniques I would say procurement people have learned in order to game the system. I don't think we can really afford gaming the system. The financials are significant, the consequences are significant. Suppliers can be make or break on their profitability depending on decisions. And so, how traditional supply chain gaming of the systems, uncertainty with our suppliers, I feel like we're going to look back and look at how supply chains had been done in the past and we're going to say, how primitive, how narrowly focused they were, on people serving their own interests.

[16:09] **Chad Wahlquist:** Looking at the technology across the whole, we were talking about this before too, everyone is trying to optimize for what's in front of them, that local optimization, but it's really how do I help them make those decisions with the view of globally optimized. So it's really empowering more people to make the globally optimized decision. Awesome. Well, thank you, Jeff.

[16:09] **Jeff Whitmer:** Hey, thanks a lot. This was awesome. Great to talk with you all.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Scope of Whitmer's role | Runs the boards and systems supply chain at NVIDIA | 00:03 |
| Mission metric | Measure wafer out to first token, not only shipment | 00:39 |
| Tracked KPI | Time of ownership, how fast silicon moves through the supply chain | 01:06 |
| Scenario capacity today vs. goal | Planners can manually run about a dozen scenarios; the goal is millions (10x or 100x more) | 04:06 |
| Ontology purpose | Digital twin of the supply chain, extending the Omniverse factory digital twin to ecosystem partners | 02:17 |
| Models combined | cuOpt for simulation math and optimization, Nemotron models fine-tuned on NVIDIA decision data | 04:41 |
| Forward deployed engineers ramp-up | Understood the problem within one week of workshop kickoff; typical outside companies take six months to a year | 10:34 |
| Supplier model change | From quarterly business reviews to weekly performance metrics and weekly material allocation, with supplier-visible dashboards | 12:30 |
| Part count | A rack could have 600,000 parts | 14:13 |
| Status | Early on; speed of progress not seen on previous platforms | 09:56 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:03 | Jeeoff | Jeff | high | Name confirmed by video description (Jeff Whitmer) |
| 01:44 | Palanteers | Palantir | high | Company name misrecognized |
| 01:44 | Palunteer | Palantir | high | Company name misrecognized (variant recurs through the talk) |
| 02:17 | Palanteer | Palantir | high | Company name misrecognized (variant recurs through the talk) |
| 01:44 | multivariant | multivariate | medium | Likely intended word |
| 04:06 | pos silicon | pos silicon [?] | low | Unclear phrase; raw wording kept |
| 04:41 | co-op / the NVIDIA co-op model | cuOpt / the NVIDIA cuOpt model | medium | NVIDIA optimization solver used alongside the Ontology for simulation math; same term recurs at 05:18 and 13:37 |
| 04:41 | neatron | Nemotron | high | NVIDIA model family; also "Neatron" at 05:58 and "Nematron" at 13:37 |
| 05:18 | cottifying | codifying | medium | Context: capturing planner knowledge |
| 08:16 | drisk | de-risk | medium | Context: buffering inventory to reduce risk |
| 10:34 | PC's | POCs [?] | low | Likely proofs of concept; not certain |
| 10:34 | four deployed engineers | forward deployed engineers | high | Matches the forward deployed engineering topic |
| 12:30 | m (in "weekly allocation of m") | m [?] | low | Truncated word; raw wording kept |
| 13:08 | site by sight | site by site | high | Context: supplier performance per site |
| 13:37 | UDA loop | OODA loop | medium | Closing a feedback loop; standard term |
| 14:13 | black rack | black rack [?] | low | Possibly a rack of NVIDIA Blackwell systems; not certain |
