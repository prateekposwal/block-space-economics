# BitcoinSahi Research Programme Charter

**Standard:** RESEARCH-STANDARD-v1.0.md
**Programme:** Bitcoin Infrastructure Economics Research Observatory
**Status:** Initiated
**Date:** 2026-12-27
**Trigger:** SCCR v2.1.3 dimensional correction and audit completion

---

## 1. Mission

BitcoinSahi is no longer just building Bitcoin metrics. It is building a **reproducible research infrastructure for understanding Bitcoin's economics**.

Every published metric must satisfy the eight principles of RESEARCH-STANDARD-v1.0.md:
1. Reproducibility — Every metric independently recalculable
2. Provenance — Every input traceable to source
3. Dimensional Integrity — Explicit units on every variable
4. Version Control — Every methodology change versioned
5. Cross-Validation — Independent implementations tested
6. Uncertainty — Estimates labeled as estimates
7. Historical Integrity — Corrections never erase previous findings
8. Independent Challenge — Red Team review for flagship findings

---

## 2. Research Programme Structure

The programme is organized into research areas, each following the standard template:

```
research/standards/programme/
├── PROGRAMME-CHARTER.md          (this document)
├── templates/
│   └── METRIC-TEMPLATE.md        (template for new metrics)
├── research-areas/
│   ├── 001-BLOCKSPACE-ECONOMICS.md
│   ├── 002-STORAGE-STATE-ECONOMICS.md
│   ├── 003-NODE-OPERATING-ECONOMICS.md
│   ├── 004-TRANSACTION-PROPAGATION.md
│   ├── 005-MINING-ECONOMICS.md
│   ├── 006-SETTLEMENT-INFRASTRUCTURE.md
│   └── 007-LONG-TERM-SUSTAINABILITY.md
└── metrics/
    ├── SCCRA-REGISTRATION.md     (first registered metric)
    └── ...
```

---

## 3. Research Areas

### 3.1 Block-Space Economics (Area 001)
**Status:** Established — SCCR-A is Metric #1
**Lead metric:** SCCR-A (allocated operating-cost coverage)
**Primary question:** How does Bitcoin's block space translate into measurable infrastructure costs, economic incentives, and resource consumption across the network?

**Seven measurable questions (each must satisfy all 8 principles of RESEARCH-STANDARD-v1.0.md):**

| Q# | Question | Status |
|----|----------|--------|
| Q1 | Block resource consumption and composition | Framework documented |
| Q2 | Actual validation workload | Not started |
| Q3 | Historical data storage and active UTXO state | Not started |
| Q4 | Transaction propagation and relay infrastructure | Not started |
| Q5 | Miner fee revenue and block-space markets | Partially complete (frozen capture) |
| Q6 | Node operating costs and population uncertainty | Partially complete |
| Q7 | Long-term infrastructure economics | Not started |

**Standard:** SCCR-A registration at `research/standards/programme/metrics/SCCRA-REGISTRATION.md`
**Area document:** `research/standards/programme/research-areas/001-BLOCKSPACE-ECONOMICS.md`

### 3.2 Storage and State Economics (Area 002) — Previously SCCR-S
**Status:** Reserved — future work
**Lead metric:** SCCR-S (storage economics coverage)
**Question:** What does it actually cost the Bitcoin network to retain historical blockchain data over time, and who bears that cost?
**Dependencies:** Hardware costs, storage capacity, retention, incremental storage costs, node population uncertainty
**Standard:** SCCR-S is reserved for future work per model-spec v2.1.3

### 3.3 Node Operating Economics (Area 003)
**Status:** Proposed
**Question:** What is the full annual cost of operating a Bitcoin node (validation, storage, bandwidth, electricity, hardware amortization)?
**Dependencies:** C = $925/year component sum needs measurement validation

### 3.4 Transaction Propagation and Relay Infrastructure (Area 004)
**Status:** Proposed
**Question:** What is the marginal bandwidth-propagation cost per block, and is it internalized by fees?
**Dependencies:** bw_cost_per_year_node from working-paper §5.5

### 3.5 Mining Economics and Security Budget (Area 005)
**Status:** Proposed
**Question:** Is the security budget sustainable as the subsidy declines and fees must take over?
**Dependencies:** Energy cost, subsidy schedule, fee market dynamics

### 3.6 Settlement Infrastructure Costs (Area 006)
**Status:** Proposed
**Question:** What are the costs of settlement-layer infrastructure (L2s, sidechains, bridges) and are they internalized?
**Dependencies:** Bridge reserve ratios, L2 fee structures

### 3.7 Long-Term Network Sustainability (Area 007)
**Status:** Proposed — v3.0 centerpiece
**Question:** Does Bitcoin's fee market have a self-correcting mechanism that internalizes storage costs endogenously?
**Dependencies:** All previous areas; framework cannot settle this alone — it can only bound the parameter space

---

## 4. Metric Registration Process

Every new metric must be registered before publication:

1. **Draft:** Create metric registration file in `research/standards/programme/metrics/`
2. **Template:** Use `research/standards/programme/templates/METRIC-TEMPLATE.md`
3. **Red Team Review:** All Critical/High findings must be resolved
4. **Cross-Validation:** At least two independent implementations
5. **Publish:** Commit to `data/` with spec_version and methodology version

### First registered metric: SCCR-A
See `research/standards/programme/metrics/SCCRA-REGISTRATION.md`

---

## 5. Strategic Principle

> **Do not immediately chase another headline metric.**
>
> Use this release to establish a permanent BitcoinSahi research standard:
> Every published metric should have a reproducible formula, traceable inputs,
> explicit units, versioned methodology, independent implementation checks and
> documented limitations.
>
> That standard will be more valuable to BitcoinSahi's long-term credibility
> than any single SCCR result.

---

## 6. Next Milestones

| Milestone | Description | Status |
|-----------|-------------|--------|
| M1 | Production acceptance test (external deployment verification) | In progress |
| M2 | Research Standard v1.0 adopted | Complete |
| M3 | SCCR-A metric registration published | Complete |
| M4 | Area 001 Q1–Q7 evidence base established | In progress |
| M5 | Q1 (block resource consumption) documented and cross-validated | Not started |
| M6 | Q6 (node operating costs) validated against component measurements | Not started |
| M7 | First non-SCCR metric published under Standard v1.0 | Not started |

**Priority:** Evidence base before dashboard. No new headline metric until Q1–Q7 have reproducible formulas, traceable inputs, and independent implementation cross-validation.

---

## 7. Sign-off

This charter establishes the research programme framework under RESEARCH-STANDARD-v1.0.md. The programme is designed to make BitcoinSahi's research permanently reproducible, not just historically visible.

**Adopted:** 2026-12-27
**Version:** 1.0
