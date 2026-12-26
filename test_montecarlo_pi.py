import math
import pytest
from montecarlo_pi import estimate_pi, standard_error, points_needed, coverage, SPREAD


def test_spread_of_one_point():
    assert SPREAD == pytest.approx(1.6422, abs=1e-4)


def test_seeded_estimates():
    assert estimate_pi(1_000, seed=7) == 3.152
    assert estimate_pi(10_000, seed=7) == 3.1496


def test_error_shrinks_with_square_root():
    assert standard_error(100) / standard_error(10_000) == pytest.approx(10)


def test_points_needed_table():
    assert points_needed(0.05) == 4144
    assert points_needed(0.005) == 414396
    assert points_needed(0.0005) == 41439589


def test_each_decimal_costs_a_hundred_times():
    assert points_needed(0.001) / points_needed(0.01) == pytest.approx(100, rel=1e-3)


def test_higher_confidence_needs_more_points():
    assert points_needed(0.01, 0.90) < points_needed(0.01, 0.95) < points_needed(0.01, 0.99)


def test_estimates_land_near_pi():
    assert abs(estimate_pi(200_000, seed=1) - math.pi) < 5 * standard_error(200_000)


def test_coverage_is_close_to_95_percent():
    assert 0.92 <= coverage(0.1, 0.95, reps=1000, seed=3) <= 0.98
