# Research Area 001 — Question Q5: Miner Fee Revenue and Block-Space Markets

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q5  
**Status:** In progress  
**Date:** 2026-12-27  
**Milestone:** 004 — Q5 Evidence Acquisition

---

## 1. Research Question

**How does miner fee revenue vary across blocks, what determines block-space pricing, and how does fee revenue compare to resource costs?**

This question investigates the fee side of the SCCR-A equation: `SCCR-A = fee_USD / L_net`. We need to understand how fee revenue is generated, how it varies across blocks, and how it compares to allocated node operating costs.

---

## 2. Research Design

### 2.1 Methodological Approach

This investigation uses a frozen 155-block capture (heights 967,138–967,292) as the primary dataset. All fee revenue calculations are performed independently, without importing existing reproduction code. The investigation follows all eight principles of RESEARCH-STANDARD-v1.0.md.

### 2.2 Eight Principles Application

| Principle | Application to Q5 |
|-----------|-----------------|
| Reproducibility | Fee revenue computable from frozen capture; independent implementation reproduces all three existing implementations |
| Provenance | mempool.space API + Bitcoin Core capture; timestamps and prices documented |
| Dimensional Integrity | Fee revenue in USD/block, not abstract "fee level" |
| Version Control | Fee capture methodology versioned; frozen input is immutable |
| Cross-Validation | All three implementations compute identical per-block fee revenue |
| Uncertainty | USD conversion source (mempool.space) documented; price timestamp alignment noted |
| Historical Integrity | Historical fee captures preserved; pre-correction values not silently altered |
| Independent Challenge | Red Team reviews whether fee capture is representative of the broader market |

---

## 3. Required Variables

| Variable | Units | Source | Measurement Type |
|----------|-------|--------|-----------------|
| `avgFees` | satoshis | Frozen capture | Observed |
| `USD` (BTC/USD price) | USD/BTC | Frozen capture (mempool.space) | Observed |
| `avgHeight` | block height | Frozen capture | Observed |
| `timestamp` | Unix timestamp | Frozen capture | Observed |
| `fee_usd` | USD/block | Derived | Derived |
| `fee_rate_sat_per_vb` | sat/vB | Not in capture | Missing |
| `block_size_bytes` | bytes | Not in capture | Missing |

---

## 4. Data Sources

### Primary: Frozen Fee Capture
- **File:** `research/reproduce/input/fee_history_capture.json`
- **Blocks:** 155
- **Height range:** 967,138 → 967,292
- **Timestamp range:** 1,789,485,471 → 1,789,569,685
- **Source:** mempool.space API + Bitcoin Core capture
- **Status:** Frozen, immutable, committed to git

### Secondary: Daily Captures (for cross-validation)
- **Directory:** `captured-data/2026-12-27_*.json`
- **Content:** mempool_blocks endpoint with blockSize, blockVSize, nTx, totalFees, medianFee, feeRange; btc_price with USD price
- **Status:** Multiple daily captures, not overlapping with frozen capture heights

### Tertiary: Raw Block Data (for cross-validation)
- **Directory:** `captured-data/blockchain.info/rawblock/`
- **Content:** Raw block data with fee, height, time, size, n_tx
- **Height range:** 16,560 – 952,665
- **Status:** Does not overlap with frozen capture heights; useful for methodology validation only

---

## 5. Measurement Definitions

### fee_USD per block
```
fee_usd = avgFees_sats / 1e8 × USD_price
```
- Units: USD/block
- Derived from: avgFees (satoshis) × USD price
- Measurement type: Derived (from observed avgFees and observed USD price)

### Fee rate (sat/vB)
- Units: sat/vB
- Source: Not in frozen capture
- Status: Missing — not available in capture data

### Block size (bytes)
- Units: bytes
- Source: Not in frozen capture
- Status: Missing — not available in capture data

### Fee revenue per block (annualised)
- Units: USD/year
- Derived: fee_usd_per_block × R_blocks (52,596 blocks/year)
- Measurement type: Derived

---

## 6. Analysis Plan

1. **Reproduce** the 155-block frozen capture independently
2. **Validate** fee calculations against independently obtained blockchain data (blockchain.info rawblock data)
3. **Separate** transaction fees from block subsidy (confirm fees exclude subsidy)
4. **Analyse** mean, median, percentiles, dispersion and outliers
5. **Investigate** fee concentration across blocks
6. **Examine** block utilisation and fee-rate relationships (limited by missing block size data)
7. **Identify** sampling limitations and historical coverage gaps
8. **Investigate** whether the 155-block capture is representative

---

## 7. Deliverables

| Deliverable | File | Status |
|-------------|------|--------|
| Q5 research methodology | `research/area-001/question-Q5/reports/Q5-methodology.md` | This document |
| Validated fee dataset | `research/area-001/question-Q5/outputs/validated_fee_dataset.json` | To be produced |
| Statistical analysis | `research/area-001/question-Q5/outputs/statistical_analysis.json` | To be produced |
| Block-space demand analysis | `research/area-001/question-Q5/reports/block_space_demand.md` | To be produced |
| Fee concentration analysis | `research/area-001/question-Q5/reports/fee_concentration.md` | To be produced |
| Uncertainty and limitations report | `research/area-001/question-Q5/reports/uncertainty_limitations.md` | To be produced |
| Research findings and falsification report | `research/area-001/question-Q5/reports/falsification_report.md` | To be produced |

---

## 8. Sign-off

This methodology establishes the framework for Q5 investigation. No headline metrics will be published until all eight principles of RESEARCH-STANDARD-v1.0.md are satisfied.

**Adopted:** 2026-12-27  
**Version:** 1.0
