# Segmented angular walks under array-payload constraints

## Abstract
We compare three NumPy array-output implementations of the same seeded planar angular walk. The segmented candidate uses bounded blocks and preserves the historical geometry within tested tolerances.

## Method
Python 3.12, NumPy 2.2.6, Linux x86-64, one million steps, seven timing repetitions. The baseline is direct vectorized NumPy, not the historical scalar loop. CI source: https://github.com/Chaloux666/SIGMA/actions/runs/48130382929.

## Results
See sigma-evidence.json. Segmented execution used 16,100,395 traced bytes vs 32,001,022 for the baseline; timing 30.770 vs 31.115 ms. The adaptive candidate used 28,777,768 traced bytes, 27.185 ms.

## Limits
Single runner, synthetic data, traced allocations not RSS, no universal speed claim. Independent replication and additional hardware are open. This is a draft research note, not a peer-reviewed paper.

## Résumé
La segmentation réduit les allocations tracées d'environ 49,7 % sur la charge étudiée, avec latence comparable. Le résultat n'est pas une garantie générale.
