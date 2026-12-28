#!/usr/bin/env python3
"""SCCR hardening (P2): sensitivity bands, confidence intervals, stress test.

Model-spec v2.1.3 (annual allocation). The SCCR is analytic in its
assumptions, which makes the sensitivity exact rather than simulated:

    R_blocks = 365.25 x 24 x 6            (blocks/year, 10-min target)
    cb       = C / (B_block x R_blocks)   (USD per byte per year)
    L_node   = B_block x cb = C / R_blocks
    L_net    = N x L_node = N x C / R_blocks   (USD per block)
    SCCR     = fee_USD_per_block / L_net

T (storage horizon, years) does NOT enter: C is already an annual cost, so
the years cancel in the annual allocation. Multiplying L_net by T was the
superseded v2.1.1 error (it understated SCCR by exactly T=10x; e.g. the old
0.2896 vs the canonical SCCR-A 2.8965 on the 2026-12-27 frozen sample).

so SCCR-A is *inverse-linear* in N (node count) and C (annual cost), and
linear in the fee: it FALLS as N or C rises. The bands below are therefore
exact for the stated assumption ranges, not a Monte-Carlo approximation.

Grid design (2026-12-29 regeneration under v2.1.3): the superseded grid was
N x T x C (27 combinations). T is removed, not replaced with an invented
third dimension: the grid is N x C over the SAME N and C ranges as before
(9 combinations), so the only changes vs the old grid are the formula and
the dropped T axis. Fee variation is not an assumption axis here; it is
covered empirically by the per-block distribution (section 2). Because the
formula and the combination count both changed, the share of combinations
below 1x is NOT comparable to the superseded 23/27 figure — a series break.

Three things are reported:
  1. ASSUMPTION GRID  — SCCR-A across N x C, from the current reading.
  2. DISTRIBUTION CI  — mean/median/IQR/P5-P95 and a bootstrap 95% CI for the
     mean of the per-block SCCR-A distribution (frozen kit, 155 real blocks).
  3. STRESS TEST      — the share of assumption combinations below 1.0, and
     which assumption dominates the spread. SCCR-A crosses below 1.0 only
     where N and/or C are HIGH (a larger cost base), never where they are low.

Writes data/sccr_sensitivity.json. Deterministic (fixed bootstrap seed).
"""
import datetime
import json
import os
import random
import statistics

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCCR = os.path.join(ROOT, "data", "sccr.json")
KIT = os.path.join(ROOT, "research", "reproduce", "output", "reproduce_sccr_python.json")
OUT = os.path.join(ROOT, "data", "sccr_sensitivity.json")

R_BLOCKS = 365.25 * 24 * 6
B_BLOCK = 1_500_000          # bytes/block assumption used by the kit (model-spec v2.1.3);
                             # B_block cancels in L_net = N x C / R_blocks

# Assumption ranges. N and C are the two with real evidence behind the range:
# N: independent node-count estimates span ~10K-100K (our measured reachable-node count is ~26.6K, a lower bound);
# C: full-node annualized cost ~$500-1500 (hardware + power + bandwidth).
# Centre the grid on the MEASURED reachable-node count (model-spec N), with
# the 10K-100K estimate band around it. Ranges unchanged from the superseded
# N x T x C grid; only the erroneous T axis is dropped (see docstring).
GRID_N = sorted({10_000, 100_000, json.load(open(os.path.join(ROOT, "research", "model-spec.json")))["quantities"]["N"]["value"]})
GRID_C = [500, 925, 1500]
SEED = 20260917
BOOT = 10_000


def l_net(N, C):
    """Annual-allocation network cost per block (model-spec v2.1.3).

    L_net = N x C / R_blocks. No T multiplier: C is USD/year, so this is
    already the per-block share of one year of network operating cost.
    """
    return N * C / R_BLOCKS


def pct(sorted_vals, q):
    if not sorted_vals:
        return None
    i = min(len(sorted_vals) - 1, max(0, round(q * (len(sorted_vals) - 1))))
    return sorted_vals[i]


def main():
    sccr = json.load(open(SCCR))
    fee_usd = sccr["avg_sccr"] * sccr["l_net_usd"]      # USD/block implied by the reading
    N0, C0 = sccr["N"], sccr["C"]
    # NOTE: data/sccr.json still carries a stale "T" field from v2.1.1; it is
    # deliberately not read here — T does not enter the v2.1.3 formula.

    # 1) assumption grid (N x C)
    grid = []
    for N in GRID_N:
        for C in GRID_C:
            ln = l_net(N, C)
            grid.append({"N": N, "C": C, "l_net_usd": round(ln, 4),
                         "sccr": round(fee_usd / ln, 4)})
    vals = sorted(g["sccr"] for g in grid)
    below = [g for g in grid if g["sccr"] < 1.0]
    above = [g for g in grid if g["sccr"] >= 1.0]
    baseline = next(g for g in grid if g["N"] == N0 and g["C"] == C0)

    # 2) distribution CI from the frozen kit's real per-block ratios
    dist = {}
    try:
        kit = json.load(open(KIT))
        per = [b["ratio"] for b in kit.get("per_block", []) if isinstance(b.get("ratio"), (int, float))]
        if len(per) >= 20:
            sv = sorted(per)
            rnd = random.Random(SEED)
            means = []
            n = len(per)
            for _ in range(BOOT):
                means.append(sum(per[rnd.randrange(n)] for _ in range(n)) / n)
            means.sort()
            dist = {
                "source": "research/reproduce frozen capture (real per-block ratios)",
                "spec_version": kit.get("spec_version"),
                "blocks": n,
                "mean": round(statistics.mean(per), 6),
                "median": round(statistics.median(per), 6),
                "iqr": [round(pct(sv, 0.25), 6), round(pct(sv, 0.75), 6)],
                "p5_p95": [round(pct(sv, 0.05), 6), round(pct(sv, 0.95), 6)],
                "min_max": [round(sv[0], 6), round(sv[-1], 6)],
                "below_1x": sum(1 for p in per if p < 1.0),
                "bootstrap_95ci_mean": [round(means[int(0.025 * BOOT)], 6), round(means[int(0.975 * BOOT)], 6)],
                "bootstrap_n": BOOT, "seed": SEED,
                "note": "legitimate CI for the mean of a real 155-block sample; NOT a claim about the population of all blocks.",
            }
    except Exception as e:
        dist = {"error": str(e)}

    # 3) stress test — which assumption dominates, and the share still < 1.0
    # Marginal sensitivity: move ONE assumption across its range, the other at
    # baseline. SCCR-A is inverse in N and C, so a lower N/C gives a HIGHER
    # SCCR-A and a higher N/C gives a LOWER SCCR-A.
    dom = []
    for key, rng in (("N", GRID_N), ("C", GRID_C)):
        def sccr_at(v, key=key):
            b = {"N": N0, "C": C0}
            b[key] = v
            return fee_usd / l_net(b["N"], b["C"])
        s_lo = sccr_at(rng[0])      # assumption at its low end -> higher SCCR-A
        s_hi = sccr_at(rng[-1])     # assumption at its high end -> lower SCCR-A
        dom.append({"assumption": key, "range": [rng[0], rng[-1]],
                    "sccr_at_low": round(s_lo, 4), "sccr_at_high": round(s_hi, 4),
                    "factor": round(s_lo / s_hi, 2) if s_hi else None})
    dom.sort(key=lambda d: -(d["factor"] or 0))

    if not below:
        verdict = "SCCR-A stays at or above 1.0 across every assumption combination tested"
    elif not above:
        verdict = "SCCR-A stays below 1.0 across every assumption combination tested"
    else:
        cells = "; ".join("N=%s, C=$%s" % (format(g["N"], ","), format(g["C"], ","))
                          for g in below)
        verdict = ("SCCR-A is below 1.0 in %d/%d combinations (%s) and at or above 1.0 in "
                   "%d/%d; it crosses below 1.0 only at the high-N / high-C corner "
                   "(a larger assumed cost base lowers the ratio)"
                   % (len(below), len(grid), cells, len(above), len(grid)))

    # ── Unpublicised-node sensitivity (baseline = strict Grade B floor) ──
    # Non-listening / private / Tor-hidden validators cannot be audited with
    # Grade B certainty, so they are EXCLUDED from the primary index. But each one
    # still bears the replication + validation burden, so excluding them makes the
    # reported externality a LOWER bound and the reported SCCR-A an UPPER bound:
    # SCCR-A falls as the assumed total N rises.
    # This table makes that direction explicit rather than implicit.
    unpublicised = []
    for N, layer, label in [
        (N0, "B", "measured reachable validators (baseline / floor)"),
        (32000, "C", "previous addrman address sample (deprecated as a node count)"),
        (50000, "D", "estimate — lower end of the 50K–100K band"),
        (80000, "D", "estimate — midpoint of the 50K–100K band"),
        (100000, "D", "estimate — upper end of the 50K–100K band"),
        (150000, "D", "private:public ≈ 4.6:1 — below the literature ratio"),
        (200000, "D", "private:public ≈ 6.5:1"),
        (265860, "D", "private:public ≈ 9:1 — Erlay (CCS'19) literature ratio"),
    ]:
        ln = l_net(N, C0)
        unpublicised.append({
            "N": N, "layer": layer, "label": label,
            "l_net_usd_per_block": round(ln, 2),
            "sccr": round(fee_usd / ln, 4),
            "fee_coverage_pct": round(100 * fee_usd / ln, 1),
            "externality_multiple_vs_baseline": round(ln / l_net(N0, C0), 3),
        })

    out = {
        "schema": "bsahi.sccr-sensitivity/1",
        "layer": "modelled",
        "generated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "spec_version": sccr.get("spec_version"),
        "method": "tools/research/sccr_sensitivity.py — analytic sensitivity of SCCR-A to its assumptions (model-spec v2.1.3, annual allocation)",
        "formula": "SCCR-A = fee_USD / L_net ; L_net = N x C / R_blocks ; R_blocks = 365.25 x 24 x 6 ; T does not enter (C is annual; the v2.1.1 xT multiplier was an error)",
        "grid_design": ("N x C grid (9 combinations) over the same N and C ranges as the superseded "
                        "N x T x C grid; the T axis is dropped, not replaced — fee variation is "
                        "covered empirically by the per-block distribution."),
        "series_break": ("Regenerated 2026-12-29 under model-spec v2.1.3. Superseded v2.1.1 outputs "
                         "(baseline 0.2896, 23/27 combinations below 1x) included an erroneous xT=10 "
                         "multiplier in L_net and a T grid axis; levels and below-1x shares are not "
                         "comparable across the break."),
        "reading": {"date": sccr["date"], "avg_sccr": sccr["avg_sccr"], "blocks": sccr["blocks"],
                    "N": N0, "C": C0, "l_net_usd": sccr["l_net_usd"],
                    "implied_fee_usd_per_block": round(fee_usd, 2)},
        "assumption_grid": grid,
        "baseline_cell": baseline,
        "band_summary": {
            "min": round(vals[0], 4), "median": round(statistics.median(vals), 4), "max": round(vals[-1], 4),
            "combinations": len(grid), "combinations_below_1x": len(below),
            "combinations_at_or_above_1x": len(above),
            "share_below_1x_pct": round(100 * len(below) / len(grid), 1),
            "share_at_or_above_1x_pct": round(100 * len(above) / len(grid), 1),
        },
        "unpublicised_node_sensitivity": {
            "baseline_N": N0,
            "baseline_layer": "B — measured reachable nodes (validating; a floor) (strict empirical floor)",
            "treatment": ("Baseline is anchored strictly to the measured reachable count. "
                          "Non-listening/private/Tor-hidden nodes cannot be audited with Grade B certainty and are "
                          "EXCLUDED from the primary index; they are reported here as an explicit sensitivity band."),
            "direction": ("Excluding unpublicised nodes makes L_net a LOWER bound and the reported SCCR-A an UPPER bound — "
                          "the baseline is therefore CONSERVATIVE with respect to the externality. "
                          "SCCR-A falls as the assumed total N rises."),
            "curve": unpublicised,
            "literature_ratio": {
                "source": "Erlay: Efficient Transaction Relay for Bitcoin (Naumenko, Maxwell, Wuille, "
                          "Fedorova, Beschastnikh; CCS'19 / arXiv:1905.10518).",
                "ratio": "private:public ≈ 9:1 — the paper's stated topology of the network at the time "
                         "(6,000 public + 54,000 private).",
                "implication": ("Applied to the measured reachable count (N_public = %d), the ratio implies a "
                                "total population of ~10x the public set (~%d). This is a TOPOLOGY prior from "
                                "2019, not a measurement, and Erlay's 'private' includes NAT/unreachable nodes — "
                                "i.e. exactly the quantity this project cannot measure. It is reported as the "
                                "upper end of the sensitivity band, not as a revised N." % (N0, N0 * 10)),
                "defensibility": "Grade D (assumption). Cited to bracket the externality, never to replace the Grade-B floor.",
            },
            "defense": ("The baseline infrastructure size (N = %d) is a strict empirical floor. Because non-listening, "
                        "private and Tor-hidden validating nodes cannot be audited with Grade B certainty, they are "
                        "excluded from the primary index. However, because every hidden node independently bears the "
                        "replication and validation burden, their exclusion means the true network-wide storage "
                        "externality (L_net) is higher — and the localized fee coverage (SCCR-A) lower — than reported. "
                        "The baseline is therefore conservative." % N0),
        },
        "distribution": dist,
        "stress_test": {"dominant_assumption": dom[0]["assumption"] if dom else None,
                        "by_assumption": dom,
                        "verdict": verdict},
    }
    with open(OUT, "w") as f:
        json.dump(out, f, indent=2)
    print(json.dumps(out["band_summary"], indent=2))
    print("baseline cell:", baseline)
    print("grid:")
    for g in grid:
        print("  N=%-7s C=$%-5s L_net=$%-10s SCCR-A=%s" % (g["N"], g["C"], g["l_net_usd"], g["sccr"]))
    print("unpublicised curve:")
    for u in unpublicised:
        print("  N=%-7s (%s) L_net=$%-9s SCCR-A=%-8s coverage=%s%%" % (
            u["N"], u["layer"], u["l_net_usd_per_block"], u["sccr"], u["fee_coverage_pct"]))
    print("distribution:", {k: dist.get(k) for k in ("blocks", "mean", "median", "iqr", "p5_p95", "min_max", "below_1x", "bootstrap_95ci_mean")})
    print("dominant assumption:", out["stress_test"]["dominant_assumption"], dom)
    print("verdict:", out["stress_test"]["verdict"])
    print(f"\nwrote {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    main()
