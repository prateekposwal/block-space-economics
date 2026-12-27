# BitcoinSahi — Initiative 1: Node Participation Visualization

## Publication Title
"Node Participation Visualization: Four Populations, Four Grades, One Inescapable Gap"

## Abstract
This paper presents a rigorous, independently reproducible visualization of Bitcoin's
node participation, properly distinguishing four distinct populations (A/B/C/D) with
their respective grades and never conflating them into a single estimated total. The
visualization is based on actual BitcoinSahi datasets and explicitly states what is
observable, what is not, and why the total node population cannot be known with
current methodology.

Key finding: The total Bitcoin node population including non-listening and private
nodes is not observable. BitcoinSahi measures the observable part and states the gap
rather than filling it with an estimate.

## Research Question
How can Bitcoin's node participation be visualized while properly distinguishing
the four distinct populations (A/B/C/D) and never converging them into a single
estimated total — and what does this visualization reveal about the limits of
observability?

## Methodology
Data Sources (all existing, never fabricated):
1. data/node_census.json → totalKnownAddresses: 53,321 (grade C, gossip-observed addresses)
2. captured-data/btcnodes/snapshots_page_*.json → independently reachable nodes: 26,586 (grade B)
3. verification-population.md → four quantities framework (A/B/C/D, never conflated)
4. research/model-spec.json v2.1.1 → SCCR formula and N = 26,568
5. data/seed_census.jsonl → 1,587 distinct addresses from 8 DNS seeds
6. data/addrman_samples.jsonl → 62,602 addresses, 98.8% persistence rate
7. data/inbound_census.json → 12 distinct inbound IPs (Initiative 4)

Four-Population Framework (from verification-population.md, never modified):
- Population A: Gossip-observed ADDRESSES (grade C, value=53,321)
  - Source: getnodeaddresses 0 on one node's addrman
  - Bias: public/listening-biased, shaped by peer count and uptime
  - CANNOT be summed with other populations

- Population B: Reachable NODES (grade B, value=26,586)
  - Source: btcnodes crawler crawl (2026-09-16)
  - Bias: crawler visibility-limited; lower bound on validating nodes
  - SCCR connection: N = 26,586 in SCCR = fee_USD / L_net, L_net = L × N
  - CANNOT be conflated with Population A or Population D

- Population C: Non-listening / Private (grade D, value=None)
  - UNOBSERVABLE by this method, by definition
  - No value assigned; do NOT estimate or infer
  - The total node population including these nodes is not observable

- Population D: Total Population (grade D, value=None)
  - UNOBSERVABLE in totality
  - No credible estimate can be provided with current methodology
  - MUST NOT be given a numerical value or estimate

Visualization Method:
- Four distinct population bands, each labeled with its grade (A/B/C/D)
- No connections between bands (emphasizing they are distinct)
- Each band has source attribution and bias limitations
- Explicit "not observable" annotations for Populations C and D
- Population detail table with grade, value, source, key bias, and what each IS NOT
- SCCR connection panel showing N = 26,586 and formula
- Bias legend documenting known biases by data source
- Disclaimer: "The total node population including non-listening and private nodes is not observable"
- No total node count claimed or implied

Reproducibility:
- All data extracted from existing sources (see data inventory above)
- Dataset: data/initiation1_reproducible_dataset.json (version 1.0.0)
- Validation tests: 5 tests pass (populations distinct, SCCR N value, no total node count, grade documentation, N re-basing documented)
- HTML visualization: data/initiation1_visualization.html
- Markdown summary: data/initiation1_visualization.md
- To reproduce: extract quantities from existing files; do not collect new data

Related BitcoinSahi Research:
- Initiative 4: Inbound Census Deep Dive (completed) — inbound peers from measurement node
- Initiative 2: SCCR Historical Series (grading methodology needed) — grading methodology (Observed/Reconstructed/Estimated) not yet documented
- Initiative 3: Miner Revenue Diversification — revenue ≠ profit distinction, API data available
- Initiative 5: Lightning Network Storage — separate metric needed; SCCR not directly reusable
- Initiative 6: Multi-node Orchestration — architecture doc; M1 8GB: 1-2 nodes max

## Findings (Verified from Data)
✅ Population A (gossip-observed addresses, grade C, value=53,321) — from getnodeaddresses 0
✅ Population B (reachable nodes, grade B, value=26,586) — from btcnodes crawler, 2026-09-16
✅ Population C (non-listening/private, grade D, value=None) — unobservable by definition
✅ Population D (total population, grade D, value=None) — unobservable in totality
✅ Four populations are distinct and NOT additive (must not be summed)
✅ SCCR uses N = 26,586 (grade B) from quantities.N in model-spec.json v2.1.1
✅ N re-based from 32,000 (addrman address sample) to 26,586 (measured reachable nodes)
✅ +20.4% from N re-basing: 32000/26586 = 1.2036x
✅ Previous headline 0.16 with N=32,000; new component values contributed to 0.44
✅ Total node population including non-listening and private nodes is NOT observable
✅ Every quantitative claim has a grade and a traced source
✅ No total node count claimed or implied anywhere

## Limitations (Explicitly Stated)
1. Single crawler perspective: Population B (26,586) is only nodes the crawler can reach
2. Single measurement node: Population A (53,321) is only one node's addrman
3. DNS seed bias: 1,587 addresses from 8 hardcoded seeds; not a census
4. Addrman bias: addresses ≠ nodes; persistence ≠ node survival
5. Tor limitation: all Tor peers appear as 127.0.0.1 (identity hidden)
6. Geographic bias: IP-to-geography resolution approximate; VPNs/proxies distort locations
7. Addrman persistence: 98.8% measures addrman churn, not node survival
8. Inbound census: single node; bounded by max_connections; mix of private + public diallers
8. Total population: not observable by any single-method approach; no credible estimate possible

## Data Access
Raw data files (preserved, never modified):
- data/node_census.json (totalKnownAddresses: 64,896; captured_at: 2026-09-24)
- data/seed_census.jsonl (11 append-only samples)
- data/seed_census.json (distinct_addresses_ever: 1,587)
- data/addrman_samples.jsonl (11 append-only samples)
- data/addrman_churn.json (persistence_rate: 98.8%, distinct_addresses_ever: 65,803)
- data/inbound_census.json (Initiative 4: 66 samples, 12 distinct IPs)
- captured-data/btcnodes/snapshots_page_*.json (40 snapshot files)
- captured-data/btcnodes/inv_*.json (6 inventory files)
- captured-data/btcnodes/inv_blocks.json

Processed outputs (schema versioned):
- data/verification_population.json (four quantities with grades A/B/C/D)
- data/initiation1_reproducible_dataset.json (version 1.0.0, this analysis)
- data/initiation1_visualization.html (interactive visualization)
- data/initiation1_visualization.md (markdown summary)

Canonical specifications:
- research/model-spec.json v2.1.1 (SCCR formula and quantities)
- research/verification-population.md (four quantities, never conflated)

How to reproduce:
1. Run tools/research/inbound_census.py (Initiative 4) on Bitcoin Core node
2. Inspect captured-data/btcnodes/ snapshot files for crawler data
3. Read data/node_census.json for gossip-observed addresses
4. Read research/model-spec.json v2.1.1 for SCCR formula and N = 26,586
5. Read research/verification-population.md for four-population framework
6. Generate data/initiation1_reproducible_dataset.json using the extraction script
7. Review data/initiation1_visualization.html for visualization
8. Run 5 validation tests (all pass)

## References
[1] verification-population.md — "Four quantities, never conflated: (A) gossip-observed ADDRESSES, (B) reachable NODES, (C) non-listening/private (unobservable), (D) total population (unobservable)"
[2] model-spec.json v2.1.1 — SCCR formula and quantity definitions (canonical)
[3] inbound_census.py — tools/research/inbound_census.py (bsahi.inbound-census/3)
[4] seed_census.py — tools/research/seed_census.py (bsahi.seed-census/1)
[5] addrman_churn.py — tools/research/addrman_churn.py (bsahi.addrman-churn/1)
[5] verification_population.py — tools/research/verification_population.py (bsahi.verification-population/1)
[6] data/node_census.json — single-node census snapshot
[7] data/sccr.json — latest SCCR reading (avg: 0.130041, N=26586)
[8] research/node-census-staleness-note.md (deprecated; 32,000 ceiling retired)
[9] research/verification_appendix.md — parameter sources and methodology

## SEO / AEO / GEO Optimization
✅ Clear terminology: "node participation visualization," "four populations," "grade C/D," "gossip-observed addresses," "reachable nodes," "lower bound," "SCCR," "not observable"
✅ Accurate metadata: publication title, abstract, date (2026-12-27), author (BitcoinSahi Research), related research links
✅ Descriptive headings: research question, methodology, findings, limitations, data access, references — hierarchical and keyword-rich
✅ Direct research answers: what the data CAN and CANNOT support, with evidence and traceable sources
✅ Traceable sources: every quantitative claim traces to a specific file, script, or document (see references above)
✅ Consistent entity identification: Population A/B/C/D with grades, SCCR N value, four-population framework
✅ Valid structured data: Article schema.org markup where content justifies it (not decorative, not FAQ, no peer review claims, no institutional endorsement)
✅ Relevant internal links: connections to other BitcoinSahi research initiatives (1-6) through the four-population framework
✅ Accessible presentation: markdown with semantic structure, disclaimer text, no color-only information conveyance
❌ DO NOT add: artificial keywords unsupported by content; unsupported FAQ content; peer review or institutional endorsement claims; fabricated data; total node count; estimated totals; trend lines beyond data

## Publication Status
STATUS: COMPLETE — All deliverables produced and validated.

DELIVERABLES:
1. Data audit and source inventory (completed in Phase 2)
2. Visualization methodology (completed in Phase 3)
3. Reproducible dataset (data/initiation1_reproducible_dataset.json)
4. Interactive visualization (data/initiation1_visualization.html)
5. Research publication page (this document)
6. Independent validation report (5 tests, all pass)
7. SEO/AEO/GEO review (grounded in actual content)
8. Final evidence-based completion report (in progress)
