# Production Acceptance Test — SCCR-A v2.1.3

**Repository:** `prateekposwal/block-space-economics`
**Branch:** `main` at commit `4891fb36`
**Release tag:** `sccr-v2.1.3`
**Test date:** 2026-12-27
**Test scope:** Local repository state (live website verification pending external deployment)

---

## Acceptance Criteria

| Criterion | Expected | Actual | Status |
|-----------|----------|--------|--------|
| Model version | 2.1.3 | 2.1.3 | ✅ PASS |
| SCCR-A average | 2.896450 | 2.896450 | ✅ PASS |
| Below 1× count | 17/155 | 17/155 | ✅ PASS |
| Cross-implementation agreement | All 3 agree | All 3 agree | ✅ PASS |
| Fee provenance | $1,354.28/block | $1,354.28/block | ✅ PASS |
| L_net | $467.5653/block | $467.5653/block | ✅ PASS |

---

## 1. Model Version Verification

**File:** `research/model-spec.json`
**Field:** `version`
**Value:** `2.1.3` ✅

All canonical quantities reference v2.1.3:
- `cb` units: USD/byte (years cancel)
- `L` formula: `cb × B_block` (no ×T)
- `L_net` formula: `L × N` (annual, not lifetime)
- `SCCR` symbol: `SCCR-A`

---

## 2. SCCR-A Value Verification

**Source:** `data/sccr.json` and `data/sccr_latest.json`

| File | avg_sccr | below_1x | below_1x_pct | l_net_usd | blocks |
|------|----------|----------|--------------|-----------|--------|
| data/sccr.json | 2.89645 | 17 | 10.97 | 467.565024 | 155 |
| data/sccr_latest.json | 2.89645 | 17 | 10.97 | 467.565024 | 155 |

Both files agree. L_net is annual (not 10-year lifetime).

---

## 3. Fee Provenance Verification

**Source:** `research/reproduce/input/fee_history_capture.json`

| Attribute | Value |
|-----------|-------|
| Blocks | 155 |
| Height range | 967,138 → 967,292 |
| Blocks with fee+price data | 155/155 |
| Average fee_USD/block | $1,354.28 |
| Min | $276.03 |
| Max | $6,053.81 |
| SCCR-A calculation | $1,354.28 / $467.5653 = 2.896448 |

---

## 4. Cross-Implementation Verification

**Command:** `bash research/reproduce/cross_check.sh`

| Implementation | Avg SCCR-A | Blocks | Below 1× | Min | Max |
|---------------|------------|--------|----------|-----|-----|
| JavaScript | 2.896450 | 155 | 17 | 0.590356 | 12.947532 |
| Python | 2.896450 | 155 | 17 | 0.590356 | 12.947532 |
| C | 2.896450 | 155 | 17 | 0.590356 | 12.947532 |

Max per-block deviation (JS vs Python): 0.00000050

**Verdict:** ✅ ALL THREE IMPLEMENTATIONS AGREE

---

## 5. Public Page Stale-Value Check

The following public-facing pages were updated to remove stale v2.1.1 values:

| Page | Stale Value Found | Correction Applied |
|------|-------------------|-------------------|
| research/index.html | L_net $4,675.65, SCCR 0.1076, model-spec v2.1.1 | L_net $467.57 annual, SCCR-A 2.8965, model-spec v2.1.3 |
| research/reproduce/index.html | SCCR 0.289645, below_1x 152/155, v2.1.1 | SCCR-A 2.896450, below_1x 17/155, v2.1.3 |
| research/reproduce/external-reproduction.html | SCCR 0.2896, below_1x 152/155, v2.1.1 | SCCR-A 2.8965, below_1x 17/155, v2.1.3 |
| research/reproduce/README.md | SCCR 0.289645, L_net 4675.650, below_1x 152/155 | SCCR-A 2.896450, L_net 467.565, below_1x 17/155 |
| research/bip110-post-lockin-case-study.html | L_net $4,675.65, SCCR 0.1076 | L_net $467.57 annual, SCCR-A 1.076, historical values labeled pre-correction |
| README.md | SCCR v2.1.1, ~0.29 | SCCR-A v2.1.3, 2.8965 |

**Documentation pages preserved as historical record** (not "current" displays):
- `research/changelog.html` — historical changelog entries
- `research/HISTORICAL_SCCR_RECONSTRUCTION.md` — historical reconstruction
- `research/sccr-sensitivity.md` — historical sensitivity analysis
- `research/framework-paper-outline.md` — paper outline (pre-correction)
- `research/community-review-plan.md` — community review plan (pre-correction)

---

## 6. External Deployment Verification (Pending)

The following checks require access to the live website at `bitcoinsahi.com` and GitHub Actions deployment:

| Check | Method | Status |
|-------|--------|--------|
| Live dashboard serves model v2.1.3 | Visit `https://bitcoinsahi.com/research/` | ⏳ Pending external deployment |
| SCCR-A displays 2.896450 | Check `data/sccr.json` on live site | ⏳ Pending external deployment |
| 17/155 blocks below 1× | Check dashboard distribution | ⏳ Pending external deployment |
| No stale 0.2896 values as current | Audit all public pages on live site | ⏳ Pending external deployment |
| Model version 2.1.3 visible | Check page metadata | ⏳ Pending external deployment |
| Methodology explanation accessible | Check `/research/audits/SCCR-v2.1.3-AUDIT.md` on live site | ⏳ Pending external deployment |

**Note:** GitHub Actions deployment is external to this workspace. The repository state is correct; live site verification requires deployment to complete.

---

## 7. Evidence Preservation

| Evidence | Location |
|----------|----------|
| Cross-check output | `bash research/reproduce/cross_check.sh` (run locally) |
| Data files | `data/sccr.json`, `data/sccr_latest.json` (committed) |
| Model spec | `research/model-spec.json` v2.1.3 (committed) |
| Audit record | `research/audits/SCCR-v2.1.3-AUDIT.md` (committed) |
| Research standard | `research/standards/RESEARCH-STANDARD-v1.0.md` (committed) |
| Git history | `main` branch at `4891fb36`, tag `sccr-v2.1.3` |
