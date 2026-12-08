# CSU–Ω publication gate — 2026-12-08

This policy records a release decision process, not a copyright license. Existing rights remain unchanged.

| Repository | Current release boundary | Candidate policy requiring owner review |
|---|---|---|
| michael-chaloux-stark | Public documentation and bounded reference examples; no general license | Separate code and documentation licenses after provenance review |
| SIGMA | Public research code; no general license | MIT or Apache-2.0 for owner-controlled source after dependency review |
| SIGMA-FRACTAL | Historical public documentation; no general license | CC BY 4.0 for owner-controlled documentation, if approved |
| cosmic-repo | Existing MIT license | Preserve existing license; no extension to other repositories |
| ROOT-SEAL-MASTER | Private historical corpus | No public redistribution until per-artifact review and affirmative approval |

Before releasing any artifact: identify exact source commit and SHA-256; establish authorship and third-party rights; record applicable license and notices; scan secrets and private data; review dependencies and vulnerabilities; replay the declared test scope; retain limitations and negative results; obtain owner approval. Use a separate release record for code, documentation, data, weights, and binary archives. Do not infer permission from public visibility, a research name, or successful CI. An unapproved license choice remains BLOCKED. Do not make ROOT public to enable administration features.

Recommended administrative gate: protect main against force pushes/deletion, require the applicable CI checks and review, and restrict bypass. This document does not configure GitHub rulesets.
