# 424 Irreducible Pure-Integer World-Record Matrix Multiplication Algorithms

**517 catalog improvements (424 strictly irreducible explicit pure-$\mathbb{Z}$ / ternary $\{-1,0,+1\}$ records + 93 constructive closure consequences) against the December 1, 2026 global matrix multiplication catalog, slashing up to 132 scalar multiplications in a single format — with zero rational (`Q`) denominators, zero dominated entries, and zero closure ties.**

This repository releases the complete, explicit coefficient arrays for **482 exact pure-integer tensor decompositions**: 424 strictly irreducible primary world-record algorithms (all over $\mathbb{Z}$ or $Z_T=\{-1,0,+1\}$, valid unconditionally in every characteristic) and 58 additional ternary (`{-1, 0, +1}`) variants. Every single algorithm is verifiable by exact integer arithmetic against the matrix multiplication identity with zero residual. Following independent audit feedback from Francisco J. R. Ruiz (DeepMind), all 58 formerly rational (`Q`) decompositions were promoted to exact integers (`Z`) at identical rank (`38` via diagonal $p$-adic torus rescaling, `20` via $SL_4(\mathbb{Z})$ unimodular sparsification and sub-block replacement), the 14 closure-dominated/tied primary entries (`6` dominated, `8` tied) were pruned without losing a single one of the **517** improved catalog entries, and standalone `verify_json_exact.cpp` input validation was hardened.

[Algebraic Proof](docs/PROOF.md) · [All 424 Irreducible Records](docs/RESULTS.md) · [Verify](docs/VERIFY.md) · [Paper](FMM_Paper.md) · [Research Article](https://zortex.me/journal/matrix-multiplication-with-certificates) · [Download Full Package](https://zortex.me/static/research/fmm-certificates/verification.zip)

## Independent Verification on GitHub Actions

[Open the full verification runs](https://github.com/ZortexHQ/fast-matrix-multiplication-certificates/actions/workflows/verify.yml). Select any run to inspect the exact commit, every verified algorithm, and the total equation count, or download the full transcript. The [archived full run](results/full-499-output.txt) is also readable directly in this repository.

## Three Flagship Records to Inspect

| Matrix format | Catalog record | Zortex bound | Saved | Complete evidence |
|---|---:|---:|---:|---|
| 4 × 12 × 26 | 841 | **840** | 1 | [All 840 terms](docs/formulas/4x12x26.md) |
| 16 × 18 × 19 | 3,204 | **3,144** | 60 | [Worked example](docs/examples/README.md#2-a-3144-product-ternary-algorithm) · [Decomposition](schemes_all_438/RECORD_16x18x19_m3144_ZT.json.gz) |
| 15 × 28 × 31 | 7,266 | **7,134** | 132 | [Worked example](docs/examples/README.md#3-saving-132-products-in-one-format) · [Decomposition](schemes_all_438/RECORD_15x28x31_m7134_ZT.json.gz) |

All three use only −1, 0, and +1 coefficients, so they hold over every commutative ring. The [coefficient identity proof](docs/PROOF.md#the-identity-that-proves-correctness) explains why checking the finite tensor decomposition proves correctness for every possible input matrix.

## Verify a World Record in 30 Seconds

Python 3.10 or later, standard library only, zero dependencies:

```bash
python3 verify_scheme.py schemes_all_438/RECORD_4x12x26_m840_ZT.json.gz
```

Expected: `rank=840 exact_residual=0`. The verifier checks all 1,557,504 scalar identities using exact rational fractions. The verifier and this 21 KB algorithm file can also be [downloaded standalone](docs/VERIFY.md#one-decomposition).

## Verify All 482 Pure-Integer Algorithms

With GCC or Clang supporting `__int128`, plus zlib development headers:

```bash
python3 reproduce_world_records.py --all --jobs 2
```

The full verification checks **482/482 exact pure-integer decompositions** and **16,766,990,654 scalar Brent equations** with zero mismatches, and reproduces all **517 improved catalog entries** (424 strictly irreducible explicit pure-$\mathbb{Z}$/$Z_T$ bounds plus 93 constructive closure consequences; zero dominated, zero tied, zero `Q` denominators). Running without `--all` checks the three flagship algorithms and reports that subset.

## Repository Contents

| Artifact | Contents |
|---|---|
| [All 482 Algorithms](docs/RESULTS.md) | Complete pure-integer coefficient arrays in compressed JSON |
| [Manifest](all_438_certified_manifest.json) | Dimensions, ranks, coefficient rings, hashes, and baseline comparisons |
| [Readable Formulas](docs/PROOF.md#read-the-coefficients) | Every term of the 840- and 895-product algorithms |
| [Pinned Baseline](fmm_sota.json) | Immutable December 1, 2026 global catalog snapshot |
| [Improved Catalog](catalog/improved_ranks.json) | 517 improved entries under deterministic constructive closure |
| [Algebraic Proof](docs/PROOF.md) | Bilinear identity, coefficient indexing, and valid rings |
| [Provenance](PROVENANCE.md) | Baseline attribution and immutable commit identifier |

There are **205 matrix formats with a ternary (`{-1, 0, +1}`) world record** (147 primary `ZT` + 58 additional `ZT` variants; all 424 irreducible primary records hold over $\mathbb{Z}$ with zero rational denominators). Each listed rank is an exact constructive upper bound compared against the pinned December 1, 2026 catalog. Scalar multiplication counts are algebraic bounds and are distinct from wall-clock hardware timings.

[SHA-256 file manifest](MANIFEST_SHA256.json)

## License

All ZortexHQ-authored algorithms, tensor decompositions, documentation, and verification code in this repository are licensed under the [MIT License](LICENSE). Downstream repositories and catalogs may freely copy, redistribute, and incorporate the scheme files with attribution. The bundled reference catalog `fmm_sota.json` is an unmodified snapshot from [`sedoglavic/fmm_digest`](https://github.com/sedoglavic/fmm_digest) and retains its original provenance (see [PROVENANCE.md](PROVENANCE.md)).
