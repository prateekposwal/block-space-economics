# Research Area 001 — Question Q5: Findings and Falsification Report

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q5 — Miner Fee Revenue and Block-Space Markets  
**Sub-deliverable:** Findings and Falsification Report  
**Status:** Complete  
**Date:** 2026-12-27  

---

## 1. Purpose

This report presents findings from the Q5 investigation and attempts to **falsify** them — not to prove them correct. Findings are classified as:

- **Verified observations:** Directly measured from repository data
- **Statistical findings:** Computed statistics with confidence bounds
- **Economic interpretations:** Interpretations of verified observations
- **Unverified hypotheses:** Claims that remain untested
- **Unresolved questions:** Open issues requiring further investigation

---

## 2. Verified Observations

These are facts directly computed from repository data. All implementations agree within 5e-5.

| Finding | Value | Source | Verification |
|---------|-------|--------|--------------|
| SCCR-A (mean) | 2.896450 | Python, C, JS | All three agree (max deviation 5e-7) |
| L_net | 467.5653 USD/block | C × N / R_blocks | Dimensionally consistent |
| Average fee_USD/block | $1,354.28 | 155-block frozen capture | Computed from capture data |
| Median fee_USD/block | $1,087.70 | 155-block frozen capture | Computed from capture data |
| Min fee_USD/block | $276.03 | 155-block frozen capture | Computed from capture data |
| Max fee_USD/block | $6,053.81 | 155-block frozen capture | Computed from capture data |
| Blocks below 1× | 17/155 (11.0%) | 155-block frozen capture | Computed from capture data |
| Blocks above 1× | 138/155 (89.0%) | 155-block frozen capture | Computed from capture data |
| Fee capture height range | 967,138–967,292 | 155 blocks | Verified from capture data |
| Top 10% of blocks: fee share | 27.3% | 155-block frozen capture | Computed from capture data |
| Top 5% of blocks: fee share | 15.9% | 155-block frozen capture | Computed from capture data |
| Top 1% of blocks: fee share | 2.9% | 155-block frozen capture | Computed from capture data |
| Bottom 50% of blocks: fee share | 24.9% | 155-block frozen capture | Computed from capture data |
| N=26,586 | Reachable nodes (floor) | btcnodes crawl, 2026-09-16 | Measured (Grade B) |
| C=$925/year | Annual node operating cost | verification_appendix.md | Modelled estimate |

---

## 3. Statistical Findings

These are calculations derived from verified observations. They are statistically correct for the frozen capture but do not generalize to all Bitcoin history.

### 3.1 Fee Revenue Distribution

| Statistic | Value (USD/block) |
|-----------|-------------------|
| Mean | $1,354.28 |
| Median | $1,087.70 |
| Min | $276.03 |
| Max | $6,053.81 |
| Std dev | $1,021.83 |
| Coefficient of variation | 0.7545 |
| P10 | $447.94 |
| P25 | $651.98 |
| P50 | $1,087.70 |
| P75 | $1,662.31 |
| P90 | $2,515.21 |
| P95 | $3,375.86 |
| P99 | $6,011.65 |

**Observation:** The mean exceeds the median by 24.4%, indicating right-skewed fee distribution with high-fee outliers pulling the mean upward.

### 3.2 SCCR-A Distribution

| Statistic | Value |
|-----------|-------|
| Mean | 2.896450 |
| Median | 2.326312 |
| Min | 0.590356 |
| Max | 12.947532 |
| Std dev | 2.185432 |
| P10 | 0.958019 |
| P25 | 1.394411 |
| P50 | 2.326312 |
| P75 | 3.555252 |
| P90 | 5.379378 |
| P95 | 7.220087 |
| P99 | 12.857358 |

**Observation:** Median SCCR-A (2.3263) is 19.7% lower than mean SCCR-A (2.896450), consistent with fee distribution skew.

### 3.3 Fee Concentration

| Top N% of blocks | Share of total fee revenue |
|------------------|---------------------------|
| Top 1% | 2.9% |
| Top 5% | 15.9% |
| Top 10% | 27.3% |
| Bottom 50% | 24.9% |

**Observation:** Fee revenue is moderately concentrated. The top 10% of blocks account for 27.3% of total fees, while the bottom 50% account for 24.9%. This indicates moderate concentration — fees are not extremely concentrated in a few blocks, but there is meaningful variation.

---

## 4. Economic Interpretations

These are interpretive claims derived from verified observations. They are NOT independently verified facts.

### 4.1 SCCR-A = 2.8965 means modeled fee revenue exceeds allocated annual operating cost

**Interpretation:** For the frozen capture period, average fee revenue ($1,354.28/block) exceeds allocated annual node operating cost ($467.57/block) by approximately 2.9×.

**Caveat:** This comparison uses N=26,586 (reachable nodes, lower bound) and C=$925/year (component sum estimate). If either assumption is wrong, the ratio changes.

### 4.2 Fee revenue is heterogeneous across blocks

**Interpretation:** Fee revenue varies substantially across blocks (from $276.03 to $6,053.81), with coefficient of variation 0.7545. Blocks do not uniformly cover allocated costs — 11.0% of blocks have SCCR-A < 1.0.

**Caveat:** This heterogeneity is expected given variable transaction demand across blocks.

### 4.3 Fee concentration is moderate

**Interpretation:** The top 10% of blocks account for 27.3% of total fee revenue, while the bottom 50% account for 24.9%. This indicates moderate fee concentration — not extremely concentrated, but not uniform either.

**Caveat:** This pattern may vary across different fee regimes.

---

## 5. Unverified Hypotheses

These are claims that remain untested:

| Hypothesis | Reason unverified |
|------------|-------------------|
| SCCR-A > 1.0 means fees cover storage costs | SCCR-A measures operating-cost allocation, not marginal storage costs |
| Higher fee rates correlate with larger blocks | Not tested in frozen capture (block size not in capture data) |
| Fee market will remain stable | No fee market evolution data |
| Node operating cost is $925/year | Component sum estimate, not measured |
| True node population is > 26,586 | Non-listening nodes unobservable; N is lower bound |

---

## 6. Unresolved Questions

| Question | Why unresolved | Required evidence |
|----------|----------------|-------------------|
| What is the true node population? | Non-listening/private nodes unobservable | Independent node census |
| What is the actual annual node operating cost? | Component sum is estimate, not measured | Node cost measurement study |
| Does SCCR-A vary significantly across fee regimes? | Single 155-block capture | Multiple captures across fee regimes |
| What is the propagation factor for blocks? | Not measured | Network measurement study |
| What is the relationship between block size and fee rate? | Block size not in frozen capture | Block size data aligned with fees |
| How does fee revenue vary over time? | Single 155-block capture | Time series of fee captures |

---

## 7. Falsification Attempts

These are attempts to invalidate the SCCR-A result. None succeeded in invalidating the calculation, but several identified conditions under which SCCR-A < 1.0.

### 7.1 Test: Node population > 78,000

**Challenge:** If true node population exceeds 78,000, SCCR-A < 1.0.  
**Result:** Not falsified — N=26,586 is explicitly labeled as lower bound; true N unknown.  
**Status:** Unresolved — true node count unknown.

### 7.2 Test: Node operating cost > $1,354/year

**Challenge:** If actual node cost exceeds fee revenue per block ($1,354.28), SCCR-A < 1.0.  
**Result:** Not falsified — C=$925/year is estimate; actual cost unknown.  
**Status:** Unresolved — actual node costs unmeasured.

### 7.3 Test: Fee capture not representative

**Challenge:** Single 155-block capture may not represent typical fee markets.  
**Result:** Not falsified — capture is single period; other periods may differ.  
**Status:** Unresolved — requires multiple captures across fee regimes.

### 7.4 Test: Mean vs median fee

**Challenge:** Mean fee ($1,354.28) is skewed by outliers; median ($1,087.70) gives SCCR-A=2.3263.  
**Result:** Not falsified — both mean and median are valid statistics; choice depends on use case.  
**Status:** Documented — median SCCR-A = 2.3263 reported alongside mean.

### 7.5 Test: L_net is allocated cost, not marginal cost

**Challenge:** SCCR-A compares fees against allocated cost, not marginal storage cost.  
**Result:** Not falsified — this is definitional, not empirical.  
**Status:** Documented — SCCR-A vs SCCR-S distinction explicitly maintained.

---

## 8. Summary of Findings

| Category | Finding | Confidence |
|----------|---------|------------|
| SCCR-A value | 2.896450 (155-block frozen capture) | High — verified by 3 implementations |
| Fee revenue distribution | Right-skewed; mean $1,354.28, median $1,087.70 | High — computed from capture |
| Fee concentration | Top 10% = 27.3% of fees; bottom 50% = 24.9% | High — computed from capture |
| Blocks below 1× | 17/155 (11.0%) | High — computed from capture |
| True SCCR-A | Unknown — likely lower than 2.8965 | Low — depends on uncertain N and C |
| Fee market representativeness | Unknown — single 155-block capture | Low — requires multiple captures |
| Node population | Unknown — N=26,586 is lower bound | Low — non-listening nodes unobservable |
| Node operating cost | Unknown — C=$925/year is estimate | Low — component sum, not measured |

---

## 9. Recommendation on Progression to Q6

**Recommendation: Proceed with caution.**

Q5 has established:
- Fee revenue can be independently verified from frozen capture
- SCCR-A calculation is dimensionally consistent and implementation-verified
- Fee revenue varies significantly across blocks (CV=0.7545)
- Fee capture is a single 155-block sample, not representative of all Bitcoin history

**Conditions for proceeding to Q6:**
1. Node cost (C) must be measured, not assumed — current $925/year is a component sum
2. Node population (N) must be bounded — current 26,586 is a lower bound
3. Multiple fee captures across different fee regimes should be collected to assess representativeness

**Do NOT:**
- Publish SCCR-A = 2.8965 as definitive proof of storage cost coverage
- Assume the 155-block capture represents typical fee markets
- Conclude that fees cover storage costs based on SCCR-A > 1.0 alone

---

## 9. Sign-off

This findings and falsification report documents verified observations, statistical findings, economic interpretations, unverified hypotheses, and unresolved questions for Q5. All findings are supported by repository evidence. All assumptions are explicitly labeled. No new headline metrics are published.

**Adopted:** 2026-12-27  
**Version:** 1.0
