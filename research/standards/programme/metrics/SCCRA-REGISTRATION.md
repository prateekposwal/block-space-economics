# SCCR-A Metric Registration

**Metric ID:** SCCR-A
**Metric Name:** Allocated Operating-Cost Coverage Ratio (SCCR-A)
**Standard:** RESEARCH-STANDARD-v1.0.md
**Status:** Registered
**Date:** 2026-12-27
**Author:** Prateek Poswal

---

## 1. Metric Definition

### 1.1 Formula
```
R_blocks = 365.25 × 24 × 6                     (blocks per year)
cb       = C / B_all_yr                          (USD/byte)
L_net    = cb × B_block × N                      (USD/block, annual)
SCCR-A   = fee_USD / L_net                       (dimensionless)
```

Equivalently: `L_net = C × N / R_blocks`

### 1.2 Dimensional Analysis

| Variable | Value | Units | Source |
|----------|-------|-------|--------|
| C | 925 | USD/year | `research/verification_appendix.md` |
| B_all_yr | 78,894,000,000 | bytes/year | Derived: B_block × R_blocks |
| cb | 1.17246×10⁻⁸ | USD/byte | C / B_all_yr (years cancel) |
| B_block | 1,500,000 | bytes | Approximation |
| N | 26,586 | nodes | btcnodes crawl, 2026-09-16 |
| L_net | 467.5653 | USD/block | cb × B_block × N (annual) |
| fee_USD | 1,354.28 | USD/block | Frozen capture, 155 blocks |
| SCCR-A | 2.89645 | dimensionless | fee_USD / L_net |

**Dimension check:** (USD/year) ÷ (bytes/year) = USD/byte; USD/byte × bytes × nodes = USD/block; USD/block ÷ USD/block = dimensionless ✅

### 1.3 What this metric measures
SCCR-A measures whether realized miner fees exceed the allocated **annual** node operating cost distributed across all blocks. It is an average operating-cost allocation per block.

### 1.4 What this metric does NOT measure
- Marginal storage cost of adding one block
- Incremental historical retention cost
- Total network infrastructure expenditure
- Long-term economic sustainability of Bitcoin storage
- Whether fees cover storage costs over any time horizon other than annual

---

## 2. Provenance

### 2.1 Input sources

| Input | Value | Units | Source file/URL | Capture date | Grade |
|-------|-------|-------|-----------------|--------------|-------|
| C | 925 | USD/year | `research/verification_appendix.md` | Component sum | Modelled |
| N | 26,586 | nodes | btcnodes reachable-node crawl | 2026-09-16 | B (floor) |
| B_block | 1,500,000 | bytes | Approximation | — | Assumption |
| fee_USD | 1,354.28 | USD/block | Frozen capture (mempool.space + Bitcoin Core) | 2026-09-16 | Observed |

### 2.2 Assumptions

| Assumption | Value | Basis | Confidence |
|------------|-------|-------|------------|
| C component sum | 166.67 + 600 + 157.68 = 924.35 ≈ 925 | `research/verification_appendix.md` | Modelled |
| B_block representative | 1,500,000 bytes | Captured-data block_stats | Assumption |
| N as lower bound | Non-listening nodes excluded | btcnodes crawl methodology | Conservative |

---

## 3. Version Control

| Version | Date | Change | Author |
|---------|------|--------|--------|
| 1.0.0 | 2026-12-27 | Initial registration under Research Standard v1.0 | Prateek Poswal |
| — | 2026-12-27 | Corrected from pre-v2.1.2 erroneous ×T multiplier | Prateek Poswal |

**spec_version:** 2.1.3 (from `research/model-spec.json`)

### 3.1 Correction history
- **Pre-v2.1.2:** `L_net = cb × B_block × T × N` = 4,675.65 USD/block (10-year lifetime, erroneous ×10)
- **v2.1.2+:** `L_net = cb × B_block × N` = 467.57 USD/block (annual, corrected)
- **v2.1.3:** SCCR renamed to SCCR-A; SCCR-S reserved for future work

---

## 4. Cross-Validation

**Command:** `bash research/reproduce/cross_check.sh`

| Implementation | Avg SCCR-A | Blocks | Below 1× | Min | Max |
|---------------|------------|--------|----------|-----|-----|
| JavaScript | 2.896450 | 155 | 17 | 0.590356 | 12.947532 |
| Python | 2.896450 | 155 | 17 | 0.590356 | 12.947532 |
| C | 2.896450 | 155 | 17 | 0.590356 | 12.947532 |

Max per-block deviation (JS vs Python): 0.00000050

**Verdict:** ✅ ALL THREE IMPLEMENTATIONS AGREE

---

## 5. Uncertainty and Limitations

| Limitation | Description | Impact |
|------------|-------------|--------|
| N is a lower bound | Non-listening, private, Tor-hidden nodes excluded | True L_net is higher; SCCR-A is upper bound on coverage |
| C is an estimate | Component sum $925/yr, not measured bill | Could be higher or lower in practice |
| B_block is an approximation | 1.5 MB representative; actual blocks vary | Per-block SCCR varies with actual block size |
| T does not enter SCCR-A | T retained only for sensitivity analysis | SCCR-A measures annual cost, not lifetime cost |
| fee_USD source external | mempool.space USD price; timestamps may not align | Small timing mismatch possible |

**Key interpretive warning:** SCCR-A above 1.0 means modeled fees exceed the allocated annual operating-cost benchmark. It does **NOT** demonstrate that Bitcoin's long-term storage costs are sustainably funded.

---

## 6. Historical Integrity

| Version | Date | Value | Notes |
|---------|------|-------|-------|
| Pre-v2.1.2 | Before 2026-12-27 | 0.2896 | Erroneous ×T multiplier; inflated L_net by 10× |
| v2.1.2+ | 2026-12-27 | 2.8965 | Corrected annual L_net |

**Superseded values:** Preserved in git history (commits before `a8c43a43`). The old 0.29 result is documented in `research/audits/SCCR-v2.1.3-AUDIT.md` and is **not** silently altered.

---

## 7. Independent Challenge

**Red Team review:** Completed as part of the multi-specialist audit (see `research/audits/SCCR-v2.1.3-AUDIT.md`)

| Finding | Severity | Resolution |
|---------|----------|------------|
| Below-1× inconsistency (datasets showed 0, cross-check showed 17) | High | Fixed — both datasets now show 17/155 |
| JavaScript still uses ×T in active `computeRatio` | High | Fixed — legacy function preserved, active formula corrected |
| model-spec.json L formula showed ×T | Critical | Fixed — formula corrected to `cb × B_block` |
| model-spec.json version showed 2.1.1 | Medium | Fixed — updated to 2.1.3 |

---

## 8. Adoption Checklist

- [x] Formula is in `model-spec.json` with explicit units
- [x] Input has `canonicalSource` and capture date
- [x] `spec_version` is updated (2.1.1 → 2.1.3)
- [x] Three implementations agree on frozen input
- [x] Estimate vs measurement is labeled
- [x] Correction history is preserved (no silent data alteration)
- [x] Red Team findings are published
- [x] SCCR-A vs SCCR-S distinction is clear

---

## 9. Publication Location

- **Metric registration:** `research/standards/programme/metrics/SCCRA-REGISTRATION.md`
- **Data output:** `data/sccr.json`, `data/sccr_latest.json`
- **Implementation:** `tools/research/storage-ratio.js`, `research/reproduce/reproduce_sccr.py`, `research/reproduce/reproduce_sccr.c`
- **Specification:** `research/model-spec.json` v2.1.3
- **Audit record:** `research/audits/SCCR-v2.1.3-AUDIT.md`
