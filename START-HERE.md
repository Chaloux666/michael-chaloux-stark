# Start here / Commencer ici

**CSU–Ω Research Lab — independent research in computational geometry, exact arithmetic, reproducible experiments and adaptive computing.**

New here? Choose one question and reproduce one result before exploring the full collection of 80 overlapping research dossiers.

## Three entry points

| Question | Try it | What it establishes |
|---|---|---|
| Can signed dependencies avoid overestimated error bounds? | [Research studies](research/studies/README.md) | Scoped exact comparisons, not general nonlinear guarantees |
| Can a bounded algorithm preserve its output during transformation? | [Reference experiments](lab/publication_references.py) | Scalar rational certificates, reversible integer residuals and finite composition |
| What does a fractal dimension calculation actually establish? | [SIGMA-FRACTAL reference](https://github.com/Chaloux666/SIGMA-FRACTAL/tree/6674c0524420cca4620a8714f4d0920a2fb3410c#reproduce) | Exact finite Sierpiński carpet, distinct from angular walks |

```bash
git clone https://github.com/Chaloux666/michael-chaloux-stark.git
cd michael-chaloux-stark
git checkout --detach 9c19f32910a2c403e4463912839b901646b5e260
python -m lab.publication_references
python -m unittest discover -s tests -p test_publication_references.py -v
```

This public candidate branch is still under review. The commands above pin the audited preview; later branch changes need their own receipt. Inspect code before running it. The reference uses Python standard library only; this command does not recover the private historical engines.

## En français

Commencez par une question scientifique et une expérience falsifiable. Les 80 fiches regroupent des familles, sous-projets, prototypes et archives qui se recouvrent. Les résultats positifs et négatifs sont conservés. Le code de référence n'établit ni une preuve de Riemann ni une supériorité générale des architectures.

- [Galerie des 80 dossiers](research/gallery/README.md)
- [État de qualification](publication/READINESS.md)
- [Résultats et limites](research/EVIDENCE.md)
- [Contribuer par un contre-exemple](CONTRIBUTING.md)

## Other public repositories

[SIGMA](https://github.com/Chaloux666/SIGMA) — seeded angular random walks and array-payload budgets. [SIGMA-FRACTAL](https://github.com/Chaloux666/SIGMA-FRACTAL) — finite fractal geometry reference. [cosmic-repo](https://github.com/Chaloux666/cosmic-repo) — historical documentation only.

Cite the exact revision using [CITATION.cff](CITATION.cff). See [rights](RIGHTS.md) before redistribution. Public visibility does not imply an open-source license. No institutional partnership or peer-review endorsement is asserted.
