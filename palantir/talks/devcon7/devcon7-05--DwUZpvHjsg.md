---
event: devcon7
index: 5
video_id: -DwUZpvHjsg
title: Fine-Tuning x McCarthy for Improved Cost Certainty | DevCon 7
url: https://www.youtube.com/watch?v=-DwUZpvHjsg
duration: 9:22
session_type: code-in-prod
speakers:
  - name: Vova Koval
    role: Software engineer at Palantir, compute infrastructure for Sovereign AI
  - name: Leo Deuker
    role: AI engineer at McCarthy Building Companies
products: [Foundry, Model Studio, Ontology, AIP Evals, AIP, Regional GPU Hubs, LoRA, SFT, Apollo, Rubix, Multimodal Data Plane (MMDP)]
organizations: [McCarthy Building Companies, Palantir]
summary: McCarthy Building Companies and Palantir describe fine-tuning a small open-weight model in Foundry's Model Studio to flag RFIs that may require a change order. About 110,000 historical RFIs labeled for cost impact were refined using ontology links to change orders, then used for supervised fine-tuning on a GPU hub. The tuned four-billion-parameter model reached about 73% balanced accuracy, beating a frontier model baseline at a fraction of the cost and with 20% as many false alerts.
keywords: [fine-tuning, mccarthy, change orders, rfi, model studio, gpu hub, lora, supervised fine-tuning, aip evals, balanced accuracy, sovereignty, ontology, construction]
source: palantir/raw/talks/devcon6-7/transcripts/devcon7-05--DwUZpvHjsg.md
corrections: 7
transcript_source: gemini-video
writer_model: unknown
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Fine-Tuning x McCarthy for Improved Cost Certainty | DevCon 7

## TL;DR
- McCarthy is a fully employee-owned general contractor with 160 years of experience; the use case is alerting cost managers to RFIs that may require a formal change order.
- About 110,000 historical RFIs were labeled by project engineers for cost impact, but reviewers over-marked items as cost-impactful, so ontology links between RFIs and change orders were used to refine the labels.
- Data was split 70/15/15 into training, validation and locked test sets, and AIP Evals measured balanced accuracy and F1.
- Training ran on a new GPU hub (McCarthy was early access partner) built on Apollo and Rubix, producing a LoRA adapter.
- A tuned four-billion-parameter model reached about 73% balanced accuracy and produced only 20% as many false alerts as the frontier baseline, at a fraction of the cost.

## Outline
1. [00:00-00:40] Introductions and plan
2. [00:40-01:48] McCarthy and the change order workflow
3. [01:48-02:41] Sovereignty and the model layer
4. [02:41-04:10] Why fine-tune and the data
5. [04:10-05:32] GPU hub infrastructure
6. [05:32-06:22] Dataset preparation and evals
7. [06:22-07:31] Running the experiments
8. [07:31-08:21] Results
9. [08:21-09:22] Lessons and next steps

## Transcript

### [00:00-00:40] Introductions and plan
[00:00] **Vova:** Hi, everyone. I'm Vova Koval, a software engineer working at Palantir on compute infrastructure for Sovereign AI.

[00:08] **Leo:** And I'm Leo Deuker, an AI engineer at McCarthy Building Companies. I'm excited to share what we've been working on.

[00:13] **Vova:** McCarthy's project engineers and Palantir's forward-deployed engineering team have been working on fine-tuning in Foundry's Model Studio. Leo will start with the change order management workflow and introduce the data and the evaluations behind the experiment. I'll come back to explain the infrastructure powering it all. And then Leo will show you some exciting results and talk about what's next. So, stay tuned. Over to you, Leo.

### [00:40-01:48] McCarthy and the change order workflow
[00:40] **Leo:** Thanks, Vova. Let me start with a little context about McCarthy. McCarthy is a fully employee-owned general contractor with 160 years of construction experience. Our teams coordinate owners, architects, subcontractors, and project teams to deliver complex projects. As work progresses, requests for information, or RFIs, can surface conflicts in the drawings or agreed scope. Some of those issues may ultimately require a formal change order.

[01:06] **Leo:** Here's a workflow from a job-site cost manager perspective. They open an alert, review the cited RFI, and assess whether it could affect cost or schedule. The model identifies RFIs that may signal a change, and drafts proposed revisions to the change package. The manager checks each suggestion against the source evidence and chooses what to accept. Accepted revisions are staged in the package for review, before the manager prepares and sends an owner notification. Earlier notice, supported by evidence, can help protect McCarthy's ability to recover costs. False positives erode trust, while missed changes can affect the bottom line. This is why we turned to fine-tuning, to ensure the highest possible accuracy in LLM-generated change alerts.

### [01:48-02:41] Sovereignty and the model layer
[01:48] **Vova:** Importantly, McCarthy wasn't starting from zero. By building in Foundry, they already control the data and compute engine behind every pipeline, the code behind every function, which LLM they use to run their workflows, how to define the ontology and how to use it, how to build applications, and generally, how to preserve knowledge that is unique to them. That's what we mean by sovereignty: taking control of your destiny at every layer of the stack, and choosing the options that work best for you. Today, we'll focus on one of those layers: models. The premise behind our Multimodal Data Plane architecture is this: any data, any compute, any model, anywhere. However, most of the time "any model" meant picking from a catalog or registering an external model in Foundry. For our engagement with McCarthy, we believed that would not be enough.

### [02:41-04:10] Why fine-tune and the data
[02:41] **Leo:** For us, fine-tuning creates value in three ways. First, sovereignty and economics. We can adapt and self-host models for our workflows with more control over deployment, token usage, and cost. Second, performance. Instead of relying only on frontier models, which are trained on software engineering benchmarks and Olympiad math questions, we can tune open-weight models around the construction-specific decisions that our teams make. And third, compounding on our alpha. In Foundry, every action taken, data uploaded, or feedback sent in response to our model's outputs can be used to close the loop and train future versions of our own sovereign models.

[03:18] **Leo:** One exciting realization was that McCarthy already had roughly 110,000 historical RFIs labeled by project engineers for cost impact. Those labels capture real-world judgment and gave us a promising starting point for supervised fine-tuning. But an RFI labeled yes for cost impact doesn't always lead to a change order, and we wondered why. Turns out reviewers were biased towards marking the majority of items as cost-impactful. It was a case of better safe than sorry. Catching all change orders that would impact schedule or costs is incredibly important, but the human cost of sorting through all those false positives was hidden. With all data integrated in a single place, we used the links between RFIs and change orders in our ontology to fine- [transcript incomplete; text between 03:54 and 04:10 missing]

### [04:10-05:32] GPU hub infrastructure
[04:10] **Vova:** Fine-tuning needs big, expensive GPUs, and they're operationally complex [?]. They need special data center conditions, and special software. So we really want them in a few places, managed centrally, allowing us to provision capacity for all of our customers as they need it. However, we don't want McCarthy engineers to learn a new set of primitives just for that. They need to be able to use the applications they know and love, like Model Studio, with the data they already integrated, governed by the same existing applications they have. That's why we have integrated familiar Foundry concepts: resource queues, with the new type of environment we are calling GPU hub. Here's what it looks like for McCarthy. Some of you have seen Model Hubs, which bring inference from different providers into your environment. It's the same idea, applied for training. And McCarthy were our early access partner. The hub uses the same underlying building blocks of Apollo and Rubix, connected to a primary environment over private networking, and is built using the same security, legal, and compliance standards. And it doesn't have to be just one hub. The same environment can connect to several, in different regions, with different cloud providers, with different kinds of GPUs, and still be available to McCarthy engineers through the same resource management primitives. We have enough GPUs to run the training. What's next?

### [05:32-06:22] Dataset preparation and evals
[05:32] **Leo:** We prepared the labeled examples for the task, pairing each RFI's subject and question with its yes or no cost impact label, then carried them downstream into the SFT dataset. We then split the dataset 70, 15, and 15, where 70% was used for training, 15% for validation, and 15% held back as locked test cases. That gives us training examples to learn from, validation data to guide development, and a separate locked set for evaluation. We also wrote AIP Evals for the decisions we care about: does the model identify the RFI cost impact signal against a reviewed label? We look beyond a single headline score using things like balanced accuracy and F1, considering false positives and false negatives. An alert that overwhelms engineers and a missed change create different kinds of risk. Now we just need to run this process many times.

### [06:22-07:31] Running the experiments
[06:22] **Vova:** As mentioned, we have provisioned a new GPU hub in addition to your existing AIP Hub running closed-weight models. Afterwards, we ran a small model on the GPU hub. That produced the LoRA adapter you've just heard about, which is a small set of extra weights that sit on top of the base model. We are able to then run it for inference on the same GPU hub, and evaluate it against the closed-weight model. And then we did it a ton of times: different base models, different parameters, running side-by-side. Also, we leverage the standard Rubix autoscaling infrastructure to dynamically provision more GPUs as needed, for example, to run a larger model. And while we have promising early results, this infrastructure is flexible such that we can bring you different or more GPU capacity using a variety of infrastructure providers, or different GPU architectures as they become available, as well as leveraging new primitives, such as multi-adapter deployment on Model Hubs, where one base model will serve multiple adapters that you trained before. However, all this infrastructure is only as valuable as the outcomes it enables.

### [07:31-08:21] Results
[07:31] **Leo:** We ran our evals against a variety of frontier models to understand the baseline performance. As you can see on the bottom-left, the untuned, open-weight model is performing significantly worse than frontier, even though it's running faster and cheaper. Now let's see what happens when we provide the model a collection of confirmed, cost-impactful RFIs, and modify the model's weights.

[07:51] **Leo:** After tuning a small, four-billion-parameter model, and running it on our evaluation set, it reached about 73% balanced accuracy, compared with 70, or 62% for Astra [?], at a fraction of the cost. It also produced only 20% as many false alerts, saving a significant amount of review time for our project engineers, at a slight cost of more missed positive cases. This showed us that generic frontier models, which were designed more for math olympiad questions and software engineering benchmarks than for making construction decisions, could be beaten by using our unique construction alpha.

### [08:21-09:22] Lessons and next steps
[08:21] **Leo:** We came away with three big lessons. First, the real differentiator is data. The carefully curated examples from the ontology gave us the leverage to improve performance. Second, fine-tuning can genuinely perform better than frontier models on specific tasks. And third, getting from a promising model to something teams can rely on in production is a substantial infrastructure and product challenge. Working closely with FDEs and devs like Vova helped make fine-tuning scalable for enterprise workflows.

[08:50] **Leo:** So how do we at McCarthy choose the next workflow to fine-tune? We start with a task that's repeatable and important, often a classification or decision workflow. Then we look for a strong learning signal: clean historical examples, reliable labels, and, or production feedback. Fine-tuning takes real effort, and it isn't the right answer for every workflow. But when we find a well-scoped task, have relevant data, and evaluate against real-world decisions, fine-tuning can be a strong path from experimentation towards a dependable, production workflow. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| McCarthy experience | 160 years, fully employee-owned general contractor | 00:44 |
| Historical RFIs labeled for cost impact | Roughly 110,000 | 03:18 |
| Dataset split | 70% train, 15% validation, 15% locked test | 05:32 |
| Metrics used | Balanced accuracy and F1 | 05:32 |
| Tuned model size | Four billion parameters | 07:51 |
| Tuned model balanced accuracy | About 73% | 07:51 |
| Comparison baseline | "70, or 62%" for "Astra" (inconsistent in raw) | 07:51 |
| False alerts vs baseline | 20% as many | 08:02 |
| McCarthy role in GPU hub | Early access partner | 05:00 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:08 | Leo Deuker | Leo Deuker | medium | Spelling kept as given in self-introduction |
| 02:22 | multi-model data plane | Multimodal Data Plane | medium | Canonical product MMDP; session 7 covers it |
| 04:10 | Fine-tuning needs big, expensive ones | Fine-tuning needs big, expensive GPUs [?] | low | Noun missing in raw; inferred from context |
| 07:40 | Jack McCarthy | Leo | high | Speaker label error; same speaker continues |
| 07:51 | 70, or 62% for Astra | 70, or 62% for Astra [?] | low | Number inconsistent and model name unclear; kept raw |
| 01:51 | By building Foundry | By building in Foundry | medium | Grammar repair of ASR |
| 03:54 | fine— (cut off) | transcript incomplete marker | high | Raw segment gap between 03:54 and 04:10 |
