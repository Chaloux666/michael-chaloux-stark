# Public reference lab

These standalone educational models are newly authored public references, not copies or substitutes for historical private implementations.

Run from repository root:

```bash
python -m unittest discover -s tests -v
python lab/reference.py
python -m lab.experiments
```

No third-party Python packages are required. The demonstration outputs JSON: budget balance, observed-remove convergence, chosen codec size and exact rational error probabilities. The codec demonstration is not a production security boundary: decompression is capped, inputs are limited, and SHA-256 detects accidental mismatch but is not authentication. Unique distributed tags must be allocated outside the OR-set. The quantum calculation is classical and idealized.

## Comparative synthetic experiments

The second command produces deterministic JSON using seeds 1901–1903: 120 spatial queries with exact scan equality, 160 time series across four regimes with three fixed forecasting policies and an online mixture, and 72 codec cases with the shared-reference cost reported separately. Candidate counts are not speedups; matched observations are not matched CPU. The benchmark is a new public reference, not a replay of historical Ω19.

## Flagship reference experiments

Run `python -m lab.flagship`. This deterministic campaign demonstrates a typed grid compiler, a counterexample to a toy non-monotone score, bounded mutation lineage and canonical evidence hashing. Read [the flagship research dossier](../research/FLAGSHIP.md) for assumptions and limitations.

## Expansion campaign

`python -m lab.expansion` runs 32 bounded reference demos mapped to the [52-entry qualification registry](../research/expansion/README.md). Each demonstration states its scope; none substitutes for complete original replay.

## New frontiers

`python -m lab.frontiers` runs eight newly authored bounded reference examples. See [the eight research tracks](../research/gallery/FRONTIERS.md). No original archive replay is claimed by this campaign.
