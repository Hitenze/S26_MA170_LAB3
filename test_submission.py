"""
Test cases for Lab 03 (Real) - DO NOT MODIFY

Tests for functions:
- solve_blend
- solve_traffic
- residual_norm
"""

import pytest
import numpy as np
from submission import solve_blend, solve_traffic, residual_norm


# =============================================================================
# Tests for solve_blend
# =============================================================================


def test_blend_simple():
    """Test simple coffee blending problem."""
    # Blend $8/lb and $12/lb coffee to get $9.50/lb at 100 lbs total
    # 8*x + 12*y = 950 and x + y = 100
    # Solution: x = 62.5, y = 37.5
    amount1, amount2 = solve_blend(8.0, 12.0, 9.5, 100.0)
    assert amount1 == pytest.approx(62.5, rel=1e-9)
    assert amount2 == pytest.approx(37.5, rel=1e-9)


def test_blend_equal_amounts():
    """Test when equal amounts are needed."""
    # Blend $5/lb and $15/lb to get $10/lb at 100 lbs
    # Solution: x = 50, y = 50
    amount1, amount2 = solve_blend(5.0, 15.0, 10.0, 100.0)
    assert amount1 == pytest.approx(50.0, rel=1e-9)
    assert amount2 == pytest.approx(50.0, rel=1e-9)


def test_blend_verify_constraints():
    """Verify that the solution satisfies both constraints."""
    price1, price2 = 6.0, 14.0
    target_price, total = 8.0, 200.0
    amount1, amount2 = solve_blend(price1, price2, target_price, total)

    # Check total weight constraint
    assert amount1 + amount2 == pytest.approx(total, rel=1e-9)

    # Check average price constraint
    actual_price = (price1 * amount1 + price2 * amount2) / total
    assert actual_price == pytest.approx(target_price, rel=1e-9)


# =============================================================================
# Tests for solve_traffic
# =============================================================================


def test_traffic_simple():
    """Test simple 2-road conservation problem."""
    # System-level conservation + one measured road flow:
    # x0 + x1 = 100 (total inflow)
    # x0 = 40        (measured)
    # -> x1 = 60
    inflows = {0: 100.0}
    outflows = {1: 100.0}
    known = {0: 40.0}

    result = solve_traffic(inflows, outflows, known, 2)
    assert result is not None, "solve_traffic returned None (did you forget to return a value?)"
    result = np.asarray(result, dtype=float)
    assert result[0] == pytest.approx(40.0, rel=1e-9)
    assert result[1] == pytest.approx(60.0, rel=1e-9)


def test_traffic_balanced():
    """Test balanced traffic network."""
    # Two roads with known total flow
    inflows = {0: 200.0}
    outflows = {1: 200.0}
    known = {0: 100.0}

    result = solve_traffic(inflows, outflows, known, 2)
    assert result is not None, "solve_traffic returned None (did you forget to return a value?)"
    result = np.asarray(result, dtype=float)
    assert result[0] + result[1] == pytest.approx(200.0, rel=1e-9)


def test_traffic_three_roads_unique():
    """Test a 3-road case with enough measured constraints."""
    # x0 + x1 + x2 = 120
    # x0 = 30
    # x2 = 40
    # -> x1 = 50
    inflows = {0: 120.0}
    outflows = {1: 70.0, 2: 50.0}
    known = {0: 30.0, 2: 40.0}

    result = solve_traffic(inflows, outflows, known, 3)
    assert result is not None, "solve_traffic returned None (did you forget to return a value?)"
    result = np.asarray(result, dtype=float)
    assert result.shape == (3,)
    assert np.allclose(result, np.array([30.0, 50.0, 40.0]))


def test_traffic_requires_enough_constraints():
    """Underconstrained systems should raise ValueError."""
    inflows = {0: 100.0}
    outflows = {1: 100.0}
    known = {0: 40.0}  # Need 2 known constraints for n_roads=3

    with pytest.raises(ValueError):
        solve_traffic(inflows, outflows, known, 3)


def test_traffic_inflow_outflow_mismatch_raises():
    """Inflow/outflow mismatch should raise ValueError."""
    inflows = {0: 100.0}
    outflows = {1: 95.0}
    known = {0: 40.0}

    with pytest.raises(ValueError):
        solve_traffic(inflows, outflows, known, 2)


def test_traffic_known_index_out_of_range_raises():
    """Known road indices must be valid [0, n_roads-1]."""
    inflows = {0: 100.0}
    outflows = {1: 100.0}
    known = {2: 40.0}  # invalid for n_roads=2

    with pytest.raises(ValueError):
        solve_traffic(inflows, outflows, known, 2)


# =============================================================================
# Tests for residual_norm
# =============================================================================


def test_residual_exact_solution():
    """Test residual for exact solution."""
    A = np.array([[2, 1], [1, 3]])
    b = np.array([4, 5])
    x = np.linalg.solve(A, b)

    r = residual_norm(A, x, b)
    assert r is not None, "residual_norm returned None (did you forget to return a value?)"
    assert r < 1e-10


def test_residual_approx_solution():
    """Test residual for approximate solution."""
    A = np.array([[1, 0], [0, 1]])
    b = np.array([1, 2])
    x = np.array([1.1, 1.9])  # Slightly off

    r = residual_norm(A, x, b)
    assert r is not None, "residual_norm returned None (did you forget to return a value?)"
    # ||[1.1, 1.9] - [1, 2]|| = ||[0.1, -0.1]|| = sqrt(0.02)
    expected = np.sqrt(0.02)
    assert r == pytest.approx(expected, rel=1e-9)


def test_residual_large_error():
    """Test residual with larger error."""
    A = np.array([[1, 0], [0, 1]])
    b = np.array([1, 1])
    x = np.array([0, 0])  # Wrong solution

    r = residual_norm(A, x, b)
    assert r is not None, "residual_norm returned None (did you forget to return a value?)"
    # ||[0, 0] - [1, 1]|| = sqrt(2)
    assert r == pytest.approx(np.sqrt(2), rel=1e-9)
