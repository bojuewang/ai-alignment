**Email:** bojue.math@gmail.com\
**Version:** 1.0.0\
**Last Updated:** 2026-12-14 13:50:20

# Synthetic certificate checks

Run `python3 sweep.py` from the repository root. Observed locally on Python 3.12.3:

```text
alternative accept 245
broken-witness reject 245
valid accept 245
wrong-claim reject 245
```

[Generator](../sweep.py): take diagonal pairs $(0,0)$, $(1,0)$, $(2,0)$, $(1,6)$ and $(2,6)$. For each, choose an upper and a lower unit shear with parameters independently ranging from −3 to 3. Form the task by applying their inverses to the diagonal and encoding each row as a word. The shears have determinant 1, so the chosen diagonal determines the expected answer without calling the checker.

Negating both transformations preserves the identity. Changing the free rank falsifies the answer. Doubling the first row of the left transformation makes its determinant 2 even when the product is unchanged.

False rejections: 0/490. False acceptances: 0/245 wrong claims and 0/245 broken witnesses. No over-budget cases. These are related constructions, not independent samples or distinct groups. No AI outputs, timing comparisons or general error rates were measured. [Planned pilot](../proposal.md)
