# Geometry, fractals & executable structures

[Atlas](PROJECTS.md) · [Evidence](EVIDENCE.md)

**Ω-GEOMETRY** studies spatial indexing, exact queries, recursive decompositions and metric-preserving transformations. **Ω-RITUAL** explores translating symbolic forms into typed graph contracts. **SFS** treats recursion as a bounded computational process, not an unbounded physical phenomenon.

**SIGMA** contains a public angular random walk. Its historical name is not evidence of self-similarity or a measured fractal dimension.

## Research protocol

1. Specify exact predicates and coordinate conventions.
2. Compare against exhaustive vectorized scans and established indexes.
3. Account for construction cost, query workload, distribution shifts and memory.
4. For fractal dimensions, test scale sensitivity on known synthetic reference shapes and report uncertainty.

[Public SIGMA source and tests](https://github.com/Chaloux666/SIGMA) · [Historical SIGMA-FRACTAL](https://github.com/Chaloux666/SIGMA-FRACTAL).

Symbolic geometry can inspire representations; physical or computational advantages require separate tests.

Public reference comparison: `python -m lab.experiments` checks indexed query results against an exhaustive scan and records candidate counts without claiming elapsed-time acceleration.
