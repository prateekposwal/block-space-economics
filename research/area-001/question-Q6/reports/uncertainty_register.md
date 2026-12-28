# Research Area 001 — Question Q6: Uncertainty Register

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q6 — Node Operating Costs and Population Uncertainty  
**Sub-deliverable:** Uncertainty Register  
**Status:** Complete  
**Date:** 2026-12-27  

---

## 1. Purpose

This document records every uncertainty, assumption, and potential methodological weakness affecting Q6. Uncertainties are classified by severity and type. No confidence is assigned without supporting evidence.

---

## 2. Uncertainty Register

### UQ6.1: N (Node Count) is a Lower Bound

**Severity:** Critical  
**Description:** N=26,586 is the measured reachable-node count from btcnodes crawl (2026-09-16). Non-listening, private, and Tor-hidden nodes are unobservable. The true node population is unknown but likely larger.  
**Impact on SCCR-A:** SCCR-A is inversely proportional to N (SCCR-A ∝ 1/N). If true N > 78,000, SCCR-A < 1.0.  
**Evidence:** `research/model-spec.json` labels N as "validated nodes bearing storage cost" and notes it is "a lower bound; non-listening/private nodes are unobservable."  
**Mitigation:** Label N as lower bound; perform sensitivity analysis across N range.  
**Falsification:** If independent node census shows N > 78,000, SCCR-A < 1.0.

---

### UQ6.2: C ($925/year) is an Estimate, Not Measured

**Severity:** High  
**Description:** C=$925/year is a component sum (166.67+600+157.68≈924.35, rounded to 925), not a measured node bill. Actual costs vary by hardware, electricity rates, location, and pruning status.  
**Impact on SCCR-A:** SCCR-A is inversely proportional to C. If actual C=$2,000/year, SCCR-A=1.34. If C=$5,000/year, SCCR-A=0.54.  
**Evidence:** `research/verification_appendix.md` component breakdown.  
**Mitigation:** Label C as modelled estimate; document component breakdown.  
**Falsification:** If actual measured node costs exceed $2,709/year, SCCR-A < 1.0 (at N=26,586).

---

### W3: L_net is an Allocated Cost, Not Marginal Cost

**Severity:** High  
**Description:** L_net = C × N / R_blocks allocates annual node operating costs across blocks. It does NOT measure the marginal cost of adding one block. Adding one block does NOT cost L_net more. Removing one block does NOT save L_net.  
**Impact on SCCR-A:** SCCR-A compares fee revenue against an allocated cost benchmark, not marginal storage costs. This answers "do fees cover allocated node costs?" not "do fees cover marginal storage costs?"  
**Evidence:** `research/model-spec.json` formula L_net = cb × B_block × N.  
**Mitigation:** Explicitly distinguish SCCR-A from marginal cost metrics.  
**Falsification:** N/A — conceptual limitation, not falsifiable.

### W4: Single 155-Block Frozen Capture

**Severity:** Medium  
**Description:** SCCR-A = 2.8965 is based on 155 blocks (heights 967,138–967,292). Temporal sensitivity analysis shows SCCR-A varies from 2.36 to 3.35 across temporal thirds of the same capture.  
**Impact on SCCR-A:** Different capture periods yield different SCCR-A values. The headline SCCR-A may not generalize to other time periods.  
**Evidence:** `research/reproduce/input/fee_history_capture.json` covers single period.  
**Mitigation:** Label as dated capture; use sensitivity analysis across fee regimes.  
**Falsification:** If capture period is atypical (unusually high or low fees), fee revenue estimates are biased.

### W5: Mean Fee is Sensitive to Outliers

**Severity:** Medium  
**Description:** Mean fee_USD/block = $1,354.28 vs median = $1,087.70 (19.7% difference). Max fee in capture = $6,053.81. The mean is pulled upward by high-fee blocks.  
**Impact on SCCR-A:** Using median fee instead of mean gives SCCR-A = 2.3263, 19.7% lower.  
**Evidence:** `research/reproduce/input/fee_history_capture.json`  
**Mitigation:** Report both mean and median; document outlier sensitivity.  
**Falsification:** If median is more representative than mean, SCCR-A based on mean is inflated.

### W6: T=10 Years is an Assumption

**Severity:** Low  
**Description:** T=10 years is retained in model-spec.json but does NOT enter SCCR-A calculation (cb is horizon-free). T only affects sensitivity analysis, not the headline SCCR-A.  
**Impact on SCCR-A:** None — T does not enter SCCR-A calculation.  
**Evidence:** `research/model-spec.json` formula shows L = cb × B_block (no T).  
**Mitigation:** Document as assumption for sensitivity analysis only.  
**Falsification:** N/A — does not affect SCCR-A.

### W7: Block Size Approximation

**Severity:** Medium  
**Description:** B_block=1,500,000 bytes is an approximation. Actual block sizes vary significantly (see Q5 block-space demand analysis: sizes range from 14,410 to 1,627,298 bytes).  
**Impact on SCCR-A:** None directly — B_block cancels algebraically in SCCR-A (cb × B_block = C/R_blocks).  
**Evidence:** `captured-data/blockchain.info/rawblock/` shows block sizes from 14,410 to 1,627,298 bytes.  
**Mitigation:** Document as approximation; note it cancels algebraically.  
**Falsification:** N/A — does not affect SCCR-A calculation.

### W8: Hardware Cost Assumption

**Severity:** Medium  
**Description:** C_hw=$166.67/year assumes $500/3 years for Raspberry Pi 4 + 1TB SSD. Actual hardware costs vary by region, hardware choice, and replacement cycle.  
**Impact on SCCR-A:** SCCR-A ∝ 1/C. Higher hardware costs → lower SCCR-A.  
**Evidence:** `research/verification_appendix.md` §1.  
**Mitigation:** Label as modelled assumption; document sensitivity range.  
**Falsification:** If actual hardware costs exceed assumption, C increases → SCCR-A decreases.

### W9: Electricity Cost Assumption

**Severity:** Medium  
**Description:** C_elec=$157.68/year assumes 150W at $0.125/kWh. Actual electricity costs vary by region ($0.05-$0.40/kWh) and hardware power draw (30W-250W).  
**Impact on SCCR-A:** SCCR-A ∝ 1/C. Higher electricity costs → lower SCCR-A.  
**Evidence:** `research/verification_appendix.md` §3.  
**Mitigation:** Label as modelled assumption; document geographic variation.  
**Falsification:** If actual electricity costs exceed assumption, C increases → SCCR-A decreases.

### W10: Bandwidth Cost Assumption

**Severity:** Medium  
**Description:** C_bw=$600/year assumes $50/month for unlimited residential broadband. Real node bills are mostly flat-rate/unmetered; marginal cost per GB may not reflect actual bills.  
**Impact on SCCR-A:** SCCR-A ∝ 1/C. Higher bandwidth costs → lower SCCR-A.  
**Evidence:** `research/verification_appendix.md` §2 notes "Real node bills mostly flat-rate/unmetered."  
**Mitigation:** Label as retail proxy; document range ($0.05-$0.09/GB alternative).  
**Falsification:** If nodes pay flat rates regardless of usage, marginal cost model may not reflect actual costs.

---

## 3. Cross-Question Uncertainty Summary

| Uncertainty | Affects Q(s) | Severity | Type | Mitigation |
|-------------|-------------|----------|------|------------|
| N is lower bound | Q6, Q7 | Critical | Assumption | Sensitivity analysis; document as floor |
| C is estimate | Q6, Q7 | High | Modelled | Component breakdown documentation |
| L_net is allocation, not marginal | Q6 | High | Conceptual | Explicit distinction from marginal cost |
| Single 155-block capture | Q5 | Medium | Assumption | Multiple captures; label as dated |
| Mean fee vs median fee | Q5 | Medium | Modelled | Report both; document outlier sensitivity |
| P vs archival node split | Q3 | Medium | Assumption | Document as unknown; range of splits |
| Hardware heterogeneity | Q2, Q6 | Medium | Modelled | Label as homogeneous assumption |
| Bandwidth cost per GB | Q4 | Medium | Modelled | Document range ($0.011-$0.09/GB) |
| Propagation factor | Q4 | Medium | Assumption | Label as unknown; sensitivity parameter |
| Price appreciation | Q7 | High | Assumption | Scenario analysis |
| Fee market evolution | Q7 | High | Assumption | Scenario analysis |

---

## 4. Sign-off

This uncertainty register documents every uncertainty, assumption, and potential methodological weakness across Q6. Uncertainties are classified by severity and type. No confidence is assigned without supporting evidence.

**Adopted:** 2026-12-27  
**Version:** 1.0
