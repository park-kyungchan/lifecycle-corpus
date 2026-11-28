# Deep Dive: Security Forge: Wielding Agents for Defensive Cyber | DevCon 6

- **Event**: `devcon6` (#9)
- **URL**: https://www.youtube.com/watch?v=hymyfucOgSo
- **Duration**: `14:49` (`889`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=4`, `input_tokens=83957`, `output_tokens=3818`)

---

Here is the verbatim transcript of the video segment:

[00:00] **Nick:** Hello everybody, welcome back. I'm very excited to talk to you about Palantir's journey in navigating an increasingly complex cybersecurity landscape and how you can use agents with Security Forge to secure your own engineering estate. But before I get into that, to introduce myself, my name is Nick and I'm an infrastructure security engineer here at Palantir. I've been working very closely on our deployment of AI to secure our own engineering ecosystem against an increasingly capable adversary who's utilizing AI and agents to attempt to exploit vulnerabilities in our systems. And that's the exact problem that we're trying to solve. It's adversaries are utilizing AI at a speed and scale that we haven't seen before and how do we defend against that? So to start, we need to understand the threat landscape and the ecosystem that we need to secure. And that's all of the software that we've written, all of the VMs and containers that we've deployed our code to in production, all the network appliances that exist in our ecosystem, and more. And previously the battle has always been between human attackers and human defenders. And what that's looked like is that human attackers were probing systems, writing deterministic scripts to attempt to understand vulnerabilities in systems, and otherwise detect misconfigurations. And that scale was manageable. Human defenders deployed their own engineers and security expertise and their own scripts to attempt to find those misconfigurations and vulnerabilities before the attackers. However, today we live in a world where humans are no longer the only threat. Instead, LLMs are increasingly being used to scale cyber threat operations at a speed and scale that no human team can overcome alone. So this is what has led us to what we know today to be Security Forge. But how did we get to Security Forge? We started with a problem of our own, is how did we scale our internal application security processes in order to review all of the code that our developers were creating with tools like Claude Code and Codex? Because we were no longer able to keep up with human reviews of all of that code coming in. And we started with that single Claude Code session that we all begin with. And leveraging code base as the context, and were able to gather a lot of insights about the security posture of our systems by utilizing Claude Code. But that didn't scale too well as we were trying to understand many code bases at a single time. So that's where we moved on to a multi-agent architecture where we're utilizing multiple sub-agents in multiple Claude Code or Codex sessions at a single time. And this is how we began to start to scale our ability to review these services in parallel and otherwise find potential vulnerabilities in the systems. However, we noticed that the results weren't exactly what we were looking for. They wasn't capturing that unique context of what makes Palantir Palantir and what makes your engineering organization unique. And what we landed on was this third step, is that multi-agent architecture that lets us scale, but combine that with all of the context and engineering expertise of the internal documentation and understanding of the API attack surface of your organization, and apply that to the agents. With that information, the agents are able to understand code bases specifically to the domains and contexts in which we deploy our own software. So for example, at Palantir, we have a microservice
[03:50] specifically to the domains and contexts in which we deploy our own software.  
[03:56] So, for example, at Palantir,  
[03:59] we have a microservice architecture,  
[04:02] where we don't roll our authentication services  
[04:06] to every single one of our products.  
[04:08] Instead, we have a single service that each of those products integrate with.  
[04:13] What that means is that there are specific design best practices and anti-patterns that our developers have to look out for.  
[04:20] That specific knowledge, when applied to agents,  
[04:24] is, enables them to find those misconfigurations  
[04:27] that otherwise wouldn't be found with a generic Claude Code session.  
[04:31] And that's the key insight.  
[04:33] It's all of the information that has made our human engineers excel.  
[04:37] We need to figure out how to give that information  
[04:40] to the agents.  
[04:42] And that brings us to Security Forge,  
[04:44] which intends to close the vulnerability remediation loop, and it's what sits between your system of record,  
[04:51] your source code, the documentation that you have about your engineering architecture and the deployment infrastructure,  
[04:57] while coordinating everything through the ontology.  
[05:00] And this allows us to autonomously find novel vulnerabilities.  
[05:05] We're able to speed up the remediation of known vulnerabilities in our systems  
[05:09] and otherwise understand our security posture and defend against  
[05:14] those adversarial threats at the scale and speed that we need to operate at.  
[05:19] And this loop,  
[05:21] what you have is Security Forge, starting with the detection and the validation of vulnerabilities that are found,  
[05:28] moving onto the remediation and resolution of those issues,  
[05:32] and finally circling back and making this a continuously improving process that learns over time and gets better with every single run.  
[05:41] So, I want to start with a real vulnerability that Security Forge found, and we'll begin at the end.  
[05:48] With this, we have a recommendation of how to resolve this vulnerability.  
[05:54] We can see  
[05:56] that we can trigger an automated code generation service in order to go fix that vulnerability,  
[06:00] or we can leverage the ontology MCP and package all of this context that Security Forge has gathered along the way in its ability to find this vulnerability  
[06:12] and hand it to the developers where they know best, and that's likely going to be them working in Claude Code or Codex on their local machines.  
[06:22] And by meeting developers where they are, we're able to give them the context about the description of that vulnerability, every single code location that might be at stake here in this vulnerability. What's the impact?  
[06:36] Why did we find this vulnerability, and how did we find this vulnerability?  
[06:40] Then we're able to ground the results of what we found  
[06:44] in the commonly accepted community security communi- community standards  
[06:49] of CVE records, of CWEs, of MITRE ATT&CK and D3FEND techniques.  
[06:55] And in doing that, we make the system explainable and reliable so that we're not hallucinating  
[07:01] a CVSS score or severity,  
[07:04] and instead, we can rely on the ontology in order to ground the agent's results in what matters most.  
[07:12] And from this reference knowledge architecture, we're able to understand exactly how that vulnerability was found.  
[07:19] But  
[07:20] how is that produced across all of these agents? And with that, we come into our orchestration layer.  
[07:28] So, when we're looking at orchestrating multiple agents across an entire codebase, we like to start with a threat modeling step,  
[07:36] just like how any application security review would begin.  
[07:41] With that threat model in hand, we hands  
[07:45] that information and context of the attack surface and of all the different API endpoints that could
[07:51] to vulnerability hunting agents. And those hunting agents are tasked with specific  
[07:56] jobs in order to find certain types of vulnerabilities. So you see here an agent tasked with finding authentication bypass issues.  
[08:05] Next, we move on to the triage step  
[08:08] where we attempt to figure out if this vulnerability is in fact a true positive.  
[08:14] Or we dismiss it outright. And then we move on to a deduplication step and the reporting phase so that  
[08:22] our human engineers at the end of the loop don't have to sift through hundreds or thousands of findings in a report that isn't prioritized, and instead, we're able to  
[08:34] surface exactly what they need to to know  
[08:38] right when they know it, so we can leverage their excellence and their expertise  
[08:43] to the maximal effect, and that we can actually start to close that remediation loop faster and faster, and solve the problem that we care about,  
[08:52] which is fixing vulnerabilities in our systems, and not allowing adversaries to attack us, rather than just finding the vulnerabilities in the first place.  
[09:02] So with that, we've seen how a single vulnerability was found and remediated in this system.  
[09:08] But how do we make this useful across an entire organization? And an entire organization of hundreds or thousands of repositories.  
[09:16] And this obvious part of scale is we'll run Security Forge across all of our repositories.  
[09:23] And we do that, and that's with the power of AIP. But I think a more interesting part of scale is how do we scale expertise and performance across those hundreds and thousands of repositories  
[09:35] so that we're not producing generic results.  
[09:40] And with that, we're looking at  
[09:42] how do we want this single harness to be run  
[09:46] against each individual product. And instead of having that one harness run against every product of ours,  
[09:52] we want a tailored har- set of it's set of tailored harnesses for each service type,  
[09:58] for each programming language that is our code is written in, for every different class of vulnerability or exploit.  
[10:05] And by modeling orchestrators abstractly in this manner, we're able to pull their configuration from the ontology and lay it down into our execution engine framework to let it operate against the code bases in an attempt to find these vulnerabilities.  
[10:21] So we don't have to write a harness every time from scratch. And that's exactly how we scale.  
[10:28] So you can see here we're creating a orchestrator specifically tailored for reviewing JavaScript backend services.  
[10:36] And in doing that, we can add stages. So in this stage, we want to start off with that reconnaissance step of understanding the attack surface of the code base.  
[10:47] From there, we'll move on to configuring a hunting stage, where we can add multiple agents, we can coordinate these agents either sequentially,  
[10:57] in parallel, or in a loop, and model this all entirely in the ontology  
[11:02] for our execution engine to go then run and attempt to find vulnerabilities.  
[11:08] So now that we have an end-to-end vulnerability remediation loop, we want Security Forge to compound over time. How do we get the results  
[11:16] to make Security Forge improve upon itself?  
[11:21] And make this loop so that we're not just finding and fixing vulnerabilities, but we're capturing that valuable knowledge that can be used in downstream workflows.  
[11:30] So that could include understanding weaknesses in code bases,  
[11:34] understanding critical hot paths of code that have brittle security around it,  
[11:39] and
[11:40] and also understand how agents behave themselves in order to go find those vulnerabilities.  
[11:46] So in particular, if we look at understanding how agents actually acted to find the vulnerabilities that we saw earlier,  
[11:53] we can apply agent introspection in order to understand every single tool call that was made, every single MCP  
[11:59] server that was used, as well as all of the reasoning and thinking blocks that were included in it.  
[12:05] So if an agent takes 10 steps, gets blocked,  
[12:09] pivots, and then ultimately achieves its final goal of finding the vulnerability,  
[12:14] we can understand exactly why it got blocked. How did it pivot and get away  
[12:20] from that issue in order to achieve its desired goal?  
[12:23] And then if we're able to feed these insights into future runs, we can improve this system so that the next run of Security  
[12:30] Forge isn't just getting blocked again, but instead is more performant and can go directly  
[12:36] to the end result that we care about to speed up that vulnerability remediation loop.  
[12:42] And we're giving our agents access to all this information  
[12:46] through updated agent definitions, through MCP servers and our knowledge store.  
[12:51] And and in addition to the read access that we want to give agents,  
[12:55] we also want to give them write access. And that write access includes writing outputs to the ontology.  
[13:02] So we're storing data on those threat models in the ontology.  
[13:06] We're storing all the vulnerabilities that are being found into the ontology, and storing all those penetration test reports in the ontology  
[13:13] so that they can be used not only in future Security Forge runs, but also in all of your other workflows that are valuable.  
[13:21] Additionally, we want to be able to dynamically test these exploits  
[13:26] that are being found and these vulnerabilities that are being detected to introduce verifiability into the system  
[13:33] so that when our human operators at the end of the system have to go in and take a look at these results,  
[13:40] we can know for a fact that the results are of the highest signal and that we're not wasting their time when they have to look through a  
[13:48] report of findings.  
[13:50] And then lastly, we need to drive that knowledge capture that can be used in the future to capture that understanding of exactly  
[13:57] where vulnerabilities are being found so that we can update engineering docs  
[14:02] or otherwise improve systems so that vulnerabilities aren't even introduced into our codebases in the future.  
[14:10] So with that,  
[14:12] that's been our journey from starting with AI to impact and augment our security reviews  
[14:18] all the way to closing the vulnerability remediation loop.  
[14:21] And we've learned along the way that the model alone  
[14:24] wasn't the only answer. It's all the context and the system around the model that we need to build in order to generate the best results.  
[14:32] And we built this structure  
[14:34] around the system to let it to scale to thousands of services, as well as interoperate with all the existing tools that we have  
[14:42] so that we can compound and get smarter with every single run in order to secure our enterprise.  
[14:48] Thank you.
