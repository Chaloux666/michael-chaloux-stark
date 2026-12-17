# Research lab review · 12 December 2026

The [8 December report](../../ROOT-AUDIT-20261208.md) and [9 December observations](2026-12-09-github-evidence.json) preserve the original review context. [Main at 3148191](https://github.com/Chaloux666/michael-chaloux-stark/commit/31481919676a78a8c3e41d44ed0a4f2b9622f0ea) includes [#13](https://github.com/Chaloux666/michael-chaloux-stark/pull/13). Both the [reference suite](https://github.com/Chaloux666/michael-chaloux-stark/actions/runs/48840162189) and the [browser suite](https://github.com/Chaloux666/michael-chaloux-stark/actions/runs/48840162197) passed at that revision.

For the current checkout, run `python -m unittest discover -s tests -v` and `python -m lab.repo_audit`. The latter checks tracked paths and local references. The standalone gallery in [#8](https://github.com/Chaloux666/michael-chaloux-stark/pull/8) has a separate preview and review process. Preview tests do not authorize publication or change reuse rights.
