#!/usr/bin/env python3
"""Check the finite-order boundary for inaccessible global control dephasing."""

from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from math import sqrt
from pathlib import Path

import numpy as np


TOL = 2e-11


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def exact_boundary_side(d, orders, visibility):
    """Return -1 inside, 0 on the Bell bound, or 1 outside, with rational arithmetic."""
    dimension_squared = d**2
    offset = dimension_squared - 1
    effective_count = orders - 1
    good = 1 + visibility * effective_count
    bad = dimension_squared * (1 - visibility) * effective_count
    difference = good - offset**2 - bad
    if difference < 0:
        return -1
    comparison = difference**2 - 4 * offset**2 * bad
    return int(comparison > 0) - int(comparison < 0)


def exact_checks():
    cases = [
        (2, 18, Fraction(416, 425)),
        (2, 26, Fraction(24, 25)),
        (3, 122, Fraction(120, 121)),
        (4, 362, Fraction(360, 361)),
    ]
    for d in range(2, 9):
        endpoint = (d**2 - 1)**2
        require(exact_boundary_side(d, 1, Fraction(1)) == -1, 'Single-order endpoint')
        require(exact_boundary_side(d, endpoint - 1, Fraction(1)) == -1,
                'Ideal visibility below endpoint')
        require(exact_boundary_side(d, endpoint, Fraction(1)) == 0, 'Ideal endpoint')
        require(exact_boundary_side(d, endpoint + 1, Fraction(1)) == 1,
                'Ideal visibility past endpoint')
        orders = 10 * endpoint
        require(exact_boundary_side(d, orders, Fraction(0)) == -1, 'Complete dephasing')
        require(exact_boundary_side(d, orders, Fraction(d**2, d**2 + 1)) == -1,
                'Finite order at the limiting ceiling')

    records = []
    perturbation = Fraction(1, 1_000_000)
    for d, orders, critical in cases:
        for offset, expected in ((-perturbation, -1), (Fraction(0), 0), (perturbation, 1)):
            require(exact_boundary_side(d, orders, critical + offset) == expected,
                    f'Exact boundary sign failed for d={d}, N={orders}')
        records.append({'dimension': d, 'orders': orders, 'exact_boundary': str(critical)})
    return records


def qubit_order_count_checks():
    cases = [
        (Fraction(1), 10),
        (Fraction(9, 10), 88),
        (Fraction(81, 100), 11263),
    ]
    records = []
    for visibility, first_outside in cases:
        require(exact_boundary_side(2, first_outside - 1, visibility) <= 0,
                f'Previous qubit count should be antidegradable at v={visibility}')
        require(exact_boundary_side(2, first_outside, visibility) == 1,
                f'First qubit count should be outside the boundary at v={visibility}')
        records.append({'visibility': str(visibility), 'first_order_count': first_outside})
    return records


def critical_visibility(d, orders):
    dimension_squared = d**2
    offset = dimension_squared - 1
    if orders <= offset**2:
        return 1.0
    denominator = sqrt((dimension_squared + 1) * orders - offset**2) + offset * d
    root = (orders - offset**2) / denominator
    return 1 - root**2 / (orders - 1)


def bell_operators(d):
    vector = np.eye(d).reshape(-1) / sqrt(d)
    phi = np.outer(vector, vector)
    first = np.kron(phi, np.eye(d))
    swap = np.eye(d**3).reshape(d, d, d, d**3).transpose(0, 2, 1, 3)
    swap = swap.reshape(d**3, d**3)
    second = swap @ first @ swap
    return phi, first, second, swap


def trace_last(matrix, d):
    tensor = matrix.reshape(d, d, d, d, d, d)
    return np.trace(tensor, axis1=2, axis2=5).reshape(d**2, d**2)


def flagged_blocks(phi, d, orders, visibility):
    identity = np.eye(d**2)
    denominator = orders * d**2
    return ((identity + visibility * (orders - 1) * phi) / denominator,
            (orders - 1) * (identity - visibility * phi) / denominator)


def cross_sector(first, second, d, good_fraction, bad_fraction):
    identity = np.eye(d**3)
    overlap = 1 / d
    complement = 1 - overlap**2
    union = (first + second - first @ second - second @ first) / complement
    kernel = (identity - union) / (d**3 - 2 * d)

    # Map the range of the second Bell projector into its orthogonal complement.
    transfer = (identity - second) @ first @ second / (overlap * sqrt(complement))
    extremal_map = sqrt(bad_fraction) * second + sqrt(1 - bad_fraction) * transfer
    extremal = extremal_map @ extremal_map.T / d
    maximum_good = np.trace(first @ extremal)

    # This state has Bell fractions zero and 1 - overlap**2. Mixing with the
    # shared kernel keeps its first Bell fraction zero while matching the second.
    zero_good = (identity - first) @ second @ (identity - first) / (d * complement)
    low_weight = bad_fraction / complement
    minimum = low_weight * zero_good + (1 - low_weight) * kernel
    fraction = good_fraction / maximum_good
    require(-TOL <= fraction <= 1 + TOL, 'Requested cross-sector Bell pair is infeasible')
    return fraction * extremal + (1 - fraction) * minimum, kernel


def primal_check(phi, first, second, swap, d, orders, visibility):
    expected = flagged_blocks(phi, d, orders, visibility)
    good, bad = expected
    good_mass = np.trace(good)
    good_fraction = np.trace(phi @ good) / good_mass
    bad_fraction = np.trace(phi @ bad) / good_mass
    cross, kernel = cross_sector(first, second, d, good_fraction, bad_fraction)
    both_good = np.zeros_like(first)
    good_bad = good_mass * cross
    bad_good = swap @ good_bad @ swap
    both_bad = (1 - 2 * good_mass) * kernel
    sectors = (both_good, good_bad, bad_good, both_bad)

    left = (trace_last(both_good + good_bad, d), trace_last(bad_good + both_bad, d))
    right = (trace_last(swap @ (both_good + bad_good) @ swap, d),
             trace_last(swap @ (good_bad + both_bad) @ swap, d))
    reference = np.trace(sum(left).reshape(d, d, d, d), axis1=1, axis2=3)
    errors = {
        'first_receiver_marginals': max(np.linalg.norm(x-y) for x, y in zip(left, expected)),
        'second_receiver_marginals': max(np.linalg.norm(x-y) for x, y in zip(right, expected)),
        'reference_marginal': np.linalg.norm(reference - np.eye(d) / d),
        'normalization': abs(sum(np.trace(sector) for sector in sectors) - 1),
        'swap_invariance': np.linalg.norm(both_bad - swap @ both_bad @ swap),
    }
    min_eigenvalue = min(np.linalg.eigvalsh(sector)[0] for sector in sectors)
    require(min_eigenvalue >= -TOL, f'Negative Choi extension sector for d={d}, N={orders}')
    require(max(errors.values()) <= TOL, f'Wrong Choi extension marginal for d={d}, N={orders}')
    return {'maximum_error': float(max(errors.values())),
            'min_sector_eigenvalue': float(min_eigenvalue)}


def dual_gap(phi, first, second, d, orders, visibility):
    """Verify a supporting Bell inequality by diagonalizing the explicit matrix."""
    good, bad = flagged_blocks(phi, d, orders, visibility)
    good_mass = np.trace(good)
    good_weight = np.trace(phi @ good)
    bad_weight = np.trace(phi @ bad)
    ratio = bad_weight / good_mass
    overlap = 1 / d
    orthogonal = sqrt(1 - overlap**2)
    # Pick a candidate coefficient using the ellipse tangent. Validity is checked
    # by the operator norms below, so no formula for the dual spectrum is needed.
    slope = (overlap * sqrt(ratio) + orthogonal * sqrt(1 - ratio))
    slope *= overlap / sqrt(ratio) - orthogonal / sqrt(1 - ratio)
    require(slope >= 0, 'Bell witness must discount the bad Bell weight')

    same_flag_bound = np.linalg.eigvalsh((first + second) / 2)[-1]
    cross_bound = np.linalg.eigvalsh(first - slope * second)[-1]
    return float(good_weight - slope * bad_weight
                 - good_mass * max(same_flag_bound, cross_bound))


def matrix_checks():
    fixtures = {
        2: (10, 18, 9000),
        3: (65, 128, 64000),
        4: (226, 450, 225000),
    }
    records = []
    for d, counts in fixtures.items():
        phi, first, second, swap = bell_operators(d)
        for orders in counts:
            critical = critical_visibility(d, orders)
            step = min(1e-4, (1 - critical) / 10)
            below_boundary = primal_check(phi, first, second, swap, d, orders, critical - step)
            on_boundary = primal_check(phi, first, second, swap, d, orders, critical)
            at_gap = dual_gap(phi, first, second, d, orders, critical)
            above_gap = dual_gap(phi, first, second, d, orders, critical + step)
            require(abs(at_gap) <= TOL, f'Bell inequality is not tight for d={d}, N={orders}')
            require(above_gap > TOL, f'Bell witness did not exclude extension for d={d}, N={orders}')
            records.append({
                'dimension': d,
                'orders': orders,
                'boundary': critical,
                'visibility_perturbation': step,
                'primal_below': below_boundary,
                'primal_at_boundary': on_boundary,
                'dual_gap_at_boundary': at_gap,
                'dual_gap_above': above_gap,
            })
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, help='Write the verification report as JSON')
    args = parser.parse_args()
    report = {
        'status': 'passed',
        'tolerance': TOL,
        'numpy_version': np.__version__,
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'exact_rational_checks': exact_checks(),
        'qubit_order_count_checks': qubit_order_count_checks(),
        'matrix_checks': matrix_checks(),
    }
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(f"PASS: {len(report['exact_rational_checks'])} exact interior boundaries and "
          f"{len(report['matrix_checks'])} sets of primal and dual matrix checks.")


if __name__ == '__main__':
    main()
