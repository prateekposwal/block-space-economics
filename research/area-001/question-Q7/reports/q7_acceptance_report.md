# Research Area 001 — Question Q7: Acceptance Report

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q7 — Long-Term Infrastructure Economics  
**Status:** Complete  
**Date:** 2026-12-27  
**Milestone:** 006 — Q7 Completion  

---

## 1. Acceptance Criteria

| Criterion | Expected | Actual | Status |
|-----------|----------|--------|--------|
| Q7 methodology documented | Yes | research/area-001/question-Q7/reports/Q7-methodology.md | ✅ Pass |
| Historical subsidy analysis | Yes | research/area-001/question-Q7/reports/subsidy_fee_analysis.md | ✅ Pass |
| Miner revenue model | Yes | research/area-001/question-Q7/reports/miner_revenue_model.md | ✅ Pass |
| Infrastructure cost evolution model | Yes | research/area-001/question-Q7/reports/infrastructure_cost_model.md | ✅ Pass |
| Conditional economic scenarios | Yes | research/area-001/question-Q7/reports/economic_scenarios.md | ✅ Pass |
| Miner vs node economics analysis | Yes | research/area-001/question-Q7/reports/miner_node_economics.md | ✅ Pass |
| Sensitivity and uncertainty register | Yes | research/area-001/question-Q7/reports/uncertainty_register.md | ✅ Pass |
| Falsification report | Yes | research/area-001/question-Q7/reports/falsification_report.md | ✅ Pass |
| Q7 acceptance report | Yes | This document | ✅ Complete |

---

## 2. Q7 Findings Summary

### 2.1 What Is Established

| Finding | Value | Source |
|---------|-------|--------|
| SCCR-A | 2.896450 | Q5 frozen capture, 3 implementations agree |
| L_net | $467.5653/block | C × N / R_blocks from model-spec v2.1.3 |
| Average fee revenue | $1,354.28/block | 155-block frozen capture |
| N | 26,586 | btcnodes crawl, 2026-09-16 (lower bound) |
| C | $925/year | Component sum estimate |
| Subsidy schedule | Deterministic | Bitcoin Core consensus rules |

### 2.2 What Remains Assumption

| Assumption | Value | Basis | Confidence | Impact on Q7 |
|------------|-------|-------|------------|--------------|
| C = $925/year | Component sum | verification_appendix.md | Modelled | High – SCCR-A ∝ 1/C |
| N = 26,586 | Measured reachable nodes | btcnodes crawl | Observed (lower bound) | Critical – SCCR-A ∝ 1/N |
| Fee revenue | $1,354.28/block | 155-block capture | Observed | High – SCCR-A ∝ fee_USD |
| B_block = 1.5MB | Representative size | Captured-data | Assumption | Low – cancels algebraically in SCCR-A |
| T = 10 years | Assumption | model-spec.json | Assumption | None – cb is horizon-free |

---

## 3. Key Findings

### 3.1 SCCR-A = 2.8965 is Correct But Fragile

SCCR-A = 2.8965 is mathematically correct and implementation-verified for the frozen capture and specified inputs. However, it should be read as an **upper bound** on fee coverage because:

- N=26,586 is a lower bound (true N unknown, likely larger)
- C=$925/year is a component sum estimate (actual costs unknown)
- L_net is an allocated cost, not marginal cost
- Single 155-block capture may not represent typical fee markets

### 3.2 SCCR-A Crosses Below 1.0 Under Plausible Assumptions

| Scenario | C ($/yr) | N (nodes) | SCCR-A | Below 1.0? |
|----------|----------|-----------|--------|------------|
| Baseline | 925 | 26,586 | 2.8965 | No |
| High cost | 2,000 | 26,586 | 1.34 | No |
| High N | 925 | 100,000 | 0.77 | **Yes** |
| Combined adverse | 2,000 | 100,000 | 0.35 | **Yes** |

**Key finding:** SCCR-A falls below 1.0 if N > 78,000 or C > $2,709/year. Since both C and N are uncertain, the true SCCR-A could be below 1.0.

---

## 4. What Q7 Does NOT Establish

SCCRA-A = 2.8965 does **not** demonstrate:

- That Bitcoin's long-term storage costs are sustainably funded
- That miner fees will continue to cover node operating costs
- That the fee market will remain stable as subsidy declines
- That node population will remain stable or grow
- That hardware costs will decline as assumed

---

## 5. Recommendation: Proceed Beyond Q7?

**Decision: NO FURTHER QUANTITATIVE METRICS.**

Q7 has established that:
- SCCR-A = 2.8965 is correct given its assumptions
- But those assumptions are highly uncertain
- True SCCR-A could be substantially lower, potentially below 1.0
- Further quantitative modeling would require assumptions that cannot be verified with current data

**Recommendation:** Do not produce additional quantitative metrics beyond Q7. The evidence base does not support reliable long-term projections. Any further work should focus on:
1. Improving measurement of C (node operating costs)
2. Improving measurement of N (node population)
3. Collecting multi-epoch fee capture data
4. Understanding fee market dynamics

**Do NOT:**
- Publish SCCR-A = 2.8965 as definitive proof of storage cost coverage
- Assume the 155-block capture represents typical fee markets
- Conclude that fees cover storage costs based on SCCR-A > 1.0 alone
- Produce long-term projections without explicit uncertainty ranges

---

## 6. Publication Gate Assessment

| Gate Criterion | Status |
|----------------|--------|
| Reproducible calculations | ✅ Pass – independent implementation matches all 3 existing implementations |
| Traceable primary evidence | ✅ Pass – frozen capture committed to git; model-spec.json committed |
| Independent challenge | ✅ Pass – falsification report documents challenges |
| Explicit uncertainty | ✅ Pass – uncertainty register documents all assumptions |
| Documented limitations | ✅ Pass – limitations report documents all known issues |

**Publication gate: PASS** – Q7 findings can be published with appropriate caveats about uncertainty.

---

## 7. Sign-off

This Q7 acceptance report documents the completion of Milestone 006. All deliverables are complete. The investigation establishes that SCCR-A = 2.8965 is mathematically correct and implementation-verified for the specified model inputs, but should be read as an upper bound on true fee coverage due to uncertain assumptions about node count and node operating cost.

**Adopted:** 2026-12-27  
**Version:** 1.0
