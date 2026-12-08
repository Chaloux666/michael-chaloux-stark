# Active Newton grids for modular polynomial functions

**Michael Chaloux Stark × ChatGPT · PRC-Ω**

Reconstruction and bounded checks of a historical Functional Capital research direction, not a new priority claim.

## Mathematical statement

Let P be an integer polynomial in three variables with total degree at most 12. Work modulo 256. In the multivariate Newton basis, coefficient c_alpha is a multiple of the product of alpha_i factorials: integer monomials expand in the falling-factorial basis with integer coefficients, and a falling factorial is alpha_i! times the binomial basis. Consequently, when Σ v2(alpha_i!) ≥ 8, the coefficient vanishes modulo 256.

Define A = {alpha in N³ : |alpha|≤12, Σ v2(alpha_i!)<8}. It is downward closed. Order by total degree, breaking ties lexicographically. The evaluation matrix B(x,alpha)=Π binom(x_i,alpha_i) for x,alpha∈A is lower triangular with diagonal 1, since any later distinct alpha cannot be coordinatewise ≤x. Thus it is invertible over Z/256Z. Equality on A implies equal active coefficients and hence equality of polynomial functions on the nonnegative integer domain (including all residue classes).

For the scalar point-evaluation lower bound, each function E_alpha=128 B(x,alpha) mod 256 is represented by an integer polynomial: the factorial product has valuation at most 7, so an integer multiplier solves f k ≡128 mod 256. These basis functions are independent on A by triangularity over the binary field. Their subgroup has 2^|A| functions and each point gives at most one bit on that subgroup. A deterministic exact identification algorithm using only scalar evaluations therefore needs at least |A| in the worst case, including adaptive strategies. This does not restrict algorithms with source access, symbolic certificates, or different query models.

## Experimental checks

Enumerate the degree-12 simplex, select active points, check all triangular zero entries and unit diagonals, and check the existence of scaling multipliers. Independently enumerate a smaller two-variable modulo-8 domain for omitted falling-factorial terms. These finite checks support the derivation; they are not a Lean certificate.

## Limits

No extension to arbitrary real functions, transcendental operations, randomized approximate testing, or unrestricted degrees is claimed. Historical native Functional Capital timing is not replayed here.

Reproduce: `python -m lab.research_v2`. [Functional Capital dossier](../gallery/projects/N03.md).

## Observed checks

![Active grid comparison](grid.svg)

Full simplex 455, active grid 364, reduction 20.00%. Checked 66066 zero entries above the diagonal, 364 unit diagonal entries, and 364 scaling witnesses. The smaller domain check performed 128 evaluations. [Raw results](results.json) · [CI](https://github.com/Chaloux666/michael-chaloux-stark/actions/runs/48120816770).
