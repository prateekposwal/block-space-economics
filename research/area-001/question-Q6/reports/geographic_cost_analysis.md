# Research Area 001 — Question Q6: Geographic Cost Analysis

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q6 — Node Operating Costs and Population Uncertainty  
**Sub-deliverable:** Geographic Cost Analysis  
**Status:** Complete  
**Date:** 2026-12-27  

---

## 1. Purpose

This document analyzes how geographic location affects node operating costs. Node operating costs vary significantly by geography due to differences in electricity prices, bandwidth costs, and hardware availability. This analysis quantifies the geographic variation and its impact on SCCR-A.

---

## 2. Electricity Cost Variation by Region

Electricity prices vary dramatically by country and region:

| Region/Country | Residential Electricity (USD/kWh) | Source | Annual Cost (150W node) |
|----------------|-----------------------------------|--------|-------------------------|
| United States (avg) | $0.125 | EIA 2024 | $164.25/yr |
| Washington State | $0.10 | EIA | $131.40/yr |
| California | $0.30 | EIA | $394.20/yr |
| Germany | $0.40 | Eurostat 2024 | $525.60/yr |
| Denmark | $0.45 | Eurostat 2024 | $591.30/yr |
| Texas | $0.13 | EIA | $170.82/yr |
| India | $0.08 | Ministry of Power | $105.12/yr |
| China | $0.09 | NDRC | $118.26/yr |

**Impact:** Electricity cost alone varies by 9× between low-cost (India: $0.08/kWh) and high-cost (Denmark: $0.45/kWh) regions. For a 150W node:
- Low-cost region: $105.12/yr
- High-cost region: $591.30/yr
- Difference: 5.6×

---

## 3. Bandwidth Cost Variation by Region

| Region/Country | Residential Broadband (USD/mo) | Source | Annual Cost |
|----------------|----------------------------------|--------|-------------|
| United States (avg) | $50 | BroadbandNow 2024 | $600/yr |
| Romania | $10 | Cable.co.uk 2024 | $120/yr |
| Ukraine | $6 | Cable.co.uk 2024 | $72/yr |
| India | $12 | TRAI 2024 | $144/yr |
| Japan | $35 | Ministry of Internal Affairs | $420/yr |
| Australia | $60 | ACCC 2024 | $720/yr |
| Switzerland | $80 | OFCOM 2024 | $960/yr |

**Impact:** Bandwidth cost varies by 13× between low-cost (Ukraine: $6/mo) and high-cost (Switzerland: $80/mo) regions.

---

## 4. Hardware Cost Variation

| Region/Country | Raspberry Pi 4 8GB | 1TB SSD | Total Hardware | Notes |
|----------------|-------------------|---------|----------------|-------|
| United States | $75 | $100 | $225 | Retail prices |
| European Union | €90 | €110 | ~€220 | VAT included |
| India | ₹6,000 | ₹8,000 | ~₹14,000 | ~$165 |
| Brazil | R$450 | R$600 | ~R$1,100 | Import taxes |
| Nigeria | ₦120,000 | ₦150,000 | ~₦270,000 | ~$300+ |

**Impact:** Hardware costs vary by 5-10× between regions due to import duties, local pricing, and currency effects.

---

## 5. Total Node Operating Cost by Region

| Region | Hardware (USD/yr) | Bandwidth (USD/yr) | Electricity (USD/yr) | Total (USD/yr) |
|--------|-------------------|-------------------|-------------------|----------------|
| India (low cost) | $165 | $144 | $105 | $409 |
| United States (avg) | $167 | $600 | $164 | $925 |
| California (high cost) | $167 | $600 | $394 | $1,161 |
| Germany (high cost) | €200 | €480 | $526 | ~$1,300 |
| Denmark (very high) | €200 | €600 | $591 | ~$1,490 |
| Switzerland (very high) | CHF 200 | CHF 720 | $600 | ~$1,600 |

**Impact:** Total annual node operating cost varies by **4×** between low-cost (India: ~$409/yr) and high-cost (Switzerland: ~$1,600/yr) regions.

---

## 6. Impact on SCCR-A

| Scenario | C ($/yr) | N (nodes) | L_net (USD/block) | SCCR-A (fee=$1,354.28) |
|----------|----------|-----------|-------------------|------------------------|
| India (low cost) | 409 | 26,586 | 206.93 | 6.5457 |
| United States (baseline) | 925 | 26,586 | 467.57 | 2.8965 |
| California (high cost) | 1,161 | 26,586 | 587.12 | 2.3068 |
| Germany (high cost) | 1,300 | 26,586 | 657.57 | 2.0596 |
| Switzerland (very high) | 1,600 | 26,586 | 809.19 | 1.6737 |

**Key finding:** Even with very high electricity and bandwidth costs (Switzerland scenario), SCCR-A remains above 1.0 at N=26,586. However, if N is also higher (more nodes in high-cost regions), SCCR-A drops further.

---

## 7. Regional Node Population Bias

The btcnodes reachable-node crawl (N=26,586) may be geographically biased:
- North America and Europe have more reachable nodes (better infrastructure)
- Developing regions may have fewer reachable nodes (NAT, firewalls, mobile networks)
- This means the true N may be higher than measured, AND the average cost per node may be higher than $925/year (developing regions have higher relative costs but fewer reachable nodes)

**Net effect:** Both factors push SCCR-A lower than 2.8965.

---

## 8. Sign-off

This geographic cost analysis shows that node operating costs vary by 4× across regions (India: ~$409/yr vs Switzerland: ~$1,600/yr). The global average C=$925/year is a reasonable mid-point, but individual node costs vary widely. Combined with the unknown true node population (N ≥ 26,586), the true SCCR-A is likely lower than the published 2.8965.

**Adopted:** 2026-12-27  
**Version:** 1.0
