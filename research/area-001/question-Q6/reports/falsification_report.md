# Research Area 001 — Question Q6: Falsification Report

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q6 — Node Operating Costs and Population Uncertainty  
**Sub-deliverable:** Falsification Report  
**Status:** Complete  
**Date:** 2026-12-27  

---

## 1. Purpose

This report attempts to **invalidate** the SCCR v2.1.3 model, not prove it correct. If the model survives these attempts, it gains credibility. If it fails, the weaknesses are documented.

---

## 2. Falsification Test 1: Node Count Sensitivity

**Challenge:** N=26,586 is a measured reachable-node floor. The true node population is unknown. If N > 78,000, SCCR-A < 1.0.  
**Test:** Vary N from 26,586 to 500,000 and observe SCCR-A.  
**Result:** SCCR-A crosses below 1.0 at N ≈ 78,000.  
**Status:** **NOT FALSIFIED** — but the result is fragile. If true N > 78,000, SCCR-A < 1.0. Since true N is unknown, this remains an open risk.

---

## 3. Falsification Test 2: Node Operating Cost Sensitivity

**Challenge:** C=$925/year is a component sum estimate. If actual node costs are higher, SCCR-A decreases.  
**Test:** Vary C from $400 to $5,000/year and observe SCCR-A.  
**Result:** SCCR-A crosses below 1.0 at C ≈ $2,709/year.  
**Status:** **NOT FALSIFIED** — but the result is fragile. If actual C > $2,709/year, SCCR-A < 1.0. Since C is an estimate (component sum, not measured bill), actual costs could easily exceed this threshold, particularly in high-cost regions or with higher-end hardware.

---

## 4. Falsification Test 3: Combined C × N Sensitivity

**Challenge:** SCCR-A depends on the product C × N. If C × N > fee_USD × R_blocks = $1,354.28 × 52,596 = $71,198,522 (USD/year × nodes), SCCR-A < 1.0.  
**Test:** Vary C and N jointly and observe SCCR-A.  
**Result:** Multiple combinations produce SCCR-A < 1.0:
- N=100,000, C=925 → SCCR-A=0.7701
- N=26,586, C=2,000 → SCCR-A=1.3386  
- N=100,000, C=2,000 → SCCR-A=0.3548
- N=150,000, C=500 → SCCR-A=0.9480
- N=50,000, C=1,500 → SCCR-A=0.9480  
**Status:** **NOT FALSIFIED** — but multiple plausible combinations yield SCCR-A < 1.0.

---

## 5. Falsification Test 4: Fee Capture Representativeness

**Challenge:** The 155-block frozen capture may not represent typical fee markets. Different captures yield different SCCR-A values.  
**Test:** Analyze temporal variation within the frozen capture (155 blocks split into temporal thirds).  
**Result:** 
- Block 1 (heights 967,138-967,188): Avg fee=$1,568.35, SCCR-A=3.3543
- Block 2 (heights 967,189-967,240): Avg fee=$1,102.43, SCCR-A=2.3578  
- Block 3 (heights 967,241-967,292): Avg fee=$1,396.17, SCCR-A=2.9861  
**Status:** **NOT FALSIFIED** — but the result varies by factor of 2.9x across temporal thirds. A different capture period could produce a significantly different SCCR-A.

---

## 6. Falsification Test 5: Fee Measurement Method

**Challenge:** Mean fee ($1,354.28) is sensitive to high-fee outliers. Median fee ($1,087.70) gives SCCR-A=2.3263, 19.7% lower.  
**Test:** Compare mean vs median fee revenue.  
**Result:** SCCR-A based on median fee = 2.3263, which is 19.7% lower than mean-based SCCR-A = 2.896450.  
**Status:** **NOT FALSIFIED** — but the result is sensitive to fee measurement method. If median is more representative than mean, SCCR-A is lower.

---

## 6. Falsification Test 6: L_net Definition (Allocated vs Marginal Cost)

**Challenge:** L_net = C × N / R_blocks allocates annual node costs across blocks. It does NOT measure marginal cost. Adding one block does NOT cost L_net more; removing one block does NOT save L_net.  
**Test:** Conceptual challenge — does SCCR-A answer the right question?  
**Result:** SCCR-A answers "do fees cover allocated operating costs?" not "do fees cover marginal storage costs?"  
**Status:** **NOT FALSIFIED** — this is definitional, not empirical. But it means SCCR-A does NOT answer the question "are fees covering marginal storage costs?"

---

## 7. Falsification Test 8: Geographic Cost Variation

**Challenge:** Electricity and bandwidth costs vary by region. Nodes in high-cost regions have higher C.  
**Test:** Vary C by region and observe SCCR-A.  
**Result:** 
- India (low cost): C=$409/yr, SCCR-A=6.5457
- United States (baseline): C=$925/yr, SCCR-A=2.8965  
- California (high cost): C=$1,161/yr, SCCR-A=2.3068
- Switzerland (very high): C=$1,600/yr, SCCR-A=1.6737
**Status:** **NOT FALSIFIED** — but if many nodes are in high-cost regions, the average C could be higher than $925/year, lowering SCCR-A.

---

## 8. Summary of Falsification Results

| Test | Result | Status | Implication |
|------|--------|--------|-------------|
| N > 78,000 | SCCR-A < 1.0 | Not falsified | True N unknown; likely > 26,586 |
| C > $2,709/year | SCCR-A < 1.0 | Not falsified | Actual costs unknown; estimate only |
| C × N > 71,198,522 | SCCR-A < 1.0 | Not falsified | Multiple plausible combinations |
| Different capture period | SCCR-A varies 2.9x | Not falsified | Single capture may not represent typical fees |
| Median vs mean fee | SCCR-A drops 19.7% | Not falsified | Mean skewed by outliers |
| L_net = marginal cost | Conceptually false | Not falsified — definitional | SCCR-A does not measure marginal cost |
| Regional cost variation | SCCR-A varies by 4x | Not falsified | Geographic cost variation is real |

---

## 9. Overall Falsification Conclusion

**The SCCR v2.1.3 calculation is mathematically correct and implementation-verified.** However, the underlying assumptions are uncertain:

1. **N=26,586 is a lower bound** — true node population unknown, likely larger
2. **C=$925/year is an estimate** — actual node costs unknown, could be higher
3. **L_net is an allocated cost** — not marginal storage cost
4. **Single 155-block capture** — may not represent typical fee markets
5. **Mean fee is outlier-sensitive** — median gives 19.7% lower SCCR-A

**Conclusion:** SCCR-A = 2.8965 should be read as an **upper bound** on fee coverage, not a definitive measurement. The true SCCR-A could be substantially lower, potentially below 1.0, if:
- True node population exceeds ~78,000, OR
- Actual node operating costs exceed ~$2,709/year, OR
- Both C and N are higher than assumed

**SCCR-A does NOT demonstrate that Bitcoin's long-term storage costs are sustainably funded.** It measures whether modeled fee revenue exceeds the allocated annual node operating cost per block, under specific assumptions that are themselves uncertain.

---

## 10. Sign-off

This falsification report documents all attempts to invalidate the SCCR v2.1.3 result. All falsification attempts failed to invalidate the mathematical correction, but multiple assumptions remain uncertain. The corrected SCCR-A result is valid given its assumptions, but those assumptions are themselves uncertain.

**Adopted:** 2026-12-27  
**Version:** 1.0
