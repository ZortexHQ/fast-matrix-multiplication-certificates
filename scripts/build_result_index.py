#!/usr/bin/env python3
"""Generate the human-readable certificate index from the committed manifest."""
import json
from pathlib import Path

base = Path(__file__).resolve().parent.parent
rows = json.loads((base / 'all_438_certified_manifest.json').read_text())
lines = [
    '# All 438 explicit improved formats', '',
    '[Overview](../README.md) · [Proof](PROOF.md) · [Verify](VERIFY.md) · [Evidence](EVIDENCE.md)', '',
    'Each row links the complete primary coefficient certificate. The last column links an additional ternary variant when the best primary certificate uses other coefficients. Every rank in this table is an upper bound.', '',
    'Baseline: [December 1, 2026 FMM catalog](EVIDENCE.md#baseline-and-comparison). Source: [`all_438_certified_manifest.json`](../all_438_certified_manifest.json). Generate this page with `python3 scripts/build_result_index.py`.', '',
    f'**{len(rows)} primary certificates · {sum("pure_zt_variant" in r for r in rows)} additional variants · {sum(r["sota_rank"] - r["new_rank"] for r in rows):,} cumulative products saved.**', '',
    '`ZT` means coefficients −1, 0, +1; `Z` means integer; `Q` means rational. [Domains and notation](PROOF.md#what-the-result-establishes). The exponent column is the derived value $3\\log(R)/\\log(mnp)$.', '',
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
