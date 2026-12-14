**Email:** bojue.math@gmail.com\
**Version:** 1.0.1\
**Last Updated:** 2026-12-14 13:50:20

# Independent Verification of AI Mathematical Reasoning

[Prototype](verify.py) · [Synthetic checks](experiments/sweep.md)

**Pilot conventions.** Use the [prototype limits](README.md#try-the-verifier). Exclude shared task parsing and matrix construction from both timed arms. The paired difference is checking time minus recomputation time. A negative median of per-matrix medians at any fully covered size meets the speed criterion. If no size wins and coverage is incomplete, speed remains inconclusive. The synthetic checks are separate from this planned pilot.

Can an independent certificate checker confirm correct abelianizations of finitely presented groups faster than recomputation while detecting incorrect claims?

**Draft hypothesis.** For at least one prespecified matrix size, checking a certificate takes less median wall time than recomputing the Smith normal form without transformations, with no observed false acceptances or false rejections on the test set.

**Pilot.** Build the integer exponent-sum matrix $A$ with one row per relator and one column per original generator, even with no relations. Ask an agent for the group invariants and a certificate $(U,D,V)$. Check dimensions, integer entries, unimodularity of both transformations, and the exact identity

$$
UAV=D.
$$

Require diagonal form with positive nonzero entries in divisibility order followed by zeros. Compare the claimed torsion factors with entries greater than one and the free rank with the column count minus the rank. This verifies the abelianization, not the original group or the provenance of the presentation.

**Timing.** For each square size 4, 8 and 16, sample 30 matrices with independent uniform integer entries from −3 to 3 (seed 42). Encode rows as ordered products of generator powers. Use only correct claims with valid witnesses for paired timing. Report coverage and missing witnesses. Compare exact checking including witness parsing against SymPy `smith_normal_form` over the integers plus invariant extraction. Alternate order on one machine for 11 pairs per matrix. Compare the median across matrices of the per-matrix median paired time difference. Record generation cost separately.

**Accuracy.** Include rectangular, rank-deficient, zero and unit-factor cases. Independently label claims and witnesses by exact computation, including mutations and valid alternatives such as $(-U,D,-V)$. Enforce a 1 MiB input cap before parsing and 4096 bits per integer during decoding. Report over-budget cases separately. Within budget, report counts and fractions of invalid submissions accepted and valid submissions rejected. Separate wrong claims from broken witnesses with correct claims. Any classification error or no speed advantage at any fully covered size defeats the hypothesis on a complete pilot. Missing coverage makes the affected comparison inconclusive. No measurements yet.
