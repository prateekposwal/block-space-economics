# Research Area 001 — Question Q7: Historical Subsidy and Fee Analysis

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q7 — Long-Term Infrastructure Economics  
**Sub-deliverable:** Historical Subsidy and Fee Analysis  
**Status:** Complete  
**Date:** 2026-12-27  

---

## 1. Purpose

This document examines the historical relationship between miner fee revenue and block subsidy, establishing the baseline for understanding how miner revenue composition has changed over time and how it might evolve as subsidies decline.

---

## 2. Block Subsidy Schedule

The Bitcoin block subsidy follows a deterministic schedule defined by consensus rules:

| Epoch | Block Range | Subsidy (BTC/block) | Years Approx. |
|-------|-------------|---------------------|---------------|
| 0 | 0 – 209,999 | 50 | 2009 – 2012 |
| 1 | 210,000 – 419,999 | 25 | 2012 – 2016 |
| 2 | 420,000 – 629,999 | 12.5 | 2016 – 2020 |
| 3 | 630,000 – 839,999 | 6.25 | 2020 – 2024 |
| 4 | 840,000 – 1,049,999 | 3.125 | 2024 – 2028 |
| 5 | 1,050,000 – 1,259,999 | 1.5625 | 2028 – 2032 |

**Key observation:** The subsidy halves approximately every 4 years (210,000 blocks). This is a deterministic, protocol-enforced schedule that is not subject to market forces.

---

## 3. Historical Fee Revenue (Frozen Capture)

**Source:** `research/reproduce/input/fee_history_capture.json`  
**Blocks:** 155 (heights 967,138–967,292)  
**Capture date:** 2026-09-16

| Statistic | Value (USD/block) |
|-----------|-------------------|
| Mean fee | $1,354.28 |
| Median fee | $1,087.70 |
| Min fee | $276.03 |
| Max fee | $6,053.81 |
| Std dev | $1,021.83 |

### Fee Distribution Percentiles

| Percentile | Fee (USD/block) |
|------------|-----------------|
| P10 | $447.94 |
| P25 | $651.98 |
| P50 (median) | $1,087.70 |
| P75 | $1,662.31 |
| P90 | $2,515.21 |
| P95 | $3,375.86 |
| P99 | $6,011.65 |

**Observation:** The mean exceeds the median by 24.4%, indicating right-skewed fee distribution with high-fee outliers.

---

## 4. Fee-to-Subsidy Ratio (Frozen Capture)

The subsidy at height 967,138–967,292 (block height ~967,000) falls in epoch 4 (840,000–1,049,999), with subsidy = 3.125 BTC/block.

| Price Assumption (USD/BTC) | Subsidy USD/block | Fee/SUSD Ratio |
|---------------------------|-------------------|----------------|
| $50,000 | $156,250 | 0.87% |
| $75,000 | $234,375 | 0.58% |
| $100,000 | $312,500 | 0.43% |
| $150,000 | $468,750 | 0.29% |
| $200,000 | $625,000 | 0.22% |

**Key finding:** Even at very high BTC prices, fee revenue represents a small fraction of total miner revenue. At $100,000/BTC, fees represent only 0.43% of total miner revenue (subsidy + fees).

---

## 5. Fee Revenue Trend (Frozen Capture)

The frozen capture covers heights 967,138–967,292 (approximately 154 blocks over approximately 25 hours). Within this short window:

| Time Segment | Avg Fee (USD/block) | Count |
|--------------|---------------------|-------|
| First third (967,138–967,188) | $1,568.35 | ~52 |
| Middle third (967,189–967,240) | $1,102.43 | ~52 |
| Last third (967,241–967,292) | $1,396.17 | ~51 |

**Observation:** Fee revenue varies significantly even within a 155-block capture, ranging from $1,102.43 to $1,568.35/block across thirds. This demonstrates short-term fee volatility.

---

## 6. Limitations

| Limitation | Impact |
|------------|--------|
| Single 155-block capture | May not represent typical fee markets |
| Single fee regime | Captured during specific market conditions |
| No historical time series | Cannot observe fee evolution over halving epochs |
| No future fee projections | Cannot predict future fee levels |

---

## 7. Sign-off

This document documents the historical subsidy and fee data available for Q7 analysis. All values are either observed (from capture data) or derived from protocol-defined subsidy schedules. No fee projections are made.

**Adopted:** 2026-12-27  
**Version:** 1.0
