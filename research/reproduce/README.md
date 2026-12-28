# SCCR Reproduction Kit

**Storage Cost Coverage Ratio (SCCR)** — independent, multi-language reproduction
of the working paper's headline measurement (`research/working-paper.md` v2.2.0,
corrected under `research/model-spec.json` v2.1.3 — see the correction notice
in the working paper and `research/audits/SCCR-v2.1.3-AUDIT.md`).

## What is reproduced

    R_blocks = 365.25 × 24 × 6                    (blocks per year)
    cb       = C / (B_block × R_blocks)            (USD/byte — years cancel)
    L_node   = B_block × cb                        (annual allocated cost / node / block)
    L_net    = L_node × N                          (annual network cost / block, USD)
    SCCR-A_i = (avgFees_i / 1e8 × USD_i) / L_net   (dimensionless, per block)
    # T does not enter: multiplying by T=10 was the superseded v2.1.1 error.

All constants come from `research/model-spec.json` — **no script redefines a
model constant**.

## Three independent implementations (same formula, same data)

| # | Language | File | Input |
|---|----------|------|-------|
| 1 | **JavaScript** (canonical) | `tools/research/storage-ratio.js` | live capture from `captured-data/bsahi.db` |
| 2 | **Python** | `research/reproduce/reproduce_sccr.py` | frozen capture `input/fee_history_capture.json` |
| 3 | **C** (standalone, no deps) | `research/reproduce/reproduce_sccr.c` | frozen capture `input/fee_history_capture.json` |

## Input data file

`research/reproduce/input/fee_history_capture.json` — the **FROZEN** capture used
for all reference outputs in this kit. It is immutable by contract: nothing in
the pipeline writes to `research/reproduce/input/`. (The **live** rolling 24-hour
capture the SCCR dashboard reads is refreshed by GitHub Actions into
`captured-data/sccr-live/` — `.github/workflows/research-data.yml` →
`tools/generate_research_data.js --only sccr` — from
`mempool.space/api/v1/mining/blocks/fees/24h`; that path is refreshable by
design, this one is not.) Current frozen snapshot: **2026-09-16, 155 blocks,
heights 967,138 → 967,292; evaluated under model-spec v2.1.3.** Provenance (count, height range,
source, generated_at) lives in the sibling
`research/reproduce/input/fee_history_capture.meta.json` (the capture file
itself must stay a bare array — a wrapper object would break the C/JS/Python
consumers below). Each element:

    { "avgHeight": 967138, "timestamp": 1789485471, "avgFees": 5097865, "USD": 75892 }

- `avgFees` — total block fees (sats) at that height
- `USD` — BTC price (USD) at capture time

The element count is the count frozen at snapshot time (current: 155 elements,
contiguous heights 967138 → 967292). A quick sanity check (shape + parse,
content-agnostic):

    python3 -c "import json;d=json.load(open('research/reproduce/input/fee_history_capture.json'));print(len(d),all(set(e)=={'avgHeight','timestamp','avgFees','USD'} for e in d))"

## Data-freshness nuance (why the frozen input exists)

The SCCR live series reads a **rolling 24-hour window** — its block count
changes as old blocks roll off and new ones arrive, so the live number moves
with the fee market (the frozen capture reads SCCR-A 2.8965 under v2.1.3;
it read 0.2896 under the superseded v2.1.1 formula). The frozen input file
is the exact capture pinned as the kit's reference (dated snapshot), so
cross-language reproduction compares like-for-like against a stable, committed
baseline — it is NOT refreshed by the pipeline. The JS canonical implementation
supports an input override for comparing against the frozen file:

    SCCR_INPUT_FILE=research/reproduce/input/fee_history_capture.json \
      node tools/research/storage-ratio.js

Default behavior (live DB) is unchanged when the env var is absent.

## Run all three

```bash
bash research/reproduce/cross_check.sh
```

Prints each implementation's avg/min/max/below-1× and asserts per-block
agreement between JS, Python, and C (max |diff| < 1e-6). The script
auto-compiles the C implementation from source if the binary is absent
(the binary is gitignored and not shipped in clones).

## Reference outputs (2026-09-16 frozen snapshot, 155 blocks, model-spec v2.1.3)

| Metric | JS | Python | C |
|---|---|---|---|
| Blocks | 155 | 155 | 155 |
| Avg SCCR-A | 2.896450 | 2.896450 | 2.896450 |
| Min / Max | 0.590356 / 12.947532 | 0.590356 / 12.947532 | 0.590356 / 12.947532 |
| Below 1× | 11.0% (17/155) | 11.0% (17/155) | 11.0% (17/155) |
| L_net (USD/block) | 467.565 | 467.565 | 467.565 |

Note: the snapshot contains **17 blocks below 1×** (max SCCR-A 12.947532 — fees covering >1000% of the modeled annual storage cost). This is the honest dated band. The exact values change with the fee market; each new frozen snapshot is dated and re-pinned.

## External reproduction protocol (3 steps)

> **Who:** anyone *uninvolved* in the paper (Prateek's task to find one).
> **What they need:** exactly three things — (1) this directory's `input/`
> capture file, (2) the two reference outputs (this README's table + the
> canonical JS report at `reports/research/storage-ratio-YYYY-MM-DD.md`),
> (3) this 3-step protocol. They should NOT need the SQLite DB, the repo's
> tooling, or any Bitcoin-specific knowledge.

1. **Check the input** — confirm `input/fee_history_capture.json` has 155
   elements, each with `avgFees` and `USD`, and that heights are contiguous
   (967138 → 967292). (1 minute)
2. **Compute independently** — implement the formula in ANY language of their
   choice (or run the provided C/Python), reading ONLY the input file and the
   constants (C=925, N=26586, B_block=1500000; T is not used under v2.1.3). No consulting of
   the JS report or this repo's other code. (30 minutes)
3. **Compare against the reference outputs** — their avg SCCR-A must round to
   **2.8965**, min **0.5904**, max **12.9475**, 17/155 below 1× (11.0%). Report
   the per-block max deviation from the JS reference if they produce per-block
   values.

**Record the result** in `research/reproduce/external-reproduction.md` with:
date, reproducer (anonymous ok), language, their numbers, and any discrepancy.

---

*Bitcoin Sahi Research — Reproduction Kit for the Storage Cost Coverage Ratio
(SCCR-A, working-paper v2.2.0, model-spec v2.1.3), 2026-12-27.*

## Last verification (2026-12-27)

Ran `cross_check.sh`: **JS = Python = C**, 155/155 heights matched, max per-block difference **5e-7**, avg SCCR-A **2.896450** (min 0.590356, max 12.947532, 17/155 below 1×). Corrected for the v2.1.2 dimensional correction (removed erroneous ×T multiplier from L_net). Previous frozen-capture average was 0.289645 under the erroneous v2.1.1 methodology. Machine-readable record: `data/reproduction_verification.json`.

## Unpublicised-node sensitivity (baseline = strict floor)

Regenerated 2026-12-29 under model-spec v2.1.3 (annual allocation,
`L_net = N × C / R_blocks`, C=$925) on the frozen 2026-12-27 sample
(implied fee $1,354.28/block), matching `data/sccr_sensitivity.json`.
Series break: the previous table used the superseded v2.1.1 formula
(erroneous ×T=10 multiplier) on an older fee sample and is not comparable.

Baseline `N = 26,586` is **Grade B** (measured reachable). Unpublicised nodes are **Grade D** and excluded from the index; they are shown here as an explicit band. Excluding them makes `L_net` a lower bound and SCCR-A an upper bound — the baseline is **conservative**. SCCR-A falls as the assumed total N rises, crossing 1× between N=50,000 and N=80,000 on this fee sample.

| N | layer | L_net (USD/block) | SCCR-A | fee coverage | externality vs baseline |
|---:|---|---:|---:|---:|---:|
| 26,586 | B | $467.57 | 2.8965 | 289.6% | 1.00× |
| 32,000 | C | $562.78 | 2.4064 | 240.6% | 1.20× |
| 50,000 | D | $879.34 | 1.5401 | 154.0% | 1.88× |
| 80,000 | D | $1,406.95 | 0.9626 | 96.3% | 3.01× |
| 100,000 | D | $1,758.69 | 0.7701 | 77.0% | 3.76× |

> The baseline infrastructure size (N = 26586) is a strict empirical floor. Because non-listening, private and Tor-hidden validating nodes cannot be audited with Grade B certainty, they are excluded from the primary index. However, because every hidden node independently bears the replication and validation burden, their exclusion means the true network-wide storage externality (L_net) is higher — and the localized fee coverage (SCCR-A) lower — than reported. The baseline is therefore conservative.
