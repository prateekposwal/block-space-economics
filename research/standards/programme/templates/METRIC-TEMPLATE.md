# Metric Registration Template

**Standard:** RESEARCH-STANDARD-v1.0.md §8 (Adoption Checklist)
**Metric ID:** [METRIC-ID]
**Metric Name:** [Metric Name]
**Status:** Draft / Registered / Published / Superseded
**Date:** YYYY-MM-DD
**Author:** [Author]

---

## 1. Metric Definition

### 1.1 Formula
```
[mathematical formula]
```

### 1.2 Dimensional Analysis
| Variable | Value | Units | Source |
|----------|-------|-------|--------|
| [var1] | [val1] | [units1] | [source1] |
| [var2] | [val2] | [units2] | [source2] |

**Dimension check:** [Show that units cancel correctly]

### 1.3 What this metric measures
[One sentence]

### 1.4 What this metric does NOT measure
[Explicitly state what is excluded — e.g., marginal cost, long-term sustainability, etc.]

---

## 2. Provenance

### 2.1 Input sources
| Input | Value | Units | Source file/URL | Capture date | Grade |
|-------|-------|-------|-----------------|--------------|-------|
| [input1] | [val] | [units] | [path] | [date] | B/C/D |

### 2.2 Assumptions
| Assumption | Value | Basis | Confidence |
|------------|-------|-------|------------|
| [assumption1] | [val] | [why] | High/Med/Low |

---

## 3. Version Control

| Version | Date | Change | Author |
|---------|------|--------|--------|
| 1.0.0 | YYYY-MM-DD | Initial registration | [Author] |

**spec_version:** [X.Y.Z from model-spec.json]

---

## 4. Cross-Validation

| Implementation | Result | Blocks | Below 1× | Status |
|---------------|--------|--------|----------|--------|
| JavaScript | [val] | [n] | [n/n] | ✅/❌ |
| Python | [val] | [n] | [n/n] | ✅/❌ |
| C | [val] | [n] | [n/n] | ✅/❌ |

Max per-block deviation: [value]

---

## 5. Uncertainty and Limitations

| Limitation | Description | Impact |
|------------|-------------|--------|
| [limit1] | [desc] | [impact] |

**N is a lower bound:** [explanation]
**C is an estimate:** [explanation]
**T does not enter:** [explanation for SCCR-A]

---

## 6. Historical Integrity

| Version | Date | Value | Notes |
|---------|------|-------|-------|
| [old] | [date] | [val] | Superseded by v[X.Y.Z] |

**Superseded values:** [list where old values can be found in git history]

---

## 7. Independent Challenge

| Reviewer | Finding | Severity | Resolution |
|----------|---------|----------|------------|
| [name] | [desc] | Critical/High/Med/Low | [resolved/pending] |

---

## 8. Adoption Checklist

- [ ] Formula is in `model-spec.json` with explicit units
- [ ] Input has `canonicalSource` and capture date
- [ ] `spec_version` is updated if methodology changed
- [ ] Three implementations agree on frozen input
- [ ] Estimate vs measurement is labeled
- [ ] Correction history is preserved (no silent data alteration)
- [ ] Red Team findings are published
- [ ] SCCR-A vs SCCR-S distinction is clear (if applicable)

---

## 9. Publication Location

- **Metric registration:** `research/standards/programme/metrics/[METRIC-ID]-REGISTRATION.md`
- **Data output:** `data/[METRIC-ID].json`
- **Implementation:** `tools/research/[metric-implementation].js/.py/.c`
- **Specification:** `research/model-spec.json`
