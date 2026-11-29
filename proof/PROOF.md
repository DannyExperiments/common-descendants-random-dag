# Q3395: limiting law for common descendants in the uniform random d-DAG

## Source and exact scope

Fabian Burghart, *Ancestries and Descendants in a Random DAG*, AofA 2026, [published proceedings, problem (i), p. 7:2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol381-aofa2026/LIPIcs.AofA.2026.7/LIPIcs.AofA.2026.7.pdf#page=2) (July 13, 2026); [full arXiv version 2606.30475v1, §1, p. 2](https://arxiv.org/pdf/2606.30475v1#page=2). The question asks: “What is the asymptotic distribution of n^{−(d−1)/d}|D_n ∩ D_{n+1}|, assuming it exists?” Mathematical typography normalized. The original binary question is Svante Janson's Problem 9.7 in [*The number of descendants in a random directed acyclic graph*](https://doi.org/10.1002/rsa.21195), also [author HTML §9.2](https://arxiv.org/html/2302.12467v2#S9.SS2).

Fix d≥2. Vertex j independently sends d arrows to uniform vertices of {1,…,j−1}, with replacement. D_j includes j and all vertices it can reach along arrows in the same graph process.

## Answer

Let G₁,G₂ be independent gamma variables with shape d/(d−1) and unit scale, and put c_d = π(d−1)^{1/d}/[d sin(π/d)]. Then

    n^{−(d−1)/d}|D_n ∩ D_{n+1}|
      ⇒ c_d[G₁^{1/d}+G₂^{1/d}−(G₁+G₂)^{1/d}].

The bracket is strictly positive and nonconstant: it is continuous and positive on the positive quadrant and scales with homogeneity 1/d. The gamma pair has full support there. One must use the same gamma variables in all three terms. Marginal convergence for the union and both sets is not enough.

## Proof

Set r=d−1, N=n^{r/d}. The probability that any arrow from n+1 hits n is at most d/n. Conditional on none doing so, the two starting vertices each supply d independent arrows to [n−1], with all 2d arrows independent. The smaller graph is unaffected by this conditioning. Work in this model until the final step; the exceptional event contributes O(1/n) to total variation.

**Descending exposure.** For each nonempty color set A⊆{1,2}, independently of our choice of which process to *observe*, explore the union of descendants of those starting vertices. At level k, let Y^A_k count arrows from already discovered vertices into [k], with endpoints in [k] not yet exposed. An arrow from a shared already discovered vertex is counted once in the union. Each arrow, conditionally on that exploration's own history, is independently uniform on [k]. To see this, expose on each step just the identities of the arrows hitting k, not targets below k; the outgoing arrows at newly discovered k are fresh and have independent uniform endpoints below k. Define Z_k to count hits and J_k=1_{Z_k>0}. Suppressing A, for k≥2 the exact recursion is

    Z_k | F_k ~ Bin(Y_k,1/k),      Y_{k−1}=Y_k−Z_k+dJ_k.

There is no need to assert this conditional binomial law in a joint filtration; all probability bounds below hold in each marginal filtration and can be combined by a finite union bound. Observe all three processes in the same graph. The initial state at n−1 is d or 2d according as A is a singleton or both colors. The below-start descendant count is ∑_{k=1}^{n−1}J_k, with J₁=1_{Y₁>0}.

**High and intermediate levels.** Let R_k=∏_{i=1}^{r}(k+i), and W_k=R_kY_k. Since R_k/R_{k−1}=1+r/k, downwards W is a supermartingale, and its conditional decrease is
     
    D_k = d R_{k−1}[Y_k/k−1+(1−1/k)^{Y_k}]
        ∈ [0, C W_k²/k^{d+1}].

The upper bound uses the expected number of pairs of hits to bound E[Z_k−J_k|F_k]. Further, the conditional variance of W_{k−1} is at most C R_{k−1}² Y_k/k, because Var(Z_k)≤Y_k/k and Var(J_k)≤E[J_k]≤Y_k/k. Hence E W_k≤C n^r for k≥1, and E W_k²≤C n^{2r}: sum the conditional variance bound C n^r k^{d−2} from n−1 downwards, using the nonnegative conditional mean ≤W_k at each step. Constants depend only on d.

Fix 0<u<1 and b>1, with j=⌊un⌋ and h=⌊bN⌋. As n→∞ one has 2≤h<j≤n−1. The martingale part of (W_h−W_j)/n^r has L² norm ≤C u^{r/2} by the variance sum up to j. Its predictable drift has L¹ norm bounded by C n^r h^{−d}≤C' b^{−d}. Thus limsup_n E|W_h/n^r−W_j/n^r|≤C(u^{r/2}+b^{−d}), uniformly over the three explorations.

At fixed u, the vector (W_j^{1},W_j^{2},W_j^{12})/n^r converges in law to u^r(B₁(t),B₂(t),B₁(t)+B₂(t)), where t=log(1/u) and B₁,B₂ are independent particle splitting processes with d particles each initially and rate-one clocks, each split replacing one particle by d. For details, use continuous time intervals of length log(k/(k−1)) at descending step k. On the event that the total population is at most M, the independent clocks of existing particles ring in such an interval with independent probabilities 1/k. The chance of two or more splits, including a clock of a newborn particle, in that interval is O_d(M²/k²) for fixed M≥d: until the second split the rate is at most M+r, giving domination by an appropriate Poisson clock stopped at its second ring. In the graph this coupling is used only until the first step with multiple hits across either color, so the two active frontiers and their union agree with the branch populations at clean steps; the union has their sum. The exploration can reveal arrows in the two colors together until this first coupling failure. At each clean step different arrows come from separately sampled vertex-arrow slots; conditional uniformity is preserved by exposing only which hit and leaving the others unrevealed. The sum of failure probabilities for k≥j+1 is O_d(M²/(un)); the probability of exceeding M in the splitting processes tends to zero with M for fixed u by the first-moment bound on their increasing populations. The cumulative time is log((n−1)/j)→t, and at deterministic t there is no jump almost surely. Also R_j/n^r→u^r. This proves the stated joint convergence.

For a process from one particle the generating function F_t(s) solves ∂_t F=F^d−F, F₀=s, by conditioning on the initial clock. Solving gives F_t(s)=s[e^{rt}(1−s^r)+s^r]^{−1/r}. Substituting s=exp(−λe^{−rt}) gives limit (1+rλ)^{−1/r}. From d particles the generating functions multiply, so u^r B_i(log(1/u))⇒ξ_i=rG_i as u↓0, independently for i=1,2. In particular the early limit is the coupled triple Ξ=(ξ₁,ξ₂,ξ₁+ξ₂). The intermediate estimate implies that for every bounded 1-Lipschitz function f of the triple,

    limsup_n |E f(W_h/n^r)−E f(Ξ)| ≤ C b^{−d}.

Indeed first compare to W_j, take n→∞ at fixed u, and then let u↓0. Here and below vector quantities carry the three color-set coordinates.

**Dense window and counting.** Fix 0<a<b. Start at x₀=h/N and scale Y_k by N. For each marginal chain, if x=k/N and y=Y_k/N, the mean change per step divided by 1/N is

    −y/x + d(1−exp(−y/x)) + O(1/N)

on a≤x≤b and bounded y. The error follows by expanding log(1−1/k), uniformly on those sets. The ODE in the coordinate x decreasing from x₀ is

    y'(x)= y(x)/x − d(1−exp(−y(x)/x)),     y(x₀)=Y_h/N.

Here are the required error controls. The initial values Y_h/N are tight by E W_h≤C n^r and N^d=n^r. On this interval Y_k≤Y_h+dh, deterministically. Martingale errors in the scaled process, stopped if a fixed bound for y is exceeded, have total variance O_{a,b}(1/N) by the variance bound for −Z_k+dJ_k, and Doob's inequality makes their maximum o_P(1). On every such bounded region the displayed drift is Lipschitz in y with a constant bounded in terms of a,d. The ODE remains nonnegative and grows by at most d per unit of backwards x, so choosing the bound above any fixed initial cutoff plus db also contains the ODE. Its local Euler errors are O_{a,b}(1/N²) on this region. The integral recursion for the difference of the chain and the sampled ODE is bounded by the supremum cumulative martingale error plus O(1/N) plus (C/N) times the sum of earlier differences. Discrete Grönwall and the tight initial cutoff show that the maximum difference tends to zero in probability. This argument holds for each coordinate and hence jointly.

Putting g=y/x gives g'=−d(1−e^{−g})/x, so e^g−1=K/x^d, where K=x₀^d(exp(Y_h/h)−1). Thus the conditional hit probabilities in the window are uniformly approximated in probability by K/(K+(k/N)^d). Centering J_k by those conditional probabilities before approximation gives another martingale with variance at most h; its sum divided by N tends to zero in probability. A Riemann sum now gives the normalized window count as

    ∫_a^b K/(K+x^d) dx + o_P(1),

uniformly for tight K at fixed a,b (with the convention 0/(0+x^d)=0 for x>0). The low-end omissions cost at most a+O(1/N) after scaling. The high-end omissions above h have scaled expectation ≤ C N^{−1} n^r ∑_{k>h} k^{−d}≤C' b^{1−d}, since E J_k≤E Y_k/k; the top starting vertices contribute at most 2/N.

**Removing the cutoffs.** Write U=W_h/n^r. As n→∞ at fixed b, x₀→b and x₀^dY_h/h=(h^r/R_h)U. Consequently on U≤L,

    |K−U| ≤ o_n(1) + C L² b^{−d} exp(2L/b^d),

by the elementary exponential remainder bound. The triple U is uniformly tight by the first moment estimate. Thus in the iterated limit b→∞ after n→∞, K−U→0 in probability and K has limit Ξ in the bounded-Lipschitz sense. For a deterministic parameter k≥0 the full integral is

    ∫_0^∞ k/(k+x^d) dx = π k^{1/d}/[d sin(π/d)].

For K≤L the difference of the window integral from the full integral is at most a+L b^{1−d}/(d−1), and tightness handles K>L. Combining the window approximation and omission bounds in bounded-Lipschitz tests, then letting b→∞ and a↓0, gives joint convergence of the three normalized counts to π/[d sin(π/d)] times the componentwise 1/d powers of Ξ. Formally, to pass from bounded-Lipschitz tests on K to the full integral, compose with its continuous coordinatewise power and approximate uniformly by Lipschitz functions on a common tight compact set. This is legitimate for all three coordinates simultaneously. Inclusion–exclusion and the discarded O(1/n) event now prove the claim.

## Prior-art and scope audit (2026-11-29)

The July 13 proceedings at p. 7:2 explicitly leave the distribution as work in progress; their Theorem 2 supplies the first moment only. The author's complete v1 at pp. 2–3 likewise leaves the law open and in Remark 4 explicitly has the expectation identity using the union. No newer full author revision or explicit limiting-law result was located in title, author/citation, exact problem wording, or “common descendants / random circuit / union / gamma” searches. Janson's Theorem 1.4 already gives the single-start gamma-root law, and §9.2 gives asymptotic independence for the two singleton counts and the sparse coupling; §§2–8 supply the descending martingale and fluid-limit method. The new step relative to those statements is jointly tracking the union through the dense regime with the *sum of the same two early amplitudes* rather than using three marginal laws. Janson's §10.1 “several roots” changes the number of bottom vertices with no outgoing arrows, not the simultaneous exploration from multiple top starting vertices. This proof is a joint extension using Janson's established method, not a new single-start method or a guarantee of priority. The limit's expected value, evaluated by gamma additivity, matches Burghart's Theorem 2.

