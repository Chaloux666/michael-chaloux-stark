# Spatial pilot — stronger baseline counter-audit (2026-12-17)

Same synthetic generation as GEOMETRY-PILOT-20261217.md, three seeds, three distributions, two point counts, 68 rectangles per scenario. NumPy 2.3.5 and SciPy 1.17.0. All three methods return exactly the same sorted IDs as the Python exhaustive scan for all 1224 rectangles (3672 method comparisons). SciPy cKDTree uses a Chebyshev-ball superset then exact rectangular filtering. Build includes converting the Python list to a NumPy array for both external baselines. Medians of three timings, rotated method order.

**Negative result:** NumPy wins all 18 scenarios on query-batch time and build-plus-batch time. The initial advantage over a Python list scan does not establish a competitive spatial index.

| Distribution | median NumPy time / ROOT time | median cKDTree time / ROOT time |
|---|---:|---:|
| uniform | 0.262 | 0.991 |
| cluster | 0.194 | 0.844 |
| vertical | 0.134 | 0.621 |

Local source SHA256 f43a104fa432b28619c8298073ec82d2c179f839b1087e58796c8e7aec4b2d2d
Local raw JSON SHA256 48b4dfc2da16653754690c1ae1eaf60dd34ce6778302807ca161c0b149a25add

Decision: do not market speed superiority. Reposition the current pilot as a transparent exactness/reference harness; investigate certificate reuse, repeated query amortization or dependency-constrained use cases against strong baselines. Independent replication and realistic datasets remain open. No production or commercial readiness claim.

[Reproducible follow-up on thin rectangles](SPATIAL-REPLAY.md)
