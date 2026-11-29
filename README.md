# A limiting law for common descendants in the uniform random directed acyclic graph

[![Repository verification](https://github.com/DannyExperiments/common-descendants-random-dag/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/common-descendants-random-dag/actions/workflows/verify.yml)
[![Exact finite frontier replay](https://github.com/DannyExperiments/common-descendants-random-dag/actions/workflows/diagnostics.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/common-descendants-random-dag/actions/workflows/diagnostics.yml)
[![Partial Lean verification](https://github.com/DannyExperiments/common-descendants-random-dag/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/common-descendants-random-dag/actions/workflows/lean.yml)
[![PDF build](https://github.com/DannyExperiments/common-descendants-random-dag/actions/workflows/pdf.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/common-descendants-random-dag/actions/workflows/pdf.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24642303.svg)](https://doi.org/10.5281/zenodo.24642303)

**How large is the overlap between the descendants of two consecutive vertices?** Fix an integer $d\ge 2$. Each new vertex chooses $d$ independent uniform earlier vertices as arrow targets, with replacement. Let $D_j$ contain $j$ and every vertex reachable from it. If $G_1,G_2$ are independent unit-scale gamma variables of shape $d/(d-1)$, the limiting distribution is

$$
\frac{|D_n\cap D_{n+1}|}{n^{(d-1)/d}}\ \Longrightarrow\ \frac{\pi(d-1)^{1/d}}{d\sin(\pi/d)}
\left(G_1^{1/d}+G_2^{1/d}-(G_1+G_2)^{1/d}\right).
$$

The same two gamma variables appear in the individual counts and in the union term. Burghart determined the limiting first moment and asked for the distribution. Janson previously obtained the one-start law and stated the binary overlap question. [Paper (PDF)](paper/main.pdf) · [TeX source](paper/main.tex) · [Complete proof](proof/PROOF.md) · [Original question, p. 7:2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol381-aofa2026/LIPIcs.AofA.2026.7/LIPIcs.AofA.2026.7.pdf#page=2) · [Janson, §9.2](https://arxiv.org/html/2302.12467v2#S9.SS2)

## Explore the proof in 3D

![Rotating nine-vertex DAG showing two descendant sets, their union and their intersection.](figures/guide.gif)

Follow vertices 8 and 9 separately on the same graph. Each reaches seven vertices, and their union reaches all nine. Their intersection therefore has five vertices. The offline viewer also lets you vary the two gamma inputs and see how their shared sum affects the limiting overlap. [Illustrated guide](figures/README.md) · [Offline interactive viewer](figures/explore.html)

## How the union keeps the two starts coupled

At high labels the two frontiers rarely collide. On this scale independent branching processes supply their two gamma amplitudes and the union starts with their sum. In the dense window, labels are scaled by $n^{(d-1)/d}$. Conditional on an amplitude $K$, the limiting hit profile is $K/(K+x^d)$. Its integral is proportional to $K^{1/d}$. Tracking the union through this window puts its sum and the two singleton amplitudes in the same joint law. Inclusion–exclusion then gives the displayed answer. [Mathematical audit](audits/MATHEMATICS.md)

Independent finite calculations verified the exposure recursion on three exact joint laws. Lean checks four supporting arithmetic lemmas. The limiting distribution follows from the complete probability argument. Internally reviewed, not peer reviewed. [Verification scope](CLAIMS_EVIDENCE_MATRIX.md) · [Replay instructions](REPRODUCIBILITY.md) · [Prior work](audits/PRIORITY.md) · [AI disclosure](AI_DISCLOSURE.md)
