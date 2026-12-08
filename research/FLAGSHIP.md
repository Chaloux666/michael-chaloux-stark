# Four ideas worth trying to break

[Research lab](../README.md) · [Interactive playground](../docs/playground.html) · [Challenge](CHALLENGE.md)

[Human–AI coevolution](COEVOLUTION.md) is the working method behind this research portfolio.

**The question:** Can computational systems evolve and compose while preserving explicit, independently checkable invariants?

| Research direction | Public experiment | What is not established |
|---|---|---|
| Executable geometry | Strictly ascending typed grid graph → canonical IR → deterministic execution → grid round trip | General geometric language or novel compilation theorem |
| Meta-verification | Search for a decision score that worsens when every individual loss improves or stays constant | Statistical validity of any replacement confidence procedure |
| Certified evolution | Bounded mutations, strictly improving accepted lineage, digest links and deterministic replay | General optimizer superiority; cryptographic authorship or external trust |
| Evidence federation | Canonical JSON report linking the three public experiments by SHA-256 | Full historical federation, independent certification, distributed security |

## The paradox

Let a toy acceptance score be the mean loss plus twice its mean absolute deviation. For the loss vector (0,0,0), the score is 0. Improve one loss to -3 while leaving the others unchanged. The score becomes 5/3 — worse. This is a counterexample to coordinatewise monotonicity, **not** a claim that this toy score is a confidence interval or that all uncertainty estimates are invalid.

A maximum-loss gate is coordinatewise monotone because each coordinate is bounded by the maximum of the original vector. This is a different, conservative objective; it is not offered as a statistical substitute. The public experiment enumerates a finite integer domain in addition to the simple mathematical argument.

## Reproduce

```sh
python -m lab.flagship
python -m unittest discover -s tests -v
```

All examples are newly authored reference models. They use standard mathematical and software techniques. The proposed research contribution is their composition and the evaluation of its benefits under matched resources. No priority or novelty claim is made without a systematic literature review.
