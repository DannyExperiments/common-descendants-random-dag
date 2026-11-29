# Q3395 literature and source check

**29 November 2026.** High confidence in the exact question and prior published results. I found no explicit prior law for the normalized intersection, with moderate confidence in the historical search coverage. Burghart’s published first-moment limit and Janson’s one-vertex limit law are established prior work.

## Exact scope and attribution

- Fabian Burghart, *Ancestries and Descendants in a Random DAG*, AofA 2026, article 7, p. 7:2, problem (i), asks for the mean constant and the asymptotic distribution of the intersection of the descendant sets of \(n\) and \(n+1\), scaled by \(n^{-(d-1)/d}\). The proceedings give the mean in Theorem 2 and explicitly leave the distribution for future work. The full arXiv v1, §1, does the same for this problem. The version shown on the arXiv record was v1. The full-version abstract’s description of answering two questions must be read with §1, which explicitly scopes the answer to (i) to its first moment. Theorem 8 concerns earliest non-descendants, a separate question. [Published proceedings, pp. 7:2–7:3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol381-aofa2026/LIPIcs.AofA.2026.7/LIPIcs.AofA.2026.7.pdf#page=2) · [Full-version §1](https://arxiv.org/html/2606.30475v1#S1) · [arXiv version record](https://arxiv.org/abs/2606.30475)
- The model is one recursive multigraph with vertex \(1\) a sink and each vertex \(j\ge2\) independently choosing \(d\) uniform endpoints in \([j-1]\), with replacement; parallel arrows are allowed. Reachability follows the arrows to earlier vertices. The same smaller graph is used for both descendant sets. Starting vertices can be included via length-zero paths. Excluding them changes counts by at most two, which vanishes after scaling for fixed \(d\ge2\). The case \(d=1\) uses a different scale and Burghart cites its prior geometric law. [Burghart, published pp. 7:1–7:3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol381-aofa2026/html/LIPIcs.AofA.2026.7/LIPIcs.AofA.2026.7.html)
- Janson’s original Problem 9.7, printed p. 798, treats \(d=2\); Burghart extends its formulation to all fixed \(d\ge2\). Janson gives the singleton law for all fixed \(d\ge2\) in Theorem 1.4, the joint independent limiting singleton counts in the binary case in Theorem 9.4, and the early coupling before the first shared vertex in its proof. Remark 9.5 discusses differing starting-label sequences. Section 10.1's “several roots” changes the number of bottom sinks and still explores from one top vertex; it does not provide a same-graph union law. [Janson, Theorem 1.4 and §§9.2, 10.1](https://onlinelibrary.wiley.com/doi/full/10.1002/rsa.21195)
- Burghart’s full-version Remark 4 and Eq. (8) already use inclusion–exclusion and give the union's limiting first moment; Remark 3 gives intersection first moments for finitely many bounded-offset starting vertices. The analogous distribution argument requires a common coupling of the union with its two component sets. Up to the early cutoff, on the no-collision event, the union's active frontier is the sum of the singletons' frontiers. A marginal union law alone cannot identify that coupling. [Full-version Theorem 2 and Remarks 3–4](https://arxiv.org/html/2606.30475v1#S1.SS1)

## Checked reduction and constant

The top arrow from \(n+1\) hits \(n\) with probability at most \(d/n\) across all \(d\) arrows. Conditional on no hit, the two initial \(d\)-tuples are independent uniform samples from \([n-1]\), independent of the lower graph. The common early clock is the descending logarithmic time \(\log((n-1)/k)\), read at \(k=\lfloor un\rfloor\). Each active arrow hits the next label with probability \(1/k\), which is the event probability from an exponential clock over \(\log(k/(k-1))\). The dense scale is \(k\asymp n^{(d-1)/d}\). Unlike logarithmic time, this scale gives the vertex-count Riemann integral.

~~~text
n top start             n+1 top start
     d arrows          d arrows
        ↓                 ↓
         same lower graph [n−1]

early amplitudes         ξ₁              ξ₂             ξ₁+ξ₂
observed sets            D_n             D_{n+1}        D_n ∪ D_{n+1}
normalized intersection = normalized |D_n| + |D_{n+1}| − |D_n ∪ D_{n+1}|
~~~

With \(a=d/(d-1)\), \(\xi_i=(d-1)G_i\) and independent \(G_i\sim\mathrm{Gamma}(a,1)\), the singleton transfer function is \(\pi\xi^{1/d}/(d\sin(\pi/d))\). The sum-amplitude transfer, applied in the same coupling, gives the packet's difference of powers. Since \(G_1+G_2\sim\mathrm{Gamma}(2a,1)\), the proposed law's expectation agrees with Burghart’s first-moment bracket. For \(d=2\), the mean is \(13\pi^{3/2}/64\). The published and arXiv versions of Burghart's restatement of Janson contain a sign typo in the displayed gamma density's power. The stated shape \(a\) means density proportional to \(x^{a-1}e^{-x}\), with positive exponent \(1/(d-1)\). Janson’s own shape and moment formulas agree with the packet. [Janson, Theorem 1.4 and (1.8)](https://onlinelibrary.wiley.com/doi/full/10.1002/rsa.21195) · [Burghart, Theorems 1–2](https://arxiv.org/html/2606.30475v1#S1)

Searches covered author/title and exact question text, intersection and union terminology, recursive circuits, and normalized overlap of reachable sets. A November preprint citing Burghart concerns dependency network edge loss, with a different observable. The defensible novelty wording is “a joint extension of Janson’s exploration limit yielding the distribution left open in Burghart’s problem (i).” [November citing preprint](https://arxiv.org/abs/2611.16326)
