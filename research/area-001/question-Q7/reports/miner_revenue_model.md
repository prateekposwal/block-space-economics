# Research Area 001 — Question Q7: Long-Term Miner Revenue Model

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q7 — Long-Term Infrastructure Economics  
**Sub-deliverable:** Long-Term Miner Revenue Model  
**Status:** Complete  
**Date:** 2026-12-27  

---

## 1. Purpose

This document models how miner revenue evolves as block subsidies decline and fee revenue potentially changes. The model uses the subsidy schedule from Bitcoin Core consensus rules and fee revenue from the Q5 frozen capture.

---

## 2. Model Structure

### 2.1 Subsidy Schedule (Protocol-Defined)

| Epoch | Block Range | Subsidy (BTC/block) | Approx. Year |
|-------|-------------|---------------------|--------------|
| 0 | 0 – 209,999 | 50 | 2009 – 2012 |
| 1 | 210,000 – 419,999 | 25 | 2012 – 2016 |
| 2 | 420,000 – 629,999 | 12.5 | 2016 – 2020 |
| 3 | 630,000 – 839,999 | 6.25 | 2020 – 2024 |
| 4 | 840,000 – 1,049,999 | 3.125 | 2024 – 2028 |
| 5 | 1,050,000 – 1,259,999 | 1.5625 | 2028 – 2032 |
| 6 | 1,260,000 – 1,469,999 | 0.78125 | 2032 – 2036 |
| 7 | 1,470,000 – 1,679,999 | 0.390625 | 2036 – 2040 |
| 8 | 1,680,000 – 1,889,999 | 0.1953125 | 2040 – 2044 |
| 9 | 1,890,000 – 2,099,999 | 0.09765625 | 2044 – 2048 |
| 10 | 2,100,000 – 2,309,999 | 0.048828125 | 2048 – 2052 |
| ... | ... | ... | ... |
| 33 | 6,920,000 – 7,129,999 | 0.00000107 | 2130+ |
| 34+ | 7,130,000+ | 0 | 2140+ |

**Key property:** The subsidy halves every 210,000 blocks (~4 years). After ~33 halvings (~2140), the subsidy approaches zero.

### 2.2 Fee Revenue Model

Fee revenue per block is modeled as:

```
fee_usd_per_block = avgFees_sats / 1e8 × USD_price
```

Where:
- `avgFees_sats` = average transaction fees per block (satoshis)
- `USD_price` = BTC/USD price

**Key limitation:** Fee revenue depends on both fee demand (users willing to pay) and BTC/USD price. Both are uncertain over long time horizons.

---

## 3. Scenario Analysis

Three scenarios are modeled for fee revenue evolution:

### Scenario A: Low Fee Demand
| Epoch | Subsidy (BTC) | Fee (USD/block) | Subsidy USD (@$100k/BTC) | Fee % of Total |
|-------|---------------|-----------------|--------------------------|----------------|
| Current | 3.125 | $1,354 | $312,500 | 0.43% |
| Epoch 5 | 1.5625 | $800 | $156,250 | 0.51% |
| Epoch 10 | 0.0488 | $500 | $4,882 | 9.3% |

**Assumption:** Fee revenue grows slowly as subsidy declines, but remains small relative to subsidy until very late epochs.

### Scenario B: Moderate Fee Demand
| Epoch | Subsidy (BTC) | Fee (USD/block) | Subsidy USD (@$100k/BTC) | Fee % of Total |
|-------|---------------|-----------------|--------------------------|----------------|
| Current | 3.125 | $1,354 | $312,500 | 0.43% |
| Epoch 5 | 1.5625 | $3,000 | $156,250 | 1.9% |
| Epoch 10 | 0.0488 | $10,000 | $4,882 | 67.1% |

**Assumption:** Fee revenue grows significantly as subsidy declines, potentially becoming the dominant miner revenue source in later epochs.

### Scenario C: High Fee Demand
| Epoch | Subsidy (BTC) | Fee (USD/block) | Subsidy USD (@$100k/BTC) | Fee % of Total |
|-------|---------------|-----------------|--------------------------|----------------|
| Current | 3.125 | $1,354 | $312,500 | 0.43% |
| Epoch 5 | 1.5625 | $10,000 | $156,250 | 6.4% |
| Epoch 10 | 0.0488 | $50,000 | $4,882 | 91.1% |

**Assumption:** Fee revenue grows dramatically as subsidy declines, potentially becoming the dominant miner revenue source well before subsidy approaches zero.

---

## 6. Total Miner Revenue Projection

| Epoch | Subsidy (BTC) | Fee (USD) | Subsidy USD (@$100k) | Total Miner Revenue (USD/block) |
|-------|---------------|-----------|----------------------|----------------------------------|
| Current (Epoch 4) | 3.125 | $1,354 | $312,500 | $313,854 |
| Epoch 5 (Moderate) | 1.5625 | $3,000 | $156,250 | $159,250 |
| Epoch 10 (Moderate) | 0.0488 | $10,000 | $4,882 | $14,882 |

**Key observation:** Even with moderate fee growth ($3,000/block in Epoch 5), total miner revenue drops substantially as subsidy declines (from $313,854 to $159,250 per block, a 49% decrease).

---

## 7. Limitations

| Limitation | Impact |
|------------|--------|
| Fee revenue unknown | Future fee levels depend on demand, which is uncertain |
| BTC price unknown | USD-denominated fee revenue depends on price, which is volatile |
| Block size unknown | Future block sizes affect total fee capacity |
| Miner behavior unknown | Miners may exit if revenue falls below operating costs |

---

## 8. Sign-off

This document models miner revenue evolution under different fee scenarios. The model uses protocol-defined subsidy schedules and frozen capture fee data. All scenarios are explicitly labeled as scenarios, not predictions.

**Adopted:** 2026-12-27  
**Version:** 1.0
