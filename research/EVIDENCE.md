# Evidence ledger

[Atlas](PROJECTS.md) · [Method](METHOD.md)

## Publicly reproducible reference mechanisms

| Mechanism | Evidence available here | Scope |
|---|---|---|
| Observed-remove set | Python source and tests | Finite examples and algebraic set semantics |
| Inclusive budgets | Python source and boundary tests | Nonnegative integer budget |
| Adaptive codec | Python source and exact round-trip tests | Shared reference, bounded input, counted headers |
| Exact spatial index | Python source and scan comparison | Two-dimensional rectangular queries |
| Online forecasting | Python source and prefix / target tests | Causal synthetic one-step prediction |
| Repetition error | Exact rational arithmetic and enumeration tests | Ideal independent bit flips and independent common flip |

Run `python -m unittest discover -s tests -v` and `python -m lab.experiments`. Test execution on a given checkout is the evidence, not this table alone.

## Historical internal findings — not reproduced in this public repository

The following numbers are reported research leads from the Ω19 campaign. Public raw datasets and original implementations are not included; do not treat them as independent or externally certified results.

| Branch | Reported local result | Important limitation |
|---|---|---|
| QSAGA | 26.32% lower mean squared prediction error vs best fixed comparator in second synthetic campaign | Same generator families; CPU overhead |
| Ω-GEOMETRY | 14.43× query acceleration vs NumPy scan at 262,144 points | Query-only figure, specific workload |
| Fractal-Bit | 48.82% mean storage reduction | Shared reference already available |
| Ω-ACI | 84.40% smaller serialized representation | Compared with uncompressed state; network not tested |
| Ω-OPTIMIZER | Candidate lost to COBYQA in mean quality | Faster CPU alone is not dominance |

## Unresolved frontiers

Full Lean replay across historical variants; analytical obligations in RIEMANN Ω24; independent security anchors; binding historical contracts; real LLM comparison; quantum hardware validation. Production status is not asserted.

## How to challenge a claim

Open an issue with exact statement, environment, data generator, comparator, budget, observed failure and reproduction command. A negative result is welcome and should be preserved.

## New research campaign

[Exact affine DAGs, modular active grid and IAAFT](studies/README.md). New public code, not historical replay. [Obligations and promotion gates](maintenance/README.md).
