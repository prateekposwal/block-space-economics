# Research Area 001 — Question Q7: Sensitivity and Uncertainty Register

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q7 — Long-Term Infrastructure Economics  
**Sub-deliverable:** Sensitivity and Uncertainty Register  
**Status:** Complete  
**Date:** 2026-12-27  

---

## 1. Purpose

This document records every uncertainty, assumption, and potential methodological weakness affecting Q7. Every uncertainty is classified as measured, estimated, or assumed. No confidence is assigned without supporting evidence.

---

## 2. Uncertainty Register

### UQ7.1: Fee Revenue Uncertainty

**Severity:** Critical  
**Description:** Future fee revenue is unknown. Fee markets depend on block space demand, which is unpredictable.  
**Impact on Q7:** SCCR-A varies directly with fee revenue. A 10× change in fees changes SCCR-A by 10×.  
**Evidence:** `data/sccr.json` shows fee variability; historical fee data is limited to 155-block capture  
**Mitigation:** Scenario analysis across fee levels ($500-$10,000/block)  
**Falsification:** If fee revenue remains persistently low (<$500/block), SCCR-A could fall below 1.0 even at current N

---

### UQ7.2: Node Operating Cost Uncertainty

**Severity:** High  
**Description:** C=$925/year is a component sum estimate, not a measured node bill. Actual costs vary by hardware, location, electricity rates.  
**Impact on SCCR-A:** SCCR-A is inversely proportional to C. If C=$2,000/year, SCCR-A=1.34. If C=$5,000/year, SCCR-A=0.54.  
**Evidence:** `research/verification_appendix.md` component breakdown  
**Mitigation:** Label C as modelled estimate; document component breakdown  
**Falsification:** If actual measured node costs exceed $2,709/year, SCCR-A < 1.0 (at N=26,586)

---

### UQ7.3: Node Population Uncertainty

**Severity:** Critical  
**Description:** N=26,586 is the measured reachable-node count. True node population is unknown and likely larger.  
**Impact on SCCR-A:** SCCR-A is inversely proportional to N. If true N > 78,000, SCCR-A < 1.0.  
**Evidence:** `research/model-spec.json` labels N as "validated nodes bearing storage cost" and notes it is "a lower bound; non-listening/private nodes are unobservable."  
**Mitigation:** Label N as lower bound; perform sensitivity analysis across N range  
**Falsification:** If independent node census shows N > 78,000, SCCR-A < 1.0.

---

### W4: Subsidy Schedule Determinism

**Severity:** Low  
**Description:** The subsidy schedule is deterministic (halving every 210,000 blocks). This is protocol-enforced.  
**Impact on Q7:** Low – subsidy schedule is known with certainty  
**Evidence:** Bitcoin Core consensus rules  
**Mitigation:** None needed – deterministic  
**Falsification:** N/A – deterministic by protocol

---

### W5: Fee Market Evolution

**Severity:** High  
**Description:** Future fee market evolution is unknown. Fees may increase, decrease, or remain stable depending on block space demand.  
**Impact on Q7:** SCCR-A is directly proportional to fee revenue. If fees decline, SCCR-A decreases proportionally.  
**Evidence:** `research/reproduce/input/fee_history_capture.json` shows fee variability  
**Mitigation:** Scenario analysis across fee levels  
**Falsification:** If fees remain persistently low (<$500/block), SCCR-A could fall below 1.0 even at current N and C

---

### W6: Hardware Progress

**Severity:** Medium  
**Description:** Hardware cost and efficiency trajectory is unknown. Moore's Law may or may not continue.  
**Impact on Q7:** Affects C over time; lower hardware costs reduce C and increase SCCR-A  
**Evidence:** None available; no hardware cost trajectory data  
**Mitigation:** Label as unknown; scenario analysis  
**Falsification:** If hardware progress differs from assumption, cost projections are invalid

---

### W7: Electricity Cost Variation

**Severity:** Medium  
**Description:** Electricity costs vary widely by region ($0.05-$0.40/kWh). Node operating costs vary accordingly.  
**Impact on Q7:** Higher electricity costs → higher C → lower SCCR-A  
**Evidence:** `research/area-001/question-Q6/reports/geographic_cost_analysis.md`  
**Mitigation:** Label as modelled assumption; document geographic variation  
**Falsification:** If node operators face higher electricity costs than assumed, C increases → SCCR-A decreases

---

### W8: Node Population Trajectory

**Severity:** High  
**Description:** How node population will change over time is unknown. Regulation, cost, and incentives affect node count.  
**Impact on Q7:** Higher N → lower SCCR-A; lower N → higher SCCR-A  
**Evidence:** None available; no population trajectory data  
**Mitigation:** Label as unknown; scenario analysis  
**Falsification:** If node population changes significantly, total cost projections are invalid

---

## 3. Cross-Question Uncertainty Summary

| Uncertainty | Affects Q7 | Severity | Type | Mitigation |
|-------------|-----------|----------|------|------------|
| N is lower bound | Q7 | Critical | Assumption | Sensitivity analysis; document as floor |
| C is estimate | Q6, Q7 | High | Modelled | Component breakdown documentation |
| Fee market evolution | Q7 | High | Assumption | Scenario analysis across fee levels |
| Price appreciation | Q7 | High | Assumption | Scenario analysis |
| Hardware progress | Q7 | Medium | Assumption | Scenario analysis |
| Electricity cost variation | Q4, Q6, Q7 | Medium | Modelled | Document range ($0.011-$0.40/kWh) |
| Node population trajectory | Q6, Q7 | High | Assumption | Scenario analysis |

---

## 4. Sign-off

This uncertainty register documents every uncertainty, assumption, and potential methodological weakness across Q7. Uncertainties are classified by severity and type. No confidence is assigned without supporting evidence.

**Adopted:** 2026-12-27  
**Version:** 1.0
