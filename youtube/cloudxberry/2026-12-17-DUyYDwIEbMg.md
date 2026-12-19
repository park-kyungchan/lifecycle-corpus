---
title: "ARTEX Explained: How Agentic Cyberattacks Work"
channel: "Cloud X Berry"
video_id: "DUyYDwIEbMg"
url: "https://www.youtube.com/watch?v=DUyYDwIEbMg"
upload_date: "2026-12-17"
duration: "15:00"
captions: "gemini-vertex"
track: "en"
fetched: "2026-12-19 (ap-yt-transcribe gemini-3-flash-preview)"
text: "multimodal audio and visual slides transcribed via Vertex AI Gemini"
prompt_version: "ap-yt-transcribe-v1"
fps: "0.2"
resolution: "medium"
chunk_seconds: "900"
covered_seconds: "900"
---

# ARTEX Explained: How Agentic Cyberattacks Work

## Transcript (Audio + Visual Slides)

[00:00]
A cyber attack doesn't have to succeed on its first attempt to keep moving. If one path is blocked, an attacker can look for another. What changes with an agentic framework is how quickly that next move can happen.

[VISUAL @ 00:00]
Slide: Blocked? Try another path.
Diagram: A laptop labeled "attacker" with a terminal window showing:
target CXB Shop
path 1 trying
An orange dot moves from the laptop toward a firewall icon.
To the right of the firewall is the "CXB Shop network" represented by server racks.

[VISUAL @ 00:04]
The orange dot hits the firewall and a red label "blocked" appears.
The terminal on the laptop updates:
target CXB Shop
path 1 blocked
path 2 trying
A browser window opens on the laptop showing a "CXB Shop" sign-in page:
shop.cxb.dev/sign-in
Sign in
daniel@cxb.dev
********
[Sign in] button.

[00:13]
The system records what happened, updates its picture of the target, and assigns new work without waiting for someone to review every step. That shift, from a fixed sequence of actions to a loop that can react to results, is what makes ARTEX worth understanding.

[VISUAL @ 00:13]
Slide: A loop that reacts.
Diagram:
- Run log table:
  - task: sign-in page | result: found
  - task: old admin page | result: blocked
  - task: daniel@cxb.dev | result: active
- AI agent icon (robot).
- Target map:
  - Nodes: daniel, shop-api.
- Status box: check sign-in | working.

[VISUAL @ 00:19]
Diagram shows a linear sequence: step 1 -> step 2 -> step 3.
Then it transitions to a circular loop:
- ARTEX (center)
- run task -> read result -> update map -> new task (looping back to run task).

[00:29]
In this video, we'll unpack how that loop works, what security researchers have reported about ARTEX, and how defenders can build a response system that uses automation without giving an AI unlimited authority. We'll also look at an educational defender demonstration built with synthetic data and what its results can and cannot tell us.

[VISUAL @ 00:29]
Slide: Defend with limits.
Diagram: A loop between "finding", "target", and a person icon.
A browser window shows "Microsoft Security" blog: "Microsoft Threat Intelligence".

[VISUAL @ 00:34]
Slide: CXB Defender.
Table:
- events: failed sign-ins | response: Monitor
- events: new address | response: Require MFA
- events: secret read | response: Revoke sessions

[VISUAL @ 00:42]
Slide: Defender demo | synthetic data.
Table: Defender demo
- event | activity | source
- evt-1042 | sign-in failed | 203.0.113.24
- evt-1043 | sign-in failed | 203.0.113:24
- evt-1044 | sign-in ok | 203.0.113.24
- evt-1045 | vault opened | shop-vault
- evt-1046 | secret read | db-password
- evt-1047 | role changed | daniel
- evt-1048 | repo opened | shop-api
Label: "can tell" next to a card with bullet points.

[00:51]
Before we continue with the video, a quick note. CXB Academy is our learning platform for tech professionals, with expert-curated ebooks, interview guides, full courses, and practical resources to help you grow your career. If you're preparing for interviews or building your skills, explore CXB Academy using the link in the description or pinned comment. Now, let's get back to it.

[VISUAL @ 00:51]
Visuals of CXB Academy website and ebooks: "150 AWS Interview Questions", "Build Production-Ready Backend APIs", "100 SQL Interview Questions".

[01:13]
First, what makes an attack agentic? A regular automation script follows instructions that have already been laid out. If it reaches an unexpected result, it may stop or fail.

[VISUAL @ 01:13]
Slide: A fixed script.
Terminal window: `./checks.sh`
Robot icon labeled "attack".
Text: "agentic?"
The script shows:
5 steps loaded
step 1 open the site ok
step 2 find sign-in page ok
step 3 check the form ok
step 4 read the reply unexpected
The run stops.

[01:26]
An AI agent can be given a goal, access to tools, and some freedom to choose the next step based on what it observes. That does not mean an agent has unlimited intelligence or can break into any system.

[VISUAL @ 01:26]
Slide: What an agent gets.
- goal: test CXB Shop
- AI agent icon
- tools: browser, GitHub, terminal, code search, scripts
- what it knows:
  - sign-in page: known
  - account password: unknown
  - sign-in code: unknown
Diagram shows the agent trying to access a server with a lock icon.

[01:39]
It means the software can divide a goal into smaller tasks, use tools to carry them out, inspect the results, and adjust its plan within the access and rules it has been given.

[VISUAL @ 01:39]
Slide: How an agent works.
Goal: find sign-in page -> look up accounts -> read public code.
Tools used:
- Browser: shop.cxb.dev/sign-in | page found
- Terminal: staff page | reading | public app list
- Code search: cxb/shop-api | README.md | repo found
Access rules: test app only | allowed.

[01:49]
ARTEX is an agentic offensive framework, a system designed to coordinate AI agents as they perform security testing and related tasks. Microsoft Threat Intelligence has reported that threat actors have abused ARTEX to accelerate activities such as reconnaissance, credential attacks, and web application exploitation.

[VISUAL @ 01:49]
Slide: What is ARTEX?
ARTEX: agentic offensive framework.
Diagram: ARTEX (planner) -> 3 worker agents:
1. map the app
2. check sign-in
3. write report
Microsoft Security blog shown again.
Reported activity:
- Reconnaissance
- Credential attacks
- Web app exploitation

[02:09]
The important point is that ARTEX does not depend on entirely new attack techniques. It helps coordinate familiar techniques and tools in a more adaptive, automated workflow.

[VISUAL @ 02:09]
Slide: Familiar techniques.
Technique catalogue:
- password guessing | already known
- web page scanning | already known
- public code search
- account lookup
Diagram: ARTEX connecting failed sign-in logs, shop.cxb.dev scans, code search (README.md, app.js), and account lookups.

[02:20]
To understand that workflow, picture a team working from a shared map. One part of the system breaks the overall goal into smaller objectives. A planner looks at what is already known and decides which task should happen next. Worker agents carry out those tasks using available tools. When they discover something new, they write it back to the shared map, giving the planner fresh information for its next decision.

[VISUAL @ 02:20]
Slide: A team with one map.
Diagram:
- goal: CXB Shop
- shared map (graph): CXB Shop connected to daniel@cxb.dev.
- objectives: sign-in page, repositories.
- planner icon.
- worker 1: sign-in page | daniel@cxb.dev | [Sign in].
- worker 2: repositories | cxb/shop-api, cxb/shop-web, cxb/docs.
New nodes added to map: shop-vault, LAPTOP-07.

[02:45]
That map is a knowledge graph. In simple terms, it records things the system has found, such as accounts, applications, devices, and cloud resources, and the relationships between them. For example, it might record that an account signed in from a particular address, that an application has access to a resource, or that a secret was found in a particular location.

[VISUAL @ 02:45]
Slide: The knowledge graph.
Table: records
- type: account | name: daniel@cxb.dev
- type: application | name: CXB Shop
- type: device | name: LAPTOP-07
- type: cloud resource | name: shop-vault
Graph nodes: daniel@cxb.dev, CXB Shop, shop-vault, LAPTOP-07.
Relationships:
- daniel@cxb.dev --signed in from--> 203.0.113.24
- CXB Shop --has access to--> shop-vault
- db-password --found in--> cxb/shop-api

[03:09]
The planner turns those findings into short assignments called intents. A worker takes an intent, performs its task, and reports the result. Those results update the graph, and the updated graph can trigger another planning cycle. The overall pattern is: observe, plan, act, update the map, and plan again. That repeated cycle is the key idea behind the agentic attack loop.

[VISUAL @ 03:09]
Slide: Short tasks: intents.
- intent 07: task: check sign-in page | target: CXB Shop.
- planner -> worker.
- worker result: found | account: daniel@cxb.dev.
- intent 08: task: check account | target: daniel@cxb.dev | state: queued.

[VISUAL @ 03:24]
Slide: The agentic attack loop.
Circular diagram:
- observe (shop.cxb.dev)
- plan (task plan: sign-in page [done], repositories [next], devices [waiting])
- act (Sign in page)
- update the map (shared map graph)
- plan again

[03:35]
Next, let's see why the loop changes the defender's problem. In a fixed script, one failed step can interrupt the whole run. In an adaptive system, a failure can become new information. A blocked attempt may tell the planner that a particular route did not work, while other findings may point toward a different target or resource.

[VISUAL @ 03:35]
Slide: Failure is information.
Table: Alert queue
- time | event | source | status
- 09:14:02 | failed sign-in | 203.0.113.24 | new
- 09:14:05 | failed sign-in | 203.0.113.24 | new
- 09:14:09 | new address | 198.51.100.7 | new
- 09:14:12 | failed sign-in | 198.51.100.7 | new
- 09:14:16 | repository read | cxb/shop-api | new

[VISUAL @ 03:39]
Fixed script: step 3 of 5 (sign-in page) failed. Run stopped.
Adaptive system:
- planner findings: route /sign-in did not work.
- repository: open.
- Sign-in blocked message shown.

[03:56]
This is why defenders cannot depend on one simple signal, such as a single source address or a familiar user agent string. Those clues can be useful, but they can also change. The more durable warning may be the behavior over time: unusual bursts of activity, rapid retries, and a sequence of related actions moving from one part of an environment to another.

[VISUAL @ 03:56]
Slide: Watch the behavior.
Table: sign-in log
- time | account | source address | user agent | result
- 09:14:02 | emily@cxb.dev | 192.0.2.15 | Chrome 131 / Windows | success
- 09:14:09 | daniel@cxb.dev | 192.0.2.15 | python-requests/2.32 | failed
- 09:14:16 | olivia@cxb.dev | 192.0.2.15 | python-requests/2.32 | failed
- 09:14:23 | daniel@cxb.dev | 203.0.113.24 | python-requests/2.32 | failed
... (more failed attempts)

[VISUAL @ 04:08]
Graph: daniel@cxb.dev activity over time.
Shows "bursts" and "retries".
Sequence: daniel@cxb.dev -> CXB Shop -> cxb/shop-api -> shop-vault.

[04:19]
Microsoft has reported one campaign involving ARTEX in which more than 151,000 sign-in attempts failed, with a peak of 2,900 failures per minute. In a separate observed case, activity moved from searching public code repositories for exposed secrets to accessing secrets in Azure Key Vault within five minutes.

[VISUAL @ 04:19]
Slide: What was reported.
- reported campaign: ARTEX
- 151,000+ sign-in attempts failed.
- Graph: failures per minute peaking at 1,358 (text says 2,900).
- separate case:
  - github.com/search: example/web-app settings.env -> CLIENT_SECRET=********
  - Azure Key Vault: example-vault / secrets -> client-secret, db-password, api-key.
  - Time: within 5 minutes.

[04:40]
These are specific reported cases, not a prediction that every attack will look the same. They show why defenders need to connect related events quickly instead of treating each alert as an isolated incident. The real risk is not that AI has invented a new kind of cyber attack; it is that automation can help attackers move through familiar stages faster, repeat tasks at scale, and use new findings to decide what to try next.

[VISUAL @ 04:40]
Slide: Connect the events.
Timeline:
- case 1: robot -> globe -> Microsoft
- case 2: GitHub -> key -> Azure
Table:
- Sign-in log: failed sign-ins | new alert
- Device log: new device | new alert
- GitHub: secret exposed | new alert
- Key Vault: secret read | new alert
All connected to "incident 318" assigned to "Olivia".

[VISUAL @ 04:54]
Slide: The real risk: speed.
Icons: search, sign in, access, collect.
AI chip icon.
Parallel lines showing automation: findings -> account, repository, device, secret.

[05:08]
Now let's turn the same idea toward defense. The educational defender demonstration in the reference uses synthetic logs. It does not run ARTEX, attack real systems, or prove that a particular AI model is ready to protect a live organization. Its value is in showing how a defensive system can be designed: gather evidence, plan the next investigation, apply strict limits to automated actions, and send difficult decisions to a person.

[VISUAL @ 05:08]
Slide: The defender demo.
Robot icon.
Table: Defender demo
- event | time | action | target
- evt-1040 | 10:02:11 | sign-in failed | daniel@cxb.dev
- evt-1041 | 10:02:14 | sign-in failed | daniel@cxb.dev
- evt-1042 | 10:02:17 | sign-in failed | daniel@cxb.dev
- evt-1043 | 10:02:18 | sign-in failed | daniel@cxb.dev
- evt-1044 | 10:02:18 | sign-in ok | emily@cxb.dev
...
- evt-1051 | 10:06:18 | secret read | shop-vault
Labels: ARTEX not running, not connected to real systems, AI model not proven.

[VISUAL @ 05:24]
Slide: How it is designed.
Blueprint of a robot.
Flow: Evidence -> Next checks -> Automated actions (Monitor, Raise alert) -> Person.

[05:37]
The defender begins with events from sources such as sign-in logs, application activity, audit records, secret scanning alerts, and cloud resource logs. A failed login, a new application credential, and an unusual request to a secret store are all useful on their own. They become more useful when the system can see how they are connected.

[VISUAL @ 05:37]
Slide: It starts with events.
Sources:
- Sign-in logs
- Application activity
- Audit records
- Secret scanning alerts
- Cloud resource logs
Events:
- Failed sign-in: 10:02 | account: daniel@cxb.dev | address: 203.0.113.24
- New credential: 10:04 | app: CXB Shop | added by: daniel@cxb.dev
- Secret request: 10:06 | vault: shop-vault | app: CXB Shop

[05:59]
So, the defender builds its own incident graph. It records accounts, applications, addresses, devices, and resources as entities, then links them through events such as "signed in from," "accessed," or "added a credential." The graph gives the defender a working memory of the incident.

[VISUAL @ 05:59]
Slide: The incident graph.
Incident INC-27.
Entities: daniel@cxb.dev, 203.0.113.24, CXB Shop, LAPTOP-07, shop-vault.
Links:
- daniel@cxb.dev --signed in from--> 203.0.113.24
- LAPTOP-07 --used--> daniel@cxb.dev
- CXB Shop --accessed--> shop-vault
- daniel@cxb.dev --added a credential--> CXB Shop

[06:18]
Instead of asking a model to reason over a pile of unrelated log lines, the system can ask a more focused question: "What new evidence has appeared about this account, and what is connected to it?"

[VISUAL @ 06:18]
Slide: A working memory.
Incident memory INC-27.
Question: "new evidence about daniel@cxb.dev"
- evt-1047: key added | 10:04
- evt-1051: secret read | 10:06
- evt-1052: new address | 10:07

[06:30]
Then, evidence workers turn raw events into checkable facts. Before asking an AI model to make a decision, the demonstration uses ordinary, predictable logic to gather evidence. These evidence workers can count failed sign-ins, identify how many accounts were involved, notice whether a known business application was used, or trace which events connect an account to a cloud resource.

[VISUAL @ 06:30]
Slide: Events into facts.
Table: Raw events (daniel@cxb.dev, emily@cxb.dev, james@cxb.dev).
File: `evidence.yaml`
AI chip: decision: pending.
Evidence workers:
- Failed sign-ins: 8
- Accounts involved: 3
- Known app: CXB Shop | used
- Cloud trace: daniel@cxb.dev -> shop-vault

[06:55]
The workers also keep references to the events behind each finding. If the system says it found a suspicious burst of sign-ins, it should be able to point to the records that support that statement. This separation matters. The AI model should not invent the evidence it is asked to judge. The evidence workers gather facts; the model helps interpret them. That makes the decision easier to inspect afterward and gives later safeguards something concrete to verify.

[VISUAL @ 06:55]
Slide: Point to the records.
Finding 7: failed sign-ins, daniel@cxb.dev.
List of event IDs: evt-1040, evt-1041, ..., evt-1046.
Graph: Sign-ins per minute.

[VISUAL @ 07:05]
Slide: Gather, then interpret.
- gather (worker) -> `evidence.json` (6 sign-ins) -> judge (AI model).
- Model permissions: read evidence [allow], write evidence [deny].
- decision: verdict: suspicious | account: daniel@cxb.dev | cites: evt-1040...
- Validator icon.

[07:23]
The planner also avoids sending every single log event to a model. A busy system might receive many events that add no new information. If the evidence about a target has not meaningfully changed, the planner can avoid repeating the same decision. When something new does appear, it can create a fresh task, or intent, for that account, application, or address. That keeps the system focused on changes that might affect the response.

[VISUAL @ 07:23]
Slide: Only what is new.
Event stream: evt-1004 to evt-1014 (all "seen").
Planner: 0 requests to AI.
Evidence version 7.
New event: evt-1039: new device | LAPTOP-07 | new.
Planner: new intent | version 8 | new device | 1 request to AI.

[07:50]
Next, the model gets a narrow decision to make. Instead of asking an open-ended model to decide how to handle an entire incident, the demonstration gives a small decision model a limited set of choices appropriate to the target. Depending on the situation, those choices could include monitoring an entity, requiring additional authentication, revoking sessions, or blocking an address.

[VISUAL @ 07:50]
Slide: A narrow decision.
Decision request: target: daniel@cxb.dev | question: which action? | answer: one choice.
Smaller model.
Choices: 4.
Situation: failed sign-ins.
Options:
- Monitor (CXB Shop)
- Require MFA (Microsoft sign-in)
- Revoke sessions (Chrome, LAPTOP-07, Phone)
- Block address (203.0.113.24)

[08:13]
A closed set of options is easier to review than an unrestricted answer. The model can compare the available actions and provide scores for them, while a separate check estimates whether the behavior looks hostile. But a high score is not proof. Model confidence can be poorly calibrated, and different kinds of mistakes have different consequences.

[VISUAL @ 08:13]
Slide: Compare the scores.
List:
- Monitor | 0.34
- Require MFA | 0.71
- Revoke sessions | 0.93 (selected)
- Block address | 0.58
Hostile check gauge: high.

[VISUAL @ 08:25]
Slide: A score is not proof.
Score: 0.93.
Block address: score: high | proof: none.
Scenarios:
- Checkout: Block 0.93 -> Payment failed (disruption).
- Audit log: Monitor 0.88 -> List secrets, read db-password (failure to block).

[08:44]
Blocking a legitimate service account may cause serious disruption; failing to block a clearly malicious address may allow an attack to continue. So, the model's proposal goes through a gate before anything happens. This is where safeguards matter more than a confidence score.

[VISUAL @ 08:44]
Slide: The gate asks first.
Proposal: action: Revoke sessions | target: daniel@cxb.dev | score: 0.93.
Gate icon (closed).
Person icon: daniel@cxb.dev.

[08:53]
The gate asks several questions: Is the model's preferred action sufficiently supported? Does an independent check agree that the activity looks hostile? Is the proposed action reversible? Could it affect a critical application, a large group of users, or a shared network? The answer can be to hold the proposal for review, even when the model appears confident. A simple threshold is not enough to make a response safe.

[VISUAL @ 08:53]
Slide: The gate asks first.
Questions:
- Supported? (0.93 vs others) | supported.
- Second check? (hostile 0.91) | agrees.
- Reversible? (Signed out) | yes.
- How far? (1 user, not a group) | 1 user.

[VISUAL @ 09:10]
Slide: Hold for review.
Review queue:
- proposal 118: waiting | Revoke sessions | daniel@cxb.dev | Olivia (analyst).
- proposal 117: approved.
- proposal 116: declined.
Model score: 0.93 | threshold: 0.80.
[Reject] [Approve] buttons.

[09:19]
After the gate, a validator checks the structure of the decision itself. Is this an action allowed for this type of target? Does the proposal cite evidence the workers actually found? Do the event references exist? Does a disruptive action have strong supporting evidence? If an action is difficult to reverse or could affect many systems, is human review required?

[VISUAL @ 09:19]
Slide: The validator.
Gate opens -> Validator.
File: `decision.json`
- action: Block address
- target: 203.0.113.24
- evidence: failed sign-ins
- events: evt-1042, evt-1047
- impact: high

[09:41]
The validator is separate from the model. Its job is not to decide whether the incident is malicious; its job is to reject decisions that violate the rules, cite invented evidence, or carry more risk than the system is permitted to take. This is a crucial design principle: an AI can propose an action, but the surrounding system should define what actions are possible and when they require approval.

[VISUAL @ 09:41]
Slide: It enforces the rules.
Validator checks:
- action not allowed (e.g., Delete account) -> reject.
- event not found (e.g., evt-9999) -> reject.
Slide: AI proposes, rules limit.
`policy.yaml`: what the AI may do.
Proposal: Block address -> Policy check.

[10:08]
When the first model is unsure, the system can ask for a second opinion. The demonstration routes only ambiguous cases to a larger language model. That model sees the same evidence, the same allowed choices, and the reason the first proposal was held. It must return a constrained decision, which goes through the same validation process.

[VISUAL @ 10:08]
Slide: A second opinion.
Cases: case-2045 (clear), case-2047 (clear).
Ambiguous case -> LLM (second model).
Input: evidence, allowed choices, hold reason.
Output: constrained decision -> Validator.

[10:30]
The second model does not get to overrule the gate or bypass the validator. If it cannot make a supported recommendation or its answer fails validation, the case goes to a human analyst. This selective escalation can help manage the trade-off between speed and careful review.

[VISUAL @ 10:30]
Slide: No shortcut.
Second model permissions:
- Propose an action: allowed.
- Overrule the gate: locked by policy.
- Bypass the validator: off.
Case-2046:
- first answer: Block address | evidence missing.
- second answer: Revoke sessions | account unknown.
Result: assigned to human analyst.

[10:41]
Sending every event to a slower, more expensive model could delay response. Sending only uncertain cases gives the system a chance to handle routine decisions quickly while reserving deeper analysis for the cases that need it.

[VISUAL @ 10:41]
Slide: Speed and care.
- Small model: handles routine.
- Larger model (LLM): handles uncertain (evt-1072).
Timeline shows "done" for most events, "uncertain" for one.

[11:01]
A person should stay in control of high-impact decisions. There are different levels of human oversight. A person can approve an action before it happens, monitor actions as they happen and intervene when needed, or allow a system to act without review. The right level depends on what the system can access and what could happen if it makes a mistake.

[VISUAL @ 11:01]
Slide: Levels of oversight.
Action request: Disable account | target: daniel@cxb.dev | impact: high.
Options:
- Approve first: [Approve] [Reject].
- Monitor: [Stop action].
- No review: (auto-applied).

[11:19]
For a low-impact, reversible action, automation may be reasonable after careful testing. Disabling an important account, changing a privileged role, or isolating a critical service can have broader consequences, so those actions should have stronger safeguards and clear human approval paths.

[VISUAL @ 11:19]
Slide: Match the impact.
- Require MFA | impact: low | applied automatically.
- Disable account (admin@cxb.dev) | approval required.
- Change role (emily@cxb.dev -> Global admin) | approval required.
- Isolate service (checkout-api) | approval required.

[11:41]
That does not mean a person needs to approve every log entry. It means the organization should choose where human judgment changes the outcome, make those points explicit, and ensure people can stop the system when necessary.

[VISUAL @ 11:41]
Slide: Where people decide.
Event log:
- evt-1042 to evt-1054: auto.
- evt-1055: Disable account | daniel@cxb.dev | [Approve].
- Olivia approves.
- [STOP] button shown.
- agent stopped by Olivia.

[11:54]
Replaying the same incident helps test the design. The demonstration can replay scenarios using recorded model answers, making it possible to compare runs without loading a model each time. It can also run with models enabled. By changing factors such as decision thresholds, response delays, or whether the second model is available, the author can explore how those choices affect the simulated outcome.

[VISUAL @ 11:54]
Slide: Replay the incident.
URL: defender.cxb.dev/replay/incident-07.
Timeline of events.
Recorded answers: Monitor, MFA, Revoke, Hold.
Simulation settings:
- Decision threshold: 0.80.
- Response delay: 5 min -> 1 min.
- Second model: available.
Simulated outcome: sign-in, app access, vault read, data copied.

[12:20]
The project reports that, in its synthetic cloud scenarios, the model's proposals matched the expected labels in 37 of 39 decisions. The two missed decisions were held by the gate and validator, and the author reports no false containments across the tested synthetic scenarios.

[VISUAL @ 12:20]
Slide: The demo's results.
Evaluation report: synthetic scenarios.
Grid of 39 decisions (mostly Monitor, Revoke, MFA).
37 of 39 matched.
Decision 17: proposal: Monitor | expected: Block | held by gate.
Decision 31: proposal: Monitor | expected: Block | held by validator.

[12:38]
Those results are specific to this demonstration. They do not establish production accuracy, and they should not be treated as evidence that the same settings will work on real company logs. The attacker is simulated, the logs are clean, and the model checkpoint used in the browser differs from the author's newer version.

[VISUAL @ 12:38]
Slide: What it does not prove.
- Demo: 37 of 39 matched.
- Company production: No data.
- Settings: Hostile threshold 0.80 | Session delay 5 min (untested in production).
- Attacker: simulated.
- Demo logs: clean.
- Model versions: older checkpoint in browser.

[12:56]
A real deployment would need representative data, independent testing, ongoing monitoring, and thresholds calibrated for its own risks. That distinction is important. A prototype can demonstrate a design idea without proving that the design is ready for live incident response.

[VISUAL @ 12:56]
Slide: Before real use.
- Representative data: Azure, GitHub, Windows, Linux.
- Independent testing: missed attacks, false alarms, wrong actions.
- Monitoring: alerts per hour.
- Thresholds: Block address 0.80, Disable account 0.95.
Slide: Prototype vs Release.
Prototype: design done, prototype done.
Release: real data [missing], monitoring [missing], outside testing [missing], thresholds [missing].

[13:14]
Finally, the basics still do most of the protective work. An agentic defender cannot compensate for weak identity controls, exposed secrets, or excessive permissions. Organizations still need strong authentication, protections for both human and workload identities, secret scanning and rotation, and least privilege access.

[VISUAL @ 13:14]
Slide: The basics still matter.
- Sign in: MFA required.
- Code: `const pass = vault("db-password")` (no stored password).
- Access control: Role: Reader | Scope: orders only.
Attacker reaches "CXB Shop" but is "protected".
Slide: The core controls.
- Protected identities: human (MFA), workload (no stored password).
- Secret scanning: db-password found in code -> new secret issued.

[13:35]
They need to understand which accounts and applications can reach critical resources, preserve reliable logs, and test incident response plans before an attack.

[VISUAL @ 13:35]
Diagram: daniel, emily, olivia -> CXB Shop -> shop-api.
Log store: read only.
Incident drill: practice run response plan.

[13:46]
The agent itself also needs boundaries. Give it a distinct identity, only the permissions it needs, and credentials that expire quickly. Restrict what it can reach over the network. Keep monitoring records protected from tampering, and have a dependable way to stop the agent and cut off its access.

[VISUAL @ 13:46]
Slide: Boundaries for the agent.
- agent identity: planner-01.
- Access token: 60 s (active).
- Permissions: evidence [read], decisions [propose], accounts [no access], policy [no access].
- Monitoring records: read evt-1042.
- [STOP] button -> cuts off evidence and policy gate.

[14:05]
These controls limit the damage if the AI makes a mistake, is manipulated, or is compromised. They also give defenders a better chance of spotting an attack before one stolen credential becomes access to a much larger part of the environment.

[VISUAL @ 14:05]
Slide: Limit the damage.
Zones: agent zone, shop, payments, customer data.
Mistake in agent zone is contained.
Security alerts:
- 09:41: unusual sign-in | daniel@cxb.dev | spotted.
- 09:42: access blocked | shop zone | revoked.

[14:20]
The main lesson from ARTEX is not that AI has replaced traditional cybersecurity. It is that attackers can use automation to connect familiar techniques into faster, adaptive workflows. Defenders need systems that connect evidence just as quickly while keeping actions within clear limits.

[VISUAL @ 14:20]
Slide: The main lesson.
ARTEX vs Firewall.
Attackers: Sign-in -> Web app -> Code search -> Cloud (adaptive workflow).
Defenders: Sign-in log -> App log -> Cloud log -> Gate (approval needed).

[14:39]
The strongest design is not simply the one with the largest model or the most automation. It is the one that can explain what evidence it used, restrict what it is allowed to do, recognize when it is uncertain, and bring a person in before a high-impact decision. That is how you respond at machine speed without handing the machine unlimited authority.

[VISUAL @ 14:39]
Slide: Fast, within limits.
LLM vs Defender (many small agents).
Incident view:
- Evidence used: evt-1042, evt-1043, evt-1051.
- Allowed actions: Require MFA, Revoke sessions.
- Disable account: ask first.
- Person needed: Olivia.
- [Approve] button.
- Result: contained.

[15:00]
(End of video)
