# Iterative amplitude-adjusted Fourier surrogate reference

**Michael Chaloux Stark × ChatGPT · PRC-Ω**

The prior public permutation example preserved the sample distribution but did not implement IAAFT. This separate standard-library reference implements alternating Fourier-magnitude projection and rank remapping, with a direct DFT for small signals.

## Algorithm

Start with a seeded permutation. Replace its Fourier magnitudes by the target magnitudes while retaining phase, inverse-transform, then assign the original sorted values according to the new ranks. Repeat 20 times. Retain the distribution-preserving iterate with lowest normalized L2 spectral-magnitude error, including the initial shuffle. The best-so-far selection guarantees nonincrease relative to that initial shuffle, not convergence to zero, and not a strict improvement in every instance.

## Protocol

Seeds 8200–8215, two synthetic regimes (periodic signal with Gaussian noise, AR(1)), length 32, 20 iterations. Compare to the starting shuffle. Record each rank-multiset equality and both errors. Report per-case and mean errors. The IAAFT candidate uses more computation than a shuffle; this is a fidelity comparison, not a matched-CPU benchmark.

## Limits

The output is not necessarily an independent sample from a specified null distribution. No p-value, nonlinear detection result, D4 replay, or real signal claim is inferred. Before scientific null testing, qualify ensembles, convergence, ties, autocorrelation, test statistic, multiplicity and type-I error on known nulls.

Reproduce: `python -m lab.research_v2`. [Historical IAAFT entry](../gallery/projects/Q35.md).

Methodological reference: Schreiber and Schmitz, *Improved surrogate data for nonlinearity tests*, Physical Review Letters 77 (1996), 635–638, DOI 10.1103/PhysRevLett.77.635. This is a standard surrogate technique, not a claim of original invention.

## Observed results

![Spectral error comparison](iaaft.svg)

All 32 series preserved the exact sample multiset. 32/32 strictly improved relative to the initial shuffle. Mean spectral error 0.9178397233 → 0.074517109 (91.88% reduction). Because best-so-far includes the baseline, non-regression is by construction; strict improvement is the observed empirical result. No test of statistical significance or equal CPU was performed. [Raw results](results.json) · [CI](https://github.com/Chaloux666/michael-chaloux-stark/actions/runs/48120816770).
