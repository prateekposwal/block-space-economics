# Research Area 001 — Question Q6: Node Population Investigation

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q6 — Node Operating Costs and Population Uncertainty  
**Sub-deliverable:** Node Population Investigation  
**Status:** Complete  
**Date:** 2026-12-27  

---

## 1. Purpose

This document investigates the node population assumptions underlying SCCR-A. It distinguishes between measured reachable nodes (a floor) and total node population (unknown).

---

## 2. N = 26,586: Measured Reachable Nodes

### 2.1 Source

| Attribute | Value |
|-----------|-------|
| Source file | `captured-data/btcnodes/` (reachable-node crawl) |
| Measurement date | 2026-09-16 |
| Value | 26,586 nodes |
| Classification | Observed, Grade B (measured floor) |
| Canonicity | `quantities.N` in model-spec.json v2.1.3 |

### 2.2 Measurement Method

The btcnodes reachable-node crawl measures nodes that are publicly reachable/listening on the Bitcoin P2P port. This measures nodes that:
1. Have port 8333 open and accessible from the internet
2. Are running a Bitcoin full node
3. Respond to version/verack handshake

**What this measures:** Reachable/listening nodes — nodes that accept inbound connections.

**What this does NOT measure:**
- Non-listening nodes (nodes behind NAT, firewalls, or without port forwarding)
- Tor-only nodes (unless they have an onion address reachable via Tor)
- Nodes behind strict firewalls
- Mobile nodes with intermittent connectivity
- Nodes using outbound-only connections

### 2.3 Staleness

The N=26,586 measurement is from 2026-09-16, approximately 3 months before the model-spec v2.1.3 date (2026-12-27). Node populations change over time due to:
- New nodes joining
- Existing nodes going offline
- Network growth or contraction

This staleness is explicitly documented in model-spec.json.

---

## 3. Total Node Population (Unknown)

### 3.1 Why N is a Lower Bound

The reachable-node crawl measures only nodes that accept inbound connections. The true Bitcoin node population includes:
- Non-listening nodes (behind NAT, firewalls, without port forwarding)
- Tor-only nodes (accessible only via Tor)
- Mobile nodes with intermittent connectivity
- Nodes on restricted networks

**Therefore: N_true ≥ 26,586.** The true population is unknown but larger.

### 3.2 Estimates from Literature

| Source | Estimate | Basis | Classification |
|--------|----------|-------|---------------|
| btcnodes crawl | 26,586 | Measured reachable nodes | Measured (floor) |
| addrman sample (deprecated) | 32,000 | Address sample (not nodes) | Retired — not a node count |
| Historical estimate | 60,000 | Midpoint of 10K-100K band | Retired — assumption |
| No reliable total | Unknown | No census method exists | Unmeasurable with current tools |

### 3.3 Node Population Bounds

| Bound | Value | Basis |
|-------|-------|-------|
| Lower bound | 26,586 | Measured reachable nodes (btcnodes crawl) |
| Upper bound | Unknown | No measurement method exists |
| Plausible range | 26,586 – 100,000+ | Based on historical estimates and intuition |

**Defensible statement:** N_true ≥ 26,586. The true population is unobservable with current methodology.

### 3.4 Duplicate Detection and Measurement Errors

The btcnodes crawl attempts to deduplicate nodes by network address. However:
- Same node may appear with multiple addresses (IPv4 + IPv6 + Tor)
- Same node may appear with different IP addresses over time (dynamic IP)
- Different nodes may share an IP address (NAT)
- Tor nodes may not be distinguishable from clearnet nodes without Tor crawling

These issues mean N=26,586 may slightly overcount or undercount actual unique reachable nodes, but the direction of error is unknown.

---

## 4. Population Uncertainty Impact on SCCR-A

SCCR-A = fee_USD / L_net where L_net = C × N / R_blocks. Since SCCR-A ∝ 1/N:

| N (nodes) | L_net (USD/block) | SCCR-A (fee=$1,354.28) | Below 1.0? |
|-----------|-------------------|------------------------|------------|
| 26,586 (baseline) | 467.57 | 2.8965 | No |
| 50,000 | 879.34 | 1.5401 | No |
| 78,000 (crossover) | 1,371.20 | 0.9878 | **Yes** |
| 100,000 | 1,758.69 | 0.7701 | **Yes** |
| 200,000 | 3,517.38 | 0.3851 | **Yes** |
| 500,000 | 8,793.44 | 0.1540 | **Yes** |

**Critical finding:** If the true node population exceeds approximately 78,000, SCCR-A falls below 1.0, meaning fee revenue no longer covers the allocated annual operating cost.

---

## 5. What Is NOT Measured

| Item | Status | Reason |
|------|--------|--------|
| Total node population | Unknown | No census method exists |
| Non-listening node count | Unknown | By definition unreachable from outside |
| Tor-only node count | Unknown | Requires Tor crawling infrastructure |
| Mobile node count | Unknown | Intermittent connectivity |
| Geographic distribution | Partially known | btcnodes crawl has country data but not comprehensive |
| Hardware distribution | Unknown | btcnodes crawl does not collect hardware specs |
| Uptime/downtime | Unknown | btcnodes crawl is point-in-time |

---

## 6. Sign-off

This document establishes that:
1. N=26,586 is a measured reachable-node count (lower bound), not a total node count
2. True node population is unknown and likely larger
3. SCCR-A is inversely proportional to N, so true SCCR-A is likely lower than 2.896450
4. At N ≈ 78,000, SCCR-A falls below 1.0

No claim is made about the total Bitcoin node population. It is unknown and unobservable with current methodology.

**Adopted:** 2026-12-27  
**Version:** 1.0
