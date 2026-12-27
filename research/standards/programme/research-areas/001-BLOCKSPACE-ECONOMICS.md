# Research Area 001 — Block-Space Economics

**Standard:** RESEARCH-STANDARD-v1.0.md
**Area ID:** 001
**Area Name:** Block-Space Economics
**Status:** Established
**Date:** 2026-12-27
**Lead metric:** SCCR-A

---

## 1. Research Question

Does the Bitcoin fee market internalize the annual node operating cost of permanently recorded block space?

**Metric:** SCCR-A = fee_USD / L_net where L_net = C × N / R_blocks (annual, not lifetime)

---

## 2. Current State

**SCCR-A = 2.8965** (155-block frozen capture, heights 967,138–967,292)

This means modeled fee revenue ($1,354.28/block) exceeds the allocated annual node operating cost ($467.57/block) by approximately 2.9×.

**17 of 155 blocks (11.0%) fall below 1×** — individual blocks with low fee volume do not cover the modeled annual cost even though the average does.

---

## 3. What Is Established

| Finding | Evidence | Status |
|---------|----------|--------|
| SCCR-A = 2.8965 | 3 implementations agree (max deviation 5e-7) | Verified |
| Fee provenance | $1,354.28/block from frozen capture | Verified |
| L_net = $467.57/block annual | C=$925/yr, N=26,586, B_block=1.5MB | Computed from spec |
| N is a lower bound | btcnodes crawl, 2026-09-16 | Measured (Grade B) |
| C is an estimate | Component sum 166.67+600+157.68≈925 | Modelled |

---

## 4. What Remains an Assumption

| Assumption | Value | Basis | Confidence |
|------------|-------|-------|------------|
| C = $925/year | Component sum | `verification_appendix.md` | Modelled |
| B_block = 1.5MB | Representative block size | Approximation | Assumption |
| T = 10 years | Sensitivity only | `model-spec.json` | Assumption (not in SCCR-A) |
| N = 26,586 | Reachable nodes (floor) | btcnodes crawl | Measured but stale |

---

## 5. Dependencies on Other Areas

| Area | Dependency | Status |
|------|------------|--------|
| 003 Node Operating Economics | Validates C = $925/year component sum | Proposed |
| 004 Transaction Propagation | Separates bandwidth cost from storage cost | Proposed |
| 007 Long-Term Sustainability | Bounds whether annual coverage persists | Not started |

---

## 6. Metric Registration

**File:** `research/standards/programme/metrics/SCCRA-REGISTRATION.md`
**Specification:** `research/model-spec.json` v2.1.3
**Data:** `data/sccr.json`, `data/sccr_latest.json`

---

## 7. Known Limitations

1. **N is a lower bound** — True node population unknown; SCCR-A is upper bound on fee coverage
2. **C is an estimate** — Not a measured node bill
3. **B_block is an approximation** — Actual blocks vary significantly
4. **fee_USD timing** — mempool.space price may not align perfectly with block times
5. **SCCR-A is not SCCR-S** — Does not address marginal storage cost or long-term sustainability

---

## 8. Next Steps

| Step | Description | Status |
|------|-------------|--------|
| M1 | Production deployment verification (live site shows 2.8965) | Pending external deployment |
| M2 | Area 003 (Node Operating Economics) — validate C estimate | Not started |
| M3 | Area 002 (SCCR-S) — storage economics research | Reserved for future work |
| M4 | Publish first non-SCCR metric under Standard v1.0 | Not started |
