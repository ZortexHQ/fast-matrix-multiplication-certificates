# Three worked results

[Overview](../../README.md) · [Proof](../PROOF.md) · [Verification](../VERIFY.md) · [All 438 formats](../RESULTS.md)

Each example gives a complete exact tensor decomposition, the mathematical statement it proves, the baseline comparison, and a command that checks it. The [full reproduction command](../VERIFY.md#three-featured-formulas) verifies all three.

## 1. An 840-product formula you can read in full

**Claim:** a $4\times12$ matrix times a $12\times26$ matrix can be computed with **840 scalar products**, with coefficients in $\{-1,0,+1\}$.

| Object | Direct link |
| :--- | :--- |
| Every term, in readable text | [Complete 840-product formula](../formulas/4x12x26.md) |
| Compact decomposition | [21,074-byte `.json.gz`](../../schemes_all_438/RECORD_4x12x26_m840_ZT.json.gz) |
| Baseline | [Pinned table](../../fmm_sota.json): `format: [4,12,26]`, `rank: 841` |

For every $A\in R^{4\times12}$ and $B\in R^{12\times26}$ over a commutative ring $R$, form the 840 products described by the decomposition and combine their outputs using `w`. The [coefficient proof](../PROOF.md#the-identity-that-proves-correctness) reduces correctness to **1,557,504** exact scalar equations.

Here is the first product, using the readable formula's one-based notation:

$$
P_1=(A_{2,3}+A_{4,3})
(B_{1,4}+B_{1,21}+B_{1,24}+B_{3,4}+B_{3,5}+B_{3,21}+B_{3,22}+B_{3,24}+B_{3,25}).
$$

It contributes $+P_1$ to $C_{1,24}$ and $C_{2,24}$. The other **839 terms** are all printed in the [same formula document](../formulas/4x12x26.md); their sum supplies the complete result.

```bash
python3 verify_scheme.py schemes_all_438/RECORD_4x12x26_m840_ZT.json.gz
```

Expected: `<4,12,26> rank=840 exact_residual=0`. Thus $\operatorname{rank}(\langle4,12,26\rangle)\le840<841$, the pinned catalog's bound.

**A second compact example:** the [complete 895-product formula](../formulas/4x12x28.md) proves $\operatorname{rank}(\langle4,12,28\rangle)\le895<900$. It checks **1,806,336** scalar equations with the same verifier:

```bash
python3 verify_scheme.py schemes_all_438/RECORD_4x12x28_m895_ZT.json.gz
```

## 2. A 3,144-product ternary algorithm

**Claim:** a $16\times18$ matrix times an $18\times19$ matrix can be computed with **3,144 products**, improving the baseline bound of **3,204** by **60**.

- [Complete decomposition, 147,805 bytes compressed](../../schemes_all_438/RECORD_16x18x19_m3144_ZT.json.gz)
- [Manifest](../../all_438_certified_manifest.json): `format: [16,18,19]`, `new_rank: 3144`, `ring: ZT`
- [Baseline](../../fmm_sota.json): `format: [16,18,19]`, `rank: 3204`

The arrays have 3,144 rows of widths **288**, **342**, and **304**. Checking their tensor identity covers **29,942,784** scalar equations. Verification uses the complete coefficient arrays directly.

```bash
python3 reproduce_world_records.py --format 16x18x19
```

Expected native result:

```text
<16,18,19> rank=3144 ring=ZT={-1,0,+1} exact_residual=0 (29942784 Brent eqs checked)
```

The associated exponent is

$$
\frac{3\log(3144)}{\log(16\cdot18\cdot19)}\approx2.806859<\log_2 7.
$$

This describes the exponent obtained from this construction. Its exact all-ring identity is the primary decomposition result.

## 3. Saving 132 products in one format

**Claim:** a $15\times28$ matrix times a $28\times31$ matrix can be computed with **7,134 products**, improving the baseline bound of **7,266** by **132**. This is the largest absolute primary rank reduction in the manifest.

- [Complete decomposition, 432,678 bytes compressed](../../schemes_all_438/RECORD_15x28x31_m7134_ZT.json.gz)
- [Manifest](../../all_438_certified_manifest.json): `format: [15,28,31]`, `new_rank: 7134`, `ring: ZT`
- [Baseline](../../fmm_sota.json): `format: [15,28,31]`, `rank: 7266`

The arrays have 7,134 rows of widths **420**, **868**, and **465**. The exact coefficient check covers **169,520,400** equations. The coefficients are all −1, 0, or +1, so the identity applies in every characteristic.

```bash
python3 reproduce_world_records.py --format 15x28x31
```

Expected native result:

```text
<15,28,31> rank=7134 ring=ZT={-1,0,+1} exact_residual=0 (169520400 Brent eqs checked)
```

The [saved full run](../../results/README.md) includes this decomposition, the other examples, and all remaining manifest files.
