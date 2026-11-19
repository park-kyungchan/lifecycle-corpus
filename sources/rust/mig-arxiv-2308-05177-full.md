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
 [Back to Abstract](/abs/2308.05177v1 "Back to abstract page")
[Download PDF](/pdf/2308.05177v1 "Download PDF") 
Contents

Reading mode

Colour theme

1. [Abstract.](#abstract1 "In Fixing Rust Compilation Errors using LLMs")
2. [1 Introduction](#S1 "In Fixing Rust Compilation Errors using LLMs")
   1. [Contributions](#S1.SS0.SSS0.Px1 "In 1. Introduction ‣ Fixing Rust Compilation Errors using LLMs")
3. [2 Overview](#S2 "In Fixing Rust Compilation Errors using LLMs")
   1. [2.1 Scope](#S2.SS1 "In 2. Overview ‣ Fixing Rust Compilation Errors using LLMs")
   2. [2.2 Overview of the RustAssistant pipeline](#S2.SS2 "In 2. Overview ‣ Fixing Rust Compilation Errors using LLMs")
4. [3 RustAssistant Implementation](#S3 "In Fixing Rust Compilation Errors using LLMs")
   1. [Inner loop for fixing an input error](#S3.SS0.SSS0.Px1 "In 3. RustAssistant Implementation ‣ Fixing Rust Compilation Errors using LLMs")
   2. [Prompt construction (instantiate\_prompt)](#S3.SS0.SSS0.Px2 "In 3. RustAssistant Implementation ‣ Fixing Rust Compilation Errors using LLMs")
   3. [LLM invocation (invoke\_llm)](#S3.SS0.SSS0.Px3 "In 3. RustAssistant Implementation ‣ Fixing Rust Compilation Errors using LLMs")
5. [4 Rust Error Dataset](#S4 "In Fixing Rust Compilation Errors using LLMs")
6. [5 Evaluation](#S5 "In Fixing Rust Compilation Errors using LLMs")
   1. [LLM Configuration](#S5.SS0.SSS0.Px1 "In 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs")
   2. [Summary.](#S5.SS0.SSS0.Px2 "In 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs")
7. [6 Threats to Validity](#S6 "In Fixing Rust Compilation Errors using LLMs")
   1. [Internal Threats](#S6.SS0.SSS0.Px1 "In 6. Threats to Validity ‣ Fixing Rust Compilation Errors using LLMs")
   2. [External Threats](#S6.SS0.SSS0.Px2 "In 6. Threats to Validity ‣ Fixing Rust Compilation Errors using LLMs")
8. [7 Related Work](#S7 "In Fixing Rust Compilation Errors using LLMs")
9. [8 Conclusions](#S8 "In Fixing Rust Compilation Errors using LLMs")
10. [References](#bib "In Fixing Rust Compilation Errors using LLMs")

[License: arXiv.org perpetual non-exclusive license](https://info.arxiv.org/help/license/index.html#licenses-available)

arXiv:2308.05177v1 [cs.SE] 09 Aug 2023

Fixing Rust Compilation Errors using LLMs
=========================================

Pantazis Deligiannis
Affiliation: Microsoft Research, Redmond, WA, USA
email: [pdeligia@microsoft.com](mailto:pdeligia@microsoft.com)
, 
Akash Lal
Affiliation: Microsoft Research, Bengaluru, India
email: [akashl@microsoft.com](mailto:akashl@microsoft.com)
, 
Nikita Mehrotra
Affiliation: Microsoft Research, Bengaluru, India
email: [t-nmehrotra@microsoft.com](mailto:t-nmehrotra@microsoft.com)
 and 
Aseem Rastogi
Affiliation: Microsoft Research, Bengaluru, India
email: [aseemr@microsoft.com](mailto:aseemr@microsoft.com)

###### Abstract.

The Rust programming language, with its safety guarantees, has established itself as a
viable choice for low-level systems programming language over the traditional, unsafe
alternatives like C/C++. These guarantees come from a strong ownership-based type system, as
well as primitive support for features like closures, pattern matching, etc., that make
the code more concise and amenable to reasoning. These unique Rust features also
pose a steep learning curve for programmers.

This paper presents a tool called RustAssistant that leverages the emergent capabilities
of Large Language Models (LLMs) to automatically suggest fixes for Rust
compilation errors. RustAssistant uses a careful combination of prompting techniques as
well as iteration with an LLM to deliver high accuracy of fixes. RustAssistant is able
to achieve an impressive peak accuracy of roughly 74%74\% on real-world
compilation errors in popular open-source Rust repositories.
We plan to release our dataset of Rust compilation errors to enable further research.

1. Introduction
---------------

The emergence of Large Language Models (LLMs) and their code comprehension
capabilities is disrupting the way we build, maintain, and deploy software
systems. LLMs are rapidly becoming an integral part of the workflow, starting
from software development ([GitHub, 2022](#bib.bib11)), testing ([GitHub, 2023](#bib.bib12)),
repair and debugging ([Emery Berger, 2023](#bib.bib7); [Joshi et al., 2022](#bib.bib23); [Jin et al., 2023](#bib.bib22); [Pearce et al., 2023](#bib.bib45); [Pearce et al., 2021](#bib.bib44); [Prenner et al., 2022](#bib.bib46); [Xia et al., 2023b](#bib.bib67); [Fan et al., 2023a](#bib.bib8)),
to how the users interact with the software ([Microsoft, 2023a](#bib.bib33); [Microsoft, 2023b](#bib.bib34)).

LLMs are large models, that have been trained on vast amount of public data,
including open-source
code ([OpenAI, 2023b](#bib.bib41); [OpenAI, 2023](#bib.bib42); [Touvron et al., 2023a](#bib.bib58); [Touvron et al., 2023b](#bib.bib59); [Anil et al., 2023](#bib.bib3)).
The promise of LLMs is
that, without any need for fine-tuning the model for the task at hand, one can
interact with them using natural language prompts and get them to follow
the instructions to accomplish the task. Using prompt engineering to study and
harness the novel emergent behaviors of LLMs has become an active area of
research ([Saparov and He, 2023](#bib.bib53); [Nashid et al., 2023](#bib.bib37)).

In this paper, we consider the task of fixing Rust ([Rust Team, 2023a](#bib.bib48)) compilation
errors using LLMs. Rust, with its safety guarantees, has established itself as a
viable choice for low-level systems programming language over the traditional, unsafe
alternatives like C/C++. Rust enjoys strong support from both the open-source
community (e.g., support for Rust in the Linux kernel ([Linux kernel development community, 2020](#bib.bib27)),
voted as the most loved language in the Stack Overflow survey ([Stack Overflow, 2021](#bib.bib55)))
and technology companies alike ([Mark Russinovich, 2023](#bib.bib30); [AWS, 2022](#bib.bib4)).

The Rust typechecker, with a novel borrow checker at its core,
ensures that the Rust programs are free of memory-safety errors and data races
that have plagued low-level systems for decades111
A Microsoft study found that
∼70%\sim 70\% of the vulnerabilities Microsoft assigns a CVE each year continue to be
memory safety issues ([MSRC Team, 2023](#bib.bib36))..
The main idea is that every value is used linearly and
has exactly one owner. A value may be borrowed using references—there may
exist multiple immutable borrows or a single, exclusive mutable borrow for a value
at any point in the program. In addition, Rust has primitive support for features like
closures, pattern matching, etc., that make the code more concise and amenable
to reasoning.

[⬇](data:text/plain;base64,c3RydWN0IEZvbyB7IG1hcDogUndMb2NrJDwkSGFzaE1hcCQ8JFN0cmluZywgQmFyJD4kJD4kIH0KCmltcGwgRm9vIHsKICBwdWIgZm4gZ2V0KCZzZWxmLCBrZXk6IFN0cmluZykgJFxyaWdodGFycm93JCAmQmFyIHsKICAgIHNlbGYubWFwLndyaXRlKCkudW53cmFwKCkuZW50cnkoa2V5KS5vcl9pbnNlcnQoQmFyOjpuZXcoKSkKICB9Cn0=)

15
struct Foo { map: RwLock<<HashMap<<String, Bar>>>> }

16

17
impl Foo {

18
 pub fn get(&self, key: String) →\rightarrow &Bar {

19
 self.map.write().unwrap().entry(key).or\_insert(Bar::new())

20
 }

21
}

Figure 1. Snippet from a Stack Overflow question

However, this also means that there is a steep learning curve for programmers
coming to Rust from the traditional C/C++ background. Although Rust tooling
(compiler error messages, IDE support ([Rust Analyzer Team, 2020](#bib.bib47))) is well-designed to help programmers
understand and fix the compilation errors, they can still be intimidating for
Rust beginners. A recent survey by the Rust team ([Rust Team, 2023e](#bib.bib52)), for example,
reports that 83%83\% of the responders who adopted Rust at work found it to be
challenging. Though adopting a new language and its ecosystem is always
challenging, 27%27\% of the responders also say
that using Rust is at times a struggle.

Consider, for example,
Figure [1](#S1.F1 "Figure 1 ‣ 1. Introduction ‣ Fixing Rust Compilation Errors using LLMs") showing snippet from a Stack Overflow
question ([jeromefroe, 2016](#bib.bib17))
about the following error that the Rust compiler emits on this code:

[⬇](data:text/plain;base64,ICBlcnJvcltFMDUxNV06IGNhbm5vdCByZXR1cm4gdmFsdWUgcmVmZXJlbmNpbmcgdGVtcG9yYXJ5IHZhbHVlCiAgLS0+IHNyYy9leGFtcGxlLnJzOjIxOjQKICAgICAgIHwKICAyMSB8ICAgICBzZWxmLm1hcC53cml0ZSgpLnVud3JhcCgpLmVudHJ5KGtleSkub3JfaW5zZXJ0KEJhcjo6bmV3KCkpCiAgICAgICB8ICAgICAtLS0tLS0tLS0tLS0tLS0tLS0tXl5eXl5eXl5eXl5eXl5eXl5eXl5eXl5eXgogICAgICAgfCAgICAgfAogICAgICAgfCAgICAgcmV0dXJucyBhIHZhbHVlIHJlZmVyZW5jaW5nIGRhdGEgb3duZWQgYnkgdGhlIGN1cnJlbnQgZnVuY3Rpb24KICAgICAgIHwgICAgIHRlbXBvcmFyeSB2YWx1ZSBjcmVhdGVkIGhlcmU=)

error[E0515]: cannot return value referencing temporary value

–> src/example.rs:21:4

|

21 | self.map.write().unwrap().entry(key).or\_insert(Bar::new())

| ——————-^^^^^^^^^^^^^^^^^^^^^^^^^

| |

| returns a value referencing data owned by the current function

| temporary value created here

Fixing this error is not straightforward. For non-experts, making sense of the Rust borrow checking rules,
especially with mutex and concurrency can be daunting. And even if the solution is conceptually
clear to the experts, they still need to know about the Rust libraries to use for the
fix (we get back to the example in Section [2](#S2 "2. Overview ‣ Fixing Rust Compilation Errors using LLMs")).

#### Contributions

We present RustAssistant, an LLM-based tool for automatically fixing Rust compilation errors.
RustAssistant is a command-line tool that given a filesystem path of a Rust development,
potentially containing build errors, iterates with an LLM
to fix those errors and generate patches.
RustAssistant specializes prompt construction for the purpose of fixing compilation errors, and
uses a novel changelog format in order to harness
the LLM capabilities (Section [3](#S3 "3. RustAssistant Implementation ‣ Fixing Rust Compilation Errors using LLMs")).

To evaluate RustAssistant, we built a dataset of Rust compilation errors collected
from three different sources: (a) 270 micro-benchmarks that we have written
ourselves, covering 270/506 official Rust error codes ([Rust Team, 2023d](#bib.bib51)),
(b) 50 Rust programs collected from Stack Overflow questions, and
(c) 182 GitHub commits with compilation errors from the top-100 Rust crates from
crates.io (Section [4](#S4 "4. Rust Error Dataset ‣ Fixing Rust Compilation Errors using LLMs")).

Using RustAssistant and our dataset, we systematically study and evaluate capabilities of
two LLMs, GPT-3.5 ([OpenAI, 2023b](#bib.bib41)) and GPT-4 ([OpenAI, 2023](#bib.bib42)),
for fixing Rust compilation
errors. With GPT-4, we find that RustAssistant is able to fix 92.59%92.59\% of the micro-benchmarks,
72%72\% of the Stack Overflow programs, and 73.63%73.63\% of the GitHub commits. We also
find that GPT-4 performs better than GPT-3.5 in the task. We report on several
ablation studies, to investigate the impact of algorithmic and
prompting variations (Section [5](#S5 "5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs")).

We also demonstrate the
generalizability of RustAssistant on errors beyond compilation errors. We show that
RustAssistant, with minor prompt modifications, can handle linter errors generated by
Rust Clippy, one of the most popular static analysis tool for Rust
([Rust Team, 2023b](#bib.bib49)). RustAssistant achieves an accuracy of 75%75\% on the top-10 Rust crates
for fixing Clippy-reported errors, which is almost 2.42.4 times better fix rate
than Clippy’s own auto-fix feature.

We plan to open-source both our dataset as well as the implementation of RustAssistant.

2. Overview
-----------

In this section we describe the scope of our work and walk through the RustAssistant pipeline using the example from Section [1](#S1 "1. Introduction ‣ Fixing Rust Compilation Errors using LLMs").

### 2.1. Scope

Our goal is to build a toolchain and systematically evaluate the capabilities of LLMs for
generating fixes for Rust compilation errors. These fixes must pass the
compiler and must also retain the intended semantics of the code. The
former is an objective criterion while the latter is subjective. Since the code that we start with
is not even well-typed, let alone have a well-defined semantics, one requires
external judgement to assess the quality of a fix. In the evaluation of RustAssistant (Section [5](#S5 "5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs")), we either rely on test cases
(fix must build and pass the test) or a comparison with the actual fix made by a
developer to establish quality.

We focus on fixing code-related issues and, thus, consider editing only the
Rust source files (i.e., files with .rs extension).
Errors that require changing a configuration
(e.g., adding a package to a .toml file) are currently out of scope.
We also do not consider errors related to the use of the unsafe keyword, which
provides an escape hatch from the typechecker.

### 2.2. Overview of the RustAssistant pipeline

The code snippet in Figure [1](#S1.F1 "Figure 1 ‣ 1. Introduction ‣ Fixing Rust Compilation Errors using LLMs") contains struct Foo, which
maintains a HashMap mapping String keys to Bar values. The hashmap is
concurrency-protected with a RwLock, a locking mechanism in Rust that allows multiple
readers but at-most one writer at a time. The programmer’s intent in the function
get is to return a reference to the value mapped to key in the hashmap.

The implementation of get first calls RwLock::write, a blocking call that
returns a guarded, exclusive, write access to the object protected by the lock, in this
case the hashmap. The write access is released
as the guard goes out-of-scope, e.g., when the function call returns.
The function then proceeds to read the value of key, and return a reference to
the read value. When this code is compiled with Rust, the compiler complains with the
error shown in Section [1](#S1 "1. Introduction ‣ Fixing Rust Compilation Errors using LLMs").

Rust maintains a list of all the error codes that can be emitted by the
compiler ([Rust Team, 2023d](#bib.bib51)). Here the
the error code is [E0515](https://doc.rust-lang.org/error_codes/E0515.html) on line 21, meaning that the function is trying to return
reference to a local variable. The error comes from the Rust borrow checker.
The returned reference, which is derived from the mutex owned hashmap, escapes the function scope,
and therefore, outlives the mutex guard lifetime—a violation of the borrow checking rules.

Let’s see how RustAssistant fixes the code. RustAssistant first invokes the Rust compiler on
the input code and collects the error message. It then
feeds the code and the compilation error, along with instructions in a prompt, to
the LLM. RustAssistant is parametric in the choice of LLM; we show the interactions with GPT-4 in this
section. Figure [2](#S2.F2 "Figure 2 ‣ 2.2. Overview of the RustAssistant pipeline ‣ 2. Overview ‣ Fixing Rust Compilation Errors using LLMs") shows the output of GPT-4. The output
contains the suggested fix in text, and a form of changelog. RustAssistant prompts the
LLM to use this specific format; we explain the LLM prompt
and the output format in detail in the next section.

The suggested fix is to change the return type of get to Arc<Bar>, and also
insert Arc<Bar> in the hashmap.
Arc in Rust is an atomically reference-counted, thread-safe pointer.
With this change, the get
function can return a copy of the value, an Arc pointer that points to the same
heap location as the value in the map (clone creates the copy).

[⬇](data:text/plain;base64,Q2hhbmdlTG9nOjFAc3JjL2V4YW1wbGUucnMKRml4RGVzY3JpcHRpb246IENoYW5nZSB0aGUgcmV0dXJuIHR5cGUgb2YgdGhlICdnZXQnIG1ldGhvZCB0byByZXR1cm4gYW4KQXJjPEJhcj4gYW5kIHdyYXAgdGhlIEJhciBpbiBhbiBBcmMgd2hlbiBpbnNlcnRpbmcgaXQgaW50byB0aGUgSGFzaE1hcC4KPEBPcmlnaW5hbENvZGVAPkAxOS0yMzoKWzE5XSBpbXBsIEZvbyB7ClsyMF0gICBwdWIgZm4gZ2V0KCZzZWxmLCBrZXk6IFN0cmluZykgJFxyaWdodGFycm93JCAmQmFyIHsKWzIxXSAgICAgc2VsZi5tYXAud3JpdGUoKS51bndyYXAoKS5lbnRyeShrZXkpLm9yX2luc2VydChCYXI6Om5ldygpKQpbMjJdICAgfQpbMjNdIH0KPEBGaXhlZENvZGVAPkAxOS0yNDoKWzE5XSBpbXBsIEZvbyB7ClsyMF0gICBwdWIgZm4gZ2V0KCZzZWxmLCBrZXk6IFN0cmluZykgJFxyaWdodGFycm93JCBzdGQ6OnN5bmM6OkFyYzxCYXI+IHsKWzIxXSAgICAgc2VsZi5tYXAud3JpdGUoKS51bndyYXAoKS5lbnRyeShrZXkpLm9yX2luc2VydF93aXRoKApbMjJdICAgICAgIHx8IHN0ZDo6c3luYzo6QXJjOjpuZXcoQmFyOjpuZXcoKSkpLmNsb25lKCkKWzIzXSAgIH0KWzI0XSB9)

ChangeLog:1@src/example.rs

FixDescription: Change the return type of the ’get’ method to return an

Arc<Bar> and wrap the Bar in an Arc when inserting it into the HashMap.

OriginalCode@19-23:

[19] impl Foo {

[20] pub fn get(&self, key: String) →\rightarrow &Bar {

[21] self.map.write().unwrap().entry(key).or\_insert(Bar::new())

[22] }

[23] }

FixedCode@19-24:

[19] impl Foo {

[20] pub fn get(&self, key: String) →\rightarrow std::sync::Arc<Bar> {

[21] self.map.write().unwrap().entry(key).or\_insert\_with(

[22] || std::sync::Arc::new(Bar::new())).clone()

[23] }

[24] }

Figure 2. Output of RustAssistant.

[⬇](data:text/plain;base64,ICAgZXJyb3JbRTAzMDhdOiBtaXNtYXRjaGVkIHR5cGVzCiAgIC0tPiBzcmMvZXhhbXBsZS5yczoyMjo2CiAgICAgICAgfAogICAyMiB8ICAgICAgIHx8IHN0ZDo6c3luYzo6QXJjOjpuZXcoQmFyOjpuZXcoKSkpLmNsb25lKCkKICAgICAgICB8ICAgICAgICAgXl5eXl5eXl5eXl5eXl5eXl5eXl5eXl5eXgogICAgICAgIHwgICAgICAgICBleHBlY3RlZCBzdHJ1Y3QgYEJhcmAsIGZvdW5kIHN0cnVjdCBgQXJj)

error[E0308]: mismatched types

–> src/example.rs:22:6

|

22 | || std::sync::Arc::new(Bar::new())).clone()

| ^^^^^^^^^^^^^^^^^^^^^^^^^

| expected struct ‘Bar‘, found struct ‘Arc

Figure 3. Error after the first fix suggested by RustAssistant

RustAssistant parses this LLM output, applies the suggested patch to the code, and
compiles the program again.
This time, the Rust compiler complains with the error shown in Figure [3](#S2.F3 "Figure 3 ‣ 2.2. Overview of the RustAssistant pipeline ‣ 2. Overview ‣ Fixing Rust Compilation Errors using LLMs").

The error is about the mismatch between the declared type of
hashmap, mapping String keys to Bar values, and the usage of it as a map
from String keys to Arc<Bar> values—indeed, the previous patch did not fix the
declaration of the hashmap.

RustAssistant sends the code and the error to the LLM again. In this instance, GPT-4
responds with the following fix, correctly suggesting to change the type of map.

[⬇](data:text/plain;base64,Q2hhbmdlTG9nOjFAc3JjL2V4YW1wbGUucnMKRml4RGVzY3JpcHRpb246IENoYW5nZSB0aGUgdHlwZSBvZiB2YWx1ZXMgc3RvcmVkIGluIHRoZSBIYXNoTWFwIHRvIEFyYzxCYXI+Lgo8QE9yaWdpbmFsQ29kZUA+QDE2LTE2OgpbMTZdICAgbWFwOiBSd0xvY2s8SGFzaE1hcDxTdHJpbmcsIEJhcj4+CjxARml4ZWRDb2RlQD5AMTYtMTY6ClsxNl0gICBtYXA6IFJ3TG9jazxIYXNoTWFwPFN0cmluZywgc3RkOjpzeW5jOjpBcmM8QmFyPj4=)

ChangeLog:1@src/example.rs

FixDescription: Change the type of values stored in the HashMap to Arc<Bar>.

OriginalCode@16-16:

[16] map: RwLock<HashMap<String, Bar>>

FixedCode@16-16:

[16] map: RwLock<HashMap<String, std::sync::Arc<Bar>>

RustAssistant parses the output, applies the patch to the code, and invokes the Rust
compiler again. This time the compiler succeeds and the tool returns.
Using Arc is also the accepted Stack Overflow
answer for this question ([jeromefroe, 2016](#bib.bib17)).

3. RustAssistant Implementation
-------------------------------

Algorithm 1  The RustAssistant algorithm.

1:
mm: LLM, NN: Number of completions

2:
projectproject: Rust project

3:
errs←𝖼𝗁𝖾𝖼𝗄⁡(project)errs\leftarrow\mathsf{check}(project)

4:
while errs≠∅errs\not=\emptysetdo

5:
  e←𝖼𝗁𝗈𝗈𝗌𝖾\_𝖺𝗇𝗒(errs)e\leftarrow\mathsf{choose\\_any}(errs)

6:
  g←{e}g\leftarrow\{e\}

7:
  snap←projectsnap\leftarrow project

8:
  while g≠∅g\not=\emptysetdo

9:
   e′←𝖼𝗁𝗈𝗈𝗌𝖾\_𝖺𝗇𝗒(g)e^{\prime}\leftarrow\mathsf{choose\\_any}(g)

10:
   p←𝗂𝗇𝗌𝗍𝖺𝗇𝗍𝗂𝖺𝗍𝖾\_𝗉𝗋𝗈𝗆𝗉𝗍(e′)p\leftarrow\mathsf{instantiate\\_prompt}(e^{\prime})

11:
   n←𝗂𝗇𝗏𝗈𝗄𝖾\_𝗅𝗅𝗆(m,p,N)n\leftarrow\mathsf{invoke\\_llm}(m,p,N)

12:
   c←𝖻𝖾𝗌𝗍\_𝖼𝗈𝗆𝗉𝗅𝖾𝗍𝗂𝗈𝗇(project,n)c\leftarrow\mathsf{best\\_completion}(project,n)

13:
   project←𝖺𝗉𝗉𝗅𝗒\_𝗉𝖺𝗍𝖼𝗁(project,c)project\leftarrow\mathsf{apply\\_patch}(project,c)

14:
   g←𝖼𝗁𝖾𝖼𝗄⁡(project)−errsg\leftarrow\mathsf{check}(project)-errs

15:
   if 𝗀𝗂𝗏𝖾𝗎𝗉⁡()\mathsf{giveup()}then

16:
     project←snapproject\leftarrow snap

17:
     break

18:
   end if

19:
  end while

20:
  errs←𝖼𝗁𝖾𝖼𝗄⁡(project)errs\leftarrow\mathsf{check}(project)

21:
end while

RustAssistant is a command-line tool that takes as input the filesystem path to
a Rust project, potentially with errors. For instance, the project may have
compilation errors, reported by the Rust compiler, or linting errors
reported by a tool like Rust Clippy ([Rust Team, 2023b](#bib.bib49)).
We keep the notion of the underlying checker (Rust compiler or clippy) and
the errors (build errors or lint errors) abstract in this section.
RustAssistant parses the project to build an in-memory
index of the Rust source files. The index allows RustAssistant to retrieve the contents
of the files, edit them, or even revert them to a previous state.

RustAssistant must handle the complexities of fixing errors in real-world scenarios.
Source files can be large relative to the LLM prompt sizes that were available to us
(maximum of 3232K tokens, for GPT-4), and most of the code in a file might not
be relevant to a reported error any way. RustAssistant, therefore, performs localization for each error to
identify relevant parts of the source code and presents only those parts to the
LLM, i.e., a single prompt may contain multiple code snippets. This
implies that we need a way of parsing the LLM response to know which change
needs to be applied where. We tried a naive approach where we asked the LLM to
simply give us the revised code snippets. This approach did not work in our
real-world evaluation. As Section [5](#S5 "5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs") will show
(Table [4](#S5.T4 "Table 4 ‣ LLM Configuration ‣ 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs")),
the accuracy of RustAssistant tanked below 10%10\%, making the tool unusable. To account
for this,
we define a simple, but effective, changelog format that only captures
the changes that need to be made to the given code snippets. We
describe this format in the prompt and instruct the model to follow it.
RustAssistant uses a lightweight parser to understand the changelog in the LLM’s
response and can then easily apply the changes to the original source code.
This approach significantly increases RustAssistant’s accuracy, essentially because the
LLM stays focussed on the changes that it needs to make (more details in
Section [5](#S5 "5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs")). This justifies why our prompt construction is
an important contribution.

Algorithm [1](#alg1 "Algorithm 1 ‣ 3. RustAssistant Implementation ‣ Fixing Rust Compilation Errors using LLMs") shows the RustAssistant core algorithm. The algorithm
starts by invoking the checker on the project to gather the
initial list of errors, and starts fixing them one at a time (line 2).

#### Inner loop for fixing an input error

The inner loop (lines 6−176-17) iterates with the LLM with the goal of fixing a
single input error (ee).
During this iteration, the source files may change and those changes may
themselves induce additional errors.
To accommodate this, we introduce an abstraction called an error group as the
working unit of the RustAssistant inner loop. An error group is a set of errors that
RustAssistant is currently trying to fix. An error group is
initialized with the input error (line 4) and may grow or
shrink within the loop. The loop terminates when either the error group becomes
empty, implying that the original error ee was fixed,
or RustAssistant gives up on the error group (line 13), in which case the project is restored to
its initial state at the beginning of the output loop.
We now explain the body of the inner loop.

#### Prompt construction (instantiate\_prompt)

For each error (e′e^{\prime}) in the current error group, RustAssistant constructs
a prompt pp, shown in Figure [4](#S3.F4 "Figure 4 ‣ Prompt construction (instantiate_prompt) ‣ 3. RustAssistant Implementation ‣ Fixing Rust Compilation Errors using LLMs") (the headings are for
illustration purposes only), asking for a fix to the error.
The prompt is parameterized over error-specific content, using the ‘{}’
syntax.
The preamble section instantiates the checker command that was used
(cmd). The next section of the prompt contains the error and
its textual explanation. For the Rust compilation errors, the errors
are self-explanatory, so we use the text from the error message as its explanation.
For the Clippy lint errors, we use the Rust command
cargo clippy --explain ERROR\_CODE to
fill-in the explanation. This is followed by code snippet(s) that RustAssistant deems necessary to present to the LLM for fixing the error. These are obtained
by first identifying source locations in the error. The Rust compiler, for
instance, not just points to the error location, but to related locations as well.
In the example error message below, the location after note is a related location:

[⬇](data:text/plain;base64,ZXJyb3JbRTAzNjldOiBiaW5hcnkgb3BlcmF0aW9uIGA+PScgY2Fubm90IGJlIGFwcGxpZWQgdG8gYFZlcmJvc2l0eScKLS0+IHNyYy9sb2dnZXIucnM6NTM6MjEKICAgICB8CjUzIHwgICAgIGlmIHNlbGYudmVyYm9zaXR5ID49IFZlcmJvc2l0eTo6RXhoYXVzdGl2ZSB7CiAgICAgfCAgICAgLS0tLS0tLS0tLS0gXl5eIC0tLS0tLS0tLS0tLS0Kbm90ZTogYW4gaW1wbGVtZW50YXRpb24gb2YgYFBhcnRpYWxPcmQ8Xz4nIG1pZ2h0IGJlIG1pc3NpbmcKLS0+IHNyYy9sb2dnZXIucnM6MTY6MQogICAgIHwKMTYgfCBwdWIgZW51bSBWZXJib3NpdHkgewogICAgIHwgXl5eXl5eXl5eXl5eXl5eXiBtdXN0IGltcGxlbWVudCBgUGFydGlhbE9yZDxfPicKaGVscDogY29uc2lkZXIgYW5ub3RhdGluZyB3aXRoIGAjW2Rlcml2ZShQYXJ0aWFsRXEsIFBhcnRpYWxPcmQpXScKICAgICB8CjE2IHwgI1tkZXJpdmUoUGFydGlhbEVxLCBQYXJ0aWFsT3JkKV0=)

error[E0369]: binary operation ‘>=’ cannot be applied to ‘Verbosity’

–> src/logger.rs:53:21

|

53 | if self.verbosity >= Verbosity::Exhaustive {

| ———– ^^^ ————-

note: an implementation of ‘PartialOrd<\_>’ might be missing

–> src/logger.rs:16:1

|

16 | pub enum Verbosity {

| ^^^^^^^^^^^^^^^^ must implement ‘PartialOrd<\_>’

help: consider annotating with ‘#[derive(PartialEq, PartialOrd)]’

|

16 | #[derive(PartialEq, PartialOrd)]

RustAssistant then extracts a window of ±\pm50 lines (configurable)
around each location, and adds these snippets to the
prompt. It also adds the line
number for each line of code as a prefix, which helps the LLM to
better identify the code lines in the prompt. In an initial attempt, we tried
only extracting code segments in a proper lexical scope (e.g., the entire body of
a function where a relevant line appears). This not only increase the complexity
of our tooling (because one needs to parse the Rust code and obtain an AST) but
we also found that LLMs are robust even to non-lexical scopes. We, hence,
decided in favor of keeping our tooling simple.

Figure 4. The RustAssistant prompt template.

The next section of the prompt (instructions) are simple instructions that ask for a fix.
For instance, it instructs the model to avoid adding unsafe code, in an
effort to keep the tool focused on generating good Rust code.

The final section of the prompt contains instructions to the LLM for
formatting the output, as a list of one or more change logs. Each
changelog begins with an ID numbered starting with 11 and the source file
to which it is applied (ChangeLog line
in Figure [4](#S3.F4 "Figure 4 ‣ Prompt construction (instantiate_prompt) ‣ 3. RustAssistant Implementation ‣ Fixing Rust Compilation Errors using LLMs")). Next is free-form description of the fix
(FixDescription line). This description is not parsed; it is only to
enable scratchpad reasoning in the model
([Nye et al., 2021](#bib.bib39)). Next is a repetition
of a part of the input code that was provided to the model (OriginalCode).
This part is defensive because it is a repetition of the input;
RustAssistant rejects the changelog if the OriginalCode segment fails to match the actual original
code. Finally, the output must have the fixed code (FixedCode) that should replace all the
lines of the original code. If this segment is empty, for example, then it
implies that the corresponding original code segment should be deleted. There
are other defensive checks in the changelog format: each of OriginalCode
and FixedCode segments must mention the line number range; and this
number range repeats again in the code segment. All such checks act as a
guard; change logs are rejected when this information fails to match.

#### LLM invocation (invoke\_llm)

Once the prompt is instantiated, RustAssistant invokes the LLM with the prompt
(line 9) asking for NNcompletions, essentially, NN responses to the same prompt.
On receiving these completions, RustAssistant ranks them and picks the
best completion (line 10). To rank the completions, RustAssistant applies all the changelogs
in a completion and counts the number of resulting errors reported by the
checker. The completion that results in the least number
of errors is ranked the highest. This is, in essence, a best-first search
strategy.

The best completion is applied to the project (line 11), the current error group is
updated (line 12) and RustAssistant then continues with the inner loop. When the inner
loop completes, RustAssistant updates the set of pending errors (line 18) because it is
possible that fixing one error group caused the errors to change. (As a detail,
errors that were previously given up, on line 13, are not tried again; but this
is omitted from the algorithm).

RustAssistant uses a few heuristics to ensure termination of the inner and the outer
loops. First, it provides a configurable option (default 100) to limit the
maximum number of unique errors that an error group can have over its lifetime
in the inner loop. If this limit is reached, the inner loop gives up.
Second, if the set of errors in an error group does not change across
iterations of the inner loop, RustAssistant considers it as not making progress and gives up on the error
group. The outer loop is bounded to run for as many iterations as the initial
number of errors obtained on line 1. (For the purpose of checking if two errors
are same, which is needed when performing set operations,
RustAssistant represents an error as the concatenation of its error code,
error message, and the file name, without any line numbers.)

4. Rust Error Dataset
---------------------

We build a dataset of Rust compilation errors collected from three different
sources, as well as linting errors from Clippy ([Rust Team, 2023b](#bib.bib49)) tool.

Micro-benchmarks: Rust offers a comprehensive catalog of
errors, indexed by error codes, that the Rust compiler may emit. The catalog is accompanied by small programs
that trigger the specific error
codes ([Rust Team, 2023d](#bib.bib51)). To build our micro-benchmarks dataset, we wrote
small Rust programs, one per error code,
designed specially to trigger that error code. Although we wrote
these programs ourselves, we used the snippets in the Rust catalog as a reference.

We consider 270 error codes out of a total of 506. We exclude error
codes that are no longer relevant in the latest version of the Rust compiler
(1.67.1). Additionally, we exclude all errors related to package use, build
configuration files, and foreign function interop,
as well as error codes on the use of unsafe; as mentioned in Section [2](#S2 "2. Overview ‣ Fixing Rust Compilation Errors using LLMs"),
these errors are out-of-scope for us. We also create a unit test for each error code
that specifies the intended behavior of the program. We define passing this test as
the measure that the compilation error is fixed in a semantics-preserving way.

We further classified each of the errors codes into one of the six categories:
Syntax, Type, Generics, Traits, Ownership, and
Lifetime. The primary objective of this benchmark is to
determine if RustAssistant is more proficient at fixing certain types of errors
compared to others.

Stack Overflow (SO) code snippets:
Stack Overflow (SO) is a popular online community where programmers and developers
seek help for coding issues.
We manually scrape SO to collect questions about Rust compilation errors.
To limit the effort, we concentrate on memory-safety and thread-safety
issues, two areas in which the Rust type system is stricter than C/C++.

To ensure that the questions are
relevant and substantial, we apply some filtering criteria. For example, we require
each question to have at least one answer and exclude cases that deem
trivial (e.g., the question is misclassified or
contains syntax errors unrelated to the intended category).
After applying these filtering criteria, we select the first 50 most relevant questions.

Code snippets in these questions are not always self-contained. We manually
add code and stubs to scope the compilation issue to only what was asked in the
corresponding SO question.
We manually add test cases also. Similar to the micro-benchmarks,
these test cases are designed to specify the intended semantics of the programs.

Top-100 crates: For a more comprehensive real-world
evaluation, we look at the GitHub repositories of the top-100 Rust crates (the most widely-used Rust
library packages) from crates.io ([Rust Team, 2023c](#bib.bib50)).
We examine the history of these repositories and identify
commits that have compilation errors (we clone the commits and build them locally,
we also filter out commits where the errors are out-of-scope).
We found 182182 such commits. The benchmark then is to fix the commits so that they pass
the Rust typechecker. In our evaluation, we manually audit the fixes to check whether
they preserve the intended semantics (see RQ4 in Section [5](#S5 "5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs")).

To build a dataset of lint errors, we pick top-10 crates, and run rust-clippy
on the latest commit in the main branch of their corresponding GitHub repositories.
Clippy ([Rust Team, 2023b](#bib.bib49)) is one of the most popular
open-source static analysis tool for Rust with roughly 1010K stars on
GitHub. It is designed to help
developers write idiomatic, efficient, and bug-free Rust code by providing a set
of predefined linting rules. Clippy also provides helpful messages and suggestions to guide developers in making
improvements to their code. Fixing Clippy errors tests the ability of RustAssistant to
generalize beyond compilation errors. Our dataset has a total of 346346 Clippy
errors.

Clippy has multiple categories of checks ([Rust Team, 2023b](#bib.bib49)).
For our dataset, we only consider
Pedantic, Complexity, and Style. The rest of the categories did not raise errors
in the top-10 crates.
Additionally, there is a category called Nursery, but it consists of lints that
are not yet stable, so we exclude it from our consideration.
Pedantic refers to stylistic or convention violations, Complexity
refers to unnecessarily complex or convoluted code that hamper maintainability,
and Style covers various linting rules related to code style and best
practices, focusing on conventions such as naming, spacing, formatting,
and other stylistic aspects of the code.

5. Evaluation
-------------

The evaluation of RustAssistant is designed to answer the following research questions:

1. (1)

   RQ1: To what extent is RustAssistant successful in fixing Rust compilation
   errors?
2. (2)

   RQ2: How effective are different prompting strategies and
   algorithmic variations?
3. (3)

   RQ3: Can RustAssistant generalize to fix errors reported by a Rust static analyzer?
4. (4)

   RQ4: How accurate are the fixes generated by RustAssistant for real-world
   code repositories?

#### LLM Configuration

For creative and unconstrained responses, we set both the
frequency\_penalty and presence\_penalty parameters to 0. We also adopted a
deterministic approach by using top\_p=1, meaning that the most likely
token is selected at each generation step. To maintain the focus and consistency
of the outputs, we opt for a low temperature of 0.20.2. While the maximum length of
the generated output is set to the default value of 800 tokens, in practice, our
experiments primarily involve returning concise changelog snippets, which are
significantly smaller in length.

We evaluate both GPT-3.5-turbo (300B parameters) ([OpenAI, 2023b](#bib.bib41))
(which we call as GPT-3.5 in this paper) and GPT-4
([OpenAI, 2023](#bib.bib42)); a comparison between them helps
understand the effect of model scaling on RustAssistant’s accuracy.
For both LLMs, we also vary the number of LLM completions (#N) from
1 to 5 to provide insights into the optimal
balance between computation time and quality of the fixes.

RQ1 “To what extent is RustAssistant successful in fixing
Rust compilation errors?”
For micro-benchmarks and SO code snippets, we report fix rate (Fix%) as
the percentage of the programs that build and pass their associated unit test after
running RustAssistant. A generated fix can fail for three reasons: (1) Format
Errors, where the generated changelog is not correctly formatted, or the
format is correct but the original code or lines do not match, leading to the
rejection of the changelog; (2) Build Errors, the fix when applied still
results in compilation errors; (3) Failed Tests, there are no
formatting or compilation errors, but the corresponding unit test fails.
For the top-100 crates benchmark, we report the number (percentage) of commits
that successfully compile after running our tool. We also report the number
(percentage) of compilation errors fixed across all the commits.

|  |  |  |  | #Failures | | |
| --- | --- | --- | --- | --- | --- | --- |
| Model | #N | Fix% | #Fixed | Format | Build | Test |
| GPT-3.5 | 11 | 52.9652.96% | 143143 / 270270 | 5959 | 5656 | 1212 |
| 55 | 73.7073.70% | 199199 / 270270 | 4444 | 1010 | 1717 |
| GPT-4 | 11 | 92.2292.22% | 249249 / 270270 | ✗ | 88 | 1313 |
| 55 | 92.59% | 250 / 270 | 11 | 55 | 1414 |

Table 1. Evaluation on the 270 error code micro-benchmarks.

Figure 5. Comparing the fix rate % of GPT-3.5 and GPT-4 (both with N=5N=5) across
error code categories.

|  |  |  |  | #Failures | | |
| --- | --- | --- | --- | --- | --- | --- |
| Model | #N | Fix% | #Fixed | Format | Build | Test |
| GPT-3.5 | 11 | 2424% | 1212 / 5050 | 1818 | 1818 | 22 |
| 55 | 5050% | 2525 / 5050 | 2121 | 22 | 22 |
| GPT-4 | 11 | 74% | 37 / 50 | 11 | 77 | 55 |
| 55 | 7272% | 3636 / 5050 | 33 | 44 | 77 |

Table 2. Evaluation on 50 benchmarks from Stack Overflow.

Figure 6. Iterations required for micro-benchmarks.

Figure 7. Iterations required for SO benchmarks.

| Model | #N | Commits% | #Commits | Errors% | #Errors |
| --- | --- | --- | --- | --- | --- |
| GPT-3.5 | 11 | 30.2230.22% | 5555 / 182182 | 44.7644.76% | 414414 / 925925 |
| 55 | 35.7135.71% | 6565 / 182182 | 55.0355.03% | 509509 / 925925 |
| GPT-4 | 11 | 54.4054.40% | 9999 / 182182 | 86.0586.05% | 796796 / 925925 |
| 55 | 73.63% | 134 / 182 | 91.46% | 846 /925 |

Table 3. Evaluation on the top-100 Rust crates.

Table [1](#S5.T1 "Table 1 ‣ LLM Configuration ‣ 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs") shows the performance of RustAssistant on the
micro-benchmarks, achieving a peak accuracy of 92.59%92.59\%. GPT-4’s performance is
significantly better than GPT-3.5, so model scaling helps.
Increasing the number of completions helps, but only minimally for GPT-4,
potentially because its fix rate is already very high with N=1N=1.
We also notice that GPT-3.5 often fails to follow our formatting
requirement in its output (5959 failures with N=1N=1) or fails to satisfy the
compiler (5656 failures with N=1N=1). GPT-4 outshines GPT-3.5 on these aspects.
Interestingly, sometimes it produces a fix that fails the corresponding unit test
(1313 test failures with N=1N=1); the following is an example:

[⬇](data:text/plain;base64,cHViIGZuIGdldF92YWx1ZSgpICRccmlnaHRhcnJvdyQgZjY0IHsKICBsZXQgbXV0IHZhbDogZjY0ID0gNy4wOwogIHZhbCA8PD0gMi4wOwogIHZhbAp9)

pub fn get\_value() →\rightarrow f64 {

let mut val: f64 = 7.0;

val <<= 2.0;

val

}

This code fails to build because it uses the bitwise
operator <<= on a floating point value (error code
[E0368](https://doc.rust-lang.org/error_codes/E0368.html)). GPT-4
proposes a fix to change the operator to multiplication, but it keeps the
unit as 2.0, instead of changing it to 4.0. An alternate fix
could have been to use u32 instead of f64 in the example.
Expectedly, the GPT-4 fix fails our unit test.

Figure [5](#S5.F5 "Figure 5 ‣ LLM Configuration ‣ 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs") shows the fix rate across different error code
categories (outlined in Section [4](#S4 "4. Rust Error Dataset ‣ Fixing Rust Compilation Errors using LLMs")). The performance of the models is fairly consistent
across categories,
suggesting that there are no specific error codes that are easier or harder for the
models to fix.

Table [2](#S5.T2 "Table 2 ‣ LLM Configuration ‣ 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs") presents results on SO benchmarks.
Overall trends, with respect to the two models and the number of completions,
are similar to Table [1](#S5.T1 "Table 1 ‣ LLM Configuration ‣ 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs"). However, the
Fix percentages are consistently lower. RustAssistant is able to achieve a peak fix percentage of
74%74\% demonstrating that these benchmarks are harder. Indeed as the code snippet in
Section [1](#S1 "1. Introduction ‣ Fixing Rust Compilation Errors using LLMs") shows, these examples use non-trivial Rust concepts.

Across the micro-benchmarks and SO benchmarks, we manually investigate the reasons for
failure. In some cases, the model suggests a correct partial fix but then
does not
follow up with the additional fixes required. In other cases, it gets stuck in
a loop where it proposes a fix and undoes it in the next iteration, causing
RustAssistant to give up. In a few cases, the model tries to import a package that it
needs, but RustAssistant is not prepared to edit the .toml project file for
actually doing the import. It is possible that further refinement of the LLM prompt
can fix such issues; we leave it for future work.

For the cases where RustAssistant produced a correct fix,
Figures [6](#S5.F6 "Figure 6 ‣ LLM Configuration ‣ 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs") and [7](#S5.F7 "Figure 7 ‣ LLM Configuration ‣ 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs") show the number
of iterations of the inner-loop required for micro-benchmarks and SO benchmarks, respectively.
GPT-4 requires at most 66 iterations for micro-benchmarks, but up to 1515
iterations in the harder SO benchmarks. GPT-3.5 typically requires much higher
number of iterations. In several cases, the iterations were indeed required; for
instance, if the type of a function parameter is changed (by, say, adding the mut
qualifier) then the function call sites also need to change, etc.

Table [3](#S5.T3 "Table 3 ‣ LLM Configuration ‣ 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs") presents results on the top-100 crates benchmark.
RustAssistant is able to achieve an impressive peak accuracy of 91.46%91.46\% in terms of
fixing errors, matching what is also observed in the micro-benchmarks. When we
consider the ability to fix all errors in a commit, the fix rate is lower, but still
impressive at 73.63%73.63\%, i.e., roughly three-fourths of the commits could have been
automatically fixed!

RQ2 “How effective are different prompting strategies and
algorithmic variations?” We perform
an ablation study by permuting between different prompting and algorithmic
variations, in order to identify the most effective features of RustAssistant.
We consider five prompt variants, which differ in the way RustAssistant asks LLMs
to output the fixes, i.e. the output formatting instructions.

1. (1)

   P0 (Basic): This variant serves as the baseline. It does not
   have the changelog section; it instead asks for the complete revised snippets.
2. (2)

   P1 (ChangeLog-basic): This uses the changelog, but only the
   FixedCode section, without the line number prefixes.
3. (3)

   P2 (Line prefixes): In addition to P1, we require line
   number prefixes in front of code snippets.
4. (4)

   P3 (Localization): In addition to P2, we require the
   original code section.
5. (5)

   P4 (Description first): This is the full prompt of
   Figure [4](#S3.F4 "Figure 4 ‣ Prompt construction (instantiate_prompt) ‣ 3. RustAssistant Implementation ‣ Fixing Rust Compilation Errors using LLMs"), i.e., P3 with the
   FixDescription section.

| Model | Prompt | G | #N | Commits% | #Commits | Errors% | #Errors |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GPT-3.5 | P0 | ✓ | 11 | 9.899.89% | 1818 / 182182 | 32.2232.22% | 298298 / 925925 |
| 55 | 8.798.79% | 1616 / 182182 | 41.3041.30% | 382382 / 925925 |
| GPT-3.5 | P4 | ✗ | 11 | 9.899.89% | 1818 / 182182 | 4.974.97% | 4646 / 925925 |
| 55 | 32.4232.42% | 5959 / 182182 | 13.9513.95% | 129129 / 925925 |

Table 4. Ablations on the top-100 Rust packages.

For algorithmic ablations, we vary the number of completions (#N) to either 11 or
55 (already reported for RQ1), and we turn off error grouping. Without
error grouping, the RustAssistant algorithm has a single loop that attempts to fix one error at a time
from the current bag of errors.

Table [4](#S5.T4 "Table 4 ‣ LLM Configuration ‣ 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs") shows the results on
the top-100 crates benchmark. We see that P0 results in very poor performance
(compare its first two rows with those of Table [3](#S5.T3 "Table 3 ‣ LLM Configuration ‣ 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs")). We found that
the model, when returning the fixed code snippet would get tempted in making code
changes that were unrelated to the task of fixing the compiler error.
This justifies the need for investing in changelog format to keep the model
focused on the fix.

Table [4](#S5.T4 "Table 4 ‣ LLM Configuration ‣ 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs") also shows that turning off
grouping significantly drops the error fix rate (compare the last two rows of Table
[4](#S5.T4 "Table 4 ‣ LLM Configuration ‣ 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs") with the first two rows of Table
[3](#S5.T3 "Table 3 ‣ LLM Configuration ‣ 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs")). Without grouping, RustAssistant would fix errors in a
random order, which increased the chances of it getting stuck with an error that
it could not fix, leading to a ever-increasing blow-up of code changes and
resulting errors. Error grouping helps in detecting such cases, allowing
RustAssistant to gracefully give up on them, and then move on to the other errors in the
project. This justifies the importance of error grouping.

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  | #Failures | | |
| Prompt Variant | | Fix% | #Fixed | Format | Build | Test |
| P1 | ChangeLog-basic | 10.7410.74% | 2929 / 270270 | 236236 | 22 | 33 |
| P2 | Line prefixes | 24.0724.07% | 6565 / 270270 | 197197 | 44 | 44 |
| P3 | Localization | 58.1558.15% | 157157 / 270270 | 6767 | 3535 | 1111 |
| P4 | Description first | 73.7073.70% | 199199 / 270270 | 4444 | 1010 | 1717 |

Table 5. Evaluating variants of the RustAssistant prompt template on the Rust error code
micro-benchmarks with GPT-3.5.

Table [5](#S5.T5 "Table 5 ‣ LLM Configuration ‣ 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs") presents the results for prompt ablations with GPT-3.5
(we skip GPT-4 due to limited capacity with the model). It demonstrates that the addition of each new
feature to the changelog format raises accuracy by a significant margin. The
basic format (P1) only provides roughly 10%10\% accuracy. We saw that P1 response would trip
most on the formatting of its output, an important requirement in order to handle large
code bases. The number of formatting errors reduce significantly as the
changelog format is improved. It is interesting that the simple act of
describing the fix (going from P3 to P4), helps the model accuracy
significantly.

RQ3 “Can RustAssistant generalize to fix errors reported by a Rust
static analyzer?”
Fixing Clippy errors tests the ability of RustAssistant to
generalize beyond compilation errors.
Clippy also comes with an auto-fix option that is based on
pattern-matching. We use it as a baseline for comparison.

|  | Clippy | | RustAssistant | |
| --- | --- | --- | --- | --- |
| Category | Fix% | #Fixed | Fix% | #Fixed |
| Complexity | 50.0050.00% | 1717 / 3434 | 91.18% | 31 / 34 |
| Pedantic | 26.1226.12% | 7676 / 291291 | 71.48% | 208 / 291 |
| Style | 76.1976.19% | 1616 / 2121 | 95.24% | 20 / 21 |
| Total | 31.5031.50% | 109109 / 346346 | 74.86% | 259 / 346 |

Table 6. Evaluating RustAssistant (GPT-4) against Clippy’s auto-fix on the top-10 Rust packages.

Table [6](#S5.T6 "Table 6 ‣ LLM Configuration ‣ 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs") present the results on fixing Clippy errors. RustAssistant is able to fix 2.42.4x more errors than Clippy’s own auto-fix option, achieving
a peak accuracy of nearly 75%75\%. The accuracy on Complexity and Style
categories exceeds 90%90\%.

|  |  |
| --- | --- |
|  | # Commits |
| Unambiguous | 5555 |
| Matching | 4141 |
| Non-matching, same runtime behaviour | 2929 |
| Different runtime behavior | 99 |

Table 7. Analysis of fixed commits in the top-100 benchmark

RQ4 “How accurate are the fixes generated by RustAssistant for real-world
code repositories?”
To answer RQ4, we qualitatively examine the fixes generated by RustAssistant on all the
134 fixed commits from the top-100 crates benchmark.
As shown in Table [7](#S5.T7 "Table 7 ‣ LLM Configuration ‣ 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs"), we categorize the commits into
4 categories. The categories are defined in term of individual error fixes,
and a commit is
classified into a category if all its fixes222
Note that a commit can have multiple errors
and hence multiple fixes. belong to the category or to
the categories above it. For example, a commit is classified as
Non-matching, same runtime behavior if all its fixes are either
Unambiguous, or Matching, or Non-matching, same runtime behavior.

Unambiguous fixes classify fixes for errors like syntax errors
(e.g., missing ; or braces),
missing instantiations for generics type parameters,
type-incorrect format string specifiers, etc. Since there is mostly a unique way to fix
these errors, and the RustAssistant fix passes the Rust typechecker, we consider it good.

Matching fixes classify the fixes where
the fix matches the developer fix in the repository—we checked this by
comparing the patched code from RustAssistant with the corresponding code from the
latest commit in the main branch of the repository.
This category contains non-trivial examples that provide some evidence that
the LLMs have learnt common Rust idioms.
For example, a common pattern to destruct
a pointer in Rust is to wrap it using Box::from\_raw(ptr), and let the Box
destructor call the destructor for the pointer. In a few instances in our benchmark,
void returning functions had Box::from\_raw(ptr) as the last statement,
which the Rust compiler complains about as unused value. RustAssistant fixes these errors
by rewriting it as drop(Box::from\_raw(ptr)), which matches the
actual fix in the repository.

Similarly, there are examples where the Rust compiler complains about a function
modifying an argument through an immutable reference. RustAssistant fixed such cases by
changing the signature of the function to demand &mut references.
Another class of errors in this category are deprecation warnings/errors, e.g.:

[⬇](data:text/plain;base64,ZXJyb3I6IHVzZSBvZiBkZXByZWNhdGVkIGFzc29jaWF0ZWQgZnVuY3Rpb24KYGNvcmU6OnN5bmM6OmF0b21pYzo6QXRvbWljUHRyOjo8VD46OmNvbXBhcmVfYW5kX3N3YXBgOgpVc2UgYGNvbXBhcmVfZXhjaGFuZ2VgIG9yIGBjb21wYXJlX2V4Y2hhbmdlX3dlYWtgIGluc3RlYWQKLS0+IHNyYy9ieXRlcy5yczoxMDAyOjIz)

error: use of deprecated associated function

‘core::sync::atomic::AtomicPtr::<T>::compare\_and\_swap‘:

Use ‘compare\_exchange‘ or ‘compare\_exchange\_weak‘ instead

–> src/bytes.rs:1002:23

The fix produced by RustAssistant follows the suggestion in the error, and
comes up with the following patch:

[⬇](data:text/plain;base64,Xi1eICAgIGxldCBhY3R1YWwgPSBhdG9tLmNvbXBhcmVfYW5kX3N3YXAocHRyIGFzIF8sIHNoYXJlZCBhcyBfLCBPcmRlcmluZzo6QWNxUmVsKTsKXiteICAgIGxldCBhY3R1YWwgPSBhdG9tLmNvbXBhcmVfZXhjaGFuZ2UocHRyIGFzIF8sIHNoYXJlZCBhcyBfLCBPcmRlcmluZzo6QWNxUmVsLAogICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICBPcmRlcmluZzo6QWNxdWlyZSkudW53cmFwX29yX2Vsc2UofHh8IHgpOw==)

-  let actual = atom.compare\_and\_swap(ptr as \_, shared as \_, Ordering::AcqRel);

+  let actual = atom.compare\_exchange(ptr as \_, shared as \_, Ordering::AcqRel,

Ordering::Acquire).unwrap\_or\_else(|x| x);

The third category, non-matching but same runtime behavior,
classifies the fixes where the fix produced by RustAssistant does not match the fix in the repository, but to the best-of-our estimation,
the fix does not alter the runtime behavior of the program (recall that the fix passes
the Rust typechecker). This is an interesting category where the LLM produces
reasonable fixes that do not match the programmer intent.

One example in this category is the following error:

[⬇](data:text/plain;base64,ZXJyb3JbRTAwMTVdOiBjYW5ub3QgY2FsbCBub24tY29uc3QgZm4gYEFycmF5U3RyaW5nOjo8Q0FQPjo6Y2FwYWNpdHlgCmluIGNvbnN0YW50IGZ1bmN0aW9ucw==)

error[E0015]: cannot call non-const fn ‘ArrayString::<CAP>::capacity‘

in constant functions

The error is in a function defined as const:

[⬇](data:text/plain;base64,cHViIGNvbnN0IGZuIHJlbWFpbmluZ19jYXBhY2l0eSgmc2VsZikgJFxyaWdodGFycm93JCB1c2l6ZQ==)

pub const fn remaining\_capacity(&self) →\rightarrow usize

The compiler complains that the function calls another function capacity,
passing it the self argument, but capacity is a non-const function.
LLM chose to fix this error by removing the const qualifier from
remaining\_capacity, whereas the programmer fixed it
by adding const qualifier to capacity. We found similar instances
related to other qualifiers such as mut and public.

Another example in the category is the error in the following trait
definition:

[⬇](data:text/plain;base64,cHViIHRyYWl0IE1lbmRTbGljZSB7IGZuIG1lbmQoU2VsZiwgU2VsZikgJFxyaWdodGFycm93JCBSZXN1bHQ8U2VsZiwoU2VsZixTZWxmKT47IH0=)

pub trait MendSlice { fn mend(Self, Self) →\rightarrow Result<Self,(Self,Self)>; }

Rust compiler complains that it needs to statically know the size of Self,
and suggests bounding Self with the Sized trait:

[⬇](data:text/plain;base64,ZXJyb3JbRTAyNzddOiB0aGUgc2l6ZSBmb3IgdmFsdWVzIG9mIHR5cGUgYFNlbGZgIGNhbm5vdCBiZSBrbm93biBhdCBjb21waWxhdGlvbiB0aW1lCi0tPiBzcmMvbWlzYy5yczoxNTE6NDEKICAgfAoxNTEgfCAgICAgZm4gbWVuZChTZWxmLCBTZWxmKSAkXHJpZ2h0YXJyb3ckIFJlc3VsdDxTZWxmLCAoU2VsZiwgU2VsZik+OwogICB8ICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICBeXl5eXl5eXl5eXl4gZG9lc24ndCBoYXZlIGEgc2l6ZSBrbm93biBhdCBjb21waWxlLXRpbWUKICAgfAogICA9IG5vdGU6IG9ubHkgdGhlIGxhc3QgZWxlbWVudCBvZiBhIHR1cGxlIG1heSBoYXZlIGEgZHluYW1pY2FsbHkgc2l6ZWQgdHlwZQpoZWxwOiBjb25zaWRlciBmdXJ0aGVyIHJlc3RyaWN0aW5nIGBTZWxmYAogICB8CjE1MSB8ICAgICBmbiBtZW5kKFNlbGYsIFNlbGYpICRccmlnaHRhcnJvdyQgUmVzdWx0PFNlbGYsIChTZWxmLCBTZWxmKT4gd2hlcmUgU2VsZjogU2l6ZWQ7)

error[E0277]: the size for values of type ‘Self‘ cannot be known at compilation time

–> src/misc.rs:151:41

|

151 | fn mend(Self, Self) →\rightarrow Result<Self, (Self, Self)>;

| ^^^^^^^^^^^^ doesn’t have a size known at compile-time

|

= note: only the last element of a tuple may have a dynamically sized type

help: consider further restricting ‘Self‘

|

151 | fn mend(Self, Self) →\rightarrow Result<Self, (Self, Self)> where Self: Sized;

The RustAssistant fix in this case was to bound the Self argument at the level of
MendSlice definition

[⬇](data:text/plain;base64,cHViIHRyYWl0IE1lbmRTbGljZToge1NpemVkfSB7IGZuIG1lbmQoU2VsZiwgU2VsZikgJFxyaWdodGFycm93JCBSZXN1bHQ8U2VsZiwoU2VsZixTZWxmKT47IH0=)

pub trait MendSlice: {Sized} { fn mend(Self, Self) →\rightarrow Result<Self,(Self,Self)>; }

whereas in the repository, the fix is what the error message suggested. This is an interesting
case since the LLM chose to ignore the suggestion in the error message.

The final category is for the fixes where the changes introduced by
the LLM, again to the best of our estimation, alter the runtime behavior of the
program. In a few of these cases, the LLM patch was blatantly wrong, e.g., it removed
some code, introduced alternate implementations of some unrelated functions, etc.
However, in some cases it was understandable that the LLM patch did not match the
developer. An example is as follows. Rust supports enumerated types and a
match construct to
inspect the variant of the enum and execute different code based on the variant.
If the match is not exhaustive, i.e. it doesn’t mention all the variant cases,
the compiler raises an error. In a few cases of these errors in our benchmark,
LLM got it right
(e.g., a match that is just converting enum variant name to a string), but when
the error occurred in the context of more involved match, we found that LLMs
came up with a fix different from the developer.

#### Summary.

From our evaluation, we conclude that the pre-trained
LLMs seem to have internalized the knowledge of Rust syntax and commonly used Rust
idioms. They also follow the errors and come up with the relevant and intended fixes
in most cases. They do, however, require careful prompt construction, and the
iteration with a compiler was necessary especially for propagating
changes across different parts of the code.

It is interesting future work to see if we can embed more Rust
idioms in the LLM prompt to match the developer intention, basically try to move the cases
in the third category of Table [7](#S5.T7 "Table 7 ‣ LLM Configuration ‣ 5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs") to the second. For example, we can instruct the LLM to first try
fixing the code with strict qualifiers (immutable, private, const). We would
also need to implement better contextualization to pass the relevant code snippets in
the prompt.

6. Threats to Validity
----------------------

#### Internal Threats

One internal threat to validity arises from the
qualitative examination of the fixes generated by RustAssistant to assess their
semantic correctness (RQ4, Section [5](#S5 "5. Evaluation ‣ Fixing Rust Compilation Errors using LLMs")). To address this
concern, we implemented a structured
consensus-based manual evaluation involving multiple evaluators, ensuring more
reliable and consistent assessments. Another potential internal threat is data
contamination, where it might be possible that fixes to the compilation issues
that we mined from open source might have already been included in the training
data of the LLMs that we used. There is no ideal way to completely remove
contamination without sacrificing real-world scenarios, given the scope of
training data that is consumed for these models today. However, the fixes,
especially for the top-100 benchmarks were never presented online in the form of
a fix or alongside the corresponding compiler error, to the best of our
knowledge. Only the fixed version of the code might appear in a later version of
the repository.

Additionally, the use of handwritten test cases for
micro-benchmarks and Stack Overflow code snippets to verify the generated fixes
introduces a potential threat to construct validity. To counter this, we designed
the testcases
independently from the RustAssistant’s implementation.

Our evaluation on Rust Clippy errors, while it demonstrates the
generalizability of RustAssistant to non-compiler errors, was limited to checking if
the resulting fixes passed clippy. A qualitative assessment of the generated fix,
say, by checking if existing tests continue to pass, or via manual inspection, would be
necessary to claim that RustAssistant can be readily adopted for fixing clippy errors.

#### External Threats

While our evaluation of RustAssistant encompasses an
extensive analysis of three Rust error datasets from popular sources, we
acknowledge that the generalizability of our findings to different datasets may
vary.

Furthermore, the nature of API access from OpenAI implies that the LLM
performance can vary over time as the models may get updated without any prior
intimation, which can impact RustAssistant’s fix accuracy.

7. Related Work
---------------

The area of Automated Program Repair (APR) is concerned with the
problem of taking as input a “buggy” code fragment as well as a correctness
specification, and producing correct code as output. This process is very
fundamental to software engineering and, consequently, has received much
attention from the research community
([Goues et al., 2019](#bib.bib13); [Monperrus, 2018](#bib.bib35); [Huang et al., 2023](#bib.bib15)). Our
work can be considered as an instance of the APR problem, where the buggy code
is the current version of Rust code on a developer’s machine that does not compile,
and the correctness specification is to pass the compiler. We elaborate on a
comparison between our approach and existing APR solutions.

In terms of techniques, some APR solutions are based on classical (non-learning-based)
techniques. Examples include search-based techniques
([Wen et al., 2018](#bib.bib63); [Jiang et al., 2018](#bib.bib19); [Mechtaev et al., 2018](#bib.bib31); [Yuan and Banzhaf, 2020](#bib.bib71); [Liu et al., 2019](#bib.bib28); [Tan and Roychoudhury, 2015](#bib.bib57); [Tan et al., 2018](#bib.bib56); [Yang et al., 2023](#bib.bib69))
that have a pre-defined space of
potential patches and must find one that works in this space.
Semantics-based techniques
([Nguyen et al., 2013](#bib.bib38); [Mechtaev et al., 2016](#bib.bib32); [Xuan et al., 2017](#bib.bib68); [Liu et al., 2020](#bib.bib29))
formulate the repair as a constraint that must be
solved. Symbolic techniques rely on manually-designed transformations for
constructing the fix
([van Tonder and Goues, 2018](#bib.bib61); [Huang et al., 2019](#bib.bib16); [Costea et al., 2021](#bib.bib6)).
These techniques, by construction, are limited in the space of possible repairs that they
consider. Learning-based approaches
([White et al., 2016](#bib.bib64); [Gupta et al., 2017](#bib.bib14); [Li et al., 2020](#bib.bib26); [Zhu et al., 2021](#bib.bib72); [Jiang et al., 2021](#bib.bib21); [Ye et al., 2022](#bib.bib70); [Tufano et al., 2019](#bib.bib60); [Sintaha et al., 2023](#bib.bib54); [Connor et al., 2022](#bib.bib5); [Jiang et al., 2023](#bib.bib20); [Ahmed et al., 2023](#bib.bib2))
overcome this limitation by leveraging deep learning, however, they require
supervised training data (pairs of buggy and patched code) which is
time-consuming and expensive to set up. RustAssistant, on the other hand, does not
need training, or even fine-tuning, thus skipping data collection altogether.
It instead uses the latest pre-trained LLMs; these models are
trained on a massive scale, and have the ability of following generic
instructions ([Ouyang et al., 2022](#bib.bib43)).

The potential of LLMs as powerful APR agents has been acknowledged in previous
studies
([Joshi et al., 2022](#bib.bib23); [Jin et al., 2023](#bib.bib22); [Pearce et al., 2023](#bib.bib45); [Pearce et al., 2021](#bib.bib44); [Prenner et al., 2022](#bib.bib46); [Xia et al., 2023b](#bib.bib67); [Fan et al., 2023a](#bib.bib8); [Xia et al., 2022](#bib.bib66)).
For instance, Xia et al. ([Xia et al., 2022](#bib.bib66)) conducts an extensive study on
the application of nine state-of-the-art pre-trained language models (PLMs) for
APR on datasets from three different languages. They demonstrate that PLMs
outperform existing APR techniques, with larger models achieving better
performance. Fan et al. ([Fan et al., 2023a](#bib.bib8)) evaluates the Codex edit
model ([OpenAI, 2023a](#bib.bib40)) on a Java defects dataset from LeetCode ([LeetCode, 2023](#bib.bib25)).
Prenner et al. ([Prenner et al., 2022](#bib.bib46)) explores Java and Python
implementations of buggy algorithms, generating complete fixed functions using
LLMs. Building on this line of work, Xia et al. ([Xia et al., 2023b](#bib.bib67))
experiments with newer LLMs (GPT-3 series, CodeT5
([Wang et al., 2021](#bib.bib62)), and InCoder
([Fried et al., 2023](#bib.bib10))), a larger set of benchmarks (such as
Defects4J ([Just et al., 2014](#bib.bib24))), and compares against multiple APR
tools. Additionally, researchers have investigated the potential of APR
techniques to enhance the reliability of code generated by LLMs. Jesse et al.
([Jesse et al., 2023](#bib.bib18)) examines the generation of single statement bugs (SStuBs) by
Codex and propose avoidance strategies, while Fan et al. ([Fan et al., 2023b](#bib.bib9))
systematically studies the use of automated program repair techniques to fix
incorrect solutions produced by LLMs in LeetCode contests.

The above techniques differ from our work in
multiple dimensions. First, they rely exclusive on the model to produce the
patch, whereas we use a pipeline that iterates with the compiler to arrive at the
fix. Second, our focus on Rust is unique. There is relatively much lesser code in Rust
compared to Java and Python that the above work had used. It is not immediately evident
if LLM-based techniques will carry over to Rust without impacting their accuracy,
justifying the need to study Rust errors. Third, we consider
compiler errors as opposed to above work that considered multiple
kinds of functional errors with the requirement of passing given test cases.
These are different kinds of errors, and moreover, our work does not require the
presence of a test suite, making it readily deployable in any scenario where the
user is ready to build their code. Furthermore, we leverage the specific nature
of errors, namely, compiler-generated error messages, for crafting the prompt and improving accuracy.

There is also work on fixing statically-detected errors, as opposed to fixing of failing test cases,
For instance, RING
([Joshi et al., 2022](#bib.bib23)) considers retrieval-augmented few-shot
prompting to fix syntactic errors in multiple languages. It divides the bug-fixing process into three stages: fault localization using language tooling, program transformation through few-shot learning with LLMs, and candidate ranking based on token probabilities. RING effectively leverages developer intuition and LLM capabilities to address various types of bugs without requiring user intervention.
InferFix ([Jin et al., 2023](#bib.bib22)) uses an LLM to fix errors reported
by a static analysis tool (CodeQL). They rely on fine-tuning Codex for improved
accuracy. Pearce et al. ([Pearce et al., 2023](#bib.bib45)) performs a large scale study to explore the potential of LLMs in automatically repairing cybersecurity bugs. They investigate the use of zero-shot vulnerability repair with five commercially available LLMs, an open-source model, and a locally-trained model, which are evaluated on a mix of synthetic, handcrafted, and real-world security bug scenarios.
FitRepair ([Xia et al., 2023a](#bib.bib65)) combines LLMs in cloze-style APR with insights from the plastic surgery hypothesis. Their method involves training two separate models using innovative fine-tuning strategies: Knowledge-Intensified fine-tuning, and Repair-Oriented fine-tuning. Additionally, it introduces a Relevant-Identifier prompting strategy by using information retrieval and static analysis to obtain a list of relevant/rare identifiers not seen in the model’s immediate context. Our work does not rely on
fine-tuning, and instead utilizes iterative fixing with instruction-tuned LLMs.
We do, however, believe that RustAssistant can benefit from few-shot prompting where
similar examples of fixing a particular compiler error as provided as part of
the prompt ([Nashid et al., 2023](#bib.bib37)). We leave this direction as future work.

8. Conclusions
--------------

This paper presents RustAssistant as a tool for automatically generating patches for
compilation errors in Rust. RustAssistant leverages emergent capabilities of Pre-Trained Large
Language Models to deliver impressive results. It demonstrates that the latest
advancements in LLMs (e.g., GPT-4 over GPT-3.5) as well as combining them with formal
tools such as a compiler leads to a very effective solution for fixing code
errors.

LLMs are sensitive to the prompts that they are supplied. We demonstrate
the features that were needed to help the model communicate code
changes, bring accuracy up from a mere 10%10\% to nearly 74%74\%. We further
demonstrate generality of RustAssistant by auto-fixing rust lint errors.

This evidence should add encouragement to the wave of building LLM-powered tools
for software engineering. We plan to release our dataset to enable further research.

References
----------

* Ahmed et al. (2023)

  Toufique Ahmed, Noah Rose
  Ledesma, and Premkumar Devanbu.
  2023.
  SynShine: Improved Fixing of Syntax Errors.
  *IEEE Transactions on Software Engineering*
  49, 4 (2023),
  2169–2181.

  <https://doi.org/10.1109/TSE.2022.3212635>
* Anil et al. (2023)

  Rohan Anil, Andrew M.
  Dai, Orhan Firat, Melvin Johnson,
  Dmitry Lepikhin, Alexandre Passos, and
  et al. 2023.
  PaLM 2 Technical Report.
  *CoRR* abs/2305.10403
  (2023).

  <https://doi.org/10.48550/arXiv.2305.10403>
  arXiv:2305.10403
* AWS (2022)

  AWS. 2022.
  Sustainability with Rust.
  <https://aws.amazon.com/blogs/opensource/sustainability-with-rust/>.
* Connor et al. (2022)

  Aidan Connor, Aaron
  Harris, Nathan Cooper, and Denys
  Poshyvanyk. 2022.
  Can We Automatically Fix Bugs by Learning Edit
  Operations?. In *2022 IEEE International Conference
  on Software Analysis, Evolution and Reengineering (SANER)*.
  782–792.

  <https://doi.org/10.1109/SANER53432.2022.00096>
* Costea et al. (2021)

  Andreea Costea, Abhishek
  Tiwari, Sigmund Chianasta, Kishore R,
  Abhik Roychoudhury, and Ilya Sergey.
  2021.
  HIPPODROME: Data Race Repair using Static
  Analysis Summaries.
  *CoRR* abs/2108.02490
  (2021).
  arXiv:2108.02490
  <https://arxiv.org/abs/2108.02490>
* Emery Berger (2023)

  Emery Berger.
  2023.
  ChatDBG.
  <https://github.com/plasma-umass/ChatDBG>.
* Fan et al. (2023a)

  Zhiyu Fan, Xiang Gao,
  Martin Mirchev, Abhik Roychoudhury, and
  Shin Hwei Tan. 2023a.
  Automated Repair of Programs from Large Language
  Models. In *45th IEEE/ACM International
  Conference on Software Engineering, ICSE 2023, Melbourne, Australia, May
  14-20, 2023*. IEEE, 1469–1481.

  <https://doi.org/10.1109/ICSE48619.2023.00128>
* Fan et al. (2023b)

  Zhiyu Fan, Xiang Gao,
  Martin Mirchev, Abhik Roychoudhury, and
  Shin Hwei Tan. 2023b.
  Automated Repair of Programs from Large Language
  Models. In *2023 IEEE/ACM 45th International
  Conference on Software Engineering (ICSE)*. 1469–1481.

  <https://doi.org/10.1109/ICSE48619.2023.00128>
* Fried et al. (2023)

  Daniel Fried, Armen
  Aghajanyan, Jessy Lin, Sida Wang,
  Eric Wallace, Freda Shi,
  Ruiqi Zhong, Scott Yih,
  Luke Zettlemoyer, and Mike Lewis.
  2023.
  InCoder: A Generative Model for Code Infilling
  and Synthesis. In *The Eleventh International
  Conference on Learning Representations, ICLR 2023, Kigali, Rwanda, May 1-5,
  2023*. OpenReview.net.

  <https://openreview.net/pdf?id=hQwb-lbM6EL>
* GitHub (2022)

  GitHub. 2022.
  GitHub Copilot.
  <https://github.com/features/copilot>.
* GitHub (2023)

  GitHub. 2023.
  GitHub Copilot-X.
  <https://github.com/features/preview/copilot-x>.
* Goues et al. (2019)

  Claire Le Goues, Michael
  Pradel, and Abhik Roychoudhury.
  2019.
  Automated program repair.
  *Commun. ACM* 62,
  12 (2019), 56–65.

  <https://doi.org/10.1145/3318162>
* Gupta et al. (2017)

  Rahul Gupta, Soham Pal,
  Aditya Kanade, and Shirish K. Shevade.
  2017.
  DeepFix: Fixing Common C Language Errors by Deep
  Learning. In *Proceedings of the Thirty-First
  AAAI Conference on Artificial Intelligence, February 4-9, 2017, San
  Francisco, California, USA*, Satinder
  Singh and Shaul Markovitch (Eds.).
  AAAI Press, 1345–1351.

  <http://aaai.org/ocs/index.php/AAAI/AAAI17/paper/view/14603>
* Huang et al. (2023)

  Kai Huang, Zhengzi Xu,
  Su Yang, Hongyu Sun,
  Xuejun Li, Zheng Yan, and
  Yuqing Zhang. 2023.
  A Survey on Automated Program Repair Techniques.
  *CoRR* abs/2303.18184
  (2023).

  <https://doi.org/10.48550/arXiv.2303.18184>
  arXiv:2303.18184
* Huang et al. (2019)

  Zhen Huang, David Lie,
  Gang Tan, and Trent Jaeger.
  2019.
  Using Safety Properties to Generate Vulnerability
  Patches. In *2019 IEEE Symposium on Security and
  Privacy, SP 2019, San Francisco, CA, USA, May 19-23, 2019*.
  IEEE, 539–554.

  <https://doi.org/10.1109/SP.2019.00071>
* jeromefroe (2016)

  jeromefroe.
  2016.
  Question about a Rust compilation error on Stack
  Overflow.
  <https://stackoverflow.com/questions/40299671>.
* Jesse et al. (2023)

  Kevin Jesse, Toufique
  Ahmed, Premkumar T. Devanbu, and Emily
  Morgan. 2023.
  Large Language Models and Simple, Stupid Bugs. In
  *2023 IEEE/ACM 20th International Conference on
  Mining Software Repositories (MSR)*. 563–575.

  <https://doi.org/10.1109/MSR59073.2023.00082>
* Jiang et al. (2018)

  Jiajun Jiang, Yingfei
  Xiong, Hongyu Zhang, Qing Gao, and
  Xiangqun Chen. 2018.
  Shaping program repair space with existing patches
  and similar code. In *Proceedings of the 27th ACM
  SIGSOFT International Symposium on Software Testing and Analysis, ISSTA
  2018, Amsterdam, The Netherlands, July 16-21, 2018*,
  Frank Tip and Eric
  Bodden (Eds.). ACM, 298–309.

  <https://doi.org/10.1145/3213846.3213871>
* Jiang et al. (2023)

  Nan Jiang, Thibaud
  Lutellier, Yiling Lou, Lin Tan,
  Dan Goldwasser, and Xiangyu Zhang.
  2023.
  KNOD: Domain Knowledge Distilled Tree Decoder for
  Automated Program Repair.


  arXiv:2302.01857 [cs.SE]
* Jiang et al. (2021)

  Nan Jiang, Thibaud
  Lutellier, and Lin Tan.
  2021.
  CURE: Code-Aware Neural Machine Translation for
  Automatic Program Repair. In *43rd IEEE/ACM
  International Conference on Software Engineering, ICSE 2021, Madrid, Spain,
  22-30 May 2021*. IEEE, 1161–1173.

  <https://doi.org/10.1109/ICSE43902.2021.00107>
* Jin et al. (2023)

  Matthew Jin, Syed
  Shahriar, Michele Tufano, Xin Shi,
  Shuai Lu, Neel Sundaresan, and
  Alexey Svyatkovskiy. 2023.
  InferFix: End-to-End Program Repair with LLMs.
  *CoRR* abs/2303.07263
  (2023).

  <https://doi.org/10.48550/arXiv.2303.07263>
  arXiv:2303.07263
* Joshi et al. (2022)

  Harshit Joshi, José
  Pablo Cambronero Sánchez, Sumit Gulwani,
  Vu Le, Ivan Radicek, and
  Gust Verbruggen. 2022.
  Repair Is Nearly Generation: Multilingual Program
  Repair with LLMs.
  *CoRR* abs/2208.11640
  (2022).

  <https://doi.org/10.48550/arXiv.2208.11640>
  arXiv:2208.11640
* Just et al. (2014)

  René Just, Darioush
  Jalali, and Michael D. Ernst.
  2014.
  Defects4J: a database of existing faults to enable
  controlled testing studies for Java programs. In
  *International Symposium on Software Testing and
  Analysis, ISSTA ’14, San Jose, CA, USA - July 21 - 26, 2014*,
  Corina S. Pasareanu and
  Darko Marinov (Eds.). ACM,
  437–440.

  <https://doi.org/10.1145/2610384.2628055>
* LeetCode (2023)

  LeetCode.
  2023.
  LeetCode Contest.
  <https://leetcode.com/contest>.
* Li et al. (2020)

  Yi Li, Shaohua Wang,
  and Tien N. Nguyen. 2020.
  DLFix: context-based code transformation learning
  for automated program repair. In *ICSE ’20: 42nd
  International Conference on Software Engineering, Seoul, South Korea, 27 June
  - 19 July, 2020*, Gregg Rothermel and
  Doo-Hwan Bae (Eds.). ACM,
  602–614.

  <https://doi.org/10.1145/3377811.3380345>
* Linux kernel development community (2020)

  Linux kernel development community.
  2020.
  Rust in Linux Kernel.
  <https://docs.kernel.org/next/rust/index.html>.
* Liu et al. (2019)

  Kui Liu, Anil Koyuncu,
  Dongsun Kim, and Tegawendé F.
  Bissyandé. 2019.
  AVATAR: Fixing Semantic Bugs with Fix Patterns of
  Static Analysis Violations. In *26th IEEE
  International Conference on Software Analysis, Evolution and Reengineering,
  SANER 2019, Hangzhou, China, February 24-27, 2019*,
  Xinyu Wang, David Lo,
  and Emad Shihab (Eds.). IEEE,
  456–467.

  <https://doi.org/10.1109/SANER.2019.8667970>
* Liu et al. (2020)

  Kui Liu, Shangwen Wang,
  Anil Koyuncu, Kisub Kim,
  Tegawendé F. Bissyandé,
  Dongsun Kim, Peng Wu,
  Jacques Klein, Xiaoguang Mao, and
  Yves Le Traon. 2020.
  On the efficiency of test suite based program
  repair. In *Proceedings of the ACM/IEEE 42nd
  International Conference on Software Engineering*. ACM.

  <https://doi.org/10.1145/3377811.3380338>
* Mark Russinovich (2023)

  Mark Russinovich.
  2023.
  Rust in the Windows kernel.
  <https://twitter.com/markrussinovich/status/1656416376125538304?lang=en>.
* Mechtaev et al. (2018)

  Sergey Mechtaev, Xiang
  Gao, Shin Hwei Tan, and Abhik
  Roychoudhury. 2018.
  Test-Equivalence Analysis for Automatic Patch
  Generation.
  *ACM Trans. Softw. Eng. Methodol.*
  27, 4 (2018),
  15:1–15:37.

  <https://doi.org/10.1145/3241980>
* Mechtaev et al. (2016)

  Sergey Mechtaev, Jooyong
  Yi, and Abhik Roychoudhury.
  2016.
  Angelix: scalable multiline program patch synthesis
  via symbolic analysis. In *Proceedings of the 38th
  International Conference on Software Engineering, ICSE 2016, Austin, TX,
  USA, May 14-22, 2016*, Laura K. Dillon,
  Willem Visser, and Laurie A. Williams
  (Eds.). ACM, 691–701.

  <https://doi.org/10.1145/2884781.2884807>
* Microsoft (2023a)

  Microsoft.
  2023a.
  AI powered Bing.
  <https://blogs.microsoft.com/blog/2023/02/07/reinventing-search-with-a-new-ai-powered-microsoft-bing-and-edge-your-copilot-for-the-web/>.
* Microsoft (2023b)

  Microsoft.
  2023b.
  Microsoft 365 Copilot.
  <https://blogs.microsoft.com/blog/2023/03/16/introducing-microsoft-365-copilot-your-copilot-for-work/>.
* Monperrus (2018)

  Martin Monperrus.
  2018.
  Automatic Software Repair: A Bibliography.
  *ACM Comput. Surv.* 51,
  1 (2018), 17:1–17:24.

  <https://doi.org/10.1145/3105906>
* MSRC Team (2023)

  MSRC Team.
  2023.
  A proactive approach to more secure code.
  <https://msrc.microsoft.com/blog/2019/07/a-proactive-approach-to-more-secure-code/>.
* Nashid et al. (2023)

  Noor Nashid, Mifta
  Sintaha, and Ali Mesbah.
  2023.
  Retrieval-Based Prompt Selection for Code-Related
  Few-Shot Learning. In *45th IEEE/ACM
  International Conference on Software Engineering, ICSE 2023, Melbourne,
  Australia, May 14-20, 2023*. IEEE,
  2450–2462.

  <https://doi.org/10.1109/ICSE48619.2023.00205>
* Nguyen et al. (2013)

  Hoang Duong Thien Nguyen,
  Dawei Qi, Abhik Roychoudhury, and
  Satish Chandra. 2013.
  SemFix: program repair via semantic analysis. In
  *35th International Conference on Software
  Engineering, ICSE ’13, San Francisco, CA, USA, May 18-26, 2013*,
  David Notkin, Betty
  H. C. Cheng, and Klaus Pohl (Eds.).
  IEEE Computer Society, 772–781.

  <https://doi.org/10.1109/ICSE.2013.6606623>
* Nye et al. (2021)

  Maxwell I. Nye,
  Anders Johan Andreassen, Guy Gur-Ari,
  Henryk Michalewski, Jacob Austin,
  David Bieber, David Dohan,
  Aitor Lewkowycz, Maarten Bosma,
  David Luan, Charles Sutton, and
  Augustus Odena. 2021.
  Show Your Work: Scratchpads for Intermediate
  Computation with Language Models.
  *CoRR* abs/2112.00114
  (2021).
  arXiv:2112.00114
  <https://arxiv.org/abs/2112.00114>
* OpenAI (2023a)

  OpenAI.
  2023a.
  Codex Edit Model.
  <https://openai.com/blog/gpt-3-edit-insert>.
* OpenAI (2023b)

  OpenAI.
  2023b.
  GPT-3.5.
  <https://platform.openai.com/docs/models/gpt-3-5>.
* OpenAI (2023)

  OpenAI. 2023.
  GPT-4 Technical Report.
  *CoRR* abs/2303.08774
  (2023).

  <https://doi.org/10.48550/arXiv.2303.08774>
  arXiv:2303.08774
* Ouyang et al. (2022)

  Long Ouyang, Jeffrey Wu,
  Xu Jiang, Diogo Almeida,
  Carroll L. Wainwright, Pamela Mishkin,
  and et al. 2022.
  Training language models to follow instructions
  with human feedback. In *NeurIPS*.

  <http://papers.nips.cc/paper_files/paper/2022/hash/b1efde53be364a73914f58805a001731-Abstract-Conference.html>
* Pearce et al. (2021)

  Hammond Pearce, Benjamin
  Tan, Baleegh Ahmad, Ramesh Karri, and
  Brendan Dolan-Gavitt. 2021.
  Can OpenAI Codex and Other Large Language Models
  Help Us Fix Security Bugs?
  *CoRR* abs/2112.02125
  (2021).
  arXiv:2112.02125
  <https://arxiv.org/abs/2112.02125>
* Pearce et al. (2023)

  Hammond Pearce, Benjamin
  Tan, Baleegh Ahmad, Ramesh Karri, and
  Brendan Dolan-Gavitt. 2023.
  Examining Zero-Shot Vulnerability Repair with Large
  Language Models. In *44th IEEE Symposium on
  Security and Privacy, SP 2023, San Francisco, CA, USA, May 21-25, 2023*.
  IEEE, 2339–2356.

  <https://doi.org/10.1109/SP46215.2023.10179420>
* Prenner et al. (2022)

  Julian Aron Prenner, Hlib
  Babii, and Romain Robbes.
  2022.
  Can OpenAI’s Codex Fix Bugs?: An evaluation on
  QuixBugs. In *3rd IEEE/ACM International Workshop
  on Automated Program Repair, APR@ICSE 2022, Pittsburgh, PA, USA, May 19,
  2022*. IEEE, 69–75.

  <https://doi.org/10.1145/3524459.3527351>
* Rust Analyzer Team (2020)

  Rust Analyzer Team.
  2020.
  Rust Analyzer.
  <https://github.com/rust-lang/rust-analyzer>.
* Rust Team (2023a)

  Rust Team.
  2023a.
  Rust.
  <https://www.rust-lang.org/>.
* Rust Team (2023b)

  Rust Team.
  2023b.
  Rust Clippy Static Analysis.
  <https://doc.rust-lang.org/clippy>.
* Rust Team (2023c)

  Rust Team.
  2023c.
  The Rust community’s crate registry.
  <https://crates.io>.
* Rust Team (2023d)

  Rust Team.
  2023d.
  Rust error codes index.
  <https://doc.rust-lang.org/error_codes/error-index.html>.
* Rust Team (2023e)

  Rust Team.
  2023e.
  Rust Survey.
  <https://blog.rust-lang.org/2022/02/15/Rust-Survey-2021.html>.
* Saparov and He (2023)

  Abulhair Saparov and He
  He. 2023.
  Language Models Are Greedy Reasoners: A Systematic
  Formal Analysis of Chain-of-Thought.


  arXiv:2210.01240 [cs.CL]
* Sintaha et al. (2023)

  Mifta Sintaha, Noor
  Nashid, and Ali Mesbah.
  2023.
  Katana: Dual Slicing Based Context for Learning Bug
  Fixes.
  *ACM Trans. Softw. Eng. Methodol.*
  32, 4, Article 100
  (may 2023), 27 pages.

  <https://doi.org/10.1145/3579640>
* Stack Overflow (2021)

  Stack Overflow.
  2021.
  Stack Overflow survey.
  <https://insights.stackoverflow.com/survey/2021>.
* Tan et al. (2018)

  Shin Hwei Tan, Zhen Dong,
  Xiang Gao, and Abhik Roychoudhury.
  2018.
  Repairing crashes in Android apps. In
  *Proceedings of the 40th International Conference on
  Software Engineering, ICSE 2018, Gothenburg, Sweden, May 27 - June 03,
  2018*, Michel Chaudron,
  Ivica Crnkovic, Marsha Chechik, and
  Mark Harman (Eds.). ACM,
  187–198.

  <https://doi.org/10.1145/3180155.3180243>
* Tan and Roychoudhury (2015)

  Shin Hwei Tan and Abhik
  Roychoudhury. 2015.
  relifix: Automated Repair of Software Regressions.
  In *37th IEEE/ACM International Conference on
  Software Engineering, ICSE 2015, Florence, Italy, May 16-24, 2015, Volume
  1*, Antonia Bertolino,
  Gerardo Canfora, and Sebastian G.
  Elbaum (Eds.). IEEE Computer Society,
  471–482.

  <https://doi.org/10.1109/ICSE.2015.65>
* Touvron et al. (2023a)

  Hugo Touvron, Thibaut
  Lavril, Gautier Izacard, Xavier
  Martinet, Marie-Anne Lachaux,
  Timothée Lacroix, and et al.
  2023a.
  LLaMA: Open and Efficient Foundation Language
  Models.
  *CoRR* abs/2302.13971
  (2023).

  <https://doi.org/10.48550/arXiv.2302.13971>
  arXiv:2302.13971
* Touvron et al. (2023b)

  Hugo Touvron, Louis
  Martin, Kevin Stone, Peter Albert,
  Amjad Almahairi, Yasmine Babaei, and
  et al. 2023b.
  Llama 2: Open Foundation and Fine-Tuned Chat
  Models.
  *CoRR* abs/2307.09288
  (2023).

  <https://doi.org/10.48550/arXiv.2307.09288>
  arXiv:2307.09288
* Tufano et al. (2019)

  Michele Tufano, Cody
  Watson, Gabriele Bavota, Massimiliano Di
  Penta, Martin White, and Denys
  Poshyvanyk. 2019.
  An Empirical Study on Learning Bug-Fixing Patches
  in the Wild via Neural Machine Translation.
  *ACM Trans. Softw. Eng. Methodol.*
  28, 4 (2019),
  19:1–19:29.

  <https://doi.org/10.1145/3340544>
* van Tonder and Goues (2018)

  Rijnard van Tonder and
  Claire Le Goues. 2018.
  Static automated program repair for heap
  properties. In *Proceedings of the 40th
  International Conference on Software Engineering, ICSE 2018, Gothenburg,
  Sweden, May 27 - June 03, 2018*, Michel
  Chaudron, Ivica Crnkovic, Marsha
  Chechik, and Mark Harman (Eds.).
  ACM, 151–162.

  <https://doi.org/10.1145/3180155.3180250>
* Wang et al. (2021)

  Yue Wang, Weishi Wang,
  Shafiq R. Joty, and Steven C. H. Hoi.
  2021.
  CodeT5: Identifier-aware Unified Pre-trained
  Encoder-Decoder Models for Code Understanding and Generation. In
  *Proceedings of the 2021 Conference on Empirical
  Methods in Natural Language Processing, EMNLP 2021, Virtual Event / Punta
  Cana, Dominican Republic, 7-11 November, 2021*,
  Marie-Francine Moens,
  Xuanjing Huang, Lucia Specia, and
  Scott Wen-tau Yih (Eds.).
  Association for Computational Linguistics,
  8696–8708.

  <https://doi.org/10.18653/v1/2021.emnlp-main.685>
* Wen et al. (2018)

  Ming Wen, Junjie Chen,
  Rongxin Wu, Dan Hao, and
  Shing-Chi Cheung. 2018.
  Context-aware patch generation for better automated
  program repair. In *Proceedings of the 40th
  International Conference on Software Engineering, ICSE 2018, Gothenburg,
  Sweden, May 27 - June 03, 2018*, Michel
  Chaudron, Ivica Crnkovic, Marsha
  Chechik, and Mark Harman (Eds.).
  ACM, 1–11.

  <https://doi.org/10.1145/3180155.3180233>
* White et al. (2016)

  Martin White, Michele
  Tufano, Christopher Vendome, and Denys
  Poshyvanyk. 2016.
  Deep learning code fragments for code clone
  detection. In *Proceedings of the 31st IEEE/ACM
  International Conference on Automated Software Engineering, ASE 2016,
  Singapore, September 3-7, 2016*, David
  Lo, Sven Apel, and Sarfraz Khurshid
  (Eds.). ACM, 87–98.

  <https://doi.org/10.1145/2970276.2970326>
* Xia et al. (2023a)

  Chunqiu Steven Xia, Yifeng
  Ding, and Lingming Zhang.
  2023a.
  Revisiting the Plastic Surgery Hypothesis via Large
  Language Models.


  arXiv:2303.10494 [cs.SE]
* Xia et al. (2022)

  Chunqiu Steven Xia,
  Yuxiang Wei, and Lingming Zhang.
  2022.
  Practical Program Repair in the Era of Large
  Pre-trained Language Models.


  arXiv:2210.14179 [cs.SE]
* Xia et al. (2023b)

  Chunqiu Steven Xia,
  Yuxiang Wei, and Lingming Zhang.
  2023b.
  Automated Program Repair in the Era of Large
  Pre-trained Language Models. In *45th IEEE/ACM
  International Conference on Software Engineering, ICSE 2023, Melbourne,
  Australia, May 14-20, 2023*. IEEE,
  1482–1494.

  <https://doi.org/10.1109/ICSE48619.2023.00129>
* Xuan et al. (2017)

  Jifeng Xuan, Matias
  Martinez, Favio Demarco, Maxime Clement,
  Sebastian R. Lamelas Marcote, Thomas
  Durieux, Daniel Le Berre, and Martin
  Monperrus. 2017.
  Nopol: Automatic Repair of Conditional Statement
  Bugs in Java Programs.
  *IEEE Trans. Software Eng.*
  43, 1 (2017),
  34–55.

  <https://doi.org/10.1109/TSE.2016.2560811>
* Yang et al. (2023)

  Deheng Yang, Xiaoguang
  Mao, Liqian Chen, Xuezheng Xu,
  Yan Lei, David Lo, and
  Jiayu He. 2023.
  TransplantFix: Graph Differencing-Based Code
  Transplantation for Automated Program Repair. In
  *Proceedings of the 37th IEEE/ACM International
  Conference on Automated Software Engineering* (Rochester, MI, USA)
  *(ASE ’22)*. Association for
  Computing Machinery, New York, NY, USA, Article
  107, 13 pages.

  <https://doi.org/10.1145/3551349.3556893>
* Ye et al. (2022)

  He Ye, Matias Martinez,
  and Martin Monperrus. 2022.
  Neural Program Repair with Execution-based
  Backpropagation. In *44th IEEE/ACM 44th
  International Conference on Software Engineering, ICSE 2022, Pittsburgh,
  PA, USA, May 25-27, 2022*. ACM,
  1506–1518.

  <https://doi.org/10.1145/3510003.3510222>
* Yuan and Banzhaf (2020)

  Yuan Yuan and Wolfgang
  Banzhaf. 2020.
  ARJA: Automated Repair of Java Programs via
  Multi-Objective Genetic Programming.
  *IEEE Trans. Software Eng.*
  46, 10 (2020),
  1040–1067.

  <https://doi.org/10.1109/TSE.2018.2874648>
* Zhu et al. (2021)

  Qihao Zhu, Zeyu Sun,
  Yuan-an Xiao, Wenjie Zhang,
  Kang Yuan, Yingfei Xiong, and
  Lu Zhang. 2021.
  A syntax-guided edit decoder for neural program
  repair. In *ESEC/FSE ’21: 29th ACM Joint
  European Software Engineering Conference and Symposium on the Foundations of
  Software Engineering, Athens, Greece, August 23-28, 2021*,
  Diomidis Spinellis,
  Georgios Gousios, Marsha Chechik, and
  Massimiliano Di Penta (Eds.). ACM,
  341–353.

  <https://doi.org/10.1145/3468264.3468544>

Experimental support, please
[view the build logs](./2308.05177v1/__stdout.txt)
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