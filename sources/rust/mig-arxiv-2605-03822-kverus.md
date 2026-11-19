[Skip to main content](#content)
[![archive](https://static.arxiv.org/static/design-system/latest/logos/arxiv-logo.svg)](https://arxiv.org/)
[Search](https://arxiv.org/search)


[Submit](https://arxiv.org/submit)
[Donate](https://info.arxiv.org/about/donate.html)
[Log in](https://arxiv.org/login) 

Search arXiv

Press Enter to search · [Advanced search](https://arxiv.org/search/advanced)

Computer Science > Software Engineering
=======================================

**arXiv:2605.03822** (cs)

[Submitted on 5 May 2026 ([v1](https://arxiv.org/abs/2605.03822v1)), last revised 2 Aug 2026 (this version, v2)]

Title:KVerus: Scalable and Resilient Formal Verification Proof Generation for Rust Code
=======================================================================================

Authors:[Yuwei Liu](https://arxiv.org/search/cs?searchtype=author&query=Liu,+Y), [Xinyi Wan](https://arxiv.org/search/cs?searchtype=author&query=Wan,+X), [Yanhao Wang](https://arxiv.org/search/cs?searchtype=author&query=Wang,+Y), [Minghua Wang](https://arxiv.org/search/cs?searchtype=author&query=Wang,+M), [Lin Huang](https://arxiv.org/search/cs?searchtype=author&query=Huang,+L), [Tao Wei](https://arxiv.org/search/cs?searchtype=author&query=Wei,+T)

View a PDF of the paper titled KVerus: Scalable and Resilient Formal Verification Proof Generation for Rust Code, by Yuwei Liu and 5 other authors

[View PDF](/pdf/2605.03822)
[HTML (experimental)](https://arxiv.org/html/2605.03822v2)
> Abstract:Formal verification provides the highest assurance of software correctness and security, but its application to large-scale, evolving systems remains a major challenge. While large language models (LLMs) have shown promise in automating proof generation, they often fail in real-world settings due to their inability to handle complex cross-module dependencies or changes in the codebase or the verification toolchain. We identify the fundamental problem as the Semantic-Structural Gap: LLMs operate on semantic code patterns, whereas formal verification is governed by rigid structural dependencies, a disconnect that leads to brittle, unsustainable proofs.
>   
> To bridge this gap, we propose a new paradigm of self-adaptive verification and present KVerus, a retrieval-augmented system for Verus-based Rust verification that can adapt to an evolving software environment. KVerus constructs a dynamic knowledge base of code metadata, lemma semantics, and toolchain specifics. By combining dependency-aware program analysis, semantic lemma indexing, and error-driven self-refinement, it can navigate intricate cross-file dependencies to synthesize proofs and automatically repair proofs when faced with common evolutionary changes. Across three single-file benchmarks, KVerus verifies 80.2% of tasks, outperforming the state-of-the-art AutoVerus (56.9%) and degrades less than AutoVerus under breaking Verus updates. On three repository-level benchmarks with cross-file dependencies, KVerus achieves a 51.0% success rate, compared to 4.5% for a multi-round prompting baseline. Finally, on the Asterinas Rust OS kernel, KVerus produces upstream-accepted proofs that verify 23 previously unverified functions (21.0% of proof code) in the memory-management module. KVerus represents a significant step towards making formal verification a scalable and sustainable practice for modern, security-critical software.

|  |  |
| --- | --- |
| Comments: | Accepted at ASE 2026 |
| Subjects: | Software Engineering (cs.SE); Cryptography and Security (cs.CR) |
| Cite as: | [arXiv:2605.03822](https://arxiv.org/abs/2605.03822) [cs.SE] |
|  | (or  [arXiv:2605.03822v2](https://arxiv.org/abs/2605.03822v2) [cs.SE] for this version) |
|  | <https://doi.org/10.48550/arXiv.2605.03822> Focus to learn more  arXiv-issued DOI via DataCite |

Submission history
------------------

From: Yuwei Liu [[view email](/show-email/8ee60102/2605.03822)]   
**[[v1]](/abs/2605.03822v1)**
Tue, 5 May 2026 14:50:24 UTC (311 KB)  
**[v2]**
Sun, 2 Aug 2026 11:14:47 UTC (399 KB)

Full-text links:

Access Paper:
-------------

View a PDF of the paper titled KVerus: Scalable and Resilient Formal Verification Proof Generation for Rust Code, by Yuwei Liu and 5 other authors

* [View PDF](/pdf/2605.03822)
* [HTML (experimental)](https://arxiv.org/html/2605.03822v2)
* [TeX Source](/src/2605.03822)

[![license icon](https://arxiv.org/icons/licenses/by-4.0.png)view license](http://creativecommons.org/licenses/by/4.0/ "Rights to this article")

### Additional Features

* [Audio Summary](/audio/2605.03822)

### Current browse context:

cs.SE

[< prev](/prevnext?id=2605.03822&function=prev&context=cs.SE "previous in cs.SE (accesskey p)")
  |   
[next >](/prevnext?id=2605.03822&function=next&context=cs.SE "next in cs.SE (accesskey n)")

[new](/list/cs.SE/new)
 | 
[recent](/list/cs.SE/recent)
 | [2026-05](/list/cs.SE/2026-05)

Change to browse by:

[cs](/abs/2605.03822?context=cs)  
[cs.CR](/abs/2605.03822?context=cs.CR)

### References & Citations

* [SciX](https://scixplorer.org/abs/arXiv:2605.03822)
* [Google Scholar](https://scholar.google.com/scholar_lookup?arxiv_id=2605.03822)
* [Semantic Scholar](https://api.semanticscholar.org/arXiv:2605.03822)

export BibTeX citation
Loading...

BibTeX formatted citation
-------------------------

×

loading...

Data provided by:

### Bookmark

[![BibSonomy](/static/browse/0.3.4/images/icons/social/bibsonomy.png)](http://www.bibsonomy.org/BibtexHandler?requTask=upload&url=https://arxiv.org/abs/2605.03822&description=KVerus:%20Scalable%20and%20Resilient%20Formal%20Verification%20Proof%20Generation%20for%20Rust%20Code "Bookmark on BibSonomy")
[![Reddit](/static/browse/0.3.4/images/icons/social/reddit.png)](https://reddit.com/submit?url=https://arxiv.org/abs/2605.03822&title=KVerus:%20Scalable%20and%20Resilient%20Formal%20Verification%20Proof%20Generation%20for%20Rust%20Code "Bookmark on Reddit")

Bibliographic Tools

Bibliographic and Citation Tools
================================

Bibliographic Explorer Toggle

Bibliographic Explorer *([What is the Explorer?](https://info.arxiv.org/labs/showcase.html#arxiv-bibliographic-explorer))*

Connected Papers Toggle

Connected Papers *([What is Connected Papers?](https://www.connectedpapers.com/about))*

Litmaps Toggle

Litmaps *([What is Litmaps?](https://www.litmaps.co/))*

scite.ai Toggle

scite Smart Citations *([What are Smart Citations?](https://www.scite.ai/))*

Code, Data, Media

Code, Data and Media Associated with this Article
=================================================

alphaXiv Toggle

alphaXiv *([What is alphaXiv?](https://alphaxiv.org/))*

Links to Code Toggle

CatalyzeX Code Finder for Papers *([What is CatalyzeX?](https://www.catalyzex.com))*

DagsHub Toggle

DagsHub *([What is DagsHub?](https://dagshub.com/))*

GotitPub Toggle

Gotit.pub *([What is GotitPub?](http://gotit.pub/faq))*

Huggingface Toggle

Hugging Face *([What is Huggingface?](https://huggingface.co/huggingface))*

ScienceCast Toggle

ScienceCast *([What is ScienceCast?](https://sciencecast.org/welcome))*

Demos

Demos
=====

Replicate Toggle

Replicate *([What is Replicate?](https://replicate.com/docs/arxiv/about))*

Spaces Toggle

Hugging Face Spaces *([What is Spaces?](https://huggingface.co/docs/hub/spaces))*

Spaces Toggle

TXYZ.AI *([What is TXYZ.AI?](https://txyz.ai))*

Related Papers

Recommenders and Search Tools
=============================

Link to Influence Flower

Influence Flower *([What are Influence Flowers?](https://influencemap.cmlab.dev/))*

Core recommender toggle

CORE Recommender *([What is CORE?](https://core.ac.uk/services/recommender))*

About arXivLabs

arXivLabs: experimental projects with community collaborators
=============================================================

arXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website.

Both individuals and organizations that work with arXivLabs have embraced and accepted our values of openness, community, excellence, and user data privacy. arXiv is committed to these values and only works with partners that adhere to them.

Have an idea for a project that will add value for arXiv's community? [**Learn more about arXivLabs**](https://info.arxiv.org/labs/index.html).

[Which authors of this paper are endorsers?](/auth/show-endorsers/2605.03822) |
[Disable MathJax](javascript:setMathjaxCookie()) ([What is MathJax?](https://info.arxiv.org/help/mathjax.html))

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