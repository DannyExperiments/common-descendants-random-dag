# Formalization scope

Lean 4.30.0 checks four discrete identities and bounds supporting the frontier supermartingale. The ascending-product weight has the exact ratio needed to cancel the linear branching growth. If z of y arrows hit a newly exposed vertex with d=r+1 outgoing arrows, the linear update exceeds the actual update by exactly d times the excess hits after the first. Twice the excess count is at most the number of ordered pairs of distinct hits. These statements also prove that the actual update is bounded by the linear update.

This file uses the standard library and natural-number arithmetic. The binomial conditional distribution, conditional expectations, sparse coupling, fluid limit, iterated cutoff argument and distributional theorem belong to the mathematical proof. Run `lean -DwarningAsError=true Frontier.lean` with the pinned toolchain. The fresh replay and axiom report accompany the source.
