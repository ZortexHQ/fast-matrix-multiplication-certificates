# 438 World-Record Matrix Multiplication Algorithms

**438 new world records against the December 1, 2026 global matrix multiplication catalog, slashing up to 132 scalar multiplications in a single format.**

This repository releases the complete, explicit coefficient arrays for **499 exact tensor decompositions**: 438 primary world-record algorithms and 61 ultra-clean ternary (`{-1, 0, +1}`) variants. Every single algorithm is verifiable by exact arithmetic against the matrix multiplication identity with zero residual. Across the 438 distinct matrix formats, the primary algorithms eliminate **9,481 scalar multiplications**.

[Algebraic Proof](docs/PROOF.md) · [All 438 Records](docs/RESULTS.md) · [Verify](docs/VERIFY.md) · [Paper](FMM_Paper.md) · [Research Article](https://zortex.me/journal/matrix-multiplication-with-certificates) · [Download Full Package](https://zortex.me/static/research/fmm-certificates/verification.zip)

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

## Verify All 499 Algorithms

With GCC or Clang supporting `__int128`, plus zlib development headers:

```bash
python3 reproduce_world_records.py --all --jobs 2
```

The [completed run](results/README.md) passed **499/499 exact decompositions** and **17,033,363,120 scalar Brent equations** with zero mismatches. It also reproduced **517 improved catalog entries**: the 438 explicit world-record bounds plus 79 constructive closure consequences. Running without `--all` checks the three flagship algorithms and reports that subset.

## Repository Contents

| Artifact | Contents |
|---|---|
| [All 499 Algorithms](docs/RESULTS.md) | Complete coefficient arrays in compressed JSON |
| [Manifest](all_438_certified_manifest.json) | Dimensions, ranks, coefficient rings, hashes, and baseline comparisons |
| [Readable Formulas](docs/PROOF.md#read-the-coefficients) | Every term of the 840- and 895-product algorithms |
| [Pinned Baseline](fmm_sota.json) | Immutable December 1, 2026 global catalog snapshot |
| [Improved Catalog](catalog/improved_ranks.json) | 517 improved entries under deterministic constructive closure |
| [Algebraic Proof](docs/PROOF.md) | Bilinear identity, coefficient indexing, and valid rings |
| [Provenance](PROVENANCE.md) | Baseline attribution and immutable commit identifier |

There are **209 matrix formats with a ternary (`{-1, 0, +1}`) world record**. Each listed rank is an exact constructive upper bound compared against the pinned December 1, 2026 catalog. Scalar multiplication counts are algebraic bounds and are distinct from wall-clock hardware timings.

[SHA-256 file manifest](MANIFEST_SHA256.json)

## License

All ZortexHQ-authored algorithms, tensor decompositions, documentation, and verification code in this repository are licensed under the [MIT License](LICENSE). Downstream repositories and catalogs may freely copy, redistribute, and incorporate the scheme files with attribution. The bundled reference catalog `fmm_sota.json` is an unmodified snapshot from [`sedoglavic/fmm_digest`](https://github.com/sedoglavic/fmm_digest) and retains its original provenance (see [PROVENANCE.md](PROVENANCE.md)).
