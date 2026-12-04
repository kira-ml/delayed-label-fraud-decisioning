"""Unit tests for the G2 temporal dependence audit.

See docs/specialization/G2_temporal_dependence_preregistration.md.
"""

from __future__ import annotations

import numpy as np

from src.v3.g2_temporal import (
    _block_sum,
    block_variance_statistic,
    circular_block_advantages,
    permutation_p_value,
)


def _synthetic(n: int = 200, seed: int = 0):
    rng = np.random.default_rng(seed)
    months = np.where(np.arange(n) < n // 2, 5, 6)
    d = rng.normal(0.01, 0.1, size=n)
    c_baseline = rng.uniform(0.5, 1.5, size=n)
    return d, c_baseline, months


def test_block_sum_wraps_circularly():
    pref = np.array([0.0, 1.0, 3.0, 6.0, 10.0])
    assert _block_sum(pref, 1, 2, 4) == 5.0
    assert _block_sum(pref, 3, 3, 4) == 7.0  # 4 + 1 + 2
    assert _block_sum(pref, 0, 4, 4) == 10.0


def test_circular_block_bootstrap_preserves_length_and_is_deterministic():
    d, c_baseline, months = _synthetic()
    first = circular_block_advantages(
        d, c_baseline, months, block_length=10, n_boot=50, seed=7
    )
    second = circular_block_advantages(
        d, c_baseline, months, block_length=10, n_boot=50, seed=7
    )
    assert len(first) == 50
    assert np.allclose(first, second)
    assert np.isfinite(first).all()


def test_block_length_one_is_stratified_row_bootstrap():
    d, c_baseline, months = _synthetic(n=120)
    advs = circular_block_advantages(
        d, c_baseline, months, block_length=1, n_boot=200, seed=11
    )
    # The mean of the bootstrap distribution should be near the point estimate.
    point = d.mean() / c_baseline.mean()
    assert abs(advs.mean() - point) < 0.02


def test_block_at_least_month_length_collapses_to_month_mean():
    d, c_baseline, months = _synthetic(n=100)
    advs = circular_block_advantages(
        d, c_baseline, months, block_length=1000, n_boot=50, seed=3
    )
    point = d.mean() / c_baseline.mean()
    assert np.allclose(advs, point, atol=1e-12)


def test_block_variance_is_zero_for_constant_series():
    d = np.ones(100)
    months = np.where(np.arange(100) < 50, 5, 6)
    assert block_variance_statistic(d, months, block_length=10) == 0.0


def test_permutation_detects_strong_order():
    rng = np.random.default_rng(5)
    n = 400
    months = np.where(np.arange(n) < n // 2, 5, 6)
    # Strong block structure: one half of each month is high, the other low.
    d = np.empty(n)
    for m in (5, 6):
        mask = months == m
        idx = np.where(mask)[0]
        d[idx[: len(idx) // 2]] = 1.0
        d[idx[len(idx) // 2 :]] = -1.0
    d += rng.normal(0, 0.01, size=n)
    result = permutation_p_value(d, months, block_length=20, n_perm=200, seed=2)
    assert result["p_value"] < 0.05


def test_permutation_does_not_reject_random_order():
    rng = np.random.default_rng(9)
    n = 300
    months = np.where(np.arange(n) < n // 2, 5, 6)
    d = rng.normal(0.0, 1.0, size=n)
    result = permutation_p_value(d, months, block_length=10, n_perm=300, seed=4)
    assert result["p_value"] > 0.05
