# Research Area 001 — Evidence Register

**Standard:** RESEARCH-STANDARD-v1.0.md
**Area ID:** 001 — Block-Space Economics
**Status:** In progress
**Date:** 2026-12-27
**Source:** research/standards/programme/research-areas/001-BLOCKSPACE-ECONOMICS.md

---

## Purpose

This document registers the evidence required for each of the seven approved research questions in Research Area 001. It is an evidence inventory, not a results document. No headline metrics are produced here, and no economic conclusions are drawn.

The seven questions are preserved exactly as approved in the area document and are not rewritten, replaced, or expanded.

---

## Q1: Block Resource Consumption and Composition

**Question:** What resources does each Bitcoin block actually consume (replicated storage, UTXO state growth, validation work, relay bandwidth), and how do these vary across the fee spectrum?

### Required variables
- Block size (bytes), witness vs non-witness byte split
- UTXO state growth (inputs consumed, outputs created)
- Signature operations (sigops) per block
- Script execution complexity
- Relay bandwidth per block
- Block height and timestamp
- Fee rate (sat/vB)

### Primary data sources
- `captured-data/bsahi.db` (block_stats spool)
- `captured-data/esplora/` (per-block API captures)
- `captured-data/mempool.space/` (mempool fee history)
- Bitcoin Core `getblockstats` / `getblockheader` outputs

### Available historical datasets
- `captured-data/2026-12-27_*.json` (daily captures, multiple timestamps)
- `captured-data/blockchain.info/rawblock/` (historical block data)
- `research/reproduce/input/fee_history_capture.json` (155 blocks, heights 967138–967292)

### Data collection methods
- Block stats capture via Bitcoin Core RPC
- API polling from mempool.space and blockchain.info
- Spool-based persistence (JSONL queue)

### Measurement definitions and units
- Storage: bytes (replicated across N nodes)
- UTXO state: count of UTXOs created/destroyed, bytes of state growth
- Validation: sigops/block, weight units/block
- Bandwidth: GB/year propagated
- Fee rate: sat/vB

### Reproducibility requirements
- Frozen capture must be committed to `research/reproduce/input/`
- Per-block computation must match across JS, Python, C implementations
- Block composition methodology versioned in `model-spec.json`

### Known uncertainties
- Block size variance across the network
- Witness vs non-witness byte split accuracy
- Pruned vs archival node storage split

### Potential methodological biases
- Sample bias: frozen capture covers specific fee regime
- Block size averaging masks per-block variance
- Relay cost assumes all nodes relay all blocks

### Falsification criteria
- If per-block resource totals computed by independent implementations differ by > 5e-5
- If block composition assumptions cannot be reproduced from captured data

### Missing evidence
- Per-block UTXO set snapshots (state growth requires before/after state)
- Relay measurement (actual bytes propagated, not theoretical)
- Node hardware heterogeneity (validation cost varies by hardware)

---

## Q2: Actual Validation Workload

**Question:** What is the actual computational workload of validating a block (signature verification, UTXO lookups, script execution), and how does it scale with block composition?

### Required variables
- Signature operations (sigops) per block
- Script size and complexity (opcodes, witness data)
- UTXO lookups per block
- Block weight units
- Validation time per block (node-specific)

### Primary data sources
- `captured-data/bsahi.db` (block_stats)
- `captured-data/esplora/` (per-block transaction data)
- Bitcoin Core `getblockstats` output

### Available historical datasets
- `captured-data/2026-12-27_*.json` (daily captures)
- `captured-data/blockchain.info/rawblock/` (raw block data)

### Data collection methods
- Block stats capture (sigops, weight, transaction count)
- Script parsing from raw transaction data
- Benchmark-based validation cost estimation

### Measurement definitions and units
- Validation workload: sigops/block, weight units/block
- Script complexity: opcodes/block, witness bytes/block
- UTXO operations: inputs consumed, outputs created per block

### Reproducibility requirements
- Validation workload formula versioned separately from storage cost
- Python and C implementations produce identical per-block estimates
- Computed from block data without requiring node software execution

### Known uncertainties
- Hardware variance (CPU, memory, disk I/O differ across nodes)
- Script execution cost varies by opcode type
- UTXO lookup cost depends on database implementation

### Potential methodological biases
- Sigop count may not correlate linearly with actual validation time
- Block composition assumed representative of all blocks
- Hardware-independent workload assumes homogeneous nodes

### Falsification criteria
- If Python and C implementations disagree on per-block validation estimates by > 5e-5
- If sigop-based validation does not correlate with measured node cost

### Missing evidence
- Actual node validation benchmarks (hardware-specific)
- UTXO database lookup cost measurements
- Script execution time profiling across node implementations

---

## Q3: Historical Data Storage and Active UTXO State

**Question:** What is the cumulative storage cost of the blockchain (historical data that must be retained) versus the active UTXO state (current state that must be indexed), and who bears each cost?

### Required variables
- Cumulative blockchain size (bytes) over time
- UTXO set size (count and bytes) over time
- Pruned vs archival node split
- Node operating cost per GB stored

### Primary data sources
- `captured-data/blockchain.info/` (blockchain.info API captures)
- `captured-data/blockchair/` (blockchair API captures)
- `captured-data/esplora/` (esplora API captures)
- Bitcoin Core `gettxoutsetinfo` output

### Available historical datasets
- `captured-data/blockchain.info/rawblock/` (raw block data)
- `captured-data/2026-12-27_*.json` (daily captures)
- `data/sccr.json`, `data/sccr_latest.json` (SCCR readings)

### Data collection methods
- Blockchain size from block header chain
- UTXO set size from `gettxoutsetinfo`
- Node census from btcnodes reachable-node crawl

### Measurement definitions and units
- Blockchain storage: GB (cumulative, historical)
- UTXO state: count and bytes (current state)
- Node count: reachable/listening nodes (lower bound)
- Cost allocation: USD/GB/year per node

### Reproducibility requirements
- Blockchain size and UTXO set size computable from node data
- Multiple explorers (mempool.space, blockchair, blockchain.info) compared
- Storage vs state split versioned independently

### Known uncertainties
- Pruned vs archival node split is unknown
- N is a lower bound (reachable nodes only)
- Actual node storage costs vary by hardware and retention policy

### Potential methodological biases
- Blockchain size growth assumed linear (ignores pruning)
- UTXO count treated as uniform cost (ignores UTXO age distribution)
- Node count treated as homogeneous (ignores hardware differences)

### Falsification criteria
- If multiple explorers disagree on blockchain size or UTXO count
- If storage cost per GB cannot be traced to a verifiable source

### Missing evidence
- Pruned vs archival node population split
- Actual per-GB storage costs by node type
- Historical UTXO set size time series

---

## Q4: Transaction Propagation and Relay Infrastructure

**Question:** What is the marginal bandwidth-propagation cost per block, how does it scale with network size, and is it internalized by fees?

### Required variables
- Block size (bytes)
- Node count (reachable/listening)
- Bandwidth cost per GB
- Propagation factor (how many times a block is relayed)
- Fee revenue per block

### Primary data sources
- `research/verification_appendix.md` §5.5 (bw_cost_per_year_node)
- `research/model-spec.json` (bw_GB_yr, bw_cost_per_year_node, bw_cost_per_year_net)
- `captured-data/bsahi.db` (block stats)

### Available historical datasets
- `data/sccr.json`, `data/sccr_latest.json` (SCCR readings with bw leg)
- `captured-data/2026-12-27_*.json` (daily captures)

### Data collection methods
- Block size from captured block stats
- Node count from btcnodes crawl
- Bandwidth cost from retail provider pricing ($0.05/GB proxy)

### Measurement definitions and units
- Bandwidth: GB/year
- Cost: USD/GB
- Propagation cost: USD/(node*year)
- Network cost: USD/year

### Reproducibility requirements
- Propagation cost computable from block size × node count × bandwidth price
- Independent implementations agree on per-block propagation cost
- Propagation cost formula versioned separately from storage cost

### Known uncertainties
- Retail vs datacenter bandwidth costs differ significantly
- Real node bills mostly flat-rate/unmetered (not marginal)
- Propagation factor (how many times each block is relayed) is assumed

### Potential methodological biases
- Marginal cost assumption (flat-rate ISPs don't charge per GB)
- Block size assumed representative of all blocks
- Node count treated as homogeneous

### Falsification criteria
- If propagation cost formula cannot be derived from model-spec.json quantities
- If independent implementations disagree on per-block propagation cost

### Missing evidence
- Actual node bandwidth bills (flat-rate vs metered)
- Real propagation factor measurements
- Geographic bandwidth cost variation

---

## Q5: Miner Fee Revenue and Block-Space Markets

**Question:** How does miner fee revenue vary across blocks, what determines block-space pricing, and how does fee revenue compare to resource costs?

### Required variables
- Average fees per block (satoshis)
- BTC/USD price at capture time
- Block height and timestamp
- Block size (bytes)
- Fee rate (sat/vB)

### Primary data sources
- `research/reproduce/input/fee_history_capture.json` (frozen capture)
- `captured-data/bsahi.db` (fee_history captures)
- mempool.space API

### Available historical datasets
- `research/reproduce/input/fee_history_capture.json` (155 blocks, heights 967138–967292)
- `captured-data/2026-12-27_*.json` (daily captures)
- `data/sccr.json`, `data/sccr_latest.json`

### Data collection methods
- Fee capture from mempool.space API
- Bitcoin Core fee estimation
- USD price from mempool.space

### Measurement definitions and units
- Fee revenue: USD/block (avgFees_sats / 1e8 × USD_price)
- Fee rate: sat/vB
- Fee revenue per block: USD/block

### Reproducibility requirements
- Fee revenue computable from frozen capture
- All three implementations compute identical per-block fee revenue
- Fee capture methodology versioned; frozen input is immutable

### Known uncertainties
- USD conversion source (mempool.space) alignment with block timestamps
- Single 155-block sample may not represent typical fee markets
- Fee capture period may not represent typical fee regimes

### Potential methodological biases
- Mean fee sensitive to high-fee outliers (19.7% difference from median)
- Sample bias: frozen capture covers specific fee regime
- Block selection may not be representative

### Falsification criteria
- If fee capture cannot be reproduced from frozen input
- If all three implementations do not compute identical per-block fee revenue

### Missing evidence
- Multi-epoch fee captures (different fee regimes)
- Mempool depth at time of block inclusion
- Fee rate distribution within blocks

---

## Q6: Node Operating Costs and Population Uncertainty

**Question:** What does it cost to operate a Bitcoin node, how many nodes bear that cost, and how does population uncertainty affect the coverage ratio?

### Required variables
- Node operating cost components (hardware, electricity, bandwidth, storage)
- Node count (reachable/listening)
- Node population distribution (pruned vs archival)
- Cost per node per year

### Primary data sources
- `research/verification_appendix.md` component breakdown (166.67+600+157.68≈925)
- `research/model-spec.json` (C=925, N=26,586)
- `captured-data/btcnodes/` (reachable-node crawl)
- `captured-data/btcnodes-nodes/` (node census data)

### Available historical datasets
- `captured-data/btcnodes/` (node census)
- `captured-data/btcnodes-nodes/` (node detail data)
- `data/sccr.json`, `data/sccr_latest.json` (SCCR readings using N)

### Data collection methods
- btcnodes reachable-node crawl
- Component cost breakdown (hardware, electricity, bandwidth, storage)
- Node census from multiple sources

### Measurement definitions and units
- Node cost: USD/year
- Node count: nodes (reachable/listening, lower bound)
- Cost allocation: USD/block per node
- Population: reachable vs total (unknown)

### Reproducibility requirements
- Node cost components documented and auditable
- Node cost formula versioned
- N=26,586 labeled as lower bound

### Known uncertainties
- N is a lower bound (non-listening nodes unobservable)
- True node population unknown
- Hardware variance across nodes

### Potential methodological biases
- Component sum assumes homogeneous node costs
- Reachable-node crawl may miss non-listening nodes
- $925/yr rounded from 924.35 (precision loss)

### Falsification criteria
- If cost components cannot be independently verified from appendix
- If N cannot be reproduced from btcnodes crawl

### Missing evidence
- Actual node operating bills (not estimates)
- Non-listening node population
- Hardware heterogeneity across nodes
- Geographic cost variation

---

## Q7: Long-Term Infrastructure Economics

**Question:** Does Bitcoin's fee market have a self-correcting mechanism that internalizes infrastructure costs endogenously as the subsidy declines?

### Required variables
- Subsidy schedule (halving epochs)
- Fee revenue history
- Energy cost estimates
- Hardware cost trajectory
- Node population trajectory

### Primary data sources
- Bitcoin Core (subsidy schedule)
- `research/reproduce/input/fee_history_capture.json` (fee history)
- `research/verification_appendix.md` (energy cost estimates)

### Available historical datasets
- `captured-data/2026-12-27_*.json` (daily captures)
- `research/reproduce/input/fee_history_capture.json` (fee capture)
- Bitcoin Core subsidy schedule (deterministic)

### Data collection methods
- Subsidy schedule from consensus rules
- Fee revenue from frozen capture
- Energy cost from verification_appendix.md

### Measurement definitions and units
- Subsidy: BTC/block (halves every 210,000 blocks)
- Fee revenue: USD/block
- Energy cost: USD/year
- Hardware cost: USD/TH/s or USD/year

### Reproducibility requirements
- Long-term projections computable from subsidy schedule + fee market data
- Independent implementations project same fee-subsidy trajectory
- Long-term model versioned separately from annual SCCR-A

### Known uncertainties
- Price appreciation is unknown
- Fee market evolution is unknown
- Hardware progress is unknown
- Node population trajectory is unknown

### Potential methodological biases
- Price appreciation assumed (or not assumed) in projections
- Fee market evolution assumed linear (may be step-function)
- Hardware progress assumed (Moore's Law may not hold)

### Falsification criteria
- If long-term model cannot be versioned separately from annual SCCR-A
- If independent implementations project different fee-subsidy trajectories

### Missing evidence
- Historical subsidy/fee ratio time series
- Energy cost measurements over time
- Hardware cost trajectory data
- Fee market regime change data

---

## 8. Cross-Question Dependencies

| Question | Depends on | Provides input to |
|----------|------------|-------------------|
| Q1 | None | Q2 (block composition affects validation) |
| Q2 | Q1 | Q6 (validation workload is node cost component) |
| Q3 | Q1 | Q6 (storage cost is node cost component) |
| Q4 | Q1 | Q6 (bandwidth cost is node cost component) |
| Q5 | Q1 | Q6/Q7 (fee revenue vs costs) |
| Q6 | Q1, Q2, Q3, Q4 | Q7 (node costs affect long-term economics) |
| Q7 | Q5, Q6 | None (terminal question) |

---

## 9. Sign-off

This evidence register establishes the required inputs, sources, and methods for each of the seven research questions in Area 001. No headline metrics are produced here. No economic conclusions are drawn. All seven questions are preserved exactly as approved; none are rewritten, replaced, or expanded.

**Adopted:** 2026-12-27  
**Version:** 1.0
