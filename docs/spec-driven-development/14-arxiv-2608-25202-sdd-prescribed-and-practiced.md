---
title: "Spec-Driven Development as Prescribed and as Practiced"
url: "https://arxiv.org/abs/2608.25202v5"
publisher: "arXiv preprint (Shyam Agarwal, Anmol Singhal, Andrew Macvean, Bogdan Vasilescu, Travis Breaux; Carnegie Mellon University, Google)"
date_published: "2026-08-25 (v1); v5 2026-11-16 (the version copied)"
date_copied: "2026-11-19"
license: "CC BY 4.0"
notes: "Independent evidence on SDD in practice: 21 interviews, Reddit analysis and 266 repositories from a corpus of 470,795 spec files; specs often carry implementation detail and decay, SDD is used selectively for new features, reliability gains come with planning and review costs, spec-code checks happen at completion, not over time. Adds to SDD 00:128-136 (critiques) and 00:187-199, and to 09:144-198. Main text only: references and appendices A-J left out. Text from the arXiv HTML; author emails removed."
---

# Spec-Driven Development as Prescribed and as Practiced

Shyam Agarwal13,
Anmol Singhal13,
Andrew Macvean2,
Bogdan Vasilescu1,
Travis Breaux1

Affiliation: 1Carnegie Mellon University

Affiliation: 2Google

Affiliation: [email removed], [email removed], [email removed], [email removed], [email removed]

Affiliation: 3Both authors contributed equally to this research.

Abstract

AI coding agents implement software from natural-language instructions, but the intent behind that work is lost when stated only in chat sessions. Spec-driven development (SDD) addresses this by having developers and agents write specifications that guide implementation, yet evidence on its use comes largely from tool vendors. We study SDD in practice through a thematic analysis of Reddit discussions, interviews with 21 practitioners, including eight tool makers, and 266 active and popular repositories in SpecMine, a corpus of 470,795 spec files from 73,030 public GitHub repositories that we release. Practitioners agreed that specs should capture intent, but many also included implementation details, used SDD selectively and mainly for new features, and reported more reliable agent behavior alongside greater planning and review costs. Our findings show that implementation detail may help agents while making specs prone to decay, that tool-specific record structures shape what people and agents see, and that participants described spec–code checks mainly when changes are completed rather than over time. We also find that individual benefits may come from clarifying intent before delegation, while team benefits may depend on SDD becoming a shared process. We derive implications for tool builders, practitioners, and researchers.

Index Terms: spec-driven development, AI coding agents, software specifications, empirical study, mining software repositories

## I Introduction

AI coding agents such as Cursor, Claude Code, and
OpenHands11
1

Cursor, Claude Code, OpenHands can plan, modify, test, and debug code across a
repository with little human intervention [1]. Developers
increasingly delegate implementation to an agent and intervene to refine
instructions, review results, or correct failures [2].
Delegation raises the question of how to communicate intent to an agent. In
vibe coding [3], a developer states intent in a chat
session and iterates on the agent’s output, and the intent is lost with the
session: teammates cannot review it, and future agents cannot read it. Gains
in individual productivity may then not carry over to teams, where
coordination, review, and maintenance costs offset
them [4], and review capacity and system stability
degrade as agents produce more code [5].

Fig. 1: Cumulative GitHub repositories per named tool, by first commit to a spec
file. Recent agentic SDD tools are spreading fast. Excludes
caffeine.ai, a generator account emitting one repository per app (13,749).

Spec-driven development (SDD) answers this problem in agentic software
engineering by making an explicit specification of intended behavior the
artifact from which implementation proceeds. Specifications (specs) are
written by developers or agents, typically in Markdown, and agents read them
to plan, implement, and verify. SDD has spread quickly. GitHub, Amazon, and
Fission AI produced dedicated tools (Spec Kit [6],
Kiro [7], OpenSpec [8]), practitioner communities have
formed around them, and we found spec files in over 73,000 public GitHub repositories, almost all first committed in 2025 or later
(Figure 1). SDD is also an old idea. Software engineering has
held for five decades that a specification should precede and govern
implementation, from the waterfall model [9] through
the spiral model [10] and Scrum [11] to
the requirements engineering standard ISO/IEC/IEEE 29148 [12], and
requirements engineering has studied for as long what makes the
practice hard to sustain: specs are costly to write, go stale as systems
evolve, and are hard to trace to the code that satisfies
them [13]. The idea has returned because the reader
has changed. An agent consumes natural language directly, so a spec no longer
has to be formal, executable, or bound to a generator. It can be drafted in
minutes, in conversation with the agent that will implement it, and the cost
that kept specification-first development out of most projects may no longer
apply.

Despite this traction, no empirical study has broadly examined the modern
practice. What is known comes from the people who advocate SDD.
Tool documentation, gray literature, and early research prescribe workflows
and promise better quality, less agent drift, and higher productivity.
However, their evaluations rarely extend beyond the authors’ own projects
(Section II). The pre-AI history gives reasons to expect
specific trouble. Cost, decay, and weak traceability have limited earlier
specification-first
practices, and whether natural-language specs read by agents escape them is
unknown. Seyff and Glinz observe that the practice “is largely silent on how the
specification is produced” [14]; it is just as silent
on who produces it, what they put in it, who reads it, whether anyone keeps
it current, and whether promised benefits appear outside its makers’
demonstrations.

This paper begins to answer these questions with the first systematic study
of SDD as it is practiced. We organize a scattered body of vendor
documentation, community discourse, practitioner experience, and repository
evidence into a structured account of the paradigm, and we ask how that
account differs from what its proponents prescribe.

RQ

How do practitioners practice SDD, and how does their practice
differ from what SDD tools and their makers prescribe?

We divide this question into four sub-questions that follow the
lifecycle of a spec.

RQ1

What content do practitioners put in spec files?

RQ2

What SDD workflows do practitioners follow, and what factors
shape their choices?

RQ3

What benefits have practitioners observed as a consequence of adopting SDD?

RQ4

What practical challenges emerge from adopting SDD?

We answer these questions with a concurrent triangulation design
(Section III), combining a content analysis of practitioner
discussions on Reddit, semi-structured interviews with 21 practitioners, and an
analysis of 266 active and popular repositories in SpecMine, a corpus of
470,795 spec files from 73,030 public GitHub repositories that we release.
The repository analysis tests the qualitative findings where repositories
make them observable, mainly on spec content and workflows; its sample is
dominated by OpenSpec and Spec Kit (89% of its files). We interviewed both tool makers,
who built and released SDD tools, and tool users. The makers’ accounts
largely match what the gray literature prescribes, so where the two groups
disagree, practice departs from prescription. Section V
discusses what the findings imply for spec
detail, intent preservation, spec–code consistency, and SDD’s benefits
to individuals and teams. This paper makes three contributions:

- •

The first systematic characterization of SDD as practiced, covering
spec content, workflows, benefits, and challenges, combining practitioner
discourse and interviews with repository evidence, and distinguishing what
tool makers prescribe from what tool users do;

- •

SpecMine, a public corpus of 470,795 spec files from 73,030 public GitHub repositories, with files attributed to 18 SDD tools by directory, plus a separate census of 98,574 Kiro artifacts, enriched with recorded commit histories and parsed
document structure; and

- •

Implications for tool builders, practitioners, and researchers.

## II Background and Related Work

Specification before implementation. Software engineering has
long held that a specification should precede and govern
implementation [9, 10, 11, 12].
Requirements engineering has studied what specifications are for and where
they fail [15, 16], and how to make
them precise and checkable [17, 18, 19].
Specifications are expensive to write, go stale as systems evolve, and are
hard to relate to the code that satisfies them [13].
Approaches that bind spec and code include Design by
Contract [20], an earlier Specification-Driven Development
that treated tests and contracts as executable specs [21],
model-driven engineering [5, 14], and
behavior-driven development [5]. Contemporary SDD revives
the practice under new conditions. An AI coding agent consumes natural
language directly, so a spec need no longer be formal, executable, or bound
to a generator, and it can be drafted in minutes.
Whether its benefits materialize, and whether the
difficulties that limited earlier practice recur, has not been examined in
projects using SDD tools.

What SDD proponents prescribe. Tools such
as GitHub Spec Kit [6] and Amazon Kiro [7] prescribe a
sequence of Markdown documents, typically a spec, a plan or design, and a
task list, written before implementation. Their documentation claims that SDD
improves quality, makes outcomes predictable, or speeds up delivery [6, 7, 8]. Appendix C compares what five of these tools prescribe.
Practitioner accounts classify SDD by how long a spec is kept and how
strictly it governs the code [22, 23]. Other work
frames SDD as a discipline for agentic software engineering in
teams [5], extends it to sketch-based
modeling [14], security [24],
control of spec–code drift [25], and autonomous
operation [26], or offers guides for adopting it in
small teams [27]. None of these works studies SDD use
beyond the authors’ own projects.

Empirical evidence on SDD. Evidence for
the claims of SDD proponents is limited [5]. Hill’s study
of 88,052 pull requests [28] operationalizes SDD at the
pull-request level, through indicators such as linked issues, references to
specification or design documents, and structured requirements in PR
descriptions, rather than tool-generated spec files such as
spec.md, so its results are not directly comparable to ours.
Other studies are small: a four-project workflow study [29],
a course study with 14 students [30], and two frameworks
their authors evaluated on their own
systems [24, 26].

## III Research Method

We follow a concurrent triangulation strategy [31]:
we collected and analyzed three sources largely in parallel and use each to
confirm, qualify, or contradict the others. Two sources record what
practitioners say: a thematic analysis of 154 Reddit posts and comments (99
relevant to SDD practice) and semi-structured interviews with 21
practitioners, which together address all four RQs. The third records what
practitioners do: a repository sample of 266 active and popular repositories
drawn from SpecMine (Section III-C), whose files, commit
histories, and pull requests show what specs contain, how they are scoped and
retained, how often they are revised, and who writes and comments on them.
Wherever a qualitative finding makes a claim that is observable in
repositories, we test it against SpecMine: what specs contain and how they
are scoped and retained (RQ1), how they are revised and reviewed (RQ2), and
who writes them (RQ3, Finding 6).
The repository sample does not measure effort, perceptions, or reasons, so the remaining
findings on benefits and all findings on challenges (RQ3 and RQ4) rest on the
qualitative sources alone. The three
analyses were conducted concurrently, with one dependency: a formative pass
over a first batch of Reddit records preceded the interviews and shaped their
protocol (Section III-A). The proper Reddit analysis, which
recoded those records alongside a second batch, then proceeded in parallel
with the interviews and the repository analysis, and its codes were merged with
the interview codes into one codebook (Section III-B). Where
the sources disagree, we report both and interpret the disagreement
(Findings 3 and 4, Section V-B). We also read the documentation of the five dedicated SDD tools in the repository
sample, as it stood when collection ended (Appendix C). We did not code
this documentation. We use it only to check the qualitative and repository
findings against what the tools prescribe.

Trustworthiness. We followed Lincoln and Guba’s criteria for
qualitative research [32]. For credibility, we
triangulated across the three sources, had the first co-lead code the interviews and
the first batch of Reddit records and the second co-lead independently code the second batch,
refined the codebook in their discussion and then in three meetings
with all co-authors, and re-coded all transcripts and Reddit records against
the merged codebook before formulating claims. We tracked saturation as
interviews accrued. For dependability and confirmability, the interview
protocol, the keyword list, and the codebook are in the replication
package, and the findings quote participants and Reddit records so
claims can be traced to their sources. As is common in interpretive thematic
analysis, we did not compute inter-rater
agreement [33] (consequences in
Section VI).

Ethical considerations. Carnegie Mellon University’s Institutional Review
Board approved the study. Interview participants gave verbal consent to
recording, could decline recording, skip questions, or stop at any time, and
were not compensated. Recordings were deleted after transcription, and
transcripts were de-identified by removing employer, product, and project
names; because several participants build publicly known SDD tools, we do
not release transcripts and report demographics only in aggregate, under
pseudonyms (P1–P21). SpecMine is drawn from public repositories: each
record retains its repository’s license, the release keeps public author
logins but drops commit emails and profile fields, and we report results in
aggregate without identifying contributors.

### III-A Reddit Analysis

Reddit hosts active communities around AI coding tools and SDD frameworks in
which practitioners describe their workflows, report problems, and debate the
value of specs, and prior work has used it as a source of practitioner
discourse in SE [34, 35].
We analyze developers’ self-reported experiences in these discussions to
answer the RQs. A formative pass over a first batch of records informed the
interview protocol (Section III-B); the full analysis
ran concurrently with the interviews.

Data collection. We collected posts and comments from Reddit manually
by using its web search interface, across 23 communities in
four groups: SDD frameworks (e.g., r/BMAD_Method,
r/SpecDrivenDevelopment, r/speckit, r/openspec, r/kiroIDE); AI coding agents
(e.g., r/ClaudeCode, r/cursor, r/GithubCopilot, r/codex); AI-assisted
development in general (e.g., r/vibecoding, r/ChatGPTCoding, r/AI_Agents);
and general SE (e.g., r/ExperiencedDevs, r/programming,
r/softwaredevelopment). Within each community, we used 70 search terms
drawn from gray literature on SDD and agentic planning (e.g.,
“spec-driven,” “spec.md,” “PRD,” “task decomposition,”
“CLAUDE.md”) to find relevant posts and comments. We restricted each query to that community,
collected posts and comments dated February 2025 to September 2026, and sorted by Reddit’s
Top ranking, so that records are ordered by engagement within their own
community. This process yielded 1,610 searches. We recorded every result meeting the
criteria below together with the query that surfaced it, and stopped a search
once two consecutive result pages produced nothing new that qualified.
Appendix G gives the records found per community.

Filtering and sampling. We retained records
with at least two upvotes and 100 characters, excluding deleted or removed
content and automated authors, and judged on topic for SDD practice. Records
were deduplicated by permalink, since one record is surfaced by many queries;
we kept the number of distinct queries that surfaced each record as a measure
of how densely it matches the vocabulary of SDD. Two authors searched
independently and reconciled their results in three rounds, keeping at each
round the 30 highest-ranked posts and 30 highest-ranked comments per
community, so that large communities could not dominate, yielding
1,497 records (Appendix G).

Thematic analysis. We analyzed the filtered records in two stages
using inductive, iterative thematic analysis [36]. In the
formative stage, the first co-lead open-coded the 100 highest-ranked
records from the first data collection (62 posts and 38 comments dated
February 2025 to April 2026, 79 of them relevant to SDD practice) into seven
high-level codes (authorship, workflow, evaluation, maintenance, tooling,
benefits, and challenges) and 138 low-level codes that refined them; benefits,
for example, included shipping velocity, reduced cognitive load, engineering
quality, and maintainability. These codes shaped the interview protocol
(Section III-B) but did not reach saturation by
themselves. In the second-coder stage, conducted while the interviews were under
way, the second co-lead independently open-coded the 101 highest-ranked posts,
62 of them relevant to SDD practice,
into codes covering practices, tools, outcomes, and challenges. Because 47
records appeared in both samples, the merged analysis uses the second co-lead’s
coding of those and the formative coding of the other 53 (37 relevant).

The two coders then merged their codes through a
series of discussions: each code was compared with the other set’s codes and
the records it had been applied to, codes describing the same concept
were merged and the others kept, and disagreements were resolved in
discussion. The formative stage contributed 73 codes from its 53 retained
records and the second-coder stage 125, of which 42 were shared, giving a
Reddit codebook of 156 low-level codes under 14 high-level codes over 154
records, 99 of them relevant to SDD practice. We did not code further
because, once merged with the interview codes
(Section III-B), all but 15 Reddit codes also emerged in
the interviews, fewer than 4% of the final codebook. The keyword list and
the merged codebook are in the replication package.

### III-B Semi-Structured Interviews

Protocol. We derived the interview questions from the formative
Reddit analysis: its seven high-level codes shaped the main questions, and
its low-level codes the follow-up probes. The interviewer probed a theme only
once a participant raised it, so the themes reported in
Section IV emerged from the interviews rather than from this
preliminary set. The protocol has 17 main questions in four sections:
background and context, SDD workflows in practice (RQ1–RQ2), benefits (RQ3),
and challenges (RQ4). For participants unfamiliar with the term, the
interviewer defined SDD as “the practice of creating structured,
behavior-oriented documents that you use as context when working with AI
coding agents,” adapted from Böckeler [22]. All authors
reviewed the protocol before the first interview; it is available in the replication package.

Recruitment. We recruited participants by (1) posting a
recruitment call on LinkedIn and in the subreddits of the Reddit corpus; (2)
e-mailing and direct-messaging Reddit users who made substantive
contributions to SDD discussions; and (3) contacting contributors to
open-source projects on GitHub with at least 100 stars whose repositories
contained spec files (Section III-C). We contacted 29
practitioners on LinkedIn, 59 on Reddit, and 35 on GitHub, and received 12
responses to our public announcements. Interested practitioners completed a
screening survey: participants had to be at least 18 years old, fluent in
English, have at least one year of software development experience, have
used AI coding agents, and have used SDD. This process yielded 21 interviews.

We assign each participant an SDD role: tool makers
created an SDD tool and released it publicly, and tool users are all
others, including those who use tools built by others and those who follow
their own workflow with general-purpose agents. We interviewed tool makers
even though their tools are documented in gray literature, because
documentation describes what a tool prescribes but not how its makers apply
it or why; we treat their accounts as the prescribed view against which we
compare tool users’ practice (Section I).
Table I summarizes demographics.

TABLE I: Participant demographics (N = 21).

| Dimension
|

Participants

| SDD role
|

Tool maker (8), tool user (13)

| Years of experience
|

< 10 (6), 10–19 (7), 20–29 (5), \geq 30 (3)

| Primary role
|

Software developer (11), founder, manager, or product
manager (6), architect or consultant (3), researcher (1)

| Current SDD tool
|

OpenSpec or derivative (7), Spec Kit or derivative (3),
Superpowers (3), own tool (3), no dedicated tool (3), Kiro (1), BMAD (1)

Data collection and analysis. The first co-lead conducted all
interviews via Zoom between May and September 2026; they lasted 39–106
minutes (median 55). Zoom transcribed the recordings, the transcripts were
de-identified, gpt-5.4-mini corrected grammar and speech
disfluencies, and the first co-lead checked the corrected transcripts against
the originals. The first co-lead then analyzed the transcripts using
inductive, iterative thematic analysis [36], open coding
segments against the RQs and naming each code high-level code:
low-level code, with the seven formative codes as the starting high-level
codes. The interview analysis ran in parallel to the second-coder
analysis (Section III-A), each by one
author in their own wording, and yielded 412 low-level codes.

Merging Reddit and interview codes. Two
authors merged the interview codes with the Reddit codebook
(Section III-A) by the same procedure: each Reddit code was
compared with the interview codes and merged into one when both described
the same concept or kept as a new code otherwise, with every merge reviewed
and disagreements resolved via discussion. The Reddit
codebook held 156 low-level codes and the interviews 412; after merging, the
codebook held 427 low-level codes under 15 high-level codes
(Appendix I). In three one-hour meetings, all authors
then grouped the merged codes into themes, identified relationships between
them, and formulated the claims reported in Section IV. Once
the codebook stabilized, the first co-lead and the second co-lead re-coded all transcripts and Reddit records against it for consistency, resolving uncertain codes with the other authors. After this re-coding, the 99 Reddit records relevant to SDD practice carry 174 of the 427 codes.

To assess saturation, we tracked the new codes each interview added to the
Reddit codebook, in interview order, and considered
saturation reached once three consecutive interviews added at most
5% new codes [37]. This criterion was met from the
seventh interview onward, and 95% of the codes had emerged by the 18th
interview. Codes on workflows (RQ2) and challenges (RQ4) accrued later than
those on spec content (RQ1) and benefits (RQ3). The codebook is in the replication package.

### III-C Repository Mining

Repositories record the artifacts that the practice described on Reddit and
in interviews produced. We built SpecMine, a corpus of spec files
published on GitHub with their commit histories, the tool that produced each
file, and the pull requests that modified it, and use it to analyze spec
content, workflow traces, and authorship for
RQ1, RQ2, and Finding 6
(details in Appendix B).

Data collection and tool attribution. SDD tools are not
identifiable from repository metadata, so we identified repositories by the
files they contain. Most tools write a file named spec.md or
specs.md, which we used as the search filter. Kiro instead writes
requirements.md, design.md, and tasks.md under
.kiro/specs/, so we searched for that directory separately and
treat Kiro as a distinct census throughout. We queried GitHub’s code-search
and REST APIs in July 2026, and excluded files held in package caches or
vendored dependency trees and files first committed before 2024, which
predate SDD practice. The corpus holds 470,795 specs across 73,030
repositories and 44,521 owners, and 98,574 Kiro artifacts across 12,910
repositories; 99.7% of specs were first committed in 2025 or later and
92% in 2026. Because Kiro’s requirements.md is the artifact that
corresponds to a spec.md elsewhere, we treat its 32,972 requirements documents as specs. Together with the 470,795 spec files, they give 503,767 specs in 85,300 repositories, because 227 repositories appear in both searches.

We attribute each spec to a tool from the directory that tool creates, such
as openspec/ for OpenSpec or .specify/ for Spec Kit. The
patterns identify 18 named tools; a file that matches none records that no
tool marker was found, not that no tool was used. Where a tool’s layout
separates artifacts meant to persist from those treated as transient, the
same patterns assign a lifecycle role. Only OpenSpec does so. It keeps one spec for each capability, its term for a feature or other part of the system, under openspec/specs/. We call these capability specs. It writes each change as change specs under openspec/changes/ and moves them to changes/archive/ when the change is complete. We therefore report roles for OpenSpec only.

Repository sample. A corpus-wide analysis would mix maintained
projects with homework, template clones, and one-off experiments.
We therefore analyze one filtered sample throughout, built with five conjunctive filters
(Table II): attribution to a named tool, so that every analyzed
spec has known provenance; at least ten stars and a recognizable open source
(SPDX) license, to reduce the influence of toy and unredistributable
repositories; public, not archived, and not a fork; and at least ten distinct
commits touching the repository’s specs, to separate sustained SDD
practice from adoption that did not continue (29.9% of named-tool
repositories above the star threshold have at most one spec commit). The
repository sample holds 266 repositories and 36,890 files,
including 13 Kiro repositories with 654 requirements
documents. For each spec we record its commit
history, its lifecycle role where the tool encodes one, and 39 structural
features parsed from its text. We also collect the pull requests (PRs) GitHub associates with each spec commit. Review is observable only for specs that pass through a PR, because some repositories commit specs directly to a branch. A broader crawl of 949 repositories (Appendix B) yields 5,979 PRs from 581 repositories, and 81.2% of these PRs also modify code. Tool adoption,
dated by the first commit touching a spec attributable to a tool, spans
August 2025 to July 2026 and is uneven: twelve of the 18 tools survive the
filters, and OpenSpec (165 adoptions) and Spec Kit (71) account for 85% of the
279 repository–tool adoptions and 89% of the sample’s files
(Figure 1; Figure 8 in
Appendix B adds specs per month). Findings reported
across tools thus rest disproportionately on OpenSpec.

TABLE II: The SpecMine corpus (left) and the repository sample by successive
filter (right; spec files and Kiro requirements documents counted together). Repository counts include 13,749 repositories generated by the caffeine.ai account.

| Corpus
| Count

| Specification files
| 470,795

| repositories / owners
| 73,030 / 44,521

| named SDD tools
| 18

| Kiro artifacts, all kinds
| 98,574

| repositories
| 12,910

| Specification-file commits
| 780,335

| Repositories with a recognized license
| 28,698

| Repository sample
| Repos / files

| All kept specifications
| 85,300 / 503,767

| Attributed to a named tool
| 48,732 / 396,818

| \geq 10 stars
| 1,446 / 50,858

| Public, not archived, not a fork
| 1,444 / 50,836

| Recognized SPDX license
| 1,031 / 42,813

| \geq 10 distinct specification commits
| 266 / 36,890

| Specification commits in the sample
| 13,640

Structure (RQ1). We parse each file’s Markdown at its last
commit, normalize the headings (Appendix E), and count each
once per file.
Files are grouped by tool and, for OpenSpec, by lifecycle role. We label a
section as core to a type when half its files contain it.

Content (RQ1, RQ2). We used an LLM (gemini-2.5-pro, temperature
zero) to judge a stratified sample of 1,000 documents, drawn equally across
the 13 types and weighted by each type’s number of files, on whether a spec states
requirements (what the software must do and when the result is
correct), whether it also states implementation detail (how it is to
be built), and what kind of work it describes, using the purpose and object
labels of Watanabe et al. [38], with multiple labels
allowed. The two definitions come from requirements engineering rather than
from our interviews, so the measure is independent of the account it tests.
The model sees only the document text and must quote verbatim support for
every label (prompts in Appendix F). The 13 types cover every file in the sample except the 83 from Trae,
Claude Code, and Cursor, which had too few files to sample. The estimates
include the 31 documents that the judge marked as not specs. LLM-as-a-Judge validation details are in Appendix B.

Revision (RQ2). We count the distinct commits touching each file,
by document type.

Authorship and review (RQ2, RQ3). We use commit authorship (to spec
files) and inline PR comments as proxies for measuring participation. Authors
are counted per file and per repository and labeled as the repository owner,
one of its three most frequent committers, another contributor,
or absent; comments are the inline PR comments on each spec file.

## IV Study Findings

We organize the findings by research question across the Reddit and interview analyses, and the repository sample
(266 repositories), which adds complementary evidence
on spec content and workflows (RQ1 and RQ2) and on spec authorship
(Finding 6). Quotes are from Reddit records R1–R99 and from interview participants P1–P21. Each finding header lists the sources that support the finding as R for Reddit, I for interviews, and S for the repository sample. Comparisons between tool
makers and tool users draw only on the interviews, because the Reddit data does not reveal whether authors build SDD tools.
Appendix J lists the participants who support each claim in the findings,
Appendix H summarizes shared practices, and
Section V considers the implications.

### IV-A RQ1: What Practitioners Include in Spec Files

Finding 1: Practitioners agree that a spec must capture what
to build; most tool users also include how to build it, especially when the
task is complex or requires knowledge the agent lacks. In public repositories,
most specs include implementation detail, under sections their tool supplies. [I, S]

Participants distinguished what to build from how to build it
(Table III). The what states the purpose of a spec change
and the system behavior the change should produce. We include verification-related information, such as acceptance criteria, as part of what because most
participants described this information as the conditions for accepting the resulting system behavior after the spec is implemented. The how ranges from architecture and design to tasks and
code-level details such as data structures and library versions.

TABLE III: Taxonomy of what and how content in spec files.

|
| Content type
| Description (examples from participants)

| What
| Goals and intent
| Problem statement, purpose, and
rationale of a change

|
| Requirements
| User stories, user journeys, and use cases with flows
and conditions

|
| Acceptance
| Acceptance criteria, edge cases, failure scenarios, and
how to verify the result

|
| Constraints
| Non-functional requirements, guardrails (“no
shortcuts”), out-of-scope items

|
| Context
| Business context and stakeholder needs

| How
| Design level
| Architecture, components, interfaces, APIs,
design decisions and trade-offs

|
| Plan level
| Task breakdown and sequencing, technology choices,
database tables, APIs

|
| Code level
| Implementation approach, classes, data structures,
algorithms, library versions

|
| Cross-cutting
| Coding conventions, domain knowledge, reference docs
for unfamiliar libraries

Tool users put the how into specs.
Most tool users routinely included
implementation-level content in the spec irrespective of the task; other users included such content depending on how much they trust the agent to accurately perform complex tasks. They added detail as tasks grew more complex or exceeded
what they believed the agent could do: P10’s team specifies “the how if we
believe it’s in a place where AI has very low capability of doing it.” They
also added knowledge the agent could not infer, such as internal APIs
and integrations, domain rules, and team conventions: P16’s design documents
include API error codes and OpenAPI definitions “so that it understands
better how the integration goes.”

Tool makers keep the how out of specs. Most tool makers spoke about focusing specs on the “what” by “defer[ring]
implementation for as long as you can” (P2) and by excluding or separating the “how”
into design and task documents, which P9 described as the “top-level separation” that SDD tools share. A few tool makers also included implementation detail in their specs (P13, P21). Most tool makers kept the structure of specs
consistent through templates, but some tool makers held that structure should vary, for example by keeping only
the problem definition fixed (P1) or by letting users remove template sections (P20).

While nearly all specs in the repository sample that we analyzed using LLM-as-a-Judge include requirements, most spec files (77.6%) contain implementation
detail, including 58.2% wherein that material
occupies a section or more (Figure 2). We found that 75% of such spec files
name classes, functions, file paths, data structures or library versions, and
71% describe components, interfaces or data models. Tool makers describe
keeping implementation detail
out, and the tools they build expect separate files for spec, design and tasks (Appendix C). OpenSpec and Spec Kit also tell users explicitly to keep implementation detail out of the spec. This expectation contrasts with what we observed in most repositories.
The sections in committed specs largely match each tool’s template: 81% of OpenSpec capability specs head requirements, 83% of its change specs head added requirements, and 87% of Conductor files head acceptance criteria (Figure 3; Appendix D).

Fig. 2: Share of specs describing implementation
detail categorized by tool; corpus size at right. Scale is how much of
a document that detail occupies: incidental a line or two in
passing, substantial a section or several statements but not the bulk, dominant most of the document.

Fig. 3: Sections heading a majority of files in more than one document type.

### IV-B RQ2: How Practitioners Work with Specs

Practices common to nearly all participants are summarized in
Appendix H: agents drafted specs while
participants supplied the intent and reviewed the result, specs were refined
iteratively, and code was verified mainly through tests that agents wrote.
Appendix H also describes the three types of workflow that participants
followed, which differ by where a human checks the agent’s work. Below we report
where participants differed or practice departed from what tools prescribe.

Finding 2: Tool users mostly decide to use SDD by task size
and write specs mainly for new features. [R, I, S]

Most practitioners used SDD selectively, and only a few used it for every
task. They commonly skipped SDD for small tasks, bugs, and one-off scripts:
“If you’re using [an SDD framework] for smaller changes, you’re going to
have a bad time. It’s too verbose and produces too much overhead and
documentation” (R33). Among interview participants, tool users who described
how they decide mostly did so by task size or complexity, using SDD
for large features. Urgency also overrode the workflow: for a production
hotfix, “there is no time for spec-driven development and the whole flow”
(P4). Participants fixed bugs by prompting the agent directly and skipped SDD
for non-production work, such as one-off scripts and prototypes. Some tool
makers and some tool users decided to use SDD depending on risk or
uncertainty associated with the task: P20 mentioned that the cost of failure determines how rigorous the spec must be. These participants advocated for SDD when the stakes associated with the task were high and the underlying intent was clear.

The preference for specifying new features also appears in the repository
sample. We estimate that 82.0% of specs describe new features, weighting each document type by
its number of files (Figure 4), consistent with the qualitative findings (Appendix D).

Fig. 4: Purpose and object labels of 1,000 judged specs, following Watanabe et
al. [38]; a spec may carry several labels. Left: shares weighted by each
document type’s number of files. Right: shares within each type.

Finding 3: Practitioners differ in how closely they read
specs, and most verify code mainly through agent-written tests. [R, I, S]

Spec review. Most tool users read specs only partially or
delegated their review to other agents, through adversarial review by other
models, prompting an LLM to find gaps, or asking an AI to check whether
concerns were addressed. On the other hand, some tool makers and a few tool users reviewed every spec in full detail. We observed that participants who reviewed specs in full typically worked in organizations where spec review was a team activity that involved coordination among product managers, senior engineers, and tech leads. Consequently, the differences in the extent of spec review may reflect the organizational setting as much as their individual roles as tool makers or users.

The interviewees situated spec review by multiple people into organizational
workflows. In the repository sample, the visible record centered on
individual authors and automated comments. We observed that 98.3% of spec files with a recorded
history have a single author, and 68.5% of inline comments on specs were
written by bots. These patterns show limited recorded human participation, but
not how closely people read specs or whether review happens elsewhere
(Appendix D; Section VI).

Code verification. Nearly all participants verified code through
agent-written tests, mostly end-to-end or acceptance tests. Only some participants also reviewed the resulting code by hand (Appendix H). Many
found verification difficult or impossible: “none of those tests are written
by hand” (P3), and “there’s no way to, like, hold an AI accountable”
(P18). Participant P14 called this “verification debt.” Reddit posts likewise
urged checking agents’ claims: “Stop trusting what the agent says, verify it
with code” (R85).

Finding 4: Practitioners differ in how they retain specs.
In public repositories, most spec files have a single recorded commit, and archived change records predominate in OpenSpec. [R, I, S]

Participants describe one of the following three practices toward spec maintenance: (1)
Some maintained a living spec, retained and updated as the system changed.
(2) Some kept specs in an accumulated change record, committing a new spec to the record for
each change while retaining earlier specs. (3) A few discarded specs after implementation and kept a
design record in an issue tracker, in folder
documentation, or in acceptance tests. Tool users were divided across the
three practices, whereas most tool makers kept living specs. Reddit discussions
showed a similar divide, and some posts argue for discarding specs because
“every SDD framework gets the same complaint: spec rot” (R96). The tools also prescribe different practices. OpenSpec keeps both a living spec and an accumulated change record, Kiro keeps a living spec for each feature, and Spec Kit documented the choice only in June 2026 (Appendix C).

The distinction between living specs and accumulated records helps interpret
the files retained in the repository sample. 81.5% of spec files have a single
recorded commit, and the share varies with where a tool files a spec
(Figure 5; Appendix D). OpenSpec is the only tool whose
layout separates capability specs from archived changes,
and its repositories keep both. Archived changes outnumber capability specs
about three to one (19,067 vs. 6,644), because a project records each
change as a new file while revising the one capability spec it keeps.

Fig. 5: Recorded commits per spec file at its current path, by document type.

Finding 5: Practitioners customize their workflows and
what specs cover. [R, I, S]

Almost no participant used an SDD tool as published. Tool users extend
existing tools by adding their own skills and workflow layers, encoding
project conventions in configuration files such as
Kiro’s steering files, or by adding their corporate framework on top. Workflows were customized to fit their organization’s standards (“shared plugins inside my
organization’s GitHub,” P4) or their personal work style, and they
generally preferred lightweight, customizable tools. Tool makers instead built their
own tools because existing tools
did not fit their approach (“I tried it and I hated it, so I forked it,”
P11). “Building one’s own SDD tool” was also the most frequent code that we assigned to
Reddit posts.

Customizations based on the scope of individual specs. We use feature for a part of the system’s behavior and change request (or change) for a unit of work, which can modify several features. Some participants’ views regarding the scope of an individual spec file differ from the scope adopted by the two most widely used tools for SDD, namely OpenSpec and Spec Kit. Both tools start a new spec for each change request. Spec Kit creates a directory for each change request, which it calls a numbered feature. OpenSpec users write change specs for each change, which may modify several features, and the tool later merges them into the capability specs. Spec Kit leaves to the team whether a spec stays in an accumulated change record or is updated as a living spec. Tool users
who kept to these tools scoped their specs to change requests (“we make, like, three
or four files per feature,” P10). On the other hand, some participants who built their own
workflows, tool makers and some tool users, believed that a spec file should be scoped to features and not individual change requests and be updated as the system changes (P2, P3, P6).
For several participants, how a tool records intent was a reason to customize: Participant P6 kept use cases as “the source of truth,” unlike workflows
that “archive or delete the specs”, P14 moved the description of the system into a document in every folder
because specs “are often likely to get out of date,” and P12 kept
system-level design documents alongside specs.

In the repository sample, we conjecture that how a project organizes its spec files indicates whether the specs are scoped to change requests or the system’s features. Our hypothesis is that a project that keeps one spec per feature should hold a few
long documents and one that writes a spec for each change request should hold many
short ones. Across 14,599 specs in 257 repositories, excluding OpenSpec’s accumulating change records and its 135 files that match no lifecycle role, a repository holds a median of 19 specs of 673
words each (Figure 6). The change-scoped spec that the most widely
used tools produce thus appears to be the common case in public repositories,
consistent with the interviews, although the proxy cannot separate a system
with many features from one with many changes
(Appendix D).

Fig. 6: Specs per repository and spec length on log axes, as a
proxy for spec scope.

### IV-C RQ3: Benefits of SDD

Finding 6: Some participants reported improved shared understanding when specs passed between developers and other roles. [I]

Collaboration benefits came from the few organizations where
specs pass between developers and team members employed in roles besides software development. A product owner told P6, “Now I
see what my developers are doing;” for P10’s team, “A lot of communication
has been offloaded to the spec itself;” and P16’s team depended less on
product managers, architects, and scrum masters as a consequence of adopting SDD. In developer-only teams, the benefit was modest:
specs became one more artifact to read during review, and some
saw little change (“Not a ton,” P14). For solo developers, collaboration was with
the agent: “Between me and the other humans, no. Between me and the coding
agents, yes” (P17). Tool makers mostly described collaboration as one purpose
of specs, not a change that they had observed.

In the repository sample, repository owners and the three most frequent committers in each repository account for 90% of the 13,640 spec commits. Recorded authorship is therefore concentrated. Commit records do not show the roles of the people who read or discuss a spec, however, so they cannot show how common the cross-role benefit is in open source (Appendix D).

Finding 7: Most practitioners found that specs made agent
work more reliable, although they could not separate this benefit from
improvements in models. [R, I]

Most participants described specs making agent work more reliable. Tool users
described it in terms of what the agent produces: better code with less
debugging and rework, and larger or longer tasks completed with less
supervision. Tool makers described what specs give the agent, such as
persistent context, so that the agent does not start “from zero every time”
(P9), or orientation in a large codebase. A few did not report the benefit:
P18 found that “direct prompting, I think, is way better” than detailed
plans. Participants could not separate the benefit from concurrent
improvements in models; P8 concluded that “this has largely to do with
models becoming so much better.” Reddit discussions added more skepticism
than the interviews. After using SDD for months, one team concluded: “We
couldn’t prove it improved the code” (R41); other posts found no clear gain
over direct prompting.

Finding 8: Drafting a spec with an agent helped some
practitioners clarify their intent, which kept developing as they built. [R, I]

Because agents drafted most specs (Appendix H), clarifying
intent happened in conversation with
the agent. The agent asked questions and produced a draft, and the
participant read and corrected it. Some participants found that this process
made their intent clearer: the “Act of authoring a specification clarifies
the objective even to yourself” (P9). Reading the agent’s draft also showed
how the agent had understood them and what they had not yet decided:
P11 reads the spec asking “is that what I want?”, and P17 has “a
productive conversation with them about what we’re trying to achieve by
forcing them to write a spec which I read.” Intent did not become fully
clear before implementation. Participants refined specs over several
iterations and as implementation showed what was needed, and when they had
only a vague idea, some prototyped first: “the more you create, the better
you’ll become at knowing what you want to create” (P2). A few found
articulating intent a burden: “considering those considerations in your mind
is not enough” (P10). On Reddit, practitioners likewise valued the agent’s questions, as in a
workflow that “asks good clarification questions” (R89).

### IV-D RQ4: Challenges of SDD

Finding 9: SDD shifts token cost, time, and cognitive load
from implementation to planning. [R, I]

Most participants discussed token cost, time, or cognitive load, and many
described a trade-off: SDD spends more on planning in exchange for less
rework and review later.

- •

Tokens. One team comparing SDD with direct prompting found
that “the spec-driven runs typically consume two to three times as many
tokens and take about twice as long” (R41). Most tool users raised token costs, and the cost specific to SDD lay in
planning: “80% of tokens are being used to make a plan, that is not okay”
(P3). Reported savings were rework avoided, not a smaller bill (P13).
Those paying for tokens themselves were most concerned.

- •

Time. Time moved from implementation to specification:
“Implementing the actual code is the easiest part right now” (P10).
Participants credited faster delivery to AI rather than SDD, and
some doubted it because verifying code “requires the same
number of hours” (P14).

- •

Cognitive load. Several tool users reported more load: long
agent-written specs were hard to read and human attention was the
bottleneck (P3). Some tool makers reported less, since reviewing a
concise spec replaced code review, which P20 found “cognitively
expensive.”

Finding 10: Agents departed from specs during implementation and specs
went stale as code changed; practitioners fixed whichever they blamed, their
instructions or their specs. [R, I]

Most participants reported that code and spec diverged, in two ways. In
implementation drift, reported mostly by tool users, the agent departs
from the spec while implementing it: it “just goes off the rails and starts
doing all kinds of stuff that I didn’t ask it to do” (P5). In spec
decay, the spec goes stale as the code changes: “the code part will be
mutated, and the spec will be left alone” (P2). If a spec says a
session expires after 30 minutes and the agent implements 60, that is
implementation drift; if a later change sets 60 as intended and the spec
still says 30, that is spec decay. Spec decay affects
living specs, mainly when changes alter behavior that other specs
describe, since a small change “might be related to 10 other features”
(P10). Reddit posters who saw implementation drift blamed their
own instructions or the model. They responded to drift by making implicit
conventions explicit in instruction files. Participants who saw spec decay blamed incomplete or unlinked specs, and they
responded by limiting their specs or by binding specs together. Checks
such as scheduled agent reviews or end-to-end tests in continuous integration
can show that code and spec disagree, but not which is wrong.

Finding 11: The effort of evaluation grows with the system
and outgrows human ability to review. [R, I]

Evaluation concerned three objects: the spec, whose correctness
participants found hard to judge; the code, which left verification debt (Finding 3); and
the consistency between spec and code, which required the checks in
Finding 10. The volume of all three outgrew human ability to review. As a project grew,
“the documentation drifts, context balloons, and token costs climb” (R55),
and agents produce “a thousand lines of changes in one operation, I’m not
reading it” (P11). In existing systems, a spec can become larger than the
code, and features that spanned several specs encountered bugs during implementation, unless
their order and dependencies were managed.

Finding 12: Participants who introduced SDD to their teams as individuals often met inertia. [I]

Participants who work in teams and organizational settings raised inertia, which we define as the tendency to resist a change in their existing SE workflows, as a barrier to the adoption of SDD. However, inertia was not raised as a barrier by participants who were solo-developers or those who practiced SDD alone. We observed that individual adoption can arise before the team adopts SDD: “For me, it was successful, because I enjoyed it,”
but “you need the whole team to switch” (P21). Most participants who reported inertia had introduced SDD to their team themselves. Some participants worked in organizations that adopted SDD as a process, by piloting it for a sprint, mandating it, or fitting a tool into an existing process. Inertia also appeared in these settings, so our data do not show that adopting SDD as a process avoids it. P12, whose team already followed a formal requirements specification process before implementation, did not report inertia. Tool makers and tool users described the inertia differently. Tool users named concrete barriers: setting up environments, working from the
command line, and anxiety about agents taking over parts of the job. Tool
makers described that a successful adoption of SDD requires a cultural shift in how team members collaborate with one another, which organizations mistake for a
tooling choice (P9). A lack of
evidence reinforced the inertia: P6 wanted research to convince customers “because people don’t believe experience.”

## V Discussion and Implications

We discuss four themes that cut across the research questions: how much a
spec should say (Findings 1, 2, and 5), how intent is preserved as a system
evolves (Findings 4 and 5), how specs and code are kept consistent
(Findings 3, 10, and 11), and what SDD does for individuals and for teams
(Findings 6–9 and 12), each with implications for tool builders,
practitioners, and researchers. The interpretations rest on associations
across participants and repositories; our data do not establish their
direction, and the recommendations should be read with that limit in mind.

### V-A How Much a Spec Should Say

Consistent with the requirements engineering literature, tool makers keep what to
build in the spec and how to build it in a design or plan. Most tool
users put the how in the spec, as do 77.6% of the specs we judged
from the repository sample (Finding 1). Three explanations fit our data. (1)
Participants added implementation detail where they judged the agent incapable (P10) and where
agents lacked context that could not be inferred, such as internal APIs and domain rules
(P16). Implementation detail added because the agent performed poorly on a task may shrink as models improve. (2) Separation
may be unrealistic: requirements and architecture develop together rather
than in sequence [16], and participant intent continues
developing as software is built (Finding 8), so a spec written before design may be
unable to separate the what and how. (3) The tool
decides where the detail is located, since the share of specs with implementation
sections varies widely by tool (Finding 1).

Including how in a spec also has a cost that no participant mentioned. We found that 75% of the specs with implementation detail include named classes, functions or library versions, which change under
refactoring while the intended behavior does not. Thus, a spec that specifies
more implementation detail decays sooner (Finding 10). Participants added detail for complex tasks and skipped SDD for simple
tasks (Finding 2), so changes judged simple when they were made contained the least detail, although even a small change can affect many features (P10).
Each participant set their own threshold, no one described a team-level rule
for what warrants a spec, and a hotfix made without time for SDD
changes behavior without a spec (P4). Sparse or missing
specs for such changes may add to what Storey calls intent
debt [39].

Implications. Tool builders should separate the parts of a spec by expected longevity: keep what-level content in a living spec,
mark implementation sections as scoped to the change, and make implementation sections optional
in templates. Practitioners should keep stable team knowledge, such as
conventions and internal APIs, in shared instruction files, as several
participants did in response to drift (Finding 10), record the rationale
behind consequential how
choices [40, 41], and agree as a team on
what warrants a spec, instead of leaving these decisions to each developer. Future research
should study how varying the amount of implementation detail in spec files impacts intent capture and later maintenance effort across model versions—keeping the task, model, and acceptance criteria fixed. Coding agents can also update project documentation and memory files such as CLAUDE.md as part of a change, so future research should examine whether specs replace, complement, or duplicate these artifacts.

### V-B Preserving Intent as Systems Evolve

Recording design intent while building software serves two purposes:
(1) it describes what the system is currently meant to do; and
(2) it explains why the implementation decisions were made [40, 41].
Parnas and Clements argue that design documentation should present
the system as if it had been designed rationally and kept current,
while still recording the alternatives considered and why they were
rejected [40].
Most of the participants we interviewed mentioned that preserving
design intent in spec files is a key benefit of SDD (Finding 8)
and highlighted two primary ways of maintaining specs over time:
as a living spec and as an accumulated change record (Finding 4).
These approaches serve different purposes.
A living spec describes the current intended behavior of the system,
whereas an accumulated change record preserves how the design evolved
over time. The former is closer to rational design documentation,
while the latter is closer to the actual project history.

Current tools for SDD differ in how they maintain these records.
OpenSpec keeps both the living spec and the accumulated change record
as separate files in the working tree. Kiro updates one spec per feature as
requirements change, so it keeps a living spec and leaves the accumulated
change record to version control. Spec Kit leaves the choice between the two to the team. However, recovering design history from version
control can be lossy when files are renamed or commits are squashed
(Section VI).
Prior research in human-computer interaction has established that an artifact’s
design features influence which actions users perceive and can
readily enact, even when the artifact supports a broader range of
actions [42].
Similarly, how specs are maintained in repositories may influence
whether developers consult the current design or revisit earlier
decisions. Keeping accumulated change records in the working tree
makes design history more accessible, but also introduces a tradeoff
for AI coding agents, whose context typically holds only files in
the working tree. As archived records grow with every change,
agents may encounter outdated intent that is no longer relevant
to the current implementation (R55).
Keeping change records in version control avoids introducing
historical information into the working tree, but makes design
history less accessible, particularly because reviewing prior
commits is not common practice among developers.

A further limitation concerns the information preserved in these
records. Existing tools and practices cannot recover design
rationale that was never documented. Moreover, most archived
change records are agent-drafted descriptions of what changed,
rather than explanations of why the change was made. Consequently,
preserving a history of changes does not necessarily preserve the
reasoning behind design decisions.

Implications.
Tool builders should distinguish between maintaining current design
intent and preserving design history. Living specs should remain
up to date and readily accessible to coding agents, while accumulated
change records should remain available for developers to inspect
when investigating earlier decisions. Tool designs should balance
the accessibility of design history against the risk
of exposing agents to outdated intent.
Furthermore, tools should also encourage developers
to document the reasons behind significant changes.
For practitioners, maintaining useful design documentation requires
updating living specs as the system evolves and recording the
rationale behind important design decisions, rather than relying
solely on automatically generated change descriptions.
Future research should investigate how different approaches to
storing and presenting design history affect developers’ ability
to recover earlier decisions and agents’ ability to use current
design intent without being distracted by outdated information.

### V-C Keeping Specs and Code Consistent

A living spec is useful only while spec and code agree, and participants reported
two ways they diverge: the agent departs from the spec while implementing it,
and the spec goes stale as later changes alter the code (Finding 10). The tools
in our repository sample address implementation drift. For example, OpenSpec merges the specs of a change into the capability specs before archiving
the change and provides a verify command that checks the implementation against the change, Kiro
gave one participant requirements traceability, and two tool makers bound
specs to code through hashed contracts (P2) or a curating agent (P11). Our study did not establish whether any of these tools checks that specs and code still agree after the implementation is complete. Participants who wanted
to detect later decay built their own checks (Finding 10), which were costly
and, when agents ran them, unreliable, as when one verify command worked about half the time (P20).

We doubt that current approaches scale, for three reasons. First, spec decay
can possibly affect the specs other than the spec being implemented, and finding these other specs is a traceability problem [13] compounded by SDD that produces more specs faster. Second, the spec corpus grows like a codebase (Finding 11), and a check that compares natural-language specs against code must interpret both spec and code. An agent may find that the code is consistent with an ambiguous requirement because the ambiguity admits multiple implementations. Third, inconsistencies between specs and implementation may produce few observable signals. For example, an agent modifying a feature may introduce behavior that satisfies the immediate task and passes its associated tests but violates a constraint documented in an earlier spec. Such inconsistencies may remain undetected despite running tests because tests typically verify specific expected behaviors rather than all the goals, constraints, and rationale captured in specs. Furthermore, even consistency checks may only identify disagreements between specs and code and not determine which of the two should change, leaving the decision to a person. This reflects Bainbridge’s irony of automation: humans remain responsible for monitoring work in which they are increasingly less involved [43].

The human reviewer must also read the spec, yet most tool users read specs partially or delegated review to agents (Finding 3). Partial reading is partly what SDD intends, since parts of a spec carry different weight (P20): the problem statement, key decisions, and acceptance criteria state intent, while the rest is agent context. Most participants who set or checked acceptance criteria, or reviewed the agent’s tests, did not raise verification as a challenge. We cannot show these practices prevented defects, but the association suggests that human effort may be better spent on setting acceptance criteria that define correct behavior than on inspecting code line by line. Partial reading is also a risk: when one agent writes the spec, the code, and the tests, one misunderstanding can propagate to all three, so some participants insisted that an agent must not review its own implementation (P21). Delegating spec review to an agent removes the one point where a person decides what the system should do. Over-reliance on AI falls when a person must act before accepting its output [44] and reading the spec is that act in SDD.

Implications.
To reduce implementation drift, tools should turn acceptance criteria into tests the agent must pass and link spec clauses to tests and code for traceability. To reduce spec decay, tools should detect code changes linked to specs, archived specs, or changes made without specs, then draft updates from tickets, prompts, and diffs for human confirmation. Tools should also separate specification, implementation, and review contexts, present what-level sections first, and show acceptance-criteria revisions as diffs. Practitioners should write or approve acceptance criteria even when agents produce the rest. Future research should measure drift in SpecMine by examining pull requests that modify both specs and code and OpenSpec records that identify modified capabilities. It should also compare human-written, human-reviewed, and unreviewed agent-generated acceptance criteria based on the defects their tests miss.

### V-D Benefits for Individuals and Teams

Most participants reported more reliable agent work after specs, but they could not
separate that benefit from model improvement (Finding 7). A team that
measured SDD could not show that SDD improved the code (R41). One explanation
consistent with our data is that the benefit relative to vibe coding comes
less from the agent having a spec than from the developer having articulated
goals before delegation (Finding 8). SDD would then work as cognitive forcing [44], and the same benefit should appear with any
practice that leads a developer to plan before acting, including plan
modes present in AI coding agents like Cursor and Claude Code. Participants valued when agents asked clarifying questions (Finding 8), yet no participant described tooling that presents design alternatives or records rejected designs.

Tool makers emphasized collaboration as a purpose of specs more frequently than tool users reported using specs for collaboration. Some participants reported increased shared understanding when specs passed between developers and other roles (Finding 6). Accountability and trust from shared specs also depend on teammates reading specs and agents following them, which may be difficult given partial reading and drift (Findings 3 and 10). The work and benefits also fall on different people [45]. The author writes the spec, while later teammates or agents receive the benefit. This may explain why individuals persisted with SDD while their teams resisted it, because the extra work is visible and the shared benefit is not. Participants who introduced SDD to their teams as individuals often met inertia (Finding 12), consistent with diffusion research on innovations whose relative advantage is hard to observe [46]. Individual success was invisible to the team (P21), and others discounted experience as evidence (P6). Organizations that adopted SDD as a process piloted tools for a sprint or integrated them into existing processes. Whoever pays for tokens bears the planning cost, while later maintainers gain from avoided re-work (Finding 9).

Implications. If articulating goals produces individual
benefit, then tool builders should support drafting these goals. The
agent should elicit design alternatives and trade-offs by default and retain context behind
the rejected designs, which comprises the otherwise undocumented rationale (see
Section V-B). Organizations
should adopt SDD as a process by introducing roles expected to read specs,
piloting SDD within existing processes, and evaluating communication
across roles alongside delivery time, review effort, token cost, and rework. Future research should test the
articulation explanation by comparing a spec written and provided to the agent,
a spec written and withheld, and no spec, on the same tasks across model
versions, and follow teams over time to see which handoffs specs improve and
whether benefits persist. We release SpecMine to support this aim.

## VI Threats to Validity

### VI-A Internal Validity

We identify associations, not causal effects. Tool makers and tool users
differ in experience, roles, and organizational settings, and these
differences may shape their SDD practices. Reported improvements also
coincided with improvements in model capability, so we cannot attribute them
to SDD alone. We therefore treat explanations of benefits and difficulties as
interpretations of practitioner accounts.

Our judgment as researchers may have influenced the interviews and the
coding. Each source was first coded by one author, and we did not measure
inter-rater agreement (Section III-B). Merging the
codebooks in discussion among all authors and re-coding all data against the
merged codebook reduces this influence but does not remove it. The
interviewer did not introduce a theme before a participant raised it. We
checked the LLM-corrected transcripts against the originals, but this check
cannot rule out every change in meaning.

### VI-B Construct Validity

Reddit discussions and interviews capture reported experiences, which may
differ from actual practice. The repository sample does not measure benefits,
effort, or perceived challenges, so the three sources can be compared only on
claims that repositories make observable. The sources also differ in
population. Interviewees are practitioners engaged enough with SDD to
volunteer, and the repository sample holds public, popular, OpenSpec-heavy
repositories. Agreement between the sources therefore corroborates a finding,
but a disagreement may reflect a difference in either practice or population.
Shares of files are not shares of practitioners, and a single repository may
hold many archived changes alongside a few living specs.

The repository measures capture the findings only indirectly. Scope is
identifiable only where a tool’s layout encodes it, as OpenSpec’s separate folders for capability specs and change records do. Headings show how specs
are structured, not what they say or how good they are. The content and
purpose labels come from an LLM and may be wrong. Review is visible only as
inline comments on GitHub, so a spec with one author or few comments may
still have been discussed elsewhere.

Commit counts understate revision. The histories we retrieved do not follow
renames, so a file moved to a new path loses the commits made before the
move. OpenSpec’s archive step moves every completed change in this way.
Squashed or rebased commits also merge several edits into one. Conversely, a
recorded revision may only fix a typo. Commit counts therefore cannot show
spec decay, which would require checking whether the behavior a spec
describes changed while the spec did not.

### VI-C External Validity

We recruited interview participants through professional networks, online
communities, and projects that use specs, so they are likely more engaged
with SDD than practitioners generally. Their accounts show which practices
exist but not how common the practices are. Our choice of Reddit communities,
keywords, and popular records may favor visible experiences over less common
perspectives. Our Reddit sample is purposive rather than exhaustive. Reddit’s search
ranking is undocumented and favors recent and highly engaged content, so we
cannot quantify what it did not surface, and we report no community totals
because the interface exposes none. Deleted and removed content is invisible
to search, and a record no query surfaced is absent without trace.

SpecMine covers public GitHub files that code search can find. Deleted specs
are absent, which particularly limits comparison with the temporary specs
that interviewees described. The repository sample further selects
repositories by popularity, license, spec activity, and recognized tool
layout. Its results may not represent private projects, brief experiments,
or other layouts. Comparisons between capability specs and archived changes
rely on OpenSpec, which accounts for 78.4% of the sample, and may not extend
to other tools.

Document types also differ sharply in how many repositories they draw on.
OpenSpec’s three roles and Spec Kit’s numbered features each span 67 to 155
repositories. In contrast, six of the 13 types take at least half their files
from one repository. For OpenCode, Codex, and Spec Kit’s .specify/
scaffold, that single repository supplies more than 95% of the files, and
two of these concentrated types come from the tool vendor’s own repository.
Results for those types describe how one or two projects apply a template,
not a practice observed across many projects.

The study covers an early period of SDD adoption. Interviews took place in
2026, and the repository histories span less than a year of adoption. Tools,
models, and organizational practices changed during the study, so the
findings characterize this period.

## VII Conclusion and Future Work

Spec-driven development has spread quickly, but evidence about how it is
practiced comes mostly from the vendors who promote it. Through an
analysis of Reddit discussions, interviews with 21 practitioners, and 266
active and popular repositories in SpecMine, a corpus of
470,795 spec files that we release, we characterized spec content, workflows, benefits, and challenges.
Tool documentation promises better quality, less agent drift, and higher
productivity. Participants reported more reliable agent work but could not
separate this benefit from model improvements (Finding 7), agents still
departed from specs (Finding 10), and SDD shifted cost to planning rather than
removing it (Finding 9). The difficulties that limited earlier
spec-first practice also persist: specs cost effort to write, go stale
as code changes, and remain hard to trace to the code that satisfies them. Practitioners used specs selectively and differed in
how they maintained them, relied on custom checks to detect divergence after
implementation, and reported collaboration benefits mainly where a team adopted
SDD together. Future work should examine how practitioners identify necessary
spec updates, whether human involvement in acceptance criteria improves
verification, and how the benefits of SDD change as models improve and teams
adopt it. We release SpecMine to support this work.

## VIII Data Availability

A replication package is available at https://github.com/shyamagarwal13/spec-paper-replication-package.

## IX Acknowledgments

This work was supported in part by NSF Award #2217572, CMU S3D Presidential Fellowship, and Google research gift.
