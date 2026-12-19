---
title: "Earning Autonomy: From Missions to Workstreams — Luke Alvoeiro, Factory"
channel: "AI Engineer"
video_id: "PEkRWqhBbl4"
url: "https://www.youtube.com/watch?v=PEkRWqhBbl4"
upload_date: "2026-12-12"
duration: "15:47"
captions: "gemini-vertex"
track: "en"
fetched: "2026-12-19 (ap-yt-transcribe gemini-3-flash-preview)"
text: "multimodal audio and visual slides transcribed via Vertex AI Gemini"
prompt_version: "ap-yt-transcribe-v1"
fps: "0.2"
resolution: "medium"
chunk_seconds: "947"
covered_seconds: "947"
---

# Earning Autonomy: From Missions to Workstreams — Luke Alvoeiro, Factory

## Transcript (Audio + Visual Slides)

## Transcript (Audio + Visual Slides)

[00:00]
[VISUAL @ 0:00]: AI Engineer Code Summit logo.
[VISUAL @ 0:05]: PRESENTED BY Google DeepMind.

[00:13]
Hi everyone, I'm Luke. I lead our core agent team here at Factory. Today I want to talk about autonomy and why the teams that are getting the most out of coding agents are not actually the ones that are handing over the most work on day one. It's instead the folks who are ramping up autonomy gradually, one checkpoint at a time, until what they have starts to resemble a software factory.

[00:35]
So for those who don't know us, Factory is a platform that builds Droid, and then a whole surface for software engineering and building software on top of that coding agent. Hundreds of thousands of developers use us around the world at companies like Nvidia, T-Mobile, and Adobe. What these companies' engineers are building with us is really like a software factory, a system that runs 24/7 and builds software under the company's control. And that's a loop that takes in signals from wherever information is already available, turns them into changes, validates them, and then learns from what production shows. A signal is really like anything that tells you how your software should evolve. So that could be a Sentry alert or someone's idea on Slack. Every signal goes through the same stages, so you standardize the process, not the output.

[VISUAL @ 0:45]:
EARNING AUTONOMY: FROM MISSIONS TO WORKSTREAMS
Luke Alvoeiro | Member of Technical Staff | FACTORY
Slide Title: Droids run the loop. Humans govern the outcomes.
A software factory runs 24/7 and builds software under your control.
Diagram: A circular loop with nodes:
- signals (red dot) -> changes -> validation -> shipped -> learning -> (back to signals)
Text: Droids run the loop. Humans govern the outcomes.

[01:25]
We built that platform on five foundations. It has to be transparent, modular, governable, efficient, and frontier.

[VISUAL @ 1:25]:
Slide Title: We built the platform on five foundations
Five boxes:
1. Transparent: You can see every action an agent took and why.
2. Modular: It fits how your org already works.
3. Governable: The people accountable for your code, data, and security stay in control.
4. Efficient: You can't build a Factory that isn't fast.
5. Frontier: It gets better every time the models do.

[01:36]
Most people picture a software factory as this kind of lights-out building where there's no people inside of it, requirements come in one end and merged PRs come out the other. And really what we saw firsthand in the field is that that's not the case. The best ones aren't set up like that. They're built around people instead. Humans decide what matters and how much to trust Droids over time, and those Droids earn their keep as they deliver more work that's higher quality. Every company's software factory looks very different to each other. So what we sell is not really this factory, it's the tools and the building blocks to compose them.

[VISUAL @ 1:36]:
Slide Title: We don't sell the factory. We sell the building blocks and the tools to compose them.

[02:11]
Now it's worth kind of looking at how we got here in the first place. Back in April, one of our flagship products was Missions, which was one of the first multi-agent products to really take a bite out of the human attention bottleneck that existed in software engineering. You'd describe a goal, you'd argue with the orchestrator until you were aligned, you'd approve the plan, and then it would go handle implementation for days or even weeks. When the goal was clear and verifiable, you really could come back to completed work pretty consistently.

[VISUAL @ 2:11]:
Slide Title: Missions
Diagram: Describe a goal -> Argue about scope -> Approve the plan -> Build for days or weeks
Text: When the goal was clear and verifiable, you really could come back to completed work.

[02:44]
But as more teams adopted it, we heard some consistent pieces of feedback. The first was how Missions asked you to work. The product assumed that you could plan everything up front and then it would just work, and the UX sort of suggested that you shouldn't interrupt them. Missions didn't really ask you any questions or provide an interactive surface for that communication between you and the agent once it was starting implementation. So this suits migrations and big coding feature projects, but it didn't really fit the bill for most kinds of other work.

[VISUAL @ 2:44]:
Slide Title: It assumed you could plan everything up front
Text: A mission only allows for input in extreme cases. That suits migrations and big coding projects, but not most other kinds of work.

[03:15]
The second was cost and time, and that came from honestly the models getting really, really good. I'm sure you've all seen now adversarial review is really, really good at finding these issues in your code, and so at the time we were adding adversarial review into every milestone's boundary. That just kind of grew the scope of that mission from something like 60 features to over 200. And so you ended up having a token bill and a timeline that matched that.

[VISUAL @ 3:15]:
Slide Title: Review kept adding scope
Graph:
- approved plan: 60 features (orange bar)
- after review: 200+ features (much longer orange bar)
Text: The orange is work nobody approved, with a token bill and a timeline to match.

[03:45]
And then the last one was that Missions were keeping their context to one person. So that was fine for a single project, but it meant that the rest of the team couldn't really build on what that mission had learned.

[VISUAL @ 3:45]:
Slide Title: Its context stayed with one person
Diagram: "you" (red circle) -> "the rest of the team" (gray circles)
Text: The rest of the team couldn't build on what a mission had learned.

[03:56]
So we went back to the drawing board, and one mental model kept on coming up. When you have an org that is running dozens or hundreds of agents at a given point in time, you actually have a lot of the problems that operating systems back in the day solved. How to schedule work, how to run many things at once safely, and how to share state.

[VISUAL @ 3:56]:
Slide Title: Many agents run into problems operating systems already solved
Table:
OPERATING SYSTEM | SOFTWARE FACTORY
thread | agent
cores | compute
process | workstream
scheduler | orchestrator
shared memory | shared context
barriers | validation

[04:19]
Every operating system starts with the thing that actually does the work, and we wanted to revisit the agent itself. Long-horizon agents run for thousands of turns, and every inefficiency across of those gets multiplied. So you could have an extra inference request that's unnecessary, or a tool result that's pretty bloated, or a prompt cache miss. All of those things compound over time and lead to waste.

[VISUAL @ 4:19]:
Slide Title: Long runs multiply every inefficiency
Three boxes:
- An extra inference request
- A bloated tool result
- A cache miss
Text: x 1,000s
Correctness compounds over a long run, and so does waste. So we made some significant changes to our harness.

[04:46]
So we decided to make some pretty significant changes to the harness itself. The biggest one was programmatic tool calling, also known as code mode. Instead of calling one tool, waiting on the model, and then calling the next, we have the model write a small program that executes all those tools in one go and then prints out only what's relevant.

[VISUAL @ 4:46]:
Slide Title: The biggest change: programmatic tool calling
Diagram:
ONE TOOL AT A TIME
MODEL -> TOOL -> MODEL -> TOOL -> MODEL -> TOOL -> MODEL
Text: Every call waits on the model, and every tool result goes back into context.
PROGRAMMATIC TOOL CALLING
MODEL -> PROGRAM (TOOL, TOOL, TOOL, TOOL) -> PRINTS ONLY WHAT IT NEEDS -> MODEL
Text: The agent writes a small program that makes all the calls.

[05:02]
So there's this example here where you have 150 linear tickets that are getting moved from one project to another. Done the normal way, that's 30 inference requests, a million tokens. But as one model-generated program, you actually only have like 60k tokens, it runs much faster, and the model only sees what is actually relevant to the task, the fact whether it was successful or not.

[VISUAL @ 5:02]:
Slide Title: Programmatic tool calling
Example: move 150 linear tickets to another project, and verify each move.
Comparison:
DIRECT CALLS
- 15 calls (visualized as a grid of boxes)
- 150 calls (visualized as a larger grid)
- 280 sec
- 1M tokens read
ONE SCRIPT: the calls run inside the program
- 1 call
- 150 calls
- 30 sec
- 60k tokens read
Text: nothing printed yet...
Text: 150 tickets moved and verified.

[05:25]
So this layer of the OS is where being frontier and efficient matters the most. A new model lands every few weeks, and no two fail the same way. So we tune our harness in such a way that evens out this jaggedness across all these different models. The result is that Droid is now higher quality at a lower cost than every other coding agent on the market.

[VISUAL @ 5:25]:
Slide Title: Terminal-Bench 4: same models, higher pass rate, lower cost
Two scatter plots:
Left Plot: HIGHEST PASS RATE
- Droid (highest, top right)
- OpenCode
- Cursor
- Claude Code
- Devin
Right Plot: CHEAPEST / FASTEST
- Droid (top right, highest pass rate, lower cost than Devin/OpenCode)
Text: -24% COST PER PASSED TASK VS. OPENGUIDE AND DEVIN

[05:45]
Now you have a faster agent, but that doesn't really give you a step function increase in how much work gets done inside of your system. For that, you need many agents running at once, and they need somewhere to run. Remote missions were kind of held back by this fundamental limitation in the system where there was one computer that handled all the work. But to run a software factory, you need compute that scales with the volume of work in the system. Otherwise, every agent is fighting for the same files or system resources. And so that's why we built environments, which are reusable definitions of the sandboxes that your droids need, complete with the repos, tools, and dependencies that they need to get started with. This system is governable, so there's one control plane that orchestrates all these sandboxes together wherever you need them. They can run inside of your own VPC, on EC2, Kubernetes, whatever compute you already operate. So your code, your data, and your network are in your control. Compute becomes pluggable, just like we made the BYOK options and auto-model options that we provide, making that model pluggable layer.

[VISUAL @ 5:45]:
Slide Title: Every agent gets its own computer
Text: Every task gets a fresh sandbox, on whatever compute you already run.
Diagram:
INCOMING TASKS:
- AUTOMATION HUB: triage new Sentry errors
- BUILD THIS FEATURE
- LINEAR WEBHOOK: new ticket added
CONTROL PLANE: ORG SANDBOX PER AGENT
(Grid of boxes representing sandboxes)
RUNS WHERE YOU NEED IT:
- Factory's cloud
- Your VPC
- Kubernetes or EC2

[06:54]
So now we had agents that were cheap enough to run all the time and the compute to run many at once. And so then the next question was how do we orchestrate all this work? At first, we tried making like this DAG, very complex system of agents composed together via these very strong rules, and it didn't really work. You end up having a lot of the same problems that plagued Missions in the first place because it was too rigid, and as a result, it was too expensive to run and it didn't generalize well.

[VISUAL @ 6:54]:
Slide Title: First try: agents wired together by rules
Diagram:
HUB:
- must pull signals
- must dedupe by fixed rules
- must add to the queue
SPEC WRITER:
- must take the next item
- must write a spec
- must hand off to PRs
Text: Every hand-off was hard-coded. Like Missions, it was too rigid, too expensive to run, and didn't generalize.

[07:24]
So what we landed on instead is something that we call a workstream. It's a standing goal with a team of agents to support it. It has this goal, it has an identity, an environment that it runs on, and memory. A new workstream runs as you, and it has your access. When it outgrows one person, it can be moved to a service account with its own credentials. So you stay on as a member, but the work keeps happening under an identity that the org actually controls.

[VISUAL @ 7:24]:
Slide Title: A workstream: a standing goal with its own team of agents
Diagram:
GOAL: keep checkout reliable
IDENTITY: more than a service account
ENVIRONMENT: web + payments repos
MEMORY: picks up where it stopped
Short instructions:
- delegate first
- one agent owns each area
- reuse an agent before spawning
AGENTS OF THIS WORKSTREAM:
- AGENT: flaky checkout test (working on it)
- AGENT: billing bug spec (working on it)
- AGENT: auth refactor
- AGENT: PR for the last fix

[07:51]
At the center of every workstream is an orchestrator, and its job looks a lot like a scheduler in an OS. Unlike the graph that we started with, it assembles its agents in whatever way is most natural for the model. So the instructions are pretty short, right? It's like delegate first, give each agent an area of ownership, and then for tasks that can fall into an existing area of ownership, delegate to those. You start by talking to it, you just kind of hand things over as you think of them, and then it fans out the work so that then you can get the control back to you. Agents report back when they finish, when they get blocked, and when there's something that changes the plan overall.

[VISUAL @ 7:51]:
Slide Title: You talk to it, and it fans out the work
Diagram:
YOU: The checkout test is flaky again.
YOU: Support flagged a billing bug, can you look?
YOU: Also bump the payments SDK.
ORCHESTRATOR: On it: two existing agents and one new one.

[08:32]
But the workstream doesn't just stop there because it takes on more on its own and it learns from your habits. At some point, the orchestrator may ask you how you decide what to work on, and it learns that maybe bugs are coming from two Slack channels.

[VISUAL @ 8:32]:
Slide Title: It takes on more on its own
Text: It learns from your habits and from where you gather information.
YOU: How do you decide what to work on?
ORCHESTRATOR: Most bugs get reported in two Slack channels.

[08:47]
So here it could set up an intake and a triage listener. Every 30 minutes, it can go in and pull in those reports from those channels, dedupe them against existing Linear issues or Sentry alerts that already exist, and then weigh each of those against the workstream's goal. So a Slack complaint and a customer error report become one change. The output of triage is a spec that you review and you're capable of weighing in on before any code gets written. Once you approve a spec, the same worker opens a PR, stewards it until it's merge-ready, and then makes sure that review comments and CI are passing.

[VISUAL @ 8:47]:
Slide Title: Intake + triage every 30 min
Diagram:
SIGNALS:
- Slack
- Sentry
- Linear
TRIAGE:
1. pull in new reports
2. dedupe them
3. weigh each against the goal
Text: A Slack complaint and a Sentry error become one change. The worker writes a spec for the fix.

[09:29]
So each one of those stages actually maps to an autonomy level in this system. At L1, the workstream pauses for human review at the spec creation, at the PR, and before hitting merge. But as you level up those levels of autonomy, you can get to L4 where you're auto-merging everything by default. The owner gets to set the level, but the confidence to raise it comes from watching the work. So when proposed changes are accurate or PRs consistently merge at the quality that you'd expect, that's actually your cue to move to the next checkpoint. And so that becomes the dial for you. You don't need to decide on day one whether you trust a coding agent to own your CI health workstream off the bat. You just need to trust it to unlock the next checkpoint.

[VISUAL @ 9:29]:
Slide Title: Remove one checkpoint at a time
Diagram:
SIGNALS (Slack, Sentry, Linear) -> ORCHESTRATOR -> WORKERS (Triage, Spec Writer, PR Opener, Steward, Reviewer)
Flow:
- TRIAGE -> SPEC (Human review gate) -> PR (Human review gate) -> MERGE (Human review gate)
Autonomy Dial:
- L1 (current)
- L2
- L3
- L4
Text: You review the spec, the PR and the merge.
Text: 11 mergeable PRs on the way.
Text: 14 PRs merged.

[10:17]
In a factory, an agent that starts from scratch repeats the same mistakes the last one already did. And so we built workstreams to have a shared file system. Agents are encouraged to keep memory and versioned skills, and so their PRs get better over time. They're also proactive and they go looking for context that they're missing. So for example, say that your workstream notices that other people are shipping related changes. It sets up an automation that pulls in their PRs, analyzes what they've been working on and what comments they've been receiving in those PRs, and then incorporates them into their memory and skills. So what one agent learns, others can use, and nothing starts cold.

[VISUAL @ 10:17]:
Slide Title: Every agent it spawns builds on the last
Diagram:
ORCHESTRATOR -> WORKERS (Spec writer, Steward, Reviewer, PR opener)
Center: MEMORY (Skills, VDB)
Text: Agents read the workstream's memory and versioned skills when they start, and keep them up to date.
Text: AN AUTOMATION IT SET UP ITSELF:
"I notice 12 PRs were shipped by humans this week. I'll pull them in and learn from the review."

[11:01]
That folder is also how agents work together on a project. When the orchestrator spawns an agent, it's capable of telling each agent where does its results belong inside of this shared folder. And so every agent can read and write to the same place. If you ask a workstream why checkout got slower, for example, it can send dozens of agents out to track down all those different leads that you have, and then ultimately each one can write its findings to the folder and the orchestrator can merge them.

[VISUAL @ 11:01]:
Slide Title: Agents work on a project together through one shared folder
Diagram:
YOU: "why did checkout get slower?"
ORCHESTRATOR -> WORKERS (database, cache, frontend bundle, recent deploys)
SHARED FOLDER:
- database.md
- cache.md
- frontend bundle.md
- deploys.md
Text: The orchestrator tells each agent which results belong in the folder. Every agent, on every machine, reads and writes the same documents.
Text: WHEN TWO AGENTS WRITE THE SAME DOCUMENT:
"I'll merge the findings from the database and cache agents."

[11:35]
Now you still need a barrier between implementation and merging. And for us, that barrier is platform-level validation. Every PR gets code review, security review, and dedicated QA against a live preview. And so once every review thread is resolved, a risk judge then goes in and decides whether it's safe to approve or not. The judge gets the exact diff and a checkout of the branch so it can build and test it, but ultimately it reads its policy from our mainline branch so that the change can't rewrite the rules that it's being judged by. Every week, a droid mines the review comments and goes through, figures out which one authors have actually acted on, and then pulls them into review guidelines so that the loop sort of improves over time. We also have droids that every day run and analyze reverts, hotfixes, new Sentry errors, for example, and traces them back to the PRs that caused them. And so that also is a signal into this same loop.

[VISUAL @ 11:35]:
Slide Title: Every PR passes the same gates before it merges
Diagram:
PR -> PLATFORM-LEVEL VALIDATION (Code review, Security review, QA) -> RISK JUDGE -> Merged
Text: The judge reads its policy from our development branch, never from the PR, and is never told its own thresholds.
Text: PLATFORM-LEVEL VALIDATION:
- 12 review threads resolved
- 1 security issue resolved
- QA passed

[12:31]
What we're really hill-climbing on here is the regret-free merge rate. The share of changes that merge and never need a revert or a follow-up fix. We measure it for droid-written and human-written PRs side by side. And it's the same way that we let self-driving cars onto the road. We didn't just give them the green light, we only did so once they crashed less often than human-driven ones did. And so once AI-written changes break things less often than human ones and you can actually measure that, then you can let them merge. And that's the bar for turning a workstream to L4.

[VISUAL @ 12:31]:
Slide Title: What we're hill-climbing: the regret-free merge rate
Graph:
- Y-axis: REGRET-FREE MERGE RATE
- X-axis: TIME
- Curves: AI-written (red), Human-written (gray)
Text: The share of changes that merge and never need a revert or a follow-up fix, measured for droid-written and human-written PRs side by side.
Text: When AI-written changes break things less often than human ones, you let them merge. That's the bar for L4.
Text: L4: let it merge

[13:06]
Workstreams is now like the platform that we build new features on top of. So migrate is the first one, it sort of fulfills the niche in our product framework for what Missions used to be, this dedicated one-shot migration experience. And continuous remediation is the second, where it follows that circular shape that workstreams are best suited for because they are the work never ends.

[VISUAL @ 13:06]:
Slide Title: Workstreams are a platform
Diagram:
/migrate (one-shot) -> done
continuous remediation (circular loop):
- triage -> plan -> build -> evidence -> independent review -> (back to triage)
Text: Target: critical CVEs fixed within 7 days.

[13:31]
We run Factory on top of workstreams ourselves. And so this is what it actually looks like in production. In a week in this past October, we shipped about 800 pull requests in our dev branch, and Droid wrote 99% of them and reviewed all of them. Now work landed in one of two ways: it was either a human picking up a signal manually, or increasingly nowadays, it's a workstream picking it up automatically, triaging it against the goal of the workstream, and then ultimately writing a spec and merging it. 52% of PRs that we ship right now are coming from workstreams themselves. And some of these are operating on full autonomy. So for example, the one that fixes bug reports from a dedicated Slack channel merges 53 PRs per week. Another one is our flaky test workstream, which merges about 40.

[VISUAL @ 13:31]:
Slide Title: One week of our own factory
Stats:
- ~800 PRs merged in a week in October
- 99% Written by Droid
- 100% Reviewed by Droid
- 52% Came from workstreams
Specific Workstreams:
- 53 Slack bug reports + fixes
- 40 Flaky tests + CI health

[14:21]
Fully autonomous PRs aren't really the only thing worth tracking though. What matters a lot more is the progression. How much of your work flows through workstreams and how many checkpoints does each one still need. As more work flows unrestricted, your engineers become the regulators of this system. They decide what signals to watch, what are the goals and the owners of those, what are the skills and review guidelines that you need in order to keep this code high quality, and how much autonomy each workstream gets.

[VISUAL @ 14:21]:
Slide Title: What matters is the progression
Two questions:
- How much of your work flows through workstreams
- How many checkpoints each one still needs
Text: As more of it does, people step off the line and set the rules it runs by. They become the regulators.
Four boxes:
- which signals to watch
- goals and owners
- skills and review guidelines
- how much autonomy each one gets

[14:50]
And so there's just one question that tells you whether you have a software factory or faster engineers, and that is: can you name and track your signals? Every team already has them. You have bug reports in Slack, failing CI jobs, error spikes, tickets that nobody ever picks up, but most of them wait on a person to notice. And so my ask to all of you is to write them down and then pick the one that you waste the most time on. Give it to a workstream on L1 and then set up our validation experience, and then you're well on your way to building software that improves itself with all the signals that you choose to track.

[VISUAL @ 14:50]:
Slide Title: Can you name your signals?
List:
- bug reports in Slack
- failing CI jobs
- error spikes
- security findings
- tickets nobody picks up
Action Plan:
1. Write down the signals your team gets every week
2. Pick the one that wastes the most time
3. Give it to a workstream at L1
4. Set up validation

[15:27]
Thanks everyone, and I'll be around to answer any questions today.

[15:31]
[VISUAL @ 15:31]: AI Engineer Code Summit logo. HTTPS://AI.ENGINEER.
