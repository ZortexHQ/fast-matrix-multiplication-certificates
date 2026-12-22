# Certified 168-Addition Square `16ALT` Straight-Line Program for `<4,4,4:48>`

This directory provides an explicit unimodular basis modification $T \in GL_{16}(\mathbb{Z})$ ($\det T = \pm 1$, $T \cdot T^{-1} = I_{16}$) of the Dumas-Pernet-Sedoglavic (`arXiv:2609.12027v2`) square `16ALT` factorization for $4 \times 4$ matrix multiplication in 48 products (`<4,4,4:48>`), reducing the `16ALT` straight-line program cost by **1 addition (`169 -> 168` pure additions, zero scalar multiplications, zero negations)**:

- `4x4x4_48_202-16ALT_L.slp` / `.sms`: `44` additions (`48 x 16`)
- `4x4x4_48_202-16ALT_R.slp` / `.sms`: `44` additions (`48 x 16`)
- `4x4x4_48_202-16ALT_P.slp` / `.sms`: **`80` additions** (`16 x 48`, reduced from `81` via Tellegen transposition of a 48-gate `P^T` DAG)
- **Square `16ALT` core total:** `44 + 44 + 80 = 168` additions (asymptotic leading constant $1 + 168/32 = 6.25$, down from $6.28125$), paired with `4x4x4_48_202-16CoB_{L,R,P}.sms` (`11 + 11 + 12 = 34` CoB ops, `202` total with CoB).

## Verify Directly with `PLinOpt`

```bash
./bin/SLPchecker -M 4x4x4_48_202-16ALT_L.sms 4x4x4_48_202-16ALT_L.slp
./bin/SLPchecker -M 4x4x4_48_202-16ALT_R.sms 4x4x4_48_202-16ALT_R.slp
./bin/SLPchecker -M 4x4x4_48_202-16ALT_P.sms 4x4x4_48_202-16ALT_P.slp
./bin/MMchecker 4x4x4_48_202-16ALT_L.sms 4x4x4_48_202-16ALT_R.sms 4x4x4_48_202-16ALT_P.sms \
  4x4x4_48_202-16CoB_L.sms 4x4x4_48_202-16CoB_R.sms 4x4x4_48_202-16CoB_P.sms
```

All `4,096` exact scalar Brent equations hold with zero residual (`err = 0`).
