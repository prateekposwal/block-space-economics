<!-- seo-title: Research Changelog — BSAHI -->

# Research Changelog

## 2026-12-29 — Working paper v2.3.0: SCCR-A revision, headline reversed

- **Working paper revised to v2.3.0 under model-spec v2.1.3**
  (`research/working-paper.md` / `.html` / `.tex`). The v2.2.0 correction
  banner is replaced by a revision notice; abstract, model (§4), findings
  (§5), limitations/falsifiers (§7), and conclusion (§9) are rewritten, not
  renumbered. New §6.6 documents the v2.1.1 ×T=10 dimensional error
  (L_net $4,675.65 → $467.57/block) alongside the earlier v2.0.0 correction.
- **Headline reversed and retracted in its old form.** Frozen 155-block
  capture: **SCCR-A = 2.8965** (min 0.590356, max 12.947532, 17/155 = 11.0%
  below 1×; avg fee $1,354.28/block; N=26,586 measured reachable floor;
  C=$925/yr), where v2.1.1 read 0.2896. The "~22–35% coverage / most blocks
  below 1×" claim is withdrawn. The corrected claim is an **upper bound**:
  average coverage falls to 1× only above N ≈ 77,000 or C ≈ $2,679/yr at
  the frozen fee level (derived break-evens, not measurements).
- **Withdrawn pending re-derivation:** v2.1.1 sensitivity grid and Monte
  Carlo statistics (cited qualitatively only, paper §5.3), the inscription
  branch's decade-liability totals (paper §5.2), and the v3.0 companion's
  model outputs (paper §10). Aug–Sep v2.1.1 live-series below-1× shares
  were not restated under v2.1.3.
- **`fees-fund-three-of-ten-years` superseded/revised:** title claim was an
  artifact of the ×T denominator; on its own dated bases fees cover ~303%
  (30-day mean) of annual allocated cost. Aggregate coverage ≠ compensation
  (fees go to miners, not node operators) is retained and sharpened.
- **arXiv abstract draft updated** to SCCR-A numbers (2.8965, 155 blocks,
  11.0% below 1×, upper-bound framing).
- External reproduction (D5) remains pending; sensitivity regeneration
  under v2.1.3 is in progress separately.

## 2026-09-18 — Accuracy sweep: fee-rate units, N-derivation, stale metadata

Verified defects fixed (each reproduced against live data before and after):

- **Fee-rate unit error (4x).** `viz-fees.js`, `viz-send.js`, `viz-research.js`,
  `generate_viz_data.js` and `data-engine.js` divided block fees by **4,000,000**
  (the consensus WEIGHT limit) instead of **1,000,000** vBYTES. Block 967352 read
  **0.37 sat/vB** instead of the true **1.486**. All fee-rate conversions now use
  vBYTES; the weight-limit uses of 4,000,000 are unchanged and correct.
- **model-spec self-contradiction.** `quantities.N` was re-based to 26,586 while
  `L_net` still held the N=32,000 value (5627.808) and `bw_cost_per_year_net` held
  126230.4 — a consumer trusting them computed SCCR ~17% low. Both are now DERIVED
  from `quantities.N` (L_net = 4675.653, bw_net = 104873.8) and the SCCR
  descriptive value no longer hardcodes a point.
- **New drift assertion** in `integrity_audit.py`: recomputes every N-derived value
  from `quantities.N` and FAILs on drift (demonstrated firing).
- **llms.txt** told AI crawlers "N = 32,000, model-spec v2.1.0" (~20% low). Now
  N = 26,586 (lower bound) · v2.1.1, and states SCCR is an upper bound.
- **Missing-price rule unified** across JS/Python/C: a block with no price is
  SKIPPED (never fabricated). JS previously defaulted to 64000, Python to 0.
  Frozen-capture reproduction unchanged (155/155, ALL THREE AGREE).
- **Working-paper date/N mislabels.** The 0.4813 / 142-blocks / 94.37% figures are
  **Aug 24**, not Sep 07 (true Sep 07 = 0.307344, 138 blocks, 100% below); the
  quoted series range was also stale N=32,000-era. Corrected in five places.
- **sccr_history is sparse, not contiguous.** Labelled as such in the writer and
  the committed file (one snapshot per day a run occurred; gaps are real).
- **Homepage skyline caption** said "last 24h" over a 97-point sample spanning
  ~29 days (7 distinct days). Captions corrected.
- **Hardcoded fallback** `d.N || 32000` in the SCCR calculator -> 26,586.
- **Pipeline (ops-health DEGRADED):** the 30% capture-failure ratio was a transient
  DNS storm (`getaddrinfo ENOTFOUND`) during a network switch, not broken
  endpoints — it is self-clearing (30% / 24h -> 10% / 12h -> 0% / last 2h). The
  separate orchestrator-heartbeat alert refers to the engagement orchestrator,
  which is not launchd-scheduled (dormant, not stalled).


## 2026-09-18 — SCCR self-heal + D5 freeze for pre-print

- **SCCR pipeline was silently stalled.** The cloud tier (`research-data.yml`) had
  not published since 2026-09-17 11:12 and the local tracker is disabled by design,
  so the headline sat at a manual run's value. Added
  `tools/research/sccr_fallback.py`: if the committed `data/sccr.json` is older than
  2 h, it re-derives from the local capture DB; otherwise it is inert (never a
  second writer). Wired into `com.bsahi.collectors`. Refreshed 0.36238/139 ->
  **0.321889/140**, with `fee_allocation` and `sccr_sensitivity` following.
- **D5 clearnet census frozen at 0** with a measured rationale
  (`research/cgnat-containment-finding.md`): both available networks are CGNAT
  (mobile: symmetric, multi-egress; JioFiber: four stacked private hops). Every
  alternative path was tested and closed (port-forward, UPnP, NAT-PMP, IPv6, Tor
  identity, STUN/hole-punch, free sandboxes, Play-with-Docker, ngrok, zrok).
- New `tools/net/census.py` — unified, environment-adaptive census emitting
  DISTINCT / CONCURRENCY / CONTAINED with the strongest honest bound.
- New `tools/net/deploy_sentinel_remote.sh` — one-command deploy of the seeding
  sentinel to any public-IP host, for the moment one exists.


Dated changes to BSAHI's measurements, grades, and methods. Corrections are
recorded here with their cause. Newest first.

## 2026-09-17 — SCCR ownership resolved: the cloud is the single writer

- The SCCR is generated by **GitHub Actions** (`research-data.yml`, every 30 min):
  the public 24h fee endpoint → the live capture → `sccr_live.py --frozen` →
  `data/sccr*.json`. It is **Mac-independent by design** — the research tier stays
  fresh when this machine is off.
- The local `com.bsahi.sccr-tracker` launchd job (daily, live-DB mode) is
  **Disabled by design**, not broken. It would be a *second writer* of
  `sccr.json` and race the cloud. **Do not re-enable it without retiring the cloud
  writer first.** Earlier "runs daily locally" references were misleading and are
  corrected here and in `sccr_live_runner.js`.
- Consequence: `research-data.yml` now stages everything the chain writes —
  `sccr_sensitivity.json`, `fee_allocation.json`, `datasets.json`, the baked static
  HTML, and the tokenised `research/*.html` pages — and its rebase-conflict path
  covers the HTML. Previously it staged `sccr*.json` only, so the cloud wrote
  those artifacts and then discarded them.
- Local capture of the *other* metrics is owned by `com.bsahi.collectors`
  (see the same-day persistent-collector entry).

## 2026-09-17 — Persistent local collectors + a dataset staleness guard

- The population / per-block / UTXO instruments ran in plain `nohup` loops under
  `/tmp`: macOS clears `/tmp` on reboot, the loops died on logout, and nothing
  restarted them — so capture stopped silently while the site kept serving the
  last values. `node_census_capture.py` (the canonical N source) and
  `mining_concentration.py` had no scheduler at all.
- New `tools/agents/29-local-collectors.js` (launchd `com.bsahi.collectors`,
  every 15 min) runs each instrument on its own cadence from a `~/.bsahi` state
  file. Legacy `/tmp/supervise_*.sh` loops retired.
- `20-site-health-agent.js` now also checks dataset freshness against a
  tolerable-age table and raises the normal alert path — a dead collector can no
  longer present as HEALTHY. Exposed in `/data/site-health.json`.
- Fixed `node_census_capture.py`: `json.load(path)` passed a string where a file
  object is required, crashing on every cached Wayback file.
- Fixed a two-writer conflict on `data/mining_concentration.json`:
  `pool_concentration.py` (schema v2, MEASURED) is canonical; the legacy
  `mining_concentration.py` (v1 stub) now refuses to overwrite a v2 file.



## 2026-09-17 — Population thread: versioned snapshot + N single-source fix

- New `tools/research/population_snapshot.py` -> `data/population_snapshot.json`:
  a dated, SHA-256-hashed pin of the population-observability workstream (N and
  its provenance, the three quantities, the observed activity partition, and every
  contributing dataset). Drift in any slow-moving input is now detectable; the
  three re-sampled instruments are flagged as expected to move.
- **Defect found and fixed — a duplicate N in the single source of truth.** The
  legacy top-level `census` block in `research/model-spec.json` still carried the
  superseded `N=32000`, so the C leg of `research/reproduce/cross_check.sh` read
  32,000 while JS/Python read `quantities.N = 26586`: the published three-way
  reproduction **failed** (0.2406 vs 0.2896). Root cause, not symptom — the stale
  duplicate was removed so N has exactly one surface (`quantities.N`), and
  `sccr_live.py` reads the N provenance from there (falling back to the
  reachable-node series, then the legacy addrman mirror). Cross-check now returns
  **ALL THREE IMPLEMENTATIONS AGREE**.
- Regenerated `data/reproduction_verification.json`: frozen-capture average
  **0.240641 -> 0.289645** (= x32000/26586), 155/155 heights matched, max
  per-block diff 5e-7, spec v2.1.1. `research/replicate.md` expected-value
  corrected and extended with the population-replication method.

## 2026-09-17 — Phase C: N re-based to the measured validating-node count

- **N: 32,000 -> 26,586** (measured reachable validating-node count, btcnodes
  2026-09-16). The previous 32,000 was an address-manager sample at the request
  ceiling, never a node count.
- SCCR is inverse-linear in N, so **every SCCR value rises by 32000/26586 =
  1.2036x (+20.4%)**: the live headline moves **0.2883 -> 0.347**; `L_net`
  5,627.80 -> **4,675.65** USD/block.
- Regenerated: `sccr.json`, `sccr_latest.json`, `sccr_history.json` (37 points,
  exact rescale), `sccr_historical_series.json`, `sccr_sensitivity.json`,
  `fee_allocation.json`. Re-based the working paper's headline figures and
  labelled §5.4 as the pre-re-base record.
- Root-cause fix: `sccr_historical_reconstruct.py`, `sccr_dynamics.py` and
  `sccr_sensitivity.py` now **read N from `model-spec.json`** instead of
  hardcoding 32,000 — single source of truth.
- N remains a **lower bound** (non-listening nodes are unobservable); a larger N
  would lower the SCCR. Spec version 2.1.0 -> **2.1.1**.

## 2026-09-17 — Fee allocation & security budget (Phase C2)

- New instrument `tools/research/fee_allocation.py` -> `data/fee_allocation.json`:
  the three claims on fee revenue, per block, and the subsidy crossover. 2026:
  security/production claim **$198,549/block** (fees cover 0.7%, subsidy 107%),
  storage externality **$5,628/block** (fees cover 28.8% = the SCCR), fee revenue
  **$1,415/block**. At the current price the subsidy alone stops covering the
  network energy cost of production around **2028**.
- Published at `/research/fee-allocation`; added to the dataset index, the hub,
  the dashboard and the sitemap.
- Clarified the role split: **miners are fee recipients; validators are cost
  bearers** — that asymmetry is the externality. `N` remains the validating set.

## 2026-09-17 — node-count semantics correction

- **Incorrect framing removed.** The paper described `getnodeaddresses` returning
  **32,000** as a *lower bound on reachable nodes*. It is not: `getnodeaddresses
  32000` returns addresses from the node's **address manager** (learned via **addr
  gossip**) and 32,000 was the *requested ceiling*, returned in full. It is a lower
  bound on **gossiped addresses** — a set including stale/unreachable entries,
  sized by peer count and uptime — **not** a node count and **not** a bound on
  reachable nodes. Corrected in `model-spec.json`, `node_census.json`, the census
  agent, and the working paper (§5.4 and all dependent rows).
- **Measured reachable nodes: 26,586** (btcnodes crawl, 2026-09-16) — reported
  separately from the address sample.
- **Census tool switched to `getnodeaddresses 0`** (returns *all* known addresses,
  per Core docs) so the addrman size is exact rather than truncated at the request
  ceiling.
- **`N = 32,000` marked provisional / deprecated as a node count**; the SCCR value
  is unchanged pending Phase C (re-basing N on the observability model). N 32K ->
  26.6K would move the headline ~+20%; the direction is unchanged.
- New `data/verification_population.json` and `/research/verification-population`.


- **Integrity audit added** (`tools/research/integrity_audit.py`): heights/dates
  monotonicity, anchor consistency, unit agreement, provenance, layer
  classification. Runs as a gate.
- **Units correction (Observed→corrected):** `production_cost_ratio.py` stored
  the hash-rate series (unit **TH/s**) under the field `hashrate_ehs` — a 10⁶
  mislabel. The power calculation was correct; the label was not. Now stores
  `hashrate_ths` and a derived `hashrate_ehs`, and the audit asserts the relation.
- **Evidence Matrix published** (`/research/evidence-matrix`): 27 headline numbers
  classified Observed / Reconstructed / Modelled with source, date and grade.
- **UTXO measurement pipeline added** (`utxo_state_measure.py`) and a first
  **Observed** `gettxoutsetinfo` row captured (h671,462 · 72,234,156 UTXOs ·
  4.39 GB). The 2013-2026 UTXO table remains Reconstructed (grade **D**).
- **SCCR hardening:** exact sensitivity bands over N×T×C (below 1.0 in 22/27
  combinations; **N dominates** the uncertainty at 10×), a bootstrap 95% CI for
  the mean of 155 real blocks (0.2131–0.2707), and a named-archetype electricity
  scenario table. Published at `/research/sccr-sensitivity`.
- **Reproduction verified:** JS = Python = C on the frozen capture (155/155
  heights, max |diff| 4.9e-7); recorded in `data/reproduction_verification.json`.
- **Per-block strip renamed** to **per-block SPOT validation** with an explicit
  sample-size caveat; sample size increased from 3 to 12 blocks per era.
- **Methodology paper v1.0 published** (`/research/methodology`); versioned
  **dataset index** (`/data/datasets.json`) and **replication invite**
  (`/research/replicate`) added.

## 2026-09-16

- **Historical series frozen:** difficulty 2009→2026 (1,614 points) and mempool
  congestion 2016→2026 (1,498 points) from primary sources; row 10 (hashrate)
  B→A, row 3 (congestion) B→B\*.
- **Production-cost scenarios:** the single assumed electricity price replaced by
  a scenario table across $0.03–$0.15/kWh.
- **Per-block spot validation** strip published for 2010–2026.

## 2026-09-15

- **UTXO series reachability** documented (no continuous public source found;
  grade D recorded rather than estimated); VCI chain leg cross-checked to 2.7%.
- **Pool hashrate reachability** documented; attribution validated internally 7/7.

## 2026-09-10

- **BIP-110 Post-Lock-In Case Study** published (1,862 words, primary-source
  chronology); author byline corrected to the Independent Researcher (not a council).

## 2026-09-09

- **UTXO cost ratio** (reconstructed era table) published; grade **D** recorded.

## 2026-08-21

- **Regime event** observed: SCCR rose ~0.16 → ~0.44 in ~five days, measured live.

## 2026-08-11

- **SCCR trend note**: the ratio fell from ~0.28 to ~0.238 across the first
  measured week (early series; uncertainty stated).

## 2026-08-02

- **SCCR measurement begins.** First live readings; the daily tracker installed.

## Earlier

- **Model correction (pre-launch):** a **10× time-horizon error** in our own
  storage-cost model was found and fixed; every dependent value was regenerated
  and the conclusion survived. This precedent is why corrections are published here.
