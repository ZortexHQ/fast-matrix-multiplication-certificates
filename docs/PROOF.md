# The proof is the complete coefficient identity

[Overview](../README.md) · [Worked examples](examples/README.md) · [Verify](VERIFY.md) · [All results](RESULTS.md)

A matrix multiplication algorithm in this repository is an explicit finite list of coefficients. Expanding that list gives a polynomial identity. Checking every coefficient proves that the algorithm multiplies **every pair of matrices** of the stated dimensions over its coefficient domain.

## Read the coefficients

Start with either complete formula in a browser:

| Format | Readable formula, every term | Small download |
| :--- | :--- | :--- |
| 4 × 12 × 26, 840 products | [Markdown](formulas/4x12x26.md) | [21,074-byte gzip](../schemes_all_438/RECORD_4x12x26_m840_ZT.json.gz) |
| 4 × 12 × 28, 895 products | [Markdown](formulas/4x12x28.md) | [23,140-byte gzip](../schemes_all_438/RECORD_4x12x28_m895_ZT.json.gz) |

The Markdown formulas are generated from the committed decompositions by [`scripts/export_readable_formula.py`](../scripts/export_readable_formula.py). Each includes its decompressed source hash and a regeneration command. The [complete result index](RESULTS.md) links every other decomposition.

## The identity that proves correctness

Let $A$ be an $m\times n$ matrix and $B$ an $n\times p$ matrix. A decomposition contains $R$ triples $(u_r,v_r,w_r)$ and defines

$$
P_r=\left(\sum_{i=0}^{m-1}\sum_{k=0}^{n-1}u_{r,i,k}A_{i,k}\right)
    \left(\sum_{\ell=0}^{n-1}\sum_{j=0}^{p-1}v_{r,\ell,j}B_{\ell,j}\right),
\qquad r=1,\ldots,R,
$$

$$
C_{i',j'}=\sum_{r=1}^{R}w_{r,j',i'}P_r.
$$

There are exactly $R$ products of input-dependent linear forms. The decomposition is correct if and only if

$$
\boxed{\displaystyle
\sum_{r=1}^{R}u_{r,i,k}\,v_{r,\ell,j}\,w_{r,j',i'}
=\delta_{k,\ell}\,\delta_{i,i'}\,\delta_{j,j'}
}
$$

for all $i,k,\ell,j,j',i'$ in their respective ranges. These are the **Brent equations**. There are

$$
(mn)(np)(pm)=(mnp)^2
$$

scalar equations per decomposition, including equations whose target coefficient is zero.

**Proof.** Substitute the definition of $P_r$ into $C_{i',j'}$ and distribute the finite sums. The coefficient of each monomial $A_{i,k}B_{\ell,j}$ is the left-hand side of the boxed equation. If the equations hold, only terms with $i=i'$, $j=j'$, and $k=\ell$ remain, so

$$
C_{i',j'}=\sum_{k=0}^{n-1}A_{i',k}B_{k,j'}=(AB)_{i',j'}.
$$

Conversely, equality as a formal bilinear polynomial forces exactly those coefficients. Thus checking all coefficients proves the identity, rather than merely testing selected numeric inputs. ∎

## How a JSON file encodes the formula

| Field | Meaning |
| :--- | :--- |
| `n: [m, n, p]` | Matrix dimensions; a single integer denotes a square format |
| `m: R` | Number of products, **not** the first matrix dimension |
| `u[r][i*n+k]` | Coefficient of $A_{i,k}$ in product $r$ |
| `v[r][k*p+j]` | Coefficient of $B_{k,j}$ in product $r$ |
| `w[r][j*m+i]` | Coefficient of product $r$ in output $C_{i,j}$ |

Array indices are zero-based. The third factor is stored in the cyclic $p\times m$ order customary for the trilinear tensor. The [readable formulas](formulas/4x12x26.md) use one-based labels such as `a2_3` and write the third factor using formal `c(j,i)` variables. That third factor records output coefficients; it is not an extra runtime multiplication.

For the 840-product example, `u`, `v`, and `w` have 840 rows of widths 48, 312, and 104. The checker compares all **1,557,504** coefficients with the required tensor.

## Exact computation

[`verify_scheme.py`](../verify_scheme.py) reconstructs the tensor with Python's `fractions.Fraction`. It uses unbounded integers and exact rational arithmetic. Its sparse accumulator explicitly visits every potentially nonzero coefficient and every required nonzero target; all unvisited coefficients are zero on both sides.

[`verify_json_exact.cpp`](../verify_json_exact.cpp) clears denominators and compares integer coefficients using `__int128`. [`verify_manifest.py`](../verify_manifest.py) checks each input's hash, dimensions, multiplication count, coefficient domain, and conservative bounds on all native arithmetic before the reproduction suite calls that checker. A passing full run therefore binds the check to the actual committed formulas, including the rational cases.

The expected result is `exact_residual=0`: zero mismatched coefficients. A nonzero residual causes a nonzero exit status. The default reproduction also checks the 840-product example independently with the Fraction implementation.

## What the result establishes

A valid $R$-term decomposition establishes the **upper bound** $\operatorname{rank}(\langle m,n,p\rangle)\le R$. It supplies an algorithm using $R$ scalar products. It does not assert that $R$ is the minimum possible rank.

The coefficients determine where that algorithm works:

| Coefficient label | Meaning | Valid domains |
| :--- | :--- | :--- |
| `ZT` | All coefficients are −1, 0, or +1 | Every commutative ring; preprocessing and output combination use additions and subtractions |
| `Z` | All coefficients are integers | Every commutative ring |
| `Q` | At least one nonintegral rational coefficient | The rationals and rings/fields in which all decomposition denominators are invertible |

Integer polynomial identities remain identities under the canonical map from $\mathbb Z$ into any commutative ring. For a rational identity, the same argument applies after adjoining inverses for its denominators. Thus the all-characteristic claim applies to `ZT` and `Z` decompositions; a `Q` label alone does not establish it.

The primary collection has 148 `ZT`, 232 `Z`, and 58 `Q` decompositions. The extra 61 `ZT` variants bring the number of formats with a ternary improvement to **209**. For some formats the ternary variant uses more products than the best integer or rational decomposition, while still improving the baseline.

Multiplication count is an algebraic cost measure. Addition count, memory traffic, numerical conditioning, and measured execution speed are separate properties.

## From 438 explicit formats to 517 catalog entries

The [baseline table](../fmm_sota.json) is seeded with the 438 verified upper bounds. [`close_rank_grid`](../verify_catalog.py) then repeatedly applies three constructive rules:

1. **Restriction:** zero unused rows, columns, or inner coordinates. A bound for a larger format is also an upper bound for a restricted format.
2. **Direct sum:** split any matrix dimension and combine algorithms for the pieces. Their product counts add.
3. **Kronecker product:** compose two decompositions. Their dimensions and product counts multiply componentwise.

These operations preserve the relevant tensor identities. The resulting [5,456-entry table](../catalog/improved_ranks.json) has **517 strict improvements**, including **79 additional formats** beyond the 438 explicit decomposition formats. Those 79 are catalog consequences; they are not 79 extra committed coefficient files.

The reproduction command recomputes this closure from the baseline and explicit ranks, checks that every resulting rank equals the committed update, and checks the table's schema and closure consistency. A closure calculation by itself does not verify the explicit coefficient identities; `--all` performs those checks too.

## Baseline, record claims, and exponents

The frozen comparison is the December 1, 2026 `sedoglavic/fmm_digest` catalog. Its SHA-256 and every primary rank comparison are checked by [`verify_manifest.py`](../verify_manifest.py). The precise result is **438 explicit rank-upper-bound improvements over that catalog**, with 9,481 cumulative products saved across its separate formats.

The table's exponent column is computed as $3\log R/\log(mnp)$. For example, $R=3144$ and $\langle16,18,19\rangle$ give approximately $2.806859$, below $\log_2 7\approx2.807355$. This is a derived exponent for this construction, not a claim to the best known unrestricted matrix multiplication exponent.

[Baseline source and hashes](EVIDENCE.md#baseline-and-comparison)
