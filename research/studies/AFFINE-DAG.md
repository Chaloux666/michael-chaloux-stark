# Signed influence and incremental execution on affine DAGs

**Michael Chaloux Stark × ChatGPT · PRC-Ω**

## Model and claim

A finite topologically ordered graph of linear combinations maps independent input perturbations e to an output y = Σ a_i e_i. For |e_i|≤1, the exact worst-case |y| is Σ|a_i|: the triangle inequality gives the upper bound, and choosing e_i = sign(a_i) attains it. The signed coefficients combine contributions from paths originating at the same input before absolute values are taken. Summing absolute path products is a valid but potentially looser bound. Independent uncertainties must not be canceled as though they were the same source.

Incremental evaluation keeps a trusted previous state. An input difference marks a node dirty; a downstream node is recomputed only if at least one parent value changed. A topological induction proves equality with full evaluation: each node sees correct parents, and an unchanged parent tuple gives an unchanged deterministic value. This does not validate an arbitrary untrusted cache.

## Frozen experimental protocol

64 graphs, seeds 8100–8163, each with 6 independent inputs and 24 linear nodes, coefficients in {-2,-1,1,2}. Evaluate all 64 sign corners for the output bound. For each graph, change 1, 3 and 6 inputs; compare all 30 values to full evaluation. Count recomputed internal nodes, not wall time. Record per-graph outcomes. The full baseline evaluates 24 internal nodes per update. Cache creation, graph scanning, validation and CPU must be measured separately before claiming a speedup.

## Boundaries and next experiment

The proof is for linear DAGs on bounded independent inputs. Nonlinear operations require justified enclosures, and floating point requires roundoff accounting. The generated graphs are a synthetic family, not a representative workload survey. A next step is a native sparse scheduler with measured end-to-end latency at different mutation densities and exact output checks.

Reproduce: `python -m lab.research_v2`. [Gallery: BITRACE](../gallery/projects/Q01.md) · [MORPH](../gallery/projects/Q07.md) · [Signed causal fabric](../gallery/projects/N01.md).
