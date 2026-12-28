# Research Area 001 — Question Q6: Hardware and Operating-Cost Evidence Register

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q6 — Node Operating Costs and Population Uncertainty  
**Sub-deliverable:** Hardware and Operating-Cost Evidence Register  
**Status:** Complete  
**Date:** 2026-12-27  

---

## 1. Purpose

This document records every input to the node operating cost calculation (C=$925/year), classifies each input as observed, reconstructed, or modelled, and documents the provenance of each cost component.

No cost figure is presented as measured unless it is backed by direct observation. All estimates are explicitly labelled as estimates.

---

## 2. Cost Component Register

| Component | Symbol | Value (USD/year) | Units | Measurement Type | Source | Confidence |
|-----------|--------|------------------|-------|-----------------|--------|------------|
| Hardware acquisition & depreciation | C_hw | 166.67 | USD/year | Modelled | verification_appendix.md §1 | Modelled estimate |
| Bandwidth | C_bw | 600.00 | USD/year | Modelled (retail proxy) | verification_appendix.md §2 | Modelled estimate |
| Electricity | C_elec | 157.68 | USD/year | Modelled (assumption) | verification_appendix.md §3 | Modelled estimate |
| **Total (C)** | **C** | **925.00** | **USD/year** | **Modelled (component sum)** | **verification_appendix.md** | **Modelled estimate** |

### 2.1 Hardware Cost Component (C_hw = $166.67/year)

**Source:** `research/verification_appendix.md` §1

**Evidence chain:**
1. Bitcoin.org full node requirements: 2GB RAM, 7GB free disk (official documentation)
2. Raspberry Pi 4 8GB: $75 (widely used as full node)
3. 1TB SATA SSD (Samsung 870 EVO): ~$100
4. Bitcoin Core on Raspberry Pi: officially supported

**Calculation:**
- Raspberry Pi 4 8GB + 1TB SSD + power supply + case ≈ $200
- $500/3 years allows for SSD replacement and higher-spec machines
- $500/3yr = $166.67/year
- 10-20% of nodes run on such hardware per bitnodes.io surveys

**Classification:** Modelled estimate  
**Confidence:** Medium — based on retail prices and assumptions about hardware mix  
**Limitations:** Does not reflect actual node bills; assumes 3-year replacement cycle; assumes RPi 4 as representative hardware

---

### 2.2 Bandwidth Cost Component (C_bw = $600/year)

**Source:** `research/verification_appendix.md` §2

**Evidence chain:**
1. Bitcoin.org Full Node Requirements: "200 gigabytes upload or more a month"
2. Bitcoin Core Configuration Tuning: docs on upload limits
3. ISP Pricing Survey 2024: US average ~$50/mo for 200Mbps plan

**Calculation:**
- Bitcoin Core default: 125 connections max, 8MB/s upload target
- Typical monthly usage: ~200 GB upload, ~20 GB download (IBD aside)
- At $50/mo for unlimited residential broadband: $600/year
- Some ISPs charge overage fees above 1TB — node usage (220 GB) is within typical caps
- Could reduce to ~$30/mo with lower-tier plans or $70/mo for business-grade

**Classification:** Modelled estimate (retail proxy)  
**Confidence:** Medium — based on retail broadband pricing, not actual node bills  
**Limitations:** Real node bills are mostly flat-rate/unmetered; marginal cost proxy not representative of actual bills

### 2.3 Electricity Cost Component (C_elec = $157.68/year)

**Source:** `research/verification_appendix.md` §3

**Evidence chain:**
1. US EIA Average Electricity Price: $0.125/kWh residential (2024)
2. Raspberry Pi 4 Power Consumption: 6W idle, 7.6W under load
3. x86 Mini PC Power Draw: 30-65W idle, 150W under load

**Calculation:**
- Raspberry Pi 4: 6W × 24h × 365 = 52.6 kWh/yr × $0.125 = $6.57/yr
- x86 Mini PC: 60W × 24h × 365 = 525.6 kWh/yr × $0.125 = $65.70/yr
- Dedicated desktop: 150W × 24h × 365 = 1,314 kWh/yr × $0.125 = $164/yr
- Uses 150W as upper-bound estimate for typical always-on desktop
- Most nodes run on hardware consuming 30-150W
- Global average electricity cost varies widely ($0.05-$0.40/kWh)
- $0.12/kWh is close to US residential average

**Classification:** Modelled estimate  
**Confidence:** Low-Medium — based on assumed power draw (150W) and average electricity price ($0.125/kWh)  
**Limitations:** Actual electricity costs vary widely by geography ($0.05-$0.40/kWh); hardware power draw varies significantly

---

## 3. Cost Component Sensitivity

| Component | Low Estimate | Base Estimate | High Estimate | Impact on C |
|-----------|-------------|---------------|--------------|-------------|
| Hardware (3yr) | $200 | $500 | $1,000 | ±40% |
| Bandwidth/mo | $30 | $50 | $100 | ±50% |
| Electricity/kWh | $0.08 | $0.12 | $0.40 | ±90% |
| Node power draw | 30W | 150W | 250W | ±80% |
| **Total C** | **~$400/yr** | **$925/yr** | **~$2,000+/yr** | **±100%+** |

### Worst-Case (Low Cost) Scenario:
- Hardware: $200/3yr = $66.67/yr
- Bandwidth: $30/mo = $360/yr
- Electricity: 30W × 24h × 365h × $0.08 = $209.88/yr
- **Total: ~$636/year**

### Best-Case (High Cost) Scenario:
- Hardware: $1,000/3yr = $333.33/yr
- Bandwidth: $100/mo = $1,200/yr
- Electricity: 250W × 24h × 365h × $0.40 = $2,190/yr
- **Total: ~$3,763/year**

**Realistic Range:** $400-$2,000/year depending on hardware, location, and electricity costs.

---

## 4. Cost Component Classification

| Component | Classification | Confidence | Notes |
|-----------|---------------|------------|-------|
| Hardware ($166.67/yr) | Modelled | Medium | Retail proxy, not measured |
| Bandwidth ($600/yr) | Modelled | Medium | Retail proxy, not measured |
| Electricity ($157.68/yr) | Modelled | Low-Medium | Assumed power draw and price |
| **Total C ($925/yr)** | **Modelled** | **Low-Medium** | **Component sum of estimates** |

---

## 5. What Is NOT Included

The following costs are NOT included in C=$925/year:

| Item | Reason |
|------|--------|
| Initial hardware purchase (amortized) | Included via $500/3yr |
| Replacement hardware | Included via $500/3yr (SSD replacement) |
| Internet overage fees | Assumed unlimited plan |
| Maintenance labor | Not included (assumes self-maintenance) |
| Cooling/HVAC | Not included |
| Backup power (UPS) | Not included |
| Multiple nodes per location | Not included (assumes single node per location) |
| Opportunity cost of capital | Not included |

---

## 6. Sign-off

This document classifies every cost component of C=$925/year as modelled (not measured). No cost figure is presented as measured unless backed by direct observation. All estimates are explicitly labelled as estimates.

**Adopted:** 2026-12-27  
**Version:** 1.0
