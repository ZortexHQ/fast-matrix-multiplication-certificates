# Claims and evidence

[Overview](../README.md) · [Proof](PROOF.md) · [Verify](VERIFY.md) · [All results](RESULTS.md)

This page connects each headline number to the actual object and the command that checks it. The [verification record](../results/README.md) records an executed run; the [instructions](VERIFY.md) reproduce it.

| Claim | Primary evidence | Check |
| :--- | :--- | :--- |
| **424 irreducible explicit pure-`Z`/`ZT` formats** | [Manifest](../all_438_certified_manifest.json), with one strictly irreducible primary decomposition per format (`0` `Q`, `0` dominated, `0` tied) | `python3 verify_manifest.py --inventory-only && python3 verify_catalog.py` checks uniqueness, pure-integer rings, strict irreducibility, and baseline comparison |
| **482 complete pure-integer coefficient files** | [Decomposition directory](RESULTS.md): 424 irreducible primary + 58 additional ternary variants | `verify_manifest.py` rejects missing, additional, rational (`Q`), or duplicate filenames |
| **Every decomposition is a universal-characteristic identity over $\mathbb{Z}$** | [Complete coefficient arrays](RESULTS.md) and [proof criterion](PROOF.md) | `python3 reproduce_world_records.py --all --jobs 2` checks all 482 files, exact arithmetic bounds, standalone C++ validation, and per-file hashes |
| **205 formats admit a ternary (`ZT`) improvement** | 147 primary `ZT` records + 58 additional `ZT` variants | Preflight classifies actual coefficients and compares them with manifest labels |
| **517 improved catalog entries over $\mathbb{Z}$; 10,502 cumulative products saved** | [Updated table](../catalog/improved_ranks.json), [closure constructor](../verify_catalog.py) | Reproduction recalculates the table from the baseline + 424 irreducible explicit ranks, checks every entry, and verifies zero closure violations, zero dominated entries, and zero ties |
| **16,766,990,654 scalar equations across 482 files** | Sum of $(mnp)^2$ for every primary and extra variant | Full native verification reports the exact equation count for each checked decomposition |
| **15,647,538,235 scalar equations across 424 primary files** | Sum of `brent_equations_checked` in the manifest | This total excludes the 58 additional ternary variants |

## Baseline and comparison

The comparison is against the upstream snapshot below, with **5,456 unordered formats** satisfying $2\le m\le n\le p\le32$.

| Property | Value |
| :--- | :--- |
| Upstream source | [`sedoglavic/fmm_digest`, commit `a804c27726cea38dbaf87c7da19c7af16b87b6fc`](https://github.com/sedoglavic/fmm_digest/blob/a804c27726cea38dbaf87c7da19c7af16b87b6fc/fmm_sota.json) |
| Snapshot timestamp | `createdAt: 2026-12-01T10:17:32` |
| Bundled copy | [`fmm_sota.json`](../fmm_sota.json) |
| Bytes | 343,798 |
| SHA-256 | `d02947a0312886b82ccd552539a70c2f0354cbe1c6fc5c0e39c38fa6df64e92e` |
| Improved catalog | [`catalog/improved_ranks.json`](../catalog/improved_ranks.json), whose `previous_hash` is the baseline digest |

The pinned upstream file and bundled copy were fetched and compared byte for byte in the [verification record](../results/README.md). The reproduction suite independently recomputes the bundled file's SHA-256 on every run.

The result is **438 explicit rank-upper-bound improvements over the December 1, 2026 FMM catalog**. The snapshot makes the comparison reproducible, while each decomposition establishes its identity for every input in the stated coefficient domain.

## Three verification levels

| Reader task | Smallest useful evidence |
| :--- | :--- |
| Inspect a formula without executing code | [All 840 terms](formulas/4x12x26.md), [exact proof equation](PROOF.md#the-identity-that-proves-correctness), and [841 to 840 comparison](RESULTS.md) |
| Reproduce one identity | [Two-file download](VERIFY.md#one-certificate), standard-library Python, `exact_residual=0` |
| Reproduce the whole collection and catalog | [Full instructions](VERIFY.md#full-collection) and [saved run](../results/README.md) |

The native and Fraction checkers independently implement the coefficient comparison. Both work directly from the complete coefficient arrays.
