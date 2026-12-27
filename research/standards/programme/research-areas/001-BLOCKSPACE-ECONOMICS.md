# Research Area 001 — Block-Space Economics

**Standard:** RESEARCH-STANDARD-v1.0.md
**Area ID:** 001
**Area Name:** Block-Space Economics
**Status:** Established
**Date:** 2026-12-27
**Lead metric:** SCCR-A

---

## 1. Research Question

**How does Bitcoin's block space translate into measurable infrastructure costs, economic incentives, and resource consumption across the network?**

This is the foundational question of the BitcoinSahi research programme. Every sub-question below must be answered using the eight principles of Research Standard v1.0: reproducibility, provenance, dimensional integrity, version control, cross-validation, uncertainty, historical integrity, and independent challenge.

---

## 2. The Seven Measurable Questions

### Q1: Block Resource Consumption and Composition

**Question:** What resources does each Bitcoin block actually consume (replicated storage, UTXO state growth, validation work, relay bandwidth), and how do these vary across the fee spectrum?

| Principle | Application |
|-----------|-------------|
| Reproducibility | Every block's resource consumption must be computable from committed capture data |
| Provenance | Each resource traceable to `captured-data/` inputs (block stats, UTXO snapshots, relay traces) |
| Dimensional Integrity | Storage in bytes, validation in sigops/weight units, bandwidth in GB/year |
| Version Control | Block composition methodology versioned in `model-spec.json` |
| Cross-Validation | Independent implementations (Python/C/JS) compute same per-block resource totals |
| Uncertainty | Block size variance, witness vs non-witness byte split documented |
| Historical Integrity | Pre-correction block composition values preserved in git history |
| Independent Challenge | Red Team review of block composition assumptions |

---

### Q2: Actual Validation Workload

**Question:** What is the actual computational workload of validating a block (signature verification, UTXO lookups, script execution), and how does it scale with block composition?

| Principle | Application |
|-----------|-------------|
| Reproducibility | Validation workload computable from block data without node software |
| Provenance | Sigop counts, script sizes, witness data from captured block stats |
| Dimensional Integrity | Validation cost in sigops/block, weight units/block, not abstract "complexity" |
| Version Control | Validation workload formula versioned separately from storage cost |
| Cross-Validation | Python and C implementations produce identical per-block validation estimates |
| Uncertainty | Hardware variance (CPU, memory, disk I/O) acknowledged; workload is hardware-independent |
| Historical Integrity | Pre-correction validation workload values preserved |
| Independent Challenge | Red Team reviews whether sigop-based validation correlates with actual node cost |

---

### Q3: Historical Data Storage and Active UTXO State

**Question:** What is the cumulative storage cost of the blockchain (historical data that must be retained) versus the active UTXO state (current state that must be indexed), and who bears each cost?

| Principle | Application |
|-----------|-------------|
| Reproducibility | Blockchain size and UTXO set size computable from node data |
| Provenance | Blockchain.info, blockchair, esplora endpoints as sources |
| Dimensional Integrity | Storage in GB, not abstract "data"; UTXO count separate from byte size |
| Version Control | Storage vs state split versioned independently |
| Cross-Validation | Multiple explorers (mempool.space, blockchair, blockchain.info) compared |
| Uncertainty | Pruned vs archival node split documented; N is a lower bound |
| Historical Integrity | Historical storage estimates preserved as dated snapshots |
| Independent Challenge | Red Team reviews whether UTXO growth rate assumptions are justified |

---

### Q4: Transaction Propagation and Relay Infrastructure

**Question:** What is the marginal bandwidth-propagation cost per block, how does it scale with network size, and is it internalized by fees?

| Principle | Application |
|-----------|-------------|
| Reproducibility | Propagation cost computable from block size × node count × bandwidth price |
| Provenance | `bw_cost_per_year_node` from `research/verification_appendix.md` §5.5 |
| Dimensional Integrity | Bandwidth in GB/year, cost in USD/GB, not abstract "network cost" |
| Version Control | Propagation cost formula versioned separately from storage cost |
| Cross-Validation | Independent implementations agree on per-block propagation cost |
| Uncertainty | Retail vs datacenter bandwidth costs documented as range |
| Historical Integrity | Pre-correction propagation estimates preserved |
| Independent Challenge | Red Team reviews whether marginal vs flat-rate bandwidth distinction is valid |

---

### Q5: Miner Fee Revenue and Block-Space Markets

**Question:** How does miner fee revenue vary across blocks, what determines block-space pricing, and how does fee revenue compare to resource costs?

| Principle | Application |
|-----------|-------------|
| Reproducibility | Fee revenue computable from `fee_history_capture.json` frozen capture |
| Provenance | mempool.space API + Bitcoin Core capture; timestamps and prices documented |
| Dimensional Integrity | Fee revenue in USD/block, not abstract "fee level" |
| Version Control | Fee capture methodology versioned; frozen input is immutable |
| Cross-Validation | All three implementations compute identical per-block fee revenue |
| Uncertainty | USD conversion source (mempool.space) documented; price timestamp alignment noted |
| Historical Integrity | Historical fee captures preserved; pre-correction values not silently altered |
| Independent Challenge | Red Team reviews whether fee capture is representative of the broader market |

---

### Q6: Node Operating Costs and Population Uncertainty

**Question:** What does it cost to operate a Bitcoin node, how many nodes bear that cost, and how does population uncertainty affect the coverage ratio?

| Principle | Application |
|-----------|-------------|
| Reproducibility | Node cost components (166.67+600+157.68≈925) documented and auditable |
| Provenance | `research/verification_appendix.md` component breakdown |
| Dimensional Integrity | Node cost in USD/year, not abstract "operating expense" |
| Version Control | Node cost formula versioned; N=26,586 labeled as lower bound |
| Cross-Validation | Cost components independently verifiable from appendix |
| Uncertainty | Population uncertainty explicitly modeled (reachable floor vs total unknown) |
| Historical Integrity | N=32,000 addrman deprecation documented; not erased |
| Independent Challenge | Red Team reviews whether reachable-node floor is appropriate denominator |

---

### Q7: Long-Term Infrastructure Economics

**Question:** Does Bitcoin's fee market have a self-correcting mechanism that internalizes infrastructure costs endogenously as the subsidy declines?

| Principle | Application |
|-----------|-------------|
| Reproducibility | Long-term projections computable from subsidy schedule + fee market data |
| Provenance | Halving schedule, energy cost estimates, fee market history documented |
| Dimensional Integrity | Costs in USD/block over time, not abstract "security budget" |
| Version Control | Long-term model versioned separately from annual SCCR-A |
| Cross-Validation | Independent implementations project same fee-subsidy trajectory |
| Uncertainty | Price appreciation, fee market evolution, hardware progress all acknowledged as uncertain |
| Historical Integrity | Historical subsidy/fee ratios preserved as dated observations |
| Independent Challenge | Red Team reviews whether endogenous fee correction is assumed or demonstrated |

---

## 3. What Is Established vs What Is Assumption

### Established (verifiable from repository evidence)

| Finding | Value | Source |
|---------|-------|--------|
| SCCR-A | 2.896450 | 3 implementations agree (max deviation 5e-7) |
| L_net (annual) | 467.5653 USD/block | C × N / R_blocks from model-spec v2.1.3 |
| Average fee revenue | $1,354.28/block | 155-block frozen capture, heights 967138–967292 |
| N | 26,586 | btcnodes reachable-node crawl, 2026-09-16 (Grade B floor) |
| C | 925 USD/year | Component sum (166.67+600+157.68≈924.35) |

### Assumption (not independently established)

| Assumption | Value | Basis | Confidence |
|------------|-------|-------|------------|
| C = $925/year | Component sum | `verification_appendix.md` | Modelled |
| B_block = 1.5MB | Representative size | Captured-data block_stats | Assumption |
| N floor validity | Reachable ≠ total | btcnodes methodology | Conservative bound |
| fee_USD price alignment | mempool.space timestamps | External source | Minor uncertainty |

---

## 4. Evidence Base Structure

Every investigation under Area 001 must produce:

```
/research/standards/programme/research-areas/001-BLOCKSPACE-ECONOMICS/
├── QUESTION-Q1-BLOCK-RESOURCE.md      (Q1 documentation)
├── QUESTION-Q2-VALIDATION-WORKLOAD.md (Q2 documentation)
├── QUESTION-Q3-STORAGE-AND-UTXO.md    (Q3 documentation)
├── QUESTION-Q4-PROPAGATION.md          (Q4 documentation)
├── QUESTION-Q5-FEE-REVENUE.md          (Q5 documentation)
├── QUESTION-Q6-NODE-COSTS.md           (Q6 documentation)
├── QUESTION-Q7-LONG-TERM.md            (Q7 documentation)
├── evidence/                           (committed capture data)
├── implementations/                    (JS, Python, C cross-validation)
└── red-team/                           (Red Team findings per question)
```

---

## 5. Adoption Checklist (per investigation)

Before any Q1–Q7 result is published:

- [ ] Formula is in `model-spec.json` with explicit units
- [ ] Input has `canonicalSource` and capture date
- [ ] `spec_version` is updated if methodology changed
- [ ] At least two independent implementations agree
- [ ] Estimate vs measurement is explicitly labeled
- [ ] Correction history preserved (no silent data alteration)
- [ ] Red Team findings documented (Critical/High must be resolved)
- [ ] SCCR-A vs SCCR-S distinction maintained (if storage-related)

---

## 6. What Is Not Part of Area 001

- **SCCR-S (storage economics):** Reserved for future work under Area 002, based on measured storage-specific costs
- **Dashboard headlines:** No new headline metric until the evidence base is established
- **Long-term sustainability claims:** Q7 bounds the parameter space; it does not settle the question

---

## 7. Next Steps

| Step | Description | Status |
|------|-------------|--------|
| Q1 | Document block resource consumption framework | In progress |
| Q2 | Document validation workload methodology | Not started |
| Q3 | Document storage vs UTXO state split | Not started |
| Q4 | Document propagation cost model | Not started |
| Q5 | Document fee revenue capture methodology | Partially complete (frozen capture) |
| Q6 | Document node cost and population uncertainty | Partially complete |
| Q7 | Document long-term infrastructure economics framing | Not started |
| All | Red Team review for each question | Not started |

---

## 8. Sign-off

This area document establishes the evidence-first approach for Research Area 001. No dashboard headline or new metric will be published until the underlying evidence base for each question satisfies all eight principles of RESEARCH-STANDARD-v1.0.md.

**Adopted:** 2026-12-27
**Version:** 1.0
