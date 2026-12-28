# Research Area 001 — Question Q6: Node Operating Costs and Population Uncertainty

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q6  
**Status:** In progress  
**Date:** 2026-12-27  
**Milestone:** 005 — Q6 Node Operating Costs and Population Uncertainty  
**Baseline:** model-spec.json v2.1.3 (commit `452126ab`, tag `sccr-v2.1.3`)

---

## 1. Research Question

**Question:** What does it cost to operate a Bitcoin node, how many nodes bear that cost, and how does population uncertainty affect the coverage ratio?

This question addresses the two most uncertain inputs to SCCR-A:
- **C** = annual node operating cost (currently $925/year, component sum)
- **N** = reachable/listening node population (currently 26,586, lower bound)

Together, C × N = L_net (annual network operating cost), which is the denominator of SCCR-A.

---

## 2. Research Design

### 2.1 Methodological Approach

This investigation operates in seven phases:

1. **Phase 1 — Recover Research Design:** Review Q6 specification, model-spec v2.1.3 assumptions, and verification_appendix.md component breakdown.
2. **Phase 2 — Node Operating Costs:** Investigate hardware acquisition/depreciation, storage, electricity, bandwidth, maintenance, and geographic cost variation.
3. **Phase 3 — Node Population:** Investigate reachable node observations, historical data, measurement limitations, hidden node uncertainty, and defensible bounds.
4. **Phase 4 — Independent Cost Model:** Build an independent cost model with defensible cost ranges and traceable inputs.
5. **Phase 5 — SCCR Sensitivity:** Investigate how alternative defensible values of C and N affect SCCR-A.
6. **Phase 6 — Falsification:** Challenge cost assumptions and node population estimates.
7. **Phase 7 — Deliverables:** Produce all required outputs.

### 2.2 Eight Principles Application

| Principle | Application to Q6 |
|-----------|-----------------|
| Reproducibility | Cost calculations reproducible from committed inputs; independent implementation reproduces all results |
| Provenance | Every cost component has traceable source (file path, URL, crawl timestamp) |
| Dimensional Integrity | Node cost in USD/year; node count in nodes; L_net in USD/block |
| Version Control | Model-spec.json v2.1.3 preserved; Q6 methodology versioned separately |
| Cross-Validation | Independent cost model calculations verified against existing model-spec.json values |
| Uncertainty | C and N ranges documented; estimates labeled as estimates |
| Historical Integrity | N=32,000 deprecation documented; pre-v2.1.2 values preserved |
| Independent Challenge | Red Team review of cost assumptions and node population estimates |

---

## 3. Required Variables

| Variable | Symbol | Units | Type | Source |
|----------|--------|-------|------|--------|
| Annual node operating cost | C | USD/year | Modelled (component sum) | verification_appendix.md |
| Reachable/listening nodes | N | nodes | Observed (measured floor) | btcnodes crawl, 2026-09-16 |
| Total node population | N_true | nodes | Unknown | Not measured |
| Hardware cost per 3 years | C_hw | USD/3yr | Modelled (component sum) | verification_appendix.md §1 |
| Bandwidth cost per year | C_bw | USD/year | Modelled (retail proxy) | verification_appendix.md §2 |
| Electricity cost per year | C_elec | USD/year | Modelled (assumption) | verification_appendix.md §3 |
| Block size | B_block | bytes | Input (assumption) | model-spec.json |
| Blocks per year | R_blocks | blocks/year | Derived | 365.25 × 24 × 6 |
| Cost per byte | cb | USD/byte | Derived | C / B_all_yr |
| Cost per block per node | L | USD/block | Derived | cb × B_block |
| Annual network cost per block | L_net | USD/block | Derived | L × N |
| SCCR-A | fee_USD / L_net | dimensionless | Derived | fee_USD / L_net |

---

## 4. Data Sources

### Primary: Model Specification
- **File:** `research/model-spec.json` v2.1.3
- **Quantities:** C=925 USD/year, N=26,586 nodes, T=10 years, B_block=1,500,000 bytes
- **Status:** Canonical, versioned, frozen at tag `sccr-v2.1.3`

### Primary: Verification Appendix
- **File:** `research/verification_appendix.md`
- **Content:** Component breakdown of C=$925/year (hardware $167/yr, bandwidth $600/yr, electricity $158/yr)
- **Status:** Canonical, component-sum model

### Primary: Node Census
- **File:** `captured-data/btcnodes/` (reachable-node crawl)
- **Content:** btcnodes reachable-node crawl, 2026-09-16, N=26,586
- **Status:** Observed, Grade B floor

### Primary: Node Detail Data
- **Directory:** `captured-data/btcnodes-nodes/`
- **Content:** Per-node details (address, port, version, user_agent, services, height, country, etc.)
- **Status:** Observed, multiple pages

---

## 5. Measurement Definitions

| Variable | Definition | Units | Measurement Type |
|----------|-----------|-------|-----------------|
| C | Annual node operating cost | USD/year | Modelled (component sum: hardware + bandwidth + electricity) |
| N | Reachable/listening nodes | nodes | Observed (btcnodes crawl, lower bound) |
| N_true | Total node population | nodes | Unknown (not measured) |
| C_hw | Hardware acquisition + depreciation | USD/year | Modelled (component sum) |
| C_bw | Bandwidth cost per year | USD/year | Modelled (retail proxy) |
| C_elec | Electricity cost per year | USD/year | Modelled (assumption) |
| L | Cost per node per block | USD/block | Derived (cb × B_block) |
| L_net | Annual network cost per block | USD/block | Derived (L × N) |
| SCCR-A | Fee revenue / L_net | dimensionless | Derived (fee_USD / L_net) |

---

## 6. Known Uncertainties

| Uncertainty | Severity | Description |
|-------------|----------|-------------|
| N is lower bound | Critical | True node population unknown; likely > 26,586 |
| C is estimate | High | Component sum, not measured bill |
| Hardware heterogeneity | Medium | Costs vary by hardware, location, electricity |
| Geographic cost variation | Medium | Bandwidth and electricity costs vary by region |
| Hardware replacement cycle | Medium | 3-year assumption may not reflect reality |

---

## 7. Potential Methodological Biases

| Bias | Description | Mitigation |
|------|-------------|------------|
| Reachable-node bias | btcnodes crawl misses non-listening nodes | Label as lower bound; document range |
| Component sum bias | C=$925/yr may not reflect actual bills | Label as modelled; document components |
| Hardware homogeneity | Assumes uniform node hardware | Document as assumption; sensitivity analysis |
| Geographic uniformity | Assumes uniform electricity/bandwidth costs | Document as assumption; geographic analysis |

---

## 8. Falsification Criteria

| Criterion | Threshold | Action if Failed |
|-----------|-----------|------------------|
| Cost components sum to C | Sum must equal 925 | Re-examine component assumptions |
| Node count is reproducible | btcnodes crawl reproducible | Document crawl methodology |
| L_net calculation correct | L × N = 467.5653 | Recompute independently |
| SCCR-A calculation correct | fee_USD / L_net = 2.896450 | Recompute independently |

---

## 9. Deliverables

| Deliverable | File | Status |
|-------------|------|--------|
| Q6 methodology | `research/area-001/question-Q6/reports/Q6-methodology.md` | This document |
| Cost evidence register | `research/area-001/question-Q6/reports/cost_evidence_register.md` | To be produced |
| Node population investigation | `research/area-001/question-Q6/reports/node_population.md` | To be produced |
| Independent cost model | `research/area-001/question-Q6/reports/independent_cost_model.md` | To be produced |
| Geographic cost analysis | `research/area-001/question-Q5/reports/geographic_cost_analysis.md` | To be produced |
| Sensitivity analysis | `research/area-001/question-Q5/reports/sensitivity_analysis.md` | To be produced |
| Uncertainty register | `research/area-001/question-Q5/reports/uncertainty_register.md` | To be produced |
| Falsification report | `research/area-001/question-Q5/reports/falsification_report.md` | To be produced |
| Q6 acceptance report | `research/area-001/question-Q5/reports/q6_acceptance_report.md` | To be produced |

---

## 8. Sign-off

This methodology establishes the framework for Q6 investigation. No new headline metrics are produced. No economic conclusions are drawn beyond the corrected SCCR-A result.

**Adopted:** 2026-12-27  
**Version:** 1.0
