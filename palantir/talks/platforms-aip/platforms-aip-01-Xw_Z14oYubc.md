---
event: platforms-aip
index: 1
video_id: Xw_Z14oYubc
title: "On the Field with Palantir AIP: Football Demo"
url: https://www.youtube.com/watch?v=Xw_Z14oYubc
duration: 06:22
session_type: demo
speakers:
  - name: Chad Wahlquist
    role: Forward Deployed Architect
products: [Palantir, AIP, Ontology]
organizations: []
summary: Forward Deployed Architect Chad Wahlquist demonstrates Palantir AIP through a football game scenario in which he acts as head coach. He shows real-time player telemetry and mapping built on the Ontology, a digital twin of the game, and play calls that run as Actions writing back to the Ontology and source systems. He then consults three AI assistant coaches, each using a different LLM, to choose the final play and score the winning touchdown, and he invites viewers to join an AIP Bootcamp.
keywords: [palantir aip, ontology, digital twin, real-time telemetry, mapping, actions, closed loop, write-back, llm, ai assistant coaches, human-ai teaming, football demo, decision making]
source: palantir/raw/talks/platforms-aip/platforms-aip-01-Xw_Z14oYubc.md
corrections: 5
transcript_source: asr
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# On the Field with Palantir AIP: Football Demo

## TL;DR
- Chad, an architect at Palantir, frames AIP as a way to make decisions rather than watch the scoreboard, using a football game as the demo.
- Second-by-second telemetry of the football and players, including speed and acceleration, is shown on a real map and is mapped in the Ontology.
- The Ontology models the game as nouns and verbs (game, stadium, teams, plays, playbook, players), built from several data sources coming together in real time.
- Calling a play runs an action in the Ontology that writes back to the Ontology and to the source system record, which becomes the new ground truth; the same pattern can write back to an ERP or transportation system.
- Three AI assistant coaches, each using a different LLM (GPT-4, Claude, Gemini), have access to the Ontology with historical plays and the current game state, and suggest plays.
- The head coach picks the HB dive play, scores a touchdown, and the closing invites viewers to join the Bootcamp.

## Outline
1. [00:00-01:20] Introduction and the game plan
2. [01:20-02:25] Real-time telemetry and mapping
3. [02:25-03:26] The Ontology
4. [03:26-04:30] Execution and closed-loop actions
5. [04:30-05:34] AI-assisted coaching decisions
6. [05:34-06:22] Conclusion and next steps

## Transcript
### [00:00-01:20] Introduction and the game plan

[00:17] **Chad Wahlquist:** Hey there Gridiron fans and AI enthusiasts alike, I'm Chad, I'm an architect at Palantir. Today we're going to tackle something as exciting as a fourth quarter comeback, how Palantir AIP can revolutionize decision making. Just like a top tier coach strategizes to win the big game, we'll dive into our platform how it can help you call the right plays for your enterprise, using data and AI to turn the tide in your favor. Get ready to huddle up, push past the defense, score that game winning touchdown with Palantir AIP. Alright, let's get into the game plan. Today we're going to use our real time playbook here to help us win against the owls. But first, as the Dragon's Head coach, I want to share with you how I think about my strategy. As in the world of enterprise like football, victory isn't about watching a scoreboard, it's about having the real time view into what's happening, having the real time understanding of what calls can be made, and the ability to make those calls. It's about making strategic moves with precision and foresight. Palantir Ontology is about generating alpha for winning. Now let's get back to the game. Alright, let me bring up the speed on the state of the game.

### [01:20-02:25] Real-time telemetry and mapping

[01:20] **Chad Wahlquist:** It's the fourth quarter, 6-4 [?] left, first and 10 on the Dragon 21 yard line. We've got the football but we're down by four points. We had the jet sweep right play here that played out, looked like it worked pretty well for us. So me as the head coach, I want to understand a little bit more about why. So let me pause right there and actually let's zoom in a bit, take a look. So you can see here, I can actually see Derek Square, my star running back, he's got the football, it was awesome. He was able to break out of the pocket here and get down the field. But let me take a look. So if we actually look at the telemetry data, I can see second by second the speed of the football, of Derek and the acceleration. I can see that for all the players but we'll just focus on these three. So second by second you can see how the QB gets the ball, hands it off to Derek, he's able to run down the field. Awesome to see real time his acceleration and speed, how he's able to beat everyone else out. Very cool, helps me understand as a coach how my MVPs are playing or in my business world, how my MVPs are operating. Very, very neat. Little secret here though, this isn't just some animated suite, this is AIP.

### [02:25-03:26] The Ontology

[02:25] **Chad Wahlquist:** So the data of all the players is mapped in Ontology. This is actually a real map. So you can see we've got pretty robust mapping capabilities where we can play this out in real time. This is the digital twin of a football game. Similarly, how you want to build a digital twin of your business. Not your dad's mapping software. All right, that was pretty cool to see all the telemetry of a player, right? I mentioned it was built on the Ontology. So the Ontology here, I've got a game and a stadium. This game has teams, these teams have plays. They make play calls from a playbook. I have players that go execute them. This is the nouns and verbs that make up the game or your business. Similarly, I'm now talking in the language of the game. So if we actually look at how a player object is created, you can see there's a bunch of different data sources coming together in real time. Similarly, how you have data spread across your enterprise. I've got a bunch of different sources of data that represent what's happening to a player that then we translate into what's going on on the left. Very cool. Each one of these objects has a similar level of complexity, but all come together now talking in this business language. Cool. Playbook.

### [03:26-04:30] Execution and closed-loop actions

[03:26] **Chad Wahlquist:** All right, we're gonna call play toss crack right. Let's call that. So when I do this, this actually calls the action in the Ontology. When I do it, it writes back to the Ontology, but also will write back to the source system record, making that the new ground truth so I can write back to my ERP system, my transportation system, and make that go happen. I wanna close that loop. This is great. We made 25 yards. Next play, triple option, let's call that. All right, we're marching down the field here, and let's see how this turned out for us. Very cool. So you can see now as a head coach, I have access to the data, the logic, all the different plays I can call, and the actions to go make them real. This is how the Ontology powers me to win. I'm no longer watching the scoreboard. I'm making the calls that matter that are gonna help me win this game. This is great. Let's keep marching down the field. All right, we've made some really good play calls. We've gotten all the way down to the fourth yard on the owls. Second down, minute 22 [?] left. This is clutch time. I'm actually gonna take a timeout cuz I wanna go talk to my assistant coaches, but this wouldn't be an AIP demo without AI assistant coaches. I've got three different coaches, each one of these using a different LLM. So I've got Coach Talen [?] very deliberate.

### [04:30-05:34] AI-assisted coaching decisions

[04:30] **Chad Wahlquist:** This is using GPT-4. Coach Gus using Claude is quick and aggressive. Ultra aggressive Coach Ember is using Gemini. So we're gonna get a little extra context as a head coach. We cannot afford to throw an interception. They all have access to the Ontology that has the historical plays plus the current state that we're in. Let's go have them give me some suggestions. All right, let's go look at the coach bench here. And so just as I would in business, I go seek out expert opinions across my enterprise, give me different perspectives, helping me up level my strategy. So I've already got Coach Ember coming back with a play action deep post. Probably not what I wanna do in the fourth yard line. He's always trying to go for it. Not what I'm looking for. Probably an interception. All right, HB dive down the middle. That looks pretty reasonable. Okay, that's good rationale. It's conservative. Okay, let's see what Coach Gus has to say. All right, inside dive. That's a pretty conservative good play too. I think I'm gonna take a HB dive play here. Let's go back and make that call. All right, there we go.

### [05:34-06:22] Conclusion and next steps

[05:34] **Chad Wahlquist:** And let's see how it plays out. Look at that, touchdown. We win the game. This is how we up level and we're starting to use AI plus human teaming for us to become the generative coach that wins the game. And that's the final whistle. It's really been a thrill to show you how Palantir AIP can supercharge your MVPs. Like a head coach leading a team to victory, you can leverage our platform to make the calls that count. Thanks for joining me on this winning drive. If you're ready to take your strategy to the next level, reach out, join us in the boot camp. Until next time, keep your eye on the end zone and your decisions driven through Palantir AIP. Game on.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Game situation at start of demo | Fourth quarter, first and 10 on the Dragon 21 yard line, down by four points | 01:20 |
| Telemetry shown | Speed of the football and of Derek, plus acceleration, second by second | 01:54 |
| Ontology objects named | Game, stadium, teams, plays, playbook, players | 02:25 |
| Play called: toss crack right | Gain of 25 yards | 03:26 |
| Next play called | Triple option | 03:26 |
| AI assistant coaches | Three, each using a different LLM: Talen (GPT-4), Gus (Claude), Ember (Gemini) | 04:30 |
| Coach Ember suggestion | Play action deep post | 05:01 |
| Coach Gus suggestion | Inside dive | 05:01 |
| Final play called | HB dive, resulting in a touchdown and the win | 05:01 |
| Call to action | Join the Bootcamp | 06:04 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 04:30 | LOM | LLM | high | Context: each coach uses a different large language model |
| 04:30 | GPD4 | GPT-4 | high | Model name; listed alongside Claude and Gemini |
| 01:20 | 6-4 left | 6-4 [?] left | low | Game clock likely misrecognized; kept raw, not guessed |
| 03:59 | minute 22 left | minute 22 [?] left | low | Game clock likely misrecognized; kept raw, not guessed |
| 04:30 | Coach Talen | Coach Talen [?] | low | Name spelling uncertain; kept raw |
