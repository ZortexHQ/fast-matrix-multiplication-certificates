# Claims and evidence

[Overview](../README.md) · [Proof](PROOF.md) · [Verify](VERIFY.md) · [All results](RESULTS.md)

This page connects each headline number to the actual object and the command that checks it. The [verification record](../results/README.md) records an executed run; the [instructions](VERIFY.md) reproduce it.

| Claim | Primary evidence | Check |
| :--- | :--- | :--- |
| **438 explicit improved formats** | [Manifest](../all_438_certified_manifest.json), with one primary decomposition per format | `python3 verify_manifest.py --inventory-only` checks uniqueness and every strict comparison with the pinned baseline |
| **499 complete coefficient files** | [Decomposition directory](RESULTS.md): 438 primary + 61 variants | The same command rejects missing, additional, or duplicate filenames |
| **Every decomposition is a matrix multiplication identity** | [Complete coefficient arrays](RESULTS.md) and [proof criterion](PROOF.md) | `python3 reproduce_world_records.py --all --jobs 2` checks all coefficients, with exact arithmetic bounds and per-file hashes |
| **209 formats admit a ternary improvement** | 148 primary `ZT` records + 61 additional `ZT` variants | Preflight classifies actual coefficients and compares them with manifest labels |
| **9,481 products saved across 438 formats** | Sum of `sota_rank - new_rank` in the [manifest](../all_438_certified_manifest.json) | Inventory validation checks the constituent ranks and differences; this is a sum over distinct multiplication problems |
| **517 improved catalog entries; 10,502 cumulative products saved** | [Updated table](../catalog/improved_ranks.json), [closure constructor](../verify_catalog.py) | Reproduction recalculates the table from the baseline + 438 explicit ranks, checks every resulting entry, and checks closure |
| **17,033,363,120 scalar equations across 499 files** | Sum of $(mnp)^2$ for every primary and extra variant | Full native verification reports the equation count for each checked decomposition |
| **15,869,717,677 scalar equations across 438 primary files** | Sum of `brent_equations_checked` in the manifest | This total excludes the 61 additional ternary variants |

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
