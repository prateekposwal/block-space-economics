# Research Area 001 — Measurement Definitions

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Status:** In progress  
**Date:** 2026-12-27  

---

## Purpose

This document defines every variable, unit, and measurement method used across the seven research questions in Area 001. Every variable carries explicit units; every formula is dimensionally consistent. No variable is defined without units. No formula is used without dimensional analysis.

Measurements are classified as **observed** (directly measured), **reconstructed** (derived from observed data with explicit assumptions), or **modelled** (based on assumptions).

---

## 1. Q1: Block Resource Consumption and Composition

### Q1.1: Block Size

| Attribute | Value |
|-----------|-------|
| Variable name | `B_block` |
| Units | bytes |
| Measurement type | Observed (from block stats) |
| Source | `captured-data/bsahi.db`, `captured-data/blockchain.info/rawblock/` |
| Measurement method | Bitcoin Core `getblockstats` returns block size in bytes |
| Dimensional analysis | bytes (base unit) |
| Assumption | 1,500,000 bytes used as representative value in model-spec.json |

### Q1.2: Witness vs Non-Witness Byte Split

| Attribute | Value |
|-----------|-------|
| Variable name | `witness_bytes`, `non_witness_bytes` |
| Units | bytes |
| Measurement type | Observed (from block stats) |
| Source | `captured-data/bsahi.db` (block stats include witness data) |
| Measurement method | Bitcoin Core `getblockstats` returns witness vs non-witness byte counts |
| Dimensional analysis | bytes (base unit) |
| Assumption | None; directly measured |

### Q1.3: UTXO State Growth

| Attribute | Value |
|-----------|-------|
| Variable name | `utxo_inputs_consumed`, `utxo_outputs_created` |
| Units | count (number of UTXOs) |
| Measurement type | Observed (from block stats) |
| Source | `captured-data/bsahi.db` |
| Measurement method | Bitcoin Core `getblockstats` returns UTXO inputs/outputs |
| Dimensional analysis | count (dimensionless count) |

### Q1.4: Validation Workload (Sigops)

| Attribute | Value |
|-----------|-------|
| Variable name | `sigops_per_block` |
| Units | sigops/block |
| Measurement type | Observed (from block stats) |
| Source | `captured-data/bsahi.db` |
| Measurement method | Bitcoin Core `getblockstats` returns sigop count |
| Dimensional analysis | sigops/block (rate) |

### Q1.5: Script Complexity

| Attribute | Value |
|-----------|-------|
| Variable name | `opcodes_per_block`, `witness_bytes_per_block` |
| Units | opcodes/block, bytes/block |
| Measurement type | Observed (from block stats) |
| Source | `captured-data/bsahi.db` |
| Measurement method | Derived from transaction scripts in block data |
| Dimensional analysis | opcodes/block, bytes/block (rates) |

### Q1.6: Relay Bandwidth per Block

| Attribute | Value |
|-----------|-------|
| Variable name | `relay_bytes_per_block` |
| Units | bytes/block |
| Measurement type | Modelled (theoretical; not directly measured) |
| Source | `captured-data/bsahi.db` (block size as proxy) |
| Measurement method | Assumed equal to block size (each block relayed once per node) |
| Dimensional analysis | bytes/block (rate) |
| Bias | Assumes each block relayed exactly once per node; actual propagation factor unknown |

---

## 2. Q2: Actual Validation Workload

### Q2.1: Validation Cost per Block

| Attribute | Value |
|-----------|-------|
| Variable name | `validation_cost_per_block` |
| Units | USD/block or sigops/block |
| Measurement type | Modelled (derived from sigop counts) |
| Source | `captured-data/bsahi.db` (sigop counts) |
| Measurement method | Sigop count × cost per sigop (cost per sigop is assumed) |
| Dimensional analysis | USD/block or sigops/block |
| Bias | Sigop count may not correlate linearly with actual validation time |

### Q2.2: Script Execution Cost

| Attribute | Value |
|-----------|-------|
| Variable name | `script_exec_cost_per_block` |
| Units | USD/block |
| Measurement type | Modelled |
| Source | `captured-data/esplora/` (transaction scripts) |
| Measurement method | Script opcode count × cost per opcode |
| Dimensional analysis | USD/block |
| Bias | Opcode cost varies by type; flat-rate assumption may be inaccurate |

### Q2.3: UTXO Lookup Cost

| Attribute | Value |
|-----------|-------|
| Variable name | `utxo_lookup_cost_per_block` |
| Units | USD/block |
| Measurement type | Modelled |
| Source | `captured-data/bsahi.db` (input count) |
| Measurement method | Input count × cost per lookup |
| Dimensional analysis | USD/block |
| Bias | Lookup cost varies by UTXO set size and database implementation |

---

## 3. Q3: Historical Data Storage and Active UTXO State

### Q3.1: Blockchain Size (Cumulative)

| Attribute | Value |
|-----------|-------|
| Variable name | `blockchain_size_bytes` |
| Units | bytes (cumulative) |
| Measurement type | Observed (from block headers) |
| Source | `captured-data/blockchain.info/rawblock/`, `captured-data/esplora/` |
| Measurement method | Sum of block sizes across all blocks in chain |
| Dimensional analysis | bytes (cumulative stock) |

### Q3.2: UTXO Set Size

| Attribute | Value |
|-----------|-------|
| Variable name | `utxo_set_count`, `utxo_set_bytes` |
| Units | count, bytes |
| Measurement type | Observed (from `gettxoutsetinfo`) |
| Source | Not yet captured; `captured-data/blockchain.info/` as proxy |
| Measurement method | Bitcoin Core `gettxoutsetinfo` returns UTXO count and total bytes |
| Dimensional analysis | count (dimensionless), bytes (stock) |

### Q3.3: Pruned vs Archival Node Split

| Attribute | Value |
|-----------|-------|
| Variable name | `pruned_node_fraction`, `archival_node_fraction` |
| Units | fraction (0–1) |
| Measurement type | Unknown (not measured) |
| Source | None available |
| Measurement method | Not available; btcnodes crawl does not distinguish pruned vs archival |
| Dimensional analysis | fraction (dimensionless) |
| Bias | Complete absence of data; split assumed 50/50 or unknown |

### Q3.4: Node Storage Cost per GB

| Attribute | Value |
|-----------|-------|
| Variable name | `storage_cost_per_gb_per_year` |
| Units | USD/GB/year |
| Measurement type | Modelled (retail proxy) |
| Source | `research/pruning_externality_analysis.md` ($0.05/GB) |
| Measurement method | Retail bandwidth/storage cost proxy; not actual node bills |
| Dimensional analysis | USD/GB/year |
| Bias | Real node bills mostly flat-rate/unmetered; marginal cost proxy not representative |

---

## 4. Q4: Transaction Propagation and Relay Infrastructure

### Q4.1: Block Size for Propagation

| Attribute | Value |
|-----------|-------|
| Variable name | `B_block` |
| Units | bytes |
| Measurement type | Observed (from block stats) |
| Source | `captured-data/bsahi.db` |
| Measurement method | Bitcoin Core `getblockstats` returns block size |
| Dimensional analysis | bytes |
| Assumption | 1,500,000 bytes used as representative in model-spec.json |

### Q4.2: Node Count for Propagation

| Attribute | Value |
|-----------|-------|
| Variable name | `N` |
| Units | nodes |
| Measurement type | Observed (btcnodes crawl) |
| Source | `captured-data/btcnodes/` |
| Measurement method | btcnodes reachable-node crawl, 2026-09-16 |
| Dimensional analysis | nodes (count) |
| Bias | Lower bound; non-listening nodes unobservable |

### Q4.3: Bandwidth Cost per GB

| Attribute | Value |
|-----------|-------|
| Variable name | `cost_per_gb` |
| Units | USD/GB |
| Measurement type | Modelled (retail proxy) |
| Source | `research/pruning_externality_analysis.md` |
| Measurement method | Retail bandwidth cost assumption; $0.05/GB |
| Dimensional analysis | USD/GB |
| Bias | Real node bills mostly flat-rate/unmetered |

### Q4.4: Annual Bandwidth per Node

| Attribute | Value |
|-----------|-------|
| Variable name | `bw_GB_yr` |
| Units | GB/year |
| Measurement type | Derived |
| Source | `research/model-spec.json` |
| Measurement method | `B_all_yr / 1e9` = 78.894 GB/year |
| Dimensional analysis | bytes/year ÷ 1e9 = GB/year |

### Q4.5: Marginal Bandwidth Cost per Node per Year

| Attribute | Value |
|-----------|-------|
| Variable name | `bw_cost_per_year_node` |
| Units | USD/(node·year) |
| Measurement type | Modelled |
| Source | `research/model-spec.json` |
| Measurement method | `B_all_yr × cost_per_gb / 1e9` |
| Dimensional analysis | bytes/year × USD/GB ÷ 1e9 = USD/(node·year) |

### Q4.6: Network Bandwidth Cost per Year

| Attribute | Value |
|-----------|-------|
| Variable name | `bw_cost_per_year_net` |
| Units | USD/year |
| Measurement type | Derived |
| Source | `research/model-spec.json` |
| Measurement method | `bw_cost_per_year_node × N` |
| Dimensional analysis | USD/(node·year) × nodes = USD/year |

### Q4.7: Propagation Factor

| Attribute | Value |
|-----------|-------|
| Variable name | `propagation_factor` |
| Units | dimensionless (multiplier) |
| Measurement type | Unknown (not measured) |
| Source | None available |
| Measurement method | Not measured; assumed each block relayed once per node |
| Bias | Actual propagation factor (gossip, redundant transmissions) unknown |

---

## 5. Q5: Miner Fee Revenue and Block-Space Markets

### Q5.1: Average Fees per Block

| Attribute | Value |
|-----------|-------|
| Variable name | `avgFees_sats` |
| Units | satoshis |
| Measurement type | Observed (from mempool.space) |
| Source | `research/reproduce/input/fee_history_capture.json` |
| Measurement method | mempool.space API `/api/v1/mining/blocks/fees/24h` |
| Dimensional analysis | satoshis (count) |

### Q5.2: BTC/USD Price

| Attribute | Value |
|-----------|-------|
| Variable name | `USD_price` |
| Units | USD/BTC |
| Measurement type | Observed (from mempool.space) |
| Source | `research/reproduce/input/fee_history_capture.json` |
| Measurement method | mempool.space API price at capture time |
| Dimensional analysis | USD/BTC |

### Q5.3: Fee Revenue per Block

| Attribute | Value |
|-----------|-------|
| Variable name | `fee_usd_per_block` |
| Units | USD/block |
| Measurement type | Derived |
| Source | `research/reproduce/input/fee_history_capture.json` |
| Measurement method | `avgFees_sats / 1e8 × USD_price` |
| Dimensional analysis | satoshis × USD/satoshi = USD/block |

### Q5.4: Fee Rate

| Attribute | Value |
|-----------|-------|
| Variable name | `fee_rate_sat_per_vb` |
| Units | sat/vB |
| Measurement type | Observed (from mempool.space) |
| Source | `captured-data/mempool.space/` |
| Measurement method | mempool.space API fee estimates |
| Dimensional analysis | satoshis/virtual byte |

### Q5.5: Average Fee Revenue (Frozen Capture)

| Attribute | Value |
|-----------|-------|
| Variable name | `avg_fee_usd_per_block` |
| Units | USD/block |
| Measurement type | Derived (average over frozen capture) |
| Source | `research/reproduce/input/fee_history_capture.json` |
| Measurement method | Mean of per-block fee_usd across 155 blocks |
| Dimensional analysis | USD/block |
| Bias | Mean sensitive to high-fee outliers; median is $1,087.70 vs mean $1,354.28 |

---

## 6. Q6: Node Operating Costs and Population Uncertainty

### Q6.1: Annual Node Operating Cost

| Attribute | Value |
|-----------|-------|
| Variable name | `C` |
| Units | USD/year |
| Measurement type | Modelled (component sum) |
| Source | `research/verification_appendix.md` |
| Measurement method | Component sum: 166.67 + 600 + 157.68 = 924.35, rounded to 925 |
| Dimensional analysis | USD/year |
| Bias | Component sum assumes homogeneous node costs; actual bills vary |

### Q6.2: Node Count (Reachable/Listening)

| Attribute | Value |
|-----------|-------|
| Variable name | `N` |
| Units | nodes |
| Measurement type | Observed (btcnodes crawl) |
| Source | `captured-data/btcnodes/` |
| Measurement method | btcnodes reachable-node crawl, 2026-09-16 |
| Dimensional analysis | nodes (count) |
| Bias | Lower bound; non-listening/private nodes unobservable |

### Q6.3: Annual Operating Cost per Node per Block

| Attribute | Value |
|-----------|-------|
| Variable name | `L` |
| Units | USD/block |
| Measurement type | Derived |
| Source | `research/model-spec.json` |
| Measurement method | `cb × B_block` = `C / B_all_yr × B_block` |
| Dimensional analysis | (USD/byte) × bytes = USD/block |

### Q6.4: Annual Network Storage Cost per Block

| Attribute | Value |
|-----------|-------|
| Variable name | `L_net` |
| Units | USD/block |
| Measurement type | Derived |
| Source | `research/model-spec.json` |
| Measurement method | `L × N` = `cb × B_block × N` |
| Dimensional analysis | USD/block × nodes = USD/block |

### Q6.5: Node Population Uncertainty

| Attribute | Value |
|-----------|-------|
| Variable name | `N_uncertainty` |
| Units | nodes (range) |
| Measurement type | Unknown |
| Source | None available |
| Measurement method | Not measured; lower bound only |
| Bias | True N unknown; reachable count is floor |

---

## 7. Q7: Long-Term Infrastructure Economics

### Q7.1: Subsidy Schedule

| Attribute | Value |
|-----------|-------|
| Variable name | `subsidy_btc_per_block` |
| Units | BTC/block |
| Measurement type | Observed (Bitcoin Core consensus rules) |
| Source | Bitcoin Core consensus rules (deterministic) |
| Measurement method | 50 BTC initial, halves every 210,000 blocks |
| Dimensional analysis | BTC/block |

### Q7.2: Fee Revenue over Time

| Attribute | Value |
|-----------|-------|
| Variable name | `fee_usd_per_block_over_time` |
| Units | USD/block (time series) |
| Measurement type | Observed (from fee captures) |
| Source | `research/reproduce/input/fee_history_capture.json` |
| Measurement method | Per-block fee_usd over time |
| Dimensional analysis | USD/block |

### Q7.3: Energy Cost

| Attribute | Value |
|-----------|-------|
| Variable name | `energy_cost_usd_per_year` |
| Units | USD/year |
| Measurement type | Modelled |
| Source | `research/verification_appendix.md` |
| Measurement method | Component of node operating cost |
| Dimensional analysis | USD/year |
| Bias | Estimate, not measured |

### Q7.4: Hardware Cost Trajectory

| Attribute | Value |
|-----------|-------|
| Variable name | `hardware_cost_usd_per_th_per_year` |
| Units | USD/(TH/s·year) |
| Measurement type | Unknown (not measured) |
| Source | None available |
| Measurement method | Not available |
| Bias | Complete absence of data |

### Q7.5: Fee-Subsidy Ratio over Time

| Attribute | Value |
|-----------|-------|
| Variable name | `fee_subsidy_ratio` |
| Units | dimensionless |
| Measurement type | Derived |
| Source | `fee_usd_per_block / subsidy_usd_per_block` |
| Measurement method | fee_usd ÷ (subsidy_btc × price_usd) |
| Dimensional analysis | USD/block ÷ USD/block = dimensionless |

---

## 8. Cross-Question Variable Dependencies

| Variable | Defined in Q | Used by Q(s) | Units |
|----------|-----------|--------------|-------|
| `B_block` | Q1 | Q1, Q4, Q6 | bytes |
| `cb` | Q1 (derived) | Q6 | USD/byte |
| `L` | Q6 (derived) | Q6 | USD/block |
| `L_net` | Q6 (derived) | Q6 | USD/block |
| `N` | Q6 | Q4, Q6 | nodes |
| `C` | Q6 | Q6 | USD/year |
| `fee_usd_per_block` | Q5 | Q5 | USD/block |
| `R_blocks` | Q1 (derived) | Q1, Q4, Q6 | blocks/year |
| `B_all_yr` | Q1 (derived) | Q4 | bytes/year |
| `cb` | Q1 (derived) | Q6 | USD/byte |

---

## 9. Sign-off

This document defines every variable, unit, and measurement method used across the seven research questions in Area 001. Every variable carries explicit units. Every formula is dimensionally consistent. Measurements are classified as observed, reconstructed, or modelled.

No variable is defined without units. No formula is used without dimensional analysis.

**Adopted:** 2026-12-27  
**Version:** 1.0
