# ROOT spatial pilot — 2026-12-17

Source: [public SpatialIndex and scan](https://github.com/Chaloux666/michael-chaloux-stark/blob/68b232ab736815e29322877387615b6fab5f9b9b/lab/experiments.py), Git blob bf5be23f5bd90d6e433c5ca4333c94e4af537639. The two functions were copied into a local standalone harness and executed under Python 3.13.5 on Linux x86_64. This is a local report, not an independent certification.

Three seeds (1701–1703), two sizes (4096 and 32768), three distributions, 68 boxes per scenario including boundary cases. 1224/1224 exact query comparisons; 18 scenarios. Build and query batch timings are medians of three repeats; allocation peaks via tracemalloc, excluding input points. Baseline is Python exhaustive list scan, not NumPy/R-tree/KD-tree.

| Distribution | Min speedup | Median | Max |
|---|---:|---:|---:|
| uniform | 2.7884 | 3.9178 | 5.4308 |
| cluster | 2.1860 | 2.7936 | 3.5568 |
| vertical | 1.5872 | 1.9341 | 2.2314 |

Break-even estimate: build/(scan batch - index batch)*68 = 7.98–24.53 queries. Peak Python build allocation 3723748 bytes. Does not include process RSS, input storage or external library baselines.

## Local measurements (rounded)
seed,distribution,n,build_s,index_batch_s,scan_batch_s,peak_bytes
```
1701,uniform,4096,.002437313,.003785541,.015698701,476564
1701,uniform,32768,.017170894,.046979441,.130996876,3723748
1701,cluster,4096,.001391563,.004639708,.016502363,348620
1701,cluster,32768,.029980366,.077239317,.168846534,3723620
1701,vertical,4096,.001630858,.009287688,.020724983,348548
1701,vertical,32768,.026643976,.103691629,.199945103,3723548
1702,uniform,4096,.001811826,.004388676,.017008654,348476
1702,uniform,32768,.026341728,.050287925,.273104934,3723484
1702,cluster,4096,.001411032,.006120925,.017194429,348452
1702,cluster,32768,.021075171,.061332137,.176073958,3723484
1702,vertical,4096,.001545771,.009141381,.018980266,348452
1702,vertical,32768,.024614318,.116187122,.184415032,3723484
1703,uniform,4096,.001593942,.004148,.016426309,348452
1703,uniform,32768,.027108545,.055720451,.19085593,3723484
1703,cluster,4096,.001496471,.006915164,.019211164,348452
1703,cluster,32768,.022397114,.077591076,.192668335,3723484
1703,vertical,4096,.002361295,.01101743,.021373535,348452
1703,vertical,32768,.033031661,.13182131,.240659567,3723484
```

Original local harness SHA256: 0e043af76a595e6429cc74ae30972c99cc708f5083beda4f91502566239b2c25
Original local JSON SHA256: 9701b2f85a6be6061315fb54f512f013174888734d84afb28567555e3036277a
The rounded table is not the original JSON.

## Pilot acceptance
Exactness gate passed on bounded synthetic workload. Production and commercial performance gates remain open: independent replay, NumPy and established spatial index comparators, process RSS, realistic workloads, licensing review and partner agreement. No guaranteed speedup or financial commitment.
