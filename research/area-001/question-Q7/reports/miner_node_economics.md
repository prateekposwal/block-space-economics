# Research Area 001 — Question Q7: Miner vs Node Economics

**Standard:** RESEARCH-STANDARD-v1.0.md  
**Area ID:** 001 — Block-Space Economics  
**Question ID:** Q7 — Long-Term Infrastructure Economics  
**Sub-deliverable:** Miner vs Node Economics Analysis  
**Status:** Complete  
**Date:** 2026-12-27  

---

## 1. Purpose

This document examines the critical distinction between miner economics and node economics. These are two separate economic systems that must not be conflated:

- **Miners** receive transaction fees + block subsidy as compensation for securing the chain
- **Nodes** bear operating costs without direct fee revenue

Transaction fees compensate miners through block rewards. They do **not** directly reimburse ordinary node operators.

---

## 2. Two Separate Economic Systems

### 2.1 Miner Economics

| Attribute | Value | Source |
|-----------|-------|--------|
| Revenue source | Transaction fees + block subsidy | Protocol-defined |
| Revenue recipient | Miners (mining pools, solo miners) | Protocol-defined |
| Incentive structure | Profit-driven | Economic assumption |
| Cost basis | Electricity, hardware, maintenance | Observable |
| Exit condition | Revenue < operating cost | Economic rationality |

### 2.2 Node Economics

| Attribute | Value | Source |
|-----------|-------|--------|
| Revenue source | None (no direct fee revenue) | Protocol design |
| Revenue recipient | None (volunteer operators) | Protocol design |
| Incentive structure | Non-financial (trustlessness, privacy, sovereignty) | Assumption |
| Cost basis | Hardware, bandwidth, electricity | Measured (Q6) |
| Exit condition | Cost > perceived value | Economic rationality |

---

## 3. Critical Distinction

**Miner fees do not directly reimburse node operators.**

| Aspect | Miners | Nodes |
|--------|--------|-------|
| Revenue | Transaction fees + subsidy | None (direct) |
| Cost | Electricity, hardware, maintenance | Electricity, bandwidth, hardware |
| Incentive | Profit | Trustlessness, privacy, sovereignty |
| Exit decision | Revenue < cost | Cost > perceived value |
| Relationship to fees | Direct recipient | Indirect beneficiary (system security) |

**Key insight:** The fee market compensates miners for securing the chain. Node operators bear costs independently. There is no direct payment mechanism from miners to nodes.

---

## 4. Implications for SCCR-A

SCCR-A = fee_USD / L_net compares:
- **Numerator:** Miner fee revenue (realized)
- **Denominator:** Allocated node operating cost (L_net = C × N / R_blocks)

This comparison is **not** an apples-to-apples comparison:
- Miners receive fees; nodes bear costs
- Miners and nodes are different economic actors
- There is no direct payment from miners to nodes

**Interpretation:** SCCR-A > 1.0 means aggregate fee revenue exceeds allocated node operating costs. It does **not** mean fees are "covering" node costs in any direct payment sense.

---

## 5. Miner-Node Relationship Scenarios

### Scenario A: Independent Economies

| Aspect | Miners | Nodes |
|--------|--------|-------|
| Revenue | Fees + subsidy | None (volunteer) |
| Cost | High (specialized hardware) | Moderate (consumer hardware) |
| Motivation | Profit | Ideology/trustlessness |
| Exit | Revenue < cost | Cost > perceived value |

**Result:** Two independent markets with no direct financial relationship.

### 2. Scenario B: Indirect Relationship via Network Health

| Channel | Mechanism |
|---------|-----------|
| Node count → Network security | More nodes = more decentralized = more secure |
| Network security → Miner confidence | Miners prefer secure network |
| Miner revenue → Network security | More fees = more secure network |

**Indirect chain:** Fees → Miner revenue → Network security → Node incentives → Node count

**Note:** This chain is theoretical and not directly measurable.

---

## 6. Economic Concentration

### 6.1 Miner Concentration

Mining is highly concentrated:
- Mining pools control large portions of hash rate
- Economies of scale favor large operations
- Individual miners face difficulty

### 6.2 Node Distribution

Node operation is more distributed:
- Anyone can run a node with modest hardware
- Geographic distribution is broader
- No economies of scale at node level

### 6.3 Implications

| Factor | Miners | Nodes |
|--------|--------|-------|
| Concentration | High | Low |
| Economies of scale | Significant | Minimal |
| Barrier to entry | High (specialized hardware) | Low (consumer hardware) |
| Exit barrier | High (sunk hardware cost) | Low (can stop running node) |

---

## 7. What Is NOT Addressed

This document does **not** address:

- Whether miner fees should be shared with nodes
- How node operators could be compensated
- Whether node operation should be incentivized
- Whether fee revenue should be split between miners and nodes

These are separate research questions outside the scope of Q7.

---

## 8. Sign-off

This document establishes the critical distinction between miner economics and node economics. Fee revenue compensates miners; node operators bear costs independently. SCCR-A compares these two separate quantities but does not imply a direct payment relationship.

**Adopted:** 2026-12-27  
**Version:** 1.0
