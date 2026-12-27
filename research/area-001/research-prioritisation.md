# Research Area 001 — Prioritisation

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Status:** In progress  
**Date:** 2026-12-27  

---

## Purpose

This document evaluates each of the seven research questions in Area 001 against four prioritisation criteria:

1. **Strongest available evidence** — How much directly measured, verifiable data exists?
2. **Clearest measurement methodology** — How well-defined is the measurement method?
3. **Greatest potential research contribution** — How much new knowledge would this add?
4. **Fewest unresolved dependencies** — How few other questions must be answered first?

The goal is to recommend ONE question for the first full investigation — the one that builds the strongest evidence base first.

---

## 1. Evaluation Matrix

| Question | Strongest Evidence | Clearest Methodology | Greatest Contribution | Fewest Dependencies | Overall Rank |
|----------|-------------------|---------------------|----------------------|---------------------|-------------|
| Q1: Block Resource Consumption | Medium | Medium | Medium | High | 4 |
| Q2: Validation Workload | Low | Medium | Medium | Medium | 6 |
| Q3: Storage and UTXO State | Medium | High | High | Medium | 2 |
| Q4: Propagation and Relay | Medium | Medium | Medium | High | 3 |
| Q5: Fee Revenue and Markets | High | High | Medium | High | 1 |
| Q6: Node Costs and Population | Medium | Medium | High | Medium | 5 |
| Q7: Long-Term Economics | Low | Low | High | Low | 7 |

---

## 2. Detailed Evaluation

### Q1: Block Resource Consumption and Composition

**Strongest evidence:** Medium — `captured-data/bsahi.db` contains block stats, but per-block resource composition is not fully instrumented.

**Clearest methodology:** Medium — block size and sigop counts are measurable, but resource consumption aggregation is not standardised.

**Greatest contribution:** Medium — provides foundational data for all other questions, but is largely descriptive.

**Fewest dependencies:** High — no other question must be answered first; Q1 is foundational.

**Verdict:** Good candidate, but primarily descriptive. Does not answer economic questions directly.

---

### Q2: Validation Workload

**Strongest evidence:** Low — sigop counts are measurable, but actual validation time is not measured.

**Clearest methodology:** Medium — sigop counting is well-defined, but cost-per-sigop is assumed.

**Greatest contribution:** Medium — validates whether sigop-based cost models match reality.

**Fewest dependencies:** Medium — depends on Q1 (block composition affects validation workload).

**Verdict:** Important but depends on Q1; sigop-to-cost correlation is unproven.

---

### Q3: Storage and UTXO State

**Strongest evidence:** Medium — blockchain size and UTXO set size are measurable from node data, but pruned vs archival split is unknown.

**Clearest methodology:** High — `gettxoutsetinfo` provides direct UTXO set measurement; blockchain size is computable from block headers.

**Greatest contribution:** High — directly addresses the storage cost question that SCCR-A attempts to model but does not measure.

**Fewest dependencies:** Medium — depends on Q1 (block size affects storage growth rate).

**Verdict:** Strong candidate — directly measurable, high contribution, foundational to SCCR-S (future storage economics work).

---

### Q4: Transaction Propagation and Relay Infrastructure

**Strongest evidence:** Medium — block size and node count are measurable, but propagation factor and actual bandwidth costs are unknown.

**Clearest methodology:** Medium — propagation cost is computable from block size × node count × bandwidth price, but bandwidth cost is a retail proxy.

**Greatest contribution:** Medium — addresses bandwidth cost component of node operating costs.

**Fewest dependencies:** High — no other question must be answered first.

**Verdict:** Good candidate, but propagation factor and bandwidth cost are significant unknowns.

---

### Q5: Miner Fee Revenue and Block-Space Markets

**Strongest evidence:** High — `research/reproduce/input/fee_history_capture.json` contains 155 blocks with measured fees and USD prices. All three implementations agree on per-block fee revenue.

**Clearest methodology:** High — fee revenue = avgFees_sats / 1e8 × USD_price is directly computable from captured data; no assumptions required.

**Greatest contribution:** Medium — provides the numerator for SCCR-A and establishes the fee market baseline. Already well-documented.

**Fewest dependencies:** High — no other question must be answered first; fee capture is already frozen and versioned.

**Verdict:** **Strongest candidate** — highest evidence quality, clearest methodology, minimal dependencies, and directly feeds into SCCR-A validation.

---

### Q6: Node Costs and Population

**Strongest evidence:** Medium — N=26,586 is measured (btcnodes crawl), but C=$925/year is a component sum estimate, not a measured bill.

**Clearest methodology:** Medium — N is measurable; C is a component sum with rounding (924.35 rounded to 925).

**Greatest contribution:** High — C and N are the two dominant inputs to SCCR-A; improving them directly improves SCCR-A accuracy.

**Fewest dependencies:** Medium — depends on Q1 (block size affects L_net calculation).

**Verdict:** Strong candidate — directly addresses the two most uncertain inputs to SCCR-A, but C is an estimate, not a measurement.

---

### Q7: Long-Term Infrastructure Economics

**Strongest evidence:** Low — subsidy schedule is deterministic, but fee market evolution, price appreciation, and hardware progress are unknown.

**Clearest methodology:** Low — long-term projections require assumptions about future fee markets, price, and hardware costs.

**Greatest contribution:** High — addresses the ultimate question of Bitcoin's economic sustainability.

**Fewest dependencies:** Low — depends on Q5 (fee revenue) and Q6 (node costs).

**Verdict:** Important but premature — depends on Q5 and Q6; too many unknowns for first investigation.

---

## 3. Prioritisation Summary

| Rank | Question | Evidence Strength | Methodology Clarity | Contribution | Dependencies | Recommendation |
|------|----------|-------------------|---------------------|--------------|--------------|----------------|
| 1 | Q5: Fee Revenue and Markets | High | High | Medium | High | **Investigate first** |
| 2 | Q3: Storage and UTXO State | Medium | High | High | Medium | Investigate second |
| 3 | Q4: Propagation and Relay | Medium | Medium | Medium | High | Investigate third |
| 4 | Q1: Block Resource Consumption | Medium | Medium | Medium | High | Investigate fourth |
| 5 | Q6: Node Costs and Population | Medium | Medium | High | Medium | Investigate fifth |
| 6 | Q2: Validation Workload | Low | Medium | Medium | Medium | Investigate sixth |
| 7 | Q7: Long-Term Economics | Low | Low | High | Low | Investigate last |

---

## 4. Recommended First Investigation: Q5

**Question:** How does miner fee revenue vary across blocks, what determines block-space pricing, and how does fee revenue compare to resource costs?

**Why Q5 first:**

1. **Strongest evidence** — The frozen 155-block capture is committed to the repository, immutable, and independently verifiable. All three implementations agree on per-block fee revenue.

2. **Clearest methodology** — fee_usd = avgFees_sats / 1e8 × USD_price is directly computable with no assumptions. No model dependencies.

3. **Immediate utility** — Q5 provides the fee revenue numerator for SCCR-A. Improving fee revenue measurement directly improves SCCR-A accuracy.

4. **Minimal dependencies** — No other question must be answered first. Can be investigated independently.

5. **Existing infrastructure** — The frozen capture, cross-check script, and three implementations already exist. No new tooling required.

**Concrete next steps for Q5:**

1. Document the frozen capture methodology in detail (capture script, API source, timestamp alignment).
2. Compute per-block fee revenue from the frozen capture using an independent implementation (not importing existing code).
3. Compare mean vs median fee revenue; document outlier sensitivity.
4. Assess temporal stability: split capture into temporal segments; compute SCCR-A for each segment.
5. Assess block selection bias: compare frozen capture blocks to broader block population.
6. Document Red Team findings: does the fee capture represent typical market conditions?

**Expected output:** A documented fee revenue measurement methodology with uncertainty bounds, ready to feed into Q6 (node costs) and Q7 (long-term economics).

---

## 5. Investigations NOT to Start First

| Question | Reason to defer |
|----------|-----------------|
| Q7: Long-Term Economics | Depends on Q5 (fee revenue) and Q6 (node costs); too many unknowns |
| Q2: Validation Workload | Sigop-to-cost correlation unproven; hardware variance unmeasured |
| Q3: Storage and UTXO State | Pruned vs archival split unknown; `gettxoutsetinfo` not yet captured |
| Q6: Node Costs and Population | C=$925/yr is an estimate; N is a lower bound; both need measurement |

---

## 6. Sign-off

This prioritisation evaluates each of the seven research questions in Area 001 against four criteria. Q5 (Miner Fee Revenue and Block-Space Markets) is recommended for first investigation due to strongest evidence, clearest methodology, minimal dependencies, and direct utility to SCCR-A validation.

No new headline metrics are produced. No economic conclusions are drawn. All seven questions remain open for investigation.

**Adopted:** 2026-12-27  
**Version:** 1.0
