# Fast matrix multiplication certificates

**438 explicit improvements to the December 1, 2026 matrix multiplication catalog.**

This collection gives the complete coefficients of 499 bilinear algorithms: 438 primary decompositions and 61 additional ternary variants. Every coefficient can be checked against the matrix multiplication identity. The primary results save 9,481 scalar products across their separate matrix formats.

[Proof](docs/PROOF.md) · [All results](docs/RESULTS.md) · [Verify](docs/VERIFY.md) · [Paper](FMM_Paper.md) · [Research article](https://zortex.me/journal/matrix-multiplication-with-certificates) · [Download this collection](https://zortex.me/static/research/fmm-certificates/verification.zip)

## Verification on GitHub

[Open the complete verification runs](https://github.com/ZortexHQ/scarecrow-outstanding-in-his-field/actions/workflows/verify.yml). Select a run to see its commit, the result for every certificate, and the final equation count. Each run also provides a downloadable transcript. The [archived full run](results/full-499-output.txt) is readable directly in the repository.

## Three formulas to inspect

| Matrix format | Catalog bound | New bound | Complete evidence |
|---|---:|---:|---|
| 4 × 12 × 26 | 841 | **840** | [All 840 terms](docs/formulas/4x12x26.md) |
| 16 × 18 × 19 | 3,204 | **3,144** | [Worked example](docs/examples/README.md#2-a-3144-product-ternary-algorithm) · [Certificate](schemes_all_438/RECORD_16x18x19_m3144_ZT.json.gz) |
| 15 × 28 × 31 | 7,266 | **7,134** | [Worked example](docs/examples/README.md#3-saving-132-products-in-one-format) · [Certificate](schemes_all_438/RECORD_15x28x31_m7134_ZT.json.gz) |

All three use only −1, 0 and +1 coefficients and hold over every commutative ring. The [coefficient identity](docs/PROOF.md#the-identity-that-proves-correctness) explains why a finite certificate proves correctness for every input.

## Verify one result

Python 3.10 or later, standard library only:

```bash
python3 verify_scheme.py schemes_all_438/RECORD_4x12x26_m840_ZT.json.gz
```

Expected: `rank=840 exact_residual=0`. The verifier checks the complete identity with exact fractions. The verifier and this 21 KB certificate can also be [downloaded separately](docs/VERIFY.md#one-certificate).

## Verify the full collection

With GCC or Clang supporting `__int128`, plus zlib development headers:

```bash
python3 reproduce_world_records.py --all --jobs 2
```

The [completed run](results/README.md) passed **499/499 certificates** and **17,033,363,120 scalar equations**. It also reproduced **517 improved catalog entries**, comprising the 438 explicit bounds and 79 constructive consequences. Running without `--all` checks the three featured certificates and reports that smaller coverage.

## Collection

| Object | Contents |
|---|---|
| [Certificates](docs/RESULTS.md) | All 499 complete coefficient arrays, compressed JSON |
| [Manifest](all_438_certified_manifest.json) | Dimensions, ranks, domains, hashes and baseline comparisons |
| [Readable formulas](docs/PROOF.md#read-the-coefficients) | Every term of the 840- and 895-product examples |
| [Baseline](fmm_sota.json) | Immutable December 1, 2026 snapshot |
| [Improved catalog](catalog/improved_ranks.json) | 517 improvements under constructive closure |
| [Proof](docs/PROOF.md) | Identity, coefficient indexing and valid rings |
| [Provenance](PROVENANCE.md) | Baseline attribution and immutable identifier |

There are **209 formats with a ternary improvement**. Each listed rank is a constructive upper bound compared with the pinned catalog. Scalar-product counts are distinct from measured execution times.

[SHA-256 file manifest](MANIFEST_SHA256.json)
