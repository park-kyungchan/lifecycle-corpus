# Fine-Tuning x McCarthy for Improved Cost Certainty | DevCon 7

- **Event**: `devcon7` (#5)
- **URL**: https://www.youtube.com/watch?v=-DwUZpvHjsg
- **Duration**: `9:22` (`562`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=3`, `input_tokens=53129`, `output_tokens=2878`)

---

Here is the verbatim transcription of the provided video segment:

- **[00:00] Vova:** Hi, everyone. I'm Vova Koval, a software engineer working at Palantir on compute infrastructure for Sovereign AI.
- **[00:08] Leo Deuker:** And I'm Leo Deuker, an AI engineer at McCarthy Building Companies. I'm excited to share what we've been working on.
- **[00:13] Vova:** McCarthy's project engineers and Palantir's forward-deployed engineering team have been working on fine-tuning in Foundry's Model Studio.
- **[00:22] Vova:** Leo will start with change order management workflow and introduce the data and the evaluations behind the experiment.
- **[00:29] Vova:** I'll come back to explain the infrastructure powering it all.
- **[00:33] Vova:** And then Leo will show you some exciting results and talk about what's next. So, stay tuned.
- **[00:39] Vova:** Over to you, Leo.
- **[00:40] Leo Deuker:** Thanks, Vova. Let me start with a little context about McCarthy.
- **[00:44] Leo Deuker:** McCarthy is a fully employee-owned general contractor with 160 years of construction experience.
- **[00:49] Leo Deuker:** Our teams coordinate owners, architects, subcontractors, and project teams to deliver complex projects.
- **[00:55] Leo Deuker:** As work progresses, requests for information, or RFIs, can surface conflicts in the drawings or agreed scope.
- **[01:01] Leo Deuker:** Some of those issues may ultimately require a formal change order.
- **[01:06] Leo Deuker:** Here's a workflow from a job-site cost manager perspective. They open an alert, review the cited RFI, and assess whether it could affect cost or schedule.
- **[01:15] Leo Deuker:** The model identifies RFIs that may signal a change, and drafts proposed revisions to the change package.
- **[01:21] Leo Deuker:** The manager checks each suggestion against the source evidence and chooses what to accept.
- **[01:26] Leo Deuker:** Accepted revisions are staged in the package for review, before the manager prepares and sends an owner notification.
- **[01:31] Leo Deuker:** Earlier notice, supported by evidence, can help protect McCarthy's ability to recover costs.
- **[01:36] Leo Deuker:** False positives erode trust, while missed changes can affect the bottom line.
- **[01:40] Leo Deuker:** This is why we turned to fine-tuning, to ensure the highest possible accuracy in LLM-generated change alerts.
- **[01:48] Vova:** Importantly, McCarthy wasn't starting from zero.
- **[01:51] Vova:** By building Foundry, they already control data and compute engine behind every pipeline, the code behind every function, which LLM they use to run their workflows, how to define the ontology and how to use it, how to build applications, and generally, how to preserve knowledge that is unique to them.
- **[02:08] Vova:** That's what we mean by sovereignty: taking control of your destiny at every layer of the stack, and choosing the options that work best for you.
- **[02:18] Vova:** Today, we'll focus on one of those layers: models.
- **[02:22] Vova:** The premise behind our multi-model data plane architecture is this: any data, any compute, any model, anywhere.
- **[02:30] Vova:** However, most of the time "any model" meant picking from a catalog or registering an external model in Foundry.
- **[02:37] Vova:** For our engagement with McCarthy, we believed it will not be enough.
- **[02:41] Leo Deuker:** For us, fine-tuning creates value in three ways. First, sovereignty and economics. We can adapt and self-host models for our workflows with more control over deployment, token usage, and cost.
- **[02:53] Leo Deuker:** Second, performance. Instead of relying only on frontier models, which are trained on software engineering benchmarks and Olympiad math questions, we can tune open-weight models around construction-specific decisions that our teams make.
- **[03:05] Leo Deuker:** And third, compounding on our alpha. In Foundry, every action taken, data uploaded, or feedback sent in response to our model's outputs can be used to close the loop and train future versions of our own sovereign models.
- **[03:18] Leo Deuker:** One exciting realization was that McCarthy already had roughly 110,000 historical RFIs labeled by project engineers for cost impact.
- **[03:26] Leo Deuker:** Those labels capture real-world judgment and gave us a prom—a promising starting point for supervised fine-tuning.
- **[03:32] Leo Deuker:** But an RFI labeled yes for cost impact doesn't always lead to a change order, and we wondered why.
- **[03:37] Leo Deuker:** Turns out reviewers were biased to—towards making or towards marking the majority of items as cost-impactful.
- **[03:43] Leo Deuker:** It was a case of better safe than sorry.
- **[03:46] Leo Deuker:** Catching all change orders that would impact schedule or costs is incredibly important, but the human cost of sorting through all those false positives was hidden.
- **[03:54] Leo Deuker:** With all data integrated in a single place, we used the links between RFIs and change orders in our ontology to fine—
[04:10] **Speaker 2:** Fine-tuning needs big, expensive ones, and they're operationally complex. They need special data center conditions, and special software. So we really want them in a few places, managed centrally, allowing the- us to provision capacity for all of our customers as they need it. However, we don't want McCarthy engineers to learn a new set of primitives just for that. They need to be able to use the applications they know and love, like Model Studio, with the data they already integrated, governed by the same existing applications they have. That's why we have integrated familiar Foundry concepts: resource queues, with the new type of environment we are calling GPU hub. Here's what it looks like for McCarthy. Some of you have seen Model Hubs, which bring inference from different providers into your environment. It's the same idea, applied for training. And McCarthy were our early access partner. The Hub uses the same underlying building blocks of Apollo and Rubix, connected to a primary environment over private networking, and is built using the same security, legal, and compliance standards. And it doesn't have to be just one Hub. The same environment can connect to several, in different regions, with different cl- cloud providers, with different kinds of GPUs, and still be available to McCarthy engineers through the same resource management primitives. We have enough GPUs to run the training. What's next?

[05:32] **Speaker 1:** We prepared the labeled examples for the task, pairing each RFI's subject and question with its yes or no cost impact label, then carried them downstream into the SFT dataset. We then split the data set 70, 15, and 15, where 70% was used for training, 15% for validation, and 15% held back as locked test cases. That gi- That gives us a training examples to learn from, validation data to guide development, and a separate locked set for evaluation. We also wrote AIP Evals for the decisions we care about: does the model identify the RFI cost impact signal against a reviewed label? We look beyond a single headline score using things like balanced accuracy and F1, considering false positives and false negatives. An alert that overwhelms engineers and a missed change create different kinds of risk. Now we just need to run this process many times.

[06:22] **Speaker 2:** As mentioned, we have provisioned a new GPU hub in addition to your existing AIP Hub running closed-weight models. Afterwards, we ran a small model on the GPU hub. That produced the LoRA adapter you've just heard about, which is small ex- set of extra weights that sit on top of the base model. We are able to then run it for inference on the same GPU hub, and evaluate it against the closed-weight model. And then we did it a ton of times: different base models, different parameters, running side-by-side. Also, we leverage the standard Rubix autoscaling infrastructure to dynamically provision more GPUs as needed. For example, to run a larger model. And while we have promising early results, this infrastructure is flexible such that we can bring you different or more GPU capacity using a variety of infrastructure providers, or different GPU architectures as they become available, as well as leveraging new primitives, such as multi-adapter deployment on Model Hubs, where one base model will serve multiple adapters that you trained before. However, all this infrastructure is only as valuable as the outcomes we have been enabled.

[07:31] **Speaker 1:** We ran our evals against a variety of frontier models to understand the baseline performance. As you can see on the bottom-left, the untuned, open-weight model is performing significantly worse than frontier, even though it's running faster and cheaper. Now let's see what happens when we provide the model a collection of confirmed cost-impactful RFIs and modify the model's weights.
Here is the verbatim transcript of the spoken words from [07:40] to [09:21]:

[07:40] **Jack McCarthy**: than frontier, even though it's running faster and cheaper.

[07:43] Now, let's see what happens when we provide the model a collection of confirmed, cost-impactful RFIs, and modify the model's weights.

[07:51] After tuning a small, four-billion-parameter model, and running it at our evaluation set, it reached about a 73% balanced accuracy, compared with 70, or 62% for Astra, at a fraction of the cost.

[08:02] It also produced only 20% as many false alerts, saving significant amount of review time for our project engineers, at a slight cost of more missed positive cases.

[08:11] This showed us that generic frontier models, which were designed for more math olympiad questions and software engineering benchmarks than making construction decisions, could be beaten by using our unique construction alpha.

[08:21] We came away with three big lessons.

[08:23] First, the real differentiator is data.

[08:26] The carefully curated examples from the ontology gave us the leverage to improve performance.

[08:31] Second, fine-tuning can genuinely perform better than frontier models on specific tasks.

[08:36] And third, getting from a promising model to something teams can rely on in production, is a substantial infrastructure and product challenge.

[08:43] Working closely with FDEs and devs like Vova, helped make fine-tuning scalable for enterprise workflows.

[08:50] So how do we at McCarthy choose the next workflow to fine-tune?

[08:53] We start with a task that's repeatable and important.

[08:56] Often a classification or decision workflow.

[08:58] Then we look for a single, learning, or a strong learning signal.

[09:02] Clean historical examples, reliable labels, and, or production feedback.

[09:06] Fine-tuning takes real effort, and it isn't the right answer for every workflow.

[09:10] But when we find a well-scoped task, have relevant data, and evaluate against real-world decisions, fine-tuning can be a strong path from experimentation towards a dependable, production workflow.

[09:20] Thank you.
