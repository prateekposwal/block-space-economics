# SCCR-v2.1.3 Research Integrity Record

**Repository:** `prateekposwal/block-space-economics`
**Branch:** `fix/sccr-dimensional-error` (merged into `main`)
**Merge commit:** `b336eb68`
**Release tag:** `sccr-v2.1.3`
**Date:** 2026-12-27
**Audit type:** Independent multi-specialist forensic review

---

## 1. Purpose

This record documents the correction of a dimensional error in the Storage Cost Coverage Ratio (SCCR) published by BSAHI (BitcoinSahi). It establishes three categories of findings:

1. **Mathematically established** — derivations whose correctness follows from dimensional analysis alone.
2. **Verified through implementation and testing** — claims confirmed by executing code against frozen input data.
3. **Economic assumption** — inputs or interpretations that remain judgments, not independently established facts.

This distinction prevents future researchers from confusing successful software verification with validation of the underlying economic model.

---

## 2. The Original Error

### 2.1 What was wrong

Commit `a8c43a43` identified a duplicated time-horizon term in the SCCR calculation:

```
L = cb × B_block × T   (erroneous, v2.1.1 and earlier)
```

Because `cb = C / B_all_yr` has units USD/byte (the "per year" in C and B_all_yr cancel), multiplying by `T = 10 years` counted the annual node operating cost 10 times. This produced `L_net = 4,675.65 USD/block` instead of the correct `L_net = 467.57 USD/block`, inflating the modeled storage cost denominator by exactly 10× and deflating SCCR by the same factor.

### 2.2 The corrected formula

```
cb = C / B_all_yr                    (USD/byte, years cancel)
L  = cb × B_block                    (USD/block, annual)
L_net = L × N                        (USD/block, annual network cost)
SCCR-A = fee_USD / L_net             (dimensionless)
```

`cb` is horizon-free; `T` no longer enters the SCCR-A calculation. `T = 10 years` is retained only for sensitivity analysis and historical reference.

---

## 3. What Was Mathematically Established

| Derivation | Dimensional check | Result |
|------------|-------------------|--------|
| `cb = C / B_all_yr` | (USD/year) ÷ (bytes/year) = USD/byte | ✅ Years cancel |
| `L = cb × B_block` | USD/byte × bytes/block = USD/block | ✅ Annual cost per block |
| `L_net = L × N` | USD/block × nodes = USD/block | ✅ Annual network-wide cost |
| `SCCR-A = fee_USD / L_net` | USD/block ÷ USD/block = dimensionless | ✅ Coverage ratio |

### 3.1 Canonical quantities (from `research/model-spec.json` v2.1.3)

| Symbol | Value | Units | Source |
|--------|-------|-------|--------|
| C | 925 | USD/year | `research/verification_appendix.md` |
| N | 26,586 | nodes | btcnodes reachable-node crawl, 2026-09-16 |
| T | 10 | years | Assumption (sensitivity only) |
| B_block | 1,500,000 | bytes | Approximation |
| B_all_yr | 78,894,000,000 | bytes/year | Derived |
| cb | 1.17246×10⁻⁸ | USD/byte | Derived |
| L | 0.0175869 | USD/block | Derived |
| L_net | 467.5653 | USD/block | Derived |

### 3.2 What this establishes

SCCR-A measures whether realized miner fees exceed the allocated **annual** node operating cost distributed across all blocks. It is an average operating-cost allocation per block, not a marginal storage cost measurement.

---

## 4. What Was Verified Through Implementation and Testing

### 4.1 Cross-implementation test

All three independent implementations were executed against the same frozen 155-block capture (`research/reproduce/input/fee_history_capture.json`, heights 967138–967292):

| Implementation | Avg SCCR-A | Blocks | Below 1× | Min | Max |
|---------------|------------|--------|----------|-----|-----|
| JavaScript (`storage-ratio.js`) | 2.896450 | 155 | 17 | 0.590356 | 12.947532 |
| Python (`reproduce_sccr.py`) | 2.896450 | 155 | 17 | 0.590356 | 12.947532 |
| C (`reproduce_sccr.c`) | 2.896450 | 155 | 17 | 0.590356 | 12.947532 |

Max per-block difference (JS vs Python): 0.00000050

**Verdict:** All three implementations agree.

### 4.2 Fee provenance reconstruction

From the frozen capture:

- Blocks: 155
- Height range: 967,138 → 967,292
- Blocks with fee + price data: 155/155
- Average fee_USD per block: $1,354.28
- Min: $276.03, Max: $6,053.81
- SCCR-A = $1,354.28 ÷ $467.5653 = 2.896448 ≈ 2.8965

### 4.3 The $562.27 discrepancy (resolved)

The pre-v2.1.2 figure of $562.27/block was **not** an actual measured fee. It was derived as:

```
old_SCCR × old_L_net ≈ 0.1203 × 4,675.65 ≈ 562.27
```

The actual frozen-capture average fee is **$1,354.28/block**. The old SCCR (0.2896) used the same numerator ($1,354.28) divided by the inflated denominator ($4,675.65). The numerator never changed — only the denominator was corrected by removing the erroneous ×10 multiplier.

### 4.4 Datasets regenerated

| File | Before | After |
|------|--------|-------|
| `data/sccr.json` | spec 2.1.1, L_net=4675.65, SCCR=0.1300 | spec 2.1.3, L_net=467.57, SCCR=1.3004 (different sample: 142 blocks) |
| `data/sccr_latest.json` | spec 2.1.1, L_net=4675.65, SCCR=0.1203 | spec 2.1.3, L_net=467.57, SCCR=1.2025 (different sample: 149 blocks) |
| `data/sccr_sensitivity.json` | Formula `N×T×C/R_blocks`, mean=0.2896 | Formula `N×C/R_blocks`, mean=2.8965 |

Note: `data/sccr.json` and `data/sccr_latest.json` use different block samples (142 and 149 blocks, heights ~981xxx) than the frozen reproduction capture (155 blocks, heights 967138–967292). The frozen capture is used for cross-implementation verification.

### 4.5 What was fixed

| File | Fix |
|------|-----|
| `research/model-spec.json` | Version 2.1.1→2.1.3; L formula `cb*B_block*T`→`cb*B_block`; L_net value 4675.653→467.5653; L_insc formula `cb_insc*I_bytes*T`→`cb_insc*I_bytes`; SCCR renamed to SCCR-A |
| `tools/research/storage-ratio.js` | Removed `years` parameter from active `computeRatio`; added `computeRatioLegacy` for backward compatibility; updated report text |
| `tools/research/sccr_live.py` | Removed `× T` from `l_net` calculation |
| `tools/research/reproduce.py` | Removed `× T` from `l_net` calculation |
| `research/reproduce/reproduce_sccr.py` | Fixed L_net formula; restored output JSON writing |
| `research/reproduce/cross_check.sh` | Fixed to pass capture path to Python script |
| `data/sccr.json` | Regenerated: below_1x=17 (was incorrectly 0), spec_version=2.1.3 |
| `data/sccr_latest.json` | Regenerated: below_1x=17 (was incorrectly 0), spec_version=2.1.3 |
| `data/sccr_sensitivity.json` | Formula and distribution values corrected |
| `research/sccr-calculator.html` | Formula updated; T slider removed; renamed SCCR→SCCR-A |
| `research/sccr-sensitivity.html` | All tables, formulas, distributions regenerated |

---

## 5. What Remains an Economic Assumption

The following inputs and interpretations were **not** independently established by this audit. They remain model inputs subject to future challenge:

| Assumption | Value | Basis | Status |
|------------|-------|-------|--------|
| C (annual node operating cost) | $925/year | Component sum (166.67+600+157.68=924.35, rounded) | Estimate |
| N (reachable/listening nodes) | 26,586 | btcnodes crawl, 2026-09-16 | Measured floor; total node population unknown |
| B_block (representative block size) | 1,500,000 bytes | Approximation | Assumption |
| T (storage horizon) | 10 years | Assumption | Sensitivity only |
| mempool.space USD price | Variable | Third-party price source | External dependency |

### 5.1 What SCCR-A does NOT establish

SCCR-A above 1.0 means modeled fee revenue exceeds the allocated annual operating-cost benchmark. It does **NOT** demonstrate:

- That Bitcoin's long-term storage costs are sustainably funded
- That marginal storage costs are covered by fees
- That total network infrastructure expenditure is covered
- That fees cover incremental historical retention costs
- Long-term economic sustainability of the network

### 5.2 SCCR-S status

SCCR-S (storage economics coverage) is **reserved for future work**. It would require measured storage-specific costs, hardware retention data, and node-population evidence beyond what is currently available. No SCCR-S results should be fabricated or implied from this correction.

### 5.3 Distribution interpretation

An average SCCR-A of 2.90 while 17 of 155 individual blocks fall below 1.0 is scientifically important. The distribution should not be lost in the headline number. Individual blocks with low fee volume may fall below the threshold even when the average exceeds it.

---

## 6. Release Identity

| Element | Value |
|---------|-------|
| Repository | `prateekposwal/block-space-economics` |
| Branch | `fix/sccr-dimensional-error` |
| Merge commit | `b336eb68` |
| Release tag | `sccr-v2.1.3` |
| Model spec version | 2.1.3 |
| SCCR-A value | 2.8965 |
| L_net | 467.5653 USD/block |
| Fee sample | 155 blocks, heights 967138–967292 |
| Average fee | $1,354.28/block |

### 6.1 Historical preservation

The previous SCCR result of approximately 0.29 (published August–September 2026) was affected by this dimensional error. All historical SCCR values published before v2.1.2 should be read with this correction in mind. The old values are preserved in git history and should not be silently altered or concealed.

---

## 7. Verification Reproduction Steps

To independently reproduce this audit's findings:

```bash
# 1. Clone the repository at tag sccr-v2.1.3
git clone https://github.com/prateekposwal/block-space-economics.git
cd block-space-economics
git checkout sccr-v2.1.3

# 2. Verify model specification
python3 -c "import json; spec=json.load(open('research/model-spec.json')); print(spec['version'])"

# 3. Run cross-implementation check
bash research/reproduce/cross_check.sh

# 4. Verify fee provenance from frozen capture
python3 -c "
import json
with open('research/reproduce/input/fee_history_capture.json') as f:
    capture = json.load(f)
fee_usds = [(e['avgFees']/1e8)*e['USD'] for e in capture if e.get('avgFees') and e.get('USD')]
print(f'Blocks: {len(capture)}')
print(f'Avg fee_USD/block: \${sum(fee_usds)/len(fee_usds):.2f}')
print(f'SCCR-A: {(sum(fee_usds)/len(fee_usds))/467.5653:.6f}')
"
```

Expected results:
- Cross-check: All three implementations agree at SCCR-A = 2.896450
- Fee provenance: Average fee_USD/block ≈ $1,354.28
- SCCR-A = $1,354.28 / $467.5653 ≈ 2.8965

---

## 8. Known Limitations

1. **N is a lower bound** — Non-listening, private, and Tor-hidden validating nodes are excluded. True network-wide cost is higher; SCCR-A is therefore an upper bound on fee coverage.
2. **N is stale** — Last measured 2026-09-16. New measurements may change the result.
3. **C is an estimate** — Annual node operating cost of $925/year is a component-sum estimate, not a measured bill.
4. **B_block is an approximation** — 1.5 MB representative block size; actual historical block sizes vary.
5. **Price source external** — USD conversion uses mempool.space; timestamps and exchange rates may not perfectly align with block times.
6. **SCCR-A is not SCCR-S** — This correction does not address storage economics, marginal costs, or long-term sustainability.

---

## 9. Sign-off

This record was produced as part of the independent multi-specialist audit of SCCR v2.1.3. It distinguishes mathematical derivation, implementation verification, and economic assumption to ensure future researchers can build on this correction without conflating verified code with validated economics.

**Status:** Complete — SCCR v2.1.3 closed as a release milestone.
**Next milestone:** BitcoinSahi Research Standard v1.0 (Priority 2 and 3).
