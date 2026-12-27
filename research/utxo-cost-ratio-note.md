

## Withdrawn (2026-12-27)

The interpretation that inscription content enters the UTXO set as user-data is **withdrawn**. 

**Correction**: Inscription data is witness data and does not become part of the UTXO set. The UTXO cost ratio that counts inscription content as UTXO state is no longer published.

**Old interpretation**: The fee market currently covers UTXO growth costs at ~2.9× on average across the observed window. 84% of blocks exceed 1× coverage.

**Corrected understanding**: Inscription bytes are witness data; they do not contribute to UTXO set growth. The UTXO cost ratio as previously published is withdrawn. Inscription storage cost is a separate resource (see L_insc in model-spec.json).

# UTXO Cost Internalization Ratio (UTXOCIR) — Research Note

**BSAHI — UTXO Leg Measurement**
*Produced: 2026-09-11*

---

## What is UTXOCIR?

The UTXO Cost Internalization Ratio asks: **does the fee market internalize the cost of UTXO set growth?**

```
UTXOCIR = fee_USD_per_block / (cb_insc × UTXO_bytes_per_block × N)
```

- **Numerator**: Fee contribution per block, computed from `fee_history_blocks.json` as `avgFees` (sats) × `USD` (BTC price) → fee_USD.
- **Denominator**: UTXO growth cost per block, computed from model-spec.json v2.1.1:
  - `cb_insc = 1.92573e-6 $/byte/year` (marginal inscription attribution)
  - `UTXO_bytes_per_block = I_BYTES × I_RATE × 12 / R_blocks = 400 × 100,000 × 12 / 52,596 ≈ 9,128 bytes/block`
  - `N = 26,586` nodes (measured reachable, a lower bound)

---

## Results

| Metric | Value |
|---|---|
| Blocks analyzed | 144 (2026-09-08 to 2026-09-09) |
| Avg UTXOCIR | **2.865** |
| Min UTXOCIR | 0.366 |
| Max UTXOCIR | 41.649 |
| Blocks above 1× | 121/144 (**84.0%**) |

**Interpretation**: The fee market currently covers UTXO growth costs at ~2.9× on average across the observed window. 84% of blocks exceed 1× coverage. This means that at current fee levels and inscription volumes, the fee market more than fully internalizes the marginal storage cost of inscription-created UTXOs.

This is consistent with the broader finding that at current fee levels (~5-50 sat/vB), the fee market is functioning as a congestion pricing mechanism that happens to far exceed the modeled marginal storage externality.

---

## Data limitations (honest)

1. **Fee data covers 2026 only** (`fee_history_blocks.json` contains blocks 966127–966270). No 2017 or historical fee data exists in the repository for comparison.
2. **Inscription-only UTXO growth**: The model uses inscription-specific UTXO growth (400 bytes × 100K/month). Total UTXO set growth includes non-inscription outputs (regular transactions, change outputs). The 29.9 KB/block figure referenced in the task specification does not appear in the repo's `utxo_cost_model.py`.
3. **cb_insc is the inscription marginal branch**, not the block-average branch (cb = 1.17246e-8). Using cb_insc attributes 164× more cost per byte than the block-average basis, reflecting the marginal attribution methodology.
4. **N = 26,586 is a lower bound** (measured reachable nodes; the total including non-listening nodes is unknown). Using a higher N would increase the denominator and lower UTXOCIR proportionally.

---

## Connection to the single thesis

> *"How much stress can Bitcoin absorb before the cost of participating, verifying, producing, or coordinating becomes meaningfully asymmetric?"*

UTXOCIR measures one dimension of this asymmetry: **the gap between what users pay in fees and what node operators pay to store UTXO state**. At current fee levels, the fee market over-covers this cost (~2.9×). The asymmetry risk emerges when fee levels drop (e.g., during low-activity periods) and UTXOCIR falls below 1× — meaning node operators bear the storage cost without compensation.

---

## Computation method

All numbers trace to existing repository data:
- **fee_USD**: `avgFees` × `USD` from `data/fee_history_blocks.json` (mempool.space API via GitHub Actions)
- **cb_insc**: model-spec.json v2.1.1 quantity, verified across three independent implementations
- **UTXO bytes**: model-spec.json v2.1.1 quantities: I_bytes=400, I_rate=100000, R_blocks=52596
- **N**: model-spec.json v2.1.1 (26,586 measured reachable nodes, a lower bound)

No external data was used. No new metrics were invented.

---

*Output: `data/utxo_cost_ratio.json`. Script: `tools/research/utxo_cost_ratio.py`.*
