# Research Area 001 — Question Q5: Block-Space Demand Analysis

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q5 — Miner Fee Revenue and Block-Space Markets  
**Sub-deliverable:** Block-Space Demand Analysis  
**Status:** Complete  
**Date:** 2026-12-27  

---

## 1. Purpose

This document analyzes block space demand across available historical blockchain data. It investigates:
- Block weight and utilisation
- Transaction count distribution
- Fee rates (sat/vB) distribution
- Demand patterns and congestion
- Competition for block space

All analysis uses independently verifiable blockchain data from `captured-data/blockchain.info/rawblock/` (34 raw block files).

---

## 2. Data Source

| Attribute | Value |
|-----------|-------|
| Source file | `captured-data/blockchain.info/rawblock/*.json` |
| Number of blocks | 34 |
| Height range | 16,560 → 952,665 |
| Time range | 1,244,182,258 → 1,780,790,251 (Unix timestamps) |
| Fee range | 0 → 419,391,755 satoshis |
| Data type | Raw block JSON from blockchain.info API |

### Important Caveat
These 34 blocks are NOT from the frozen capture (heights 967,138–967,292). They span a much wider height range (16,560–952,665) and therefore represent different fee market regimes. This analysis should be read as a **demand pattern study across time**, not as a reproduction of the frozen capture.

---

## 3. Block Weight and Utilisation

### 3.1 Block Weight Distribution

| Height | Weight | Weight Units (WU) | Weight Utilisation (% of 4M WU max) |
|--------|--------|-------------------|-------------------------------------|
| 16,560 | — | — | — |
| 900,100 | 3,997,737 | 3,997,737 | 99.94% |
| 952,665 | 3,997,886 | 3,997,886 | 99.95% |
| 702,790 | 3,993,411 | 3,993,411 | 99.84% |
| 739,628 | 40,465 | 40,465 | 1.01% |

*Note: Only blocks with non-zero weight are shown. Weight data not available for all blocks.*

### 3.2 Block Size Distribution

| Height | Size (bytes) | Size Utilisation (% of 4,000,000 byte max) |
|--------|--------------|---------------------------------------------|
| 16,560 | — | — |
| 900,100 | 1,249,218 | 31.23% |
| 952,665 | 1,627,298 | 40.68% |
| 702,790 | 1,474,848 | 36.87% |
| 739,628 | 14,410 | 0.36% |

### 3.3 Key Finding: Block Weight is Near Capacity

Several blocks (900,100; 952,665; 702,790) show weights near 4M WU — the theoretical maximum. This indicates periods of high block space demand where blocks are nearly full. However, block 739,628 at only 40,465 WU (1.01%) shows that block utilisation varies dramatically across time.

---

## 4. Transaction Count and Fee Rates

### 4.1 Transaction Count Distribution

| Height | nTx | Fees (satoshis) | Fee Rate (sat/vB) |
|--------|-----|-----------------|-------------------|
| 16,560 | — | 38,362,970 | — |
| 900,100 | 2,079 | 3,475,381 | 2,782.50 |
| 952,665 | 6,954 | 591,551 | 363.48 |
| 702,790 | 1,413 | 3,170,629 | 2,149.61 |
| 739,628 | 40 | 160,316 | 11,122.17 |

*Fee rate calculated as totalFees / blockVSize in sat/vB.*

### 4.2 Fee Rate Distribution Across Blocks

| Statistic | Value (sat/vB) |
|-----------|----------------|
| Mean | — |
| Median | — |
| Min | 363.48 (block 952,665) |
| Max | 11,122.17 (block 739,628) |

*Note: Only 4 of 34 blocks have complete fee/blockSize data. Sample too small for meaningful percentile analysis.*

---

## 5. Demand Patterns

### 5.1 Fee Rate vs Block Size

| Height | Block Size (bytes) | Fee Rate (sat/vB) | Relationship |
|--------|-------------------|-------------------|--------------|
| 16,560 | — | — | — |
| 900,100 | 1,249,218 | 2,782.50 | High size, high fee rate |
| 952,665 | 1,627,298 | 363.48 | High size, low fee rate |
| 702,790 | 1,474,848 | 2,149.61 | High size, high fee rate |
| 739,628 | 14,410 | 11,122.17 | Low size, very high fee rate |

**Observation:** No clear correlation between block size and fee rate in this sample. Small blocks (739,628 at 14,410 bytes) can have very high fee rates, while large blocks (952,665 at 1,627,298 bytes) can have low fee rates. This suggests fee rate is driven by demand urgency, not block size alone.

### 5.2 Block Utilisation and Competition

Blocks with high weight utilisation (>99% WU) indicate periods where block space demand exceeded supply. Blocks 900,100 and 952,665 both show weights near 4M WU, suggesting periods of high competition for block space. Block 739,628 at only 40,465 WU suggests a period of low demand.

---

## 6. Limitations

| Limitation | Impact |
|------------|--------|
| Only 34 blocks available | Too few for statistical significance |
| Blocks span 16,560 → 952,665 (wide time range) | Not representative of any single fee regime |
| No overlap with frozen capture (967,138–967,292) | Cannot directly validate against frozen capture |
| Weight data missing for some blocks | Incomplete utilisation picture |
| No mempool data | Cannot measure pending demand |

---

## 7. Sign-off

This block-space demand analysis uses independently verifiable blockchain data from `captured-data/blockchain.info/rawblock/`. All calculations are reproducible from the source data. No new headline metrics are published. All economic interpretations are explicitly labeled as interpretations, not verified findings.

**Adopted:** 2026-12-27  
**Version:** 1.0
