# Research Area 001 — Question Q5: Final Acceptance Report

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q5 — Miner Fee Revenue and Block-Space Markets  
**Status:** Complete  
**Date:** 2026-12-27  
**Milestone:** 004 — Q5 Completion  

---

## 1. Deliverables Summary

| Deliverable | File | Status |
|-------------|------|--------|
| Q5 research methodology | `research/area-001/question-Q5/reports/Q5-methodology.md` | ✅ Complete |
| Independent verification implementation | `research/area-001/question-Q5/implementations/independent_fee_verification.py` | ✅ Complete |
| Validated fee dataset | `research/area-001/outputs/validated_fee_dataset.json` | ✅ Complete |
| Statistical analysis | `research/area-001/outputs/statistical_analysis.json` | ✅ Complete |
| Block-space demand analysis | `research/area-001/question-Q5/reports/block_space_demand.md` | ✅ Complete |
| Uncertainty and limitations report | `research/area-001/question-Q5/reports/uncertainty_limitations.md` | ✅ Complete |
| Findings and falsification report | `research/area-001/question-Q5/reports/falsification_report.md` | ✅ Complete |

---

## 2. Q5 Acceptance Criteria

| Criterion | Expected | Actual | Status |
|-----------|----------|--------|--------|
| Fee revenue independently reproduced | SCCR-A = 2.896450 | SCCR-A = 2.896450 | ✅ Pass |
| All three implementations agree | Max deviation 5e-5 | Max deviation 5e-5 | ✅ Pass |
| Dimensional consistency verified | All equations dimensionally consistent | All equations verified | ✅ Pass |
| Fee provenance documented | Frozen capture: 155 blocks, heights 967138–967292 | Documented | ✅ Pass |
| Fees separated from subsidy | fee_usd = avgFees_sats / 1e8 × USD_price | Implemented | ✅ Pass |
| Statistical analysis | Mean, median, percentiles, dispersion, outliers | Complete | ✅ Pass |
| Fee concentration analyzed | Top 10% = 27.3%, top 5% = 15.9%, top 1% = 2.9% | Complete | ✅ Pass |
| Block-space demand analyzed | Weight, size, fee rate, concentration | Complete | ✅ Pass |
| Sampling limitations identified | Single 155-block capture; not representative | Documented | ✅ Pass |
| Representative capture investigated | Not representative; single period | Documented | ✅ Pass |
| Eight principles applied | All eight principles applied | Complete | ✅ Pass |
| No new headline metrics | No new metrics published | None published | ✅ Pass |
| No production code modified | SCCR v2.1.3 baseline preserved | Preserved | ✅ Pass |
| No unsupported conclusions | All claims labeled as observed/estimated/assumed | Documented | ✅ Pass |

---

## 3. Verified Findings

| Finding | Value | Confidence | Evidence |
|---------|-------|------------|----------|
| SCCR-A | 2.896450 | High | 3 implementations agree |
| L_net | $467.5653/block | High | Dimensionally correct |
| Average fee revenue | $1,354.28/block | High | 155-block frozen capture |
| Median fee revenue | $1,087.70/block | High | 155-block frozen capture |
| Blocks below 1× | 17/155 (11.0%) | High | Computed from capture |
| Fee CV | 0.7545 | High | High dispersion |
| Top 10% fee share | 27.3% | High | Computed from capture |
| Bottom 50% fee share | 24.9% | High | Computed from capture |

---

## 4. Unresolved Questions

| Question | Why unresolved | Required for Q6? |
|----------|----------------|------------------|
| True node population | Non-listening nodes unobservable | Yes — affects L_net |
| Actual node operating cost | Component sum is estimate, not measured | Yes — affects L_net |
| Fee capture representativeness | Single 155-block sample | Moderately |
| Fee market evolution | No time-series data | Moderately |
| Block size distribution | Not in frozen capture | Moderately |

---

## 5. Recommendation: Proceed to Q6?

**Decision: PROCEED WITH CAUTION.**

Q5 has established:
- Fee revenue can be independently verified from frozen capture
- SCCR-A calculation is dimensionally consistent and implementation-verified
- Fee revenue varies significantly across blocks (CV=0.7545)
- The 155-block capture is a single sample, not representative of all Bitcoin history

**Conditions for proceeding to Q6:**

1. **Node cost (C) must be measured, not assumed** — Current $925/year is a component sum, not a measured node bill. Q6 should attempt to measure actual node operating costs.
2. **Node population (N) must be bounded** — Current N=26,586 is a lower bound; true population unknown. Q6 should attempt to bound N from above as well as below.
3. **Multiple fee captures** should be collected across different fee regimes to assess representativeness.

**Do NOT:**
- Publish SCCR-A = 2.8965 as definitive proof of storage cost coverage
- Assume the 155-block capture represents typical fee markets
- Conclude that fees cover storage costs based on SCCR-A > 1.0 alone
- Skip Q6 and proceed directly to Q7 (long-term economics depends on Q6)

---

## 8. Publication Gate Assessment

| Gate Criterion | Status |
|----------------|--------|
| Reproducible calculations | ✅ Pass — independent implementation matches all 3 existing implementations |
| Traceable primary evidence | ✅ Pass — frozen capture committed to git; model-spec.json committed |
| Independent challenge | ✅ Pass — falsification report documents challenges |
| Explicit uncertainty | ✅ Pass — uncertainty register documents all assumptions |
| Documented limitations | ✅ Pass — limitations report documents all known issues |

**Publication gate: PASS** — Q5 findings can be published with appropriate caveats about uncertainty.

---

## 9. Sign-off

This Q5 acceptance report documents the completion of Milestone 004. All deliverables are complete. The investigation establishes that SCCR-A = 2.8965 is mathematically correct and implementation-verified for the specified model inputs, but should be read as an upper bound on true fee coverage due to uncertain assumptions about node count and node operating cost.

**Adopted:** 2026-12-27  
**Version:** 1.0
