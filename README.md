# AI Alignment & Safety Research

Can we check a mathematical certificate faster than recomputing the answer while still catching errors reliably?

Read the [proposal](proposal.md) or see the [experiment results](experiments/sweep.md).

## Try the verifier

The verifier checks a claim about a group's abelianization against the original group presentation. A rejection can mean the certificate is invalid even if the answer is right.

Run from the repository root with Python 3.12. No dependencies or API keys are required.

```sh
python3 verify.py examples/task.json examples/proof.json
python3 -m unittest -v
python3 sweep.py
```

The example returns `accept`. Change `free_rank` to 0 in a copy of the proof to see a rejection. See the [proposal](proposal.md) for the certificate rules.

Exit codes: `accept` (0), `reject` (1), task or file error (2), `over-budget` (3). Use UTF-8 JSON with integer numbers and unique keys. Limits: 1 MiB per file, 4096 bits per integer, at most 32 generators and 32 relators. These limits do not bound runtime. The checker establishes neither the origin of the task nor the solver's intentions.

## Daily notes

Iliad Intensive Online × Lens Academy, December 14–18, 2026, Americas cohort (New York time). Prep at 11:00, class from 12:00 to 17:30, and independent practice at 18:30. Record your work under **Evidence** before checking the box.

- [ ] [Monday · Alignment and reinforcement learning](notes/2026-12-14__alignment.md) — Prove the greatest common divisor certificate criterion.
- [ ] [Tuesday · Scalable oversight](notes/2026-12-15__oversight.md) — Write a table of test cases for an independent verifier.
- [ ] [Wednesday · Singular learning theory](notes/2026-12-16__learning.md) — Plot the zero set of the loss function and analyze its degeneracy.
- [ ] [Thursday · Information and computation](notes/2026-12-17__information.md) — Check whether equivalent certificates can carry extra information.
- [ ] [Friday · Verification for compute governance](notes/2026-12-18__verification.md) — Pose a research question and optionally develop it into a one-page proposal.

The topics come from the tentative schedule in the acceptance email. The math exercises and proposal are independent work, not course assessments or an indication of fellowship admission.
