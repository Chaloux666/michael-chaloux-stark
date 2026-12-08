# ROOT maintenance and scientific publication register

**Michael Chaloux Stark × ChatGPT — PRC-Ω / CSU Lab**

[Home](../../README.md) · [Research notes](../studies/README.md) · [Machine-readable obligations](obligations.json)

Scope: current public main repository and known historical publication dependencies. The private ROOT tree is not exhaustively reviewed here. This register is a prioritized engineering backlog, not a claim that every possible defect is known. CLOSED_LOCAL denotes an executed, bounded correction, not global proof; OPEN and BLOCKED are not closure.

| ID | Status | Obligation | Action | Acceptance |
|---|---|---|---|---|
| P0-01 | CLOSED_LOCAL | Whole-tree audit | Run path/hash, format, local links and inline JS checks for every tracked file in CI | Zero audit issues; full inventory emitted |
| P0-02 | CLOSED_LOCAL | OR-set invalid state | Validate direct construction, unique tags and observed tombstones | Malformed state rejected; existing ACI tests pass |
| P0-03 | CLOSED_LOCAL | Optimization-mode checks | Replace removable assert contracts in frontiers and test Python -O | Same checks execute under -O |
| P0-04 | CLOSED_LOCAL | Lineage record types | Reject Boolean losses and malformed rows | Negative controls plus deterministic replay |
| P0-05 | OPEN | Historical manifest integrity | Resolve 108 missing paths and 3 mismatches without rewriting original hashes | Original versions and anomalies individually reconciled |
| P0-06 | BLOCKED | Publication rights | Human owner selects license after dependency and ownership review | Explicit approval and per-artifact release record |
| P0-07 | OPEN | Secrets and private content | Review original archives and history before release; redact only copies | Authorized secret scan plus manual review |
| P0-08 | OPEN | Lean verification | Replay all historical Lean variants and inspect axioms | Pinned toolchain, theorem-level log and original source IDs |
| P0-09 | OPEN | RIEMANN Ω24 | Resolve V11,V12,V16,V24 with independent certificates | Analytical premises and exact domain, not finite-only promotion |
| P0-10 | OPEN | Root Guard | Prove freshness against complete same-domain rollback | External independent anchor and failure injection |
| P0-11 | OPEN | Historical code refinement | Connect real ACI implementation to SMT model | Formal refinement or explicit remaining assumptions |
| P0-12 | OPEN | 360 contract federation | Map original IDs to implementations and test evidence | No declaration promoted without executable binding |
| P0-13 | OPEN | HTML browser qualification | Render responsive pages in browser; accessibility and keyboard tests | Actual browser evidence and layout checks |
| P0-14 | BLOCKED | GitHub Pages | Enable hosting through repository administration | Human or authorized admin config and verified public URL |
| P1-01 | CLOSED_LOCAL | Affine DAG research | Extend fixed examples to 64 graphs, exact signed bounds and incremental updates | 4096 corner checks and 192 equality checks |
| P1-02 | CLOSED_LOCAL | Modular active grid | Verify finite Newton grid and document proof scope | 364 active points, triangularity and scaling checks |
| P1-03 | CLOSED_LOCAL | IAAFT implementation | Implement spectral/rank alternating projections | 32 series, distribution exact, spectral error report |
| P1-04 | OPEN | Native MORPH | Compare end-to-end native latency at sparse/dense changes | Equal correctness, cold/warm CPU and memory |
| P1-05 | OPEN | BITRACE nonlinear | Derive interval Jacobian majorants for nonlinear models | Independent rational/interval check and held-out tubes |
| P1-06 | OPEN | CAPUTO | Uniform interval-certified SOE and full convolution comparator | Domain endpoints, tail, memory and CPU |
| P1-07 | OPEN | Neural engines | Qualify actual weights, tokenizer, native cache and fidelity | Authorized weights and matched full inference |
| P1-08 | OPEN | QSAGA | Real prequential held-out comparison at equal resources | Fixed baselines and negative regimes retained |
| P1-09 | OPEN | Compression | Compare Zstd/LZ4/dictionary, shifts, metadata and parent cost | All bytes and exact decode, time and RSS |
| P1-10 | OPEN | FERO | Crash between external effect and local receipt | Idempotent external fixture; no false rollback claim |
| P1-11 | OPEN | Signals D4 | Calibrate IAAFT null ensemble and multiplicity | False-positive rate on reserved nulls; original negative retained |
| P1-12 | OPEN | Coevolution | Compare same model with and without CSU workflow | Held-out tasks, matched resources, blinded review |
| P1-13 | OPEN | Photonics | Simulate correlated noise and realistic component loss | Separate ideal model from hardware; calibration required |
| P1-14 | OPEN | Original archive replay | Expand 94 selected tests to every recoverable suite | Isolated versions and full logs; failures preserved |
| P1-15 | OPEN | Unavailable originals | Recover RELAY, MULTI-MOE, Math Toolkit, audio and OS/hub sources | Authorized bytes or explicit unavailable status |
| P1-16 | OPEN | External literature | Systematic prior-art review per contribution | Related work, precise novelty hypothesis and citations |
| P1-17 | OPEN | Scientific publication | Independent reviewer replication and manuscript review | Raw results, protocol, limitations and reviewer feedback |
| P2-01 | OPEN | Project navigation | Normalize overlapping category labels, add bilingual individual pages | Canonical IDs, no broken links, French/English parity |
| P2-02 | OPEN | Chart provenance | Tie all 24 prior charts to exact result keys and source revisions | Every displayed point mechanically reconciled |
| P2-03 | OPEN | Historical visual/audio apps | Restore Solar System, Fractal Engine and voice demos | Offline assets, licenses, rendering and functional tests |
| P2-04 | OPEN | CI toolchain | Review checkout action runtime warning and pin Python matrix | Supported action revision and 3.10–3.14 results |
| P2-05 | OPEN | Release packaging | Provide tagged public release and reproducible source archive | Manifest, changelog, version, license decision |
| P2-06 | OPEN | Portfolio review | Full line-by-line review of SIGMA, SIGMA-FRACTAL, cosmic-repo | Separate scope and preserved licenses |
| P2-07 | OPEN | Public discovery | Configure topics, hosted social preview and external announcement | Owner-approved settings, no fabricated engagement |

## Release gates

No historical source release before rights, dependency and confidentiality review. No scientific promotion merely from a passing reference test. No claim of a hosted site, independent review, proof of RH, or universal superiority. Preserve original private repository and historical negative results.

## Full-tree audit

Run `python -m lab.repo_audit` from a Git checkout with Node installed. The audit enumerates every tracked path, hashes every regular file, validates Python syntax, JSON, SVG, local Markdown/HTML link existence and inline JS syntax. It does not establish browser layout, remote link availability, absence of secrets, proof correctness or legal ownership.

The first review of public main at ffd48642b8d3980daa280795e1fc55fc968174e8 found 210 files and 34 passing test methods. The previous test scope covered gallery links only, not the whole tree. New checks expand that scope and preserve the known historical manifest anomalies separately.

## Verified candidate snapshot

[CI run 48120816770](https://github.com/Chaloux666/michael-chaloux-stark/actions/runs/48120816770): 42 tests, three additional optimized-mode replays, 220 tracked files, 735 local links, 4 inline scripts, 0 structural issues. Seven obligations closed at local scope; 29 open and two blocked. [Snapshot audit inventory](audit-snapshot.json) lists hashes of the candidate commit, not this later documentation revision. A fresh audit on any checkout is authoritative for that checkout.
