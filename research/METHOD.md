# PRC-Ω research method

[Atlas](PROJECTS.md) · [Evidence](EVIDENCE.md)

**Formulate → Compare → Measure → Publish.**

| Stage | Required record |
|---|---|
| Formulate | Hypothesis, domain, assumptions, falsification criterion |
| Compare | Public baseline, matched information, time and call budgets, held-out tasks |
| Measure | Quality, time, memory, failure count, variance and effect size |
| Publish | Code, data or generator, environment, raw results, limitations and replay command |

Keep concept, prototype, local experiment, reproducible result, mathematical proof and independent certification separate. Freeze acceptance criteria before the final campaign. Never count an abstention as a correct answer; report coverage and error separately. Record all costs, including validation and routing.

## Evidence record template

```json
{"claim_id":"example-001","statement":"Bounded claim","status":"hypothesis","assumptions":[],"baseline":null,"budget":null,"artifact_sha256":null,"reproduction":null,"limitations":[]}
```

A claim cannot be promoted because its own producer reports success. A reproducibility check is not a general proof of correctness. Prefer a small result that survives scrutiny to a large unsupported claim.
