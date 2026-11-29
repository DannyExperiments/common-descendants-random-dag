# Reproducibility

From the repository root, run the following with Python 3.10 or newer. Both checks use the standard library and exact arithmetic. The first checks 2,400 instances of the conditional drift, an exact binary mean coefficient and 14,400 small graphs. The second compares the full joint law on graphs enumerated directly against a colored-frontier dynamic program, in the conditioned model with no edge between the starts. Comparing all atoms gives equality for three parameter pairs. These finite tests complement the asymptotic proof.

~~~sh
python3 -IB verification/check.py
python3 -IB verification/director_joint_check.py
~~~

The pinned Lean toolchain checks the four discrete lemmas listed in the axiom report. Run this command from the formalization directory.

~~~sh
lean -DwarningAsError=true Frontier.lean
~~~

Verify the release checksum file from the repository root with the following command.

~~~sh
shasum -a 256 -c SHA256SUMS.txt
~~~

[Finite diagnostics](receipts/finite.txt) · [Independent comparison](receipts/director-joint.txt) · [Lean scope](formalization/README.md) · [Paper build](paper/BUILD.md)
