# Research notes · Michael Chaloux Stark × ChatGPT

[Home](../../README.md) · [Evidence](../EVIDENCE.md) · [Open obligations](../maintenance/README.md)

Three reproducible extensions move beyond the original toy examples. These are newly authored public experiments; no historical source is silently substituted.

| Note | Main question | Evidence |
|---|---|---|
| [Exact affine DAGs](AFFINE-DAG.md) | When do signed dependencies tighten error bounds and sparse updates reduce recomputation? | 64 seeded graphs, 4,096 corners, 192 updates |
| [Active modular grid](MODULAR-GRID.md) | Which Newton coefficients can matter modulo 256? | Exact combinatorial checks and mathematical derivation |
| [IAAFT surrogate laboratory](IAAFT.md) | Can alternating rank and spectral projections improve a shuffled surrogate? | 32 synthetic series, 20 iterations each |

```sh
python -m lab.research_v2
python -m unittest discover -s tests -v
```

The protocol fixes seeds, workloads and scope in source before the candidate CI. Results are descriptive, not claims of statistical significance, priority, or independent certification.

## Recorded results

[Raw per-seed results](results.json) · [CI run](https://github.com/Chaloux666/michael-chaloux-stark/actions/runs/48120816770). The four new quantitative SVGs are embedded in the articles. This is a frozen result record for the preceding candidate, not a dynamically updated benchmark.
