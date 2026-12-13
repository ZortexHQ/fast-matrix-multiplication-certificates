# Verify a formula or the complete collection

[Overview](../README.md) · [Proof](PROOF.md) · [Examples](examples/README.md) · [Results](../results/README.md)

## One decomposition

Python 3.10 or later is sufficient. In an empty directory, download these two files:

```bash
curl -fLO https://zortex.me/static/research/fmm-certificates/verify_scheme.py
curl -fLO https://zortex.me/static/research/fmm-certificates/RECORD_4x12x26_m840_ZT.json.gz
python3 verify_scheme.py RECORD_4x12x26_m840_ZT.json.gz
```

Expected: `rank=840 exact_residual=0`. The 21,074-byte decomposition specifies all 840 products. The standard-library Fraction checker verifies the entire identity, including all zero coefficients. The [complete Markdown formula](formulas/4x12x26.md) can also be read directly.

The decompressed JSON SHA-256 is `68a8fe451ea2ed485b2cba1ba8cd2af0e96f04dce4ac38b1024129330d8fd952`. Check it with:

```bash
python3 - <<'CHECK'
import gzip, hashlib
with gzip.open('RECORD_4x12x26_m840_ZT.json.gz', 'rb') as f:
    data = f.read()
assert hashlib.sha256(data).hexdigest() == '68a8fe451ea2ed485b2cba1ba8cd2af0e96f04dce4ac38b1024129330d8fd952'
print('PASS: certificate hash')
CHECK
```

## Three featured formulas

Download and extract the [complete collection](https://zortex.me/static/research/fmm-certificates/verification.zip). From its directory, run:

```bash
python3 reproduce_world_records.py
```

Requirements: Python 3.10+, GCC or Clang with `__int128`, and zlib development headers/library. On Debian or Ubuntu, the native prerequisites are `g++ zlib1g-dev`. Set `CXX` to choose another compatible compiler. Compilation uses `-std=c++17 -O3`.

| Format | Products | Scalar equations |
|---|---:|---:|
| 4 × 12 × 26 | 840 | 1,557,504 |
| 15 × 28 × 31 | 7,134 | 169,520,400 |
| 16 × 18 × 19 | 3,144 | 29,942,784 |

Final coverage: **3/3 decompositions, 3 formats, 201,020,688 equations**. The 840-product identity also passes the independent Fraction checker. This route checks the baseline hash and improved catalog as well.

## Full collection

```bash
python3 reproduce_world_records.py --all --jobs 2
```

Success requires:

1. The exact pinned baseline and complete 499-file inventory.
2. Matching decompressed hashes, dimensions, ranks and coefficient domains.
3. Conservative bounds showing that all native arithmetic fits signed 128-bit integers.
4. Zero residual in every scalar Brent equation.
5. A separate Fraction check of the 840-product example.
6. Exact reproduction of the 517-improvement catalog through constructive closure.

The final line reports **499/499 decompositions, 438 formats, 17,033,363,120 equations**. The 438 primary files account for **15,869,717,677** equations; the remaining equations belong to 61 additional ternary variants.

`--jobs` defaults to 1. The native accumulator uses at most 8.22 MiB for this collection; coefficient storage uses additional memory. More workers increase memory use. [Observed run](../results/README.md).

## Select a format or check

```bash
python3 reproduce_world_records.py --format 3x21x24
python3 verify_manifest.py --inventory-only
python3 verify_manifest.py
python3 verify_catalog.py
```

These commands respectively check one format and its variant, inventory and baseline comparisons, all input hashes and arithmetic bounds, and constructive catalog closure. Each reports its own scope. The full coefficient-identity check is the `--all` command.

If the native compiler is unavailable, `verify_scheme.py` works directly on any selected decomposition. A nonzero residual or mismatched input produces a nonzero exit status. Verification uses local files and makes no network requests.

## Independent check with PLinOpt `MMchecker`

To export any certificate into 1-based row-major HM sparse matrices (`_L.sms`, `_R.sms`, `_P.sms`) for Jean-Guillaume Dumas's [PLinOpt](https://github.com/jgdumas/plinopt) verifier:

```bash
python3 tools/export_plinopt.py schemes_all_438/RECORD_4x12x26_m840_ZT.json.gz --out-dir /tmp/plinopt_sms
# Inside a built jgdumas/plinopt checkout:
./bin/MMchecker /tmp/plinopt_sms/4x12x26_840_{L,R,P}.sms
```

`tools/export_plinopt.py` uses only the Python standard library, transposes the cyclic trace output factor `w` (`j * m + i`) into PLinOpt's row-major product matrix `P` (`i * p + j`), and runs an exact rational `LRP2MM` + `MMchecker` self-check on the written `.sms` files before returning. Run `python3 -m unittest tools/test_export_plinopt.py` to test ternary (`ZT`), integer (`Z`), and rational (`Q`) exports offline.
