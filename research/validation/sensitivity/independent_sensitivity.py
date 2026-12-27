#!/usr/bin/env python3
"""
SCCR v2.1.3 SENSITIVITY ANALYSIS (Independent)

Tests how SCCR-A changes when individual inputs are varied. This is NOT part of
the existing codebase — it's a standalone validation tool.

Tests:
1. N sensitivity (10,000 to 100,000 nodes)
2. C sensitivity ($500 to $1,500/year)
3. B_block sensitivity (500KB to 3MB)
4. Fee revenue sensitivity (capture min/max/avg)
5. Combined scenarios
"""

import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
VALIDATION_DIR = os.path.dirname(SCRIPT_DIR)
RESEARCH_DIR = os.path.dirname(VALIDATION_DIR)
REPO_ROOT = os.path.dirname(RESEARCH_DIR)
SPEC_PATH = os.path.join(REPO_ROOT, 'research', 'model-spec.json')
CAPTURE_PATH = os.path.join(REPO_ROOT, 'research', 'reproduce', 'input', 'fee_history_capture.json')
OUTPUT_PATH = os.path.join(REPO_ROOT, 'research', 'validation', 'outputs', 'sensitivity_analysis.json')


def load_spec(path):
    with open(path, 'r') as f:
        return json.load(f)


def load_capture(path):
    with open(path, 'r') as f:
        return json.load(f)


def compute_sccr_a(C, N, B_block, fee_usd_per_block):
    """
    Compute SCCR-A from first principles.
    R_blocks = 365.25 * 24 * 6
    B_all_yr = B_block * R_blocks
    cb = C / B_all_yr
    L = cb * B_block
    L_net = L * N
    SCCR-A = fee_usd_per_block / L_net
    """
    R_blocks = 365.25 * 24 * 6
    B_all_yr = B_block * R_blocks
    cb = C / B_all_yr
    L = cb * B_block
    L_net = L * N
    sccr_a = fee_usd_per_block / L_net
    return {
        'R_blocks': R_blocks,
        'B_all_yr': B_all_yr,
        'cb': cb,
        'L': L,
        'L_net': L_net,
        'sccr_a': sccr_a,
    }


def main():
    print("=" * 60)
    print("SCCR v2.1.3 SENSITIVITY ANALYSIS")
    print("=" * 60)

    spec = load_spec(SPEC_PATH)
    q = spec['quantities']
    capture = load_capture(CAPTURE_PATH)

    # Baseline values
    C0 = q['C']['value']      # 925 USD/year
    N0 = q['N']['value']      # 26,586 nodes
    B0 = q['B_block']['value']  # 1,500,000 bytes
    T0 = q['T']['value']      # 10 years

    # Baseline fee (average from capture)
    fee_usds = [(e.get('avgFees', 0) / 1e8) * e.get('USD', 0)
                for e in capture if e.get('avgFees') and e.get('USD')]
    fee_avg = sum(fee_usds) / len(fee_usds)
    fee_min = min(fee_usds)
    fee_max = max(fee_usds)

    print(f"\nBaseline: C=${C0}/yr, N={N0:,} nodes, B_block={B0:,} bytes, T={T0}yr")
    print(f"Baseline fee: avg=${fee_avg:.2f}, min=${fee_min:.2f}, max=${fee_max:.2f}")

    baseline = compute_sccr_a(C0, N0, B0, fee_avg)
    print(f"\nBaseline SCCR-A: {baseline['sccr_a']:.6f} (L_net=${baseline['L_net']:.4f})")

    # ---- Sensitivity 1: N (node count) ----
    print("\n--- Sensitivity: N (node count) ---")
    n_values = [10000, 20000, 26586, 50000, 75000, 100000]
    for n in n_values:
        r = compute_sccr_a(C0, n, B0, fee_avg)
        factor = r['sccr_a'] / baseline['sccr_a']
        print(f"  N={n:,}: SCCR-A={r['sccr_a']:.4f} (factor={factor:.2f}x, L_net=${r['L_net']:.2f})")

    # ---- Sensitivity 2: C (node operating cost) ----
    print("\n--- Sensitivity: C (annual node cost) ---")
    c_values = [500, 700, 925, 1200, 1500]
    for c in c_values:
        r = compute_sccr_a(c, N0, B0, fee_avg)
        factor = r['sccr_a'] / baseline['sccr_a']
        print(f"  C=${c}/yr: SCCR-A={r['sccr_a']:.4f} (factor={factor:.2f}x, L_net=${r['L_net']:.2f})")

    # ---- Sensitivity 3: B_block (block size) ----
    print("\n--- Sensitivity: B_block (average block size) ---")
    b_values = [500000, 1000000, 1500000, 2000000, 3000000]
    for b in b_values:
        r = compute_sccr_a(C0, N0, b, fee_avg)
        factor = r['sccr_a'] / baseline['sccr_a']
        print(f"  B_block={b:,} bytes: SCCR-A={r['sccr_a']:.4f} (factor={factor:.2f}x, L_net=${r['L_net']:.2f})")

    # ---- Sensitivity 4: Fee revenue ----
    print("\n--- Sensitivity: fee_USD per block ---")
    fee_values = [fee_min, fee_avg, fee_max, fee_avg * 0.5, fee_avg * 2.0]
    for f in fee_values:
        r = compute_sccr_a(C0, N0, B0, f)
        factor = r['sccr_a'] / baseline['sccr_a']
        print(f"  fee=${f:.2f}/block: SCCR-A={r['sccr_a']:.4f} (factor={factor:.2f}x)")

    # ---- Sensitivity 5: Combined extreme scenarios ----
    print("\n--- Sensitivity: Combined scenarios ---")
    scenarios = [
        ("Conservative (high cost, many nodes, small blocks)",
         1500, 100000, 500000, fee_avg),
        ("Favorable (low cost, few nodes, large blocks)",
         500, 10000, 3000000, fee_avg),
        ("Low fee environment",
         C0, N0, B0, fee_avg * 0.3),
        ("High fee environment",
         C0, N0, B0, fee_avg * 3.0),
    ]
    for name, c, n, b, f in scenarios:
        r = compute_sccr_a(c, n, b, f)
        factor = r['sccr_a'] / baseline['sccr_a']
        print(f"  {name}: SCCR-A={r['sccr_a']:.4f} (factor={factor:.2f}x, L_net=${r['L_net']:.2f})")

    # ---- Sensitivity 6: T (storage horizon) ----
    print("\n--- Sensitivity: T (storage horizon) ---")
    print("  NOTE: T does NOT enter SCCR-A calculation (cb is horizon-free)")
    print("  T only affects L if computing lifetime cost (L * T), not annual L_net")
    print("  SCCR-A is unchanged by T: SCCR-A =", round(baseline['sccr_a'], 6))

    # Save outputs
    output = {
        'baseline': {
            'C': C0,
            'N': N0,
            'B_block': B0,
            'T': T0,
            'fee_avg': fee_avg,
            'fee_min': fee_min,
            'fee_max': fee_max,
            'sccr_a': baseline['sccr_a'],
            'l_net': baseline['L_net'],
        },
        'sensitivity_n': [
            {'N': n, 'sccr_a': compute_sccr_a(C0, n, B0, fee_avg)['sccr_a'],
             'l_net': compute_sccr_a(C0, n, B0, fee_avg)['L_net'],
             'factor': compute_sccr_a(C0, n, B0, fee_avg)['sccr_a'] / baseline['sccr_a']}
            for n in n_values
        ],
        'sensitivity_c': [
            {'C': c, 'sccr_a': compute_sccr_a(c, N0, B0, fee_avg)['sccr_a'],
             'l_net': compute_sccr_a(c, N0, B0, fee_avg)['L_net'],
             'factor': compute_sccr_a(c, N0, B0, fee_avg)['sccr_a'] / baseline['sccr_a']}
            for c in c_values
        ],
        'sensitivity_b': [
            {'B_block': b, 'sccr_a': compute_sccr_a(C0, N0, b, fee_avg)['sccr_a'],
             'l_net': compute_sccr_a(C0, N0, b, fee_avg)['L_net'],
             'factor': compute_sccr_a(C0, N0, b, fee_avg)['sccr_a'] / baseline['sccr_a']}
            for b in b_values
        ],
        'sensitivity_fee': [
            {'fee_usd': f, 'sccr_a': compute_sccr_a(C0, N0, B0, f)['sccr_a'],
             'factor': compute_sccr_a(C0, N0, B0, f)['sccr_a'] / baseline['sccr_a']}
            for f in fee_values
        ],
        't_sensitivity_note': "T does NOT enter SCCR-A calculation (cb is horizon-free)",
    }

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, 'w') as f:
        json.dump(output, f, indent=2)

    print(f"\nOutput written to: {OUTPUT_PATH}")
    return 0


if __name__ == '__main__':
    sys.exit(main())