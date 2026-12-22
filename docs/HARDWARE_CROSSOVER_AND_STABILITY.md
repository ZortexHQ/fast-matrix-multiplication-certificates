# Hardware Crossover, Data Movement, and Numerical Stability Evaluation

This technical note evaluates representative schemes from our pure-integer corpus and `<4,4,4:48>` bilinear programs on Apple M5 Max (`Mac17,6`, 18-core ARMv9 SME2 CPU, 40-core Metal 4 GPU with per-core tensor accelerators, 128 GiB unified memory). All timings and error metrics were measured after exact integer startup self-tests.

---

## 1. Arithmetic Operation Counts and Constructive Ablation

Table 1 compares multiplication counts, linear-combination additions, non-unit constant multiplications, and absolute coefficient growth proxies across classical GEMM, 1-level and 2-level Strassen-Winograd, our ternary `<16,18,19>` schemes (`3,144` and `4,176` products), and `<4,4,4:48>` dyadic straight-line programs.

| Scheme | Base Format | Products | Product Reduction | Additions | Non-Unit Scales | Abs Growth Proxy |
|---|---|---:|---:|---:|---:|---:|
| Classical GEMM | `<16,18,19>` | 5,472 | 1.000x | 5,168 | 0 | 18 |
| Zortex 1-Level Outer + GEMM Inner (`Arm B`) | `<16,18,19>` | 4,176 | 1.310x | 15,140 | 0 | — |
| Zortex 2-Level Ternary (`Arm C`) | `<16,18,19>` | 3,144 | 1.740x | 48,188 | 0 | 283,680 |
| Zortex 2-Level CSE-Reduced Ternary (`Arm D2`) | `<16,18,19>` | 3,144 | 1.740x | 30,570 | 0 | 29,134 |
| Strassen-Winograd 1-Level (`Arm D1`) | `<2,2,2>` | 7 | 1.143x | 15 | 0 | 12 |
| Strassen-Winograd 2-Level (`Arm D1`) | `<4,4,4>` | 49 | 1.306x | 165 | 0 | 144 |
| Square `16ALT` Dyadic SLP ([4x4x4_48_16ALT](formulas/4x4x4_48_16ALT/README.md)) | `<4,4,4>` | 48 | 1.333x | 168 (+34 CoB) | 4 (`/2` exact) | 474 |

Across the 150 primary survivors audited against matched Drevet-Islam-Schost (`DrIsSc09`) block-substitution pools, 111 bounds match permuted uneven block substitution identically, 38 improve further via proportional factor-pair merging (`reduce_duplicate_pairs`), and 1 improves solely via uneven coordinate transfer.

---

## 2. Wall-Clock Crossover, Stage Timings, and Memory Traffic

Reducing scalar products by `1.740x` (`5,472 -> 3,144` on `<16,18,19>`) raises pre/post-addition counts to `30,570-48,188` and requires temporary tile packing and scattering buffers. As a result, rank-minimized large-base schemes lose to vendor GEMM at small tile sizes and on bandwidth-bound GPU launches, and cross over only once leaf submatrix arithmetic dominates packing DRAM traffic.

### 2.1 Single-Threaded vs. Multi-Threaded ARMv9 SME2 CPU (`<16,18,19>`)

| Mode / Precision | Tile `b` | Matrix Dimensions | Vendor GEMM (ms) | Strassen 1L / 2L (ms) | Zortex `Arm B` 4,176p (ms / speedup) | Zortex `Arm D2` 3,144p (ms / speedup) | `Arm D2` Pack / Leaf / Scatter (ms) | `Arm D2` Scratch / Est. DRAM (MB) |
|---|---:|---|---:|---|---:|---:|---|---:|
| `1T FP32` | 32 | `512x576x608` | 0.22 | 0.48 / 0.96 | 1.79 (`0.125x`) | 5.81 (`0.039x`) | 2.7 / 2.0 / 1.0 | 3.3 / 82.8 |
| `1T FP32` | 128 | `2048x2304x2432` | 20.65 | 24.14 / 29.91 | 89.90 (`0.230x`) | 124.37 (`0.166x`) | 77.3 / 27.4 / 26.4 | 52.7 / 1,324.4 |
| `MT FP32` | 64 | `1024x1152x1216` | 2.88 | 4.07 / 6.57 | 3.00 (`0.962x`) | 4.72 (`0.611x`) | 2.3 / 1.2 / 0.9 | 34.3 / 331.1 |
| `MT FP32` | 128 | `2048x2304x2432` | 27.53 | 29.18 / 38.07 | **17.99 (`1.530x`)** | **22.88 (`1.203x`)** | 10.2 / 8.2 / 4.5 | 137.2 / 1,324.4 |
| `MT FP32` | 256 | `4096x4608x4864` | 225.48 | 226.02 / 244.34 | **195.74 (`1.152x`)** | **186.06 (`1.212x`)** | 92.8 / 69.1 / 26.3 | 364.5 / 5,297.5 |
| `MT FP32` | 512 | `8192x9216x9728` | 1,657.11 | 1,468.39 / 1,443.71 | **1,434.04 (`1.156x`)** | **1,201.65 (`1.379x`)** | 552.7 / 861.0 / 123.6 | 1,458.0 / 21,190.0 |
| `MT FP64` | 64 | `1024x1152x1216` | 11.06 | 12.20 / 15.36 | **7.81 (`1.417x`)** | **9.24 (`1.198x`)** | 4.2 / 3.2 / 1.9 | 68.6 / 662.2 |
| `MT FP64` | 128 | `2048x2304x2432` | 121.98 | 115.82 / 115.98 | **68.44 (`1.782x`)** | **62.12 (`1.964x`)** | 23.1 / 28.6 / 8.9 | 274.5 / 2,648.8 |
| `MT FP64` | 256 | `4096x4608x4864` | 805.63 | 844.82 / 754.44 | **503.64 (`1.600x`)** | **578.95 (`1.392x`)** | 211.5 / 309.3 / 58.2 | 729.0 / 10,595.0 |

**Why single-thread loses while multi-thread crosses over:** On Apple Silicon, a single thread invoking `Accelerate` (`cblas_sgemm`/`cblas_dgemm`) already drives the shared hardware AMX/SME2 matrix coprocessor near peak throughput, whereas scalar/SIMD pack and scatter loops remain bottlenecked on one CPU core. Parallelizing pack, independent leaf GEMMs, and scatter across all performance cores hides linear-combination bandwidth starting at `1024x1152x1216` (FP64) and `2048x2304x2432` (FP32). Notice also that at medium tiles (`b=128` FP32 and `b=256` FP64), the 1-level `4,176`-product `Arm B` (`15,140` adds) beats the lower-rank `3,144`-product `Arm C`/`D2` (`30,570-48,188` adds) because cutting `15,430+` block additions saves more memory time than saving `1,032` leaf GEMMs.

---

## 3. Numerical Stability, Diagonal Equilibration, and `Ozaki-II` INT8 CRT

### 3.1 Floating-Point Error Growth and Power-of-2 Equilibration

Bilinear algorithms sum submatrix entries of wildly different magnitudes into shared linear forms, losing significance on graded ill-conditioned inputs (`graded_1e6` and `graded_3sided_1e12` vs. a 106-bit Ogita-Rump-Oishi `Dot2` reference):

- **Uniform / Gaussian (`FP32`, `128x128x128` `<4,4,4:48>`):** Raw max-entry error stays at `1.18e-06` to `1.64e-06` (relative Frobenius `7.68e-07` to `9.42e-07`).
- **Graded $\kappa = 10^6$ (`FP32`, `<4,4,4:48>`):** Raw max-entry error blows up to **`4.72e+02`** (relative Frobenius `2.03e+02`). Applying exact mantissa-preserving power-of-2 inner/outer diagonal equilibration (`frexp`/`ldexp`, zero rounding error in scaling) restores max-entry error to **`1.13e-06` (CPU) / `1.14e-06` (GPU)** (`3sided_pow2` on `<16,18,19>` `Arm D2` holds FP32 max-entry error at `1.52e-06` and relative Frobenius at `1.78e-06`).
- **Equilibration Wall-Time Cost:** On GPU (`FP32`), diagonal power-of-2 equilibration adds `0.24-1.13 ms` (`5.95%-9.69%` relative to 2-level FMM at `b=64..256`). On CPU (`FP32`), extra passes over $A$ and $B$ cost `4.94-69.59 ms` (`40.28%-112.18%` of FMM runtime), erasing small-matrix CPU gains when conditioning is unknown.

### 3.2 Exact `Ozaki-II` INT8 Chinese Remainder Theorem Execution ($\kappa = 10^{12}$)

Before our $\mathbb{Q} \to \mathbb{Z}$ promotion, all 58 formerly rational schemes had prime denominator support $S \subseteq \{2, 3, 5\}$ (`144,479` fractional entries). Projecting $\mathbb{Z}[1/30] \to \mathbb{Z}/m_\ell \mathbb{Z}$ across $L = 18$ coprime `Ozaki-II` primes $m_\ell \in [157, 251]$ maps every rational coefficient (`1/2, 1/3, 1/4, 1/5`) to an exact centered `int8_t` residue in $[-125, +125]$ with zero dynamic-range growth, executing leaf products on Metal 4 INT8 tensor units (`mpp::tensor_ops::matmul2d`):

| Matrix Distribution ($\kappa = 10^{12}$) | CPU `cblas_dgemm` Max Error | Raw FP64 Rational FMM Max Error | `Ozaki-II` INT8 CRT Rational FMM Max Error | CRT Residue Mismatches |
|---|---:|---:|---:|---:|
| `graded_3sided_1e12` (`<4,4,4:48>`) | `118,716` ULPs | `2.02e+21` ULPs | **`0.00` ULPs** | `0 / 73,728` |
| `graded_rowcol_1e12` (`<2,5,7:55>`, denoms `3,5`) | — | `6.19e+20` ULPs | **`0.00` ULPs** | `0 / 64,512` |

**Wall-Clock Throughput at $N = 8192$ ($L = 18$ CRT channels, exact FP64 $\le 1$ ULP):**
- **Metal 4 `Ozaki-II` Strassen `<2,2,2:7>`:** `682.96 ms` (**`1.61 TFLOPS`** exact FP64), edging Classical `Ozaki-II` (`697.36 ms`, `1.58 TFLOPS`) and running **`4.33x` faster** than 18-core CPU `cblas_dgemm` (`2,959.23 ms`, `0.37 TFLOPS`).
- **Metal 4 `Ozaki-II` 1-Level `168`-Op `16ALT` `<4,4,4:48>`:** `791.81 ms` (`1.39 TFLOPS`, `0.881x` vs. Classical `Ozaki-II`, rising monotonically from `0.675x` at $N=1024$ to `0.881x` at $N=8192$) because 18-channel modular pack/unpack memory traffic still exceeds the `25%` leaf-GEMM saving below $N = 16384$.
