# Sources and attribution

The exact tensor decompositions and accompanying verification are supplied by **ZortexHQ**. Author information and the mathematical development are given in the [paper](https://zortex.me/journal/matrix-multiplication-with-certificates).

## Reference catalog

The bundled `fmm_sota.json` is the unmodified file at [`sedoglavic/fmm_digest`, commit `a804c27726cea38dbaf87c7da19c7af16b87b6fc`](https://github.com/sedoglavic/fmm_digest/blob/a804c27726cea38dbaf87c7da19c7af16b87b6fc/fmm_sota.json). It retains its source, contributor and timestamp fields:

- Source: <https://fmm.univ-lille.fr/>
- Contributor: <https://orcid.org/0000-0003-3225-8631>
- Timestamp: `2026-12-01T10:17:32`
- Size: 343,798 bytes
- SHA-256: `d02947a0312886b82ccd552539a70c2f0354cbe1c6fc5c0e39c38fa6df64e92e`

The baseline contains 5,456 unordered formats with dimensions between 2 and 32. Verification checks this exact hash before comparing any improvement. The improved table retains the baseline digest in `previous_hash`.

## Decompositions and checks

Each decomposition contains every row of its three coefficient arrays. The [manifest](all_438_certified_manifest.json) records each decompressed JSON SHA-256. The readable formulas are generated directly from those arrays.

The Python verifier uses arbitrary-precision fractions. The native verifier uses denominator-cleared integers after validating conservative arithmetic bounds. Catalog validation applies restriction, direct sums and Kronecker products to the supplied ranks. The coefficients themselves are the proof objects.
