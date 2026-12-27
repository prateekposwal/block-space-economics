# Research Area 001 — Uncertainty Register

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Status:** In progress  
**Date:** 2026-12-27  

---

## Purpose

This document records every uncertainty, assumption, and potential methodological weakness across the seven research questions in Area 001. Every uncertainty is classified as measured, estimated, or assumed. No confidence is assigned without supporting evidence.

Uncertainties are ranked by their potential impact on research conclusions: Critical, High, Medium, Low.

---

## 1. Q1: Block Resource Consumption and Composition

### UQ1.1: Block Size Variance

**Uncertainty:** Block sizes vary significantly across the network. Using a single representative value (1.5 MB) may misrepresent typical block resource consumption.

**Classification:** Modelled assumption  
**Impact on Q1:** Medium — per-block resource calculations assume uniform block size  
**Evidence:** `captured-data/bsahi.db` shows block size variation across blocks  
**Mitigation:** Use per-block size from capture data rather than single representative value  
**Falsification:** If block size distribution is highly skewed, mean-based calculations misrepresent typical blocks

### UQ1.2: Witness vs Non-Witness Byte Split

**Uncertainty:** Witness data (SegWit) has different propagation and validation costs than non-witness data. Assuming uniform cost per byte may misestimate resource consumption.

**Classification:** Modelled assumption  
**Impact on Q1:** Medium — witness/non-witness split affects validation and propagation cost calculations  
**Evidence:** `captured-data/bsahi.db` contains witness data; split can be computed  
**Mitigation:** Track witness vs non-witness bytes separately in cost calculations  
**Falsification:** If witness data has measurably different validation cost than non-witness data, uniform cost assumption is invalid

### UQ1.3: Block Composition Assumption

**Uncertainty:** Block composition (transaction types, input/output counts) varies across the fee spectrum. Using average composition may misrepresent high-fee vs low-fee blocks.

**Classification:** Modelled assumption  
**Impact on Q1:** Medium — fee spectrum analysis depends on accurate block composition  
**Evidence:** `captured-data/bsahi.db` contains per-block transaction data  
**Mitigation:** Stratify analysis by fee rate bands  
**Falsification:** If block composition differs significantly across fee bands, average-based analysis is invalid

---

## 2. Q2: Actual Validation Workload

### UQ2.1: Sigop-to-Validation-Time Correlation

**Uncertainty:** Sigop count may not correlate linearly with actual validation time. Different script types have different verification costs.

**Classification:** Modelled assumption  
**Impact on Q2:** High — validation workload estimates depend on sigop count as proxy  
**Evidence:** None available; no validation benchmark data in repository  
**Mitigation:** Label as modelled assumption; document hardware variance  
**Falsification:** If sigop count does not correlate with measured validation time, sigop-based model is invalid

### UQ2.2: Hardware Variance

**Uncertainty:** Node hardware varies widely (CPU, memory, disk I/O). Validation workload per sigop differs across hardware.

**Classification:** Modelled assumption  
**Impact on Q2:** High — workload estimates assume homogeneous hardware  
**Evidence:** None available; no hardware measurement data in repository  
**Mitigation:** Label workload as hardware-independent (theoretical), not measured  
**Falsification:** If validation time varies by >2x across typical hardware, homogeneous assumption is invalid

### UQ2.3: Script Execution Cost

**Uncertainty:** Different opcodes have different execution costs. Flat-rate assumption per opcode may misestimate validation cost.

**Classification:** Modelled assumption  
**Impact on Q2:** Medium — script execution cost estimates assume uniform opcode cost  
**Evidence:** None available; no opcode-level cost data in repository  
**Mitigation:** Label as modelled assumption; document opcode heterogeneity  
**Falsification:** If opcode costs vary significantly, flat-rate assumption is invalid

---

## 3. Q3: Historical Data Storage and Active UTXO State

### UQ3.1: Pruned vs Archival Node Split

**Uncertainty:** The proportion of pruned vs archival nodes is unknown. Pruned nodes do not store full blockchain history; archival nodes do.

**Classification:** Assumption (unknown)  
**Impact on Q3:** High — total network storage cost depends on this split  
**Evidence:** None available; btcnodes crawl does not distinguish pruned vs archival  
**Mitigation:** Label as unknown; document range of possible splits  
**Falsification:** If pruned fraction is high, total storage cost is lower than archival-only estimate

### UQ3.2: Blockchain Size Growth Assumption

**Uncertainty:** Blockchain size growth is assumed linear (based on current block size). Future block size changes or pruning adoption could alter growth trajectory.

**Classification:** Modelled assumption  
**Impact on Q3:** Medium — long-term storage cost projections depend on growth assumption  
**Evidence:** `captured-data/blockchain.info/rawblock/` shows historical growth  
**Mitigation:** Document as modelled assumption; use range of growth rates  
**Falsification:** If block size growth is non-linear, linear projection is invalid

### UQ3.3: UTXO Set Size Measurement

**Uncertainty:** UTXO set size from `gettxoutsetinfo` may not reflect actual storage cost (index overhead, database inefficiencies).

**Classification:** Modelled assumption  
**Impact on Q3:** Medium — UTXO state cost depends on actual storage per UTXO  
**Evidence:** Not yet captured; `gettxoutsetinfo` not in current data sources  
**Mitigation:** Label as planned measurement; document gap  
**Falsification:** If UTXO set size does not correlate with storage cost, UTXO-based model is invalid

### UQ3.4: Storage Cost per GB

**Uncertainty:** $0.05/GB is a retail proxy. Actual node storage costs vary by hardware, location, and retention policy.

**Classification:** Modelled assumption  
**Impact on Q3:** High — storage cost estimates depend on per-GB cost  
**Evidence:** `research/pruning_externality_analysis.md` cites $0.05/GB  
**Mitigation:** Label as modelled assumption; document range ($0.011–$0.09/GB)  
**Falsification:** If actual node storage costs differ significantly from $0.05/GB, cost estimates are invalid

---

## 4. Q4: Transaction Propagation and Relay Infrastructure

### UQ4.1: Marginal vs Flat-Rate Bandwidth

**Uncertainty:** Real node bills are mostly flat-rate/unmetered. Marginal cost per GB ($0.05/GB) may not reflect actual node costs.

**Classification:** Modelled assumption  
**Impact on Q4:** High — propagation cost estimates depend on per-GB cost  
**Evidence:** `research/model-spec.json` notes: "Real node bills mostly flat-rate/unmetered"  
**Mitigation:** Label as modelled assumption; document range of pricing models  
**Falsification:** If nodes pay flat rates regardless of usage, marginal cost model is invalid

### UQ4.2: Propagation Factor

**Uncertainty:** How many times each block is relayed across the network is unknown. Assumption of one relay per node may underestimate total bandwidth.

**Classification:** Assumption (unknown)  
**Impact on Q4:** High — total network bandwidth cost depends on propagation factor  
**Evidence:** None available; no propagation measurement data  
**Mitigation:** Label as unknown; document as sensitivity parameter  
**Falsification:** If propagation factor > 1, total bandwidth cost is higher than estimated

### UQ4.3: Geographic Bandwidth Cost Variation

**Uncertainty:** Bandwidth costs vary significantly by region. Using a single global average ($0.05/GB) may misrepresent costs in different regions.

**Classification:** Modelled assumption  
**Impact on Q4:** Medium — network-wide cost depends on geographic cost distribution  
**Evidence:** `research/model-spec.json` notes AWS S3 ($0.09/GB) vs Hetzner ($0.011/GB)  
**Mitigation:** Document range; use regional cost bands  
**Falsification:** If regional costs vary by >10x, single average is misleading

---

## 5. Q5: Miner Fee Revenue and Block-Space Markets

### UQ5.1: Fee Capture Representativeness

**Uncertainty:** Single 155-block frozen capture (heights 967,138–967,292) may not represent typical fee markets. Different fee regimes produce different SCCR-A values.

**Classification:** Modelled assumption  
**Impact on Q5:** High — fee revenue estimates depend on capture representativeness  
**Evidence:** `research/reproduce/input/fee_history_capture.json` covers single period  
**Mitigation:** Label as dated capture; use sensitivity analysis across fee regimes  
**Falsification:** If capture period is atypical (unusually high or low fees), fee revenue estimates are biased

### UQ5.2: Mean vs Median Fee

**Uncertainty:** Mean fee ($1,354.28) is 19.7% higher than median ($1,087.70). Mean is sensitive to high-fee outliers.

**Classification:** Modelled assumption  
**Impact on Q5:** Medium — SCCR-A uses mean fee; median gives lower value  
**Evidence:** `research/reproduce/input/fee_history_capture.json`  
**Mitigation:** Report both mean and median; document outlier sensitivity  
**Falsification:** If median is more representative than mean, SCCR-A based on mean is inflated

### UQ5.3: USD Price Alignment

**Uncertainty:** mempool.space USD price timestamps may not align perfectly with block timestamps. Price volatility within blocks could affect fee_USD calculation.

**Classification:** Modelled assumption  
**Impact on Q5:** Low — price alignment error is likely small relative to fee variance  
**Evidence:** `captured-data/mempool.space/` contains price data with timestamps  
**Mitigation:** Document timestamp alignment assumption  
**Falsification:** If price volatility within blocks is significant, fee_USD values are noisy

### UQ5.4: Block Selection Bias

**Uncertainty:** The 155-block frozen capture may not be representative of all blocks. Blocks are selected by the capture mechanism, not random sampling.

**Classification:** Modelled assumption  
**Impact on Q5:** Medium — fee revenue estimates depend on capture representativeness  
**Evidence:** `captured-data/bsahi.db` contains capture metadata  
**Mitigation:** Document capture methodology; label as dated sample  
**Falsification:** If capture blocks are not representative, fee revenue estimates are biased

---

## 6. Q6: Node Operating Costs and Population Uncertainty

### UQ6.1: Node Count (N) as Lower Bound

**Uncertainty:** N=26,586 is the measured reachable-node count. True node population is unknown and likely larger (non-listening, private, Tor-hidden nodes unobservable).

**Classification:** Assumption (lower bound)  
**Impact on Q6:** Critical — SCCR-A is inversely proportional to N; true SCCR-A is likely lower  
**Evidence:** `captured-data/btcnodes/` shows reachable-node crawl; `model-spec.json` labels N as floor  
**Mitigation:** Label N as lower bound; perform sensitivity analysis across N range  
**Falsification:** If true N > 78,000, SCCR-A < 1.0 (fees no longer cover allocated cost)

### UQ6.2: Node Operating Cost (C) Estimate

**Uncertainty:** C=$925/year is a component sum (166.67+600+157.68≈924.35), not a measured node bill. Actual costs vary by hardware, location, electricity rates.

**Classification:** Modelled assumption  
**Impact on Q6:** High — SCCR-A is inversely proportional to C  
**Evidence:** `research/verification_appendix.md` component breakdown  
**Mitigation:** Label as modelled assumption; document component breakdown  
**Falsification:** If actual node costs exceed $925/yr significantly, SCCR-A decreases proportionally

### UQ6.3: Hardware Heterogeneity

**Uncertainty:** Node hardware varies widely (CPU, memory, disk, electricity rates). Validation and storage costs differ across hardware.

**Classification:** Modelled assumption  
**Impact on Q6:** High — per-node cost estimates assume homogeneous hardware  
**Evidence:** None available; no hardware measurement data  
**Mitigation:** Label as modelled assumption; document hardware variance  
**Falsification:** If costs vary by >2x across typical hardware, homogeneous assumption is invalid

### UQ6.4: Node Cost Rounding

**Uncertainty:** C=925 is rounded from 924.35. The 0.65 difference (0.07%) is small but represents precision loss.

**Classification:** Modelled assumption  
**Impact on Q6:** Low — rounding error is negligible  
**Evidence:** `research/verification_appendix.md` shows exact sum  
**Mitigation:** Document rounding; use exact value where precision matters  
**Falsification:** If precision matters for downstream calculations, use 924.35 not 925

---

## 7. Q7: Long-Term Infrastructure Economics

### UQ7.1: Price Appreciation Assumption

**Uncertainty:** BTC price appreciation over time is unknown. Fee revenue projections depend on price assumptions.

**Classification:** Assumption (unknown)  
**Impact on Q7:** High — long-term fee revenue projections depend on price  
**Evidence:** None available; no price projection data  
**Mitigation:** Label as assumption; document range of price scenarios  
**Falsification:** If price appreciation differs from assumption, long-term projections are invalid

### UQ7.2: Fee Market Evolution

**Unknown:** How the fee market will evolve as subsidy declines is unknown. Fees may increase, decrease, or remain stable.

**Classification:** Assumption (unknown)  
**Impact on Q7:** High — long-term fee revenue projections depend on fee market evolution  
**Evidence:** None available; no fee market projection data  
**Mitigation:** Label as unknown; document scenario analysis  
**Falsification:** If fee market evolves differently than assumed, projections are invalid

### UQ7.3: Hardware Progress

**Uncertainty:** Hardware cost and efficiency trajectory is unknown. Moore's Law may or may not continue.

**Classification:** Assumption (unknown)  
**Impact on Q7:** Medium — hardware costs affect long-term infrastructure economics  
**Evidence:** None available; no hardware cost trajectory data  
**Mitigation:** Label as unknown; document scenario analysis  
**Falsification:** If hardware progress differs from assumption, cost projections are invalid

### UQ7.4: Node Population Trajectory

**Uncertainty:** How node population will change over time is unknown. Regulation, cost, and incentives affect node count.

**Classification:** Assumption (unknown)  
**Impact on Q7:** Medium — total network cost depends on node count  
**Evidence:** None available; no population trajectory data  
**Mitigation:** Label as unknown; document scenario analysis  
**Falsification:** If node population changes significantly, total cost projections are invalid

---

## 8. Cross-Question Uncertainty Summary

| Uncertainty | Affects Q(s) | Severity | Type | Mitigation |
|-------------|-------------|----------|------|------------|
| N is lower bound | Q6, Q7 | Critical | Assumption | Sensitivity analysis; document as floor |
| C is estimate | Q6, Q7 | High | Modelled | Component breakdown documentation |
| L_net is allocation, not marginal | Q6 | High | Conceptual | Explicit distinction from marginal cost |
| Single 155-block capture | Q5 | Medium | Assumption | Multiple captures; label as dated |
| Mean vs median fee | Q5 | Medium | Modelled | Report both; document outlier sensitivity |
| P vs archival node split | Q3 | Medium | Assumption | Document as unknown; range of splits |
| Hardware heterogeneity | Q2, Q6 | Medium | Modelled | Label as homogeneous assumption |
| Bandwidth cost per GB | Q4 | Medium | Modelled | Document range ($0.011–$0.09/GB) |
| Propagation factor | Q4 | Medium | Assumption | Label as unknown; sensitivity parameter |
| Price appreciation | Q7 | High | Assumption | Scenario analysis |
| Fee market evolution | Q7 | High | Assumption | Scenario analysis |

---

## 8. Sign-off

This uncertainty register documents every uncertainty, assumption, and potential methodological weakness across the seven research questions in Area 001. Uncertainties are classified by severity and type. No confidence is assigned without supporting evidence.

Critical uncertainties (W1: N is lower bound) and High uncertainties (W2: C is estimate; W3: L_net is allocation) directly affect the SCCR-A result and must be disclosed whenever SCCR-A is published.

**Adopted:** 2026-12-27  
**Version:** 1.0
