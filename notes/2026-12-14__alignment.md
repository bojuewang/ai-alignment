**Email:** bojue.math@gmail.com\
**Version:** 1.0.1\
**Last Updated:** 2026-12-14 13:54:55

# Monday · Alignment in Practice

## Concept

Prep: AI alignment asks whether a system behaves as people intend. Reinforcement learning evaluates policies by cumulative reward. Goal misgeneralization occurs when a system remains capable in a new environment but pursues an unintended goal.

## Mathematics

On a training set containing only coprime pairs of positive integers, always returning 1 scores as well as computing the greatest common divisor. On input $(12,18)$, the two rules return 1 and 6, respectively. The training data cannot distinguish the rules, and one mistake alone does not establish what goal the model is pursuing.

Class discussion: What control task would rule out the possibility that the model simply cannot compute the greatest common divisor?

## Evidence

Independent exercise: Prove that for positive integers $a,b,d$ and integers $u,v$, passing the following checks guarantees that $d$ is the greatest common divisor. Give a wrong answer that would pass if you dropped the last condition.

$$
d\mid a,\qquad d\mid b,\qquad au+bv=d.
$$

Start with $12(-1)+18(1)=6$. How does any common divisor relate to the right-hand side?

## Research Question

Can a verifier infer the solver's goal from whether its output is correct?
