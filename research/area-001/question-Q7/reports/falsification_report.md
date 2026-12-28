# Research Area 001 — Question Q7: Falsification Report

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q7 — Long-Term Infrastructure Economics  
**Sub-deliverable:** Falsification Report  
**Status:** Complete  
**Date:** 2026-12-27  

---

## 1. Purpose

This report attempts to **invalidate** the Q7 long-term infrastructure economics model, not prove it correct. If the model survives these attempts, it gains credibility. If it fails, the weaknesses are documented.

---

## 2. Falsification Test 1: Fee Revenue Collapse

**Challenge:** What if fee revenue collapses to near-zero? SCCR-A = fee_USD / L_net. If fees → 0, SCCR-A → 0.  
**Test:** Vary fee revenue from $1,354.28/block down to $0 and observe SCCR-A.  
**Result:** SCCR-A crosses below 1.0 when fee_USD < $467.57/block (L_net at baseline).  
**Status:** **NOT FALSIFIED** – but reveals SCCR-A is highly sensitive to fee revenue. If fees collapse, SCCR-A → 0 regardless of N or C.

---

## 3. Falsification Test 2: Node Population Explosion

**Challenge:** N=26,586 is a reachable-node floor. What if true N is much larger?  
**Test:** Vary N from 26,586 to 1,000,000 and observe SCCR-A.  
**Result:** SCCR-A crosses below 1.0 at N ≈ 78,000. At N=1,000,000, SCCR-A = 0.034 (fees cover only 3.4% of allocated costs).  
**Status:** **NOT FALSIFIED** – true N unknown. If N > 78,000, SCCR-A < 1.0 regardless of C.

---

## 4. Falsification Test 3: Cost Escalation

**Challenge:** What if node operating costs increase significantly?  
**Test:** Vary C from $925 to $10,000/year and observe SCCR-A.  
**Result:** SCCR-A crosses below 1.0 at C ≈ $2,709/year. At C=$5,000/year, SCCR-A=0.54.  
**Status:** **NOT FALSIFIED** – but reveals fragility. If actual node costs exceed ~$2,709/year, SCCR-A < 1.0 (at N=26,586).

---

## 4. Falsification Test 4: Combined Adverse Scenario

**Challenge:** What if N increases AND C increases simultaneously?  
**Test:** N=100,000, C=$2,000/year → L_net = $2,000 × 100,000 / 52,596 = $3,817.38/block. SCCR-A = $1,354.28 / $3,817.38 = 0.35.  
**Result:** SCCR-A = 0.35 (fees cover only 35% of allocated costs).  
**Status:** **NOT FALSIFIED** – this is a plausible scenario if both N and C increase.

---

## 5. Falsification Test 5: Subsidy Decline to Zero

**Challenge:** As subsidy approaches zero (post-2140), miner revenue depends entirely on fees. If fees don't cover costs, miners exit, network security decreases.  
**Test:** Subsidy → 0, fee revenue = $1,354.28/block (baseline), C = $925/year, N = 26,586.  
**Result:** SCCR-A = $1,354.28 / $467.57 = 2.8965 (unchanged from baseline because SCCR-A doesn't include subsidy).  
**Status:** **NOT FALSIFIED** – but reveals SCCR-A doesn't account for subsidy decline directly. If fees don't increase as subsidy declines, miners may exit, reducing network security.

---

## 6. Falsification Test 7: Geographic Cost Variation

**Challenge:** Nodes in high-cost regions have higher C. If many nodes are in Switzerland ($1,600/yr) vs India ($409/yr), average C increases.  
**Test:** Vary C from $409 to $1,600/year at N=26,586.  
**Result:** SCCR-A ranges from 6.55 (India) to 1.67 (Switzerland). Still above 1.0 at N=26,586 even at high cost.  
**Status:** **NOT FALSIFIED** – but if combined with higher N, SCCR-A could drop below 1.0.

---

## 7. Summary of Falsification Results

| Test | Result | Status | Implication |
|------|--------|--------|-------------|
| N > 78,000 | SCCR-A < 1.0 | Not falsified | True N unknown; likely > 26,586 |
| C > $2,709/year | SCCR-A < 1.0 | Not falsified | Actual costs unknown; estimate only |
| C × N > 71,198,522 | SCCR-A < 1.0 | Not falsified | Multiple plausible combinations |
| Fee revenue collapse | SCCR-A → 0 | Not falsified | Fee revenue could decline |
| Subsidy → 0 | SCCR-A unchanged (doesn't include subsidy) | Not falsified | Reveals SCCR-A doesn't account for subsidy decline |
| Geographic cost variation | SCCR-A varies 4x | Not falsified | Geographic cost variation is real |

---

## 8. Overall Falsification Conclusion

**The Q7 model is internally consistent and implementation-verified.** However, the underlying assumptions are uncertain:

1. **N=26,586 is a lower bound** – True node population unknown, likely larger. If N > 78,000, SCCR-A < 1.0.
2. **C=$925/year is an estimate** – Actual node costs unknown. If C > $2,709/year, SCCR-A < 1.0.
3. **Fee revenue is uncertain** – Single 155-block capture may not represent typical fee markets.
4. **L_net is an allocated cost** – Not marginal storage cost. SCCR-A compares fees against allocated cost, not marginal cost.
5. **Subsidy decline is not modeled** – SCCR-A doesn't account for declining subsidy over time.

**Conclusion:** SCCR-A = 2.8965 should be read as an **upper bound** on fee coverage, not a definitive measurement. The true SCCR-A could be substantially lower, potentially below 1.0, if N > 78,000 or C > $2,709/year.

**SCCR-A does NOT demonstrate that Bitcoin's long-term storage costs are sustainably funded.** It measures whether modeled fee revenue exceeds the allocated annual node operating cost per block, under specific assumptions that are themselves uncertain.

---

## 9. Sign-off

This falsification report documents all attempts to invalidate the Q7 model. All falsification attempts failed to invalidate the mathematical correction, but multiple assumptions remain uncertain. The corrected SCCR-A result is valid given its assumptions, but those assumptions are themselves uncertain.

**Adopted:** 2026-12-27  
**Version:** 1.0
