# Research Area 001 — Question Q7: Long-Term Infrastructure Economics

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q7  
**Status:** In progress  
**Date:** 2026-12-27  
**Milestone:** 006 — Q7 Long-Term Infrastructure Economics  
**Baseline:** model-spec.json v2.1.3 (commit `452126ab`, tag `sccr-v2.1.3`)

---

## 1. Research Question

**How does Bitcoin's fee market have a self-correcting mechanism that internalizes infrastructure costs endogenously as the subsidy declines?**

This question examines whether Bitcoin's fee market can adapt to declining block subsidies over successive halving epochs, and whether the economic incentives for both miners and node operators remain sustainable over long time horizons.

---

## 2. Research Design

### 2.1 Methodological Approach

This investigation examines the long-term economic dynamics of Bitcoin's fee market and infrastructure costs. It builds on Q5 (fee revenue) and Q6 (node operating costs and population uncertainty) research. The investigation follows all eight principles of RESEARCH-STANDARD-v1.0.md.

### 2.2 Eight Principles Application

| Principle | Application to Q7 |
|-----------|-----------------|
| Reproducibility | Long-term projections computable from subsidy schedule + fee market data |
| Provenance | Halving schedule, energy cost estimates, fee market history documented |
| Dimensional Integrity | Costs in USD/block over time, not abstract "security budget" |
| Version Control | Long-term model versioned separately from annual SCCR-A |
| Cross-Validation | Independent implementations project same fee-subsidy trajectory |
| Uncertainty | Price appreciation, fee market evolution, hardware progress acknowledged as uncertain |
| Historical Integrity | Historical subsidy/fee ratios preserved as dated observations |
| Independent Challenge | Red Team reviews whether endogenous fee correction is assumed or demonstrated |

---

## 3. Required Variables

| Variable | Symbol | Units | Type | Source |
|----------|--------|-------|------|--------|
| Block subsidy | subsidy_btc | BTC/block | Observed (protocol) | Bitcoin Core consensus rules |
| Block subsidy USD | subsidy_usd | USD/block | Derived | subsidy_btc × price_usd |
| Fee revenue per block | fee_usd | USD/block | Observed | Q5 frozen capture |
| Price appreciation | price_growth | %/year | Modelled (assumption) | Historical price data |
| Hardware efficiency | hash_rate_cost | USD/TH/s | Modelled (assumption) | Hardware market data |
| Electricity cost | elec_cost | USD/kWh | Modelled (assumption) | verifcation_appendix.md |
| Node operating cost | C | USD/year | Modelled (Q6) | verification_appendix.md |
| Node population | N | nodes | Observed (lower bound) | Q6 node population investigation |
| Block size | B_block | bytes | Modelled (assumption) | model-spec.json |

---

## 4. Data Sources

### Primary: Blockchain Protocol
- **Source:** Bitcoin Core consensus rules (halving schedule)
- **Content:** Block subsidy schedule (50 BTC initial, halves every 210,000 blocks)
- **Status:** Protocol-defined, deterministic

### Primary: Fee Market History
- **File:** `research/reproduce/input/fee_history_capture.json`
- **Content:** 155 blocks, heights 967,138–967,292
- **Status:** Frozen capture, immutable

### Primary: Node Operating Cost
- **File:** `research/verification_appendix.md` §3
- **Content:** C=$925/year component breakdown
- **Status:** Modelled estimate

### Primary: Node Population
- **File:** `captured-data/btcnodes/` (reachable-node crawl)
- **Content:** N=26,586, measured 2026-09-16
- **Status:** Observed, lower bound

---

## 5. Measurement Definitions

| Variable | Definition | Units | Measurement Type |
|----------|-----------|-------|-----------------|
| Subsidy per block | subsidy_btc | BTC/block | Observed (protocol) |
| Subsidy USD per block | subsidy_usd | USD/block | Derived (subsidy_btc × price_usd) |
| Fee revenue per block | fee_usd | USD/block | Observed (Q5 frozen capture) |
| Total miner revenue | total_miner_revenue | USD/block | Derived (subsidy_usd + fee_usd) |
| Fee-to-subsidy ratio | fee_subsidy_ratio | dimensionless | Derived (fee_usd / subsidy_usd) |
| Network operating cost per block | L_net | USD/block | Derived (Q6: C × N / R_blocks) |
| Fee-to-cost ratio | fee_cost_ratio | dimensionless | Derived (fee_usd / L_net) |

---

## 6. Research Questions (Q7.1–Q7.6)

| Q# | Question |
|----|----------|
| Q7.1 | How does miner revenue evolve as block subsidies decline? |
| Q7.2 | Can transaction fees become a more significant source of miner revenue? |
| Q7.3 | How do infrastructure costs evolve over time? |
| Q7.4 | How do miner economics and node economics interact? |
| Q7.5 | How resilient is the system under different economic conditions? |
| Q7.6 | What are the long-term infrastructure sustainability uncertainties? |

---

## 7. Known Uncertainties

| Uncertainty | Severity | Description |
|-------------|----------|-------------|
| Fee market evolution | High | Future fee levels unknown; depends on demand |
| Price appreciation | High | BTC price trajectory unknown |
| Hardware progress | Medium | Mining hardware efficiency improvements unknown |
| Electricity cost | Medium | Regional variation, future price changes |
| Node population | High | N=26,586 is lower bound; true N unknown |
| Geographic concentration | Medium | Mining and node concentration unknown |

---

## 8. Deliverables

| Deliverable | File | Status |
|-------------|------|--------|
| Q7 methodology | `research/area-001/question-Q7/reports/Q7-methodology.md` | This document |
| Historical subsidy and fee analysis | `research/area-001/question-Q7/reports/subsidy_fee_analysis.md` | To be produced |
| Long-term miner revenue model | `research/area-001/question-Q7/reports/miner_revenue_model.md` | To be produced |
| Infrastructure cost evolution model | `research/area-001/question-Q7/reports/infrastructure_cost_model.md` | To be produced |
| Conditional economic scenarios | `research/area-001/question-Q7/reports/economic_scenarios.md` | To be produced |
| Miner versus node economics | `research/area-001/question-Q7/reports/miner_node_economics.md` | To be produced |
| Sensitivity and uncertainty register | `research/area-001/question-Q6/reports/uncertainty_register.md` | Referenced from Q6 |
| Falsification report | `research/area-001/question-Q7/reports/falsification_report.md` | To be produced |
| Q7 acceptance report | `research/area-001/question-Q7/reports/q7_acceptance_report.md` | To be produced |

---

## 8. Sign-off

This methodology establishes the framework for Q7 investigation. No new headline metrics are produced. No economic conclusions are drawn beyond what the evidence supports.

**Adopted:** 2026-12-27  
**Version:** 1.0
