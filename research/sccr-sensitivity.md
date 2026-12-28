# SCCR sensitivity, confidence intervals, and a stress test

<!-- seo-title: SCCR Sensitivity Bands and Confidence Intervals -->

**BSAHI — SCCR hardening (P2)**
*Refreshed: 2026-12-29 · Instrument: `tools/research/sccr_sensitivity.py` · Data: `data/sccr_sensitivity.json`*

> **Methodology and series break (2026-12-29).** This page was regenerated
> under **model-spec v2.1.3 (annual allocation)**: `L_net = N × C / R_blocks`,
> with no storage-horizon multiplier. The superseded v2.1.1 formula
> (`L_net = N × T × C / R_blocks`) multiplied by T=10 in error, understating
> the ratio tenfold (old baseline 0.2896 vs canonical SCCR-A 2.8965 on the
> same frozen sample). The assumption grid is now **N × C (9 combinations)**
> over the same N and C ranges as the old N × T × C grid — the T axis is
> dropped, not replaced; fee variation is covered empirically by the
> per-block distribution below. Levels and below-1× shares (old: 23/27) are
> **not comparable across this break** and the old figures must not be quoted
> as current.

## Headline

The current reading is **SCCR-A {{SCCR_UB}}** — an **upper bound**, for the reason below ({{SCCR_DATE}}, {{SCCR_BLOCKS}} blocks, N={{N}}, C=${{C}}, L_net=${{L_NET_D}}/block, model-spec v{{SCCR_SPEC}}; T does not enter the formula).
Across the N × C assumption grid the index spans **0.4749 – 14.2459** (median 2.8965, the baseline cell), and is
**below 1.0 in 2 of 9 combinations (22.2%)** and at or above 1.0 in 7 of 9 (77.8%) — it crosses below 1.0 only at the high-N / high-C corner (N=100,000 with C=$925 or $1,500), because a larger assumed cost base lowers the ratio.

**The node count N dominates the uncertainty** (10.0× across the tested range, vs 3.0× for C), so the honest
statement is "at the measured reachable-node floor, fees cover about 2.9× the modelled annual storage cost; SCCR-A falls below 1× only if the true validating population is far above that floor (or per-node cost far above baseline), and N is the dominant unknown".

## Why the sensitivity is exact, not simulated

The SCCR-A is analytic in its assumptions:

```
R_blocks = 365.25 × 24 × 6               (blocks/year)
cb       = C / (B_block × R_blocks)       (USD/byte/year)
L_node   = B_block × cb = C / R_blocks    (annual allocated cost / node / block)
L_net    = N × C / R_blocks               (USD/block)
SCCR-A   = fee_USD_per_block / L_net
```

C is already an **annual** cost, so the storage horizon T cancels in the annual allocation and does not enter — multiplying by T was the superseded v2.1.1 error.
So SCCR-A is **inverse-linear in N and C** (it falls as either rises), and linear in the fee. The bands are exact for the stated ranges; no Monte-Carlo approximation is needed for the *grid*. (A bootstrap is
used only for the *distribution* CI below, where it is the right tool.)

## 1. Assumption grid (N × C)

Same N and C ranges as the superseded grid; the erroneous T axis is dropped (see the series-break note above), leaving 9 combinations. The baseline cell (N=26,586, C=$925) reproduces the canonical reading exactly.

| N (nodes) | C (USD/yr) | L_net (USD/block) | SCCR-A | vs 1× |
|---|---|---|---|---|
| 10,000 | $500 | $95.06 | **14.2459** | **above** |
| 10,000 | $925 | $175.87 | **7.7005** | **above** |
| 10,000 | $1,500 | $285.19 | **4.7486** | **above** |
| 26,586 | $500 | $252.74 | **5.3584** | **above** |
| **26,586** | **$925** | **$467.57** | **2.8965** | **above (baseline)** |
| 26,586 | $1,500 | $758.21 | **1.7861** | **above** |
| 100,000 | $500 | $950.64 | **1.4246** | **above** |
| 100,000 | $925 | $1,758.69 | **0.7701** | below |
| 100,000 | $1,500 | $2,851.93 | **0.4749** | below |

Reading the grid: SCCR-A **falls** as N rises (down each C column) and as C rises (across each N row). It is below 1× only where the assumed cost base is largest — N=100,000 combined with C ≥ $925.

## 2. Distribution and confidence interval

From the frozen reproduction capture — **155 real blocks** (2026-12-27, model-spec v2.1.3; not a model):

| statistic | value |
|---|---|
| mean | 2.89645 |
| median | 2.326312 |
| IQR | 1.394411 – 3.555252 |
| P5–P95 | 0.826618 – 7.018868 |
| min–max | 0.590356 – 12.947532 |
| blocks below 1× | 17/155 (11.0%) |
| **bootstrap 95% CI for the mean** | **2.564566 – 3.258589** |

The bootstrap CI (10,000 resamples, fixed seed) sits entirely above 1×: on this frozen sample the mean fee coverage of the modelled annual storage cost is above parity, while about one block in nine individually falls below 1×.

## 3. Stress test — which assumption dominates

Moving one assumption across its tested range, the other held at baseline (SCCR-A falls as the assumption rises):

| assumption | range tested | SCCR-A at low | SCCR-A at high | spread |
|---|---|---|---|---|
| N | 10,000–100,000 | 7.7005 | 0.7701 | **10.0×** |
| C | $500–$1,500 | 5.3584 | 1.7861 | **3.0×** |

**Verdict:** SCCR-A is below 1.0 in 2/9 combinations (N=100,000, C=$925; N=100,000, C=$1,500) and at or above 1.0 in 7/9; it crosses below 1.0 only at the high-N / high-C corner (a larger assumed cost base lowers the ratio). N dominates the uncertainty.

## Reproduction (copy-paste)

```bash
# the full sensitivity + CI + stress test, deterministic
python3 tools/research/sccr_sensitivity.py
# the per-block reproduction that feeds the distribution (JS = Python = C)
bash research/reproduce/cross_check.sh
```

The script reads `data/sccr.json` (the dated reading) and the frozen kit output,
so both the grid and the CI are reproducible from the repository alone.


## Unpublicised-node sensitivity (baseline = strict floor)

Baseline `N = 26,586` is **Grade B** (measured reachable). Unpublicised nodes are **Grade D** and excluded from the index; they are shown here as an explicit band. Excluding them makes `L_net` a lower bound and SCCR-A an upper bound — the baseline is **conservative**. SCCR-A falls as the assumed total N rises, crossing 1× between N=50,000 and N=80,000 on this fee sample.

| N | layer | L_net (USD/block) | SCCR-A | fee coverage | externality vs baseline |
|---:|---|---:|---:|---:|---:|
| 26,586 | B | $467.57 | 2.8965 | 289.6% | 1.00× |
| 32,000 | C | $562.78 | 2.4064 | 240.6% | 1.20× |
| 50,000 | D | $879.34 | 1.5401 | 154.0% | 1.88× |
| 80,000 | D | $1,406.95 | 0.9626 | 96.3% | 3.01× |
| 100,000 | D | $1,758.69 | 0.7701 | 77.0% | 3.76× |
| 150,000 | D | $2,638.03 | 0.5134 | 51.3% | 5.64× |
| 200,000 | D | $3,517.38 | 0.3850 | 38.5% | 7.52× |
| 265,860 | D | $4,675.65 | 0.2896 | 29.0% | 10.00× |

(The N=265,860 row's 0.2896 equals the superseded v2.1.1 baseline numerically — a 10× larger assumed population and the old erroneous ×T=10 multiplier have the same arithmetic effect; the two must not be conflated.)

**What the baseline means.** `N = 26,586` is the **observed reachable** population. Because SCCR-A = fees ÷ (N × cost), any additional cost-bearing node (private, NAT'd, Tor-hidden) enlarges the denominator and **lowers** SCCR-A. The measured floor is therefore an **upper bound** — `SCCR-A ≤ 2.8965` — and the externality is a **lower bound**. This holds unconditionally: it requires only that non-listening nodes bear *some* positive cost, not that they match the per-node cost model.

### Population scenarios — a band, not a measured total

The figures below are **scenarios**, and they are deliberately not presented as an established interval. `~265,860` is *not a measured Bitcoin node count*: it applies a **historical 9:1 private-to-public topology assumption** to today's observed reachable population.

{{TABLE:population_scenarios}}

> **The ~265,860 scenario is not a measured node count.** It applies a historical (2019) 9:1 private-to-public topology assumption to today's observed reachable population. BSAHI does not treat it as the current total-node count, and it does not revise the primary `N`. Erlay's "private" is defined by connectivity (no inbound), which approximates — but is not identical to — this project's unobservable quantity C.

**Literature source.** Erlay: Efficient Transaction Relay for Bitcoin (Naumenko, Maxwell, Wuille, Fedorova, Beschastnikh; CCS'19 / arXiv:1905.10518) reports **private:public ≈ 9:1** for the network at the time (6,000 public + 54,000 private). It is a topology parameter from a simulation, not a census. Note the public set has since grown from ~6,000 to 26,586 — assuming private grew proportionally is **unjustified**, so if anything the ratio has likely compressed.

### The open research question (and how to close it)

> **Can BSAHI empirically estimate the ratio between independently reachable/listening nodes and non-listening/private nodes — and does the historical 9:1 assumption still hold in 2026?**

The evidence ladder, with the rung that promotes each level:

| Rung | Estimate | Grade | How it is promoted |
|---|---|---|---|
| 1 | Observed reachable `N = 26,586` | B | — (measured) |
| 2 | Historical prior (9:1) | D | cite only; never the headline |
| 3 | Estimator `R = P·(i/o − 1)` from a reachable node | B–C | measure a typical node's inbound count `i` |
| 4 | Cross-validated (crawler + addrman + inbound agree) | A | independent agreement |

The estimator yields a **falsifiable prediction**: Erlay's 9:1 is algebraically equivalent to a typical listening node holding **`i ≈ 80`** inbound connections (`R/P = i/o − 1` with `o = 8`). Measuring `i` either corroborates the 2019 ratio on 2026 data or shows the network has become far more listening-heavy (i ≈ 20–40 ⇒ ratio 1.5:1–4:1). See `research/private-population-estimator.md`.

> The baseline infrastructure size (N = 26586) is a strict empirical floor. Because non-listening, private and Tor-hidden validating nodes cannot be audited with Grade B certainty, they are excluded from the primary index. However, because every hidden node independently bears the replication and validation burden, their exclusion means the true network-wide storage externality (L_net) is higher — and the localized fee coverage (SCCR-A) lower — than reported. The baseline is therefore conservative.

## What this does and does not claim

- **Does:** quantify exactly how the index moves with each assumption; give a
  legitimate CI for the mean of the measured per-block sample.
- **Does not:** describe the population of all blocks (the CI is for the sample
  mean), or claim an SCCR-A point estimate independent of N — N is the dominant
  unknown, and that is stated, not hidden.
