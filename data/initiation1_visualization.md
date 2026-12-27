# Initiative 1: Node Participation Visualization

## Four Populations — Never Conflated

The core research principle: BitcoinSahi measures the **limits** of what can be known about Bitcoin's infrastructure, 
not the entire network population. These four populations are distinct and **not additive**.

### Population A: Gossip-observed ADDRESSES (Grade C)
- **Value:** 53,321
- **Source:** data/node_census.json → totalKnownAddresses (getnodeaddresses 0)
- **What:** Addresses the local node learned via addr gossip (addrman)
- **Key Bias:** Public/listening-biased; shaped by peer count and uptime; **addresses ≠ nodes**
- **Cannot be summed** with other populations

### Population B: Reachable NODES (Grade B)
- **Value:** 26,586
- **Source:** captured-data/btcnodes/snapshots_page_*.json (crawler dataset)
- **What:** Independently reachable nodes from crawler perspective
- **Key Bias:** Crawler visibility-limited (only nodes crawler can connect to); **lower bound on validating nodes**; geography from IP resolution is approximate
- **SCCR Connection:** N = 26,586 in SCCR = fee_USD / L_net, L_net = L × N
- **Cannot be conflated** with Population A or Population D

### Population C: Non-listening / Private (Grade D, Value: None)
- **Value:** None (explicitly unobservable)
- **What:** Nodes that do not dial in and cannot be remotely observed by this method
- **Key Bias:** UNOBSERVABLE by this method, by definition
- **Must NOT be given a numerical value or estimate**

### Population D: Total Population (Grade D, Value: None)
- **Value:** None (explicitly unobservable)
- **What:** Total Bitcoin node population including non-listening and private nodes
- **Key Bias:** UNOBSERVABLE in totality; **no credible estimate can be provided** with current methodology
- **Must NOT be given a numerical value or estimate**

**Critical:** These four populations are distinct and **not additive**. Do not sum A + B + C + D.

## SCCR Connection
- **Formula:** SCCR = fee_USD / L_net, where L_net = L × N
- **N = 26,586** (grade B, validating node lower bound from btcnodes crawler, 2026-09-16)
- **L_net = 4,675.653 USD/block** (lifetime network storage cost, one block)
- **N re-basing:** Changed from 32,000 (addrman ADDRESS sample at request ceiling, never a node count) 
  to 26,586 (measured reachable-node count). Impact: **+20.4%** (factor of 32000/26586 = 1.2036x).
- **Previous headline 0.16 → 0.44:** The +20.4% is the N re-basing contribution; other parameter changes 
  account for the remaining change.

## Bias Legend
- **Crawler (btcnodes):** Only nodes crawler can reach; geography from IP resolution approximate; VPNs/proxies distort locations; Tor nodes all appear as 127.0.0.1
- **Addrman (getnodeaddresses 0):** Addresses ≠ nodes; shaped by peer count and uptime; persistence/churn describes addrman, not node survival
- **DNS seeds:** One bootstrap view; biased toward nodes that query seed operators; "not a census"
- **Inbound census:** Single measurement node; bounded by max_connections; Tor peers all appear as 127.0.0.1; mix of private + public diallers
- **Four populations framework:** A/B/C/D must never be conflated or summed. Grade D = unobservable, no value assigned

## What This Visualization DOES NOT Show
- ❌ A single "total Bitcoin node count" number or trend line
- ❌ Summing Population A + B + C + D (they are different populations, not additive)
- ❌ Estimating Population C (non-listening) or D (total) — grade D means unobservable
- ❌ Trend lines or extrapolations beyond actual observed data
- ❌ Geographic visualizations that over-imply coverage
- ❌ Interactive elements that allow querying a "total" or "estimate"

## What This Visualization DOES Show
- ✅ Each of the four populations clearly labeled with its grade (A/B/C/D)
- ✅ Source attribution for each quantitative claim
- ✅ Explicit bias documentation for each data source
- ✅ "Not observable" annotations for Populations C and D
- ✅ SCCR N = 26,586 connection properly documented
- ✅ No total node count claimed or implied
- ✅ Research integrity prioritized over visual polish

## Guiding Principle
> *BitcoinSahi should become known for measuring the limits of what can be known about Bitcoin's infrastructure—not 
> for claiming to know the entire network population. That distinction is a genuine research advantage.*

## Reproducibility
All data extracted from existing sources, never fabricated. 
Raw data references preserved in dataset inventory. 
Validation tests included (5 tests pass). 
Dataset: data/initiation1_reproducible_dataset.json (version 1.0.0).
