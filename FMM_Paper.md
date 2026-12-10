# Exact Tensor Decompositions for 438 New Matrix Multiplication World Records

**Zortex Research**  
8 December 2026

[Research page](https://zortex.me/journal/matrix-multiplication-with-certificates) · [Paper PDF](https://zortex.me/static/research/fmm-certificates/FMM_Paper.pdf) · [Complete verification package](https://zortex.me/journal/matrix-multiplication-with-certificates)

This is the complete Markdown edition of the paper. The two figures are represented by their exact data tables.

## Abstract

We present explicit bilinear decompositions that improve 438 matrix multiplication rank upper bounds in the December 1, 2026 FMM catalog. The complete coefficient collection contains 499 decompositions: one primary decomposition for each improved format and 61 additional ternary variants. All 499 identities pass exact verification across 17,033,363,120 scalar coefficient equations. The primary algorithms save 9,481 scalar products when reductions are summed across the 438 separate formats; constructive closure yields 517 improved catalog entries. In total, 209 formats admit a strict improvement using only coefficients in $\{-1,0,+1\}$. Representative constructions use 840 products for $\langle 4,12,26\rangle$, 3,144 for $\langle 16,18,19\rangle$, and 7,134 for $\langle 15,28,31\rangle$. We state the coefficient identity that makes each file a proof, derive its validity over the appropriate coefficient domains, explain the constructive operations, and give a complete verification procedure. The contribution is a collection of exact algorithms and dated catalog improvements, with their mathematical evidence directly inspectable.

**Keywords:** fast matrix multiplication; tensor rank; bilinear algorithms; exact decompositions; constructive upper bounds.

## 1. A formula is the result

A $4\times12$ matrix multiplied by a $12\times26$ matrix has 104 output entries. A bilinear algorithm can compute those entries using 840 products of signed sums of the inputs. That count improves the bound of 841 in the catalog snapshot used here. The mathematical object supporting the improvement is concrete: 840 triples of coefficient vectors. Expanding them gives the matrix multiplication identity for every pair of inputs.

The same representation supports the full collection. For each format $\langle m,n,p\rangle$, a decomposition lists input linear forms and the coefficient with which each product enters each output. A small exact checker can validate the resulting identity without reproducing the search that found it. This separates the cost of finding an algorithm from the task of checking the claimed bound.

Our primary result is 438 explicit improvements over a frozen, 5,456-entry catalog [3](#references). Every improved format satisfies $17\le\max(m,n,p)\le32$. We publish the complete coefficient collection and its format-by-format index [7](#references). The 438 primary decompositions include 148 ternary, 232 other integer, and 58 nonintegral rational decompositions. A further 61 ternary decompositions cover formats whose primary decomposition uses other coefficients. These alternatives give 209 distinct formats with a ternary improvement.

The paper develops three parts of the result. Section [3](#3-the-coefficient-identity) proves the exact criterion used to check a decomposition. Sections [4](#4-constructive-composition) and [5](#5-three-explicit-constructions) explain the mathematical constructions and give representative algorithms. Sections [6](#6-exact-verification) and [7](#7-catalog-consequences) bind the verified formulas to the full collection and the dated catalog comparison. Each reported product count is a constructive upper bound on tensor rank; it does not require an optimality claim.

## 2. Context and comparison

Strassen’s seven-product algorithm for $2\times2$ matrices demonstrated that the standard cubic multiplication count can be improved through algebraic rearrangement [6](#references). Brent studied such algorithms, their arithmetic costs, and their numerical behavior [1](#references). The coefficient-equation view makes an algorithm a finite algebraic object that can be checked exactly.

Recent work has used several approaches to discover these objects. AlphaTensor formulates matrix multiplication discovery as tensor decomposition [2](#references). AlphaEvolve reports further exact algorithms and provides mathematical verification material [5](#references). Kauers and Wood connect schemes for different formats through extensions and projections in a meta flip graph [4](#references). These approaches supply useful constructions and starting points; their search procedures are not needed to validate a final coefficient identity.

Our comparison fixes the upstream FMM catalog at commit `a804c27726cea38dbaf87c7da19c7af16b87b6fc`, whose timestamp is December 1, 2026 [3](#references). The bundled copy was compared byte for byte with that upstream revision. Its SHA-256 is `d02947a0312886b82ccd552539a70c2f0354cbe1c6fc5c0e39c38fa6df64e92e`. This fixes the meaning of an improvement: the new constructive product count is strictly smaller than the corresponding rank entry in that snapshot. The decomposition remains a valid upper bound if another catalog entry later changes.

**Figure 1. The 438 primary improved formats (exact chart data).**

**A. Coefficient domains**

| Class | Primary decompositions |
|:---|---:|
| Ternary | 148 |
| Other integer | 232 |
| Rational | 58 |

**B. Size of each improvement**

| Scalar products saved per format | Formats |
|:---|---:|
| 1 | 16 |
| 2–5 | 67 |
| 6–10 | 76 |
| 11–20 | 111 |
| 21–50 | 125 |
| 51–100 | 42 |
| 101–132 | 1 |

Actual coefficient classes are computed from the final arrays. The additional 61 ternary variants are excluded because they do not add primary formats. The reduction bins compare the scalar-product count with the pinned catalog and sum to 438 formats. The median reduction is 15 and the maximum is 132. These are algebraic product counts, not measured runtime improvements.

## 3. The coefficient identity

Let $A\in K^{m\times n}$ and $B\in K^{n\times p}$, where $K$ is a commutative ring containing the decomposition coefficients. A decomposition has $R$ triples

$$
u_r\in K^{mn},\qquad v_r\in K^{np},\qquad w_r\in K^{pm}.
$$

For readability, write the first vector as $u_{r,ik}$, the second as $v_{r,\ell j}$, and the third as $w_{r,j'i'}$. The algorithm computes

$$
P_r=\left(\sum_{i,k}u_{r,ik}A_{ik}\right)
       \left(\sum_{\ell,j}v_{r,\ell j}B_{\ell j}\right). \tag{1}
$$

$$
C_{i'j'}=\sum_{r=1}^{R}w_{r,j'i'}P_r. \tag{2}
$$

There are $R$ products of input-dependent linear forms. Linear preprocessing and output combination are additional operations.

**Theorem 1 (Exact decomposition criterion).** Equations (1)–(2) define matrix multiplication as a formal bilinear identity if and only if

$$
\sum_{r=1}^{R}u_{r,ik}v_{r,\ell j}w_{r,j'i'}
=\delta_{k\ell}\delta_{ii'}\delta_{jj'}
\tag{3}
$$

for all six indices in their corresponding ranges.

*Proof.* Substitute (1) into (2) and distribute the finite sums. The coefficient of $A_{ik}B_{\ell j}$ in $C_{i'j'}$ is the left side of (3). If the equations hold, exactly the terms with $i=i'$, $j=j'$, and $k=\ell$ remain. Therefore

$$
C_{i'j'}=\sum_{k=0}^{n-1}A_{i'k}B_{kj'}=(AB)_{i'j'}.
$$

Conversely, equality of the formal bilinear polynomials forces equality of each coefficient, giving (3). ◻

There are $(mn)(np)(pm)=(mnp)^2$ scalar equations, including equations whose required value is zero. Checking these equations proves the identity for all inputs. Checking a selection of numeric matrices would establish a different, weaker statement.

The file representation uses zero-based row-major indices: $u_r[in+k]$, $v_r[kp+j]$, and $w_r[jm+i]$. The final vector has the cyclic $p\times m$ order used by the trilinear tensor. Its coefficients reconstruct the ordinary $m\times p$ output. This indexing convention is part of the decomposition specification.

### 3.1 Coefficient domains

The corpus distinguishes three classes. A ternary decomposition has coefficients in $\{-1,0,+1\}$. An integer decomposition has integral coefficients, with at least one outside that set. A rational decomposition has at least one nonintegral rational coefficient. These labels are computed from the final arrays.

**Proposition 1 (Transport of an exact identity).** An integer decomposition satisfying (3) over $\mathbb Z$ gives the same algorithm over every commutative ring. A rational decomposition gives the same identity in every commutative ring in which its denominators are invertible.

*Proof.* For integer coefficients, apply the canonical homomorphism $\mathbb Z\to K$ to each coefficient equality. For rational coefficients, let $D$ be a common multiple of all denominators. The equalities hold in $\mathbb Z[1/D]$, and transport through its homomorphism to any ring where $D$ is invertible. Finite addition and multiplication commute with these maps. ◻

Ternary coefficients have the further practical property that linear forms and output combination require only signed sums. They impose no characteristic restriction. The 58 rational primary decompositions retain their denominator conditions; the existence of a rational identity alone does not imply validity in every characteristic.

## 4. Constructive composition

The algorithms combine verified smaller decompositions through restriction, direct sums, tensor products, and block substitution. Each operation acts on finite bilinear identities. The final expanded coefficients provide a common object for verification regardless of the construction history.

### 4.1 Elementary closure rules

Restriction sets unused rows, columns, or inner coordinates to zero and keeps the desired output coordinates. Consequently, an algorithm for a larger format supplies an upper bound for any compatible restriction. Direct sums split a matrix dimension and combine the corresponding products. For example,

$$
\operatorname{rank}\langle m_1+m_2,n,p\rangle
\le \operatorname{rank}\langle m_1,n,p\rangle+\operatorname{rank}\langle m_2,n,p\rangle.
$$

The analogous inequalities hold for splits of the other dimensions.

A tensor product of two decompositions gives

$$
\operatorname{rank}\langle m_1m_2,n_1n_2,p_1p_2\rangle
\le R_1R_2,
\tag{4}
$$

when the component product counts are $R_1$ and $R_2$. To see this, replace every coefficient triple by the tensor product of one triple from each decomposition. Expanding the resulting identity multiplies the two target tensors and gives the stated format after coordinate reindexing. These operations preserve the coefficient domain in which they are performed.

### 4.2 Uneven block substitution

Uniform tensor products assign the same inner dimensions to each outer product. Block substitution permits unequal partitions. Suppose an outer identity has format $\langle a,b,c\rangle$ and choose

$$
M=\sum_{i=1}^{a}m_i,\qquad N=\sum_{k=1}^{b}n_k,
\qquad P=\sum_{j=1}^{c}p_j,
$$

where block sizes are nonnegative. Embed each input block into a common zero-padded rectangle and apply the outer identity to these padded blocks. Its scalar coefficient equations still hold for block products because expansion retains the order of the two input factors. Projecting the output blocks back to their intended dimensions gives the desired matrix product.

Omit any term with a zero factor. The support of a remaining outer term determines which smaller rectangle can affect the output. With $U_r,V_r,W_r$ denoting its three supports, define

$$
\begin{aligned}
\mu_r&=\min\!\left\{\max_{(i,k)\in U_r}m_i,
                       \max_{(j,i)\in W_r}m_i\right\},\\
\nu_r&=\min\!\left\{\max_{(i,k)\in U_r}n_k,
                       \max_{(k,j)\in V_r}n_k\right\},\\
\pi_r&=\min\!\left\{\max_{(k,j)\in V_r}p_j,
                       \max_{(j,i)\in W_r}p_j\right\}.
\end{aligned}
$$

Rows outside the first minimum are either zero in the left input or discarded from every output receiving the term. The same argument applies to columns; inner coordinates outside the shared support give zero products. Thus an exact inner algorithm for $\langle \mu_r,\nu_r,\pi_r\rangle$ can replace the corresponding block product. Substituting all such inner identities produces an explicit scalar decomposition.

This argument explains why an uneven partition can improve on a uniform construction. It does not rely on a particular method for selecting the partitions. The final coefficient check also supplies a direct proof independent of that selection process.

### 4.3 Reduction of proportional factors

After expansion, two terms may share proportional pairs of factors. For example, if $u_2=\alpha u_1$ and $v_2=\beta v_1$, then

$$
u_1\otimes v_1\otimes w_1+
 u_2\otimes v_2\otimes w_2
=u_1\otimes v_1\otimes(w_1+\alpha\beta w_2).
$$

This removes one product, or both if the final output factor vanishes. The same rearrangement applies to the other factor pairs. Coefficient classes are checked after reduction, since combining terms can change which coefficients occur.

## 5. Three explicit constructions

Table 1 lists selected final bounds. The first example is small enough to inspect term by term. The other two illustrate a larger all-ring improvement and the largest absolute reduction among the primary formats. Figure 2 places these reductions alongside three additional examples.

| Format                    | Baseline |   New | Saved | Class    |
|:--------------------------|---------:|------:|------:|:---------|
| $\langle 4,12,26\rangle$  |      841 |   840 |     1 | Ternary  |
| $\langle 4,12,28\rangle$  |      900 |   895 |     5 | Ternary  |
| $\langle 9,24,25\rangle$  |    3,120 | 3,084 |    36 | Integer  |
| $\langle 16,18,19\rangle$ |    3,204 | 3,144 |    60 | Ternary  |
| $\langle 9,31,31\rangle$  |    5,080 | 4,983 |    97 | Rational |
| $\langle 15,28,31\rangle$ |    7,266 | 7,134 |   132 | Ternary  |

**Table 1.** Selected constructive bounds and their strict improvements over the pinned December 1 catalog. The complete index contains all 438 primary formats and their optional ternary variants [7](#references).

### 5.1 The 840-product algorithm

For $\langle 4,12,26\rangle$, the decomposition contains 840 triples of widths 48, 312, and 104. Verification checks $48\cdot312\cdot104=1,557,504$ coefficient equations. All coefficients are ternary.

To make the representation concrete, its first input product is $P_1=L_1(A)M_1(B)$, using one-based matrix indices, where

$$
\begin{aligned}
L_1(A)={}&A_{2,3}+A_{4,3},\\
M_1(B)={}&B_{1,4}+B_{1,21}+B_{1,24}\\
         &+B_{3,4}+B_{3,5}+B_{3,21}\\
         &+B_{3,22}+B_{3,24}+B_{3,25}.
\end{aligned}
$$

The output factor contributes $+P_1$ to $C_{1,24}$ and $C_{2,24}$. The remaining 839 products complete the identity. All 840 terms are printed in a readable formula accompanying the coefficient file [7](#references); the single displayed term here illustrates its notation, not a substitute for the full formula.

One construction uses a 77-product $\langle 2,4,12\rangle$ outer scheme with row blocks $(2,2)$, inner blocks $(3,3,3,3)$, and column blocks

$$
(0,0,0,0,3,4,4,3,3,3,3,3).
$$

The expanded, reduced scalar formula yields the certified 840 products. Its exact identity gives

$$
\operatorname{rank}\langle 4,12,26\rangle\le840<841.
$$

### 5.2 The 3,144-product algorithm

For $\langle 16,18,19\rangle$, the arrays have 3,144 rows and widths 288, 342, and 304. The check covers 29,942,784 scalar equations. The construction uses an orientation of a 54-product $\langle 3,4,6\rangle$ base scheme, a format improved by AlphaEvolve [5](#references), with partitions $(4,4,4,4)$, $(6,6,6)$, and $(4,3,3,3,3,3)$. Its final coefficients are ternary and its count improves 3,204 to 3,144.

A useful derived quantity is the exponent obtained by combining the three cyclic orientations of a rectangular decomposition. Their tensor product has square format $\langle mnp,mnp,mnp\rangle$ and at most $R^3$ products. Recursing on this square algorithm gives the bound

$$
\omega\le\frac{3\log R}{\log(mnp)}.
\tag{5}
$$

Here $\omega$ denotes the exponent of square matrix multiplication. For this construction the right side is approximately $2.806859$, below $\log_2 7\approx2.807355$. Equation (5) describes the exponent supplied by this particular construction; the primary result is its explicit rectangular identity and product count.

### 5.3 The 7,134-product algorithm

For $\langle 15,28,31\rangle$, 7,134 triples have widths 420, 868, and 465. Exact verification checks 169,520,400 equations. The construction uses the same 54-product base in its original orientation, with partitions $(5,5,5)$, $(7,7,7,7)$, and $(6,5,5,5,5,5)$. All final coefficients are ternary.

The resulting bound is 7,134 against a baseline of 7,266. The reduction of 132 is the largest absolute primary reduction in the collection. It is a reduction in scalar products for this format; executing the algorithm efficiently would additionally require choices about additions, storage, and scheduling.

**Figure 2. Scalar products removed in six selected formats (exact chart data).**

| Format | Scalar products saved |
|:---|---:|
| 4 × 12 × 26 | 1 |
| 4 × 12 × 28 | 5 |
| 9 × 24 × 25 | 36 |
| 16 × 18 × 19 | 60 |
| 9 × 31 × 31 | 97 |
| 15 × 28 × 31 | 132 |

The PDF chart uses a zero-based axis. Table 1 supplies both the old and new bounds. The six examples are a selected subset of the 438 verified primary formats.

## 6. Exact verification

The verification unit is a coefficient file, identified by the SHA-256 of its decompressed JSON. The manifest fixes dimensions, product count, coefficient class, baseline rank, and the file digest. Inventory validation requires exactly 438 primary files and 61 additional variants, with one primary record for each distinct format. Each primary product count must strictly improve its own baseline entry.

Two arithmetic implementations evaluate the coefficient criterion. The full collection uses denominator-cleared integer arithmetic. For term $r$, let $d_{U,r}$, $d_{V,r}$, and $d_{W,r}$ clear the denominators of its three vectors, and write

$$
s_r=d_{U,r}d_{V,r}d_{W,r},\qquad
L=\operatorname{lcm}_r s_r.
$$

With $\widetilde u_r=d_{U,r}u_r$ and analogously for the other factors, the scaled contribution to a coefficient is

$$
\frac{L}{s_r}\widetilde u_{r,ik}
\widetilde v_{r,\ell j}\widetilde w_{r,j'i'}.
$$

The target coefficient is either zero or $L$. Every operation is therefore integer arithmetic.

Before native evaluation, an arbitrary-precision preflight checks denominator formation, products, and accumulator bounds. In particular,

$$
L+\sum_r\frac{L}{s_r}
\|\widetilde u_r\|_\infty
\|\widetilde v_r\|_\infty
\|\widetilde w_r\|_\infty
$$

bounds the absolute value of each partial coefficient accumulator, including subtraction of the target. The maximum conservative accumulator bound across this corpus is 342,270, well within signed 128-bit range. Parsing and denominator intermediates are checked separately. This avoids relying on cancellation to conceal an overflow risk.

The native check visits the complete tensor one first-factor coordinate at a time, retaining a slab of $(np)(pm)$ coefficients. Slab evaluation changes storage, not the set of equations. The largest accumulator slab in this collection is 8,610,560 bytes; parsed arrays require additional memory. A separate implementation uses Python’s exact rational arithmetic with unbounded integers and a sparse coefficient map. It was used to independently check the complete 840-product example.

The recorded full run checked all **499 of 499 decompositions**, with zero residual in every file [7](#references). The total is

$$
17,033,363,120\quad\text{scalar equations}.
$$

The 438 primary decompositions account for 15,869,717,677 of those equations; the remainder comes from the 61 additional variants. Counts refer to mathematical coefficient positions, including required zero coefficients. The final arithmetic residual is the number of coefficients differing from their target.

The full command completed in 151.442 seconds on one Linux x86-64 host using Python 3.12.16, GCC 14.2.0, and two concurrent checks. This elapsed time includes compilation, validation, native checking, the rational-arithmetic example, and catalog reconstruction. It is a reproducibility observation on that host, not a matrix multiplication speed measurement. A negative check that changed one coefficient of the 840-product formula produced 18 nonzero residuals and was rejected by both the prior dense evaluator and the slab evaluator.

## 7. Catalog consequences

Seeding the baseline with the 438 primary verified upper bounds and iterating the restriction, direct-sum, and Kronecker rules produces a consistent table of 5,456 formats. The recomputed table matches the retained update entry for entry. It contains **517 strict improvements**: the 438 explicit primary formats and 79 additional consequences.

The additional 79 entries do not denote 79 further coefficient files in the collection. Their upper bounds follow constructively from the input bounds and the closure rules. The baseline already contains algorithms from earlier work; catalog propagation composes those bounds with the new explicit ones. The full verification run checks the new seed identities and separately recomputes this numerical closure.

Across the explicit formats, the reductions sum to 9,481 scalar products. Across all 517 changed table entries, the sum is 10,502. Each sum adds improvements for different matrix multiplication problems. It describes the breadth of the catalog update, not the savings for one multiplication or one workload.

Figure 1 shows that improvements are distributed across the collection. Sixteen primary formats improve by one product; 67 improve by two to five; 76 by six to ten; 111 by eleven to twenty; 125 by twenty-one to fifty; 42 by fifty-one to one hundred; and one by 132. The median primary reduction is 15 products.

## 8. Using the result

The direct way to evaluate an individual result is to select its format, obtain its complete coefficient arrays, and check Equation (3) in exact arithmetic. The product count then follows from the number of terms. The coefficient class establishes its domain, and the frozen baseline supplies the claimed comparison. These steps turn the result into an inspectable mathematical object.

The [public research page](https://zortex.me/journal/matrix-multiplication-with-certificates) links a [verification package](https://zortex.me/journal/matrix-multiplication-with-certificates) containing the complete coefficients, manifest, two compact formulas as readable text, and the recorded checks [7](#references). It specifies the same verification criterion used here. A reader can implement that criterion independently. Neither access to the construction search nor acceptance of a search heuristic is required to validate the resulting identity.

The collection establishes 438 strict constructive improvements against the stated catalog, with 209 formats admitting a ternary improvement and 517 entries improved after closure. Further work can evaluate addition counts, numerical behavior, and efficient implementations for particular hardware. Those questions start from explicit algorithms whose algebraic identities have already been checked.

## References

1. Brent, Richard P. 1970. “Algorithms for Matrix Multiplication.” TR-CS-70-157. Department of Computer Science, Stanford University. <https://maths-people.anu.edu.au/~brent/pub/pub002.html>.

2. Fawzi, Alhussein, Matej Balog, Aja Huang, et al. 2022. “Discovering Faster Matrix Multiplication Algorithms with Reinforcement Learning.” *Nature* 610: 47–53. <https://doi.org/10.1038/s41586-022-05172-4>.

3. FMM Digest contributors. 2026. “Table of Known Tensor Decomposition Ranks: December 1, 2026 Snapshot.” <https://github.com/sedoglavic/fmm_digest/blob/a804c27726cea38dbaf87c7da19c7af16b87b6fc/fmm_sota.json>.

4. Kauers, Manuel, and Isaac Wood. 2025. “Exploring the Meta Flip Graph for Matrix Multiplication.” arXiv:2510.19787. <https://doi.org/10.48550/arXiv.2510.19787>.

5. Novikov, Alexander, Ngân Vũ, Marvin Eisenberger, et al. 2025. “AlphaEvolve: A Coding Agent for Scientific and Algorithmic Discovery.” arXiv:2506.13131. <https://doi.org/10.48550/arXiv.2506.13131>.

6. Strassen, Volker. 1969. “Gaussian Elimination Is Not Optimal.” *Numerische Mathematik* 13: 354–56. <https://doi.org/10.1007/BF02165411>.

7. Zortex Research. 2026. “Fast Matrix Multiplication Decomposition Collection and Verification Record.” <https://zortex.me/journal/matrix-multiplication-with-certificates>.
