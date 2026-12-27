# Research Area 001 — Source Inventory

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Status:** In progress  
**Date:** 2026-12-27  

---

## Purpose

This document inventories every data source used by Research Area 001, classifying each as **measured observation**, **derived calculation**, or **assumption**. Primary evidence is prioritized: Bitcoin Core protocol documentation, blockchain-derived observations, reproducible node measurements, peer-reviewed research, transparent infrastructure cost data, and verifiable historical datasets.

No confidence is assigned without supporting evidence. Measured observations are distinguished from estimates and assumptions.

---

## 1. Primary Source Inventory

### Source Category A: Bitcoin Core Protocol Documentation

| Source | Location | Content Type | Evidence Grade | Use |
|--------|----------|--------------|----------------|-----|
| Bitcoin Core `getblockstats` RPC | `captured-data/bsahi.db` | Protocol documentation + measured data | Measured (B) | Block stats, sigops, weight, fee data |
| Bitcoin Core `gettxoutsetinfo` RPC | Not yet captured | Protocol documentation + measured data | Planned (B) | UTXO set size, blockchain size |
| Bitcoin Core consensus rules | `captured-data/btc-rpc/` | Protocol documentation | Measured (A) | Subsidy schedule, halving epochs |
| Bitcoin Core `getblockheader` RPC | `captured-data/bsahi.db` | Protocol documentation + measured data | Measured (B) | Block headers, timestamps |

### Source Category B: Blockchain-Derived Observations

| Source | Location | Content Type | Evidence Grade | Use |
|--------|----------|--------------|----------------|-----|
| mempool.space API | `captured-data/mempool.space/` | Real-time fee/mempool data | Measured (B) | Fee rates, block fees, mempool depth |
| mempool.space fee history API | `research/reproduce/input/fee_history_capture.json` | Historical fee data | Measured (B) | 155-block frozen capture, heights 967138–967292 |
| blockchair API | `captured-data/blockchair/` | Block explorer data | Measured (B) | Block stats, transaction data |
| blockchain.info API | `captured-data/blockchain.info/rawblock/` | Block explorer data | Measured (B) | Raw block data, historical blocks |
| esplora API | `captured-data/esplora/` | Block explorer data | Measured (B) | Block data, transaction data |
| btcnodes reachable-node crawl | `captured-data/btcnodes/` | Node census | Measured (B) | N=26,586 reachable nodes, 2026-09-16 |
| btcnodes node detail | `captured-data/btcnodes-nodes/` | Node detail data | Measured (B) | Individual node information |

### Source Category C: Reproducible Node Measurements

| Source | Location | Content Type | Evidence Grade | Use |
|--------|----------|--------------|----------------|-----|
| btcnodes reachable-node crawl | `captured-data/btcnodes/` | Node measurement | Measured (B) | N=26,586, lower bound |
| btcnodes-nodes detail | `captured-data/btcnodes-nodes/` | Node detail | Measured (B) | Individual node properties |
| Node cost component breakdown | `research/verification_appendix.md` | Cost model | Modelled (C) | C=$925/year component sum |

### Source Category D: Peer-Reviewed Research

| Source | Location | Content Type | Evidence Grade | Use |
|--------|----------|--------------|----------------|-----|
| Liu et al. 2021 (arXiv:2103.05866) | `research/verification_appendix.md` | Fee-vs-storage externality | Peer-reviewed (A) | Closest prior on fee-vs-storage externality |
| Erlay (CCS'19) | `research/working-paper.md` | Transaction relay topology | Peer-reviewed (A) | Private:public ratio ≈ 9:1 |

### Source Category E: Transparent Infrastructure Cost Data

| Source | Location | Content Type | Evidence Grade | Use |
|--------|----------|--------------|----------------|-----|
| Node cost component breakdown | `research/verification_appendix.md` | Cost model | Modelled (C) | C=$925/year (166.67+600+157.68) |
| Bandwidth cost assumption | `research/pruning_externality_analysis.md` | Infrastructure cost | Assumption (C) | $0.05/GB retail proxy |
| AWS S3 egress pricing | Referenced in model-spec.json | Vendor pricing | Measured (B) | $0.09/GB cross-check |
| Hetzner pricing | Referenced in model-spec.json | Vendor pricing | Measured (B) | $0.011/GB cross-check |

### Source Category E: Verifiable Historical Datasets

| Source | Location | Content Type | Evidence Grade | Use |
|--------|----------|--------------|----------------|-----|
| Frozen fee capture | `research/reproduce/input/fee_history_capture.json` | Historical fee data | Measured (B) | 155 blocks, heights 967138–967292 |
| Daily captures | `captured-data/2026-12-27_*.json` | Historical captures | Measured (B) | Multiple timestamps per day |
| Raw block data | `captured-data/blockchain.info/rawblock/` | Historical blocks | Measured (B) | Block headers, transactions |
| Node census | `captured-data/btcnodes-nodes/` | Historical node data | Measured (B) | Node detail observations |

---

## 2. Source Classification Summary

| Classification | Count | Sources |
|----------------|-------|---------|
| Measured (Grade A) | 3 | Bitcoin Core consensus rules, Erlay topology, Liu et al. 2021 |
| Measured (Grade B) | 12 | Block stats, fee captures, block explorer data, node crawls, vendor pricing |
| Modelled (Grade C) | 4 | Node cost component sum, bandwidth cost proxy, block size approximation, SCCR-A calculation |
| Assumption (Grade D) | 2 | N=32,000 (deprecated), N=60,000 (retired) |

---

## 3. Source-to-Question Mapping

| Question | Primary Sources | Supporting Sources | Evidence Grade |
|----------|-----------------|-------------------|----------------|
| Q1: Block Resource Consumption | `captured-data/bsahi.db`, `captured-data/mempool.space/`, `captured-data/blockchain.info/rawblock/` | `captured-data/esplora/` | Measured (B) |
| Q2: Validation Workload | `captured-data/bsahi.db`, `captured-data/esplora/` | `captured-data/blockchain.info/rawblock/` | Measured (B) |
| Q3: Storage and UTXO State | `captured-data/blockchain.info/rawblock/`, `captured-data/esplora/` | `captured-data/blockchair/` | Measured (B) |
| Q4: Propagation and Relay | `captured-data/bsahi.db`, `research/verification_appendix.md` §5.5 | `captured-data/mempool.space/` | Measured (B) + Modelled (C) |
| Q5: Fee Revenue and Markets | `research/reproduce/input/fee_history_capture.json`, `captured-data/mempool.space/` | `captured-data/bsahi.db` | Measured (B) |
| Q6: Node Costs and Population | `captured-data/btcnodes/`, `captured-data/btcnodes-nodes/`, `research/verification_appendix.md` | `captured-data/btc-rpc/` | Measured (B) + Modelled (C) |
| Q7: Long-Term Economics | `captured-data/bsahi.db`, Bitcoin Core consensus rules | `research/verification_appendix.md` | Measured (B) + Modelled (C) |

---

## 4. Source Gaps and Missing Evidence

| Gap | Question(s) Affected | Impact | Mitigation |
|-----|---------------------|--------|------------|
| No `gettxoutsetinfo` captures | Q3 | Cannot measure UTXO set size directly | Use blockchain.info/blockchair as proxy |
| No pruned vs archival node split | Q3, Q6 | Cannot distinguish storage cost bearers | Document as unknown; use N as lower bound |
| No actual node operating bills | Q6 | C=$925/yr is component sum estimate | Label as modelled, not measured |
| No non-listening node population | Q6 | True N unknown; N is lower bound | Document as unknown; sensitivity analysis |
| No historical UTXO set time series | Q3 | Cannot track state growth over time | Use snapshots where available |
| No bandwidth bills from actual nodes | Q4 | cost_per_gb=$0.05/GB is retail proxy | Label as assumption, not measurement |
| No fee capture across multiple epochs | Q5 | Single 155-block sample may not represent typical markets | Acknowledge as limitation; use sensitivity analysis |
| No energy cost time series | Q7 | Energy cost estimates are static | Label as assumption |

---

## 5. Sign-off

This source inventory classifies every data source used by Research Area 001. Primary evidence is prioritized: Bitcoin Core protocol documentation, blockchain-derived observations, reproducible node measurements, peer-reviewed research, transparent infrastructure cost data, and verifiable historical datasets. Measured observations are distinguished from estimates and assumptions.

No confidence is assigned without supporting evidence.

**Adopted:** 2026-12-27  
**Version:** 1.0
