---
title: "Privileged bases in the transformer residual stream"
url: https://www.anthropic.com/research/privileged-bases-in-the-transformer-residual-stream
kind: research
date_published: "2023-03-16"
date_copied: 2026-12-05
route: direct
---

# Privileged bases in the transformer residual stream

[Read Paper](https://transformer-circuits.pub/2023/privileged-basis/index.html)

### Abstract

Our mathematical theories of the Transformer architecture suggest that individual coordinates in the residual stream should have no special significance (that is, the basis directions should be in some sense "arbitrary" and no more likely to encode information than random directions). Recent work has shown that this observation is false in practice. We investigate this phenomenon and provisionally conclude that the per-dimension normalizers in the Adam optimizer are to blame for the effect.  

We explore two other obvious sources of basis dependency in a Transformer: Layer normalization, and finite-precision floating-point calculations. We confidently rule these out as being the source of the observed basis-alignment.
