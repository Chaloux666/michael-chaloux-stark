# Spatial pilot follow-up · 17 December 2026

The [first counter-audit](GEOMETRY-PILOT-COUNTERAUDIT.md) found a NumPy scan faster than the Python index on every tested scenario. This extension specifies a new workload with short vertical spans. It leaves the existing SpatialIndex API intact. Reproduce with Python 3.12 and NumPy 2.3.5 from the repository root.

    python -m unittest discover -s tests -p test_spatial_replay.py
    python -m lab.spatial_replay > measurements.json

Three seeds (1701–1703), two sizes (4096 and 32768) and three distributions produce 18 scenarios. Each contains 64 thin boxes plus four boundary probes. In the vertical distribution all random boxes straddle the common x coordinate. The independent Python scan provides the ordered IDs. The four methods use the same points, closed rectangles and ordered tuple outputs. Each scenario rotates method order across four runs. The vectorized methods use contiguous columns, and sorted_y additionally sorts by y, binary searches both inclusive boundaries, filters on x and restores original ID order. dual selects the smaller sorted coordinate interval in standard Python.

| Metric | [Run A](spatial-replay-a.json) | [Run B](spatial-replay-b.json) |
|---|---:|---:|
| Fastest query batches for sorted_y | 17/18 | 16/18 |
| Fastest build plus batch for sorted_y | 7/18 | 3/18 |
| Median per-scenario NumPy / sorted_y batch, uniform | 1.53 | 1.62 |
| Same ratio, clustered | 1.59 | 1.27 |
| Same ratio, vertical | 1.34 | 1.29 |
| Median single / dual batch, vertical | 6.93 | 8.28 |

Each run checks 1,224 distinct query positions across the workloads, including the boundary probes. Median ratios use each scenario's medians. Values above one favour the denominator. The separate hot-cache column repeats exactly the same 68 keys with a per-engine LRU after warming. It cannot predict reuse for unfamiliar queries. Both runs were local on the same shared machine. Times fluctuate and memory costs of additional projections remain unmeasured.

Keep the vectorized scan as the baseline for a single batch. Test sorted_y when a fixed point set serves many narrow queries. A production decision needs real traces, a memory budget, held-out distributions, update costs and independent replication.
