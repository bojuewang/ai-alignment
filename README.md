**Version:** 1.0.3\
**Last Updated:** 2026-12-14 13:55:15

# AI Alignment & Safety Research

**Less is more.** One question for five days: Can independently checking a mathematical certificate save time over recomputing the answer while still catching errors reliably?

```mermaid
flowchart LR
    r["README.md"] --> n["notes/"]
    a["AGENTS.md"] --> n
    n --> p["proposal.md"]
    p --> v["verify.py"]
    v --> e["experiments/"]
```

[Agent instructions](AGENTS.md) · [Daily notes](notes/) · [Draft proposal](proposal.md) · [Verifier](verify.py) · [Experiment log](experiments/sweep.md)

## Try the verifier

Can a supervisor check a mathematical answer without trusting the solver? Here the solver submits a claim about a group's abelianization and a certificate. The supervisor keeps the original presentation separate. A rejection can mean a bad certificate even when the answer is right.

Run from the repository root with Python 3.12. No dependencies or API keys are required.

```sh
python3 verify.py examples/task.json examples/proof.json
python3 -m unittest -v
python3 sweep.py
```

The [task](examples/task.json) has `n` generators. Each `relators` word uses signed one-based indices, with negative signs denoting inverses. The example gives the row $(2,4)$. The [proof](examples/proof.json) reduces it to $(2,0)$, so `free_rank` is 1 and `torsion` is `[2]`. Change the rank to 0 in a copy of the proof to see a rejection. See the [proposal](proposal.md) for the rules on `U`, `D` and `V`.

Exit codes: `accept` (0), `reject` (1), task or file error (2), `over-budget` (3). Use UTF-8 JSON with integer numbers and unique keys. Limits: 1 MiB per file, 4096 bits per integer, at most 32 generators and 32 relators. These limits do not bound runtime. The checker establishes neither the origin of the task nor the solver's intentions.

## Iliad Intensive Online × Lens Academy

December 14–18, 2026, Americas cohort, America/New_York. Prep starts at 11:00, class runs from 12:00 to 17:30, and independent practice starts at 18:30. Start Monday's prep with the first note. Each day, record your own derivation or evidence under **Evidence** before checking the box.

- [ ] [Monday · Alignment and reinforcement learning](notes/2026-12-14__alignment.md) — Prove the greatest common divisor certificate criterion.
- [ ] [Tuesday · Scalable oversight](notes/2026-12-15__oversight.md) — Write a table of test cases for an independent verifier.
- [ ] [Wednesday · Singular learning theory](notes/2026-12-16__learning.md) — Plot the zero set of the loss function and analyze its degeneracy.
- [ ] [Thursday · Information and computation](notes/2026-12-17__information.md) — Check whether equivalent certificates can carry extra information.
- [ ] [Friday · Verification for compute governance](notes/2026-12-18__verification.md) — Pose a research question and optionally develop it into a one-page proposal.

The topics come from the tentative schedule in the acceptance email. The math exercises and proposal are independent work, not course assessments or an indication of fellowship admission.

# Day 1


# Day 2

# Day 3

# Day 4

# Day 5
