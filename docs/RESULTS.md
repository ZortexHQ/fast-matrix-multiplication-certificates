# All 438 explicit improved formats

[Overview](../README.md) · [Proof](PROOF.md) · [Verify](VERIFY.md) · [Evidence](EVIDENCE.md)

Each row links the complete primary exact tensor decomposition. The last column links an additional ternary variant when the best primary decomposition uses other coefficients. Every rank in this table is an upper bound.

Baseline: [December 1, 2026 FMM catalog](EVIDENCE.md#baseline-and-comparison). Source: [`all_438_certified_manifest.json`](../all_438_certified_manifest.json). Generate this page with `python3 scripts/build_result_index.py`.

**438 primary decompositions · 61 additional variants · 9,481 cumulative products saved.**

`ZT` means coefficients −1, 0, +1; `Z` means integer; `Q` means rational. [Domains and notation](PROOF.md#what-the-result-establishes). The exponent column is the derived value $3\log(R)/\log(mnp)$.

| Format | Baseline | New bound / decomposition | Saved | Coefficients | Exponent | Extra ternary decomposition |
| :--- | ---: | ---: | ---: | :---: | ---: | :--- |
| 3 × 20 × 26 | 1,152 | **[1,151](../schemes_all_438/RECORD_3x20x26_m1151_Z.json.gz)** | 1 | `Z` | 2.875937 | None |
| 3 × 21 × 23 | 1,077 | **[1,076](../schemes_all_438/RECORD_3x21x23_m1076_Z.json.gz)** | 1 | `Z` | 2.877330 | None |
| 3 × 21 × 24 | 1,120 | **[1,112](../schemes_all_438/RECORD_3x21x24_m1112_Z.json.gz)** | 8 | `Z` | 2.874089 | [1,116 products](../schemes_all_438/RECORD_3x21x24_m1116_ZT.json.gz) |
| 3 × 21 × 28 | 1,304 | **[1,302](../schemes_all_438/RECORD_3x21x28_m1302_Q.json.gz)** | 2 | `Q` | 2.878126 | None |
| 3 × 21 × 29 | 1,356 | **[1,349](../schemes_all_438/RECORD_3x21x29_m1349_Z.json.gz)** | 7 | `Z` | 2.878844 | None |
| 3 × 21 × 31 | 1,447 | **[1,445](../schemes_all_438/RECORD_3x21x31_m1445_Z.json.gz)** | 2 | `Z` | 2.880724 | None |
| 3 × 21 × 32 | 1,493 | **[1,488](../schemes_all_438/RECORD_3x21x32_m1488_Z.json.gz)** | 5 | `Z` | 2.880265 | None |
| 3 × 24 × 25 | 1,322 | **[1,320](../schemes_all_438/RECORD_3x24x25_m1320_Q.json.gz)** | 2 | `Q` | 2.875864 | None |
| 3 × 25 × 31 | 1,689 | **[1,686](../schemes_all_438/RECORD_3x25x31_m1686_ZT.json.gz)** | 3 | `ZT` | 2.875626 | None |
| 3 × 26 × 26 | 1,500 | **[1,498](../schemes_all_438/RECORD_3x26x26_m1498_Z.json.gz)** | 2 | `Z` | 2.880659 | [1,499 products](../schemes_all_438/RECORD_3x26x26_m1499_ZT.json.gz) |
| 3 × 26 × 29 | 1,666 | **[1,657](../schemes_all_438/RECORD_3x26x29_m1657_Z.json.gz)** | 9 | `Z` | 2.879114 | [1,661 products](../schemes_all_438/RECORD_3x26x29_m1661_ZT.json.gz) |
| 3 × 26 × 31 | 1,774 | **[1,766](../schemes_all_438/RECORD_3x26x31_m1766_Z.json.gz)** | 8 | `Z` | 2.879000 | [1,768 products](../schemes_all_438/RECORD_3x26x31_m1768_ZT.json.gz) |
| 3 × 29 × 30 | 1,889 | **[1,881](../schemes_all_438/RECORD_3x29x30_m1881_ZT.json.gz)** | 8 | `ZT` | 2.875095 | None |
| 3 × 29 × 31 | 1,968 | **[1,957](../schemes_all_438/RECORD_3x29x31_m1957_Z.json.gz)** | 11 | `Z` | 2.878203 | [1,962 products](../schemes_all_438/RECORD_3x29x31_m1962_ZT.json.gz) |
| 3 × 29 × 32 | 2,032 | **[2,026](../schemes_all_438/RECORD_3x29x32_m2026_ZT.json.gz)** | 6 | `ZT` | 2.879788 | None |
| 3 × 30 × 31 | 2,010 | **[1,997](../schemes_all_438/RECORD_3x30x31_m1997_Z.json.gz)** | 13 | `Z` | 2.873555 | [2,003 products](../schemes_all_438/RECORD_3x30x31_m2003_ZT.json.gz) |
| 3 × 31 × 31 | 2,103 | **[2,085](../schemes_all_438/RECORD_3x31x31_m2085_Q.json.gz)** | 18 | `Q` | 2.877967 | [2,096 products](../schemes_all_438/RECORD_3x31x31_m2096_ZT.json.gz) |
| 3 × 31 × 32 | 2,165 | **[2,153](../schemes_all_438/RECORD_3x31x32_m2153_Z.json.gz)** | 12 | `Z` | 2.878581 | [2,157 products](../schemes_all_438/RECORD_3x31x32_m2157_ZT.json.gz) |
| 4 × 12 × 26 | 841 | **[840](../schemes_all_438/RECORD_4x12x26_m840_ZT.json.gz)** | 1 | `ZT` | 2.833408 | None |
| 4 × 12 × 28 | 900 | **[895](../schemes_all_438/RECORD_4x12x28_m895_ZT.json.gz)** | 5 | `ZT` | 2.830671 | None |
| 4 × 12 × 29 | 932 | **[930](../schemes_all_438/RECORD_4x12x29_m930_ZT.json.gz)** | 2 | `ZT` | 2.832847 | None |
| 4 × 15 × 31 | 1,225 | **[1,223](../schemes_all_438/RECORD_4x15x31_m1223_Z.json.gz)** | 2 | `Z` | 2.832923 | None |
| 4 × 17 × 31 | 1,401 | **[1,388](../schemes_all_438/RECORD_4x17x31_m1388_Z.json.gz)** | 13 | `Z` | 2.836202 | None |
| 4 × 17 × 32 | 1,446 | **[1,422](../schemes_all_438/RECORD_4x17x32_m1422_Z.json.gz)** | 24 | `Z` | 2.833932 | [1,438 products](../schemes_all_438/RECORD_4x17x32_m1438_ZT.json.gz) |
| 4 × 18 × 26 | 1,230 | **[1,229](../schemes_all_438/RECORD_4x18x26_m1229_Z.json.gz)** | 1 | `Z` | 2.832454 | None |
| 4 × 18 × 27 | 1,280 | **[1,274](../schemes_all_438/RECORD_4x18x27_m1274_Z.json.gz)** | 6 | `Z` | 2.832584 | None |
| 4 × 18 × 31 | 1,464 | **[1,460](../schemes_all_438/RECORD_4x18x31_m1460_Q.json.gz)** | 4 | `Q` | 2.834854 | None |
| 4 × 19 × 26 | 1,303 | **[1,296](../schemes_all_438/RECORD_4x19x26_m1296_Z.json.gz)** | 7 | `Z` | 2.833258 | None |
| 4 × 19 × 27 | 1,353 | **[1,342](../schemes_all_438/RECORD_4x19x27_m1342_Z.json.gz)** | 11 | `Z` | 2.832957 | None |
| 4 × 19 × 29 | 1,456 | **[1,440](../schemes_all_438/RECORD_4x19x29_m1440_Z.json.gz)** | 16 | `Z` | 2.834127 | None |
| 4 × 19 × 31 | 1,551 | **[1,540](../schemes_all_438/RECORD_4x19x31_m1540_Z.json.gz)** | 11 | `Z` | 2.835725 | None |
| 4 × 20 × 22 | 1,152 | **[1,144](../schemes_all_438/RECORD_4x20x22_m1144_ZT.json.gz)** | 8 | `ZT` | 2.827066 | None |
| 4 × 20 × 26 | 1,349 | **[1,342](../schemes_all_438/RECORD_4x20x26_m1342_Z.json.gz)** | 7 | `Z` | 2.827932 | None |
| 4 × 20 × 27 | 1,398 | **[1,390](../schemes_all_438/RECORD_4x20x27_m1390_Z.json.gz)** | 8 | `Z` | 2.827763 | None |
| 4 × 21 × 22 | 1,212 | **[1,209](../schemes_all_438/RECORD_4x21x22_m1209_Z.json.gz)** | 3 | `Z` | 2.830769 | None |
| 4 × 21 × 23 | 1,256 | **[1,255](../schemes_all_438/RECORD_4x21x23_m1255_Z.json.gz)** | 1 | `Z` | 2.828944 | None |
| 4 × 21 × 26 | 1,428 | **[1,422](../schemes_all_438/RECORD_4x21x26_m1422_Q.json.gz)** | 6 | `Q` | 2.832580 | None |
| 4 × 21 × 27 | 1,480 | **[1,474](../schemes_all_438/RECORD_4x21x27_m1474_Q.json.gz)** | 6 | `Q` | 2.832689 | None |
| 4 × 21 × 29 | 1,592 | **[1,584](../schemes_all_438/RECORD_4x21x29_m1584_Q.json.gz)** | 8 | `Q` | 2.834420 | None |
| 4 × 21 × 31 | 1,707 | **[1,692](../schemes_all_438/RECORD_4x21x31_m1692_Q.json.gz)** | 15 | `Q` | 2.835544 | [1,698 products](../schemes_all_438/RECORD_4x21x31_m1698_ZT.json.gz) |
| 4 × 21 × 32 | 1,751 | **[1,734](../schemes_all_438/RECORD_4x21x32_m1734_Z.json.gz)** | 17 | `Z` | 2.833459 | None |
| 4 × 22 × 22 | 1,268 | **[1,266](../schemes_all_438/RECORD_4x22x22_m1266_Z.json.gz)** | 2 | `Z` | 2.831630 | None |
| 4 × 22 × 26 | 1,497 | **[1,493](../schemes_all_438/RECORD_4x22x26_m1493_Q.json.gz)** | 4 | `Q` | 2.834441 | None |
| 4 × 22 × 27 | 1,556 | **[1,549](../schemes_all_438/RECORD_4x22x27_m1549_Q.json.gz)** | 7 | `Q` | 2.834890 | None |
| 4 × 22 × 28 | 1,605 | **[1,595](../schemes_all_438/RECORD_4x22x28_m1595_Q.json.gz)** | 10 | `Q` | 2.832930 | None |
| 4 × 22 × 31 | 1,782 | **[1,775](../schemes_all_438/RECORD_4x22x31_m1775_Q.json.gz)** | 7 | `Q` | 2.837030 | None |
| 4 × 22 × 32 | 1,827 | **[1,818](../schemes_all_438/RECORD_4x22x32_m1818_Z.json.gz)** | 9 | `Z` | 2.834731 | None |
| 4 × 23 × 26 | 1,558 | **[1,555](../schemes_all_438/RECORD_4x23x26_m1555_Q.json.gz)** | 3 | `Q` | 2.833935 | None |
| 4 × 23 × 27 | 1,620 | **[1,613](../schemes_all_438/RECORD_4x23x27_m1613_Q.json.gz)** | 7 | `Q` | 2.834307 | None |
| 4 × 23 × 29 | 1,738 | **[1,731](../schemes_all_438/RECORD_4x23x29_m1731_Q.json.gz)** | 7 | `Q` | 2.835483 | [1,736 products](../schemes_all_438/RECORD_4x23x29_m1736_ZT.json.gz) |
| 4 × 23 × 31 | 1,863 | **[1,846](../schemes_all_438/RECORD_4x23x31_m1846_Q.json.gz)** | 17 | `Q` | 2.835968 | [1,848 products](../schemes_all_438/RECORD_4x23x31_m1848_ZT.json.gz) |
| 4 × 25 × 31 | 1,979 | **[1,950](../schemes_all_438/RECORD_4x25x31_m1950_ZT.json.gz)** | 29 | `ZT` | 2.827007 | None |
| 4 × 26 × 26 | 1,765 | **[1,744](../schemes_all_438/RECORD_4x26x26_m1744_Z.json.gz)** | 21 | `Z` | 2.833514 | [1,746 products](../schemes_all_438/RECORD_4x26x26_m1746_ZT.json.gz) |
| 4 × 26 × 27 | 1,828 | **[1,811](../schemes_all_438/RECORD_4x26x27_m1811_Z.json.gz)** | 17 | `Z` | 2.834289 | [1,815 products](../schemes_all_438/RECORD_4x26x27_m1815_ZT.json.gz) |
| 4 × 26 × 28 | 1,868 | **[1,866](../schemes_all_438/RECORD_4x26x28_m1866_Q.json.gz)** | 2 | `Q` | 2.832619 | None |
| 4 × 26 × 29 | 1,941 | **[1,924](../schemes_all_438/RECORD_4x26x29_m1924_Z.json.gz)** | 17 | `Z` | 2.831674 | [1,929 products](../schemes_all_438/RECORD_4x26x29_m1929_ZT.json.gz) |
| 4 × 26 × 30 | 1,970 | **[1,964](../schemes_all_438/RECORD_4x26x30_m1964_ZT.json.gz)** | 6 | `ZT` | 2.827415 | None |
| 4 × 26 × 31 | 2,074 | **[2,040](../schemes_all_438/RECORD_4x26x31_m2040_Z.json.gz)** | 34 | `Z` | 2.830038 | [2,043 products](../schemes_all_438/RECORD_4x26x31_m2043_ZT.json.gz) |
| 4 × 26 × 32 | 2,134 | **[2,109](../schemes_all_438/RECORD_4x26x32_m2109_Z.json.gz)** | 25 | `Z` | 2.831264 | [2,115 products](../schemes_all_438/RECORD_4x26x32_m2115_ZT.json.gz) |
| 4 × 27 × 27 | 1,890 | **[1,876](../schemes_all_438/RECORD_4x27x27_m1876_Q.json.gz)** | 14 | `Q` | 2.834142 | None |
| 4 × 27 × 29 | 2,018 | **[2,003](../schemes_all_438/RECORD_4x27x29_m2003_Z.json.gz)** | 15 | `Z` | 2.833395 | [2,017 products](../schemes_all_438/RECORD_4x27x29_m2017_ZT.json.gz) |
| 4 × 27 × 30 | 2,060 | **[2,048](../schemes_all_438/RECORD_4x27x30_m2048_ZT.json.gz)** | 12 | `ZT` | 2.829757 | None |
| 4 × 27 × 31 | 2,165 | **[2,126](../schemes_all_438/RECORD_4x27x31_m2126_Z.json.gz)** | 39 | `Z` | 2.832141 | [2,130 products](../schemes_all_438/RECORD_4x27x31_m2130_ZT.json.gz) |
| 4 × 28 × 29 | 2,068 | **[2,065](../schemes_all_438/RECORD_4x28x29_m2065_ZT.json.gz)** | 3 | `ZT` | 2.831961 | None |
| 4 × 28 × 30 | 2,109 | **[2,105](../schemes_all_438/RECORD_4x28x30_m2105_ZT.json.gz)** | 4 | `ZT` | 2.827225 | None |
| 4 × 28 × 31 | 2,221 | **[2,193](../schemes_all_438/RECORD_4x28x31_m2193_Z.json.gz)** | 28 | `Z` | 2.830925 | [2,199 products](../schemes_all_438/RECORD_4x28x31_m2199_ZT.json.gz) |
| 4 × 28 × 32 | 2,287 | **[2,278](../schemes_all_438/RECORD_4x28x32_m2278_Z.json.gz)** | 9 | `Z` | 2.833882 | [2,280 products](../schemes_all_438/RECORD_4x28x32_m2280_ZT.json.gz) |
| 4 × 29 × 29 | 2,134 | **[2,127](../schemes_all_438/RECORD_4x29x29_m2127_ZT.json.gz)** | 7 | `ZT` | 2.830652 | None |
| 4 × 29 × 30 | 2,186 | **[2,167](../schemes_all_438/RECORD_4x29x30_m2167_ZT.json.gz)** | 19 | `ZT` | 2.825738 | None |
| 4 × 29 × 31 | 2,302 | **[2,253](../schemes_all_438/RECORD_4x29x31_m2253_Z.json.gz)** | 49 | `Z` | 2.828682 | [2,261 products](../schemes_all_438/RECORD_4x29x31_m2261_ZT.json.gz) |
| 4 × 29 × 32 | 2,370 | **[2,334](../schemes_all_438/RECORD_4x29x32_m2334_Z.json.gz)** | 36 | `Z` | 2.830648 | [2,347 products](../schemes_all_438/RECORD_4x29x32_m2347_ZT.json.gz) |
| 4 × 30 × 31 | 2,329 | **[2,299](../schemes_all_438/RECORD_4x30x31_m2299_Z.json.gz)** | 30 | `Z` | 2.824393 | [2,309 products](../schemes_all_438/RECORD_4x30x31_m2309_ZT.json.gz) |
| 4 × 30 × 32 | 2,391 | **[2,380](../schemes_all_438/RECORD_4x30x32_m2380_Z.json.gz)** | 11 | `Z` | 2.826115 | None |
| 4 × 31 × 31 | 2,453 | **[2,401](../schemes_all_438/RECORD_4x31x31_m2401_Q.json.gz)** | 52 | `Q` | 2.828951 | [2,429 products](../schemes_all_438/RECORD_4x31x31_m2429_ZT.json.gz) |
| 4 × 31 × 32 | 2,519 | **[2,488](../schemes_all_438/RECORD_4x31x32_m2488_Q.json.gz)** | 31 | `Q` | 2.830999 | [2,507 products](../schemes_all_438/RECORD_4x31x32_m2507_ZT.json.gz) |
| 4 × 32 × 32 | 2,595 | **[2,584](../schemes_all_438/RECORD_4x32x32_m2584_Z.json.gz)** | 11 | `Z` | 2.833848 | None |
| 5 × 14 × 28 | 1,325 | **[1,324](../schemes_all_438/RECORD_5x14x28_m1324_Z.json.gz)** | 1 | `Z` | 2.844756 | None |
| 5 × 16 × 26 | 1,380 | **[1,376](../schemes_all_438/RECORD_5x16x26_m1376_Z.json.gz)** | 4 | `Z` | 2.837756 | None |
| 5 × 16 × 31 | 1,638 | **[1,636](../schemes_all_438/RECORD_5x16x31_m1636_Z.json.gz)** | 2 | `Z` | 2.840326 | None |
| 5 × 17 × 23 | 1,308 | **[1,304](../schemes_all_438/RECORD_5x17x23_m1304_Z.json.gz)** | 4 | `Z` | 2.839689 | None |
| 5 × 17 × 24 | 1,348 | **[1,342](../schemes_all_438/RECORD_5x17x24_m1342_Z.json.gz)** | 6 | `Z` | 2.835138 | None |
| 5 × 17 × 25 | 1,423 | **[1,409](../schemes_all_438/RECORD_5x17x25_m1409_Z.json.gz)** | 14 | `Z` | 2.839108 | None |
| 5 × 17 × 26 | 1,481 | **[1,470](../schemes_all_438/RECORD_5x17x26_m1470_Z.json.gz)** | 11 | `Z` | 2.841160 | None |
| 5 × 17 × 27 | 1,528 | **[1,525](../schemes_all_438/RECORD_5x17x27_m1525_Z.json.gz)** | 3 | `Z` | 2.841543 | None |
| 5 × 17 × 28 | 1,591 | **[1,574](../schemes_all_438/RECORD_5x17x28_m1574_Z.json.gz)** | 17 | `Z` | 2.840455 | None |
| 5 × 17 × 29 | 1,645 | **[1,638](../schemes_all_438/RECORD_5x17x29_m1638_Z.json.gz)** | 7 | `Z` | 2.843002 | None |
| 5 × 17 × 31 | 1,761 | **[1,748](../schemes_all_438/RECORD_5x17x31_m1748_Z.json.gz)** | 13 | `Z` | 2.843686 | None |
| 5 × 17 × 32 | 1,819 | **[1,794](../schemes_all_438/RECORD_5x17x32_m1794_Z.json.gz)** | 25 | `Z` | 2.842123 | None |
| 5 × 19 × 23 | 1,458 | **[1,450](../schemes_all_438/RECORD_5x19x23_m1450_Z.json.gz)** | 8 | `Z` | 2.840019 | None |
| 5 × 19 × 25 | 1,583 | **[1,567](../schemes_all_438/RECORD_5x19x25_m1567_Z.json.gz)** | 16 | `Z` | 2.839503 | None |
| 5 × 19 × 26 | 1,643 | **[1,634](../schemes_all_438/RECORD_5x19x26_m1634_Z.json.gz)** | 9 | `Z` | 2.841325 | None |
| 5 × 19 × 27 | 1,698 | **[1,693](../schemes_all_438/RECORD_5x19x27_m1693_Z.json.gz)** | 5 | `Z` | 2.841221 | None |
| 5 × 19 × 29 | 1,825 | **[1,816](../schemes_all_438/RECORD_5x19x29_m1816_Z.json.gz)** | 9 | `Z` | 2.842152 | None |
| 5 × 19 × 30 | 1,877 | **[1,866](../schemes_all_438/RECORD_5x19x30_m1866_ZT.json.gz)** | 11 | `ZT` | 2.840282 | None |
| 5 × 19 × 31 | 1,955 | **[1,940](../schemes_all_438/RECORD_5x19x31_m1940_Z.json.gz)** | 15 | `Z` | 2.843229 | [1,950 products](../schemes_all_438/RECORD_5x19x31_m1950_ZT.json.gz) |
| 5 × 20 × 21 | 1,394 | **[1,388](../schemes_all_438/RECORD_5x20x21_m1388_Z.json.gz)** | 6 | `Z` | 2.837612 | None |
| 5 × 20 × 25 | 1,655 | **[1,634](../schemes_all_438/RECORD_5x20x25_m1634_Z.json.gz)** | 21 | `Z` | 2.836941 | None |
| 5 × 20 × 26 | 1,715 | **[1,702](../schemes_all_438/RECORD_5x20x26_m1702_Z.json.gz)** | 13 | `Z` | 2.838347 | None |
| 5 × 20 × 27 | 1,776 | **[1,762](../schemes_all_438/RECORD_5x20x27_m1762_Z.json.gz)** | 14 | `Z` | 2.837944 | None |
| 5 × 20 × 29 | 1,893 | **[1,890](../schemes_all_438/RECORD_5x20x29_m1890_Z.json.gz)** | 3 | `Z` | 2.838895 | None |
| 5 × 20 × 31 | 2,032 | **[2,015](../schemes_all_438/RECORD_5x20x31_m2015_Z.json.gz)** | 17 | `Z` | 2.839243 | [2,025 products](../schemes_all_438/RECORD_5x20x31_m2025_ZT.json.gz) |
| 5 × 21 × 25 | 1,737 | **[1,734](../schemes_all_438/RECORD_5x21x25_m1734_Q.json.gz)** | 3 | `Q` | 2.841995 | None |
| 5 × 21 × 28 | 1,940 | **[1,926](../schemes_all_438/RECORD_5x21x28_m1926_Q.json.gz)** | 14 | `Q` | 2.841114 | None |
| 5 × 21 × 29 | 2,014 | **[2,000](../schemes_all_438/RECORD_5x21x29_m2000_Z.json.gz)** | 14 | `Z` | 2.842785 | None |
| 5 × 21 × 30 | 2,070 | **[2,045](../schemes_all_438/RECORD_5x21x30_m2045_Z.json.gz)** | 25 | `Z` | 2.839108 | [2,065 products](../schemes_all_438/RECORD_5x21x30_m2065_ZT.json.gz) |
| 5 × 21 × 31 | 2,154 | **[2,128](../schemes_all_438/RECORD_5x21x31_m2128_Z.json.gz)** | 26 | `Z` | 2.842354 | None |
| 5 × 21 × 32 | 2,216 | **[2,190](../schemes_all_438/RECORD_5x21x32_m2190_Z.json.gz)** | 26 | `Z` | 2.841851 | None |
| 5 × 22 × 30 | 2,170 | **[2,140](../schemes_all_438/RECORD_5x22x30_m2140_ZT.json.gz)** | 30 | `ZT` | 2.839620 | None |
| 5 × 22 × 31 | 2,267 | **[2,237](../schemes_all_438/RECORD_5x22x31_m2237_Z.json.gz)** | 30 | `Z` | 2.844522 | [2,249 products](../schemes_all_438/RECORD_5x22x31_m2249_ZT.json.gz) |
| 5 × 22 × 32 | 2,314 | **[2,298](../schemes_all_438/RECORD_5x22x32_m2298_Z.json.gz)** | 16 | `Z` | 2.843347 | None |
| 5 × 23 × 30 | 2,262 | **[2,226](../schemes_all_438/RECORD_5x23x30_m2226_ZT.json.gz)** | 36 | `ZT` | 2.838635 | None |
| 5 × 23 × 31 | 2,352 | **[2,329](../schemes_all_438/RECORD_5x23x31_m2329_Z.json.gz)** | 23 | `Z` | 2.843845 | [2,341 products](../schemes_all_438/RECORD_5x23x31_m2341_ZT.json.gz) |
| 5 × 24 × 29 | 2,248 | **[2,244](../schemes_all_438/RECORD_5x24x29_m2244_ZT.json.gz)** | 4 | `ZT` | 2.838584 | None |
| 5 × 24 × 30 | 2,320 | **[2,283](../schemes_all_438/RECORD_5x24x30_m2283_ZT.json.gz)** | 37 | `ZT` | 2.833144 | None |
| 5 × 24 × 31 | 2,424 | **[2,387](../schemes_all_438/RECORD_5x24x31_m2387_Z.json.gz)** | 37 | `Z` | 2.838100 | [2,403 products](../schemes_all_438/RECORD_5x24x31_m2403_ZT.json.gz) |
| 5 × 24 × 32 | 2,478 | **[2,469](../schemes_all_438/RECORD_5x24x32_m2469_ZT.json.gz)** | 9 | `ZT` | 2.839459 | None |
| 5 × 25 × 28 | 2,285 | **[2,284](../schemes_all_438/RECORD_5x25x28_m2284_Z.json.gz)** | 1 | `Z` | 2.843085 | None |
| 5 × 25 × 29 | 2,361 | **[2,348](../schemes_all_438/RECORD_5x25x29_m2348_Z.json.gz)** | 13 | `Z` | 2.841028 | None |
| 5 × 25 × 30 | 2,405 | **[2,397](../schemes_all_438/RECORD_5x25x30_m2397_Z.json.gz)** | 8 | `Z` | 2.836854 | None |
| 5 × 25 × 31 | 2,530 | **[2,500](../schemes_all_438/RECORD_5x25x31_m2500_Z.json.gz)** | 30 | `Z` | 2.840872 | None |
| 5 × 25 × 32 | 2,601 | **[2,588](../schemes_all_438/RECORD_5x25x32_m2588_Z.json.gz)** | 13 | `Z` | 2.842510 | None |
| 5 × 26 × 26 | 2,232 | **[2,227](../schemes_all_438/RECORD_5x26x26_m2227_Z.json.gz)** | 5 | `Z` | 2.845961 | None |
| 5 × 26 × 27 | 2,322 | **[2,318](../schemes_all_438/RECORD_5x26x27_m2318_Z.json.gz)** | 4 | `Z` | 2.847522 | None |
| 5 × 26 × 29 | 2,476 | **[2,461](../schemes_all_438/RECORD_5x26x29_m2461_Z.json.gz)** | 15 | `Z` | 2.844621 | [2,472 products](../schemes_all_438/RECORD_5x26x29_m2472_ZT.json.gz) |
| 5 × 26 × 30 | 2,555 | **[2,509](../schemes_all_438/RECORD_5x26x30_m2509_Z.json.gz)** | 46 | `Z` | 2.839966 | [2,518 products](../schemes_all_438/RECORD_5x26x30_m2518_ZT.json.gz) |
| 5 × 26 × 31 | 2,667 | **[2,624](../schemes_all_438/RECORD_5x26x31_m2624_Q.json.gz)** | 43 | `Q` | 2.844944 | [2,648 products](../schemes_all_438/RECORD_5x26x31_m2648_ZT.json.gz) |
| 5 × 26 × 32 | 2,727 | **[2,708](../schemes_all_438/RECORD_5x26x32_m2708_Z.json.gz)** | 19 | `Z` | 2.845449 | [2,722 products](../schemes_all_438/RECORD_5x26x32_m2722_ZT.json.gz) |
| 5 × 27 × 27 | 2,403 | **[2,398](../schemes_all_438/RECORD_5x27x27_m2398_Q.json.gz)** | 5 | `Q` | 2.846830 | None |
| 5 × 27 × 30 | 2,630 | **[2,613](../schemes_all_438/RECORD_5x27x30_m2613_Z.json.gz)** | 17 | `Z` | 2.841731 | [2,629 products](../schemes_all_438/RECORD_5x27x30_m2629_ZT.json.gz) |
| 5 × 27 × 31 | 2,761 | **[2,726](../schemes_all_438/RECORD_5x27x31_m2726_Z.json.gz)** | 35 | `Z` | 2.845788 | [2,760 products](../schemes_all_438/RECORD_5x27x31_m2760_ZT.json.gz) |
| 5 × 28 × 29 | 2,648 | **[2,644](../schemes_all_438/RECORD_5x28x29_m2644_Z.json.gz)** | 4 | `Z` | 2.845146 | None |
| 5 × 28 × 30 | 2,721 | **[2,670](../schemes_all_438/RECORD_5x28x30_m2670_Q.json.gz)** | 51 | `Q` | 2.837104 | None |
| 5 × 28 × 31 | 2,824 | **[2,799](../schemes_all_438/RECORD_5x28x31_m2799_Z.json.gz)** | 25 | `Z` | 2.842897 | None |
| 5 × 28 × 32 | 2,896 | **[2,890](../schemes_all_438/RECORD_5x28x32_m2890_Q.json.gz)** | 6 | `Q` | 2.843578 | None |
| 5 × 29 × 29 | 2,739 | **[2,722](../schemes_all_438/RECORD_5x29x29_m2722_Z.json.gz)** | 17 | `Z` | 2.843634 | None |
| 5 × 29 × 31 | 2,916 | **[2,895](../schemes_all_438/RECORD_5x29x31_m2895_Z.json.gz)** | 21 | `Z` | 2.843064 | None |
| 5 × 30 × 31 | 2,989 | **[2,959](../schemes_all_438/RECORD_5x30x31_m2959_Z.json.gz)** | 30 | `Z` | 2.839419 | None |
| 5 × 30 × 32 | 3,074 | **[3,057](../schemes_all_438/RECORD_5x30x32_m3057_Z.json.gz)** | 17 | `Z` | 2.840315 | None |
| 5 × 31 × 31 | 3,144 | **[3,090](../schemes_all_438/RECORD_5x31x31_m3090_Q.json.gz)** | 54 | `Q` | 2.843766 | None |
| 5 × 31 × 32 | 3,232 | **[3,202](../schemes_all_438/RECORD_5x31x32_m3202_Z.json.gz)** | 30 | `Z` | 2.845709 | None |
| 5 × 32 × 32 | 3,320 | **[3,303](../schemes_all_438/RECORD_5x32x32_m3303_Z.json.gz)** | 17 | `Z` | 2.846039 | None |
| 6 × 16 × 19 | 1,164 | **[1,152](../schemes_all_438/RECORD_6x16x19_m1152_ZT.json.gz)** | 12 | `ZT` | 2.816402 | None |
| 6 × 16 × 25 | 1,498 | **[1,484](../schemes_all_438/RECORD_6x16x25_m1484_Z.json.gz)** | 14 | `Z` | 2.814706 | [1,488 products](../schemes_all_438/RECORD_6x16x25_m1488_ZT.json.gz) |
| 6 × 17 × 22 | 1,428 | **[1,427](../schemes_all_438/RECORD_6x17x22_m1427_Z.json.gz)** | 1 | `Z` | 2.823995 | None |
| 6 × 17 × 23 | 1,480 | **[1,475](../schemes_all_438/RECORD_6x17x23_m1475_Z.json.gz)** | 5 | `Z` | 2.820609 | None |
| 6 × 17 × 25 | 1,604 | **[1,598](../schemes_all_438/RECORD_6x17x25_m1598_Z.json.gz)** | 6 | `Z` | 2.821258 | None |
| 6 × 17 × 28 | 1,796 | **[1,784](../schemes_all_438/RECORD_6x17x28_m1784_Z.json.gz)** | 12 | `Z` | 2.822589 | None |
| 6 × 19 × 20 | 1,448 | **[1,446](../schemes_all_438/RECORD_6x19x20_m1446_ZT.json.gz)** | 2 | `ZT` | 2.823314 | None |
| 6 × 19 × 23 | 1,658 | **[1,651](../schemes_all_438/RECORD_6x19x23_m1651_Z.json.gz)** | 7 | `Z` | 2.823714 | None |
| 6 × 19 × 25 | 1,802 | **[1,784](../schemes_all_438/RECORD_6x19x25_m1784_Z.json.gz)** | 18 | `Z` | 2.823335 | None |
| 6 × 19 × 26 | 1,872 | **[1,860](../schemes_all_438/RECORD_6x19x26_m1860_Z.json.gz)** | 12 | `Z` | 2.825139 | None |
| 6 × 19 × 27 | 1,926 | **[1,925](../schemes_all_438/RECORD_6x19x27_m1925_Z.json.gz)** | 1 | `Z` | 2.824694 | None |
| 6 × 20 × 22 | 1,672 | **[1,654](../schemes_all_438/RECORD_6x20x22_m1654_Z.json.gz)** | 18 | `Z` | 2.821953 | None |
| 6 × 20 × 29 | 2,125 | **[2,118](../schemes_all_438/RECORD_6x20x29_m2118_ZT.json.gz)** | 7 | `ZT` | 2.817324 | None |
| 6 × 20 × 31 | 2,278 | **[2,244](../schemes_all_438/RECORD_6x20x31_m2244_ZT.json.gz)** | 34 | `ZT` | 2.815557 | None |
| 6 × 22 × 26 | 2,150 | **[2,147](../schemes_all_438/RECORD_6x22x26_m2147_ZT.json.gz)** | 3 | `ZT` | 2.827143 | None |
| 6 × 22 × 31 | 2,512 | **[2,493](../schemes_all_438/RECORD_6x22x31_m2493_Z.json.gz)** | 19 | `Z` | 2.821248 | [2,511 products](../schemes_all_438/RECORD_6x22x31_m2511_ZT.json.gz) |
| 6 × 23 × 29 | 2,450 | **[2,436](../schemes_all_438/RECORD_6x23x29_m2436_ZT.json.gz)** | 14 | `ZT` | 2.820447 | None |
| 6 × 23 × 30 | 2,480 | **[2,478](../schemes_all_438/RECORD_6x23x30_m2478_ZT.json.gz)** | 2 | `ZT` | 2.815124 | None |
| 6 × 23 × 31 | 2,616 | **[2,598](../schemes_all_438/RECORD_6x23x31_m2598_Z.json.gz)** | 18 | `Z` | 2.821052 | [2,608 products](../schemes_all_438/RECORD_6x23x31_m2608_ZT.json.gz) |
| 6 × 23 × 32 | 2,695 | **[2,693](../schemes_all_438/RECORD_6x23x32_m2693_Z.json.gz)** | 2 | `Z` | 2.823217 | None |
| 6 × 24 × 31 | 2,664 | **[2,646](../schemes_all_438/RECORD_6x24x31_m2646_Z.json.gz)** | 18 | `Z` | 2.813300 | [2,658 products](../schemes_all_438/RECORD_6x24x31_m2658_ZT.json.gz) |
| 6 × 25 × 29 | 2,656 | **[2,630](../schemes_all_438/RECORD_6x25x29_m2630_Z.json.gz)** | 26 | `Z` | 2.819815 | None |
| 6 × 25 × 30 | 2,700 | **[2,678](../schemes_all_438/RECORD_6x25x30_m2678_Z.json.gz)** | 22 | `Z` | 2.814901 | None |
| 6 × 25 × 31 | 2,845 | **[2,801](../schemes_all_438/RECORD_6x25x31_m2801_Z.json.gz)** | 44 | `Z` | 2.819924 | [2,844 products](../schemes_all_438/RECORD_6x25x31_m2844_ZT.json.gz) |
| 6 × 26 × 28 | 2,681 | **[2,680](../schemes_all_438/RECORD_6x26x28_m2680_Z.json.gz)** | 1 | `Z` | 2.825166 | None |
| 6 × 26 × 29 | 2,767 | **[2,754](../schemes_all_438/RECORD_6x26x29_m2754_Z.json.gz)** | 13 | `Z` | 2.823096 | None |
| 6 × 26 × 31 | 2,954 | **[2,930](../schemes_all_438/RECORD_6x26x31_m2930_Z.json.gz)** | 24 | `Z` | 2.822809 | [2,950 products](../schemes_all_438/RECORD_6x26x31_m2950_ZT.json.gz) |
| 6 × 26 × 32 | 3,043 | **[3,042](../schemes_all_438/RECORD_6x26x32_m3042_Z.json.gz)** | 1 | `Z` | 2.825501 | None |
| 6 × 28 × 31 | 3,138 | **[3,102](../schemes_all_438/RECORD_6x28x31_m3102_Q.json.gz)** | 36 | `Q` | 2.818362 | None |
| 6 × 29 × 31 | 3,276 | **[3,258](../schemes_all_438/RECORD_6x29x31_m3258_Z.json.gz)** | 18 | `Z` | 2.823983 | None |
| 6 × 29 × 32 | 3,376 | **[3,354](../schemes_all_438/RECORD_6x29x32_m3354_Z.json.gz)** | 22 | `Z` | 2.823689 | None |
| 6 × 31 × 31 | 3,512 | **[3,481](../schemes_all_438/RECORD_6x31x31_m3481_Q.json.gz)** | 31 | `Q` | 2.825170 | None |
| 6 × 31 × 32 | 3,592 | **[3,546](../schemes_all_438/RECORD_6x31x32_m3546_Z.json.gz)** | 46 | `Z` | 2.821236 | None |
| 7 × 10 × 28 | 1,293 | **[1,292](../schemes_all_438/RECORD_7x10x28_m1292_Z.json.gz)** | 1 | `Z` | 2.835073 | None |
| 7 × 11 × 32 | 1,614 | **[1,610](../schemes_all_438/RECORD_7x11x32_m1610_ZT.json.gz)** | 4 | `ZT` | 2.836526 | None |
| 7 × 12 × 32 | 1,716 | **[1,713](../schemes_all_438/RECORD_7x12x32_m1713_ZT.json.gz)** | 3 | `ZT` | 2.828830 | None |
| 7 × 13 × 32 | 1,888 | **[1,883](../schemes_all_438/RECORD_7x13x32_m1883_Z.json.gz)** | 5 | `Z` | 2.836030 | None |
| 7 × 16 × 26 | 1,876 | **[1,874](../schemes_all_438/RECORD_7x16x26_m1874_Z.json.gz)** | 2 | `Z` | 2.834228 | None |
| 7 × 16 × 30 | 2,145 | **[2,116](../schemes_all_438/RECORD_7x16x30_m2116_ZT.json.gz)** | 29 | `ZT` | 2.829151 | None |
| 7 × 16 × 31 | 2,210 | **[2,196](../schemes_all_438/RECORD_7x16x31_m2196_ZT.json.gz)** | 14 | `ZT` | 2.831428 | None |
| 7 × 17 × 28 | 2,138 | **[2,136](../schemes_all_438/RECORD_7x17x28_m2136_Z.json.gz)** | 2 | `Z` | 2.835549 | None |
| 7 × 17 × 30 | 2,272 | **[2,262](../schemes_all_438/RECORD_7x17x30_m2262_ZT.json.gz)** | 10 | `ZT` | 2.832653 | None |
| 7 × 18 × 28 | 2,228 | **[2,226](../schemes_all_438/RECORD_7x18x28_m2226_ZT.json.gz)** | 2 | `ZT` | 2.830865 | None |
| 7 × 18 × 29 | 2,317 | **[2,295](../schemes_all_438/RECORD_7x18x29_m2295_ZT.json.gz)** | 22 | `ZT` | 2.829919 | None |
| 7 × 18 × 30 | 2,375 | **[2,334](../schemes_all_438/RECORD_7x18x30_m2334_ZT.json.gz)** | 41 | `ZT` | 2.824410 | None |
| 7 × 18 × 31 | 2,471 | **[2,442](../schemes_all_438/RECORD_7x18x31_m2442_Z.json.gz)** | 29 | `Z` | 2.829620 | [2,458 products](../schemes_all_438/RECORD_7x18x31_m2458_ZT.json.gz) |
| 7 × 18 × 32 | 2,544 | **[2,531](../schemes_all_438/RECORD_7x18x32_m2531_Z.json.gz)** | 13 | `Z` | 2.831734 | [2,533 products](../schemes_all_438/RECORD_7x18x32_m2533_ZT.json.gz) |
| 7 × 19 × 29 | 2,467 | **[2,449](../schemes_all_438/RECORD_7x19x29_m2449_ZT.json.gz)** | 18 | `ZT` | 2.834986 | None |
| 7 × 19 × 30 | 2,532 | **[2,495](../schemes_all_438/RECORD_7x19x30_m2495_ZT.json.gz)** | 37 | `ZT` | 2.830127 | None |
| 7 × 19 × 31 | 2,637 | **[2,609](../schemes_all_438/RECORD_7x19x31_m2609_Z.json.gz)** | 28 | `Z` | 2.835081 | [2,623 products](../schemes_all_438/RECORD_7x19x31_m2623_ZT.json.gz) |
| 7 × 19 × 32 | 2,703 | **[2,695](../schemes_all_438/RECORD_7x19x32_m2695_Z.json.gz)** | 8 | `Z` | 2.835953 | None |
| 7 × 20 × 21 | 1,882 | **[1,880](../schemes_all_438/RECORD_7x20x21_m1880_Z.json.gz)** | 2 | `Z` | 2.832033 | None |
| 7 × 20 × 23 | 2,058 | **[2,054](../schemes_all_438/RECORD_7x20x23_m2054_Z.json.gz)** | 4 | `Z` | 2.833013 | None |
| 7 × 20 × 25 | 2,226 | **[2,220](../schemes_all_438/RECORD_7x20x25_m2220_Z.json.gz)** | 6 | `Z` | 2.832637 | None |
| 7 × 20 × 27 | 2,390 | **[2,387](../schemes_all_438/RECORD_7x20x27_m2387_Z.json.gz)** | 3 | `Z` | 2.832587 | None |
| 7 × 20 × 29 | 2,568 | **[2,554](../schemes_all_438/RECORD_7x20x29_m2554_Z.json.gz)** | 14 | `Z` | 2.832642 | [2,555 products](../schemes_all_438/RECORD_7x20x29_m2555_ZT.json.gz) |
| 7 × 20 × 30 | 2,629 | **[2,592](../schemes_all_438/RECORD_7x20x30_m2592_ZT.json.gz)** | 37 | `ZT` | 2.826442 | None |
| 7 × 20 × 31 | 2,753 | **[2,694](../schemes_all_438/RECORD_7x20x31_m2694_Z.json.gz)** | 59 | `Z` | 2.829202 | [2,716 products](../schemes_all_438/RECORD_7x20x31_m2716_ZT.json.gz) |
| 7 × 20 × 32 | 2,822 | **[2,788](../schemes_all_438/RECORD_7x20x32_m2788_Z.json.gz)** | 34 | `Z` | 2.830756 | [2,808 products](../schemes_all_438/RECORD_7x20x32_m2808_ZT.json.gz) |
| 7 × 21 × 28 | 2,612 | **[2,598](../schemes_all_438/RECORD_7x21x28_m2598_Z.json.gz)** | 14 | `Z` | 2.834137 | [2,610 products](../schemes_all_438/RECORD_7x21x28_m2610_ZT.json.gz) |
| 7 × 21 × 30 | 2,769 | **[2,730](../schemes_all_438/RECORD_7x21x30_m2730_Q.json.gz)** | 39 | `Q` | 2.828553 | None |
| 7 × 21 × 31 | 2,874 | **[2,869](../schemes_all_438/RECORD_7x21x31_m2869_Z.json.gz)** | 5 | `Z` | 2.835229 | None |
| 7 × 22 × 30 | 2,897 | **[2,885](../schemes_all_438/RECORD_7x22x30_m2885_Z.json.gz)** | 12 | `Z` | 2.832593 | [2,894 products](../schemes_all_438/RECORD_7x22x30_m2894_ZT.json.gz) |
| 7 × 23 × 30 | 3,006 | **[2,989](../schemes_all_438/RECORD_7x23x30_m2989_Z.json.gz)** | 17 | `Z` | 2.830273 | None |
| 7 × 23 × 31 | 3,139 | **[3,126](../schemes_all_438/RECORD_7x23x31_m3126_Z.json.gz)** | 13 | `Z` | 2.835164 | None |
| 7 × 24 × 24 | 2,480 | **[2,466](../schemes_all_438/RECORD_7x24x24_m2466_ZT.json.gz)** | 14 | `ZT` | 2.822333 | None |
| 7 × 24 × 25 | 2,608 | **[2,594](../schemes_all_438/RECORD_7x24x25_m2594_Z.json.gz)** | 14 | `Z` | 2.826720 | None |
| 7 × 24 × 26 | 2,732 | **[2,728](../schemes_all_438/RECORD_7x24x26_m2728_Z.json.gz)** | 4 | `Z` | 2.831520 | [2,730 products](../schemes_all_438/RECORD_7x24x26_m2730_ZT.json.gz) |
| 7 × 24 × 27 | 2,832 | **[2,824](../schemes_all_438/RECORD_7x24x27_m2824_Z.json.gz)** | 8 | `Z` | 2.831151 | None |
| 7 × 24 × 28 | 2,908 | **[2,886](../schemes_all_438/RECORD_7x24x28_m2886_Z.json.gz)** | 22 | `Z` | 2.826680 | None |
| 7 × 24 × 29 | 3,025 | **[2,994](../schemes_all_438/RECORD_7x24x29_m2994_Z.json.gz)** | 31 | `Z` | 2.827978 | None |
| 7 × 24 × 30 | 3,096 | **[3,042](../schemes_all_438/RECORD_7x24x30_m3042_Z.json.gz)** | 54 | `Z` | 2.822329 | None |
| 7 × 24 × 31 | 3,234 | **[3,184](../schemes_all_438/RECORD_7x24x31_m3184_Z.json.gz)** | 50 | `Z` | 2.827509 | None |
| 7 × 24 × 32 | 3,320 | **[3,282](../schemes_all_438/RECORD_7x24x32_m3282_Z.json.gz)** | 38 | `Z` | 2.827645 | [3,306 products](../schemes_all_438/RECORD_7x24x32_m3306_ZT.json.gz) |
| 7 × 25 × 28 | 3,063 | **[3,036](../schemes_all_438/RECORD_7x25x28_m3036_Z.json.gz)** | 27 | `Z` | 2.830989 | None |
| 7 × 25 × 30 | 3,243 | **[3,220](../schemes_all_438/RECORD_7x25x30_m3220_Z.json.gz)** | 23 | `Z` | 2.828795 | None |
| 7 × 25 × 31 | 3,379 | **[3,372](../schemes_all_438/RECORD_7x25x31_m3372_Q.json.gz)** | 7 | `Q` | 2.834100 | None |
| 7 × 25 × 32 | 3,476 | **[3,452](../schemes_all_438/RECORD_7x25x32_m3452_Z.json.gz)** | 24 | `Z` | 2.831825 | None |
| 7 × 28 × 29 | 3,524 | **[3,496](../schemes_all_438/RECORD_7x28x29_m3496_Z.json.gz)** | 28 | `Z` | 2.831343 | None |
| 7 × 28 × 30 | 3,635 | **[3,546](../schemes_all_438/RECORD_7x28x30_m3546_Z.json.gz)** | 89 | `Z` | 2.825192 | None |
| 7 × 28 × 31 | 3,765 | **[3,712](../schemes_all_438/RECORD_7x28x31_m3712_Q.json.gz)** | 53 | `Q` | 2.830313 | None |
| 7 × 29 × 30 | 3,738 | **[3,724](../schemes_all_438/RECORD_7x29x30_m3724_Z.json.gz)** | 14 | `Z` | 2.830677 | None |
| 7 × 29 × 31 | 3,907 | **[3,889](../schemes_all_438/RECORD_7x29x31_m3889_Z.json.gz)** | 18 | `Z` | 2.834935 | None |
| 7 × 29 × 32 | 4,028 | **[3,987](../schemes_all_438/RECORD_7x29x32_m3987_Z.json.gz)** | 41 | `Z` | 2.833187 | None |
| 7 × 30 × 31 | 4,026 | **[3,988](../schemes_all_438/RECORD_7x30x31_m3988_Z.json.gz)** | 38 | `Z` | 2.832578 | None |
| 7 × 30 × 32 | 4,128 | **[4,050](../schemes_all_438/RECORD_7x30x32_m4050_Z.json.gz)** | 78 | `Z` | 2.827625 | None |
| 7 × 31 × 31 | 4,161 | **[4,159](../schemes_all_438/RECORD_7x31x31_m4159_Q.json.gz)** | 2 | `Q` | 2.836331 | None |
| 7 × 31 × 32 | 4,235 | **[4,230](../schemes_all_438/RECORD_7x31x32_m4230_Z.json.gz)** | 5 | `Z` | 2.831891 | None |
| 8 × 9 × 31 | 1,420 | **[1,410](../schemes_all_438/RECORD_8x9x31_m1410_ZT.json.gz)** | 10 | `ZT` | 2.821296 | None |
| 8 × 11 × 23 | 1,297 | **[1,295](../schemes_all_438/RECORD_8x11x23_m1295_ZT.json.gz)** | 2 | `ZT` | 2.824021 | None |
| 8 × 11 × 32 | 1,771 | **[1,769](../schemes_all_438/RECORD_8x11x32_m1769_ZT.json.gz)** | 2 | `ZT` | 2.824412 | None |
| 8 × 12 × 19 | 1,159 | **[1,152](../schemes_all_438/RECORD_8x12x19_m1152_ZT.json.gz)** | 7 | `ZT` | 2.816402 | None |
| 8 × 12 × 22 | 1,334 | **[1,327](../schemes_all_438/RECORD_8x12x22_m1327_ZT.json.gz)** | 7 | `ZT` | 2.817887 | None |
| 8 × 12 × 23 | 1,376 | **[1,369](../schemes_all_438/RECORD_8x12x23_m1369_ZT.json.gz)** | 7 | `ZT` | 2.813760 | None |
| 8 × 12 × 31 | 1,809 | **[1,805](../schemes_all_438/RECORD_8x12x31_m1805_ZT.json.gz)** | 4 | `ZT` | 2.812454 | None |
| 8 × 13 × 18 | 1,195 | **[1,194](../schemes_all_438/RECORD_8x13x18_m1194_ZT.json.gz)** | 1 | `ZT` | 2.820951 | None |
| 8 × 13 × 24 | 1,562 | **[1,556](../schemes_all_438/RECORD_8x13x24_m1556_ZT.json.gz)** | 6 | `ZT` | 2.818763 | None |
| 8 × 14 × 24 | 1,678 | **[1,677](../schemes_all_438/RECORD_8x14x24_m1677_ZT.json.gz)** | 1 | `ZT` | 2.820761 | None |
| 8 × 15 × 29 | 2,125 | **[2,118](../schemes_all_438/RECORD_8x15x29_m2118_ZT.json.gz)** | 7 | `ZT` | 2.817324 | None |
| 8 × 15 × 31 | 2,274 | **[2,244](../schemes_all_438/RECORD_8x15x31_m2244_ZT.json.gz)** | 30 | `ZT` | 2.815557 | None |
| 8 × 16 × 31 | 2,404 | **[2,396](../schemes_all_438/RECORD_8x16x31_m2396_ZT.json.gz)** | 8 | `ZT` | 2.817357 | None |
| 8 × 17 × 29 | 2,443 | **[2,421](../schemes_all_438/RECORD_8x17x29_m2421_ZT.json.gz)** | 22 | `ZT` | 2.823182 | None |
| 8 × 17 × 30 | 2,509 | **[2,463](../schemes_all_438/RECORD_8x17x30_m2463_ZT.json.gz)** | 46 | `ZT` | 2.817876 | None |
| 8 × 17 × 31 | 2,599 | **[2,583](../schemes_all_438/RECORD_8x17x31_m2583_Z.json.gz)** | 16 | `Z` | 2.823905 | None |
| 8 × 18 × 28 | 2,450 | **[2,440](../schemes_all_438/RECORD_8x18x28_m2440_ZT.json.gz)** | 10 | `ZT` | 2.818503 | None |
| 8 × 18 × 29 | 2,517 | **[2,496](../schemes_all_438/RECORD_8x18x29_m2496_ZT.json.gz)** | 21 | `ZT` | 2.814805 | None |
| 8 × 18 × 31 | 2,679 | **[2,646](../schemes_all_438/RECORD_8x18x31_m2646_Z.json.gz)** | 33 | `Z` | 2.813300 | [2,658 products](../schemes_all_438/RECORD_8x18x31_m2658_ZT.json.gz) |
| 8 × 19 × 29 | 2,696 | **[2,676](../schemes_all_438/RECORD_8x19x29_m2676_ZT.json.gz)** | 20 | `ZT` | 2.821563 | None |
| 8 × 19 × 30 | 2,775 | **[2,728](../schemes_all_438/RECORD_8x19x30_m2728_ZT.json.gz)** | 47 | `ZT` | 2.817063 | None |
| 8 × 19 × 31 | 2,879 | **[2,850](../schemes_all_438/RECORD_8x19x31_m2850_Q.json.gz)** | 29 | `Q` | 2.821660 | [2,870 products](../schemes_all_438/RECORD_8x19x31_m2870_ZT.json.gz) |
| 8 × 20 × 31 | 2,992 | **[2,987](../schemes_all_438/RECORD_8x20x31_m2987_ZT.json.gz)** | 5 | `ZT` | 2.821203 | None |
| 8 × 21 × 25 | 2,569 | **[2,550](../schemes_all_438/RECORD_8x21x25_m2550_Z.json.gz)** | 19 | `Z` | 2.820568 | None |
| 8 × 21 × 27 | 2,777 | **[2,770](../schemes_all_438/RECORD_8x21x27_m2770_Z.json.gz)** | 7 | `Z` | 2.824272 | None |
| 8 × 21 × 29 | 2,937 | **[2,930](../schemes_all_438/RECORD_8x21x29_m2930_Z.json.gz)** | 7 | `Z` | 2.820344 | None |
| 8 × 21 × 31 | 3,126 | **[3,102](../schemes_all_438/RECORD_8x21x31_m3102_Q.json.gz)** | 24 | `Q` | 2.818362 | None |
| 9 × 10 × 17 | 988 | **[980](../schemes_all_438/RECORD_9x10x17_m980_Z.json.gz)** | 8 | `Z` | 2.817754 | None |
| 9 × 10 × 19 | 1,101 | **[1,086](../schemes_all_438/RECORD_9x10x19_m1086_Z.json.gz)** | 15 | `Z` | 2.817043 | None |
| 9 × 10 × 20 | 1,150 | **[1,141](../schemes_all_438/RECORD_9x10x20_m1141_Z.json.gz)** | 9 | `Z` | 2.817539 | None |
| 9 × 10 × 22 | 1,260 | **[1,251](../schemes_all_438/RECORD_9x10x22_m1251_Z.json.gz)** | 9 | `Z` | 2.818537 | None |
| 9 × 10 × 29 | 1,650 | **[1,646](../schemes_all_438/RECORD_9x10x29_m1646_Z.json.gz)** | 4 | `Z` | 2.824204 | None |
| 9 × 10 × 31 | 1,761 | **[1,755](../schemes_all_438/RECORD_9x10x31_m1755_Q.json.gz)** | 6 | `Q` | 2.824710 | None |
| 9 × 13 × 31 | 2,250 | **[2,241](../schemes_all_438/RECORD_9x13x31_m2241_ZT.json.gz)** | 9 | `ZT` | 2.823765 | None |
| 9 × 14 × 19 | 1,518 | **[1,515](../schemes_all_438/RECORD_9x14x19_m1515_Q.json.gz)** | 3 | `Q` | 2.823583 | None |
| 9 × 16 × 29 | 2,502 | **[2,489](../schemes_all_438/RECORD_9x16x29_m2489_ZT.json.gz)** | 13 | `ZT` | 2.813794 | None |
| 9 × 16 × 31 | 2,676 | **[2,622](../schemes_all_438/RECORD_9x16x31_m2622_ZT.json.gz)** | 54 | `ZT` | 2.810047 | None |
| 9 × 16 × 32 | 2,756 | **[2,713](../schemes_all_438/RECORD_9x16x32_m2713_ZT.json.gz)** | 43 | `ZT` | 2.811605 | None |
| 9 × 17 × 28 | 2,579 | **[2,569](../schemes_all_438/RECORD_9x17x28_m2569_ZT.json.gz)** | 10 | `ZT` | 2.816552 | None |
| 9 × 19 × 28 | 2,851 | **[2,826](../schemes_all_438/RECORD_9x19x28_m2826_Z.json.gz)** | 25 | `Z` | 2.813338 | [2,850 products](../schemes_all_438/RECORD_9x19x28_m2850_ZT.json.gz) |
| 9 × 19 × 32 | 3,240 | **[3,228](../schemes_all_438/RECORD_9x19x32_m3228_Z.json.gz)** | 12 | `Z` | 2.816048 | None |
| 9 × 20 × 25 | 2,672 | **[2,670](../schemes_all_438/RECORD_9x20x25_m2670_ZT.json.gz)** | 2 | `ZT` | 2.813834 | None |
| 9 × 20 × 31 | 3,306 | **[3,252](../schemes_all_438/RECORD_9x20x31_m3252_Z.json.gz)** | 54 | `Z` | 2.812245 | [3,300 products](../schemes_all_438/RECORD_9x20x31_m3300_ZT.json.gz) |
| 9 × 20 × 32 | 3,405 | **[3,382](../schemes_all_438/RECORD_9x20x32_m3382_Z.json.gz)** | 23 | `Z` | 2.815514 | None |
| 9 × 22 × 28 | 3,286 | **[3,274](../schemes_all_438/RECORD_9x22x28_m3274_Q.json.gz)** | 12 | `Q` | 2.816702 | None |
| 9 × 22 × 29 | 3,400 | **[3,391](../schemes_all_438/RECORD_9x22x29_m3391_Z.json.gz)** | 9 | `Z` | 2.817453 | None |
| 9 × 22 × 31 | 3,628 | **[3,606](../schemes_all_438/RECORD_9x22x31_m3606_Z.json.gz)** | 22 | `Z` | 2.817054 | None |
| 9 × 23 × 25 | 3,059 | **[3,035](../schemes_all_438/RECORD_9x23x25_m3035_Z.json.gz)** | 24 | `Z` | 2.812797 | None |
| 9 × 23 × 28 | 3,393 | **[3,372](../schemes_all_438/RECORD_9x23x28_m3372_Q.json.gz)** | 21 | `Q` | 2.812464 | None |
| 9 × 23 × 29 | 3,545 | **[3,521](../schemes_all_438/RECORD_9x23x29_m3521_Z.json.gz)** | 24 | `Z` | 2.816030 | None |
| 9 × 23 × 30 | 3,580 | **[3,576](../schemes_all_438/RECORD_9x23x30_m3576_Z.json.gz)** | 4 | `Z` | 2.810423 | None |
| 9 × 23 × 31 | 3,783 | **[3,747](../schemes_all_438/RECORD_9x23x31_m3747_Z.json.gz)** | 36 | `Z` | 2.815896 | None |
| 9 × 23 × 32 | 3,902 | **[3,874](../schemes_all_438/RECORD_9x23x32_m3874_Z.json.gz)** | 28 | `Z` | 2.817100 | None |
| 9 × 24 × 25 | 3,120 | **[3,084](../schemes_all_438/RECORD_9x24x25_m3084_Z.json.gz)** | 36 | `Z` | 2.804458 | None |
| 9 × 25 × 25 | 3,332 | **[3,289](../schemes_all_438/RECORD_9x25x25_m3289_Z.json.gz)** | 43 | `Z` | 2.813559 | None |
| 9 × 25 × 26 | 3,456 | **[3,436](../schemes_all_438/RECORD_9x25x26_m3436_Q.json.gz)** | 20 | `Q` | 2.815960 | None |
| 9 × 25 × 28 | 3,654 | **[3,636](../schemes_all_438/RECORD_9x25x28_m3636_Z.json.gz)** | 18 | `Z` | 2.811507 | None |
| 9 × 25 × 29 | 3,837 | **[3,819](../schemes_all_438/RECORD_9x25x29_m3819_Z.json.gz)** | 18 | `Z` | 2.817046 | None |
| 9 × 25 × 31 | 4,095 | **[4,065](../schemes_all_438/RECORD_9x25x31_m4065_Z.json.gz)** | 30 | `Z` | 2.816979 | None |
| 9 × 25 × 32 | 4,210 | **[4,146](../schemes_all_438/RECORD_9x25x32_m4146_Z.json.gz)** | 64 | `Z` | 2.813573 | None |
| 9 × 26 × 31 | 4,250 | **[4,238](../schemes_all_438/RECORD_9x26x31_m4238_Z.json.gz)** | 12 | `Z` | 2.818615 | None |
| 9 × 26 × 32 | 4,384 | **[4,362](../schemes_all_438/RECORD_9x26x32_m4362_Z.json.gz)** | 22 | `Z` | 2.818282 | None |
| 9 × 27 × 28 | 3,960 | **[3,954](../schemes_all_438/RECORD_9x27x28_m3954_Q.json.gz)** | 6 | `Q` | 2.815490 | None |
| 9 × 28 × 29 | 4,202 | **[4,175](../schemes_all_438/RECORD_9x28x29_m4175_Q.json.gz)** | 27 | `Q` | 2.811215 | None |
| 9 × 28 × 31 | 4,516 | **[4,470](../schemes_all_438/RECORD_9x28x31_m4470_Z.json.gz)** | 46 | `Z` | 2.813150 | None |
| 9 × 29 × 29 | 4,450 | **[4,390](../schemes_all_438/RECORD_9x29x29_m4390_Q.json.gz)** | 60 | `Q` | 2.817037 | None |
| 9 × 29 × 30 | 4,500 | **[4,484](../schemes_all_438/RECORD_9x29x30_m4484_Z.json.gz)** | 16 | `Z` | 2.813474 | None |
| 9 × 29 × 31 | 4,757 | **[4,678](../schemes_all_438/RECORD_9x29x31_m4678_Q.json.gz)** | 79 | `Q` | 2.817342 | None |
| 9 × 29 × 32 | 4,842 | **[4,783](../schemes_all_438/RECORD_9x29x32_m4783_Z.json.gz)** | 59 | `Z` | 2.814812 | None |
| 9 × 30 × 31 | 4,810 | **[4,752](../schemes_all_438/RECORD_9x30x31_m4752_Q.json.gz)** | 58 | `Q` | 2.811981 | None |
| 9 × 31 × 31 | 5,080 | **[4,983](../schemes_all_438/RECORD_9x31x31_m4983_Q.json.gz)** | 97 | `Q` | 2.817518 | None |
| 9 × 31 × 32 | 5,139 | **[5,076](../schemes_all_438/RECORD_9x31x32_m5076_Z.json.gz)** | 63 | `Z` | 2.813783 | None |
| 10 × 16 × 31 | 2,998 | **[2,986](../schemes_all_438/RECORD_10x16x31_m2986_ZT.json.gz)** | 12 | `ZT` | 2.821085 | None |
| 10 × 19 × 30 | 3,433 | **[3,416](../schemes_all_438/RECORD_10x19x30_m3416_Z.json.gz)** | 17 | `Z` | 2.822393 | None |
| 10 × 22 × 30 | 3,933 | **[3,926](../schemes_all_438/RECORD_10x22x30_m3926_ZT.json.gz)** | 7 | `ZT` | 2.822811 | None |
| 10 × 25 × 31 | 4,576 | **[4,541](../schemes_all_438/RECORD_10x25x31_m4541_ZT.json.gz)** | 35 | `ZT` | 2.820932 | None |
| 10 × 26 × 30 | 4,594 | **[4,575](../schemes_all_438/RECORD_10x26x30_m4575_ZT.json.gz)** | 19 | `ZT` | 2.821405 | None |
| 10 × 26 × 31 | 4,768 | **[4,753](../schemes_all_438/RECORD_10x26x31_m4753_ZT.json.gz)** | 15 | `ZT` | 2.823850 | None |
| 10 × 29 × 29 | 4,973 | **[4,963](../schemes_all_438/RECORD_10x29x29_m4963_ZT.json.gz)** | 10 | `ZT` | 2.824920 | None |
| 10 × 29 × 30 | 5,085 | **[5,068](../schemes_all_438/RECORD_10x29x30_m5068_ZT.json.gz)** | 17 | `ZT` | 2.821286 | None |
| 10 × 29 × 31 | 5,283 | **[5,262](../schemes_all_438/RECORD_10x29x31_m5262_ZT.json.gz)** | 21 | `ZT` | 2.823503 | None |
| 10 × 30 × 31 | 5,426 | **[5,370](../schemes_all_438/RECORD_10x30x31_m5370_ZT.json.gz)** | 56 | `ZT` | 2.819698 | None |
| 10 × 31 × 31 | 5,592 | **[5,581](../schemes_all_438/RECORD_10x31x31_m5581_ZT.json.gz)** | 11 | `ZT` | 2.822224 | None |
| 11 × 12 × 20 | 1,636 | **[1,633](../schemes_all_438/RECORD_11x12x20_m1633_ZT.json.gz)** | 3 | `ZT` | 2.817088 | None |
| 11 × 13 × 20 | 1,804 | **[1,803](../schemes_all_438/RECORD_11x13x20_m1803_Z.json.gz)** | 1 | `Z` | 2.826086 | None |
| 11 × 18 × 28 | 3,293 | **[3,276](../schemes_all_438/RECORD_11x18x28_m3276_Q.json.gz)** | 17 | `Q` | 2.816915 | None |
| 11 × 18 × 30 | 3,505 | **[3,492](../schemes_all_438/RECORD_11x18x30_m3492_Z.json.gz)** | 13 | `Z` | 2.816594 | None |
| 11 × 19 × 30 | 3,747 | **[3,742](../schemes_all_438/RECORD_11x19x30_m3742_Z.json.gz)** | 5 | `Z` | 2.822901 | None |
| 11 × 20 × 21 | 2,828 | **[2,816](../schemes_all_438/RECORD_11x20x21_m2816_ZT.json.gz)** | 12 | `ZT` | 2.823986 | None |
| 11 × 21 × 28 | 3,879 | **[3,868](../schemes_all_438/RECORD_11x21x28_m3868_Q.json.gz)** | 11 | `Q` | 2.824222 | None |
| 11 × 21 × 29 | 4,038 | **[3,964](../schemes_all_438/RECORD_11x21x29_m3964_Q.json.gz)** | 74 | `Q` | 2.821321 | None |
| 11 × 21 × 30 | 4,120 | **[4,050](../schemes_all_438/RECORD_11x21x30_m4050_Q.json.gz)** | 70 | `Q` | 2.817786 | None |
| 11 × 21 × 31 | 4,280 | **[4,245](../schemes_all_438/RECORD_11x21x31_m4245_Q.json.gz)** | 35 | `Q` | 2.823270 | None |
| 11 × 25 × 28 | 4,572 | **[4,567](../schemes_all_438/RECORD_11x25x28_m4567_Q.json.gz)** | 5 | `Q` | 2.824886 | None |
| 12 × 13 × 20 | 1,913 | **[1,911](../schemes_all_438/RECORD_12x13x20_m1911_ZT.json.gz)** | 2 | `ZT` | 2.817214 | None |
| 12 × 16 × 31 | 3,452 | **[3,438](../schemes_all_438/RECORD_12x16x31_m3438_ZT.json.gz)** | 14 | `ZT` | 2.810560 | None |
| 12 × 18 × 25 | 3,104 | **[3,084](../schemes_all_438/RECORD_12x18x25_m3084_Z.json.gz)** | 20 | `Z` | 2.804458 | None |
| 12 × 19 × 19 | 2,604 | **[2,598](../schemes_all_438/RECORD_12x19x19_m2598_Z.json.gz)** | 6 | `Z` | 2.816826 | None |
| 12 × 19 × 23 | 3,106 | **[3,091](../schemes_all_438/RECORD_12x19x23_m3091_ZT.json.gz)** | 15 | `ZT` | 2.814851 | None |
| 12 × 19 × 24 | 3,184 | **[3,144](../schemes_all_438/RECORD_12x19x24_m3144_ZT.json.gz)** | 40 | `ZT` | 2.806859 | None |
| 12 × 19 × 25 | 3,357 | **[3,330](../schemes_all_438/RECORD_12x19x25_m3330_Z.json.gz)** | 27 | `Z` | 2.813548 | None |
| 12 × 19 × 30 | 3,960 | **[3,936](../schemes_all_438/RECORD_12x19x30_m3936_Z.json.gz)** | 24 | `Z` | 2.812257 | None |
| 12 × 20 × 25 | 3,499 | **[3,474](../schemes_all_438/RECORD_12x20x25_m3474_ZT.json.gz)** | 25 | `ZT` | 2.811557 | None |
| 12 × 20 × 31 | 4,276 | **[4,272](../schemes_all_438/RECORD_12x20x31_m4272_ZT.json.gz)** | 4 | `ZT` | 2.813299 | None |
| 12 × 21 × 25 | 3,652 | **[3,636](../schemes_all_438/RECORD_12x21x25_m3636_Z.json.gz)** | 16 | `Z` | 2.811507 | None |
| 12 × 28 × 31 | 5,881 | **[5,844](../schemes_all_438/RECORD_12x28x31_m5844_ZT.json.gz)** | 37 | `ZT` | 2.812586 | None |
| 13 × 13 × 30 | 3,094 | **[3,084](../schemes_all_438/RECORD_13x13x30_m3084_ZT.json.gz)** | 10 | `ZT` | 2.825188 | None |
| 13 × 14 × 18 | 2,024 | **[2,007](../schemes_all_438/RECORD_13x14x18_m2007_ZT.json.gz)** | 17 | `ZT` | 2.818399 | None |
| 13 × 14 × 20 | 2,259 | **[2,254](../schemes_all_438/RECORD_13x14x20_m2254_Z.json.gz)** | 5 | `Z` | 2.824649 | None |
| 13 × 14 × 21 | 2,361 | **[2,352](../schemes_all_438/RECORD_13x14x21_m2352_Z.json.gz)** | 9 | `Z` | 2.823420 | None |
| 13 × 15 × 20 | 2,385 | **[2,376](../schemes_all_438/RECORD_13x15x20_m2376_ZT.json.gz)** | 9 | `ZT` | 2.820205 | None |
| 13 × 15 × 24 | 2,800 | **[2,790](../schemes_all_438/RECORD_13x15x24_m2790_Z.json.gz)** | 10 | `Z` | 2.816382 | None |
| 13 × 15 × 28 | 3,281 | **[3,258](../schemes_all_438/RECORD_13x15x28_m3258_Z.json.gz)** | 23 | `Z` | 2.819992 | None |
| 13 × 15 × 30 | 3,490 | **[3,482](../schemes_all_438/RECORD_13x15x30_m3482_Z.json.gz)** | 8 | `Z` | 2.820559 | None |
| 13 × 15 × 31 | 3,646 | **[3,631](../schemes_all_438/RECORD_13x15x31_m3631_Z.json.gz)** | 15 | `Z` | 2.824374 | None |
| 13 × 15 × 32 | 3,744 | **[3,726](../schemes_all_438/RECORD_13x15x32_m3726_Z.json.gz)** | 18 | `Z` | 2.822980 | None |
| 13 × 16 × 30 | 3,668 | **[3,654](../schemes_all_438/RECORD_13x16x30_m3654_ZT.json.gz)** | 14 | `ZT` | 2.816281 | None |
| 13 × 18 × 20 | 2,791 | **[2,790](../schemes_all_438/RECORD_13x18x20_m2790_Z.json.gz)** | 1 | `Z` | 2.816382 | None |
| 13 × 18 × 23 | 3,224 | **[3,201](../schemes_all_438/RECORD_13x18x23_m3201_Z.json.gz)** | 23 | `Z` | 2.818552 | None |
| 13 × 18 × 24 | 3,278 | **[3,252](../schemes_all_438/RECORD_13x18x24_m3252_Z.json.gz)** | 26 | `Z` | 2.810150 | None |
| 13 × 18 × 25 | 3,494 | **[3,458](../schemes_all_438/RECORD_13x18x25_m3458_Z.json.gz)** | 36 | `Z` | 2.818167 | None |
| 13 × 18 × 26 | 3,626 | **[3,617](../schemes_all_438/RECORD_13x18x26_m3617_Z.json.gz)** | 9 | `Z` | 2.820960 | None |
| 13 × 18 × 28 | 3,870 | **[3,816](../schemes_all_438/RECORD_13x18x28_m3816_Z.json.gz)** | 54 | `Z` | 2.815454 | None |
| 13 × 18 × 29 | 4,010 | **[4,008](../schemes_all_438/RECORD_13x18x29_m4008_Z.json.gz)** | 2 | `Z` | 2.820948 | None |
| 13 × 18 × 30 | 4,114 | **[4,092](../schemes_all_438/RECORD_13x18x30_m4092_Z.json.gz)** | 22 | `Z` | 2.817176 | None |
| 13 × 19 × 20 | 3,001 | **[2,990](../schemes_all_438/RECORD_13x19x20_m2990_ZT.json.gz)** | 11 | `ZT` | 2.822898 | None |
| 13 × 19 × 21 | 3,171 | **[3,154](../schemes_all_438/RECORD_13x19x21_m3154_Z.json.gz)** | 17 | `Z` | 2.825524 | None |
| 13 × 19 × 28 | 4,096 | **[4,092](../schemes_all_438/RECORD_13x19x28_m4092_Z.json.gz)** | 4 | `Z` | 2.821931 | None |
| 13 × 20 × 21 | 3,304 | **[3,258](../schemes_all_438/RECORD_13x20x21_m3258_Z.json.gz)** | 46 | `Z` | 2.819992 | None |
| 13 × 20 × 24 | 3,656 | **[3,654](../schemes_all_438/RECORD_13x20x24_m3654_ZT.json.gz)** | 2 | `ZT` | 2.816281 | None |
| 13 × 20 × 25 | 3,858 | **[3,842](../schemes_all_438/RECORD_13x20x25_m3842_ZT.json.gz)** | 16 | `ZT` | 2.820330 | None |
| 13 × 20 × 30 | 4,558 | **[4,512](../schemes_all_438/RECORD_13x20x30_m4512_ZT.json.gz)** | 46 | `ZT` | 2.816763 | None |
| 13 × 20 × 31 | 4,714 | **[4,694](../schemes_all_438/RECORD_13x20x31_m4694_ZT.json.gz)** | 20 | `ZT` | 2.819684 | None |
| 13 × 21 × 21 | 3,481 | **[3,451](../schemes_all_438/RECORD_13x21x21_m3451_Z.json.gz)** | 30 | `Z` | 2.824044 | None |
| 13 × 21 × 28 | 4,527 | **[4,524](../schemes_all_438/RECORD_13x21x28_m4524_Z.json.gz)** | 3 | `Z` | 2.824018 | None |
| 13 × 21 × 29 | 4,696 | **[4,650](../schemes_all_438/RECORD_13x21x29_m4650_Q.json.gz)** | 46 | `Q` | 2.822159 | None |
| 13 × 21 × 30 | 4,784 | **[4,756](../schemes_all_438/RECORD_13x21x30_m4756_Q.json.gz)** | 28 | `Q` | 2.819046 | None |
| 13 × 21 × 31 | 4,983 | **[4,976](../schemes_all_438/RECORD_13x21x31_m4976_Q.json.gz)** | 7 | `Q` | 2.823825 | None |
| 13 × 25 × 28 | 5,339 | **[5,296](../schemes_all_438/RECORD_13x25x28_m5296_ZT.json.gz)** | 43 | `ZT` | 2.821856 | None |
| 13 × 25 × 30 | 5,660 | **[5,634](../schemes_all_438/RECORD_13x25x30_m5634_ZT.json.gz)** | 26 | `ZT` | 2.820867 | None |
| 13 × 26 × 28 | 5,578 | **[5,548](../schemes_all_438/RECORD_13x26x28_m5548_ZT.json.gz)** | 30 | `ZT` | 2.825000 | None |
| 13 × 26 × 30 | 5,915 | **[5,878](../schemes_all_438/RECORD_13x26x30_m5878_ZT.json.gz)** | 37 | `ZT` | 2.822661 | None |
| 13 × 27 × 30 | 6,090 | **[6,075](../schemes_all_438/RECORD_13x27x30_m6075_ZT.json.gz)** | 15 | `ZT` | 2.821837 | None |
| 13 × 28 × 29 | 6,126 | **[6,081](../schemes_all_438/RECORD_13x28x29_m6081_ZT.json.gz)** | 45 | `ZT` | 2.821406 | None |
| 13 × 28 × 30 | 6,250 | **[6,168](../schemes_all_438/RECORD_13x28x30_m6168_ZT.json.gz)** | 82 | `ZT` | 2.815702 | None |
| 13 × 28 × 31 | 6,490 | **[6,420](../schemes_all_438/RECORD_13x28x31_m6420_ZT.json.gz)** | 70 | `ZT` | 2.818682 | None |
| 13 × 29 × 30 | 6,500 | **[6,464](../schemes_all_438/RECORD_13x29x30_m6464_ZT.json.gz)** | 36 | `ZT` | 2.820182 | None |
| 13 × 29 × 32 | 6,910 | **[6,904](../schemes_all_438/RECORD_13x29x32_m6904_ZT.json.gz)** | 6 | `ZT` | 2.821837 | None |
| 13 × 30 × 31 | 6,913 | **[6,903](../schemes_all_438/RECORD_13x30x31_m6903_ZT.json.gz)** | 10 | `ZT` | 2.821144 | None |
| 13 × 30 × 32 | 7,084 | **[6,996](../schemes_all_438/RECORD_13x30x32_m6996_ZT.json.gz)** | 88 | `ZT` | 2.815905 | None |
| 13 × 31 × 32 | 7,322 | **[7,306](../schemes_all_438/RECORD_13x31x32_m7306_ZT.json.gz)** | 16 | `ZT` | 2.819892 | None |
| 14 × 18 × 28 | 4,134 | **[4,071](../schemes_all_438/RECORD_14x18x28_m4071_Q.json.gz)** | 63 | `Q` | 2.813808 | None |
| 14 × 20 × 27 | 4,454 | **[4,446](../schemes_all_438/RECORD_14x20x27_m4446_Z.json.gz)** | 8 | `Z` | 2.821670 | None |
| 14 × 25 × 29 | 5,885 | **[5,854](../schemes_all_438/RECORD_14x25x29_m5854_ZT.json.gz)** | 31 | `ZT` | 2.821029 | None |
| 14 × 25 × 31 | 6,266 | **[6,199](../schemes_all_438/RECORD_14x25x31_m6199_ZT.json.gz)** | 67 | `ZT` | 2.819270 | None |
| 14 × 25 × 32 | 6,428 | **[6,406](../schemes_all_438/RECORD_14x25x32_m6406_ZT.json.gz)** | 22 | `ZT` | 2.820239 | None |
| 14 × 26 × 30 | 6,248 | **[6,245](../schemes_all_438/RECORD_14x26x30_m6245_ZT.json.gz)** | 3 | `ZT` | 2.819705 | None |
| 14 × 29 × 30 | 6,918 | **[6,912](../schemes_all_438/RECORD_14x29x30_m6912_ZT.json.gz)** | 6 | `ZT` | 2.819336 | None |
| 15 × 16 × 25 | 3,493 | **[3,474](../schemes_all_438/RECORD_15x16x25_m3474_ZT.json.gz)** | 19 | `ZT` | 2.811557 | None |
| 15 × 16 × 26 | 3,654 | **[3,642](../schemes_all_438/RECORD_15x16x26_m3642_ZT.json.gz)** | 12 | `ZT` | 2.815152 | None |
| 15 × 16 × 29 | 4,044 | **[4,034](../schemes_all_438/RECORD_15x16x29_m4034_ZT.json.gz)** | 10 | `ZT` | 2.815068 | None |
| 15 × 16 × 31 | 4,278 | **[4,272](../schemes_all_438/RECORD_15x16x31_m4272_ZT.json.gz)** | 6 | `ZT` | 2.813299 | None |
| 15 × 17 × 28 | 4,168 | **[4,140](../schemes_all_438/RECORD_15x17x28_m4140_Q.json.gz)** | 28 | `Q` | 2.815737 | None |
| 15 × 19 × 20 | 3,409 | **[3,348](../schemes_all_438/RECORD_15x19x20_m3348_ZT.json.gz)** | 61 | `ZT` | 2.815418 | None |
| 15 × 19 × 24 | 3,960 | **[3,936](../schemes_all_438/RECORD_15x19x24_m3936_Z.json.gz)** | 24 | `Z` | 2.812257 | None |
| 15 × 19 × 25 | 4,216 | **[4,169](../schemes_all_438/RECORD_15x19x25_m4169_Z.json.gz)** | 47 | `Z` | 2.818765 | [4,212 products](../schemes_all_438/RECORD_15x19x25_m4212_ZT.json.gz) |
| 15 × 19 × 26 | 4,388 | **[4,347](../schemes_all_438/RECORD_15x19x26_m4347_Z.json.gz)** | 41 | `Z` | 2.820435 | None |
| 15 × 19 × 28 | 4,659 | **[4,566](../schemes_all_438/RECORD_15x19x28_m4566_Z.json.gz)** | 93 | `Z` | 2.813583 | [4,650 products](../schemes_all_438/RECORD_15x19x28_m4650_ZT.json.gz) |
| 15 × 19 × 29 | 4,835 | **[4,799](../schemes_all_438/RECORD_15x19x29_m4799_Z.json.gz)** | 36 | `Z` | 2.819190 | None |
| 15 × 19 × 31 | 5,131 | **[5,116](../schemes_all_438/RECORD_15x19x31_m5116_ZT.json.gz)** | 15 | `ZT` | 2.819617 | None |
| 15 × 19 × 32 | 5,253 | **[5,196](../schemes_all_438/RECORD_15x19x32_m5196_Z.json.gz)** | 57 | `Z` | 2.814905 | None |
| 15 × 20 × 23 | 4,024 | **[4,013](../schemes_all_438/RECORD_15x20x23_m4013_ZT.json.gz)** | 11 | `ZT` | 2.816054 | None |
| 15 × 20 × 31 | 5,316 | **[5,226](../schemes_all_438/RECORD_15x20x31_m5226_ZT.json.gz)** | 90 | `ZT` | 2.810774 | None |
| 15 × 20 × 32 | 5,440 | **[5,430](../schemes_all_438/RECORD_15x20x32_m5430_ZT.json.gz)** | 10 | `ZT` | 2.813570 | None |
| 15 × 23 × 28 | 5,539 | **[5,511](../schemes_all_438/RECORD_15x23x28_m5511_ZT.json.gz)** | 28 | `ZT` | 2.816501 | None |
| 15 × 23 × 29 | 5,747 | **[5,737](../schemes_all_438/RECORD_15x23x29_m5737_ZT.json.gz)** | 10 | `ZT` | 2.818861 | None |
| 15 × 23 × 31 | 6,105 | **[6,072](../schemes_all_438/RECORD_15x23x31_m6072_ZT.json.gz)** | 33 | `ZT` | 2.816949 | None |
| 15 × 23 × 32 | 6,289 | **[6,260](../schemes_all_438/RECORD_15x23x32_m6260_ZT.json.gz)** | 29 | `ZT` | 2.817168 | None |
| 15 × 25 × 26 | 5,634 | **[5,614](../schemes_all_438/RECORD_15x25x26_m5614_ZT.json.gz)** | 20 | `ZT` | 2.819705 | None |
| 15 × 25 × 29 | 6,188 | **[6,185](../schemes_all_438/RECORD_15x25x29_m6185_ZT.json.gz)** | 3 | `ZT` | 2.817842 | None |
| 15 × 25 × 31 | 6,585 | **[6,529](../schemes_all_438/RECORD_15x25x31_m6529_ZT.json.gz)** | 56 | `ZT` | 2.815113 | None |
| 15 × 26 × 28 | 6,251 | **[6,168](../schemes_all_438/RECORD_15x26x28_m6168_ZT.json.gz)** | 83 | `ZT` | 2.815702 | None |
| 15 × 26 × 31 | 6,830 | **[6,800](../schemes_all_438/RECORD_15x26x31_m6800_Z.json.gz)** | 30 | `Z` | 2.816346 | None |
| 15 × 26 × 32 | 7,038 | **[6,996](../schemes_all_438/RECORD_15x26x32_m6996_ZT.json.gz)** | 42 | `ZT` | 2.815905 | None |
| 15 × 28 × 31 | 7,266 | **[7,134](../schemes_all_438/RECORD_15x28x31_m7134_ZT.json.gz)** | 132 | `ZT` | 2.809500 | None |
| 15 × 29 × 29 | 7,107 | **[7,096](../schemes_all_438/RECORD_15x29x29_m7096_ZT.json.gz)** | 11 | `ZT` | 2.817205 | None |
| 15 × 29 × 31 | 7,555 | **[7,488](../schemes_all_438/RECORD_15x29x31_m7488_ZT.json.gz)** | 67 | `ZT` | 2.814411 | None |
| 15 × 29 × 32 | 7,761 | **[7,672](../schemes_all_438/RECORD_15x29x32_m7672_ZT.json.gz)** | 89 | `ZT` | 2.812679 | None |
| 15 × 31 × 31 | 8,014 | **[7,980](../schemes_all_438/RECORD_15x31x31_m7980_ZT.json.gz)** | 34 | `ZT` | 2.814746 | None |
| 15 × 31 × 32 | 8,185 | **[8,088](../schemes_all_438/RECORD_15x31x32_m8088_ZT.json.gz)** | 97 | `ZT` | 2.809643 | None |
| 16 × 18 × 19 | 3,204 | **[3,144](../schemes_all_438/RECORD_16x18x19_m3144_ZT.json.gz)** | 60 | `ZT` | 2.806859 | None |
| 16 × 19 × 19 | 3,408 | **[3,396](../schemes_all_438/RECORD_16x19x19_m3396_Z.json.gz)** | 12 | `Z` | 2.816043 | None |
| 16 × 19 × 21 | 3,738 | **[3,708](../schemes_all_438/RECORD_16x19x21_m3708_Z.json.gz)** | 30 | `Z` | 2.813971 | None |
| 16 × 19 × 30 | 5,209 | **[5,196](../schemes_all_438/RECORD_16x19x30_m5196_ZT.json.gz)** | 13 | `ZT` | 2.814905 | None |
| 16 × 21 × 25 | 4,836 | **[4,818](../schemes_all_438/RECORD_16x21x25_m4818_ZT.json.gz)** | 18 | `ZT` | 2.815447 | None |
| 16 × 21 × 29 | 5,574 | **[5,539](../schemes_all_438/RECORD_16x21x29_m5539_ZT.json.gz)** | 35 | `ZT` | 2.815501 | None |
| 16 × 21 × 31 | 5,926 | **[5,844](../schemes_all_438/RECORD_16x21x31_m5844_ZT.json.gz)** | 82 | `ZT` | 2.812586 | None |
| 16 × 23 × 30 | 6,160 | **[6,105](../schemes_all_438/RECORD_16x23x30_m6105_ZT.json.gz)** | 55 | `ZT` | 2.809088 | None |
| 16 × 24 × 31 | 6,549 | **[6,514](../schemes_all_438/RECORD_16x24x31_m6514_ZT.json.gz)** | 35 | `ZT` | 2.807263 | None |
| 16 × 25 × 30 | 6,645 | **[6,582](../schemes_all_438/RECORD_16x25x30_m6582_ZT.json.gz)** | 63 | `ZT` | 2.808180 | None |
| 17 × 20 × 21 | 4,174 | **[4,140](../schemes_all_438/RECORD_17x20x21_m4140_Q.json.gz)** | 34 | `Q` | 2.815737 | None |
| 18 × 20 × 31 | 6,247 | **[6,180](../schemes_all_438/RECORD_18x20x31_m6180_ZT.json.gz)** | 67 | `ZT` | 2.809760 | None |
| 18 × 28 × 31 | 8,541 | **[8,496](../schemes_all_438/RECORD_18x28x31_m8496_Z.json.gz)** | 45 | `Z` | 2.810736 | None |
| 19 × 28 × 30 | 8,781 | **[8,724](../schemes_all_438/RECORD_19x28x30_m8724_Z.json.gz)** | 57 | `Z` | 2.812766 | [8,765 products](../schemes_all_438/RECORD_19x28x30_m8765_ZT.json.gz) |
| 20 × 21 × 31 | 7,222 | **[7,134](../schemes_all_438/RECORD_20x21x31_m7134_ZT.json.gz)** | 88 | `ZT` | 2.809500 | None |
| 20 × 22 × 30 | 7,277 | **[7,266](../schemes_all_438/RECORD_20x22x30_m7266_ZT.json.gz)** | 11 | `ZT` | 2.811231 | None |
| 20 × 23 × 30 | 7,638 | **[7,626](../schemes_all_438/RECORD_20x23x30_m7626_ZT.json.gz)** | 12 | `ZT` | 2.813341 | None |
| 20 × 25 × 27 | 7,540 | **[7,500](../schemes_all_438/RECORD_20x25x27_m7500_ZT.json.gz)** | 40 | `ZT` | 2.814587 | None |
| 20 × 28 × 31 | 9,525 | **[9,485](../schemes_all_438/RECORD_20x28x31_m9485_Z.json.gz)** | 40 | `Z` | 2.814240 | None |

The [manifest](../all_438_certified_manifest.json) also records oriented dimensions, decompressed JSON hashes, compressed sizes, and equation counts. The [full verification record](../results/README.md) checks every linked decomposition.
