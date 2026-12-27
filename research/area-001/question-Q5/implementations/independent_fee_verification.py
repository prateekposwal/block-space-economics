#!/usr/bin/env python3
"""
SCCR v2.1.3 — Q5 Independent Fee Revenue Verification

This is a STANDALONE implementation that does NOT import or reuse any existing
reproduction code (reproduce_sccr.py, reproduce_sccr.c, storage-ratio.js).
It reads model-spec.json and the frozen fee capture independently and recomputes
fee revenue per block, SCCR-A, and statistical distributions.

PURPOSE: Independent validation of the SCCR v2.1.3 correction for Q5.
METHOD: Read spec JSON, read frozen capture, compute per-block fee revenue,
compute SCCR-A per block, compute statistical distributions.

OUTPUTS:
  - research/area-001/question-Q5/outputs/validated_fee_dataset.json
  - research/area-001/question-Q5/outputs/statistical_analysis.json
"""

import json
import math
import os
import statistics
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
Q5_DIR = os.path.dirname(SCRIPT_DIR)
AREA_DIR = os.path.dirname(Q5_DIR)
RESEARCH_DIR = os.path.dirname(AREA_DIR)
REPO_ROOT = os.path.dirname(RESEARCH_DIR)
SPEC_PATH = os.path.join(REPO_ROOT, 'research', 'model-spec.json')
CAPTURE_PATH = os.path.join(REPO_ROOT, 'research', 'reproduce', 'input', 'fee_history_capture.json')
OUTPUT_DATASET = os.path.join(SCRIPT_DIR, '..', '..', 'outputs', 'validated_fee_dataset.json')
OUTPUT_STATS = os.path.join(SCRIPT_DIR, '..', '..', 'outputs', 'statistical_analysis.json')


def load_spec(path):
    """Load model-spec.json independently."""
    with open(path, 'r') as f:
        spec = json.load(f)
    assert spec.get('schema') == 'bsahi.model-spec/1', f"Unexpected schema: {spec.get('schema')}"
    assert spec.get('version') == '2.1.3', f"Unexpected version: {spec.get('version')}"
    return spec['quantities']


def load_capture(path):
    """Load frozen fee capture independently."""
    with open(path, 'r') as f:
        capture = json.load(f)
    assert isinstance(capture, list), "Capture must be a list"
    assert len(capture) > 0, "Capture must not be empty"
    return capture


def compute_fee_revenue(cfg, capture):
    """
    Compute fee revenue per block and SCCR-A from scratch.

    Formula:
      fee_usd = avgFees_sats / 1e8 * USD_price
      L_net = C * N / R_blocks   (annual network storage cost per block)
      SCCR-A = fee_usd / L_net

    No imports from existing reproduction code. All calculations derived
    from model-spec.json quantities.
    """
    # Extract scalar values from spec quantities dict
    C = cfg['C']['value']           # USD/year
    N = cfg['N']['value']           # nodes
    B_block = cfg['B_block']['value']  # bytes

    # Derived quantities
    R_blocks = 365.25 * 24 * 6          # blocks/year
    B_all_yr = B_block * R_blocks       # bytes/year
    cb = C / B_all_yr                   # USD/byte (years cancel)
    L = cb * B_block                    # USD/block (annual storage cost per node)
    L_net = L * N                       # USD/block (annual network cost)

    # Dimensional consistency assertions
    assert abs(R_blocks - 52596) < 0.01, f"R_blocks mismatch: {R_blocks}"
    assert abs(B_all_yr - 78894000000.0) < 1.0, f"B_all_yr mismatch: {B_all_yr}"
    assert abs(cb - 1.17246e-08) < 1e-12, f"cb mismatch: {cb}"
    assert abs(L - 0.0175869) < 1e-7, f"L mismatch: {L}"
    assert abs(L_net - 467.5653) < 0.01, f"L_net mismatch: {L_net}"

    # Per-block computation
    results = []
    for entry in capture:
        height = entry.get('avgHeight')
        timestamp = entry.get('timestamp')
        avgFees_sats = entry.get('avgFees', 0)
        usd_price = entry.get('USD')

        # Skip entries with missing fee or price data
        if not avgFees_sats or not usd_price:
            continue

        # fee_usd = avgFees_sats / 1e8 * usd_price
        # Transaction fees only — does NOT include block subsidy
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

    return results, L_net, cb, R_blocks, B_block, L


def compute_statistics(results, B_block):
    """Compute statistical analysis of fee revenue and SCCR-A."""
    if not results:
        return None

    fee_usds = [r['fee_usd'] for r in results]
    sccr_as = [r['sccr_a'] for r in results]
    n = len(fee_usds)

    # Fee revenue statistics
    fee_stats = {
        'n': n,
        'mean': sum(fee_usds) / n,
        'median': statistics.median(fee_usds),
        'min': min(fee_usds),
        'max': max(fee_usds),
        'std_dev': statistics.stdev(fee_usds) if n > 1 else 0.0,
        'variance': statistics.variance(fee_usds) if n > 1 else 0.0,
    }

    # Percentiles for fee_usd
    sorted_fees = sorted(fee_usds)
    fee_stats['p10'] = sorted_fees[int(n * 0.10)]
    fee_stats['p25'] = sorted_fees[int(n * 0.25)]
    fee_stats['p50'] = sorted_fees[int(n * 0.50)]
    fee_stats['p75'] = sorted_fees[int(n * 0.75)]
    fee_stats['p90'] = sorted_fees[int(n * 0.90)]
    fee_stats['p95'] = sorted_fees[int(n * 0.95)]
    fee_stats['p99'] = sorted_fees[int(n * 0.99)]

    # SCCR-A statistics
    sorted_sccr = sorted(sccr_as)
    sccr_stats = {
        'n': n,
        'mean': sum(sccr_as) / n,
        'median': statistics.median(sccr_as),
        'min': min(sccr_as),
        'max': max(sccr_as),
        'std_dev': statistics.stdev(sccr_as) if n > 1 else 0.0,
        'variance': statistics.variance(sccr_as) if n > 1 else 0.0,
    }
    sccr_stats['p10'] = sorted_sccr[int(n * 0.10)]
    sccr_stats['p25'] = sorted_sccr[int(n * 0.25)]
    sccr_stats['p50'] = sorted_sccr[int(n * 0.50)]
    sccr_stats['p75'] = sorted_sccr[int(n * 0.75)]
    sccr_stats['p90'] = sorted_sccr[int(n * 0.90)]
    sccr_stats['p95'] = sorted_sccr[int(n * 0.95)]
    sccr_stats['p99'] = sorted_sccr[int(n * 0.99)]

    # Below 1x analysis
    below_1x = [r for r in results if r['below_1x']]
    above_1x = [r for r in results if r['sccr_a'] >= 1.0]

    # Fee concentration analysis
    sorted_by_fee = sorted(results, key=lambda r: r['fee_usd'], reverse=True)
    total_fee = sum(fee_usds)

    # Top 10% of blocks by fee revenue
    top_10pct_count = max(1, int(n * 0.10))
    top_10pct_fee = sum(r['fee_usd'] for r in sorted_by_fee[:top_10pct_count])
    top_10pct_fee_pct = (top_10pct_fee / total_fee * 100) if total_fee > 0 else 0

    # Top 5% of blocks by fee revenue
    top_5pct_count = max(1, int(n * 0.05))
    top_5pct_fee = sum(r['fee_usd'] for r in sorted_by_fee[:top_5pct_count])
    top_5pct_fee_pct = (top_5pct_fee / total_fee * 100) if total_fee > 0 else 0

    # Top 1% of blocks by fee revenue
    top_1pct_count = max(1, int(n * 0.01))
    top_1pct_fee = sum(r['fee_usd'] for r in sorted_by_fee[:top_1pct_count])
    top_1pct_fee_pct = (top_1pct_fee / total_fee * 100) if total_fee > 0 else 0

    # Bottom 50% of blocks by fee revenue
    bottom_50pct_count = int(n * 0.50)
    bottom_50pct_fee = sum(r['fee_usd'] for r in sorted_by_fee[-bottom_50pct_count:])
    bottom_50pct_fee_pct = (bottom_50pct_fee / total_fee * 100) if total_fee > 0 else 0

    # Fee coefficient of variation
    fee_cv = fee_stats['std_dev'] / fee_stats['mean'] if fee_stats['mean'] > 0 else 0

    # Block utilisation proxy: fee per byte (using B_block as representative)
    # fee_per_byte = avgFees_sats / B_block
    fee_per_byte_values = [r['avgFees_sats'] / B_block for r in results]
    fee_per_byte_stats = {
        'mean': sum(fee_per_byte_values) / n,
        'median': statistics.median(fee_per_byte_values),
        'min': min(fee_per_byte_values),
        'max': max(fee_per_byte_values),
    }

    return {
        'fee_stats': fee_stats,
        'sccr_stats': sccr_stats,
        'below_1x_count': len(below_1x),
        'below_1x_pct': len(below_1x) / n * 100,
        'above_1x_count': len(above_1x),
        'above_1x_pct': len(above_1x) / n * 100,
        'top_10pct_fee_pct': top_10pct_fee_pct,
        'top_5pct_fee_pct': top_5pct_fee_pct,
        'top_1pct_fee_pct': top_1pct_fee_pct,
        'bottom_50pct_fee_pct': bottom_50pct_fee_pct,
        'fee_cv': fee_cv,
        'fee_per_byte_stats': fee_per_byte_stats,
        'top_10pct_blocks': [r['height'] for r in sorted_by_fee[:top_10pct_count]],
        'bottom_50pct_blocks': [r['height'] for r in sorted_by_fee[-bottom_50pct_count:]],
    }


def main():
    print("=" * 60)
    print("SCCR v2.1.3 — Q5 Independent Fee Revenue Verification")
    print("=" * 60)

    # Load spec and capture
    spec_q = load_spec(SPEC_PATH)
    capture = load_capture(CAPTURE_PATH)

    print(f"\nSpec version: v2.1.3")
    print(f"Capture blocks: {len(capture)}")
    print(f"Height range: {capture[0]['avgHeight']} → {capture[-1]['avgHeight']}")

    # Compute independently
    results, L_net, cb, R_blocks, B_block, L = compute_fee_revenue(spec_q, capture)
    stats = compute_statistics(results, B_block)

    print("\n--- INDEPENDENTLY COMPUTED DERIVED QUANTITIES ---")
    print(f"R_blocks (blocks/year): {R_blocks:.2f}")
    print(f"cb (USD/byte): {cb:.6e}")
    print(f"L_net (USD/block): {L_net:.6f}")

    print("\n--- FEE REVENUE STATISTICS ---")
    fs = stats['fee_stats']
    print(f"Blocks processed: {fs['n']}")
    print(f"Mean fee_USD/block: ${fs['mean']:.2f}")
    print(f"Median fee_USD/block: ${fs['median']:.2f}")
    print(f"Min fee_USD/block: ${fs['min']:.2f}")
    print(f"Max fee_USD/block: ${fs['max']:.2f}")
    print(f"Std dev: ${fs['std_dev']:.2f}")
    print(f"Coefficient of variation: {stats['fee_cv']:.4f}")
    print(f"P10: ${fs['p10']:.2f}")
    print(f"P25: ${fs['p25']:.2f}")
    print(f"P50: ${fs['p50']:.2f}")
    print(f"P75: ${fs['p75']:.2f}")
    print(f"P90: ${fs['p90']:.2f}")
    print(f"P95: ${fs['p95']:.2f}")
    print(f"P99: ${fs['p99']:.2f}")

    print("\n--- SCCR-A STATISTICS ---")
    ss = stats['sccr_stats']
    print(f"Mean SCCR-A: {ss['mean']:.6f}")
    print(f"Median SCCR-A: {ss['median']:.6f}")
    print(f"Min SCCR-A: {ss['min']:.6f}")
    print(f"Max SCCR-A: {ss['max']:.6f}")
    print(f"Std dev: {ss['std_dev']:.6f}")
    print(f"P10: {ss['p10']:.6f}")
    print(f"P25: {ss['p25']:.6f}")
    print(f"P50: {ss['p50']:.6f}")
    print(f"P75: {ss['p75']:.6f}")
    print(f"P90: {ss['p90']:.6f}")
    print(f"P95: {ss['p95']:.6f}")
    print(f"P99: {ss['p99']:.6f}")

    print("\n--- FEE CONCENTRATION ---")
    print(f"Top 10% of blocks: {stats['top_10pct_fee_pct']:.1f}% of total fee revenue")
    print(f"Top 5% of blocks: {stats['top_5pct_fee_pct']:.1f}% of total fee revenue")
    print(f"Top 1% of blocks: {stats['top_1pct_fee_pct']:.1f}% of total fee revenue")
    print(f"Bottom 50% of blocks: {stats['bottom_50pct_fee_pct']:.1f}% of total fee revenue")

    print("\n--- BELOW 1X ANALYSIS ---")
    print(f"Blocks below 1x: {stats['below_1x_count']}/{fs['n']} ({stats['below_1x_pct']:.1f}%)")
    print(f"Blocks above 1x: {stats['above_1x_count']}/{fs['n']} ({stats['above_1x_pct']:.1f}%)")

    print("\n--- COMPARISON vs PUBLISHED REFERENCE ---")
    print(f"Published avg SCCR-A: 2.896450")
    print(f"Independent avg SCCR-A: {ss['mean']:.6f}")
    print(f"Difference: {abs(ss['mean'] - 2.896450):.6f}")
    print(f"Published below_1x: 17/155 (10.97%)")
    print(f"Independent below_1x: {stats['below_1x_count']}/{fs['n']} ({stats['below_1x_pct']:.1f}%)")

    # Assertions
    assert abs(ss['mean'] - 2.896450) < 0.001, f"Avg SCCR mismatch: {ss['mean']}"
    assert abs(stats['below_1x_pct'] - 10.97) < 0.5, f"Below 1x pct mismatch: {stats['below_1x_pct']}"
    assert stats['below_1x_count'] == 17, f"Below 1x count mismatch: {stats['below_1x_count']}"
    print("\n✓ ALL INDEPENDENT VERIFICATION ASSERTIONS PASSED")

    # Save outputs
    os.makedirs(os.path.dirname(OUTPUT_DATASET), exist_ok=True)

    output_dataset = {
        'spec_version': '2.1.3',
        'capture_path': CAPTURE_PATH,
        'capture_blocks': len(capture),
        'height_range': [capture[0]['avgHeight'], capture[-1]['avgHeight']],
        'timestamp_range': [capture[0]['timestamp'], capture[-1]['timestamp']],
        'derived_quantities': {
            'R_blocks': R_blocks,
            'B_all_yr': B_block * R_blocks,
            'cb': cb,
            'L': L,
            'L_net': L_net,
        },
        'fee_stats': fs,
        'sccr_stats': ss,
        'below_1x_count': stats['below_1x_count'],
        'below_1x_pct': stats['below_1x_pct'],
        'above_1x_count': stats['above_1x_count'],
        'above_1x_pct': stats['above_1x_pct'],
        'top_10pct_fee_pct': stats['top_10pct_fee_pct'],
        'top_5pct_fee_pct': stats['top_5pct_fee_pct'],
        'top_1pct_fee_pct': stats['top_1pct_fee_pct'],
        'bottom_50pct_fee_pct': stats['bottom_50pct_fee_pct'],
        'fee_cv': stats['fee_cv'],
        'top_10pct_blocks': stats['top_10pct_blocks'],
        'bottom_50pct_blocks': stats['bottom_50pct_blocks'],
        'per_block': results,
        'method': 'independent_implementation_no_imports_from_existing_code',
    }

    with open(OUTPUT_DATASET, 'w') as f:
        json.dump(output_dataset, f, indent=2)

    print(f"\nOutput written to: {OUTPUT_DATASET}")

    # Save statistical analysis
    os.makedirs(os.path.dirname(OUTPUT_STATS), exist_ok=True)
    with open(OUTPUT_STATS, 'w') as f:
        json.dump(stats, f, indent=2)
    print(f"Output written to: {OUTPUT_STATS}")
    return 0


if __name__ == '__main__':
    sys.exit(main())