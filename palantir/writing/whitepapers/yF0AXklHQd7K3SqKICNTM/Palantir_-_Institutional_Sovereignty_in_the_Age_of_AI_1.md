---
title: "Palantir - Institutional Sovereignty in the Age of AI"
source_url: "https://www.palantir.com/assets/xrfr7uokpv1b/yF0AXklHQd7K3SqKICNTM/1514cc94c2969a12c3292f1775c95a43/Palantir_-_Institutional_Sovereignty_in_the_Age_of_AI_1.pdf"
publisher: "Palantir (palantir.com)"
kind: "whitepaper"
date_published: "not shown in the document"
date_copied: "2026-12-05"
content_type: "application/pdf -> pdftotext -layout"
raw_sha256: "97c23407b651c82be657daf41435953620ec45cb34520df5c3eb8a78055930ff"
extractor: "pdftotext version 24.02.0 -layout; pages split at form feeds and marked <!-- page N -->; white space at line ends dropped"
authenticity: "host www.palantir.com/assets/xrfr7uokpv1b (Palantir Contentful space)"
use_restriction: "none"
notes: "pdfinfo CreationDate: Tue Jul 7 15:14:53 2026 UTC; ModDate: Tue Jul 7 15:44:56 2026 UTC; Pages: 28. Another version of this paper is asset 7BF74dqccPeVFMHRmy7FO3 (Palantir_-_Institutional_Sovereignty_in_the_Age_of_AI.pdf; pdfinfo CreationDate: Tue Jul 7 17:06:46 2026 UTC; ModDate: Tue Jul 7 17:10:03 2026 UTC; Pages: 28)."
---
# Palantir - Institutional Sovereignty in the Age of AI

<!-- page 1 -->

Institutional
Sovereignty
in the
Age of AI
15 steps that every government
and company can take to compound
their alpha in the age of AI

<!-- page 2 -->

02

<!-- page 3 -->

Foundations     I.     Ensure zero data retention (ZDR).

                II.    Determine your AI decision tree.

                III.   Identify opportunities in your architecture.



Model Layer     IV.    Guard against misaligned incentives.

                V.     Maximize model liquidity.

                VI.    Own the model flywheel.



Compute Layer   VII.   Decide hardware based on assurance.

                VIII. Own adaptable hardware for sensitive workflows.

                IX.    Verify compute you don’t own.



Control Layer   X.     Be model agnostic.

                XI.    Implement granular permissions.

                XII.   Audit & log.

                XIII. Practice adaptive cybersecurity.

                XIV. Build by branching.

                XV.    Own the context flywheel.


                Sovereignty is your alpha. It is your ownership of the value you create and
                your freedom to pursue new opportunity; a set of economic rights and
                the ability to expand them. In the age of AI, institutions are being led to
                believe their choices are narrower than they are — leaving critical
                decisions about how this technology is being deployed and applied to
                their data in the hands of others. In reality, you have complete agency
                over your AI model usage. This is a guide through those decisions.




                                                                                          3

<!-- page 4 -->

Foundations




4             Institutional Sovereignty in the Age of AI

<!-- page 5 -->

I.               The first step that any institution should take to achieve data sovereignty
                 is to ensure that any LLM usage operates under a Zero Data Retention
Ensure zero      (ZDR) agreement. ZDR is a privacy concept whereby none of a
data retention   customer’s data in the form of prompts, outputs and telemetry is retained

(ZDR).           beyond the ephemeral processing required to generate the request. This
                 ensures:

                 i) Your data is not stored to disk

                 ii) Your data is not used to train models

                 iii) Your data cannot be looked at by other humans

                 (ii) and (iii) are already nominally true of most enterprise contracts
                 with model service providers. But the wording of contracts can be
                 porous. ZDR, by ensuring that your data is never retained, presents
                 structural barriers to illicit use. This is a vast improvement over simply
                 trusting that your data will not be wielded against your interests, by
                 either model providers or third parties. ZDR protects against misuse in
                 both the present and the future by model providers, hedging against
                 providers altering their enterprise data usage policies to allow more
                 training on already-collected data. And it ensures that your data will not
                 fall into the hands of other parties. Take litigation risk as one example:
                 tellingly, model providers have noted in public non-ZDR contracts that
                 they will delete retained data “unless we are legally required to retain
                 them.” Discovery during litigation can sweep up to millions of stored
                 interactions with models, but that discovery cannot reach data fed to a
                 model under a ZDR because that data was never stored.

                 ZDR is a necessary condition of data sovereignty, but it is not a sufficient
                 one. ZDR must be negotiated with model providers. And negotiation
                 requires both initial and continued leverage, otherwise providers may
                 not agree to it. ZDR also operates on a per-provider basis, meaning that it
                 must be negotiated with separate model providers. Negotiating multiple
                 ZDR agreements is a costly endeavor that incentivizes consolidation
                 toward a single model provider. That pull must be resisted. It is important
                 today that you use ZDR agreements such that your data never becomes
                 a part of the provider’s weights or telemetry. However, you must also
                 continuously retain the leverage to ensure that tomorrow model providers
                 may not change the rules of the game. A breakthrough in ZDR with one
                 model provider should be used as leverage when negotiating with
                 another. ZDR may take many forms, and as framed by providers does not
                 always offer complete protection. You should zoom in on the following
                 technical specifics when negotiating ZDR, to avoid some common
                 pitfalls. For example, model providers in some cases may maintain
                 monitoring logs that contain customer content and metadata derived
                 from customer content, such as safety classifier outputs. ZDR under
                 some labs’ public terms only explicitly exclude customer content, but not
                 the metadata derived from it, which could present opportunities for
                 abuse. Make sure to cover off these common ancillary vectors for
                 providers to undermine your data sovereignty.                                5

<!-- page 6 -->

I.                                                      This includes ensuring that no human has access as a matter of course,
                                                        to any logs maintained by a model provider.
Cont.
                                                        Extraction-Prone Models (EPM) are those (i) trained by third party firms
                                                        with a structural incentive to replace or compete with your enterprise and
                                                        (ii) used without a ZDR agreement. EPMs pose the greatest risks of tribal
                                                        knowledge being extracted from the enterprise, and the greatest risk of
                                                        that knowledge being subsequently wielded against the interests of the
                                                        enterprise. A zero trust posture assumes that all third-party models used
                                                        without a ZDR agreement are EPM. In other words, enterprises should
Fig. 1 ZDR Architecture                                 assume that any non-ZDR frontier model is extraction-prone.

With ZDR                                                                     Without ZDR or through employees’ personal accounts

    ORIGIN                                   STEP 1                            ORIGIN                                  STEP 1
    Enterprise                               Prompt                            Enterprise                              Prompt
    Sends request from inside                Question • context                Sends request from inside               Question • context
    the trust boundary.                      • instructions.                   the trust boundary.                     • instructions.




    STEP 2                                   STEP 3                            STEP 2                                  STEP 3
    Model                                    Response                          Model                                   Response
    Processes in-memory.                     Returned to                       Third-party inference. Logs,            Returned to caller
    Nothing written to disk.                 caller only.                      caches, and telemetry are on.           — and copied aside.




    END                                                                        END
    Enterprise                                                                 Enterprise
    Receives output. Trust boundary intact.                                    Receives output. Trust boundary already crossed.



             No data retained                                                           Your data stored by third-party providers
             No training on your inputs.                                                Prompts, outputs, and telemetry persist in
             No content stored, no discovery trail on the text.                         the provider’s systems. Metadata is kept
             Content is never written to disk.                                          even when content isn’t.




                                                                                 RISK                                     RISK
                                                                               Trains future models                    Feeds competitors
                                                                               Your work sharpens                      Capability drifts towards
             APPLIES TO BOTH SIDES
                                                                               someone else’s system.                  the vendor.
             Safety classifiers may store data for up to two years
             Even under ZDR, classifiers read your inputs and outputs.           RISK                                     RISK
             The derived metadata (e.g. classifier scores) falls               Usable in litigation                    Metadata abuse
             outside the content ZDR excludes, so it can persist.
                                                                               Stored prompts become                   Who asked what, when
             ZDR is necessary, but not sufficient — hold your leverage.
                                                                               discovery targets.                      – retained regardless.




II.                                                     Sovereignty is a series of decisions across the technology stack that you
                                                        make for every workload. These decisions should be made deliberately
Determine your                                          in order to maximize capability, cost, and control according to your
AI decision tree.                                       priorities. Below is a general decision tree for that logic, to be tailored to
                                                        your unique architecture.
6                                                                                                              Institutional Sovereignty in the Age of AI

<!-- page 7 -->

Fig. 2 AI Decision Tree

   Decision             End State           Hold / No-Go          S#   Source Step


 How should we implement this AI workflow?
  S2    Route the whole stack before choosing any model or compute.




  S1    S3   S4   ZDR + zero-trust review complete?                                                 NO
 ZDR negotiated per provider; model, compute, and control layers reviewed.                          End: Do not implement yet
 Any non-ZDR frontier model is treated as extraction-prone (EPM).                                   Close ZDR gaps and EPM exposure.




 Does this workflow need model inference?                                                           NO / TOOL-ONLY
 If deterministic software solves it, own the tool in your control layer instead                    End: Own a deterministic tool
 — no model, no extraction surface.                                                                 Build it in the layer you control.




 Does your control layer meet sovereignty criteria?                                                 NOT READY
  S10   Model agnostic     S11    Granular permissions   S12    Audit + log                         Hold: Human-in-loop only
  S13   Adaptive cyber     S14    Reversible branching                                              Read-only AI until the control
                                                                                                    layer passes.
  S15   Owned context flywheel / ontology




  S8    S9   Classify knowledge → Pick assurance level
 Structural assurance beats contractual. Match each workload to the strongest rung it needs.




  S7    Structural assurance needed?                                             S5   S9   Contractual or public tier?
 Physical / technical isolation                                                 External service only with limits and
 — own or dedicate the compute.                                                 exit leverage (model liquidity).




 Classified / sensitive                    S6                                   Internal / regulated                    Public / low-alpha
 Low or zero-                              High-alpha knowhow                   No classified data;                     Retention risk
 tolerance data.                           Signal must compound                 contract must hold.                     is accepted.
                                           in-house.




 NO EGRESS            DEDICATED           TRAIN                COMPOUND         ATTESTED          ZDR CLOUD            LOW-RISK          PUBLIC
                                          WEIGHTS                                                                      DATA              ONLY
  S8                  S8                                       S15               S9                S1
                                           S6                                                                           S12              S10
 End:                 End:                                     End:             End:              End:
 Air-gapped           Self-hosted         End:                 Owned            Rented GPU        Closed               End:              End:
 sovereign            open model          Fine-tuned           ontology +       +Attestation      model                Enterprise        Any model,
 Owned                Owned or
                                          open model           context          Confidential      under ZDR            privacy           swappable
 adaptable            dedicated           Model                                 compute,                               mode              Commodity
                                                               Context                            No retention
 GPUs,                GPU.                flywheel             flywheel,        verified          or training.         Redact;           tasks;
 isolated.                                stays yours.         model-           execution.                             cap retention;    no secrets.
                                                               agnostic.                                               audit.




                                                                                                                                                       7

<!-- page 8 -->

III.                                                    The first step toward AI model sovereignty, the ability to control how your
                                                        data is used by third-party AI models, is to scrutinize your technology
Identify                                                stack for opportunities. Your data can be operationalized by AI models in
opportunities                                           ways that it never before could, and you can substantially increase your

in your                                                 alpha if you use it wisely. There are three layers where architecture
                                                        changes can increase your sovereignty: the model layer, the compute
architecture.                                           layer, and the control layer. At the model layer: You need to know whether
                                                        your architecture is model-agnostic, equipped with granular permissions,
                                                        and positioned to enable value flywheels that you own. Begin with the
                                                        models themselves. Do you have the freedom to move your data across
                                                        providers on your own terms? Do you control where your institution’s
                                                        intelligence ends up, or has it already started leaking into someone else’s
                                                        weights through training on your prompts and outputs? At the compute
                                                        layer: Do you have full visibility into the infrastructure running your
                                                        models, down to who can access it and under what conditions? What
                                                        level of assurance do you have in the security of that infrastructure, to
                                                        include technical and contractual commitments? At the control layer:
                                                        Review. Are you positioned to capture and secure your tribal knowledge
                                                        at the moment it is created? Are your most valuable workflows running on
                                                        infrastructure you control? And can you take your institution’s knowhow
                                                        and turn it into a compounding advantage?

                                                        Every institution should immediately build a team to conduct this
                                                        sovereignty review. If you do not have the resources to do this internally,
                                                        Palantir is offering no cost support to all of its partners through outreach
Fig. 3 Architecture Layers                              at: sovereign-ai-os@palantir.com.


    Control (Layer 3)
    The system where models are used to generate and compound alpha. Owned by the institution.

      OWNED SURFACE

      Workflows, Ontology, Agents
      Tribal knowledge captured, structured, and turned into compounding advantage.




    Models (Layer 2)
    Commoditized intelligence - swap in as needed. Interchangeable inputs to the control layer above.

      ACCESS MODE A                                                                   ACCESS MODE B

      Rented                                                                          Owned
      Closed API. Frontier capability, contractual assurance, no weights.             Open-weight. Self-hosted or fine-tuned, structural assurance.




    Compute (Layer 1)
    Infrastructure that runs models and software. The physical substrate under everything else.

      TIER I                                               TIER II                                            TIER III

      Own Hardware                                         Own Hardware                                       Standard Cloud
      Air-gapped or on-prem. Full visibility.              Confidential compute, verified enclave.            Contractual controls only.



8                                                                                                                        Institutional Sovereignty in the Age of AI

<!-- page 9 -->

Model
Layer




        9

<!-- page 10 -->

IV.                                       AI model providers have a structural incentive to migrate as much
                                          intelligence from enterprises into their model weights — the encoded
Beware                                    intelligence of these models—as possible. Doing so allows them to lease
misaligned                                your insights to competitors, maximize token usage, rent-seek on your

incentives.                               high-margin workflows, or in the most extreme case: completely replace
                                          you. As the financial pressure to grow revenue mounts, model providers
                                          have already begun directly competing with their enterprise partners. If
                                          your incentives were aligned with model providers, why do they charge
                                          per token and not as a proportion of the value they help you create?

                                          The rational posture toward AI model usage in the enterprise is thus one
                                          of zero-trust — minimizing the ability of increasingly powerful model
                                          companies to turn your alpha into generally available intelligence.
                                          Even if AI model providers do not yet have a plan to commoditize the
                                          tribal knowledge of your business into the weights of their models, they
                                          have a growing incentive to do so. Institutions must protect their data and
                                          maximize their sovereignty through the following practical steps.


Fig. 4 Tribal Ownership Knowledge


                                                Enterprise Tribal Knowledge
                Unique operational knowhow, IP, and workflows. The same asset — captured only once.



                                                       Who profits?




                   PROVIDER PATH                                                   ENTERPRISE PATH
             External Model Weights                                       Enterprise-Controlled System
       Knowhow flows into a closed-provider’s                             Owned weights, owned ontology,
           training set and API surface.                                     sovereign control layer.




              Leased to Competitors                                              Compounding Alpha
              Your workflows resold as                                        Each cycle of usage sharpens
           generic capability to your rivals.                                     the moat you retain.



           Rent-Seeking on Workflows                                           Leverage Over Providers
              Per-token pricing on your                                       Model liquidity – swap vendors
             highest-margin operations.                                        without losing the knowhow.



              Provider Replaces You                                                Own the Flywheel
           Vertical entry – the model owns                              Usage → signal → knowhow → system
             the customer relationship.                                     stays inside the institution.



10                                                                                         Institutional Sovereignty in the Age of AI

<!-- page 11 -->

V.                                            To maintain your leverage over model providers, you will require model
                                              liquidity — that is, the ability to switch to any model with no friction. The
Maximize                                      past four years have presented a wide array of threats to institutions who
model liquidity.                              operate and rely on frontier models: simple outages, changes in data
                                              retention policies, fluctuating refusal policies, and geopolitical
                                              restrictions. Reliance on a single model provider makes any of these
                                              threats existential. True model liquidity requires:

                                              i) Access to a wide market of models and model providers. Widespread
                                              model availability is a world toward which we all should work.

                                              ii) Infrastructure (such as AIP Evolve) that lowers barriers for switching
                                              between different models and providers. Model agnosticism is an
                                              attribute of your systems that you should work toward developing today.

                                              That combination protects you from threats to individual model providers
                                              but also provides continued leverage against them. If a model provider
                                              threatens to mishandle your data, you can in turn credibly threaten to
                                              take your business elsewhere. That provides a structurally favorable
                                              power dynamic that can allow your data to be held securely.

                                              The ability to switch between models quickly allows you to be far more
                                              intentional about using the best model for the task at hand. Combining
                                              this with a comprehensive evaluation suite (such as AIP Evals) enables
                                              you to optimize performance and minimize for cost and latency. It would
                                              be shortsighted to limit your organization to a single lab’s intelligence. The
                                              broader ecosystem of labs has talent and dynamism to which you should
                                              be maximally exposed. As different labs and technologies compete for
                                              dominance in different domains, you want to ensure that you can reap
                                              the benefits as they present themselves. This could be as simple as a
                                              new model from a different lab, or it could be completely novel forms of
                                              intelligence. Language model intelligence has been transformational, but
                                              is by no means the final form factor of model intelligence. In this spirit, it
                                              is key that organizations have modular processes that can readily slot in
                                              and out model intelligences.


Fig. 5 Evolve Agent Harness

                        Continuous evaluation loop
 Production                                                                                             OUTCOME
 workload                 01                             02                     03                      Lower compute cost
 Live traffic, evals,     Swap models                   Tune prompts           Validate outputs         Cheaper models
 latency & cost                                                                                         slot in wherever
                          Rotate providers              Rewrite, A/B, and      Automatic evals,
 budgets.                                                                                               quality holds.
                          based on eval score,          score prompts          checks, and
                          price, latency.               against gold sets      regression gates
                                                        — feed winners back.   before promotion.
                          Claude   GPT       Gemini
                                                                                                        OUTCOME
                          Llama    Mistral
                                                                                                        Higher accuracy
                                                                                                        & reliability
                                                                                                        Prompts and models
                                                                                                        improve against a
                                                                                                        shared eval suite.



                                                                                                                             11

<!-- page 12 -->

VI.                                    All institutions are differentiated by their tribal knowledge. Successful
                                       institutions will not only rely on historically successful knowhow but will
Own the                                create compounding feedback loops within their organization such that
model                                  new knowhow is developed. For institutions to retain sovereignty and

flywheel.                              enhance alpha, they — not their model provider — must own this
                                       knowhow and the feedback loop that it generates. This means protecting
                                       your intellectual property, allowing you to own and accelerate your
                                       knowhow flywheel at the model intelligence layer.


Fig. 6 Model Flywheel


     Usage                     Signal                        Knowhow                         System
     creates signal            gets structured               improves system                 drives usage



                      Loops back – the institution that generates signal must also capture it



                                       A flywheel can be highly potent at the model layer: usage generates
                                       signal, signal is captured and structured, structured knowhow improves
                                       the system, and the improved system generates more and better
                                       knowhow. This loop only compounds, however, if the institution that
                                       generates the signal is also the one capturing it without robust
                                       sovereignty controls (including negotiated ZDR). If that capture occurs in
                                       an AI model company without robust ZDR protections, you are handing
                                       away that compounding value to that third party, who can then
                                       productize your unique insights.

                                       AI model providers may complicate your ability to own the compounding
                                       loop. Under the public Terms of Service from many frontier model
                                       providers, you cannot train your own models on any output generated by
                                       their models because of distillation concerns. As a result, if you continue
                                       to rely wholly on proprietary models, you may not have the ability or right
                                       to compound. One remedy to this is using open weight models, which
                                       offers several benefits:

                                       i) You can use these models as teacher-models, training your own model
                                       intelligence on their outputs without the distillation restrictions that
                                       closed model terms of service impose.

                                       ii) You can update the weights of open models based on your institution’s
                                       own knowledge, so the compounding loop described above runs on
                                       infrastructure and weights that you own, rather than on a provider’s
                                       closed system. iii) You can be shielded from any of the threats that
                                       accompany frontier model usage, such as policy changes or restrictions.




12                                                                                   Institutional Sovereignty in the Age of AI

<!-- page 13 -->

VI.     This solution has tradeoffs. US frontier models are materially more
        capable than open-source models today. That gap is narrowing, but it is
Cont.   unlikely to ever close. There are therefore capability tradeoffs that would
        be made in favor of cost, and more importantly, sovereignty. Many tasks,
        however, do not require frontier intelligence capabilities, and less capable
        models can be orchestrated to achieve outcomes beyond their class,
        particularly when fine-tuned. All of this relies on having capable open
        weight models.

        We therefore need now more than ever capable American open weight
        models. The recently released NVIDIA Nemotron models mark a
        watershed moment in the US open weight ecosystem, though they
        are currently the exception rather than the rule. No country is more
        capable of leading open-weight models than the United States.
        This is a call to arms.




                                                                                  13

<!-- page 14 -->

Compute
Layer




14        Institutional Sovereignty in the Age of AI

<!-- page 15 -->

VII.                                                   To ensure that your data is protected, you should make your decisions
                                                       based on assurance — the underlying mechanism that backs the
Decide                                                 guarantee that your data won’t be retained or exposed. Assurance can be
hardware                                               contractual or structural, the latter being stronger.

based on                                               At a structural level, you can secure your data by ensuring the physical or
assurance.                                             technical isolation of your compute. That can include self-hosting your
                                                       own models, whether open-weight or in-house, and its infrastructure. To
                                                       be viable at the mass-commercial level, this requires redundancy and
                                                       security. You can also rent GPUs, avoiding the CapEx of purchasing them
                                                       yourself and still enjoying the benefits of self-hosting models.


Fig. 7 Levels of Assurance

                                                                  Assurance shifts
                                   Structural                                                              Contractual


Strongest                                                                                                                                         Weakest



    1                                           2                              3                                     4

  TIER 1 • STRUCTURAL                       TIER 2 • STRUCTURAL               TIER 3 • CONTRACTUAL                  TIER 4 • CONTRACTUAL

  Owned Hardware                            Attested Compute                  ZDR Cloud                             Standard Third-Party
  Air-gapped, self-hosted                   Rented GPUs with                  Closed frontier model                 Consumer or default
  infrastructure on GPUs                    hardware attestation and          under a zero-data-                    API access without ZDR.
  the institution owns.                     confidential computing.           retention agreement.                  Prompts and outputs
  No egress; the                            The silicon itself proves         Assurance rests on a                  may be retained or
  assurance is the                          the workload runs in              contract, not on isolation            trained on; treat
  physical boundary itself.                 an enclave.                       of the compute.                       as observed.

  Workload Class                            Workload Class                    Workload Class                        Workload Class

   Classified / core company secrets        Sensitive workflows               Day-to-day sensitive tasks            Public / discrete info only




                                                       Either one of these strategies requires tradeoffs in the current world of
                                                       highly capable closed-weight models, as discussed previously. Yet, there
                                                       are conditions under which such tradeoffs are worthwhile. For one, each
                                                       generation of open-weight models has packed more intelligence into less
                                                       compute — so any investments in compute are likely to become more
                                                       valuable over time. Such a strategy may also be cost saving in the long
                                                       term. We have already seen that open source or open-weight models that
                                                       are locally hosted can perform tasks for prices far cheaper than that
                                                       offered by the closed-weight frontier models. And finally, investments in
                                                       hardware act as insurance against a tumultuous world: the availability
                                                       of high-end chips is already heavily conditioned on geopolitical or
                                                       regulatory contingencies, but so too, it seems, is the availability of
                                                       model intelligence via the cloud. Owned hardware insulates you from
                                                       all these disruptions.




                                                                                                                                                       15

<!-- page 16 -->

VIII.                                              Owning your compute is the strongest form of sovereignty, and it is the
                                                   cleanest route to physical assurance. Models are compute-bound,
Own adaptable                                      requiring costly, supply-constrained GPUs with high VRAM. These chips
hardware for                                       can take time to acquire, so if you are concerned with your institution’s AI

sensitive                                          model sovereignty, that ownership may be worth pursuing now.
                                                   Leveraging secure third-party cloud with hosted models protected by
workflows.                                         robust ZDR are also a highly protective form of sovereignty, if your
                                                   organization and your workflows require frontier model performance.

                                                   Just as the model layer should be model agnostic to retain model liquidity
                                                   and adapt to new forms of intelligence, so too should your hardware be
                                                   adaptable. This is the case for GPUs or other generally programmable
                                                   architectures. Many chips are optimized for today’s architecture — which
                                                   limits you substantially in the case that architecture changes. This has
                                                   played out before as shifts from dense transformer models to reasoning
                                                   models have required substantial architectural changes that a narrower
                                                   chip wouldn't have survived unmodified. This tendency toward
                                                   adaptability should be applied across the AI model hardware stack so
                                                   that you may move as the playing field moves.
Fig. 8 On-Prem Architecture

     Institutional perimeter


       LAYER 5 • TOP                                                                                                                   Blocked
       Users & Agents
       Analysts, clinicians, engineers, and internal agents operate on institutional data — all interaction stays inside the perimeter.




       LAYER 4                                                                                                                         Blocked
       Application Layer (Ontology)
       Structured knowledge layer: entities, relations, provenance. Owned representation of the institution's world.




       LAYER 3                                                                                                                         Blocked
       Control Layer
       Permissions, audit logs, orchestration, routing, rollback - the institution's policy surface over every model call.




       LAYER 2                                                                                                                         Blocked
       Open-Weight Models (Self-Hosted)
       Weights run locally - e.g. NVIDIA Nemotron, Llama, Mistral. Inference and fine-tune inside the perimeter.




       LAYER 1 • BOTTOM

       Owned GPUs / Adaptable Hardware
       Adaptable hardware across the Al stack - future-proof against architectural shifts.

              GPU                    GPU                    GPU                    GPU                    GPU                      GPU




16                                                                                                            Institutional Sovereignty in the Age of AI

<!-- page 17 -->

IX.                                    When you must run on compute you do not physically control, such as
                                       rented GPUs and cloud compute, you should not rely purely on
Verify compute                         contractual assurance. Confidential computing allows you to make
you don’t own.                         structural assurances even while using someone else’s architecture and
                                       hardware. Through hardware attestation—a process whereby the
                                       hardware generates verifiable proof of execution—you may guarantee
                                       that your workload ran in a secure environment, out of the purview of the
                                       third-party host.

                                       This ladder is how you should reason about every workload. For the
                                       world's most sensitive work — classified work for governments, and that
                                       which involves core company secrets — it can often make sense to run on
                                       hardware you own and isolate. Below that sits attested compute you do
                                       not own, then cloud models under a ZDR agreement, and finally, for
                                       public or discrete information that reveals little about your operations,
                                       there is limited danger in standard third-party usage.


Fig. 9 Hardware Attestation

         Enterprise                           Tee Inside Third-Party Host                                Enterprise




   1                          Signal
                               2                                 3                                4
                              captured in ontology
 Encrypt & Send               Execute in Tee                   Sign Attestation                  Verify Proof
 Enterprise seals the         Silicon-isolated memory.         Hardware root of trust            Enterprise checks the
 workload to the target       Host OS, hypervisor,             signs a quote binding             signature chain –
 enclave’s public key         and operators                    the measurement to                structural assurance
 and dispatches it.           cannot inspect.                  this run.                         achieved.



                                                                                    Signed Attestation




                                                                                                                         17

<!-- page 18 -->

Control
Layer




18        Institutional Sovereignty in the Age of AI

<!-- page 19 -->

Fig. 10 Control Layer Elements



     Control layer
     Governs every workload across the stack
        Model-agnostic routing        Granular permissions    Auditability & logs    Branching




     Modular intelligence layer
     Treated as a commodity, not a foundation


       Model A                        Model B                    Model C                      Self-hosted
    External, under ZDR            External, under ZDR        External, under ZDR           Open-weight, owned



                                    Model liquidity – switch with minimal friction




                          Context, prompts, permissions        Outputs, knowhow, weights


     Owned knowledge layer • ontology
     A digital twin of your organization


       Objects                        Properties                Links                         Actions
    Nouns                          Attributes of              Relations between             Verbs
    – entities, events             each object                objects                       — structured change



       Transactional data                                       Action data
    Records you already generate                              Captured only if structured



                          Eval loop — captures usage, compounds it back into the ontology




                                                                                                                  19

<!-- page 20 -->

X.             As stated in Section 5, model liquidity requires:

Be model       i) access to an array of models
agnostic.
               ii) the ability to switch between them with minimal friction

               A model agnostic control layer delivers both, configured such that no
               single model is the default, but instead allows the substitution of models
               according to your own preferences or through optimizing according to a
               set of constraints. This is the natural consequence of treating model
               intelligence as modular and distinct from your knowledge layer.

               In using a model agnostic system, you are provided with the extra benefit
               of anonymity by aggregation. If your institution accesses models through
               a third-party model-agnostic layer, then many organizations will be hitting
               the same API endpoint. This will make your traffic indistinguishable to
               model providers from other organizations’ at the point of inference,
               providing an extra layer of structural security for your IP.




XI.            In a distributed data world, you may have thousands of datasets
               spanning all domains of your institution. Your permissions there are
Implement      defined as data permissions, which should be as granular as a row on
granular       a data table. However, an organization is not structured as a set of

permissions.   tables and relationships between them, but rather as people, roles,
               relationships, and workflows. Access control architecture that is
               defined purely at the data layer must be translated into the structure
               of the real world manually and imperfectly, and kept in sync as the
               organization changes.

               However, when you model your world as a digital twin, permissions are
               comprehensive and are built to reflect the structure of your organization.
               This includes role-, classification-, and purpose-based access controls
               that dynamically follow the lineage of your data. When certain individuals
               can perform certain actions or see certain data, this should not be
               framed as a data access policy, but rather as a statement about the
               functioning of the organization and the permissions are derived directly
               from this. Granular permissions and access controls can be defined and
               enacted by the people who actually understand the organization, not
               exclusively by engineers who must continuously translate on a
               case-by-case basis.




20                                                           Institutional Sovereignty in the Age of AI

<!-- page 21 -->

XI.                            This kind of access control is critical in the age of AI. If an agent needs
                               access to your data and ontology in order to perform actions, you must
Cont.                          be able to enforce precisely what kinds of data it can load, tools it can
                               invoke, and actions it can suggest — otherwise it may enjoy far greater
                               access to information than even your employees do. Relying on a model
                               provider to respect your permissions without defining them robustly
                               means giving an external organization a blank check to review your
                               records and trusting they don’t abuse it. That makes your data more
                               vulnerable, and the ambiguity about what is and is not sensitive creates
                               further risks of IP theft: a threshold question in many trade secrets suits
                               is whether your organization’s knowhow was sensitive enough to merit
                               internal protections. A digital twin of your organization’s permissions
                               removes this uncertainty: the organizational constraints that govern
                               human access are already defined within your ontology and can be
                               applied in the exact same way to agent access controls.


Fig. 11 Granular Permissions


  HUMAN • ANALYST                      DATASET • EMPLOYEES                      HUMAN • EXECUTIVE

  Analyst                                                                       Executive
                               Name   Region   Salary   PII    Notes
  Read: Name, Region, Notes.                                                    Salary + Region for
  PIl hidden.                                                                   own division.




  AGENT                                                                         AGENT

  Reporting Agent                                                               Compliance Agent
  Aggregates non-PIl                                                            Scoped to PIl +
  columns only.                                                                 flagged rows.




XII.                           Auditability allows you to detect the misappropriation of your data;
                               further, it allows you to operationalize that data for your own purposes.
Audit & log.                   There are two approaches to auditability: first, auditability in what you
                               send to your models, and second, auditability in what your provider does
                               with it.

                               The first is more in your control. Your full audit system must be able to
                               monitor the actions that agents have taken and the data models have
                               accessed. A log of this information can allow you to precisely audit the
                               interaction of models with your knowledge layer. Testing new models
                               from your providers against material that contains answers only you
                               could have provided could, if triggered serve a clear indicator of
                               misappropriation.
                                                                                                             21

<!-- page 22 -->

XII.                                                     There are also strong mechanisms to audit what your model provider
                                                         does with your data. That generally comes in the form of a
Cont.                                                    provider-commissioned SOC 2 report, delivered under NDA, which
                                                         attests to security controls and does not say anything about whether and
                                                         how your data may have entered a training pipeline. Model service
                                                         providers will never share how your data is affecting the weights of the
                                                         closed models. There is notional transparency in the form of displaying
                                                         reasoning tokens, but this is more user explainability theater than any
                                                         genuine visibility into why a model reaches its final output. Why would
                                                         you allow your data to be accessed by a frontier AI lab that is more
                                                         focused on protecting their weights than your data?

                                                         The defensive approach to auditability is thus admittedly imperfect, and
                                                         is no substitute for sovereignty in other areas. Indeed, if a model provider
                                                         collects information from thousands of customers, no single customer’s
                                                         contributions—including your own—may be detectable. However, without
                                                         robust auditability, there is no way to even begin to causally link how your
                                                         data may be enhancing the capabilities of frontier models. That causality
                                                         has legal weight. A data breach or misappropriation suit that you may
                                                         choose to file against a model provider will require that the data that you
                                                         have fed to the model be auditable.


Fig. 12 Audit & Logs


     01                             02                                     03                                    04                               05

     INITIATOR                      INPUT                                  INFERENCE                            RETRIEVAL                         OUTPUT

     User / Agent                   Prompt / Query                         Model Called                         Data Accessed                     Action / Result
     Identity, role, and            Exact text, tool calls,                Provider, model                      Ontology objects and              Response returned
     session that initiated         and parameters                         name, version, and                   rows read from the                or side effect
     the request.                   submitted.                             routing choice.                      knowledge layer.                  committed.




 10:24:07.412Z                     10:24:07.418Z                          10:24:07.611Z                         10:24:07.634Z                    10:24:08.902Z
 actor                             prompt                                 model                                 object                           result
 u_9142 • role=analyst             sha256: a4f1. • 812 tok                frontier-model-6.5                    Orderx14 • Customer×3            write=Report:R-8821
                                                                          • route=zdr




     Append-only log stream                                                                                       trace_id = t.9cle-4b • 5/5 entries • signed • immutable




     Audit                                                                                                                      Reads the trace • Enforces sovereignty


      Replay                                                  Query                                                    Detect misappropriation
      Reconstruct any decision step-by-step from              Filter across traces by user, model, object, or          Trigger canaries and compare external model
      actor, prompt, model, and data touched.                 time to answer “who touched what.”                       outputs against material only you provided.




22                                                                                                                               Institutional Sovereignty in the Age of AI

<!-- page 23 -->

XIII.                           A core pillar of sovereignty is IP protection; one of the most direct ways
                                institutions lose IP is through insecure software. The most capable
Practice                        models of today raise the specter of cyber attacks at a speed and scale
adaptive                        that institutions haven’t had to defend against before. Your cybersecurity

cybersecurity.                  must be able to withstand this to protect your data and IP.

                                Model providers are fixated on the integrity of code, but the magnitude of
                                emergent cybersecurity threats means that it should not be purely
                                understood as part of the technology layer, but rather from a
                                whole-of-organizational standpoint—something providers have little
                                exposure to; an understaffed dev team is as big a risk as anything else.
                                This posture must not be static but withstand continuous testing and
                                update itself as new threats emerge through processes such as
                                autonomous cybersecurity.

                                Cybersecurity should not be considered purely defensive. Expanded
                                cyber defense gives you the liberty to ship faster and take new ground.
                                Frontier labs release new products weekly yet simultaneously tell their
                                customers to slow down and perform lengthy cyber scans before
                                shipping their own software. This is out of a well-placed concern for
                                cybersecurity, but it has a steep opportunity cost, guaranteeing that you
                                will slow down and lose ground. That makes it key to build the
                                organizational and technical capabilities to give you the freedom to move
                                and gain ground at frontier speed with less risk. The test for any
                                organization should be simple: is your rate of shipping software the same
                                as it was six months ago? If the answer is yes, something is deeply wrong.



Fig. 13 Apollo Security Forge



Discovery                                                                                     Adjudication
Agentic security harness                                                                            Channels
SBOM                                                                                               Constrains
Drift detection                                                                                     Soak time
Exploit-path reasoning                                                                    Blue / green criteria
                                           Apollo                                          Compliance gates




Observation                                                                                    Remediation
Telemetry                                                                                       Patch agents
Health probes                                                                                Change drafting
Audit emission                                                                           Dependency rewrites
Compliance reporting                                                                     Forward-fix synthesis

                                            Discovery
                                              Plans
                                            Blue/green
                                     Dependency-aware ordering
                                              Recall
                                             Rollback




                                                                                                            23

<!-- page 24 -->

XIV.                                            Control need not come at the cost of freedom, but rather, done correctly
                                                it is the mechanism that grants it. This is exactly the case in branching —
Build by                                        that is, the ability to fork states, typically of codebases, before pursuing
branching.                                      certain actions — which is another feature that should be present in your
                                                control layer to increase speed and enhance sovereignty.

                                                Branching is instrumental to control in an agentic world by ensuring that
                                                any action an agent takes can be reversed. This control equates to
                                                sovereignty. If agent actions are reversible, agents can be given a far wider
                                                surface area to act over as the costs of their mistakes are lower. Without
                                                this reversibility, you are forced to choose between restricting agents from
                                                touching anything real or accepting unbounded risk. Branching collapses
                                                this double negative and, in doing so, allows far greater experimentation
                                                for both humans and agents, because any path can be tried and tested
                                                before needing to commit to it.

                                                In the maximally valuable case, branching extends beyond any single
                                                action to the entire organization itself. Just as a codebase may be
                                                branched, so too may an organization’s digital twin. Entire workflows or
                                                architectures may be trialed and compared alongside the status quo to
                                                determine if they should be adopted before being committed.


Fig.14 Agentic Branching Example


     Agent sandbox                                                                              Branch • #AF73
     Scoped branch • Isolated from production



                                                                                                                           Discarded
                       Objects
                       New twin
                       entities
                       created



                       Links                                                                          Validate
                       Ontology
       Agent           relations
     Operates          drawn
     in branch

                       Actions                                                                                             Promoted
                       Workflow
                       steps
                       executed
                                                                                                                            Either
                                                                                                                           outcome
                                                                                                                            is safe
                                                                                                                         (production
                                                                                                                        is untouched)
             Fork




Production                                                                                                                  Continues
Main • Untouched




24                                                                                             Institutional Sovereignty in the Age of AI

<!-- page 25 -->

XV.                               Just as you should own the compounding effects of model improvements
                                  made with your data, you should create and own the compounding effect
Own the                           of your own institutional knowledge. While the model engineering
context                           flywheel compounds through improvements to its weights, the context

flywheel.                         engineering flywheel compounds through the structured record of your
                                  institution’s actions and decisions, captured as an ontology.

                                  The flywheel at the control layer works in a parallel manner to the
                                  flywheel at the model layer, whereby usage generates signal, signal is
                                  captured and structured, structured knowhow improves the system, and
                                  the improved system generates more and better usage. Here, however,
                                  the signal is not from model inference, but rather it is derived from your
                                  organization’s actions, both human and agentic, in your digital twin.

                                  The quality of this flywheel is gated by the quality of the software on
                                  which your organization operates. Software that meaningfully improves
                                  someone’s ability to work is used far more, and more of their real
                                  decisions and actions flow through it. This generates an order of
                                  magnitude more signal than the same work done across disparate tools,
                                  leading to compounding institutional knowledge that is captured and
                                  structured back into your ontology as its generated.

                                  Owning the context engineering flywheel requires ontology primitives
                                  that sit outside the model itself. If your only assets are prompts
                                  combined with hidden model weights, there is nowhere for this signal to
                                  persist independent of the model you are using at that moment in time.
                                  The knowhow is trapped inside this single model relationship rather
                                  than owned by your institution. Instead the ontology knowledge layer,
                                  which compounds knowhow, must exist independently of the model
                                  intelligence layer that interacts with this knowhow to produce novel
                                  actions and insights. This model intelligence layer must be modular
                                  and model agnostic so that you may evolve freely as better models or
                                  better forms of intelligence become available to interact with your
                                  institutional knowledge.


Fig. 15 Context Flywheel


 Usage                     Signal                      Ontology                      Workflows
 in the digital twin       captured in ontology        structures knowhow            drive better usage




                                                                                                            25

<!-- page 26 -->



<!-- page 27 -->



<!-- page 28 -->


