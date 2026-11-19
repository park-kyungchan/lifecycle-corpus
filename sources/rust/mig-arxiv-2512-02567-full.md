[Skip to main content](#infobox)



##### Report GitHub Issue

×

Title:


Content selection saved. Describe the issue below:

Description:

Submit without GitHub
Submit in GitHub

[![archive](https://static.arxiv.org/static/design-system/latest/logos/arxiv-logo.svg)](https://arxiv.org/)



[Why HTML?](https://info.arxiv.org/about/accessible_HTML.html)

Report Issue
 [Back to Abstract](/abs/2512.02567v2 "Back to abstract page")
[Download PDF](/pdf/2512.02567v2 "Download PDF") 
Contents

Reading mode

Colour theme

1. [Abstract](#abstract1 "In Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
2. [I Introduction](#S1 "In Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
3. [II Background and Related Work](#S2 "In Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
   1. [II-A Generative AI for Software Engineering](#S2.SS1 "In II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
   2. [II-B Generate-and-Check Pattern](#S2.SS2 "In II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
   3. [II-C C-to-Rust Translation](#S2.SS3 "In II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
   4. [II-D Robustness](#S2.SS4 "In II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
4. [III C-to-Rust Translation System](#S3 "In Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
5. [IV Experimental Setup](#S4 "In Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
   1. [IV-A Characterization of the Benchmark](#S4.SS1 "In IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
   2. [IV-B Used Models](#S4.SS2 "In IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
   3. [IV-C Perturbations](#S4.SS3 "In IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
   4. [IV-D Procedure](#S4.SS4 "In IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
6. [V Results](#S5 "In Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
   1. [V-A RQ1: How do internal feedback loops and multiple runs influence performance?](#S5.SS1 "In V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
   2. [V-B RQ2: How does LLM selection impact performance?](#S5.SS2 "In V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
   3. [V-C RQ3: How do code perturbations affect performance?](#S5.SS3 "In V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
7. [VI Discussion](#S6 "In Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
   1. [VI-A Performance vs. C Code Characteristics](#S6.SS1 "In VI Discussion ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
   2. [VI-B Detailed Error Analysis](#S6.SS2 "In VI Discussion ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
   3. [VI-C Threats to Validity](#S6.SS3 "In VI Discussion ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
8. [VII Conclusion](#S7 "In Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")
9. [References](#bib "In Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")

[License: arXiv.org perpetual non-exclusive license](https://info.arxiv.org/help/license/index.html#licenses-available)

arXiv:2512.02567v2 [cs.SE] 05 Aug 2026

Feedback Loops and Code Perturbations
 in LLM-based Software Engineering:
 A Case Study on a C-to-Rust Translation SystemThanks: © 2026 IEEE. Personal use of this material is permitted. Permission from IEEE must be obtained for all other uses, in any current or future media, including reprinting/republishing this material for advertising or promotional purposes, creating new collective works, for resale or redistribution to servers or lists, or reuse of any copyrighted component of this work in other works. DOI 10.1109/SANER67736.2026.00047
==================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================

Martin Weiss
Affiliation: Otto von Guericke University
  
Magdeburg, Germany
  
Jesko Hecking-Harbusch
Affiliation: Bosch Research
  
Renningen, Germany
  
Jochen Quante
Affiliation: Bosch Research
  
Renningen, Germany
  
Matthias Woehrle
Affiliation: Bosch Research
  
Renningen, Germany

###### Abstract

The advent of strong generative AI has a considerable impact on various software engineering tasks such as code repair, test generation, or language translation. While tools like GitHub Copilot are already in widespread use in interactive settings, automated approaches require a higher level of reliability before being usable in industrial practice. In this paper, we focus on three aspects that directly influence the quality of the results: a) the effect of automated feedback loops, b) the choice of Large Language Model (LLM), and c) the influence of behavior-preserving code changes.

We study the effect of these three variables on an automated C-to-Rust translation system. Code translation from C to Rust is an attractive use case in industry due to Rust’s safety guarantees.
The translation system is based on a generate-and-check pattern, in which Rust code generated by the LLM is automatically checked for compilability and behavioral equivalence with the original C code.
For negative checking results, the LLM is re-prompted in a feedback loop to repair its output.
These checks also allow us to evaluate and compare the respective success rates of the translation system when varying the three variables.

Our results show that without feedback loops LLM selection has a large effect on translation success.
However, when the translation system uses feedback loops the differences across models diminish.
We observe this for the average performance of the system as well as its robustness under code perturbations.
Finally, we also identify that diversity provided by code perturbations can even result in improved system performance.

###### Index Terms:

I Introduction
--------------

The advent of strong generative AI has profoundly impacted various software engineering tasks [[1](#bib.bib5), [2](#bib.bib25)], including code repair [[3](#bib.bib45)], test generation [[4](#bib.bib46)], and language translation [[5](#bib.bib7), [6](#bib.bib9), [7](#bib.bib47)].
Especially for code related tasks, text-based generative AI in the form of Large Language Models (LLMs) supports developers everyday across a wide range of code editors and coding assistants.
This impressive adoption rate from developers as well as studies on development speed [[8](#bib.bib48)] show a positive impact of such assistive technologies.
Nevertheless, there may also be a negative impact, e.g., on quality [[8](#bib.bib48)] and w.r.t. security [[9](#bib.bib50)]. However, for particular tasks, tools may leverage *assured* LLM-based software engineering [[10](#bib.bib49)] where the properties of the generated target program can be automatically checked.
Software engineering tasks that are amenable to such a generate-and-check pattern and allow developers to formulate automated checks are particularly interesting for LLM-based automation.
Particularly, generate-and-check enables automated feedback loops, i.e., to spend additional LLM queries to improve system performance at additional cost.
In this work, we study various influence factors that impact this trade-off between performance and cost.
Furthermore, we study the impact of behavior-preserving code changes, so-called code perturbations, on quality.

We evaluate these factors on the task of LLM-based translation from C to Rust,
which has become a prominent research focus [[5](#bib.bib7), [6](#bib.bib9), [11](#bib.bib10), [12](#bib.bib11), [13](#bib.bib2), [14](#bib.bib22)].
This is because Rust eliminates some of the most critical classes of runtime errors common in C by design but is still suitable for systems programming, making it particularly appealing for safety- and security-relevant applications.
However, manually rewriting the vast amount of existing C code is impractical, so an automated approach is highly desirable. Traditional rule-based approaches like c2rust111
<https://github.com/immunant/c2rust> have the drawback that most code is put into “unsafe” blocks, which makes many of Rust’s safety mechanisms ineffective and produces code that is hard to maintain [[15](#bib.bib1)].

LLM-based systems can potentially make better use of the target language’s natural concepts.
However, an LLM-based C-to-Rust translation system also needs to ensure that translated Rust code (i) compiles without error and (ii) is functionally equivalent to the original C code.
For the former, the detailed error messages from the Rust compiler can be directly leveraged.
For the latter, our concrete translation system (see Fig. [1](#S1.F1 "Fig. 1 ‣ I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")) uses differential fuzzing [[5](#bib.bib7)].
When these checks return a negative result, the LLM is automatically re-prompted. This feedback loop enables our translation system to repair generated output and to deliver results with quality guarantees. The latter is essential to enable using such techniques in a safety-relevant industrial environment.

We use that LLM-based C-to-Rust translation system to investigate the influence of different variation points on translation success rates.
We aim to answer the following research questions:

* •

  RQ1: How do internal feedback loops and multiple runs influence performance (i.e., translation success rate)?
* •

  RQ2: How does LLM selection impact performance?
* •

  RQ3: How do variations of the input C code (so-called code perturbations) affect performance?

We perform the evaluation based on a dataset comprising both internal automotive embedded and external open-source C code.
The results give insights into the performance, sensitivity, and robustness of an LLM-based translation system.
Our results show that LLM selection has an influence on performance (up to 9% points difference), but feedback loops have an even bigger effect.
Especially the first feedback loop has a high impact and can boost performance by up to 24%.
Using both feedback loops and multiple runs can boost performance by up to 50%.
For most code perturbations, GPT-4o mini turns out to be robust against them.

We provide the following main contributions:

1. 1.

   an evaluation of the influence of feedback loops and multiple runs on the success rate of an LLM-based C-to-Rust translation system,
2. 2.

   an evaluation of its performance across various LLMs, analyzing differences across models, and
3. 3.

   an analysis of the robustness of the translation system, i.e., performance under various code perturbations.

The paper is structured as follows:
Sec. [II](#S2 "II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System") introduces background and related work,
Sec. [III](#S3 "III C-to-Rust Translation System ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System") shows our translation system,
Sec. [IV](#S4 "IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System") contains the experimental setup,
Sec. [V](#S5 "V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System") presents the results,
Sec. [VI](#S6 "VI Discussion ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System") discusses our findings, and
Sec. [VII](#S7 "VII Conclusion ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System") concludes.

Fig. 1: Overview of our C-to-Rust translation system and the three major experiments we perform in this paper: ➀ impact of internal feedback loops (symbolized by ii) and multiple runs (symbolized by kk) on performance, ➁ effect of LLM selection on performance, and ➂ robustness under code perturbations.

II Background and Related Work
------------------------------

We give an overview of generative AI for software engineering with a focus on the generate-and-check pattern and its application in C-to-Rust translation.

### II-A Generative AI for Software Engineering

Generative AI and in particular text-based Large Language Models (LLMs) have seen immense adoption in software-engineering tasks [[1](#bib.bib5), [2](#bib.bib25), [3](#bib.bib45), [4](#bib.bib46), [5](#bib.bib7), [6](#bib.bib9), [7](#bib.bib47)].
The progress in LLMs has been staggering with rapid progress on newly-created coding benchmarks such as SWE-Bench [[16](#bib.bib4)] and SWE-Lancer [[17](#bib.bib39)].

In particular, LLMs are adopted in various LLM-based systems for software engineering. Most prominently, we see this in AI-assisted code editors such as GitHub Copilot.
In many tools, LLMs are a background AI engine that can be easily exchanged.
They are used as text-based models that allow users to provide a textual task description and code as a prompt and return a text response.
For an overview on LLMs especially from the viewpoint of software engineering, we refer to existing surveys [[1](#bib.bib5), [2](#bib.bib25)].
For the context of this work, we only need to consider that the used LLMs are types of machine learning models, typically based on deep learning [[18](#bib.bib51)], transformers [[19](#bib.bib52)], and large-scale (pre-)training [[20](#bib.bib40), [21](#bib.bib53)] such that they are capable to generate text across a wide range of tasks.

The representation of text for LLMs is a vector representation, called tokens, and as such LLMs see text input and text output as a sequence of tokens.
More importantly, LLMs used in this work are sequence models, i.e., they generate a sequence of tokens.
This is crucial, because in the sequential generation of tokens, there are various strategies to sample the next token from the distribution of potential next tokens [[21](#bib.bib53)].
For the context of this work, the particular mechanism is not important, yet it is vital to understand that under different sequential samplings the same LLM may provide different responses for the same prompt.
A so-called temperature is used to control variability, where higher temperature means more and a temperature of zero means no variability.

### II-B Generate-and-Check Pattern

Generative models and in particular LLMs have various desirable properties.
First, they allow for flexible task formulation, and thus we can (in principle) use the same model across various tasks by only changing the task description in the prompt.
Second, as discussed above, such models can generate several responses, i.e., possible solutions, to the same prompt.
A challenge in many tasks is that some responses may be incorrect and developers may (unintentionally) run into accepting wrong solutions.
However, this issue would be remediated if we could choose the “best” or a “working” solution.
While such an approach is typically not helpful if the human has to perform the tedious and error-prone task of solution selection, it is very beneficial if there is an automated oracle that selects the “best” result.
Such oracles are particularly relevant when the output is a formal or semi-formal artifact such as code, and the task allows us to formulate and check a property such as compilability of the code in the target language and behavioral invariance between C and Rust code.

In general, using such a generate-and-check pattern requires an automated oracle to check responses for their quality after generation.
Quality aspects typically include correctness, consistency, and completeness.
When we have such checks, we can leverage the power of feedback:
If the quality does not suffice, feedback about failed checks can be fed back to the LLM to address and fix identified shortcomings.
In these cases, we can create an automated feedback loop that helps to achieve certain qualities.

A concrete example for such a feedback loop in a code generation scenario is a compile check: The generated code must comply with the language, which can be checked by running a compiler.
If compilation fails, the compiler provides error information and ideally hints how to fix it.
Providing this information to the LLM helps it to fix the code and make it compilable [[22](#bib.bib37), [6](#bib.bib9)].
Our C-to-Rust translation system leverages feedback from the compiler and a behavioral equivalence check.
We will see below that this so-called feedback loop boosts the number of translation successes considerably.

As standard in code-related software tasks, our experimental evaluation leverages the pass@kk metric [[23](#bib.bib8)] for evaluation.
Since for several runs on the same problem, an LLM — and similarly our translation system — may return different results, a common approach is to evaluate the success of such models and systems across kk runs.
Particularly, we perform a number of nn runs and evaluate whether at least one of kk runs produces an acceptable result, e.g., compilable Rust code.
Running a higher number of experiments n≥kn\geq k enables a more realistic statistical evaluation. For small nn (close to kk), we would otherwise underapproximate pass@kk, especially for small kk [[23](#bib.bib8)].
We report kk and nn in our evaluations for each experiment. As standard in many works, we use k=5k=5. For all basic experiments without perturbations, we leverage n=20n=20.

### II-C C-to-Rust Translation

Creating idiomatic Rust code that behaves equivalently to existing C code is a challenging problem because there exist language features such as global variables that are only present in one of the two languages.
The classical approach to translate code from C to Rust is to use a syntax- and rule-based system [[24](#bib.bib21), [25](#bib.bib13), [26](#bib.bib14), [27](#bib.bib12)].
Such approaches typically do not exploit Rust’s strengths and often result in unreadable code that will be difficult to maintain.
In contrast, LLM-based approaches have the potential to consider the idioms of the target language and thus produce better code.

When using LLMs for C-to-Rust translation, the first goal is to obtain compilable Rust code.
The LLM can iterate on error message by the Rust compiler to obtain compilable Rust code [[5](#bib.bib7), [6](#bib.bib9), [11](#bib.bib10), [12](#bib.bib11)] and we leverage this approach in our translation system.
Previous work describes two directions to obtain compilable Rust code with equivalence indication between C and Rust code.
The first approach is to compile C (or other major languages) to Web Assembly and then use the tool rWasm to obtain (unreadable) Rust code and use this as an oracle program.
An LLM can then suggest (readable) Rust code that is first checked for compilability and then for equivalence with the oracle program with the possibility for feedback loops [[6](#bib.bib9)].
The second approach also uses an LLM to suggest Rust code and then makes it compilable.
Afterwards, differential fuzzing between the C and the Rust code tests input/output equivalence for random inputs within a given time limit [[5](#bib.bib7)].
JSON serialization is used to map C and Rust values for differential fuzzing in that work.
We also leverage differential fuzzing with automated harness generation for (weak) equivalence checking. In contrast to previous work, we use explicit type conversion, as it gives more control over which values should (not) be mapped to each other.

### II-D Robustness

While robustness evaluation has also been studied in other contexts such as natural language processing [[28](#bib.bib16), [29](#bib.bib17), [30](#bib.bib18)] or image recognition [[31](#bib.bib19), [32](#bib.bib20)], we focus on robustness evaluation in code generation.
Wang et al. present a benchmark designed to assess the robustness of code generation models [[33](#bib.bib24)].
They introduce metrics designed to capture wort-case performance across perturbed inputs but focus on docstring-based code generation and code completion for Python.
One of their metrics used in this work is robust pass@kk.
It extends pass@kk by incorporating worst-case performance over ss randomly perturbed prompts.
Mastropaolo et al. examined the robustness of GitHub Copilot by analyzing how semantically equivalent natural language instructions affect code generation [[34](#bib.bib30)].
They use deep learning, heuristics, and manual work to obtain perturbed descriptions and focus on function generation based on method signatures and Javadocs.
Yan et al. concretize instructions based on features of the code, e.g., loops or function definitions [[35](#bib.bib23)].
The concretizations also define if code features should be integrated or left out.
Improta et al. analyze the robustness of offensive code generators [[36](#bib.bib29)], e.g., used for penetration testing.
They introduce the two perturbation strategies word substitution and word omission in a way that preserves the original meaning of the instruction.
There also exists work on adversarial robustness where perturbations are designed in an attempt to mislead the model [[37](#bib.bib34), [38](#bib.bib35), [39](#bib.bib33), [40](#bib.bib31), [41](#bib.bib32)].
Our work leverages several of these perturbations plus some newly created ones (cf. Sec. [IV-C](#S4.SS3 "IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")).

III C-to-Rust Translation System
--------------------------------

Fig. [1](#S1.F1 "Fig. 1 ‣ I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System") depicts our translation system, which is inspired by previous work [[5](#bib.bib7), [6](#bib.bib9), [11](#bib.bib10), [12](#bib.bib11)].
It uses an LLM as translation engine and different tools to check the LLM’s output.
If the LLM makes a translation mistake, the LLM is re-prompted to fix its mistake.
The input to the system is C code that is passed to the LLM with the following translation prompt: “Translate the following C code to Rust. Keep all identifiers exactly as they are. <<C\_code>>”.
Note that the second sentence of the prompt increases the chances of successful differential fuzzing later on.
The LLM produces an answer for the prompt from which we extract the Rust code.
We decided to use a simple prompt as a baseline, as our focus is on other variation points. Future work could experiment with prompts as another factor impacting performance.

Next, we check the Rust code for correctness and equivalence to the original C code.
First, we try to compile the Rust code with the Rust compiler rustc and use clippy for linting.
Errors reported by both tools are fed back to the LLM with the following prompt “You made the following mistakes: <<error\_messages>>”. As the Rust compiler gives detailed error messages, this is often helpful for the LLM to fix its mistakes.

When the Rust code compiles and is linted successfully, the equivalence between the C code and the Rust code is checked.
Here, we use differential fuzzing with a fixed timeout.
We use the builtin fuzzer of clang (libFuzzer222
<https://llvm.org/docs/LibFuzzer.html>) and call the functions of the C code and Rust code from a generated C code harness.
For the latter, we analyze the interface of the original C functions w.r.t. parameters, return types, and global variables and generate a suitable harness that initializes inputs (from the raw data provided by the fuzzer), calls both functions, and compares outputs. The Rust function is called via Rust’s foreign function interface (FFI) and includes a type mapping and conversion between C and Rust types, which is also generated automatically.
The harness and original C function are compiled to an executable along with clang’s fuzzer, and the Rust function is linked in as a static library. Then, the fuzzer is executed. As the fuzzer terminates not only on different output, but also when a runtime error occurs, we only consider it to be relevant if the error occurs only in the Rust code, but not in the C code. Otherwise, fuzzing is continued.

Differential fuzzing either finds a counterexample, i.e., different behavior between the C and the Rust code, or reaches the timeout without finding such a counterexample.
Found counterexamples are fed back to the LLM with the same prompt as above.
In this work, not finding a counterexample within the time budget is used as indication for equivalence between the C and the Rust code and deemed a translation success. Although it is not a proof of equivalence, it is still a strong indication for it, given the thorough exploration of the input space by the fuzzer and the rather small size of the benchmark functions that we use in our experiments.
Stronger checks towards a formal equivalence proof could be used in the future for a productive system but are out of scope for this experimental study.

IV Experimental Setup
---------------------

This section details on the experimental setup: the benchmark, chosen LLMs, code perturbations, and the procedure.

### IV-A Characterization of the Benchmark

Our benchmark consists of 50 C files with 76 C functions.
Thirty of the files are internal automotive embedded code [[42](#bib.bib6)], ten files are from open-source code (also used in previous work [[5](#bib.bib7)]), and ten files come from competitive programming solutions (also used in previous work [[6](#bib.bib9), [43](#bib.bib15)]).
Due to the inclusion of internal code, we are unable to release the full dataset.
Keeping code internal has the benefit that LLMs should not have seen it during training.
All three sources of our benchmark originally consist of more than the used files.
We sample from the set of all files to get a manageable number of files for our experiments.
We use files across benchmarks to identify differences between automotive embedded code and typical open-source benchmarks to better gauge how reported results in literature would translate to our domain.

We give more details for each of the three groups included in our benchmark.
The automotive code includes functions from different domains and different layers in the AUTOSAR Classic architecture [[44](#bib.bib38)]. It contains low-level code, base software library code, and application-level control code. The largest share is hand-written code, but some generated files are also included (e.g., from AUTOSAR RTE).
The open-source code originates from two C libraries, one for audio processing and one for sound card emulation.
The competitive programming examples originate from a large scale data scrap used for unsupervised learning.
For more information about the open-source code, we refer to the original papers.
Table [I](#S4.T1 "TABLE I ‣ IV-A Characterization of the Benchmark ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System") shows metrics of the individual C files from our benchmark.
Overall, the files are small to medium in size (up to 296 lines of code). The table shows the overall metrics and the numbers for the internal files. Notably, the internal files are slightly smaller on average but have more control flow branches (CC).

TABLE I: Characteristics of benchmark files. NLOC excludes comments and empty lines; tokens is the number of tokens for GPT-3.5 Turbo; CC is the average cyclomatic complexity of functions.

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  | All Files | | | | Internal Files | | |
| Metric | min | avg | std. dev | max | avg | std. dev | max |
| LOC | 15 | 40.0 | 45.2 | 296 | 36.8 | 29.1 | 158 |
| NLOC | 7 | 28.9 | 38.1 | 249 | 25.9 | 22.7 | 135 |
| Tokens | 48 | 454.2 | 814.2 | 5716 | 417.9 | 345.6 | 1696 |
| CC | 1 | 2.4 | 2.3 | 13 | 4.3 | 4.2 | 13 |

### IV-B Used Models

We compare three very different models to study their impact on the C-to-Rust translation system:
(i) An old, powerful model — namely GPT-3.5 Turbo [[45](#bib.bib44)] — that was used extensively in previous work. It serves as a reference to compare against and see progress of recent (small) models.
(ii) A standard, commercial model — namely GPT-4o mini [[46](#bib.bib43)] — that is in widespread use due to its interesting cost-performance and availability characteristics.
(iii) A recent open model — namely Phi-4 [[20](#bib.bib40)] — as open models seem to track the performance of closed commercial models with some time delay, allow an even better cost-performance trade-off, and may be used locally by developers. All models in this paper are used with their default parameters, and we set the temperature to 0.7. We performed experiments outside the scope of this paper that showed that the temperature’s influence is negligible for a wide range of values in common models.

### IV-C Perturbations

Our prompts for the LLM consist of a simple instruction describing the translation task and C code to be translated (cf. Sec. [III](#S3 "III C-to-Rust Translation System ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")).
The C code can contain comments.
We apply perturbations to code and comments and want to evaluate robustness in real-world scenarios and not in adversarial settings.
Therefore, all perturbations need to ensure syntactical correctness, semantic equivalence, and real-world relevance.
We also differentiate between deterministic and stochastic perturbations because some perturbations deploy randomized strategies.
We strive for variety of perturbations and thus leverage previous work on levels of program transformations [[47](#bib.bib27)].
The six levels of program transformation that we tackle are (I) comments & indentation, (II) identifiers, (III) declarations, (IV) functions, (V) semantic equivalents, and (VI) decision logic & expressions.
The goal is to sample perturbations across levels to avoid biasing the results by overemphasizing particular kinds of perturbation.

On Level I, we use the existing perturbation strategies of round-trip translation (to and from German) and typo insertion for comments [[33](#bib.bib24)] as well as comment removal [[48](#bib.bib36)].
We add new perturbation strategies inserting further comments using an LLM and using existing formatters on the code indentation.
On Level II, we use typo insertion and changes of naming conventions for identifiers [[33](#bib.bib24)] as well as replacing identifiers with short ones like aa, bb, cc, and so on [[49](#bib.bib28)].
We newly use round-trip translation (to and from German) also for identifiers and add further changes to identifier naming conventions as well as trying to improve them with an LLM.
On Level III, we use constant insertion [[50](#bib.bib26)] and dead code insertion [[33](#bib.bib24), [48](#bib.bib36)] and add the insertion of function declarations for existing includes in the C code.
On Level IV, we use the extraction of code into functions using an LLM [[50](#bib.bib26)] and add changes to function signatures.
On Level V, we use swapping of for and while loops [[33](#bib.bib24), [50](#bib.bib26), [51](#bib.bib3), [48](#bib.bib36), [49](#bib.bib28)] and of conditions [[33](#bib.bib24), [51](#bib.bib3), [49](#bib.bib28)].
On Level VI, we use condition duplication [[51](#bib.bib3)] and add an application of DeMorgan’s law.

TABLE II: Counts of perturbations by level

|  |  |  |  |
| --- | --- | --- | --- |
| Level | Previous Work | | New |
| I | 8 | [[34](#bib.bib30)], [[33](#bib.bib24)], [[48](#bib.bib36)] | 6 |
| II | 8 | [[33](#bib.bib24)], [[49](#bib.bib28)] | 8 |
| III | 6 | [[50](#bib.bib26)], [[33](#bib.bib24)] | 3 |
| IV | 3 | [[50](#bib.bib26)] | 3 |
| V | 2 | [[50](#bib.bib26)], [[51](#bib.bib3)], [[33](#bib.bib24)], [[49](#bib.bib28)], [[48](#bib.bib36)] | 0 |
| VI | 3 | [[51](#bib.bib3)] | 1 |
| Total | 30 |  | 21 |

Table [II](#S4.T2 "TABLE II ‣ IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System") summarizes the used perturbations.
We use 30 perturbations from the aforementioned related works and 21 newly created ones.
Our newly created perturbations lead to a better distribution of perturbations across levels [[47](#bib.bib27), [50](#bib.bib26)].

### IV-D Procedure

We run our C-to-Rust translation system on all 50 files of the benchmark. If there is no acceptable result after at most five iterations of the inner feedback loop, the translation has failed; otherwise, it was successful. During the translation process, we track in which iteration which quality stage (i.e., compilable, linted, or fuzzed) was reached. Where not otherwise stated, a translation is only considered successful if differential fuzzing does not find any difference in behavior (“final result”). This also implies that all previous checks were successful. The whole process is run 20 times to allow for more representative pass@kk calculations.
For RQ2, we repeat these runs using different LLMs.
For RQ3, we additionally perform different perturbations on the input C code.

V Results
---------

In the following, we discuss our experimental results w.r.t. our three research questions.

### V-A RQ1: How do internal feedback loops and multiple runs influence performance?

TABLE III: Pass@5 Results Across Iteration Counts

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Result Type | ≤\leq\  1 | ≤\leq\  2 | ≤\leq\  3 | ≤\leq\  4 | ≤\leq\  5 |
| Compilation success | 0.88 | 0.98 | 0.98 | 1.00 | 1.00 |
| Final result | 0.69 | 0.78 | 0.78 | 0.78 | 0.79 |

In Table [III](#S5.T3 "TABLE III ‣ V-A RQ1: How do internal feedback loops and multiple runs influence performance? ‣ V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"), we show pass@55 for 20 experiments with GPT-4o mini for numbers of LLM invocations ii from at most one to at most five.
Results are shown both for compilation and fuzzing success. First, we can see that — as expected — compilation is a simpler task to achieve and reaches almost perfect success when leveraging feedback loops.
Second, there is a substantial drop to a successful translation (i.e., including fuzzing). Third, we can see that without a feedback loop, i.e., iteration count of at most one, there is a substantially reduced performance when compared to the use of a feedback loop (i.e., iteration count of at most two or more).
A single feedback loop iteration increases compilation and fuzzing success significantly. With further iterations of the loop (which become more involved and expensive), there are only slight performance improvements, such that from a price performance perspective, a single additional feedback loop seems like a practical approach.

Fig. 2: pass@kk performance versus sum of generated tokens: The curves show how solution success rates (from pass@11 to pass@55) improve with larger token budgets for increasing maximal iterations of inner feedback loop.

Fig. [2](#S5.F2 "Fig. 2 ‣ V-A RQ1: How do internal feedback loops and multiple runs influence performance? ‣ V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System") shows how cost in terms of token counts relates to different iteration counts ii, repetitions kk, and thus performance.
We can see that in all cases, it pays off to run the inner loop at least once.
This diminishes with ii at most two or more, and there it might often make more sense to just perform a new run of the complete translation system and thus increase kk.

To check for differences between internal and public files in our benchmark, we compare results across internal and external files in Fig. [3](#S5.F3 "Fig. 3 ‣ V-A RQ1: How do internal feedback loops and multiple runs influence performance? ‣ V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
It shows that our translation system has a 12% higher performance for external files in comparison with internal files for final result and at most five internal feedback loops.
We also observe that the inner loop only has an effect for the first iteration on internal files, while it still has a positive effect on external files. This might be due to the differences in length (cf. Sec. [IV-A](#S4.SS1 "IV-A Characterization of the Benchmark ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System")).

Fig. 3: pass@55 performance: Comparing internal benchmark files versus external benchmark files.

Let us detail on why translations fail. Fig. [4](#S5.F4 "Fig. 4 ‣ V-A RQ1: How do internal feedback loops and multiple runs influence performance? ‣ V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System") summarizes fails across all 20 runs with GPT-4o mini.
We can see the absolute counts which decrease over iterations, since we only run an additional iteration for previous fails.
Again, we can see a big difference between single iterations and ones with feedback:
For a single iteration, we may run into substantial compilation problems, but these mostly get resolved in the first feedback loop. There is continuous further reduction but much less notable than after the first iteration.

Fig. 4: Detailed analysis of which check fails the translation tasks for each iteration of the feedback loop.

Findings: The feedback loop significantly improves the translation success rate. The first loop iteration brings most benefit, up to 24%, while subsequent ones lead to minor improvements. In combination with repetitions, the feedback loop helps to achieve highest performance at additional cost.

### V-B RQ2: How does LLM selection impact performance?

Fig. [5](#S5.F5 "Fig. 5 ‣ V-B RQ2: How does LLM selection impact performance? ‣ V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System") shows the results of running our translation benchmark on three models: GPT-3.5 Turbo, GPT-4o mini, and Phi-4.
Here, we measure the pass@kk metric for different kk.
We can see three interesting points in the plot:
(i) For single iterations (solid lines), the two GPT models clearly outperform Phi-4.
(ii) For at most five iterations (dotted lines), Phi-4 performs better than the two GPT models in the region of four to eleven runs kk.
(iii) While Phi-4 plateaus, the two GPT models continuously improve with kk, showing that these models seem to have additional capacity for “creativity” in the sense of generating new solutions.
Additionally, let us have a look at the difference between the dotted lines (at most one iteration) and the solid lines (at most five iterations).
Across all models, we see a solid boost using a feedback loop.
This is especially true for Phi-4, which goes from clearly worst model to best model in the aforementioned region of four to eleven runs kk.

Fig. 5: pass@kk performance across three models for kk up to 20 runs. Different styles are used for varying iteration counts.

Let us now compare which files are correctly translated by each model across all runs performed.
The Venn diagram in Fig. [6](#S5.F6 "Fig. 6 ‣ V-B RQ2: How does LLM selection impact performance? ‣ V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System") shows that the different models mostly solved the same programs, but there are some differences that could be leveraged for increasing the solve rate even further.
Overall, we can see that across models, we can translate 46 programs, while the best model can translate only 44 files (GPT-3.5 Turbo).
Note that the absolute numbers per model correspond to pass@2020 in Fig. [5](#S5.F5 "Fig. 5 ‣ V-B RQ2: How does LLM selection impact performance? ‣ V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System") for the 50 files in our benchmark and the number across all three models corresponds to pass@6060 of 0.920.92.

Findings: There are significant differences between LLMs without a feedback loop: GPT-4o mini is ≈\approx 50% better than Phi-4 for pass@11. Feedback loops remediate the differences to a mere 13%.
Moreover, when using a combination of k∈[4,11]k\in[4,11] with feedback loops, Phi-4 becomes the best evaluated model.
Lastly, we can increase performance at additional cost until models plateau for high kk (≈\approx 10 for Phi-4, but >20>20 for both evaluated GPT models).

Fig. 6: Number of files that are successfully translated by different models (by at least one of 20 runs with 5 iterations each).

Our main study focus are feedback loops.
We focus on classical non-reasoning models, since they do not include (hidden) reasoning. Thus, we see a direct effect of feedback loops.
Nevertheless, we obviously are interested whether such results we see there also hold for reasoning models.
To this extent, we revisit Fig. [2](#S5.F2 "Fig. 2 ‣ V-A RQ1: How do internal feedback loops and multiple runs influence performance? ‣ V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"), i.e., a comparison of token effort versus performance, but particularly focus on pass@11 across different models for the inner feedback loop.
Additional to the pass@11 curve of GPT-4o mini, we show the corresponding curves for reasoning models o3-mini [[52](#bib.bib42)] and GPT-5 mini [[53](#bib.bib41)]333
For the reasoning models, we ran five experiments each..
As before we sum up all tokens, which for these models also include reasoning tokens.
We see several interesting differences in Fig. [7](#S5.F7 "Fig. 7 ‣ V-B RQ2: How does LLM selection impact performance? ‣ V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"):
First, we can see that reasoning models spend additional tokens on the first iteration (without feedback), hence they are shifted to the right.
We can see that this pays off, as the out-of-the-box performance of these models increases (hence the shift upwards). The newer the model, the better it fares.
Second, we can see that the trend of improvement with the inner feedback loop is consistent across models.
We can see a big benefit of the first feedback, which subsequently diminishes.
Third and most subtle is that the token differences across models reduces and for the last iteration, the most tokens are even spent for GPT-4o mini. This is because the better models do not actually start additional feedback rounds on files that they already successfully translated and thus use fewer tokens in additional iterations.

Fig. 7: pass@11 performance and iterations over token count for different reasoning and non-reasoning models.

Findings: The inner feedback loop significantly improves the translation success rate across all types of evaluated models whether non-reasoning or reasoning. Particularly, the first feedback provides a substantial boost with ≈\approx 20% improvement across all evaluated models.

### V-C RQ3: How do code perturbations affect performance?

Let us study code perturbations and their impact on translation system performance.
Fig. [8](#S5.F8 "Fig. 8 ‣ V-C RQ3: How do code perturbations affect performance? ‣ V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System") depicts a histogram of all runs for GPT-4o mini across all 51 perturbations associated to levels I to VI with six different colors.
The mean of runs without a perturbation, so-called Identity, is indicated by the dotted line.
Perturbations from most levels concentrate around that line.
Level IV appears particularly challenging, which is due to a single perturbation: LLMCodeExtraction. This perturbation uses an LLM to extract code blocks into functions.
We hypothesize that this perturbation adds more complexity to the control flow, leaving more room for errors in the translation.
For the sake of brevity, we omit our analysis where we compare LLMCodeExtraction against no perturbation (Identity) that supports this hypothesis.
Overall, most perturbations have little effect on the results compared to runs without perturbations, showing that GPT-4o mini is robust against most of our selected perturbations.

Fig. 8: Histogram of pass@55 for all runs on GPT-4o mini based on level association. Mean Identity results as a dotted line for reference.

As a follow-up experiment, we randomly sample sets of 20 perturbations (incl. Identity). We construct 10,000 of these random perturbation set samples.
Now, we aggregate the pass@kk values across the perturbations. First, we use the minimum value corresponding to a robust pass@kk as introduced in Sec. [II-D](#S2.SS4 "II-D Robustness ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
This is a pessimistic view, looking at the worst case.
In the original work [[33](#bib.bib24)], this is warranted for use cases where we cannot check the result for correctness.
However, for our translation system, we can check the results and select the “best” out of all samples.
Thus, second, we also compute an optimistic view by using the maximum across all perturbations for each file.
This best case leverages diversity of results using data augmentation [[49](#bib.bib28), [21](#bib.bib53)].

Fig. [9](#S5.F9 "Fig. 9 ‣ V-C RQ3: How do code perturbations affect performance? ‣ V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System") shows a histogram summarizing the pessimistic and optimistic results and provides an average view (computing mean pass@kk across all perturbations) as a reference.
As we can see, there is a wide gap between the pessimistic and the optimistic view.
This gap underlines the value of an automated oracle, since only such an oracle allows us to transfer from a pessimistic performance level to an optimistic one.

Finally, note that perturbations particularly help when using the feedback loop.
When we sample 20 random perturbations, the mean pass@55 across 10,000 such samples is basically the same as for Identity, when we use five iterations.
However, without iterations, we see a small decrease in pass@55 (by 0.01). This shows again the benefit of using feedback.

Fig. 9: pass@55 for 10,000 random samples of 20 translation runs: Distribution of min, mean and max pass@55.

Findings: GPT-4o mini is robust against code perturbations across almost all hierarchy levels.
Diversity of perturbations can be leveraged for data augmentation, improving pass@55 performance up to 9% from Identity runs.

VI Discussion
-------------

### VI-A Performance vs. C Code Characteristics

In our experiments, we observed that the translation task almost always succeeded for small files with low token count, while larger files remain a challenge.
Files with up to 500 GPT-4o mini tokens almost always succeeded, files with 500 to 1000 tokens sometimes succeeded, and files with more than 1000 tokens failed in most cases.
One large function is currently so complex that even reaching compilability can be seen as achievement.
How to deal with large, complex functions in terms of functional equivalence remains as future work.

### VI-B Detailed Error Analysis

In a few cases, the translation system fails. Table [IV](#S6.T4 "TABLE IV ‣ VI-B Detailed Error Analysis ‣ VI Discussion ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System") provides an overview of error cases across all experiments.
Some errors occur due to issues in the fuzzing setup, e.g., when some perturbations hinder the integration of the target program into the fuzzing harness. This is different for the second category, where we see an exception during the actual fuzzing runs. There are also a few errors in the translation system itself. Finally, we see issues when interfacing with LLMs (and LLM services).
Note that such issues in translation, especially w.r.t. fuzzing setup, are not uncommon, and higher numbers are reported in previous work [[5](#bib.bib7)].

TABLE IV: Distribution of error cases across different experiments. Largest errors per column are marked in bold.

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| |  | | --- | | Experiment | | |  | | --- | | Fuzzing | | Setup | | |  | | --- | | Fuzzing | | Exception | | |  | | --- | | Translation | | System | | |  | | --- | | LLM | | API | |
| Identity | 0.013 | 0.009 | 0.003 | 0.000 |
| Deterministic | 0.020 | 0.010 | 0.003 | 0.000 |
| Stochastic | 0.016 | 0.018 | 0.004 | 0.001 |

Let us focus on two interesting issues.
First, most errors for Identity are due to two particular internal files where for one fuzzing setup and for the other fuzzing runs fail (almost) always.
Deeper analysis revealed that the first failure is caused by specific type conversion issues in combination with annotations that the LLM may insert or not.
The second failure stems from the fact that the LLM sometimes translates function-like macros to Rust functions, which the fuzzer then cannot find in the C code.
Second, we see an increase in LLM API errors for stochastic perturbations. This is particularly due to several runs where the model rejects the translation with a BadRequestError, as a response triggered by a perturbation is filtered due to OpenAI’s content management policy.

What does not change across all perturbations is the mean number of iterations across all experiments. For each set of Identity, deterministic, and stochastic perturbation experiments, the mean number of iterations is 2.12.1.

### VI-C Threats to Validity

A threat to internal validity of the performance of the translation system is the impact of errors. This was discussed in detail in Sec. [VI-B](#S6.SS2 "VI-B Detailed Error Analysis ‣ VI Discussion ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
The random factor in LLM output may affect the results, however we accounted for this by running our experiments multiple times across various LLMs and code perturbations, and all experiments show consistent results.
Concerning external validity, the experiments were run on only 50 C files. However, (i) we focus on files that capture our target domain (embedded source code) and (ii) we sampled from different public and internal sources to increase coverage. Finally, the concrete results on the translation task may not generalize to other LLM-based tasks. They may not even generalize to translation tasks between other language pairs. However, the results do give an impression about the degree of influence of the different factors on LLM results when applied to code.

VII Conclusion
--------------

This paper evaluated the impact of different factors on translating code from C to Rust via an LLM-based code translation system.
The investigated factors were the influence of feedback loops and repetitions, LLM selection, and code perturbations, and the measured effect was translation performance in terms of compilability and equivalent behavior.
The LLM-based code translation system employs the generate-and-check pattern: Generated Rust code is validated through compilation and linting checks and behavioral equivalence testing using differential fuzzing.

We found that feedback loops and repetitions both significantly enhance translation success, for both non-reasoning and reasoning models.
The first iteration of the feedback loop typically has a higher impact, up to 24% improvement, than further iterations.
Different models yield varying performance: Among the non-reasoning models, GPT-4o mini performed best on the first attempt, while reasoning models have a higher initial performance at higher cost.
However, among non-reasoning models, feedback and repetitions boost Phi-4 from last place for pass@11 of the evaluated models, to first place for pass@55.
Generally, the differences between models are reduced by the translation system with feedback loop and repetitions.

We also explored the robustness of the translation system against code perturbations, revealing that most perturbations have a small impact on performance yet lead to higher diversity of the results.
Diversity is helpful in generate-and-check systems as it can boost the performance of systems when using feedback loops and repetitions.
While we focused on language translation, we assume that this pattern can be leveraged for many LLM-based software engineering use cases.
The results give insights for the development of LLM-based systems with respect to the benefits of choice of LLM and code perturbation robustness.

References
----------

* [1]
  X. Hou, Y. Zhao, Y. Liu, Z. Yang, K. Wang, L. Li, et al. (2024)
  Large language models for software engineering: A systematic literature review.
  ACM Trans. Softw. Eng. Methodol. 33 (8), pp. 220:1–220:79.
  External Links: [Document](https://dx.doi.org/10.1145/3695988)
  Cited by: [§I](#S1.p1.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§II-A](#S2.SS1.p1.1 "II-A Generative AI for Software Engineering ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§II-A](#S2.SS1.p2.1 "II-A Generative AI for Software Engineering ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [2]
  A. Fan, B. Gokkaya, M. Harman, M. Lyubarskiy, S. Sengupta, S. Yoo, and J. M. Zhang (2023)
  Large language models for software engineering: survey and open problems.
  In Proc. of Int’l Conf. on Software Engineering: Future of Software Engineering (ICSE-FoSE),
  pp. 31–53.
  External Links: [Document](https://dx.doi.org/10.1109/ICSE-FoSE59343.2023.00008)
  Cited by: [§I](#S1.p1.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§II-A](#S2.SS1.p1.1 "II-A Generative AI for Software Engineering ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§II-A](#S2.SS1.p2.1 "II-A Generative AI for Software Engineering ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [3]
  P. Rondon, R. Wei, J. Cambronero, J. Cito, A. Sun, S. Sanyam, M. Tufano, and S. Chandra (2025)
  Evaluating agent-based program repair at Google.
  In Proc. 47th Int’l Conf. on Software Engineering:
  Software Engineering in Practice, SEIP@ICSE 2025,
  pp. 365–376.
  Cited by: [§I](#S1.p1.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§II-A](#S2.SS1.p1.1 "II-A Generative AI for Software Engineering ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [4]
  N. Alshahwan, J. Chheda, A. Finogenova, B. Gokkaya, M. Harman, I. Harper, A. Marginean, S. Sengupta, and E. Wang (2024)
  Automated unit test improvement using large language models at Meta.
  In Proc. of 32nd Int’l Conf. on Foundations of Software Engineering,
  pp. 185–196.
  Cited by: [§I](#S1.p1.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§II-A](#S2.SS1.p1.1 "II-A Generative AI for Software Engineering ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [5]
  H. F. Eniser, H. Zhang, C. David, M. Wang, M. Christakis, B. Paulsen, J. Dodds, and D. Kroening (2024)
  Towards translating real-world code with LLMs: A study of translating to Rust.
  Vol. abs/2405.11514.
  Note: arXiv:2405.11514
  External Links: [Document](https://dx.doi.org/10.48550/ARXIV.2405.11514),
  2405.11514
  Cited by: [§I](#S1.p1.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§I](#S1.p2.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§I](#S1.p3.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§II-A](#S2.SS1.p1.1 "II-A Generative AI for Software Engineering ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§II-C](#S2.SS3.p2.1 "II-C C-to-Rust Translation ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§III](#S3.p1.1 "III C-to-Rust Translation System ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§IV-A](#S4.SS1.p1.1 "IV-A Characterization of the Benchmark ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§VI-B](#S6.SS2.p1.1 "VI-B Detailed Error Analysis ‣ VI Discussion ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [6]
  A. Z. H. Yang, Y. Takashima, B. Paulsen, J. Dodds, and D. Kroening (2024)
  VERT: verified equivalent Rust transpilation with few-shot learning.
  Vol. abs/2404.18852.
  Note: arXiv:2404.18852
  External Links: [Document](https://dx.doi.org/10.48550/ARXIV.2404.18852),
  2404.18852
  Cited by: [§I](#S1.p1.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§I](#S1.p2.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§II-A](#S2.SS1.p1.1 "II-A Generative AI for Software Engineering ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§II-B](#S2.SS2.p3.1 "II-B Generate-and-Check Pattern ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§II-C](#S2.SS3.p2.1 "II-C C-to-Rust Translation ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§III](#S3.p1.1 "III C-to-Rust Translation System ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§IV-A](#S4.SS1.p1.1 "IV-A Characterization of the Benchmark ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [7]
  H. Zhang, C. David, M. Wang, B. Paulsen, and D. Kroening (2025)
  Scalable, validated code translation of entire projects using large language models.
  Proc. ACM Program. Lang. 9 (PLDI), pp. 1616–1641.
  Cited by: [§I](#S1.p1.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§II-A](#S2.SS1.p1.1 "II-A Generative AI for Software Engineering ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [8]
  E. Paradis, K. Grey, Q. Madison, D. Nam, A. Macvean, V. Meimand, N. Zhang, B. Ferrari-Church, and S. Chandra (2025)
  How much does AI impact development speed? An enterprise-based randomized controlled trial.
  In Proc. 47th Int’l Conf. on Software Engineering:
  Software Engineering in Practice, SEIP@ICSE 2025,
  pp. 618–629.
  Cited by: [§I](#S1.p1.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [9]
  N. Perry, M. Srivastava, D. Kumar, and D. Boneh (2023)
  Do users write more insecure code with AI assistants?.
  In Proc. of Conf. on Computer and Comm. Security,
  pp. 2785–2799.
  Cited by: [§I](#S1.p1.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [10]
  N. Alshahwan, M. Harman, I. Harper, A. Marginean, S. Sengupta, and E. Wang (2024)
  Assured offline LLM-based software engineering.
  In Proc. of 2nd Int’l Workshop on Interpretability, Robustness, and Benchmarking in Neural Software Engineering,
  pp. 7–12.
  Cited by: [§I](#S1.p1.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [11]
  M. Shiraishi and T. Shinagawa (2024)
  Context-aware code segmentation for C-to-Rust translation using large language models.
  Vol. abs/2409.10506.
  Note: arXiv:2409.10506
  External Links: [Document](https://dx.doi.org/10.48550/ARXIV.2409.10506),
  2409.10506
  Cited by: [§I](#S1.p2.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§II-C](#S2.SS3.p2.1 "II-C C-to-Rust Translation ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§III](#S3.p1.1 "III C-to-Rust Translation System ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [12]
  J. Hong and S. Ryu (2025)
  Type-migrating C-to-Rust translation using a large language model.
  Empir. Softw. Eng. 30 (1), pp. 3.
  External Links: [Document](https://dx.doi.org/10.1007/S10664-024-10573-2)
  Cited by: [§I](#S1.p2.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§II-C](#S2.SS3.p2.1 "II-C C-to-Rust Translation ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§III](#S3.p1.1 "III C-to-Rust Translation System ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [13]
  R. Zhang, S. Zhang, and L. Xie (2026)
  A systematic exploration of C-to-Rust code translation based on large language models: prompt strategies and automated repair.
  Autom. Softw. Eng. 33 (1), pp. 21.
  External Links: [Document](https://dx.doi.org/10.1007/S10515-025-00570-0)
  Cited by: [§I](#S1.p2.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [14]
  DARPA (2024)
  TRACTOR: translating all C to Rust.
  Note: https://www.darpa.mil/research/programs/translating-all-c-to-rustAccessed: 2025-11
  Cited by: [§I](#S1.p2.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [15]
  J. Hong and S. Ryu (2025)
  Automatically translating C to Rust.
  Commun. ACM 68 (11), pp. 56–65.
  Cited by: [§I](#S1.p2.1 "I Introduction ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [16]
  C. E. Jimenez, J. Yang, A. Wettig, S. Yao, K. Pei, O. Press, et al. (2024)
  SWE-bench: can language models resolve real-world GitHub issues?.
  In 12th Int’l Conf. on Learning Representations (ICLR),
  Cited by: [§II-A](#S2.SS1.p1.1 "II-A Generative AI for Software Engineering ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [17]
  S. Miserendino, M. Wang, T. Patwardhan, and J. Heidecke (2025)
  SWE-Lancer: can frontier LLMs earn $1 million from real-world freelance software engineering?.
  Note: arXiv:2502.12115
  External Links: 2502.12115
  Cited by: [§II-A](#S2.SS1.p1.1 "II-A Generative AI for Software Engineering ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [18]
  I. Goodfellow, Y. Bengio, and A. Courville (2016)
  Deep learning.
   MIT Press.
  Note: <http://www.deeplearningbook.org>
  Cited by: [§II-A](#S2.SS1.p2.1 "II-A Generative AI for Software Engineering ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [19]
  A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, Ł. Kaiser, and I. Polosukhin (2017)
  Attention is all you need.
  Advances in neural information processing systems 30.
  Cited by: [§II-A](#S2.SS1.p2.1 "II-A Generative AI for Software Engineering ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [20]
  M. Abdin, J. Aneja, H. Behl, S. Bubeck, R. Eldan, S. Gunasekar, et al. (2024)
  Phi-4 technical report.
  Note: arXiv:2412.08905
  External Links: 2412.08905
  Cited by: [§II-A](#S2.SS1.p2.1 "II-A Generative AI for Software Engineering ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§IV-B](#S4.SS2.p1.1 "IV-B Used Models ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [21]
  C. Huyen (2025)
  AI engineering: building applications with foundation models.
   O’Reilly.
  Cited by: [§II-A](#S2.SS1.p2.1 "II-A Generative AI for Software Engineering ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§II-A](#S2.SS1.p3.1 "II-A Generative AI for Software Engineering ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§V-C](#S5.SS3.p2.1 "V-C RQ3: How do code perturbations affect performance? ‣ V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [22]
  P. Deligiannis, A. Lal, N. Mehrotra, R. Poddar, and A. Rastogi (2025)
  RustAssistant: using LLMs to fix compilation errors in Rust code.
  In Proc. 47th Int’l Conf. on Software Engineering (ICSE),
  pp. 3097–3109.
  Cited by: [§II-B](#S2.SS2.p3.1 "II-B Generate-and-Check Pattern ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [23]
  M. Chen, J. Tworek, H. Jun, Q. Yuan, H. P. de Oliveira Pinto, J. Kaplan, et al. (2021)
  Evaluating large language models trained on code.
  Vol. abs/2107.03374.
  Note: arXiv:2107.03374
  External Links: 2107.03374
  Cited by: [§II-B](#S2.SS2.p4.1 "II-B Generate-and-Check Pattern ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [24]
  Immunant (2018)
  C2Rust.
  Note: https://github.com/immunant/c2rustAccessed: 2025-11
  Cited by: [§II-C](#S2.SS3.p1.1 "II-C C-to-Rust Translation ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [25]
  M. Emre, R. Schroeder, K. Dewey, and B. Hardekopf (2021)
  Translating C to safer Rust.
  Proc. ACM Program. Lang. 5 (OOPSLA), pp. 1–29.
  External Links: [Document](https://dx.doi.org/10.1145/3485498)
  Cited by: [§II-C](#S2.SS3.p1.1 "II-C C-to-Rust Translation ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [26]
  A. Fromherz and J. Protzenko (2024)
  Compiling C to safe Rust, formalized.
  Vol. abs/2412.15042.
  Note: arXiv:2412.15042
  External Links: [Document](https://dx.doi.org/10.48550/ARXIV.2412.15042),
  2412.15042
  Cited by: [§II-C](#S2.SS3.p1.1 "II-C C-to-Rust Translation ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [27]
  J. Hong and S. Ryu (2024)
  Don’t write, but return: replacing output parameters with algebraic data types in C-to-Rust translation.
  Proc. ACM Program. Lang. 8 (PLDI), pp. 716–740.
  External Links: [Document](https://dx.doi.org/10.1145/3656406)
  Cited by: [§II-C](#S2.SS3.p1.1 "II-C C-to-Rust Translation ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [28]
  E. L. Malfa and M. Kwiatkowska (2022)
  The king is naked: on the notion of robustness for natural language processing.
  In 36th AAAI Conf. on Artificial Intelligence,
  pp. 11047–11057.
  External Links: [Document](https://dx.doi.org/10.1609/AAAI.V36I10.21353)
  Cited by: [§II-D](#S2.SS4.p1.1 "II-D Robustness ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [29]
  M. Omar, S. Choi, D. Nyang, and D. Mohaisen (2022)
  Robust natural language processing: recent advances, challenges, and future directions.
  IEEE Access 10, pp. 86038–86056.
  External Links: [Document](https://dx.doi.org/10.1109/ACCESS.2022.3197769)
  Cited by: [§II-D](#S2.SS4.p1.1 "II-D Robustness ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [30]
  S. Ahuja, D. Aggarwal, V. Gumma, I. Watts, A. Sathe, M. Ochieng, et al. (2024)
  MEGAVERSE: benchmarking large language models across languages, modalities, models and tasks.
  In Proc. of Conf. of the North American Chapter of
  the Assoc. for Comp. Linguistics: Human Language Technologies (NAACL 2024),
  pp. 2598–2637.
  External Links: [Document](https://dx.doi.org/10.18653/V1/2024.NAACL-LONG.143)
  Cited by: [§II-D](#S2.SS4.p1.1 "II-D Robustness ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [31]
  A. Modas (2022)
  Robustness and invariance properties of image classifiers.
  Vol. abs/2209.02408.
  Note: arXiv:2209.02408
  External Links: [Document](https://dx.doi.org/10.48550/ARXIV.2209.02408),
  2209.02408
  Cited by: [§II-D](#S2.SS4.p1.1 "II-D Robustness ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [32]
  P. Müller, A. Braun, and M. Keuper (2023)
  Classification robustness to common optical aberrations.
  In Int’l Conf. on Computer Vision (ICCV 2023),
  pp. 3634–3645.
  External Links: [Document](https://dx.doi.org/10.1109/ICCVW60793.2023.00391)
  Cited by: [§II-D](#S2.SS4.p1.1 "II-D Robustness ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [33]
  S. Wang, Z. Li, H. Qian, C. Yang, Z. Wang, M. Shang, et al. (2023)
  ReCode: robustness evaluation of code generation models.
  In Proc. of 61st Annual Meeting of Assoc. for Comp. Linguistics,
  pp. 13818ff (en).
  External Links: [Document](https://dx.doi.org/10.18653/v1/2023.acl-long.773)
  Cited by: [§II-D](#S2.SS4.p1.1 "II-D Robustness ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§IV-C](#S4.SS3.p2.1 "IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [TABLE II](#S4.T2.2.2.3 "In IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [TABLE II](#S4.T2.2.3.3 "In IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [TABLE II](#S4.T2.2.4.3 "In IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [TABLE II](#S4.T2.2.6.3 "In IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§V-C](#S5.SS3.p2.1 "V-C RQ3: How do code perturbations affect performance? ‣ V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [34]
  A. Mastropaolo, L. Pascarella, E. Guglielmi, M. Ciniselli, S. Scalabrino, R. Oliveto, and G. Bavota (2023)
  On the robustness of code generation techniques: an empirical study on GitHub Copilot.
  In 45th Int’l Conf. on Software Engineering (ICSE 2023),
  pp. 2149–2160.
  External Links: [Document](https://dx.doi.org/10.1109/ICSE48619.2023.00181)
  Cited by: [§II-D](#S2.SS4.p1.1 "II-D Robustness ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [TABLE II](#S4.T2.2.2.3 "In IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [35]
  M. Yan, J. Chen, J. M. Zhang, X. Cao, C. Yang, and M. Harman (2025)
  Robustness evaluation of code generation systems via concretizing instructions.
  Information and Software Technology 179.
  External Links: ISSN 0950-5849
  Cited by: [§II-D](#S2.SS4.p1.1 "II-D Robustness ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [36]
  C. Improta, P. Liguori, R. Natella, B. Cukic, and D. Cotroneo (2025)
  Enhancing robustness of AI offensive code generators via data augmentation.
  Emp. Software Eng. 30 (1), pp. 7 (en).
  External Links: ISSN 1382-3256, 1573-7616,
  [Document](https://dx.doi.org/10.1007/s10664-024-10569-y)
  Cited by: [§II-D](#S2.SS4.p1.1 "II-D Robustness ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [37]
  P. Michel, X. Li, G. Neubig, and J. M. Pino (2019)
  On evaluation of adversarial perturbations for sequence-to-sequence models.
  In Proc. of Conf. of the North American Chapter of the Assoc. for Computational Linguistics: Human Language Technologies, NAACL-HLT 2019, J. Burstein, C. Doran, and T. Solorio (Eds.),
  pp. 3103–3114.
  External Links: [Document](https://dx.doi.org/10.18653/V1/N19-1314)
  Cited by: [§II-D](#S2.SS4.p1.1 "II-D Robustness ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [38]
  J. Li, S. Ji, T. Du, B. Li, and T. Wang (2019)
  TextBugger: generating adversarial text against real-world applications.
  In 26th Annual Network and Distributed System Security Symposium (NDSS 2019),
  Cited by: [§II-D](#S2.SS4.p1.1 "II-D Robustness ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [39]
  M. Cheng, J. Yi, P. Chen, H. Zhang, and C. Hsieh (2020)
  Seq2Sick: evaluating the robustness of sequence-to-sequence models with adversarial examples.
  In Proc. 34th AAAI Conf. on Artificial Intelligence,
  pp. 3601–3608.
  External Links: [Document](https://dx.doi.org/10.1609/AAAI.V34I04.5767)
  Cited by: [§II-D](#S2.SS4.p1.1 "II-D Robustness ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [40]
  W. Wu, D. Arendt, and S. Volkova (2020)
  Evaluating neural machine comprehension model robustness to noisy inputs and adversarial attacks.
  Vol. abs/2005.00190.
  Note: arXiv:2005.00190
  Cited by: [§II-D](#S2.SS4.p1.1 "II-D Robustness ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [41]
  N. Boucher, I. Shumailov, R. Anderson, and N. Papernot (2022)
  Bad characters: imperceptible NLP attacks.
  In 43rd IEEE Symp. on Security and Privacy (SP 2022),
  pp. 1987–2004.
  External Links: [Document](https://dx.doi.org/10.1109/SP46214.2022.9833641)
  Cited by: [§II-D](#S2.SS4.p1.1 "II-D Robustness ‣ II Background and Related Work ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [42]
  J. Hecking-Harbusch, J. Quante, and M. Schlund (2024)
  Formal runtime error detection during development in the automotive industry.
  In Proc. 25th Int’l Conf. on Verification, Model Checking, and Abstract Interpretation,
  Lecture Notes in Computer Science, Vol. 14499, pp. 3–26.
  External Links: [Document](https://dx.doi.org/10.1007/978-3-031-50524-9%5F1)
  Cited by: [§IV-A](#S4.SS1.p1.1 "IV-A Characterization of the Benchmark ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [43]
  M. Szafraniec, B. Rozière, H. Leather, P. Labatut, F. Charton, and G. Synnaeve (2023)
  Code translation with compiler representations.
  In 11th Int’l Conf. on Learning Representations
  (ICLR 2023),
  Cited by: [§IV-A](#S4.SS1.p1.1 "IV-A Characterization of the Benchmark ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [44]
  AUTOSAR
  Automotive Open System Architecture, Classic Platform.
  Note: https://www.autosar.org/standards/classic-platformAccessed: 2025-11
  Cited by: [§IV-A](#S4.SS1.p2.1 "IV-A Characterization of the Benchmark ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [45]
  OpenAI (2023)GPT-3.5 Turbo fine-tuning and API updates(Website)
  Note: Accessed: 2025-11
  External Links: [Link](https://openai.com/index/gpt-3-5-turbo-fine-tuning-and-api-updates/)
  Cited by: [§IV-B](#S4.SS2.p1.1 "IV-B Used Models ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [46]
  OpenAI (2024)GPT-4o mini: advancing cost-efficient intelligence(Website)
  Note: Accessed: 2025-11
  External Links: [Link](https://openai.com/index/gpt-4o-mini-advancing-cost-efficient-intelligence/)
  Cited by: [§IV-B](#S4.SS2.p1.1 "IV-B Used Models ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [47]
  J.A.W. Faidhi and S.K. Robinson (1987)
  An empirical approach for detecting program similarity and plagiarism within a university programming environment.
  Computers & Education 11 (1), pp. 11–19 (en).
  External Links: ISSN 03601315,
  [Document](https://dx.doi.org/10.1016/0360-1315%2887%2990042-X)
  Cited by: [§IV-C](#S4.SS3.p1.1 "IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§IV-C](#S4.SS3.p3.1 "IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [48]
  W. Zhang, S. Guo, H. Zhang, Y. Sui, Y. Xue, and Y. Xu (2023)
  Challenging machine learning-based clone detectors via semantic-preserving code transformations.
  Trans. Software Eng. 49 (5), pp. 3052ff.
  External Links: [Document](https://dx.doi.org/10.1109/TSE.2023.3240118)
  Cited by: [§IV-C](#S4.SS3.p2.1 "IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [TABLE II](#S4.T2.2.2.3 "In IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [TABLE II](#S4.T2.2.6.3 "In IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [49]
  S. Yu, T. Wang, and J. Wang (2022)
  Data augmentation by program transformation.
  Journal of Systems and Software 190 (en).
  External Links: ISSN 01641212,
  [Document](https://dx.doi.org/10.1016/j.jss.2022.111304)
  Cited by: [§IV-C](#S4.SS3.p2.1 "IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [TABLE II](#S4.T2.2.3.3 "In IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [TABLE II](#S4.T2.2.6.3 "In IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§V-C](#S5.SS3.p2.1 "V-C RQ3: How do code perturbations affect performance? ‣ V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [50]
  H. Cheers, Y. Lin, and S. P. Smith (2019)
  SPPlagiarise: a tool for generating simulated semantics-preserving plagiarism of Java source code.
  In Proc. 10th Int’l Conf. on Software Eng. and Service Science,
  pp. 617ff.
  External Links: ISBN 978-1-72810-945-9,
  [Document](https://dx.doi.org/10.1109/ICSESS47205.2019.9040853)
  Cited by: [§IV-C](#S4.SS3.p2.1 "IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [§IV-C](#S4.SS3.p3.1 "IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [TABLE II](#S4.T2.2.4.3 "In IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [TABLE II](#S4.T2.2.5.3 "In IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [TABLE II](#S4.T2.2.6.3 "In IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [51]
  Y. Li, Y. Huo, Z. Jiang, R. Zhong, P. He, Y. Su, et al. (2024)
  Exploring the effectiveness of LLMs in automated logging statement generation: an empirical study.
  Trans. Software Eng. 50 (12), pp. 3188ff.
  External Links: [Document](https://dx.doi.org/10.1109/TSE.2024.3475375)
  Cited by: [§IV-C](#S4.SS3.p2.1 "IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [TABLE II](#S4.T2.2.6.3 "In IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System"),
  [TABLE II](#S4.T2.2.7.3 "In IV-C Perturbations ‣ IV Experimental Setup ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [52]
  OpenAI (2025)O3-mini(Website)
  Note: Accessed: 2025-11
  External Links: [Link](https://openai.com/index/openai-o3-mini/)
  Cited by: [§V-B](#S5.SS2.p4.1 "V-B RQ2: How does LLM selection impact performance? ‣ V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").
* [53]
  OpenAI (2025)Introducing GPT-5(Website)
  Note: Accessed: 2025-11
  External Links: [Link](https://openai.com/index/introducing-gpt-5/)
  Cited by: [§V-B](#S5.SS2.p4.1 "V-B RQ2: How does LLM selection impact performance? ‣ V Results ‣ Feedback Loops and Code Perturbations in LLM-based Software Engineering: A Case Study on a C-to-Rust Translation System").

Experimental support, please
[view the build logs](./2512.02567v2/__stdout.txt)
for errors. Generated by
[L
A
T
E
xml
![[LOGO]](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAsAAAAOCAYAAAD5YeaVAAAAAXNSR0IArs4c6QAAAAZiS0dEAP8A/wD/oL2nkwAAAAlwSFlzAAALEwAACxMBAJqcGAAAAAd0SU1FB9wKExQZLWTEaOUAAAAddEVYdENvbW1lbnQAQ3JlYXRlZCB3aXRoIFRoZSBHSU1Q72QlbgAAAdpJREFUKM9tkL+L2nAARz9fPZNCKFapUn8kyI0e4iRHSR1Kb8ng0lJw6FYHFwv2LwhOpcWxTjeUunYqOmqd6hEoRDhtDWdA8ApRYsSUCDHNt5ul13vz4w0vWCgUnnEc975arX6ORqN3VqtVZbfbTQC4uEHANM3jSqXymFI6yWazP2KxWAXAL9zCUa1Wy2tXVxheKA9YNoR8Pt+aTqe4FVVVvz05O6MBhqUIBGk8Hn8HAOVy+T+XLJfLS4ZhTiRJgqIoVBRFIoric47jPnmeB1mW/9rr9ZpSSn3Lsmir1fJZlqWlUonKsvwWwD8ymc/nXwVBeLjf7xEKhdBut9Hr9WgmkyGEkJwsy5eHG5vN5g0AKIoCAEgkEkin0wQAfN9/cXPdheu6P33fBwB4ngcAcByHJpPJl+fn54mD3Gg0NrquXxeLRQAAwzAYj8cwTZPwPH9/sVg8PXweDAauqqr2cDjEer1GJBLBZDJBs9mE4zjwfZ85lAGg2+06hmGgXq+j3+/DsixYlgVN03a9Xu8jgCNCyIegIAgx13Vfd7vdu+FweG8YRkjXdWy329+dTgeSJD3ieZ7RNO0VAXAPwDEAO5VKndi2fWrb9jWl9Esul6PZbDY9Go1OZ7PZ9z/lyuD3OozU2wAAAABJRU5ErkJggg==)](https://math.nist.gov/~BMiller/LaTeXML/).

Instructions for reporting errors
---------------------------------

We are continuing to improve HTML versions of papers, and your feedback helps enhance accessibility and mobile
support. To report errors in the HTML that will help us improve conversion and rendering, choose any of the
methods listed below:

* Click the "Report Issue" () button, located in the page header.

**Tip:** You can select the relevant text first, to include it in your report.

Our team has already identified [the following issues](https://github.com/arXiv/html_feedback/issues). We appreciate your time reviewing and reporting rendering errors we
may not have found yet. Your efforts will help us improve the HTML versions for all readers, because disability
should not be a barrier to accessing research. Thank you for your continued support in championing open access for
all.

Have a free development cycle? Help support accessibility at arXiv! Our collaborators at LaTeXML maintain a [list of packages that need conversion](https://github.com/brucemiller/LaTeXML/wiki/Porting-LaTeX-packages-for-LaTeXML), and welcome [developer contributions](https://github.com/brucemiller/LaTeXML/issues).

We gratefully acknowledge support from our [**major funders**](https://info.arxiv.org/about/major_funders.html),
[**member institutions**](https://info.arxiv.org/about/ourmembers.html), ,
and all contributors.

[About](https://info.arxiv.org/about)
[Help](https://info.arxiv.org/help)
[Contact](https://info.arxiv.org/help/contact.html)
[Subscribe](https://info.arxiv.org/help/subscribe.html)
[Copyright](https://info.arxiv.org/help/license/index.html)
[Privacy](https://info.arxiv.org/help/policies/privacy_policy.html)
[Accessibility](https://info.arxiv.org/help/web_accessibility.html)
[Operational Status (opens in new tab)](https://status.arxiv.org/)