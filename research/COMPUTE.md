# Adaptive computation & algorithm selection

[Atlas](PROJECTS.md) · [Evidence](EVIDENCE.md)

**CSU-Core** explores bounded native kernels and explicit interface contracts. **Ω-ROUTER / CHIMERA** examine selection between algorithms where quality per call and quality per second can differ. **Ω-CELLULAR** uses bounded mutation and selection; **QSAGA** studies online forecasting from past observations; **CSU–LLM** proposes a controlled comparison of identical language models with and without external verification.

## Proposed experiment

Use a preregistered set of objective families, dimensions and held-out seeds. Match scalar evaluations, gradient access, CPU time and initial conditions. Report paired loss, wall time, peak memory, failures and the cost of route selection itself. For time series, freeze parameters before evaluating held-out regimes and compare with autoregression and simple online baselines.

A model that is faster on one task can lose on another; selection overhead may reverse the result. No universal optimizer or LLM superiority is claimed.

## Reference tools

[SciPy optimization](https://docs.scipy.org/doc/scipy/reference/optimize.html) · [COCO benchmarking](https://github.com/numbbo/coco)

Public example: [inclusive resource accounting](../lab/reference.py).

The public online forecasting example compares three fixed predictors and an exponential-weight mixture on four synthetic regimes. Its prefix/target tests check for lookahead. Run `python -m lab.experiments`. This is not a reconstruction of QSAGA's historical implementation.
