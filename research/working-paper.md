# Storage Cost Internalization in Bitcoin's Fee Market

<!-- seo-title: Storage Cost Internalization in Bitcoin's Fee Market -->

**The Bitcoin Block Space Problem** — BSAHI Working Paper v2.3.0 (model-spec.json v2.1.3)
*Prepared by Prateek Poswal (Independent Researcher) within the Bitcoin Sahi Research Council program · ORCID: 0009-0005-2139-1877 · Revised 2026-12-29 (first version 2026-08-03)*

*This work is licensed under a Creative Commons Attribution 4.0 International License (CC BY 4.0). To view a copy, visit https://creativecommons.org/licenses/by/4.0/.*

> **Revision notice (2026-12-29) — v2.3.0 supersedes v2.2.0 and reverses its headline.**
> v2.2.0 was written under model-spec v2.1.1, whose SCCR formula contained a
> dimensional error: an erroneous ×T=10 time-horizon multiplier inflated the
> modeled cost denominator 10× and deflated every SCCR value by the same factor.
> This revision is written under **model-spec v2.1.3**: the corrected metric,
> **SCCR-A**, compares block fees with the **annual allocated** node cost
> (no ×T). On the frozen 155-block capture SCCR-A reads **2.8965**, where the
> superseded formula read 0.2896. The earlier claim that fees cover only
> ~22–35% of modeled storage cost is **retracted**; at the measured reachable
> node count, fees cover roughly **290% of the annual allocated cost** — an
> upper bound, fragile to the true node count and node cost (§5.4). The
> correction and version history are documented in §6.6 and
> `research/audits/SCCR-v2.1.3-AUDIT.md`. Numbers from v2.2.0 and earlier are
> preserved only where explicitly labeled as the superseded record and are
> **not comparable** to SCCR-A.

---

## Abstract

Bitcoin has a market price for block space, but no explicit market price for long-lived resource consumption. This paper measures one of those resources — replicated storage — and asks how much of its modeled cost is covered by transaction fees. We define the **Storage Cost Coverage Ratio, annual-allocation form (SCCR-A)** — the ratio of transaction fees paid (USD/block) to the annual allocated operating cost of the validating-node network attributable to one average block (USD/block) — and measure it on a frozen fee-history capture.

**The corrected headline reverses the previous version of this paper.** Under model-spec v2.1.3, the annual allocated network cost is L_net = C×N/R_blocks = **$467.57/block** (C = $925/yr per node, N = 26,586 measured reachable validating nodes, R_blocks = 52,596 blocks/yr). On the frozen 155-block capture (heights 967,138–967,292; reproduce kit verified 2026-12-27), average fees of $1,354.28/block give **SCCR-A = 2.8965** (min 0.590356, max 12.947532; **17/155 blocks, 11.0%, below 1×**). That is: at the measured reachable node count, fees cover roughly **290% of the annual allocated node cost** — not the ~29% reported under the superseded v2.1.1 formula, which multiplied the annual cost by an erroneous ×T=10 horizon factor (§6.6).

**This is an upper bound, and it is fragile.** N = 26,586 is a measured *floor*: non-listening/private validating nodes are not remotely observable, and every uncounted node lowers the ratio (SCCR-A is exactly inverse-linear in N and in C). On the frozen capture's fee level, the average crosses 1× only if the true validating population exceeds roughly **77,000 nodes** (about 2.9× the measured floor) or the true annual node cost exceeds roughly **$2,679/yr** (about 2.9× the modeled $925) — arithmetic break-evens derived from the frozen capture, not measurements of N or C. Whether the true population or cost is anywhere near those break-evens is **not established by this paper**; the sensitivity grid regenerated under v2.1.3 (2026-12-29, §5.3) falls below 1× in only 2 of 9 N×C combinations — both at N=100,000 — while a Monte Carlo under v2.1.3 remains pending. The honest claim is therefore narrower than either version's first reading: *fees more than cover the annual allocated cost at the measured reachable-node floor, by a factor that unobservable nodes and node-cost error could erode or erase.*

We document two successive dimensional corrections transparently (§6), reconcile the block-average and marginal-inscription cost attributions (a 164× denominator gap, §4.2), and state results to the precision the evidence licenses: **external reproduction is pending (D5)**. The framework is reproducible, falsifiable research; its first headline did not survive its own audit, and this revision says so.

**Hypothesis (unchanged):** Bitcoin's fee market efficiently allocates scarce block space, but may not fully internalize every long-lived resource cost created by confirmed transactions. The corrected measurement does **not** confirm partial internalization for the storage leg at the measured node floor; whether it holds at the true (unobservable) node population remains open.

**Final numbers at a glance** (model-spec v2.1.3; derivation §4–§5, fragility §5.3–§5.4, falsifiers §7.1):

| Quantity | Value |
|---|---|
| **SCCR-A, frozen capture** (155 blocks, heights 967,138–967,292) | **2.8965** avg · min 0.590356 · max 12.947532 · **17/155 (11.0%) below 1×** (`research/reproduce/README.md`) |
| Annual allocated network cost, L_net = C×N/R_blocks | **$467.57/block** (C=$925/yr, N=26,586, R_blocks=52,596; `research/model-spec.json`) |
| Average fee, frozen capture | $1,354.28/block (`research/audits/SCCR-v2.1.3-AUDIT.md` §4.2) |
| Break-evens at frozen fee level (derived arithmetic) | average crosses 1× at N ≈ 77,000 nodes or C ≈ $2,679/yr |
| Superseded v2.1.1 reading, same capture | 0.2896 (erroneous ×T=10; retracted, §6.6) |
| Sensitivity grid under v2.1.3 (regenerated 2026-12-29) | N×C 9-cell grid span **0.4749–14.2459**, median 2.8965, **2/9 below 1×** (both N=100,000); Monte Carlo still pending (§5.3) |
| External reproduction | **PENDING (D5)** — independent runs requested |

---

## 1. Introduction: Congestion Pricing vs. Permanence Cost

The one-sentence frame (full treatment in `problem_statement.md`):

> **Bitcoin's fee market prices competition for inclusion in the next block, but it does not explicitly price the long-term resource costs of permanently recorded blockchain data.**

The fee market solves a short-term optimization problem extremely well: during congestion, higher fees win block space. This is **congestion pricing**, with a horizon of roughly one block (~10 min). Storage cost is structurally different:

- **One-time payment** (the fee, USD/block) vs. **recurring cost** (long-term replicated storage across the network, USD/(node·yr))
- **Payer chooses** to pay vs. **node operators bear** the cost involuntarily
- **~10-min horizon** (next block) vs. **indefinite horizon** (data persists in blockchain history)

**Scope:** this paper measures the **storage leg** of a broader resource-pricing question. Bandwidth, validation, and UTXO-maintenance legs are future work (see §7).

**Where storage sits — the Bitcoin Resource Map (Figure 1).** One picture of
the whole framework before the model starts, so the reader can place the storage
leg (and the five unmeasured legs) at a glance:

```
                        ┌───────────────────────────┐
                        │    BITCOIN FEE MARKET     │
                        │  one price · sat/vbyte ·  │
                        │      next block only      │
                        └─────────────┬─────────────┘
                                      │
                   ┌──────────────────┴────────────────┐
                   │                                   │
      ┌────────────▼────────────┐      ┌───────────────▼───────────────┐
      │     DIRECTLY PRICED     │      │      INDIRECTLY MEASURED      │
      │   (the market clears)   │      │    (measured, not priced)     │
      └────────────┬────────────┘      └───────────────┬───────────────┘
                   │                                   │
                   ▼                                   ▼
      ┌─────────────────────────┐     ┌────────────────┬────────────────┐
      │       BLOCK SPACE       │     │    STORAGE (SCCR) — MEASURED    │
      │congestion · the one good│     │ 2.90 @ 26.6K floor · 11% <1x  │
      │  the fee market prices  │     │ ──────────────────────────────  │
      │    (~10-min horizon)    │     │      UTXO (UCIR) — FUTURE       │
      │                         │     │   VALIDATION (VCIR) — FUTURE    │
      └─────────────────────────┘     │      RELAY (RCIR) — FUTURE      │
                                      │    BANDWIDTH (BCIR) — FUTURE    │
                                      └─────────────────────────────────┘
```

*Figure 1 — The Bitcoin Resource Map. The fee market **directly prices** one
good — block space (congestion, ~10-min horizon). Every other long-lived
resource is **indirectly measured** against that price: storage is the first
measured leg (SCCR, this paper); UTXO state, validation, relay, and bandwidth
are named **research hypotheses, not results** — none measured yet. The
Directly-Priced / Indirectly-Measured split is the framework's visual anchor.
(SVG version for the site: `research/resource-map.svg`; ASCII asset:
`research/resource-map.txt`.)*

**Why storage? It is not the "most important" resource — it is simply the first measurable one.** The program's discipline is: take the resource with a reproducible cost estimate and a live fee attribution, measure it, and leave the rest to the roadmap (RIR family, §7 and `roadmap.md` Phase II). Storage qualified first because its cost leg (`C`, `N`) and its fee leg (block fees, USD) are both estimable from primary sources. Every other resource is a named research hypothesis, not a measured result.

**Storage ≠ state.** SCCR measures the cost of replicated **history** — the permanent record of confirmed blocks retained by full nodes. It does *not* measure the **UTXO set**, the live ledger state every node maintains in RAM and index structures. State permanence is a separate resource with its own accounting leg (UCIR, §7 / `roadmap.md` Phase II); this paper's storage leg must not be read as a state-cost measurement.

**1× is a descriptive calibration point, not a normative target.** Stated at the outset so no reader mistakes the paper for a claim that fees *should* cover 100% of modeled storage cost. The paper measures whether they do; it prescribes nothing. The thresholds in §5.4 are reference points on that measurement, not policy targets.

## 2. What We're NOT Saying

- ❌ Not proposing a fix
- ❌ Not claiming the externality is economically significant at current volumes (it may not be)
- ❌ Not claiming the SegWit discount was a mistake (it solved transaction malleability)
- ❌ **Not arguing that Bitcoin is 'broken'** — the fee market solves block-space allocation well; whether it internalizes long-lived resource costs is an empirical question
- ❌ **Not claiming fees *should* cover 100% of storage cost** — the 1× threshold is a descriptive calibration point, not a normative target (§1, §5.4)
- ✅ Just framing the question clearly and measurably

## 3. The SegWit Pricing Structure

SegWit (BIP 141, activated August 2017) introduced block weight: witness data counts **1 weight unit (WU) per byte**, non-witness data **4 WU per byte**. This **4:1 (dimensionless) discount** reduces the marginal block-space cost of witness-resident data relative to non-witness data. Years later, inscription protocols (Ordinals, BRC-20, Runes) took advantage of that pricing structure.

Two precise caveats (full treatment in `bip141_analysis.md`):
1. The discount applies to **all** witness data — SegWit financial transactions benefit identically. The "accident" is that it also subsidizes data-bearing constructions, not that SegWit was designed for them.
2. Whether the discount appropriately reflects the long-term resource costs of the data it makes cheaper is **part of the research question**, not a foregone conclusion.

## 4. The Model

### 4.1 Canonical specification

All quantities, units, and formulas live in **`research/model-spec.json` (v2.1.3)** — a single canonical source that every script imports. No script redefines a model constant.

| Quantity | Symbol | Units | Value | Source |
|---|---|---|---|---|
| Annual node cost | C | USD/yr | 925 | component sum (166.67+600+157.68=924.35) rounded (`research/model-spec.json`) |
| Replication factor | N | nodes | 26,586 | **Measured reachable validating-node count (btcnodes crawl, 2026-09-16) — a floor.** Non-listening/private nodes are unobservable, so the true validating set is larger and the true SCCR-A lower. The earlier 32,000 was an address-manager *address* sample, never a node count (§5.4) |
| Storage horizon | T | yr | 10 | assumption (archival retention); **does not enter SCCR-A** — retained for sensitivity/historical reference only |
| Average block size | B_block | bytes | 1,500,000 | approximation (model-spec) |
| Blocks per year | R_blocks | blocks/yr | 52,596 | 365.25 × 24 × 6 |
| Total block bytes/yr | B_all_yr | bytes/yr | 7.8894e10 | B_block × R_blocks |
| **Cost per byte** | **cb** | USD/byte | **1.17246e-8** | C / B_all_yr — the "per year" in C and B_all_yr cancels |
| Annual allocated cost/node/block | L | USD/block | 0.0175869 | cb × B_block |
| Annual allocated network cost/block | L_net | USD/block | **467.57** | L × N = C×N/R_blocks |
| **Storage Cost Coverage Ratio (annual)** | **SCCR-A** | dimensionless | **2.8965** (frozen 155-block capture) | fee_USD / L_net |

```
                    Fees Paid (USD / block)
   SCCR-A  =  ─────────────────────────────────────────────
            Annual Allocated Node Cost (USD / block)
            = L_net = C × N / R_blocks
```

**What "annual allocated" means.** C is the cost of running one node for one year — a year in which the node stores the whole chain, old and new blocks alike. Allocating that annual cost across the year's blocks (C/R_blocks per node per block) and scaling by N gives the network's annual operating-cost benchmark per block. In steady state this is the same comparison as total annual fees vs. total annual node operating cost. Multiplying by a horizon T instead — as the superseded v2.1.1 formula did — charges each block with T years of node cost while every other block is charged the same T years, counting each node-year T times over. That was the dimensional error corrected in v2.1.3 (§6.6). SCCR-A is therefore an **average operating-cost allocation** benchmark, not a marginal storage-cost measurement and not a decade-liability coverage ratio.

**Design principle:** `cb` is **horizon-free** (C / annual bytes; units USD/byte), and `L = cb × B_block` is already the annual allocated cost — **T enters nowhere in SCCR-A**. Two successive corrections got here: v2.0.0 removed a duplicated T from `cb` (§6.1–6.3), and v2.1.3 removed the remaining single ×T from `L`, which still counted the annual cost ten times (§6.6).

**Explicit notation (hidden assumptions made visible).** The canonical quantities above bundle four assumptions that the model treats as scalars. Each is stated explicitly here so readers can see exactly what is and is not modeled; none changes the arithmetic of §5:

1. **C is a bundled cost, not pure storage.** `C = C_storage + C_bandwidth + C_misc` — the $925/yr annual node cost bundles the disk/SSD component, the bandwidth bill, and electricity/hardware depreciation (component sum 166.67 + 600 + 157.68; `utxo_cost_model.py`). The current model treats C as a single bundled scalar, so the headline ratio is strictly an **allocated operating-cost coverage ratio**, not a pure storage ratio. The bandwidth-vs-storage decomposition is a documented future refinement — exactly the RCIR and BCIR legs (§7 / `roadmap.md` Phase II/III).
2. **`cb` is time-dependent, not stationary.** The canonical `cb` is a point-in-time ratio `cb(t) = C(t) / B_year(t)` — the node's annual cost at time t divided by the network's byte production in that year. `B_year(t)` itself depends on block fullness: 95%-full blocks produce ~7.5×10¹⁰ bytes/yr vs ~5.5×10¹⁰ at 70%-full blocks, moving `cb` (and SCCR-A) even with C and N fixed. SCCR as measured is therefore a **point-in-time estimate over its capture window**, consistent with the paper's dated-snapshot discipline (§5.1); the live tracker accumulates the time series (§5.1).
3. **N is a heterogeneous vector, not a scalar.** The model writes `L_network = L·N`; the explicit forward notation is `L_network = Σᵢ Lᵢ`, where each node class i (archival full node, pruned node, exchange node, research/indexer node) carries different storage behavior and hence a different per-node annual cost Lᵢ. This is precisely the archival-vs-pruned measurement gap documented in the companion note (`research/archival-vs-pruned-note.md`): the addrman sample does not measure N at all (32K is a gossiped-*address* sample; the measured reachable-node count is 26,586), nor the retention distribution. SCCR-A as computed (at the reachable-node floor) is an upper bound on coverage; a measured pruned/archival split is Phase I follow-on.
4. **Storage ≠ state (UTXO).** SCCR prices replicated *history* — the permanent record of confirmed blocks — not the UTXO set, the live ledger *state* nodes maintain in RAM and index structures. State permanence is a separate resource with its own accounting leg (UCIR, §7 / `roadmap.md` Phase II). A reader must not read the storage leg as a state-cost measurement; the two resources have different cost drivers (bytes retained vs. live-set size).

### 4.2 The marginal-inscription attribution (secondary)

The inscription-externality branch uses a **marginal attribution**: `cb_insc = C_insc / (inscription bytes/yr) = 1.92573e-6` USD/byte (C_insc = $924.35, the unrounded component sum). This differs from `cb` by a factor of **164.4× (dimensionless)** — not an error, but two different denominators (all block bytes vs. inscription-only bytes). The paper headline uses the block-average `cb`; the marginal figure appears only in the inscription-externality analysis. The 16.4× (dimensionless) figure reported in earlier versions was this 164× (dimensionless) denominator gap **divided by** a 10× (dimensionless) horizon bug — see §6.

**Why average, not marginal?** `cb` is an *average* (accounting) attribution: total node cost divided by total bytes. The 164× (dimensionless) marginal branch (`cb_insc`) attributes the same cost to inscription bytes only — a *marginal* (optimization) view. Both are valid; they answer different questions. Average cost is the right tool for **accounting** — "what share of the network's modeled hosting bill does the fee market cover?" — which is this paper's question. Marginal cost is the right tool for **optimization** — "what does one more byte cost the network?" — which is the inscription-externality branch's question. The paper uses the average for its headline (accounting) and documents the marginal variant explicitly (the 164× marginal-inscription branch above), rather than burying the choice. A future marginal-attribution study would be a legitimate companion, not a correction.

## 5. Findings

### 5.1 The Storage Cost Coverage Ratio (SCCR-A)

Measured on the frozen fee-history capture in the reproduce kit (`research/reproduce/input/fee_history_capture.json`, 155 blocks, heights 967,138–967,292; three implementations verified agreeing 2026-12-27, `research/reproduce/README.md`). A live rolling reading also exists (build-time tokens: SCCR-A {{SCCR}}, {{SCCR_DATE}}, {{SCCR_BLOCKS}} blocks, N={{N}}, model-spec v{{SCCR_SPEC}}); the frozen capture is the citable reference because it does not move.

| Metric (frozen capture, model-spec v2.1.3) | Value |
|---|---|
| Blocks sampled | 155 |
| Average fee | $1,354.28/block |
| Annual allocated network cost L_net | $467.57/block |
| **Average SCCR-A** | **2.8965** |
| Min / Max | 0.590356 / 12.947532 |
| Blocks below 1× | **17/155 (11.0%)** |

**Interpretation.** At the measured reachable-node floor (N=26,586) and modeled node cost (C=$925/yr), average block fees cover roughly **290% of the annual allocated node operating cost** attributable to a block, and only about one block in nine falls below the 1× calibration point. This **reverses** the v2.2.0 finding (~22–35% coverage, most blocks below 1×), which rested on the erroneous ×T=10 denominator (§6.6). The earlier dated/live series (Aug–Sep readings under v2.1.1) are superseded as published; their means would rescale by exactly 10× at unchanged N and C, but their below-1× shares were computed against the wrong threshold and have **not** been recomputed here, so they are not restated as SCCR-A results.

**Why this is an upper bound, stated before any celebration.** N is a floor, not a count: non-listening/private validating nodes cannot be crawled, and each one bears cost the denominator omits (§5.4.1, §5.8). C is a bundled estimate, not a measured bill (§4.1, §7). SCCR-A is inverse-linear in both, so the 2.8965 figure is the most favorable reading the current inputs allow, at this capture's fee level. Fees are also fee-market-driven and time-varying: a quieter fee regime lowers the numerator directly. **Point-in-time discipline:** this is a dated capture measurement, not a stationary property of Bitcoin.

### 5.2 The inscription branch (marginal attribution)

At 100,000 inscriptions/month (~400 bytes each, in witness), the marginal branch of model-spec v2.1.3 gives:

| Metric | Value |
|---|---|
| Cost per byte (marginal) | 1.92573e-6 USD/byte |
| Annual allocated cost per inscription (per node) | $0.0007703 USD/inscription (`L_insc = cb_insc × I_bytes`, no ×T) |

**Correction note.** Earlier versions reported a "lifetime storage cost per inscription" of $0.00770 (the annual figure ×T=10) and derived decade-liability totals (~$9,240/yr of new liabilities, ~$924/yr amortized) from it. Those totals mixed per-node allocation with network-wide language and inherit the horizon error; they are **withdrawn** pending a re-derivation of the inscription branch's network scaling under v2.1.3. What survives is the per-node annual allocation above and the qualitative point: at current volumes the per-inscription allocated cost is a small fraction of a cent per node per year. The contribution of this paper is the reproducible ratio framework, not this magnitude.

### 5.3 Sensitivity (grid regenerated under v2.1.3, 2026-12-29)

The sensitivity grid published under v2.1.1 included T as a driver and anchored on the deflated baseline; it is **superseded**. The grid was regenerated under v2.1.3 on 2026-12-29 (`tools/research/sccr_sensitivity.py` → `data/sccr_sensitivity.json`; page: `/research/sccr-sensitivity`): T is dropped (it does not enter SCCR-A), leaving an N × C grid over the same ranges as before — N ∈ {10,000; 26,586; 100,000}, C ∈ {$500; $925; $1,500} — at the frozen capture's fee level. Results: baseline cell (N=26,586, C=$925) reproduces **2.8965** exactly; grid span **0.4749–14.2459**, median **2.8965**; **2 of 9 cells below 1×** (22.2%), both at N=100,000 (C=$925 → 0.7701; C=$1,500 → 0.4749), 7 of 9 at/above 1×. N is the dominant lever (10.0× across its range) over C (3.0×). The per-block distribution's bootstrap 95% CI for the mean, **2.564566–3.258589**, lies entirely above 1×. A Monte Carlo under v2.1.3 remains pending, so no joint-uncertainty share-below-1× is claimed. The exact scaling properties:

- SCCR-A is **exactly inverse-linear in N and in C**, and exactly linear in fee level (fee rate × BTC price). There are no other drivers in the headline formula; T and block size do not enter (block size cancels: `cb ∝ 1/B` while `L ∝ B` — a sign the model is size-agnostic, not that size is economically irrelevant).
- Consequently the result is **fragile in a specific, named way**: it stands or falls on the true validating population (unobservable above the 26,586 floor) and the true bundled node cost. §5.4 gives the arithmetic break-evens.
- BTC price and fee level are not independent shocks: bull markets tend to raise both, compounding the numerator; demand crashes lower both. Single-lever price tables are ceteris-paribus arithmetic, not forecasts.

No grid statistic or Monte Carlo share from the v2.1.1 runs should be quoted for SCCR-A; the regenerated grid above supersedes them.

### 5.4 The knife-edge, inverted: how wrong must N or C be?

Under v2.1.1 the knife-edge question was how *favorable* N had to be for coverage to reach 1×. The correction inverts it: at the frozen capture's fee level, how *unfavorable* must the unobservables be for average coverage to fall back to 1×? By inverse-linearity, exactly:

- **Node count:** average SCCR-A crosses 1× at **N ≈ 77,000** validating nodes (≈2.9× the measured reachable floor of 26,586). Below that population, average fees cover the annual allocated cost; above it, they do not.
- **Node cost:** equivalently, at N=26,586, average SCCR-A crosses 1× at **C ≈ $2,679/yr** (≈2.9× the modeled $925).

These are **break-even arithmetic on one capture**, not estimates: this paper does not measure the true population (it is unobservable above the floor, §5.8) and does not measure C from operator bills. Independent reachable-node estimates have spanned ~10K–100K, a range that straddles the break-even — which is precisely why the corrected headline must be stated as an upper bound with named fragility, not as "fees over-cover storage, case closed." The v2.1.1-era thresholds (inversion at N≈7.1K, "100% below 1×" breaking at N≈49.2K, Monte Carlo shares below 1×) are superseded with the formula that produced them.

**The node count is not directly observable — and our earlier framing of it was wrong.** We previously described `getnodeaddresses` returning 32,000 as a *lower bound on reachable nodes*. It is not. `getnodeaddresses 32000` returns addresses from the node's **address manager** — the set it has learned via **addr gossip** — and 32,000 was the *requested ceiling*, returned in full. It is therefore a lower bound on **gossiped addresses**: a set that includes stale and unreachable entries and whose size depends on the node's peer count and uptime. It is **not** a node count and **not** a bound on reachable nodes. Two quantities are reported separately: a **measured reachable-node count of 26,586** (btcnodes crawl, 2026-09-16) and the **address-manager sample** (≥32,000 gossiped addresses, 2026-08-02). The total population — including non-listening/private nodes — remains unobservable. See `/research/verification-population`.

**The defensible claim, restated:** *on the frozen capture, fees cover ~290% of the annual allocated node cost at the measured reachable-node floor (SCCR-A = 2.8965, 11.0% of blocks below 1×); this is an upper bound whose average survives unless the true validating population exceeds ~77,000 or true node cost exceeds ~$2,679/yr at that fee level — neither of which this paper can rule in or out.* (1× remains a descriptive calibration point, not a normative target — §1.)

### 5.4.1 Unpublicised nodes: why the baseline is conservative

N = 26,586 is a **measured reachable** count. Non-listening, private, and Tor-hidden validating nodes cannot be crawled or handshaked, so they cannot be audited with Grade B certainty — and they are therefore **excluded from the primary index**. But each of them still buys storage, draws power, and independently validates. Excluding them does not remove their cost; it removes it from our *numerator* of observability while leaving it in the network.

The direction is therefore unambiguous: excluding unpublicised nodes makes the reported annual allocated network cost (`L_net`) a **lower bound** and the reported `SCCR-A` an **upper bound**. The baseline is **conservative**.

*(Regenerated unpublicised-node curve, 2026-12-29: N=26,586 → 2.8965; 50,000 → 1.5401; 80,000 → 0.9626; 100,000 → 0.7701 — crossing 1× between 50,000 and 80,000, consistent with the ≈77,000 break-even. Full table: `/research/sccr-sensitivity`.)*

**Paper defense (for peer review):**

> "The baseline infrastructure size (N = 26586) is a strict empirical floor. Because non-listening, private and Tor-hidden validating nodes cannot be audited with Grade B certainty, they are excluded from the primary index. However, because every hidden node independently bears the replication and validation burden, their exclusion means the true annual allocated network cost (L_net) is higher — and the fee coverage (SCCR-A) lower — than reported. The baseline is therefore conservative."

No core state variable is changed: `model-spec.json` keeps N = 26,586, and the break-even population (§5.4) is published alongside it so a reader can see how far N must rise before the coverage claim fails. (Grid statistics under v2.1.3 are in §5.3.)
### 5.5 The Bandwidth Leg (v1 analytical bound)

*(Added 2026-08-04, G-06.)* The storage leg prices *stored* bytes; the
bandwidth leg prices the **marginal propagation** of those bytes: every full
node — pruned or archival — must download every byte of every block
(`pruning_externality_analysis.md`). Quantities live in `model-spec.json`
(`cost_per_gb` input; derived `bw_GB_yr`, `bw_cost_per_year_node`,
`bw_cost_per_year_net`, `bw_insc_incr_node`); the formula is
**B × replication × $/GB**:

| Quantity | Value | Meaning |
|---|---|---|
| `bw_GB_yr` = B_all_yr / 1e9 | **78.894 GB/yr** | full-chain bytes each node downloads |
| `cost_per_gb` (input) | **$0.05/GB** | retail bandwidth proxy (`pruning_externality_analysis.md`; AWS egress ~$0.09/GB, Hetzner ~$0.011/GB — mid-range) |
| `bw_cost_per_year_node` | **$3.94/yr per node** | marginal full-chain propagation, one node |
| `bw_cost_per_year_net` | **~$104.9K/yr** | × N=26,586 (measured floor) |
| `bw_insc_incr_node` | **$0.024/yr per node** | inscription-incremental share (480 MB/yr × $0.05/GB) — reconciles the earlier "~$0.02/yr" figure |

**Honest framing:** this is an **analytical bound, not a measurement.** Real
node bandwidth bills are overwhelmingly flat-rate (residential/colocation
unmetered), so $/GB is a *marginal economic proxy*, not a typical bill. The
bound's job is to bound the *marginal* propagation externality the storage leg
deliberately excludes (§7 limitation 5): the full-chain marginal cost is
**~$3.94/yr per node** (~$104.9K/yr network at 26,586 nodes), and the
inscription-incremental slice is **~$0.024/yr per node** — small in both
frames, in the same direction as the pruning analysis's verdict
(`pruning_externality_analysis.md`: $0.02–0.05/yr unavoidable per node).

### 5.6 The Validation Leg (v1 order-of-magnitude survey)

*(Added 2026-08-04, G-06; full survey: `research/validation-cost.md`.)*
Validation is the CPU work every node pays for every block since genesis —
PoW-header check (trivial), block rules, and **signature verification**
(the dominant term) — and it is the only leg that is strictly unavoidable at
any replication scale (storage can be pruned; validation cannot be skipped).
The v1 bound, **order-of-magnitude only** (band ≈ 0.5×–5×):

| Term | Value |
|---|---|
| Blocks/yr (R_blocks) | 52,596 |
| Sig checks per block / throughput | ~3–10K sigs per block vs ~10–30K sigs/s (modern hw, libsecp256k1) |
| Validation CPU per block | **~0.1–1 s** (cross-checked by initial-sync delta: 6–24 h / ~1M blocks) |
| Validation CPU per node per year | **~1.5–15 h** |
| **Validation cost per node per year** | **~$0.5–$5** (central ≈ $1–2/yr at $0.10–0.50/CPU-h) |
| Network-wide (N = 26,586) | **~$13K–133K/yr** (derived: $0.5–$5 × 26,586) |

**Falsifiable claim (v1):** *validation cost per full node per year is
< $100 — bounded from above by the entire node budget C = $925/yr, central
estimate ~$1–2/yr.* Falsified by a measured benchmark showing ≥ ~200 h/yr
steady-state validation CPU, or a hardware census showing validation is a
*binding* provisioning constraint. Literature anchored on Tschorsch &
Scheuermann (2016, IEEE COMST), Delgado-Segura et al. (2018, UTXO analysis),
Bitcoin Core's `src/bench` suite; the architect-notes 3-paper fee list is
acknowledged as *not* modeling validation — the gap this leg opens.
**Verdict:** validation is cheap *per block*, so cheap per node; its network
total (~$13K–133K/yr) is ~2–3 orders of magnitude below the modeled
annual network node cost (N×C ≈ $24.6M/yr at the measured floor) — which is itself the finding, not an assertion.

### 5.7 The UTXO Leg (v1 measurement)

*(Added 2026-08-04, G-06.)* `getblockstats → utxo_size_inc` — the net byte
delta of the UTXO set after each block — was already captured by agent-06 but
**dropped at DB write** (no `block_stats` column). Fixed end-to-end: column
added to `tools/db/schema.sql`, wired through `tools/db/init.js`
(`insertBlockStats` + idempotent `ALTER TABLE` migration), live path in
`tools/data-engineering/spool-consumer.js` (every `btc_rpc` capture now
persists per-block rows), and a backfill (`tools/db/backfill-block-stats.js`)
populated the history from the spool + raw captures. Measured v1 result
(2026-08-04, `captured-data/bsahi.db`):

| Metric | Value |
|---|---|
| block_stats rows with utxo_size_inc | **165 unique heights** (backfill: 351 writes, 119 capture files) |
| Avg net UTXO-set delta per block | **~29.9 KB/block** (range incl. genesis's 117 B artifact) |
| Max height covered | 671,460 |
| Live path | verified (handler test: height→utxo_size_inc persisted) |

**Status:** the leg is now *measured* (the resource's size per block is in the
queryable DB, growing live). What remains is the *pricing* step — attributing a
$/byte/yr cost to the UTXO delta (the UTXO set is the index that makes
validation/script lookups fast; its cost surface is the next model step, and
it stays in §7 future work until then).

### 5.8 Population and observability

N is the single dominant input to this paper, and it **cannot be counted**. Rather than assert a number, we publish the views and their biases (full method: `/research/population-measurement`).

**Roles.** Miners (a few dozen pools) produce blocks and receive fees; validating nodes bear the storage and validation cost and receive nothing. `N` is the **validating** set; the two are never merged.

**Four quantities, never conflated.** (A) gossip-observed *addresses* — observed, grade C; (B) reachable *nodes* — observed, grade B; (C) non-listening/private nodes — **unobservable**, grade D; (D) total population — **not observable**. An address pool is not a node count: the ~241k "public nodes" figure widely quoted is an *address* population.

**Three independent views** (mechanism and grade):

| view | mechanism | size | grade |
|---|---|---|---|
| crawler | connect to reachable nodes | **26,586** nodes | B |
| DNS seeds | resolve the bootstrap seeds | **269** addresses | B |
| our addrman | `getnodeaddresses 0` | **34,633** addresses | C |

The three differ by an order of magnitude because they measure **different objects** — connectable nodes versus addresses, the latter accumulating stale, rotating and ephemeral entries. The disagreement *is* the uncertainty. (Note also that an exact `getnodeaddresses 0` returned more addresses than an earlier request ceiling of 32,000 had, which is why the ceiling figure was retired.)

**Partition of the observed reachable set.** By announced service bits, self-reported height versus tip, and host network:

| tier | nodes | share | grade |
|---|---:|---:|---|
| T1 serving + synced | 23,949 | 90.1% | B |
| T2 serving + lagging | 2,081 | 7.8% | B |
| T3 no service announced | 547 | 2.1% | B |
| T4 height unreported | 0 | 0.0% | C |

~64% of the reachable set resolves to no country because ~half are Tor/I2P.

**Direction of the error.** Non-listening nodes are excluded from the index. Because every one of them still bears the replication and validation burden, their exclusion makes the annual allocated network cost `L_net` a **lower bound** and SCCR-A an **upper bound** — the baseline is **conservative**. The break-even population (N ≈ 77,000 at the frozen fee level, §5.4) is published alongside the headline figure; the regenerated sensitivity grid (§5.3) crosses below 1× only at N=100,000.

**First-party instruments aimed at the unobservable set.** A listening node counts the peers that **dial in** (`inbound_census.py`). This is often read as direct evidence of non-listening nodes, but that over-reads it: a **listening** node can dial us too, so the inbound set is `{private diallers} ∪ {public diallers}` — an **upper bound** on private participation, not a count of non-listening nodes. Splitting the two would require dialling each peer back. What the inbound set *does* give for free is the peer's **service bits** (`NODE_NETWORK` vs `NODE_NETWORK_LIMITED`), which sample the replication factor of a population no crawler can reach. Sampling the address manager over time (`addrman_churn.py`) measures address **persistence**, turning "stale IP" from an assertion into a rate.

## 6. Internal Validation, Correction, and Reconciliation (v2.0.0; v2.1.3 in §6.6)

Internal validation has twice identified dimensional errors in the SCCR implementation, both involving the time-horizon term T. The first correction (v2.0.0, §6.1–6.5) removed a duplicated T and left the qualitative conclusion unchanged. The second (v2.1.3, §6.6) removed the remaining single ×T and **reversed** the headline. Both are documented here; neither is buried.

### 6.1 The bug

methodology.json v1.0.0 and `storage-ratio.js` applied the horizon `T` twice — once dividing the denominator of `costPerBytePerYear` (`C / (B_all_yr / T)`) and again in the lifetime-cost product (`bytes × cb × T`). This inflated modeled storage cost (USD/block) — and deflated the ratio (dimensionless) — by exactly **10×**.

**The error affected the magnitude of the reported ratio, not the logical structure of the model or the interpretation of the hypothesis.** The formula's shape (fee vs. replicated lifetime storage cost) was correct; the bug was a dimensional slip in one derived quantity (`cb`), not a conceptual change to what the ratio measures.

### 6.2 The fix

`cb` is defined horizon-free (`C / bytes-per-year`); `T` enters only through `L = cb × B × T`. This is the canonical v2.0.0 definition and is pinned in `research/model-spec.json`; no script may reintroduce `T` into `cb`.

### 6.3 Results

| Quantity | Before (v1.0.0 formula, N=60K) | After (v2.0.0, N=60K) |
|---|---|---|
| Cost per byte per year (USD/(byte·yr)) | 1.17247e-7 | **1.17247e-8** |
| Lifetime storage cost/node/block (USD/block) | $1.759 | **$0.176** |
| Network lifetime cost/block (USD/block) | $105,522 | **$10,552** |
| **Average SCCR (dimensionless)** | 0.0172 | **0.1719** |
| Blocks below 1× | 100% | **100% (unchanged)** |

**Why the conclusion survived the first correction (historical record; superseded by §6.6).** Although the correction increased the estimated SCCR by ~10× on a same-capture basis (0.0172 → 0.1719 (dimensionless) at the then-assumed N=60K) — and by ~11.5× across the as-reported headlines (v1.0.0 **0.0149** → v2.0.0 **0.1719**, a change that also spans different capture windows) — every sampled block still remained below the modeled full-cost threshold (1×) under the then-assumed node count (N=60K). At the provisional N=32K the average rose further to **~0.225 (22.5%)** on the 2026-08-02 live re-measure (168 blocks), with ~99% of sampled blocks still below the 1× threshold. The magnitude of the measurement moved by an order of magnitude; the *direction* of the finding did not.

*Note: the table above documents the first (v2.0.0) time-horizon correction at the then-assumed N=60K; all values in §6.3 are the superseded record, not SCCR-A results.*

*Historical note:* (A 2026-09-17 correction also removed the '32K node lower bound' claim — see §5.4.) A separate, subsequent change replaced the 60K assumption with the address-manager sample (N=32K, provisional), which moves the average to ~0.22–0.29 and the below-1× share to ~99–100% (§5.4). A third correction, 2026-09-17, removed the claim that 32K is a *node-count lower bound*: it is an address sample, and the measured reachable-node count is 26,586. All three are documented.*

### 6.4 Reconciliation

The two cost models (`storage-ratio.js` and `utxo_cost_model.py`) disagreed by 16.4× (dimensionless). This decomposed as **164× (dimensionless) denominator gap ÷ 10× (dimensionless) bug = 16.4× (dimensionless)**. The models measure different quantities (block-average vs. marginal-inscription attribution); the gap is documented, not erased. See `verification_appendix.md → Model Reconciliation (v2.0.0)`.

### 6.5 Reproducibility

Every quantity in this paper is regenerated from `research/model-spec.json` (v2.1.3) by three independent implementations (JS, Python, standalone C); no script redefines a model constant. On the frozen 155-block capture the three agree: avg SCCR-A **2.896450**, min 0.590356, max 12.947532, 17/155 below 1×, max per-block difference 5e-7 (verified 2026-12-27; `research/reproduce/README.md`). This is internal consistency. **External reproduction remains pending (D5)** — the paper's reproducibility claim will be stated, once external runs land, as *"Independently reproduced by external participants following the published reproduction protocol"* — not "externally verified." Earlier reproduction figures in this section's history (e.g. avg 0.2186 on a 171-block capture, 0.289645 on the frozen capture) were computed under superseded formulas and are retained in the audit record, not restated as results.

### 6.6 The v2.1.3 correction: the remaining ×T, and a reversed headline

**Bug.** Even after v2.0.0, the denominator was `L_net = cb × B_block × T × N` with T=10. But `cb = C / B_all_yr` has units USD/byte — the "per year" in C and in B_all_yr cancels — so `cb × B_block` is already one node's annual allocated cost for one block. Multiplying by T charged the annual operating cost ten times: L_net read $4,675.65/block instead of $467.57/block, and every SCCR value was deflated exactly 10×. The frozen capture read 0.2896; corrected, it reads **2.8965**. Full audit: `research/audits/SCCR-v2.1.3-AUDIT.md`.

**Why the first correction missed it.** §6.1–6.3 fixed T being applied *twice* and treated the remaining single T as the intended "lifetime" horizon. That framing conflated two different ratios: a one-time fee vs. a decade of node cost *for that block in isolation* (which double-counts node-years shared across all blocks) vs. fees vs. the annual allocated operating cost (the steady-state coverage question). SCCR-A is explicitly the second. A "decade coverage" number can still be formed by dividing SCCR-A by 10, but it answers the first, double-counting question and must not be presented as the coverage ratio.

**What it changed.** Not the magnitude only — the direction. v2.2.0's claims that fees cover ~22–35% of modeled storage cost, that ~94–100% of blocks fall below 1×, that joint-uncertainty draws fall below 1× ~99.9% of the time, and the companion "fees fund three of ten modelled years" framing are all **retracted** as artifacts of the ×T denominator. The corrected claim (§5.1, §5.4) is an upper bound of ~290% coverage at the measured node floor, fragile to the unobservable true population and to C. The framework, fee data, and node census were not the error; the denominator's dimension was. That the error survived one correction round is itself reported here as a limitation of the project's internal review, and is why external reproduction (D5) remains the submission gate.

## 7. Limitations and Future Work

**Limitations:**
1. **The node count is not directly observable above its floor.** 26,586 is the measured reachable validating count; non-listening/private nodes are invisible to remote scans, so SCCR-A = 2.8965 is an **upper bound**. At the frozen fee level the average falls to 1× only above N ≈ 77,000 (§5.4), but this paper cannot measure where in (or beyond) that range the true population sits. Independent reachable estimates spanning ~10K–100K straddle the break-even.
2. **Node costs are homogeneous — and bundled.** Hardware/bandwidth/electricity vary by geography and operator; the model treats them as one scalar C = $925/yr, an estimate, not a measured bill. Because C is bundled (C = C_storage + C_bandwidth + C_misc, §4.1), the headline is strictly an **allocated operating-cost coverage ratio**, not a pure-storage ratio. At the frozen fee level it falls to 1× only above C ≈ $2,679/yr (§5.4); whether true average node cost approaches that is unmeasured here.
3. **Annual allocation is a steady-state benchmark, not a permanence price.** SCCR-A asks whether fees cover the annual operating cost allocated to a block. It does not price indefinite retention, future cost trends, or discounting; a declining $/GB trend would lower any forward-looking liability, rising node costs would raise it. Claims about "funding permanence" require a different, explicitly intertemporal model — the withdrawn decade framing (§6.6) was not one.
4. **One capture, one fee regime.** The frozen 155-block capture is a dated snapshot; SCCR-A moves linearly with fee level and BTC price, which co-move (§5.3). Quieter fee regimes will read lower; this paper does not establish a stationary or regime-averaged value, and the v2.1.1-era live series has not been restated under v2.1.3.
5. **Bandwidth is included in the fixed node cost (C) yet marginal bandwidth-propagation cost is excluded from the storage leg.** This is the fixed-vs-marginal distinction, not a double count: C prices the node's *average* bandwidth bill; the excluded term is the *marginal* cost of propagating one more block to one more node, bounded analytically in §5.5 (~$3.94/yr per node at a $0.05/GB retail proxy — a bound, not a measured bill).
6. **Marginal vs. average attribution** changes the per-byte cost by 164× (dimensionless) — the choice is explicit and documented, not hidden (§4.2). The inscription branch's network-wide scaling is withdrawn pending re-derivation (§5.2).
7. **Monte Carlo pending.** The sensitivity grid was regenerated under v2.1.3 (2/9 cells below 1×, §5.3); the v2.1.1 Monte Carlo remains superseded and no joint-uncertainty interval for SCCR-A is claimed until it is regenerated.
8. **Internal review has missed this error class twice.** Two successive horizon errors (§6) survived internal correction rounds. Readers should weight that history: external reproduction (D5) is not a formality for this paper.
9. **Why storage at all?** The paper does not claim storage is Bitcoin's most important resource — **it is simply the first measurable one**. Bandwidth, validation, and UTXO now carry v1 bounds or measurements (§5.5–5.7); relay and indexer serving remain named-but-unmeasured research hypotheses (`roadmap.md` §4).

**Future work (the resource-pricing program):**
- **Monte Carlo regeneration under v2.1.3** (sensitivity grid regenerated 2026-12-29, §5.3; joint-uncertainty analysis still pending).
- **UTXO leg — v1 DONE (measurement):** `getblockstats → utxo_size_inc` persisted end-to-end (avg ~29.9 KB/block, §5.7). Remaining: $/byte pricing of the UTXO delta.
- **Bandwidth leg — v1 DONE (analytical bound):** $3.94/yr per node marginal full-chain propagation, ~$104.9K/yr network at N=26,586, inscription-incremental $0.024/yr/node — §5.5. Remaining: measured per-node bills.
- **Validation leg — v1 STARTED (OOM survey):** validation cost per node per year < $100 (central ~$1–2/yr), literature-anchored, falsifiable — §5.6. Remaining: a pinned Core benchmark and hardware census.
- **Node distribution:** expand `node_geo` for per-region cost distributions; any defensible measurement of the non-listening population directly moves the headline (§5.8).
- **v3.0 economic-dynamics program:** companion `future-directions-v3.md` (roadmap §8/§9); its model outputs predate v2.1.3 and require recomputation before citation (§10).

### 7.1 What would falsify this framework?

*(Added 2026-08-03, post-advisor review — see `docs/decisions/2026-08-02-publication-decisions.md`.)* A framework that cannot specify its own failure conditions is not a framework; it is a posture. We therefore state, in advance, the observations that would force us to retract or substantially revise the claims in this paper. They operate at two levels — the **measurement** (SCCR, this paper) and the **framework** (the RIR family and the "no single resource market" thesis; outline in `research/framework-paper-outline.md`).

**Two external outcomes — never conflated (added 2026-08-03, third-reviewer refinement).** An external party's run of the reproduction protocol can end in exactly two ways, and they are categorically different:

- **"Failed to reproduce"** — an independent party following the published protocol from a clean clone gets a materially different number: not the published avg SCCR-A 2.8965 on the frozen capture, or a per-block mismatch that cannot be reconciled. This is a **genuine falsification of the measurement**: the number is not trustworthy as stated, and the paper's headline falls until the discrepancy is reconciled. This is the only external-outcome class that blocks submission (falsifier 1 below; D5).
- **"Reproduced the number, disagrees with framing/assumptions"** — an independent party runs the protocol, confirms the arithmetic (avg SCCR-A 2.8965, 17/155 below 1×), but disputes a modeling choice: the C = $925/yr bundling, the annual-allocation definition, storage-as-the-first-resource priority, or whether an unpriced-but-avoidable cost is an externality at all. This is **NOT a falsification**. It is honest scientific disagreement about documented assumptions — the paper states these choices as assumptions (§7, items 1–9) and anticipates exactly this class of challenge. It is folded into future revisions the way the Liu et al. (2021) prior work was reconciled (§8.2): acknowledged, engaged, absorbed into the next version. The measurement stands.

The two outcomes must never be conflated. A framing disagreement is **feedback, not a failed reproduction**: it is recorded in the community-feedback triage (`research/community-review-plan.md` §4 → `research/community-feedback.md`) and addressed in the next revision, while the reproduced number stands. A failed reproduction is a claim about the number itself and is handled under falsifier 1. The assumption taxonomy that makes this routing mechanical — which assumptions are **Type C** (a chosen value: challenge = feedback) and which are **Type M** (a value that might be mismeasured: challenge = falsification candidate) — is stated in advance in §7.2.

**Falsifiers of the SCCR-A measurement:**

1. **Independent implementations cannot reproduce the ratio.** If an uninvolved party running the protocol on the frozen capture cannot reproduce SCCR-A ≈ 2.8965 (min 0.590356, max 12.947532, 17/155 below 1×), or the discrepancy cannot be reconciled, the measurement is not trustworthy and the headline falls. This is the D5 critical path. Given §6's history, this falsifier is live, not ceremonial.
2. **The unobservables are on the other side of break-even.** A defensible census or cost measurement showing the true validating population above ~77,000, or true average node cost above ~$2,679/yr (at comparable fee levels), would move average coverage below 1× and falsify the "fees cover annual allocated cost" reading — restoring a partial-internalization result on corrected arithmetic. This paper explicitly cannot rule this out.
3. **The fee regime does not persist.** If sustained fee levels well below the frozen capture's $1,354.28/block average are the norm rather than a snapshot, the capture-based headline overstates typical coverage; a regime-averaged SCCR-A at or below 1× would falsify generalizing from this capture.

**Falsifiers of the framework (the RIR family and the "no single resource market" thesis):**

4. **Resource-cost attribution is shown economically inappropriate.** If the planned attribute-pricing regression (companion `future-directions-v3.md` §2 Q2) shows the single fee price carries *no* persistence signal, then per-resource internalization ratios are category errors, not measurements — the RIR family premise fails even though SCCR-as-computed may stand.
5. **The pruned-vs-archival measurement shows the storage burden is avoidable at scale.** The annual-allocation denominator charges every counted node the full bundled C regardless of retention behavior. A measured pruning distribution showing most nodes avoid most of the burden (companion note `archival-vs-pruned-note.md`) would reframe SCCR as an upper bound on an avoidable cost — a genuine falsification of the externality reading, though not of the measurement.
6. **Measured response functions close the dynamic loop.** If node-entry/exit and fee-demand response functions (companion `future-directions-v3.md` §2 Q1) are measured and exhibit a stable fixed point, the open-equilibrium framing is falsified in whichever direction the fixed point lies relative to 1×.

We do not believe any of these falsifiers currently obtain; we list them so the reader can check, and so the framework is never mistaken for an unfalsifiable claim.

### 7.2 Assumption taxonomy --- deliberate choices (Type C) vs. empirical risks (Type M)

*(Added 2026-08-03, fourth-reviewer deliverable.)* §7.1 draws a categorical line
between two external outcomes --- a **failed reproduction** (the number is wrong)
and a **reproduced number with disagreed framing** (the number stands). That line
is only enforceable if the paper's own assumptions are pre-sorted into the same
two buckets **before** the challenge arrives --- not argued case-by-case under
time pressure when an external review lands. Every material assumption in this
paper therefore belongs to exactly one of two categories, stated here in advance:

**The crisp test.** A challenge is classified by what it does to the assumption's
current value, not by who makes it:

- **If a critic simply asserts a different value or a different modeling choice**
  (marginal attribution, a decade-liability definition, "validation matters more") --- there is no
  evidence the current value is wrong. That is **Type C territory: recorded as feedback** (community-feedback triage, `research/community-review-plan.md` §4),
  engaged in the next revision, and **the measurement stands**.
- **If the critic shows the current value or measurement is wrong** --- with
  evidence, a reproduction mismatch, or better data (a complete node census, a
  corrected fee capture, a measured cost decomposition) --- that is **Type M territory: a falsification candidate** under §7.1 falsifiers 1–3, and **the headline is at risk** until the discrepancy is reconciled.

**Type C --- "Assumption I chose" (deliberate modeling choice).** A selection
among defensible alternatives, made explicit and documented where it appears
(§7 items 1–9). Not falsifiable by asserting a different choice; a reviewer
preferring another selection records **feedback**, not falsification.
Reclassification to Type M requires showing the choice is internally inconsistent
with the paper's own stated method, or rests on an empirical premise that is wrong.

**Type M --- "Assumption that might be mismeasured" (empirical risk).** An
empirical quantity, measurement, or bound embedded in the model. Falsifiable: if
the measurement is wrong, the conclusion may shift. A critic who shows the
current value/measurement is wrong opens a **falsification candidate** --- handled
under §7.1 falsifiers 1–3; the headline falls until reconciled.

| # | Assumption | Type | Why it's that type | What would reclassify or falsify it |
|---|---|---|---|---|
| 1 | **Annual-allocation definition** (SCCR-A; T does not enter) | **C** | A definitional choice, made explicit in §4.1/§6.6 after the ×T error; a decade-liability ratio is a different quantity (SCCR-A/10 by construction) | Showing the allocation double-counts or omits a cost class on its own terms — that is an internal-consistency challenge, handled as falsification candidate, not feedback |
| 2 | Replication factor **N = 26,586** | **M** | A measured reachable-node count (a **floor** — non-listening nodes are unobservable, §5.4/§5.8); SCCR-A is inverse-linear in N, so the headline is an upper bound | A defensible census placing the true validating population materially above the floor — above ~77,000 at frozen fee levels it falsifies the coverage reading (falsifier 2) |
| 3 | **C bundling** (C = C_storage + C_bandwidth + C_misc) | **M (leaning --- the blurry case)** | The bundling is presented as a simplification (Type C-like), but it embeds an implicit empirical claim that the components are as measured --- and the component sum is bandwidth-dominated (600 + 166.67 + 157.68, §4.1), so the *storage* reading of the headline is fragile if the decomposition is wrong | A measured node-cost decomposition (operator surveys, hosting bills) showing the storage share is materially different, or a double-counted component --- reframes the headline from "allocated operating-cost coverage" (§4.1) and re-bands the ratio |
| 4 | Average block size **B_block = 1.5MB** | **M (narrow surface)** | An empirical quantity from the fee-history capture --- but §5.3 shows SCCR-A is invariant to B (B cancels), so a wrong value changes the per-byte presentation (cb), not the headline ratio | A material mis-statement of the capture (wrong byte basis in the fee history) propagating through cb(t); a data-quality flag, not headline-moving under the current spec |
| 5 | **"Fees paid" definition** (fee_USD = avgFees × USD/BTC; subsidy excluded, §4.1) | **M** | The numerator is a measurement from the live capture (mempool.space 24h block-fee history); the definition is explicit but the value is empirical | A reproduction mismatch on the fee side, a corrected capture, or evidence the conversion/attribution is wrong --- direct falsifier 1/3 territory: the number falls until reconciled |
| 6 | **Storage-first sequencing** | **C** | A program ordering, explicitly "the first measurable one," not "the most important" (§7 item 9) | Only evidence that storage is *not* reproducibly measurable (falsifier 1) touches it; asserting validation/UTXO is more important is feedback, not falsification |
| 7 | **Average-vs-marginal attribution** | **C** | A documented choice (the 164× denominator gap is disclosed; both branches reported, §4.2); average answers the accounting question, marginal the optimization question | Showing the marginal object is the only economically correct one for the externality claim --- the paper reports both, so this is engagement, not error |
| 8 | **Homogeneous node cost structure** | **C (with an empirical seam)** | The single-scalar structure is a deliberate simplification, documented (§7 item 2); heterogeneity is a refinement direction, not an error | The *value inside* the structure (C = $925/yr) is empirical --- a defensible regional refinement that moves the band is already named falsifier 2; the structural choice itself is not falsifiable by asserting heterogeneity |
| 9 | **No discounting / cost-trend term** | **C** | SCCR-A is a same-year allocation (fees vs. annual cost), so no intertemporal discounting arises inside it (§7 item 3); forward-looking permanence claims would need one and are not made | A corrected intertemporal model is a companion quantity, not a correction to SCCR-A; asserting one records feedback |

**The blurry case, named honestly.** Row 3 (C bundling) is the one assumption
that sits on the line. The *decision to bundle* is a choice (Type C); the *claim
that the bundle's components are as measured* is empirical (Type M). Because the
bandwidth leg (600) is the largest component, the storage-specific reading of the
headline depends on a decomposition that is currently *assumed*, not measured. We
therefore classify C bundling **leaning Type M** --- the safe default: an external
challenge to the decomposition gets the full falsification response, not the
feedback bucket.

**Why the taxonomy is stated in advance.** Every assumption-level critique this
paper receives will be routed by this table before it is answered: Type C
critiques are engaged as feedback in the next revision (the reproduced number
stands); Type M critiques are treated as falsification candidates until the
evidence is reconciled (§7.1 falsifiers 1–3). This is the mechanism that keeps
"reproduced the number, disagrees with framing" from silently becoming "the paper
might just be wrong" --- and keeps a genuine mismeasurement from being dismissed
as a mere framing disagreement. The plan-of-record mirror of this taxonomy lives
in `roadmap.md` §12.


## 8. Economics and Related Work

### 8.1 Is this an externality?

Following standard environmental-economics usage (Pigou, 1920; Coase, 1960), a **negative externality** arises when a transaction's cost is borne by parties who did not consent to the transaction. Applied to Bitcoin: an inscription's fee is paid by its creator; the recurring storage/operating cost is borne by node operators who neither created the transaction nor are directly compensated for it — fees are paid to miners, not to validating nodes, whatever the aggregate coverage ratio reads. In mechanism terms this is a **two-sided** structure — the payer (transaction creator) and the bearer (node operator) are different agents, and the fee is a one-time congestion payment while the cost recurs over the storage horizon. Two qualifications are stated honestly:

1. **Voluntary participation.** Node operators choose to run nodes (and may prune). The Pigouvian case is therefore weaker than for a physical externality (e.g. pollution) — the correct framing is an *unpriced but avoidable* cost, not an imposed one. Our problem statement's "arguments for no" (node operators choose; storage is cheap; pruned nodes avoid ~70–97% of the cost) are engaged directly in §5. **Voluntary participation weakens the welfare interpretation, but not the measurement** — the ratio still quantifies what the fee market covers of a real, recurring cost borne by the storage-bearing class, whatever the operator's freedom to exit.
2. **Measurement, not pricing.** This paper *measures* a ratio; it contains no price mechanism and proposes no policy. Note the corrected measurement finds no aggregate gap at the measured node floor (§5.1) — and even where coverage exceeds 1× in aggregate, the payment flows to miners while the cost sits with node operators, so aggregate coverage is not compensation. Whether any residual gap (at the true, unobservable N) constitutes a welfare-relevant externality is left to the reader and the literature.

### 8.2 Related work and novelty

- **Aronoff, Praizner, Sabouri (2026), arXiv:2604.17183** — *"A Model and Estimation of the Bitcoin Transaction Fee."* Structural VCG fee model; treats the mempool as a market for scarce block space; does not model storage externalities. Our fee-market framing builds on this.
- **Liu, Fang, Cheung, Cai, Huang (2021), arXiv:2103.05866** — *"An Incentive Mechanism for Sustainable Blockchain Storage."* Argues storage costs have "in general not been properly compensated by the users' transaction fees" and identifies two types of negative externalities, including an "insufficient fee issue." **This is the closest prior work** and we acknowledge it directly: our contribution is not the observation that fees may under-price storage (already argued in 2021), but a *measured, reproducible, Bitcoin-live-data quantification* (SCCR-A) with (i) a reconciliation of cost models, (ii) break-even bounds on the unobservable inputs, (iii) a documented correction history that reversed our own headline (§6.6), and (iv) a multi-resource framework for the broader class of long-lived resource costs (roadmap.md, RIR program). The corrected measurement does not confirm the 2021 under-compensation claim for the annual-allocation quantity at the measured node floor; it bounds where that claim could still hold (N above ~77,000 at frozen fee levels). **We do not claim the observation is novel; we claim the measurement is.**
- **Ethereum state-rent / gas-as-state-pricing literature** and **Sompolinsky–Zohar** (qualitative storage/bandwidth incentive analysis) are adjacent threads we build toward but do not model.

### 8.3 The efficient-markets objection (named rebuttal)

**Objection:** if block space is priced at the margin by a market that clears, then marginal cost is internalized by definition — the fee IS the price, so there is no externality to measure.

**Rebuttal:** this conflates two different horizons. The fee market prices *inclusion in the next block* — a static, congestion-clearing price with a ~10-min horizon. The storage cost the SCCR measures is a *recurring* cost over an indefinite horizon (the data persists in every full node's history). A market can clear for the short-horizon good (block space now) while not pricing the long-horizon good (permanent replicated storage). The paper's measurement question is precisely whether the one-time congestion price also covers the recurring annual allocated cost; §5 shows the empirical answer at the measured node floor (SCCR-A = 2.8965 on the frozen capture — coverage, not a gap, as an upper bound fragile to the unobservable population). The efficient-markets framing is therefore not contradicted — it is *scoped*: it describes the short-horizon market, and the paper measures the long-horizon quantity, whichever side of 1× it lands on.

**Designer-intent corroboration (primary sources).** The scoped reading is not a reinterpretation — it matches the system's own design intent. The whitepaper defines the fee solely as an incentive to create blocks: *"If the output value of a transaction is less than its input value, the difference is a transaction fee that is added to the incentive value of the block"* (§6), and storage is explicitly designed *around*, not priced: the 80-byte block-header estimate (*"80 bytes \* 6 \* 24 \* 365 = 4.2MB per year"*) is dismissed with *"storage should not be a problem"* (§7) — a claim about block headers kept in memory for SPV, not full-chain replication, which is precisely the storage this paper measures. When Satoshi later moved to protect disk space, he used quantity control, not price: the block-size threshold should be kept *"lower as a circuit breaker"*, explicitly to *"limit the amount of wasted disk space in that event"* (BitcoinTalk post 441, Sep 2010), and the cap was designed to be raised by a block-height trigger, *"if (blocknumber > 115000) maxblocksize = largerlimit"* (post 485, Oct 2010). The efficient-markets objection therefore fails on the designer's own terms: the single price was specified as an inclusion incentive; storage was handled — where it was handled at all — by quantity controls, never by price. The same intent is explicit for data-heavy applications: Satoshi directed them to separate chains that share the main chain's proof-of-work but nothing else — BitDNS users could use *"all the space you need without worrying about paying fees for expensive space in Bitcoin's chain"* (BitcoinTalk, “BitDNS and Generalizing Bitcoin,” Dec 2010) — block space was designed to be expensive, and unpriced data was routed around, never onto, the priced chain. (Full verification, exact sources, the apocryphal-quote flag, and a falsifiable-claims table derived from these primary texts: companion notes `research/satoshi-primary-source-note.md` and `research/whitepaper-patterns.md` (the 44-pattern “engineered asymmetry” lens); the "node equilibrium self-corrects" claim maps to roadmap Q1.)

### 8.4 Terminology

This paper's primary name for the metric is **Storage Cost Coverage Ratio, annual-allocation form (SCCR-A)**; bare "SCCR" in pre-v2.3.0 versions denotes the superseded ×T formula — a fee-to-modeled-cost comparison, *not* a coverage ratio in the insurance/solvency sense. The broader economics family generalizes it: **Cost Internalization Ratio** is the family name for "the share of a long-lived resource cost internalized by the one-time fee," of which SCCR (storage) is the first measured member (Metric #1 of the RIR family, §2 Q3 of `future-directions-v3.md`). We use SCCR-A throughout this revision; Cost Internalization Ratio appears here once to locate the family.

---

## 9. Conclusion

The fee market solves block-space allocation well — that is not in question. Whether it internalizes long-lived resource costs is an **open empirical question**, and this paper's corrected measurement narrows it without settling it. On the frozen 155-block capture, under model-spec v2.1.3, fees cover roughly **290% of the annual allocated node operating cost** at the measured reachable-node floor (SCCR-A = 2.8965; L_net = $467.57/block; N = 26,586; C = $925/yr; 11.0% of blocks below 1×). The previous version's opposite headline (~22–35% coverage) was an artifact of an erroneous ×T=10 denominator and is retracted (§6.6).

The corrected figure is an **upper bound with named fragility**, not a verdict in the other direction. The true validating population is unobservable above its floor and node cost is a bundled estimate; average coverage falls to 1× if the true population exceeds ~77,000 or true node cost exceeds ~$2,679/yr at the capture's fee level, and fee regimes move the numerator directly. The regenerated sensitivity grid falls below 1× only at N=100,000 (§5.3), a Monte Carlo under v2.1.3 is still pending, and **external reproduction is pending (D5)** — for a paper whose internal review missed the same error class twice, that gate matters more, not less.

What survives both corrections is the framework: a reproducible, falsifiable ratio with explicit break-evens, a documented correction history, and stated conditions (§7.1) under which its own headline falls. We invite the community to reproduce, challenge, and extend it. All quantities derive from `research/model-spec.json` (v2.1.3); no script redefines a model constant.

## 10. Future Directions (v3.0) — the agenda, in a companion

The paper's measurement question is answered in §5; its falsifiers are §7.1. The program's forward agenda — the v3.0 economic-dynamics questions and the cross-chain generalization — **deliberately lives outside this core paper** in the companion `research/future-directions-v3.md` (plan-of-record: `roadmap.md` §8/§9/§11).

**Status warning:** the companion's model outputs (scenario tables, price thresholds, historical-regime claims) were computed under the superseded v2.1.1 formula and baseline. They are **not restated here** and must be recomputed under v2.1.3 before citation; several qualitative conclusions (e.g. which levers can push coverage across 1×, and from which side) will change sign or starting point. The questions themselves — equilibrium dynamics, attribute pricing, the RIR family, price-only internalization, long-horizon scenarios, cross-chain methodology — remain the agenda.

**Open-question honesty.** Nothing in this agenda claims the fee market *will* internalize these costs, nor that it *should* — the claim is narrower: the question is well-posed, the drivers are identified, and each driver's lever on the ratio is measured or explicitly pending.

---

## References

1. Pigou, A. C. *The Economics of Welfare.* Macmillan, 1920.
2. Coase, R. H. "The Problem of Social Cost." *Journal of Law and Economics* 3 (1960): 1–44.
3. Aronoff, D., Praizner, J., Sabouri, S. "A Model and Estimation of the Bitcoin Transaction Fee." arXiv:2604.17183, 2026.
4. Liu, Y., Fang, Z., Cheung, M. H., Cai, W., Huang, J. "An Incentive Mechanism for Sustainable Blockchain Storage." arXiv:2103.05866, 2021.
5. BIP 141: Segregated Witness. Bitcoin Improvement Proposal, 2015–2017.
6. Sompolinsky, Y., Zohar, A. "Secure High-Rate Transaction Processing in Bitcoin." *FC 2015.*
7. Nakamoto, S. "Bitcoin: A Peer-to-Peer Electronic Cash System." 2008. https://bitcoin.org/bitcoin.pdf (§6 fee-as-incentive; §7 "storage should not be a problem").
8. Nakamoto, S. Emails to the Cryptography Mailing List, Oct–Nov 2008. Satoshi Nakamoto Institute archive: https://satoshi.nakamotoinstitute.org/emails/cryptography/ (esp. #2 bandwidth-in-dollars, #13 fees-as-inclusion-incentive).
9. Nakamoto, S. BitcoinTalk posts 188, 287, 441, 485 (2010). Satoshi Nakamoto Institute archive: https://satoshi.nakamotoinstitute.org/posts/ (post 188: "never more than 100K nodes" + node equilibrium; post 441: block-size threshold as "circuit breaker"; post 485: phased block-size increase).
