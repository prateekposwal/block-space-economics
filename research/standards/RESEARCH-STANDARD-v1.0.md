# BitcoinSahi Research Standard v1.0

**Repository:** `prateekposwal/block-space-economics`
**Standard:** Research Standard v1.0
**Status:** Draft for adoption
**Date:** 2026-12-27
**Trigger:** SCCR v2.1.3 dimensional correction (commits `a8c43a43` → `301b7a6a` → `996ca20f` → `91c4d106`)

---

## 1. Purpose

This standard establishes the minimum requirements for every research metric published by BitcoinSahi. It was motivated by the SCCR dimensional correction, which revealed that a duplicated time-horizon term (`× T`) had inflated the modeled storage cost denominator by 10× and deflated the coverage ratio by the same factor. The corrected result (SCCR-A = 2.8965 vs the previous 0.2896) was implementation-correct but economically different — a reminder that **successful software verification is not validation of the underlying economic model**.

Every published metric must satisfy all eight principles below.

---

## 2. The Eight Principles

| Principle | Requirement | Verification |
|-----------|-------------|--------------|
| **1. Reproducibility** | Every metric can be independently recalculated from committed inputs with no external dependencies beyond the repository. | Run `bash research/reproduce/cross_check.sh` and confirm all three implementations agree. |
| **2. Provenance** | Every input has a traceable source (file path, commit hash, URL, or crawl timestamp). | No magic numbers. Every constant in `model-spec.json` carries a `canonicalSource`. |
| **3. Dimensional Integrity** | Every variable carries explicit units; every formula is dimensionally consistent. | Unit analysis confirms: years cancel in `C / B_all_yr`, `L_net` is USD/block (annual, not lifetime). |
| **4. Version Control** | Every methodology change is versioned in `model-spec.json` with a dated changelog entry. | `spec_version` field matches the release tag; changelog explains the `what`, `why`, and `impact`. |
| **5. Cross-Validation** | Independent implementations (JS, Python, C) are tested against the same frozen input. | Per-block agreement within 5e-5; max per-block deviation below 1e-6. |
| **6. Uncertainty** | Estimates and limitations are disclosed; estimates are never presented as facts. | N is labeled "reachable/listening nodes (lower bound)"; C is labeled as an estimate; SCCR-A vs SCCR-S distinction is explicit. |
| **7. Historical Integrity** | Corrections never erase previous findings. Old values remain in git history with explicit version labels. | Pre-v2.1.2 data preserved; audit record at `research/audits/SCCR-v2.1.3-AUDIT.md` documents the correction. |
| **8. Independent Challenge** | Every flagship finding receives Red Team review before publication. | Red Team findings ranked by severity (Critical/High/Medium/Low) and published alongside the result. |

---

## 3. What Each Principle Means in Practice

### 3.1 Reproducibility

A metric is reproducible if a fresh clone of the repository at the tagged release produces the same result without network access, database connections, or manual intervention.

**Required artifacts:**
- Frozen input capture committed to `research/reproduce/input/`
- Canonical specification in `research/model-spec.json`
- Cross-check script at `research/reproduce/cross_check.sh`
- Three independent implementations (JS, Python, C)

**Test:** `bash research/reproduce/cross_check.sh` must exit 0 and report "ALL THREE IMPLEMENTATIONS AGREE".

### 3.2 Provenance

Every numeric input must answer: Where did this come from? When? How was it measured?

**Required fields in `model-spec.json`:**
- `canonicalSource`: file path, URL, or crawl reference
- `captured_at` / `census_date`: when the measurement was taken
- `census_stale`: boolean, true if the measurement is older than the current date

**Example:**
```json
"N": {
  "value": 26586,
  "units": "nodes",
  "canonicalSource": "btcnodes reachable-node crawl, 2026-09-16",
  "census_stale": true
}
```

### 3.3 Dimensional Integrity

Every derived quantity must pass dimensional analysis. Time-horizon terms (`T`, `years`, `horizon`) are flagged for review — they cancel in `cb = C / B_all_yr` and must not be reintroduced into `L_net` for SCCR-A.

**Rule:** If a variable has units "per year" in both numerator and denominator, the years cancel. Do not multiply by `T` unless the quantity being computed is genuinely a lifetime cost.

**Required:** Each quantity in `model-spec.json` carries explicit `units`.

### 3.4 Version Control

Methodology changes are versioned. The `spec_version` field in `model-spec.json` must change whenever:
- A formula changes
- An input value changes
- A unit changes
- A definition changes (e.g., SCCR → SCCR-A)

**Changelog entry format:**
```
vX.Y.Z (YYYY-MM-DD): CHANGE TYPE — description of what changed and why.
```

### 3.5 Cross-Validation

At least two independent implementations (different languages) must produce identical results on the same frozen input.

**Required:** JS, Python, and C implementations read the same `model-spec.json` and the same frozen capture. Per-block agreement within 5e-5.

### 3.6 Uncertainty

Estimates are labeled as estimates. Ranges are published where inputs are uncertain. The distinction between measured, reconstructed, and assumed values is explicit.

**Labels:**
- **Observed:** Directly measured (e.g., N from btcnodes crawl)
- **Reconstructed:** Derived from observed data with explicit assumptions
- **Modelled:** Based on assumptions (e.g., C=$925/year component sum)
- **Grade B/C/D:** Evidence grade for the input quality

### 3.7 Historical Integrity

Corrections preserve the historical record:
- Old values remain in git history
- Old values are not silently altered in committed data files
- The audit record (`research/audits/`) documents what changed and why
- Pre-correction values remain accessible for reference

**Rule:** Never `git commit --amend` or `git rebase` to remove incorrect published values. Publish a correction instead.

### 3.8 Independent Challenge

Every flagship finding receives Red Team review. Red Team findings are ranked by severity:

- **Critical:** Blocks publication or merge
- **High:** Must be disclosed or corrected
- **Medium:** Future research improvement
- **Low:** Documentation or presentation issue

Red Team findings are published alongside the result, not hidden.

---

## 4. SCCR-A vs SCCR-S: A Case Study in Distinction

This standard was motivated by the SCCR correction. The following distinction must be maintained:

| Metric | Meaning | Status |
|--------|---------|--------|
| **SCCR-A** | Allocated operating-cost coverage ratio (`fee_USD / L_net`, annual) | Published in `data/sccr.json` |
| **SCCR-S** | Storage economics coverage (future, based on measured storage-specific costs) | Reserved for future work |

**Rule:** SCCR-A above 1.0 means modeled fees exceed the allocated annual operating-cost benchmark. It does **NOT** demonstrate long-term storage cost sustainability. Do not imply SCCR-S results from SCCR-A data.

---

## 5. Adoption Checklist

Before publishing any metric, confirm:

- [ ] Formula is in `model-spec.json` with explicit units
- [ ] Input has `canonicalSource` and capture date
- [ ] `spec_version` is updated if methodology changed
- [ ] Three implementations agree on frozen input
- [ ] Estimate vs measurement is labeled
- [ ] Correction history is preserved (no silent data alteration)
- [ ] Red Team findings are published
- [ ] SCCR-A vs SCCR-S distinction is clear (if applicable)

---

## 6. Enforcement

This standard is enforced through:
- **Code review:** Every PR touching `model-spec.json`, implementations, or data files must reference the standard
- **Cross-check script:** `bash research/reproduce/cross_check.sh` must pass on every change
- **Audit record:** Corrections are documented in `research/audits/`
- **Changelog:** `model-spec.json` changelog records every methodology change

---

## 7. Next Milestones

- **Priority 2 (in progress):** Production verification — confirm the public dashboard serves corrected data (SCCR-A = 2.8965, below_1x = 17/155, model version 2.1.3 visible)
- **Priority 3 (this document):** Research Standard v1.0 adopted as repository-wide policy
- **Future:** SCCR-S research (storage economics) — reserved for future work based on measured storage-specific costs

---

## 8. Sign-off

This standard was established following the SCCR v2.1.3 dimensional correction. It exists to ensure that BitcoinSahi publishes research that other people can reproduce, challenge, and build upon — not just dashboards that display numbers.

**Adopted:** 2026-12-27
**Version:** 1.0
