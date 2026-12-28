# Research Area 001 — Question Q7: Conditional Economic Scenarios

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q7 — Long-Term Infrastructure Economics  
**Sub-deliverable:** Conditional Economic Scenarios  
**Status:** Complete  
**Date:** 2026-12-27  

---

## 1. Purpose

This document presents conditional economic scenarios for Bitcoin's long-term infrastructure economics. These are **scenarios, not predictions** – they explore "what if" conditions under different assumptions about fee markets, node costs, and node population.

---

## 2. Scenario Framework

Each scenario varies:
- Fee revenue per block
- Node operating cost (C)
- Node population (N)
- BTC/USD price

The key metric tracked is SCCR-A = fee_USD / L_net, where L_net = C × N / R_blocks.

---

## 3. Scenario Definitions

### Scenario A: Low Fee Demand

| Parameter | Value | Assumption |
|-----------|-------|------------|
| Fee revenue | $500/block | Low fee market |
| C | $925/year | Baseline node cost |
| N | 26,586 | Measured reachable nodes |
| BTC price | $100,000 | Moderate price |

**Result:** SCCR-A = $500 / $467.57 = **1.07** (marginally above 1.0)

---

### Scenario B: Moderate Fee Demand

| Parameter | Value | Assumption |
|-----------|-------|------------|
| Fee revenue | $2,500/block | Moderate fee market |
| C | $925/year | Baseline node cost |
| N | 26,586 | Measured reachable nodes |
| BTC price | $100,000 | Moderate price |

**Result:** SCCR-A = $3,000 / $467.57 = **6.42** (comfortably above 1.0)

---

### Scenario C: High Fee Demand

| Parameter | Value | Assumption |
|-----------|-------|------------|
| Fee revenue | $10,000/block | High fee market |
| C | $925/year | Baseline node cost |
| N | 26,586 | Measured reachable nodes |
| BTC price | $100,000 | Moderate price |

**Result:** SCCR-A = $10,000 / $467.57 = **21.39** (well above 1.0)

---

### Scenario D: Infrastructure Cost Escalation

| Parameter | Value | Assumption |
|-----------|-------|------------|
| Fee revenue | $1,354/block | Current average |
| C | $2,000/year | High node costs |
| N | 26,586 | Measured reachable nodes |
| BTC price | $100,000 | Moderate price |

**Result:** SCCR-A = $1,354 / $1,011.64 = **1.34** (still above 1.0)

---

### Scenario E: Combined Adverse Scenario

| Parameter | Value | Assumption |
|-----------|-------|------------|
| Fee revenue | $500/block | Low fee market |
| C | $2,000/year | High node costs |
| N | 100,000 | High node population estimate |
| BTC price | $100,000 | Moderate price |

**Result:** SCCR-A = $500 / $3,817.38 = **0.13** (well below 1.0)

---

## 8. Scenario Summary Table

| Scenario | Fee/block | C ($/yr) | N (nodes) | L_net (USD/block) | SCCR-A | Above 1.0? |
|----------|-----------|----------|-----------|-------------------|----------|
| A: Low fee | $500 | $925 | 26,586 | $467.57 | 1.07 | Yes (barely) |
| B: Moderate fee | $2,500 | $925 | 26,586 | $467.57 | 6.42 | Yes |
| C: High fee | $10,000 | $925 | 26,586 | $467.57 | 21.39 | Yes |
| D: High cost | $1,354 | $2,000 | 26,586 | $1,011.64 | 1.34 | Yes |
| E: Combined adverse | $500 | $2,000 | 100,000 | $3,817.38 | 0.13 | **No** |

---

## 8. Key Findings

1. **Fee revenue is the dominant variable** – A 20× change in fee revenue ($500 → $10,000) changes SCCR-A by 21× (0.13 → 21.39).

2. **Node population has significant impact** – Increasing N from 26,586 to 100,000 reduces SCCR-A by 3.76× at constant C.

3. **Node operating cost has moderate impact** – Increasing C from $925 to $2,000 reduces SCCR-A by 2.16× at constant N.

4. **The combined adverse scenario drives SCCR-A well below 1.0** – At C=$2,000/yr and N=100,000, SCCR-A = 0.35, meaning fees cover only 35% of allocated operating costs.

---

## 7. Limitations

| Limitation | Impact |
|------------|--------|
| Fee scenarios are illustrative | Actual fee revenue depends on market demand |
| C and N are uncertain | Both have significant uncertainty ranges |
| No time dimension | Scenarios are static, not dynamic projections |
| No geographic variation | Uses average C and N, not regional variation |

---

## 8. Sign-off

This document presents conditional economic scenarios for Q7. All scenarios are explicitly labeled as scenarios, not predictions. The analysis shows that SCCR-A is sensitive to both C and N, and can fall below 1.0 under adverse assumptions.

**Adopted:** 2026-12-27  
**Version:** 1.0
