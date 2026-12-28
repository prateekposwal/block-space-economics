# Fees Fund Three of the Ten Modelled Years — Superseded

**BSAHI — interpretation note**
*Produced: 2026-09-23 · Superseded/revised: 2026-12-29*

> **⚠️ Superseded — the title claim was an artifact of a formula error.**
> This note was written under model-spec v2.1.1, whose SCCR denominator
> multiplied the annual node cost by an erroneous ×T=10 horizon factor.
> Under the corrected metric, **SCCR-A (model-spec v2.1.3)**, fees do not
> fund "three of ten modelled years": on this note's own dated fee bases
> they cover roughly **303% of the annual allocated node cost** (30-day
> mean basis) — an upper bound at the measured reachable-node floor.
> The revised measurement is in the working paper v2.3.0
> (`research/working-paper.md` §5–§6.6; frozen-capture SCCR-A = 2.8965);
> the audit is `research/audits/SCCR-v2.1.3-AUDIT.md`. The original
> numbers are preserved below only as the dated record, labeled as such.

## What the corrected ratio does and does not say

SCCR-A compares block fees with the **annual allocated** operating cost of
the validating-node network attributable to one average block:

```
SCCR-A = fees / L_net        L_net = C × N / R_blocks = $467.57/block
```

with `C` = $925/yr per node, `N` = 26,586 measured reachable validating
nodes (a floor — non-listening nodes are unobservable), and
`R_blocks` = 52,596 blocks/yr. There is **no T in the denominator**: C is
already an annual cost, and allocating it across the year's blocks is the
steady-state coverage comparison. Multiplying by T=10, as the superseded
formula did, charges every block with ten years of node cost while every
other block is charged the same ten years — each node-year counted ten
times over.

On this note's original dated bases (arithmetic rescaling of its published
readings by the exact ×10 correction; not new measurements):

| basis (dated) | fees/block | vs annual allocated cost $467.57 | superseded v2.1.1 reading |
|---|---:|---:|---:|
| 30-day mean, 2026-09-23 | ~$1,417 | **~303%** | 30.3% of the ×T denominator |
| SCCR window, 137 blocks, 2026-09-23 | ~$2,014 | **~431%** | 0.4307 |
| Frozen capture, working paper v2.3.0 | $1,354.28 avg | **289.65% (SCCR-A = 2.8965)** | 0.2896 |

The canonical citable figure is the last row. The first two rows exist so
readers of the original note can see exactly what changed and what did
not: the fee data never changed — only the denominator's dimension.

## The trap this note spotted — and then fell into

The original note already noticed that its 1-year row (303.0%) and 10-year
row (30.3%) were "the same cost at different horizons," differing by
exactly T, and warned against reading them as "opex covered, permanence
not." That warning was correct. What it missed is that the 10-year row was
not merely a different horizon on the same fact — as a *coverage
denominator* it double-counts node-years shared across all blocks, so the
"three of ten years" headline built on it does not survive. The horizon
illusion the note named in its table was also present in its title.

## What still holds, and what does not

**Does not hold:** "fees fund roughly the first 3 of the 10 modelled years
and the remainder is carried by whoever runs a node," and the "uncovered
~70%" framing. At the measured reachable-node floor, aggregate fees more
than cover the annual allocated cost on every dated basis above.

**Still holds, and matters more now:**

- **Aggregate coverage is not compensation.** Fees are paid to miners;
  validating-node operators bear the operating cost and receive none of
  the fee. SCCR-A above 1× says the fee *total* exceeds the allocated
  cost *total* — it does not say node operators are paid.
- **The ratio is an upper bound.** N = 26,586 is a measured floor; every
  uncounted non-listening node lowers SCCR-A (inverse-linear in N and in
  C). On the frozen capture, average coverage falls to 1× only above
  N ≈ 77,000 or C ≈ $2,679/yr — break-even arithmetic, not a measurement
  of either (working paper §5.4).
- **The fee window matters and must be named.** The table above keeps
  each basis separate for exactly the reason the original note gave.
- **This is time-varying, not a constant.** SCCR-A is driven by the fee
  market, which moves.

The original table's security/production row ($198,549/block) is not
restated here: it was not re-verified in this revision and should not be
quoted from this note.

## Data

- `research/working-paper.md` v2.3.0 — revised measurement, §5–§6.6.
- `research/audits/SCCR-v2.1.3-AUDIT.md` — the ×T correction audit.
- `research/model-spec.json` v2.1.3 — canonical quantities (L_net = $467.57).
- `research/reproduce/README.md` — frozen capture, SCCR-A = 2.8965.
