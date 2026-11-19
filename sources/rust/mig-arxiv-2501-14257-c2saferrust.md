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

**arXiv:2501.14257** (cs)

[Submitted on 24 Jan 2025 ([v1](https://arxiv.org/abs/2501.14257v1)), last revised 4 Dec 2025 (this version, v2)]

Title:C2SaferRust: Transforming C Projects into Safer Rust with NeuroSymbolic Techniques
========================================================================================

Authors:[Vikram Nitin](https://arxiv.org/search/cs?searchtype=author&query=Nitin,+V), [Rahul Krishna](https://arxiv.org/search/cs?searchtype=author&query=Krishna,+R), [Luiz Lemos do Valle](https://arxiv.org/search/cs?searchtype=author&query=Valle,+L+L+d), [Baishakhi Ray](https://arxiv.org/search/cs?searchtype=author&query=Ray,+B)

View a PDF of the paper titled C2SaferRust: Transforming C Projects into Safer Rust with NeuroSymbolic Techniques, by Vikram Nitin and 3 other authors

[View PDF](/pdf/2501.14257)
[HTML (experimental)](https://arxiv.org/html/2501.14257v2)
> Abstract:In recent years, there has been a lot of interest in converting C code to Rust, to benefit from the memory and thread safety guarantees of Rust. C2Rust is a rule-based system that can automatically convert C code to functionally identical Rust, but the Rust code that it produces is non-idiomatic, i.e., makes extensive use of unsafe Rust, a subset of the language that doesn't have memory or thread safety guarantees. At the other end of the spectrum are LLMs, which produce idiomatic Rust code, but these have the potential to make mistakes and are constrained in the length of code they can process. In this paper, we present C2SaferRust, a novel approach to translate C to Rust that combines the strengths of C2Rust and LLMs. We first use C2Rust to convert C code to non-idiomatic, unsafe Rust. We then decompose the unsafe Rust code into slices that can be individually translated to safer Rust by an LLM. After processing each slice, we run end-to-end test cases to verify that the code still functions as expected. We also contribute a benchmark of 7 real-world programs, translated from C to unsafe Rust using C2Rust. Each of these programs also comes with end-to-end test cases. On this benchmark, we are able to reduce the number of raw pointers by up to 38%, and reduce the amount of unsafe code by up to 28%, indicating an increase in safety. The resulting programs still pass all test cases. C2SaferRust also shows convincing gains in performance against two previous techniques for making Rust code safer.

|  |  |
| --- | --- |
| Subjects: | Software Engineering (cs.SE) |
| Cite as: | [arXiv:2501.14257](https://arxiv.org/abs/2501.14257) [cs.SE] |
|  | (or  [arXiv:2501.14257v2](https://arxiv.org/abs/2501.14257v2) [cs.SE] for this version) |
|  | <https://doi.org/10.48550/arXiv.2501.14257> Focus to learn more  arXiv-issued DOI via DataCite |

Submission history
------------------

From: Vikram Nitin [[view email](/show-email/69c603b1/2501.14257)]   
**[[v1]](/abs/2501.14257v1)**
Fri, 24 Jan 2025 05:53:07 UTC (891 KB)  
**[v2]**
Thu, 4 Dec 2025 19:06:15 UTC (739 KB)

Full-text links:

Access Paper:
-------------

View a PDF of the paper titled C2SaferRust: Transforming C Projects into Safer Rust with NeuroSymbolic Techniques, by Vikram Nitin and 3 other authors

* [View PDF](/pdf/2501.14257)
* [HTML (experimental)](https://arxiv.org/html/2501.14257v2)
* [TeX Source](/src/2501.14257)

[![license icon](https://arxiv.org/icons/licenses/by-4.0.png)view license](http://creativecommons.org/licenses/by/4.0/ "Rights to this article")

### Additional Features

* [Audio Summary](/audio/2501.14257)

### Current browse context:

cs.SE

[< prev](/prevnext?id=2501.14257&function=prev&context=cs.SE "previous in cs.SE (accesskey p)")
  |   
[next >](/prevnext?id=2501.14257&function=next&context=cs.SE "next in cs.SE (accesskey n)")

[new](/list/cs.SE/new)
 | 
[recent](/list/cs.SE/recent)
 | [2025-01](/list/cs.SE/2025-01)

Change to browse by:

[cs](/abs/2501.14257?context=cs)

### References & Citations

* [SciX](https://scixplorer.org/abs/arXiv:2501.14257)
* [Google Scholar](https://scholar.google.com/scholar_lookup?arxiv_id=2501.14257)
* [Semantic Scholar](https://api.semanticscholar.org/arXiv:2501.14257)

export BibTeX citation
Loading...

BibTeX formatted citation
-------------------------

×

loading...

Data provided by:

### Bookmark

[![BibSonomy](/static/browse/0.3.4/images/icons/social/bibsonomy.png)](http://www.bibsonomy.org/BibtexHandler?requTask=upload&url=https://arxiv.org/abs/2501.14257&description=C2SaferRust:%20Transforming%20C%20Projects%20into%20Safer%20Rust%20with%20NeuroSymbolic%20Techniques "Bookmark on BibSonomy")
[![Reddit](/static/browse/0.3.4/images/icons/social/reddit.png)](https://reddit.com/submit?url=https://arxiv.org/abs/2501.14257&title=C2SaferRust:%20Transforming%20C%20Projects%20into%20Safer%20Rust%20with%20NeuroSymbolic%20Techniques "Bookmark on Reddit")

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

[Which authors of this paper are endorsers?](/auth/show-endorsers/2501.14257) |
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