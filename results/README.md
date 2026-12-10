# Complete verification results

The [full output](full-499-output.txt) records **499/499 decompositions** passing with zero residual, covering **438 formats and 17,033,363,120 scalar equations**.

The run independently checked the 840-product formula using Python Fraction and reproduced the 517-entry catalog improvement through constructive closure. It completed with exit code **0** in **151.442 seconds** with two workers. Timing depends on the host.

```bash
python3 reproduce_world_records.py --all --jobs 2
```

The [run data](full-499-run.json) records source and input hashes, command, elapsed time, UTC completion time and output hash. The [manifest](../all_438_certified_manifest.json) binds each result to its coefficient file.

## Additional verification evidence

| Check | Observed result | Evidence |
|---|---|---|
| Baseline provenance | The committed 343,798-byte baseline matches the immutable upstream file byte for byte. Both have SHA-256 `d02947a0312886b82ccd552539a70c2f0354cbe1c6fc5c0e39c38fa6df64e92e`. | [Comparison receipt](upstream-baseline-comparison.json) · [Upstream revision](https://github.com/sedoglavic/fmm_digest/blob/a804c27726cea38dbaf87c7da19c7af16b87b6fc/fmm_sota.json) |
| Input and arithmetic preflight | All 499 decomposition hashes, dimensions, ranks and coefficient domains match the manifest. The largest conservative accumulator bound is 342,270. This preflight can be repeated with `python3 verify_manifest.py`. | [Preflight output](arithmetic-preflight.txt) · [Bound calculation](../verify_manifest.py) |
| Native verifier cross-check | The preceding dense implementation and the current slab implementation agreed on representative ternary, integer and rational decompositions. Both rejected an intentional coefficient error with 18 nonzero residuals. This is a historical comparison of those implementations on four inputs. | [Regression receipt](slab-regression.json) · [Current verifier](../verify_json_exact.cpp) |

## Continuous verification

The public workflow verifies the complete collection and publishes each run's transcript. [Public GitHub Actions runs](https://github.com/ZortexHQ/fast-matrix-multiplication-certificates/actions/workflows/verify.yml)

The following metadata records the earlier runs in the development repository. The source revisions identify the tested snapshots in that repository.

| GitHub run ID | Started (UTC) | Trigger | Tested revision | Conclusion |
|---:|---|---|---|---|
| 47872477155 | 2026-12-07 16:55:50 | Pull request | `0ee2a0dee4dba5e287d03ba48ec3e29fb8b0cbf6` | Success |
| 47873652280 | 2026-12-07 17:01:35 | Push | `bbf166cba41742f22ea3ef01ac4380d9a9f1b2f8` | Success |
| 47884100369 | 2026-12-07 17:53:13 | Pull request | `dc4e13ec917426a0722ef82703a973783bdf34f4` | Success |
| 47885006244 | 2026-12-07 17:57:54 | Push | `025ef9a188cc973218a10a398e806b37b3c810ca` | Success |

[Instructions](../docs/VERIFY.md) · [Identity](../docs/PROOF.md) · [All formats](../docs/RESULTS.md)
