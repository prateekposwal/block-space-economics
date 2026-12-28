# Research Area 001 — Question Q6: Sensitivity Analysis

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q6 — Node Operating Costs and Population Uncertainty  
**Sub-deliverable:** Sensitivity Analysis  
**Status:** Complete  
**Date:** 2026-12-27  

---

## 1. Purpose

This document analyzes how SCCR-A changes when individual inputs (C and N) are varied. SCCR-A = fee_USD / L_net where L_net = C × N / R_blocks. Since SCCR-A is inversely proportional to both C and N, small changes in these inputs can dramatically change the result.

---

## 2. Sensitivity to Node Count (N)

SCCR-A = fee_USD / (C × N / R_blocks)

With C=$925/year, fee=$1,354.28/block, R_blocks=52,596:

| N (nodes) | L_net (USD/block) | SCCR-A | Factor vs Baseline | Below 1.0? |
|-----------|-------------------|--------|-------------------|------------|
| 10,000 | 175.87 | 7.7005 | 2.66× | No |
| 20,000 | 351.74 | 3.8503 | 1.33× | No |
| 26,586 (baseline) | 467.57 | 2.8965 | 1.00× | No |
| 50,000 | 879.34 | 1.5401 | 0.53× | No |
| 78,000 | 1,371.20 | 0.9878 | 0.34× | **Yes** |
| 100,000 | 1,758.69 | 0.7701 | 0.27× | **Yes** |
| 150,000 | 2,638.03 | 0.5136 | 0.18× | **Yes** |
| 200,000 | 3,517.38 | 0.3851 | 0.13× | **Yes** |
| 500,000 | 8,793.44 | 0.1540 | 0.05× | **Yes** |

**Critical finding:** SCCR-A crosses below 1.0 at N ≈ 78,000 nodes. Since the true node population is unknown and the measured 26,586 is explicitly labeled as a lower bound, the true SCCR-A could be below 1.0 if the true node population exceeds ~78,000.

---

## 3. Sensitivity to Node Operating Cost (C)

With N=26,586, fee=$1,354.28/block, R_blocks=52,596:

| C ($/year) | L_net (USD/block) | SCCR-A | Factor vs Baseline | Below 1.0? |
|------------|-------------------|--------|-------------------|------------|
| 400 | 201.89 | 6.7079 | 2.31× | No |
| 600 | 302.83 | 4.4720 | 1.54× | No |
| 925 (baseline) | 467.57 | 2.8965 | 1.00× | No |
| 1,200 | 606.57 | 2.2327 | 0.77× | No |
| 1,354 | 682.64 | 1.9839 | 0.68× | No |
| 1,500 | 758.69 | 1.7861 | 0.62× | No |
| 2,000 | 1,011.64 | 1.3386 | 0.46× | No |
| 2,500 | 1,264.55 | 1.0709 | 0.37× | No |
| 2,709 | 1,354.28 | 1.0000 | 0.35× | Borderline |
| 3,000 | 1,437.52 | 0.9421 | 0.33× | **Yes** |
| 5,000 | 2,396.21 | 0.5651 | 0.19× | **Yes** |

**Critical finding:** SCCR-A crosses below 1.0 at C ≈ $2,709/year. Since C=$925/year is a component sum estimate (not a measured bill), actual node costs could easily exceed this threshold, particularly in high-cost regions or with higher-end hardware.

---

## 8. Combined Sensitivity (C × N)

Since SCCR-A = fee_USD × R_blocks / (C × N), it depends on the product C × N:

| Scenario | C ($/yr) | N (nodes) | C × N (USD/yr × nodes) | L_net (USD/block) | SCCR-A | Below 1.0? |
|----------|----------|-----------|----------------------|-------------------|----------|
| Baseline | 925 | 26,586 | 245,920,500 | 467.57 | 2.8965 | No |
| Conservative | 500 | 50,000 | 25,000,000 | 47.62 | 28.4215 | No |
| High cost | 2,000 | 26,586 | 53,172,000 | 1,011.64 | 1.3386 | No |
| High N | 925 | 100,000 | 9,250,000 | 1,758.69 | 0.7701 | **Yes** |
| Both high | 2,000 | 100,000 | 200,000,000 | 3,817.38 | 0.3548 | **Yes** |
| Conservative high N | 500 | 150,000 | 75,000,000 | 1,428.57 | 0.9480 | **Yes** |
| Conservative high C | 1,500 | 50,000 | 75,000,000 | 1,428.57 | 0.9480 | **Yes** |

**Critical finding:** Multiple combinations of C and N produce SCCR-A < 1.0. The baseline SCCR-A=2.8965 is not robust to plausible changes in C and N.

---

## 8. B_double Sensitivity Summary

| Variable | Baseline | Range Tested | SCCR-A Range | Crossing Point |
|----------|----------|--------------|--------------|----------------|
| C ($/year) | 925 | 400 – 5,000 | 6.7079 – 0.5651 | C > $2,709/year |
| N (nodes) | 26,586 | 10,000 – 500,000 | 7.7005 – 0.1540 | N > 78,000 nodes |
| C × N product | 245,920,500 | 25M – 200M | 28.4215 – 0.3548 | C×N > 53,172,000 |

**Key insight:** SCCR-A depends on the product C × N, not C or N individually. The baseline product is C × N = 245,920,500 (USD/year × nodes). SCCR-A crosses below 1.0 when C × N > fee_USD × R_blocks = $1,354.28 × 52,596 = $71,198,522 (USD/year × nodes).

**Current margin:** C × N = 245,920,500 vs threshold = 71,198,522. The threshold is 3.43× higher than the current value. However, if N triples (to ~78,000) or C triples (to ~$2,709/year), SCCR-A drops below 1.0.

---

## 8. Sign-off

This sensitivity analysis shows that SCCR-A = 2.8965 is robust to small changes in C and N but fragile to large changes. Since both C and N are uncertain (C is an estimate, N is a lower bound), the true SCCR-A could be substantially lower than 2.8965.

**Adopted:** 2026-12-27  
**Version:** 1.0
