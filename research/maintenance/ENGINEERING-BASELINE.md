# Engineering baseline — CSU–Ω

Reference practices: [CPython](https://github.com/python/cpython), [scikit-learn](https://github.com/scikit-learn/scikit-learn), [OpenSSF Scorecard](https://github.com/ossf/scorecard), [GitHub repository guidance](https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories).

Every change should identify the exact commit, a bounded claim, an independent comparator, positive and negative tests, resource costs, and residual limitations. Archive original evidence, not only summary figures. Avoid unreviewed license grants or private corpus redistribution. CI success is not proof of universal correctness. No comparative superiority or OpenSSF score is claimed here.

Current local gates: Python tests (including optimized mode), tracked paths and hashes, strict JSON, local links, inline JS syntax, Chromium smoke tests. Outstanding: administrative branch protection, independent review, dependency lock hashes, external link health, broader accessibility and source-level scientific replay.

Reproduce: `python3 -m unittest discover -s tests -v`, `python3 -m lab.repo_audit`. Browser: install Playwright 1.56.0 and Chromium, then run `python3 -m lab.browser_qualification`.
