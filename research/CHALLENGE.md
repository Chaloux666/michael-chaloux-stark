# The CSU–Ω Break-It Challenge

**Bring a counterexample, not applause.**

The public challenge is open to researchers, students and engineers. No prize, ranking or acceptance guarantee is promised.

| Track | Target | A useful submission |
|---|---|---|
| Geometry | Typed graph compiler | Valid graph rejected, invalid graph accepted, broken round trip, incorrect execution or unaccounted cost |
| Meta-verification | Monotone decision gate | Counterexample within the claimed domain, or a better alternative with its statistical assumptions |
| Evolution | Bounded lineage | Accepted non-improving state, invalid generation, altered report that passes deterministic replay |
| Federation | Canonical evidence | Reproducible hash mismatch or ambiguity in the serialization domain |
| Benchmarks | Existing public lab | Stronger baseline, held-out tasks, CPU/memory accounting or a negative result |

```sh
git clone https://github.com/Chaloux666/michael-chaloux-stark.git
cd michael-chaloux-stark
python -m lab.flagship
python -m lab.experiments
python -m unittest discover -s tests -v
```

Use the [reproduction issue form](https://github.com/Chaloux666/michael-chaloux-stark/issues/new?template=reproduction.yml). Include the commit, exact command, inputs, expected versus observed result and assumptions. For security-sensitive issues use the [security policy](../SECURITY.md), not public disclosure.

We value negative results. A counterexample to an overbroad claim is a contribution to the research program. Review is manual, and attribution is subject to the submitter's consent.
