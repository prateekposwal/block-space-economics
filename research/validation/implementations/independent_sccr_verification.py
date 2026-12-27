#!/usr/bin/env python3
"""
SCCR v2.1.3 INDEPENDENT VERIFICATION IMPLEMENTATION

This is a STANDALONE implementation that does NOT import or reuse any existing
reproduction code (reproduce_sccr.py, reproduce_sccr.c, storage-ratio.js).
It reads model-spec.json and the frozen fee capture independently and recomputes
SCCR-A from first principles.

PURPOSE: Independent validation of the SCCR v2.1.3 correction.
METHOD: Read spec JSON, compute derived quantities, compute per-block SCCR-A,
compare against published results.

OUTPUTS:
  - research/validation/outputs/independent_computation.json
  - research/validation/reports/validation_report.md
"""

import json
import math
import sys
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
VALIDATION_DIR = os.path.dirname(SCRIPT_DIR)
RESEARCH_DIR = os.path.dirname(VALIDATION_DIR)
REPO_ROOT = os.path.dirname(RESEARCH_DIR)
SPEC_PATH = os.path.join(REPO_ROOT, 'research', 'model-spec.json')
CAPTURE_PATH = os.path.join(REPO_ROOT, 'research', 'reproduce', 'input', 'fee_history_capture.json')
OUTPUT_PATH = os.path.join(REPO_ROOT, 'research', 'validation', 'outputs', 'independent_computation.json')


def load_spec(path):
    """Load and validate model-spec.json independently."""
    with open(path, 'r') as f:
        spec = json.load(f)

    # Validate schema
    assert spec.get('schema') == 'bsahi.model-spec/1', f"Unexpected schema: {spec.get('schema')}"
    assert spec.get('version') == '2.1.3', f"Unexpected version: {spec.get('version')}"

    q = spec['quantities']
    return spec, q


def load_capture(path):
    """Load frozen fee capture independently."""
    with open(path, 'r') as f:
        capture = json.load(f)
    assert isinstance(capture, list), "Capture must be a list"
    assert len(capture) > 0, "Capture must not be empty"
    return capture


def compute_independent(spec_q, capture):
    """
    Compute SCCR-A from scratch using ONLY the formulas documented in model-spec.json.

    No imports from existing reproduction code. All calculations are
    independently derived from the spec quantities.
    """
    # --- Extract canonical inputs ---
    C = spec_q['C']['value']           # USD/year
    N = spec_q['N']['value']           # nodes
    T = spec_q['T']['value']           # years (storage horizon, NOT used in SCCR-A denominator)
    B_block = spec_q['B_block']['value']  # bytes

    # --- Derived quantities (independently computed) ---
    R_blocks = 365.25 * 24 * 6         # blocks/year
    B_all_yr = B_block * R_blocks      # bytes/year
    cb = C / B_all_yr                  # USD/byte (years cancel)
    L = cb * B_block                   # USD/block (annual, NOT lifetime)
    L_net = L * N                      # USD/block (annual network cost)

    # Dimensional consistency checks (assertions)
    assert abs(R_blocks - 52596) < 0.01, f"R_blocks mismatch: {R_blocks}"
    assert abs(B_all_yr - 78894000000.0) < 1.0, f"B_all_yr mismatch: {B_all_yr}"
    assert abs(cb - 1.17246e-08) < 1e-12, f"cb mismatch: {cb}"
    assert abs(L - 0.0175869) < 1e-7, f"L mismatch: {L}"
    assert abs(L_net - 467.5653) < 0.01, f"L_net mismatch: {L_net}"

    # --- Per-block SCCR-A computation ---
    results = []
    for entry in capture:
        height = entry.get('avgHeight')
        timestamp = entry.get('timestamp')
        avgFees_sats = entry.get('avgFees', 0)
        usd_price = entry.get('USD')

        # Skip entries with missing price (fee leg uncomputable)
        if not avgFees_sats or not usd_price:
            continue

        # fee_usd = avgFees_sats / 1e8 * usd_price
        fee_usd = (avgFees_sats / 1e8) * usd_price

        # SCCR-A = fee_usd / L_net
        sccr_a = fee_usd / L_net

        results.append({
            'height': height,
            'timestamp': timestamp,
            'avgFees_sats': avgFees_sats,
            'usd_price': usd_price,
            'fee_usd': fee_usd,
            'l_net_usd': L_net,
            'sccr_a': sccr_a,
            'below_1x': sccr_a < 1.0,
        })

    # --- Summary statistics ---
    ratios = [r['sccr_a'] for r in results]
    n_blocks = len(ratios)
    avg_sccr = sum(ratios) / n_blocks if n_blocks > 0 else 0.0
    min_sccr = min(ratios) if ratios else 0.0
    max_sccr = max(ratios) if ratios else 0.0
    below_1x_count = sum(1 for r in ratios if r < 1.0)
    below_1x_pct = (below_1x_count / n_blocks * 100) if n_blocks > 0 else 0.0

    summary = {
        'n_blocks': n_blocks,
        'avg_sccr': round(avg_sccr, 6),
        'min_sccr': round(min_sccr, 6),
        'max_sccr': round(max_sccr, 6),
        'below_1x_count': below_1x_count,
        'below_1x_pct': round(below_1x_pct, 2),
        'l_net_usd': round(L_net, 6),
        'cb_usd_per_byte': cb,
        'l_usd_per_block': round(L, 6),
        'r_blocks': R_blocks,
        'b_all_yr_bytes_per_year': B_all_yr,
    }

    return summary, results, {
        'C': C,
        'N': N,
        'T': T,
        'B_block': B_block,
        'cb': cb,
        'L': L,
        'L_net': L_net,
        'R_blocks': R_blocks,
        'B_all_yr': B_all_yr,
    }


def main():
    print("=" * 60)
    print("SCCR v2.1.3 INDEPENDENT VERIFICATION")
    print("=" * 60)

    # Load spec and capture
    spec, spec_q = load_spec(SPEC_PATH)
    capture = load_capture(CAPTURE_PATH)

    print(f"\nSpec version: {spec['version']}")
    print(f"Capture blocks: {len(capture)}")

    # Compute independently
    summary, per_block, constants = compute_independent(spec_q, capture)

    print("\n--- INDEPENDENTLY COMPUTED DERIVED QUANTITIES ---")
    print(f"R_blocks (blocks/year): {constants['R_blocks']:.2f}")
    print(f"B_all_yr (bytes/year): {constants['B_all_yr']:,.0f}")
    print(f"cb (USD/byte): {constants['cb']:.6e}")
    print(f"L (USD/block): {constants['L']:.6f}")
    print(f"L_net (USD/block): {constants['L_net']:.6f}")

    print("\n--- SCCR-A RESULTS ---")
    print(f"Blocks processed: {summary['n_blocks']}")
    print(f"Avg SCCR-A: {summary['avg_sccr']:.6f}")
    print(f"Min SCCR-A: {summary['min_sccr']:.6f}")
    print(f"Max SCCR-A: {summary['max_sccr']:.6f}")
    print(f"Below 1x: {summary['below_1x_count']}/{summary['n_blocks']} ({summary['below_1x_pct']}%)")

    # Compare against published reference
    print("\n--- COMPARISON vs PUBLISHED REFERENCE ---")
    print(f"Published avg SCCR-A: 2.896450")
    print(f"Independent avg SCCR-A: {summary['avg_sccr']:.6f}")
    print(f"Difference: {abs(summary['avg_sccr'] - 2.896450):.6f}")
    print(f"Published below_1x: 17/155 (10.97%)")
    print(f"Independent below_1x: {summary['below_1x_count']}/{summary['n_blocks']} ({summary['below_1x_pct']}%)")

    # Assertions
    assert abs(summary['avg_sccr'] - 2.896450) < 0.001, f"Avg SCCR mismatch: {summary['avg_sccr']}"
    assert abs(summary['below_1x_pct'] - 10.97) < 0.5, f"Below 1x pct mismatch: {summary['below_1x_pct']}"
    assert summary['below_1x_count'] == 17, f"Below 1x count mismatch: {summary['below_1x_count']}"
    assert abs(summary['l_net_usd'] - 467.5653) < 0.01, f"L_net mismatch: {summary['l_net_usd']}"

    print("\n✓ ALL INDEPENDENT VERIFICATION ASSERTIONS PASSED")

    # Save outputs
    output = {
        'spec_version': spec['version'],
        'capture_path': CAPTURE_PATH,
        'n_blocks': len(capture),
        'constants': constants,
        'summary': summary,
        'per_block': per_block,
        'method': 'independent_implementation_no_imports_from_existing_code',
    }

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, 'w') as f:
        json.dump(output, f, indent=2)

    print(f"\nOutput written to: {OUTPUT_PATH}")
    return 0


if __name__ == '__main__':
    sys.exit(main())