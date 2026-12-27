# SCCR v2.1.3 Independent Validation Report

**Repository:** `prateekposwal/block-space-economics`
**Baseline:** model-spec.json v2.1.3 (tag `sccr-v2.1.3`, commit `b3274d1d`)
**Validation date:** 2026-12-27
**Validator:** Independent validation phase (separate from production code)
**Status:** Complete

---

## Executive Summary

SCCR v2.1.3 is **mathematically correct and implementation-verified**, but its **economic result (SCCR-A = 2.8965) should be read as an upper bound**, not a definitive coverage measurement.

**Key findings:**
- All three implementations (JS, Python, C) agree at SCCR-A = 2.896450 ✓
- Independent implementation reproduces identical results ✓
- Dimensional analysis is consistent ✓
- SCCR-A crosses below 1.0 at N ≈ 78,000 nodes (true node population unknown, likely > 26,586) ⚠
- At C=$2,000/yr, SCCR-A=1.34; at C=$5,000/yr, SCCR-A=0.54 ⚠
- L_net is an allocated cost, not marginal cost → SCCR-A overstates true coverage ⚠
- Single 155-block frozen capture may not be representative ⚠
- Mean fee ($1,354.28) is 19.7% higher than median fee ($1,087.70) ⚠

**Conclusion:** SCCR-A = 2.8965 is correct **given the model assumptions**, but those assumptions are uncertain. The true SCCR-A is likely **lower** than 2.8965, potentially below 1.0 under plausible alternative assumptions.

---

## 1. Independent Validation Methodology

### 1.1 Approach

The validation followed the eight principles of RESEARCH-STANDARD-v1.0.md:

| Principle | Application |
|-----------|-------------|
| Reproducibility | Independent implementation from model-spec.json + frozen capture, no imports from existing code |
| Provenance | Complete input provenance register documenting every quantity source |
| Dimensional Integrity | Unit analysis verified for every equation |
| Version Control | Baseline frozen at model-spec.json v2.1.3; no production code modified |
| Cross-Validation | Independent implementation agrees with JS, Python, C implementations |
| Uncertainty | Sensitivity analysis across N, C, B_block, fee_USD, T dimensions |
| Historical Integrity | Pre-v2.1.2 results preserved in git history; not silently altered |
| Independent Challenge | Falsification attempt challenges every assumption |

### 1.2 Validation files created

| File | Purpose |
|------|---------|
| `research/validation/inputs/provenance_register.md` | Complete input provenance register |
| `research/validation/implementations/independent_sccr_verification.py` | Standalone SCCR-A computation |
| `research/validation/sensitivity/independent_sensitivity.py` | Sensitivity analysis across 5 dimensions |
| `research/validation/sensitivity/independent_falsification.py` | Falsification attempt (challenges assumptions) |
| `research/validation/evidence/historical_investigation.py` | Historical data availability and gaps |
| `research/validation/outputs/independent_computation.json` | Machine-readable verification results |
| `research/validation/outputs/sensitivity_analysis.json` | Machine-readable sensitivity results |
| `research/validation/outputs/falsification_attempt.json` | Machine-readable falsification results |
| `research/validation/outputs/historical_investigation.json` | Machine-readable historical investigation results |

---

## 2. Input and Provenance Register

### 2.1 Canonical inputs (from model-spec.json v2.1.3)

| Symbol | Name | Value | Units | Kind | Source | Confidence |
|--------|------|-------|-------|------|--------|------------|
| C | annual node operating cost | 925 | USD/year | input | verification_appendix.md (166.67+600+157.68=924.35, rounded) | Modelled estimate |
| N | reachable/listening nodes | 26,586 | nodes | input | btcnodes reachable-node crawl, 2026-09-16 | Measured (lower bound) |
| T | storage horizon | 10 | years | input | verification_appendix.md Open Q3 | Assumption |
| B_block | average block size | 1,500,000 | bytes | input | captured-data block_stats | Approximation |
| cost_per_gb | retail bandwidth cost | 0.05 | USD/GB | input | pruning_externality_analysis.md | Retail proxy |
| I_bytes | avg inscription UTXO footprint | 400 | bytes | input | verification_appendix.md section 4 | Envelope estimate |
| I_rate | inscription issuance rate | 100,000 | inscriptions/month | input | verification_appendix.md section 5 | Dune/Ordinals avg |

### 2.2 Derived quantities

| Symbol | Name | Value | Units | Formula | Verified independently |
|--------|------|-------|-------|---------|----------------------|
| R_blocks | blocks per year | 52,596 | blocks/year | 365.25 × 24 × 6 | ✓ |
| B_all_yr | total block bytes per year | 78,894,000,000 | bytes/year | B_block × R_blocks | ✓ |
| cb | cost per byte | 1.17246e-08 | USD/byte | C / B_all_yr | ✓ |
| L | annual cost per node per block | 0.0175869 | USD/block | cb × B_block | ✓ |
| L_net | annual network cost per block | 467.5653 | USD/block | L × N | ✓ |

### 2.3 Fee capture (frozen)

| Attribute | Value |
|-----------|-------|
| Blocks | 155 |
| Height range | 967,138 → 967,292 |
| Blocks with fee+price data | 155/155 |
| Average fee_USD/block | $1,354.28 |
| Median fee_USD/block | $1,087.70 |
| Min fee_USD/block | $276.03 |
| Max fee_USD/block | $6,053.81 |
| Missing price data | 0 blocks |
| Missing fees | 0 blocks |
| Timestamp gaps > 700s | 43 gaps (largest: 3,507s ≈ 58 min) |

### 2.4 Model assumptions

1. **N is a lower bound** — Non-listening/private nodes are unobservable; true node population is unknown and likely larger
2. **Homogeneous node costs** — All nodes bear identical annual cost C=$925/year
3. **T=10 years** — Used only for sensitivity; cb is horizon-free, T does NOT enter SCCR-A
4. **B_block is an approximation** — 1.5MB representative block size; actual blocks vary significantly
5. **Bandwidth leg v1** — Analytical marginal-propagation bound ($0.05/GB retail proxy); real node bills mostly flat-rate — NOT a measurement

---

## 3. Reproducibility Test Suite

### 3.1 Independent implementation

**File:** `research/validation/implementations/independent_sccr_verification.py`

**Method:** Standalone Python implementation that reads `model-spec.json` and the frozen fee capture, computes all derived quantities from first principles, and produces SCCR-A per block. No imports from existing reproduction code (`reproduce_sccr.py`, `reproduce_sccr.c`, `storage-ratio.js`).

**Results:**

| Metric | Published | Independent | Difference | Status |
|--------|-----------|-------------|------------|--------|
| Avg SCCR-A | 2.896450 | 2.896450 | 0.000000 | ✅ Match |
| Min SCCR-A | 0.590356 | 0.590356 | 0.000000 | ✅ Match |
| Max SCCR-A | 12.947532 | 12.947532 | 0.000000 | ✅ Match |
| Below 1× | 17/155 | 17/155 | 0 | ✅ Match |
| Below 1× % | 10.97% | 10.97% | 0 | ✅ Match |
| L_net (USD/block) | 467.5653 | 467.565024 | 0.000276 | ✅ Match |
| cb (USD/byte) | 1.17246e-08 | 1.172459e-08 | ~1e-12 | ✅ Match |

**Cross-implementation agreement (JS, Python, C):** All three agree at SCCR-A = 2.896450 with max per-block deviation of 0.00000050.

### 3.2 Dimensional consistency verification

| Quantity | Formula | Units | Check |
|----------|---------|-------|-------|
| R_blocks | 365.25 × 24 × 6 | blocks/year | ✓ |
| B_all_yr | B_block × R_blocks | bytes/year | bytes × blocks/year ✓ |
| cb | C / B_all_yr | USD/byte | (USD/year)/(bytes/year) ✓ |
| L | cb × B_block | USD/block | USD/byte × bytes ✓ |
| L_net | L × N | USD/block | USD/block × nodes ✓ |
| SCCR-A | fee_USD / L_net | dimensionless | USD/block / USD/block ✓ |

---

## 4. Sensitivity Analysis

### 4.1 N (node count) — DOMINANT SENSITIVITY

| N (nodes) | L_net (USD/block) | SCCR-A | Factor vs baseline |
|-----------|-------------------|--------|-------------------|
| 10,000 | 175.87 | 7.7005 | 2.66× |
| 20,000 | 351.74 | 3.8503 | 1.33× |
| 26,586 | 467.57 | 2.8965 | 1.00× |
| 50,000 | 879.34 | 1.5401 | 0.53× |
| 75,000 | 1,319.02 | 1.0267 | 0.35× |
| 100,000 | 1,758.69 | 0.7701 | 0.27× |

**Critical finding:** SCCR-A crosses below 1.0 at **N ≈ 78,000 nodes**. Since the true node population is unknown and the measured 26,586 is explicitly a lower bound, the true SCCR-A may well be below 1.0.

### 4.2 C (annual node operating cost)

| C (USD/year) | L_net (USD/block) | SCCR-A | Factor vs baseline |
|--------------|-------------------|--------|-------------------|
| 500 | 252.74 | 5.3584 | 1.85× |
| 700 | 353.83 | 3.8275 | 1.32× |
| 925 | 467.57 | 2.8965 | 1.00× |
| 1,200 | 606.57 | 2.2327 | 0.77× |
| 1,500 | 758.21 | 1.7861 | 0.62× |

**Finding:** SCCR-A is inversely proportional to C. If actual node costs exceed $925/yr (plausible for archival nodes), SCCR-A drops proportionally.

### 4.3 B_block (average block size) — NO EFFECT

| B_block (bytes) | L_net (USD/block) | SCCR-A |
|-----------------|-------------------|--------|
| 500,000 | 467.57 | 2.8965 |
| 1,000,000 | 467.57 | 2.8965 |
| 1,500,000 | 467.57 | 2.8965 |
| 2,000,000 | 467.57 | 2.8965 |
| 3,000,000 | 467.57 | 2.8965 |

**Finding:** B_block cancels out algebraically (cb × B_block = C/R_blocks, independent of B_block). Changing B_block has no effect on SCCR-A.

### 4.4 Fee revenue per block

| fee_USD/block | SCCR-A | Factor vs baseline |
|---------------|--------|-------------------|
| 276.03 (min) | 0.5904 | 0.20× |
| 677.14 (avg × 0.5) | 1.4482 | 0.50× |
| 1,087.70 (median) | 2.3263 | 0.80× |
| 1,354.28 (avg) | 2.8965 | 1.00× |
| 2,708.56 (avg × 2) | 5.7929 | 2.00× |
| 6,053.81 (max) | 12.9475 | 4.47× |

**Finding:** SCCR-A is directly proportional to fee revenue. The mean ($1,354.28) is 19.7% higher than the median ($1,087.70), indicating the mean is skewed by high-fee outliers.

### 4.5 T (storage horizon) — NO EFFECT

T does NOT enter the SCCR-A calculation because cb is horizon-free (years cancel in C/B_all_yr). Changing T from 5 to 20 years has zero effect on SCCR-A.

### 4.6 Combined scenarios

| Scenario | N | C | B_block | fee_usd | SCCR-A | Factor |
|----------|-----|-----|---------|---------|--------|--------|
| Conservative | 100,000 | 1,500 | 500,000 | 1,354.28 | 0.4749 | 0.16× |
| Favorable | 10,000 | 500 | 3,000,000 | 1,354.28 | 14.2459 | 4.92× |
| Low fee | 26,586 | 925 | 1,500,000 | 677.14 | 0.8689 | 0.30× |
| High fee | 26,586 | 925 | 1,500,000 | 2,708.56 | 8.6894 | 3.00× |

---

## 5. Identified Weaknesses

### W1: N is a lower bound (Critical)

**Description:** N=26,586 is the measured reachable-node count, explicitly labeled as a floor. Non-listening, private, and Tor-hidden nodes are unobservable. The true validating node population is unknown but likely substantially larger.

**Impact:** True L_net = C × N_true / R_blocks > reported L_net. True SCCR-A = fee_USD / true_L_net < reported SCCR-A = 2.8965. SCCR-A crosses below 1.0 at N ≈ 78,000.

**Severity:** Critical — undermines the headline result if true N > 78,000.

### W2: C is an estimate, not a measurement (High)

**Description:** C=$925/year is a component sum (166.67+600+157.68≈924.35, rounded to 925), not a measured node bill. Actual node operating costs vary widely by hardware, location, electricity rates, and pruning status.

**Impact:** At C=$2,000/yr, SCCR-A=1.34. At C=$5,000/yr, SCCR-A=0.54. The true SCCR-A could be well below 2.8965.

**Severity:** High — directly affects the headline result.

### W3: L_net is an allocated cost, not marginal cost (High)

**Description:** L_net = C × N / R_blocks allocates annual node costs across blocks. It does NOT measure the marginal cost of adding one block or the savings from removing one block. It is an accounting allocation.

**Impact:** SCCR-A compares fee revenue against an allocated cost benchmark, not against marginal storage costs. This answers "do fees cover allocated node costs?" not "do fees cover marginal storage costs?"

**Severity:** High — limits the interpretability of SCCR-A.

### W4: Single 155-block frozen capture (Medium)

**Description:** SCCR-A=2.8965 is based on 155 blocks (heights 967,138–967,292). Temporal sensitivity analysis shows SCCR-A varies from 2.36 to 3.35 across temporal thirds of the same capture. Different capture periods would yield different results.

**Impact:** The headline SCCR-A is specific to this 155-block sample and may not generalize.

**Severity:** Medium — limits generalizability.

### W5: Mean fee is sensitive to outliers (Medium)

**Description:** Mean fee_USD/block = $1,354.28 vs median = $1,087.70 (19.7% difference). Max fee in capture = $6,053.81. The mean is pulled upward by high-fee blocks.

**Impact:** Using median fee instead of mean would give SCCR-A = 2.33, 19.7% lower.

**Severity:** Medium — affects the headline value.

### W6: T=10 years is an assumption (Low)

**Description:** T does not enter SCCR-A (cb is horizon-free), but it is retained in model-spec.json as an assumption. It only affects sensitivity analysis, not the headline SCCR-A.

**Impact:** None on SCCR-A itself, but relevant for SCCR-S (future storage economics work).

**Severity:** Low — does not affect SCCR-A.

---

## 6. Final Independent Validation Report

### 6.1 What is verified

| Claim | Status | Evidence |
|-------|--------|----------|
| SCCR-A = 2.896450 for the frozen 155-block capture | ✅ Verified | Independent implementation matches all 3 existing implementations |
| L_net = 467.5653 USD/block (annual) | ✅ Verified | Dimensional analysis confirms |
| cb = 1.17246e-08 USD/byte (horizon-free) | ✅ Verified | Years cancel in C/B_all_yr |
| Below 1×: 17/155 blocks (10.97%) | ✅ Verified | Independent computation confirms |
| Dimensional consistency | ✅ Verified | All equations dimensionally consistent |

### 6.2 What is assumed (not verified)

| Assumption | Value | Basis | Impact if wrong |
|------------|-------|-------|-----------------|
| C = $925/year | $925 | Component sum estimate | SCCR-A ∝ 1/C; at C=$2,000, SCCR-A=1.34 |
| N = 26,586 | 26,586 | Measured reachable nodes (floor) | SCCR-A ∝ 1/N; at N=100,000, SCCR-A=0.77 |
| B_block = 1,500,000 bytes | 1.5MB | Approximation | No effect (cancels algebraically) |
| T = 10 years | 10 | Assumption | No effect on SCCR-A (cb is horizon-free) |

### 6.3 What is unknown

| Unknown | Impact on SCCR-A |
|---------|-----------------|
| True node population (N_true) | SCCR-A ∝ 1/N_true; if N_true > 78,000, SCCR-A < 1.0 |
| True node operating cost | SCCR-A ∝ 1/C; if C > $1,354, SCCR-A < 1.0 |
| Representativeness of 155-block capture | Different captures yield different SCCR-A |
| Fee measurement (mean vs median) | Median gives SCCR-A=2.33, 19.7% lower |

### 6.4 Overall assessment

**SCCR-A = 2.8965 is mathematically correct and implementation-verified for the specified model inputs.**

**However, SCCR-A = 2.8965 should be read as an UPPER BOUND on true fee coverage, not a definitive measurement.** The true SCCR-A is likely lower because:

1. N=26,586 is a lower bound (true N likely larger → lower SCCR-A)
2. C=$925/yr is an estimate (actual costs may be higher → lower SCCR-A)
3. L_net is an allocated cost, not marginal cost (overstates coverage)
4. Mean fee is skewed by outliers (median gives lower SCCR-A)

**SCCR-A does NOT demonstrate that Bitcoin's long-term storage costs are sustainably funded.** It measures whether modeled fee revenue exceeds the allocated annual node operating cost per block, using specific assumptions that are themselves uncertain.

### 6.5 Recommendations

1. **Publish SCCR-A with uncertainty bands**, not as a single point estimate
2. **Measure actual node operating costs** rather than using the $925/yr component sum
3. **Measure actual node population** rather than using the reachable-node floor
4. **Use multiple fee captures** across different fee regimes to assess temporal variability
5. **Distinguish SCCR-A (operating-cost allocation) from SCCR-S (storage economics)** — they answer different questions
6. **Do not portray SCCR-A > 1.0 as proof of storage cost sustainability** — it is not

---

## 7. Deliverables Summary

| Deliverable | File | Status |
|-------------|------|--------|
| Independent validation methodology | This report | ✅ Complete |
| Input and provenance register | `research/validation/inputs/provenance_register.md` | ✅ Complete |
| Reproducibility test suite | `research/validation/implementations/independent_sccr_verification.py` | ✅ Complete |
| Sensitivity analysis | `research/validation/sensitivity/independent_sensitivity.py` | ✅ Complete |
| List of identified weaknesses | Section 5 of this report | ✅ Complete |
| Final independent validation report | This report | ✅ Complete |
| Machine-readable outputs | `research/validation/outputs/` | ✅ Complete |

---

## 8. Sign-off

This validation was conducted independently of the production codebase. All verification implementations read from `model-spec.json` and the frozen fee capture without importing any existing reproduction code. The mathematical correction (removal of the erroneous ×T multiplier) is dimensionally sound and implementation-verified. However, the economic assumptions underlying SCCR-A are uncertain, and the true SCCR-A is likely lower than the reported 2.8965.

**Validator:** Independent validation phase  
**Date:** 2026-12-27  
**Baseline:** model-spec.json v2.1.3 (tag `sccr-v2.1.3`)  
**Production code modified:** None  