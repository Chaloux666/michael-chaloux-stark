# Formal mathematics & proof engineering

[Atlas](PROJECTS.md) · [Evidence](EVIDENCE.md)

**RIEMANN Ω24** investigates signed lower bounds, finite arithmetic windows, parity sectors and numerical certification related to Weil-type positivity. A locally certified finite window cannot establish positivity over the entire analytical domain. The unresolved questions include uniform minorants, analytical premises and extension across windows. No proof of the Riemann hypothesis is claimed.

**Ω-PROOF-FABRIC** studies a pipeline from symbolic identity to exact certificate and independently checked theorem. Algebraic lemmas, SMT encodings and Lean source compilation are separate evidence classes. A solver's UNSAT result only applies to its encoded domain; source-to-model refinement is another obligation.

## Research tasks

- Verify the original declarations in a pinned Lean/Mathlib environment; inspect axiom dependencies.
- Separate algebraic identities from analytical assumptions, especially infinite sums, domains and uniform limits.
- Publish exact certificates with statement, version, input hash and checker.
- Test deliberately invalid assumptions to ensure the checker rejects them.

## Reference literature and tools

- [Lean theorem prover](https://lean-lang.org/)
- [Mathlib](https://github.com/leanprover-community/mathlib4)
- [Z3](https://github.com/Z3Prover/z3)
- [NIST DLMF — zeta function](https://dlmf.nist.gov/25)

The public lab contains elementary resource and merge invariants, not a complete formal mathematics distribution.
