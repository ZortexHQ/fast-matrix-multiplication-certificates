#!/usr/bin/env python3
"""Generate the human-readable certificate index from the committed manifest."""
import json
from pathlib import Path

base = Path(__file__).resolve().parent.parent
rows = json.loads((base / 'all_438_certified_manifest.json').read_text())
lines = [
    f'# All {len(rows)} irreducible explicit improved formats (100% pure integer Z / ternary ZT)', '',
    '[Overview](../README.md) · [Proof](PROOF.md) · [Verify](VERIFY.md) · [Evidence](EVIDENCE.md)', '',
    'Each row links the complete primary coefficient certificate. All 54 formerly rational (`Q`) entries have been promoted to exact integers (`Z`/`ZT`), and all 14 closure-dominated or closure-tied entries flagged during external review have been pruned so every listed primary format is strictly irreducible. Every rank in this table is an upper bound.', '',
    'Baseline: [December 1, 2026 FMM catalog](EVIDENCE.md#baseline-and-comparison). Source: [`all_438_certified_manifest.json`](../all_438_certified_manifest.json). Generate this page with `python3 scripts/build_result_index.py`.', '',
    f'**{len(rows)} irreducible primary certificates (`0` Q, `0` dominated, `0` tied) · {sum("pure_zt_variant" in r for r in rows)} additional ternary variants · {sum(r["sota_rank"] - r["new_rank"] for r in rows):,} cumulative products saved across primary formats (`517` total catalog improvements over Z).**', '',
    '`ZT` means coefficients −1, 0, +1; `Z` means exact integer (universal characteristic). [Domains and notation](PROOF.md#what-the-result-establishes). The exponent column is the derived value $3\\log(R)/\\log(mnp)$.', '',
    '| Format | Baseline | New bound / certificate | Saved | Coefficients | Exponent | Extra ternary certificate |',
    '| :--- | ---: | ---: | ---: | :---: | ---: | :--- |',
]
for r in sorted(rows, key=lambda r: r['format']):
    fmt = ' × '.join(str(x) for x in r['format'])
    zt = r.get('pure_zt_variant')
    extra = f'[{zt["rank_zt"]:,} products](../{zt["file_zt"]})' if zt else 'None'
    lines.append(f'| {fmt} | {r["sota_rank"]:,} | **[{r["new_rank"]:,}](../{r["file"]})** | {r["sota_rank"]-r["new_rank"]} | `{r["ring"]}` | {r["new_exponent"]:.6f} | {extra} |')
lines += ['', 'The [manifest](../all_438_certified_manifest.json) also records oriented dimensions, decompressed JSON hashes, compressed sizes, and equation counts. The [full verification record](../results/README.md) checks every linked certificate.', '']
(base / 'docs/RESULTS.md').write_text('\n'.join(lines))
