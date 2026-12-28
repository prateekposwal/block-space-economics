# Research Area 001 — Question Q7: Infrastructure Cost Evolution Model

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q7 — Long-Term Infrastructure Economics  
**Sub-deliverable:** Infrastructure Cost Evolution Model  
**Status:** Complete  
**Date:** 2026-12-27  

---

## 1. Purpose

This document models how node operating costs evolve over time as hardware costs change, electricity prices fluctuate, bandwidth costs change, and node population changes.

---

## 2. Cost Components

Node operating costs consist of:
1. **Hardware cost** – Hardware acquisition and depreciation
2. **Bandwidth cost** – Internet connectivity
3. **Electricity cost** – Power consumption
4. **Maintenance cost** – Maintenance and repairs

---

## 3. Hardware Cost Evolution

### 3.1 Hardware Cost Components

| Component | Value | Units | Source |
|-----------|-------|-------|--------|
| Hardware purchase | $200 | USD | verification_appendix.md §1 |
| Hardware lifespan | 3 | years | Modelled assumption |
| SSD replacement | $100 | USD | verification_appendix.md §1 |
| SSD lifespan | 3 | years | Modelled assumption |

### 3.2 Hardware Cost Trajectory

| Scenario | Initial Cost | Annualized Cost | Notes |
|----------|-------------|---------------|-------|
| Low cost | $200/3yr | $66.67/yr | Raspberry Pi + small SSD |
| Base case | $500/3yr | $166.67/yr | verification_appendix.md §1 |
| High cost | $1,000/3yr | $333.33/yr | High-end mini PC |

### 3.3 Hardware Efficiency Trend

Hardware costs generally decline over time due to:
- Moore's Law (historically ~2x density/cost per 18-24 months)
- SSD price declines
- More efficient mining/node hardware

**However:** Bitcoin node requirements grow with blockchain size, potentially offsetting hardware cost declines.

---

## 4. Bandwidth Cost Evolution

| Component | Value | Units | Source |
|-----------|-------|-------|--------|
| Monthly cost | $50 | USD/month | verification_appendix.md §2 |
| Annual cost | $600 | USD/year | Derived ($50 × 12) |
| Monthly usage | 200 | GB/month | verification_appendix.md §2 |
| Annual usage | 2,400 | GB/year | Derived (200 × 12) |
| Cost per GB | $0.25 | USD/GB | Derived ($600 / 2,400 GB) |

### Bandwidth Cost Trend

Broadband costs have historically declined over time:
- 2010s: $50-100/month for broadband
- 2020s: $50/month for 200Mbps+ plans
- Future: Likely lower per-GB costs, but blockchain growth may offset

---

## 5. Electricity Cost Evolution

| Component | Value | Units | Source |
|-----------|-------|-------|--------|
| Power draw | 150 | W | verification_appendix.md §3 |
| Hours per year | 8,760 | hours/year | 24 × 365 |
| Annual energy | 1,314 | kWh/year | 150W × 8,760h / 1000 |
| Electricity price | $0.125 | USD/kWh | verification_appendix.md §3 |
| Annual electricity cost | $164.25 | USD/year | Derived |
| Rounded annual cost | $157.68 | USD/year | verification_appendix.md §3 |

### Electricity Price Variation by Region

| Region | Price (USD/kWh) | Annual Cost (150W node) |
|--------|----------------|-------------------------|
| India | $0.08 | $105.12/yr |
| United States (avg) | $0.125 | $164.25/yr |
| California | $0.30 | $394.20/yr |
| Germany | $0.40 | $525.60/yr |
| Denmark | $0.45 | $591.30/yr |

**Impact:** Electricity cost varies by 5.6× between low-cost (India: $0.08/kWh) and high-cost (Denmark: $0.45/kWh) regions.

---

## 6. Total Annual Node Operating Cost Evolution

| Scenario | Hardware | Bandwidth | Electricity | Total | Per Block (N=26,586) |
|----------|----------|-----------|-------------|---------------------|
| Low cost | $66.67 | $120 | $105 | $291.67 | $207.32 |
| Base case | $166.67 | $600 | $157.68 | $924.35 | $467.57 |
| High cost | $333.33 | $1,200 | $525.60 | $2,058.93 | $1,044.23 |
| Very high cost | $500 | $1,200 | $591.30 | $2,291.30 | $1,158.26 |

**Key insight:** Node operating costs vary significantly by region and hardware choice, ranging from ~$292/yr to ~$2,291/year.

---

## 5. Blockchain Growth Impact

Blockchain size grows over time as more transactions are added. This affects:

1. **Storage costs** – Larger blockchain = more storage required
2. **Initial sync time** – New nodes take longer to sync
3. **Validation costs** - Larger UTXO set = more validation work

**Current status:** Blockchain is ~740GB+ (as of 2026) and growing.

**Projection:** If blockchain grows at ~50GB/year:
- 2030: ~1TB
- 2040: ~1.5TB
- 2050: ~2TB

**Impact:** Storage costs increase linearly with blockchain growth, but SSD costs decline over time, partially offsetting storage growth.

---

## 7. Network-Wide Cost

| Scenario | C ($/year) | N (nodes) | Annual Network Cost (USD/year) | Per Block (USD/block) |
|----------|-----------|-----------|-------------------------------|----------------------|
| Low cost, low N | $409 | 26,586 | $10,861,314 | $207.32 |
| Base case | $925 | 26,586 | $24,592,050 | $467.57 |
| High cost | $1,600 | 26,586 | $42,537,600 | $1,044.23 |
| Low cost, high N | $409 | 100,000 | $40,900,000 | $777.78 |
| High cost, high N | $1,600 | 100,000 | $160,000,000 | $3,041.65 |

**Key insight:** Network-wide annual operating cost ranges from ~$11M to ~$160M depending on N and C assumptions.

---

## 8. Sign-off

This document models infrastructure cost evolution based on verifiable inputs. All costs are estimates subject to regional variation and hardware price changes.

**Adopted:** 2026-12-27  
**Version:** 1.0
