# Claims and evidence

|Claim|Status|Evidence|
|---|---|---|
|The scaled common-descendant count converges to the stated gamma-root expression for every fixed integer d ≥ 2.|Proved, internally reviewed|[Full proof](proof/PROOF.md), [paper](paper/main.pdf), [independent referee](audits/MATHEMATICS.md)|
|Two independent early branching amplitudes give the two singleton limits, and the union uses the sum of the same amplitudes.|Proved within the joint limit argument|Sparse coupling, moment transfer, dense-window ODE and removal of cutoffs in the [paper](paper/main.pdf)|
|The weight shift and three discrete collision accounting identities or bounds hold on their stated natural-number domains.|Proved in Lean|[Frontier.lean](formalization/Frontier.lean), [axiom output](receipts/lean-axioms.txt)|
|Exact finite joint laws agree between direct graph enumeration and a colored-frontier recursion for three parameter pairs.|Computational|[Independent replay](verification/director_joint_check.py), [receipt](receipts/director-joint.txt)|
|The first moment and the one-start law were known. No earlier explicit intersection law at this scope was located.|Bounded literature assessment|[Prior work](audits/PRIORITY.md)|
