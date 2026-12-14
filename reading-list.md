# Reading list

## Singular learning theory

Sumio Watanabe (2013), [*A Widely Applicable Bayesian Information Criterion*](https://www.jmlr.org/papers/v14/watanabe13a.html).

**Why read it:** In singular models, counting parameters can give the wrong penalty for model complexity. Watanabe explains how the real log canonical threshold determines the leading logarithmic penalty instead.

**Reading question:** If a model's mean is $ab$ and the true mean is zero, why does the loss vanish along both coordinate axes? What goes wrong with the usual quadratic approximation at their intersection?

## Neural network geometry

**Mentee: Jiahao Niu** — Mathematics background. The paper's focus on polyhedral geometry and topology makes it a natural starting point.

J. Elisenda Grigsby and Kathryn Lindsey, [*On transversality of bent hyperplane arrangements and the topological expressiveness of ReLU neural networks*](https://arxiv.org/abs/2008.09052).

**Why read it:** ReLU activation boundaries divide input space into polyhedral regions. The paper uses this geometry to show how architecture can limit the topology of decision regions.

**Reading question:** For a ReLU network with two inputs, sketch two activation boundaries. Where can a decision boundary cross from one activation region into another?

## Notes

For each paper, record one result in your own words, one example you worked through, and one open question. The first paper studies parameter space; the second studies input space for a fixed network.
