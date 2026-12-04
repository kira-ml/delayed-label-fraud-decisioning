"""Unit tests for the G1 capacity-aware baseline.

See docs/specialization/G1_fair_baseline_preregistration.md §3.4–§3.5.
"""

from __future__ import annotations

import numpy as np

from src.policy.decide_capacity import apply_capacity, apply_capacity_to_actions
from src.v3.g1_capacity import capacity_aware_two_threshold, ceil_capacity


def _costs() -> dict:
    return {
        "fraud_loss": 1.0,
        "false_positive_cost": 0.1,
        "review_cost": 0.02,
        "residual_fraud_loss": 0.3,
        "amount_scaled": True,
        "fraud_loss_rate": 0.001,
    }


def _synthetic(n: int = 120, seed: int = 0):
    rng = np.random.default_rng(seed)
    p = rng.random(n)
    y = (rng.random(n) < 0.12).astype(int)
    amounts = rng.uniform(100.0, 1_000.0, n)
    return p, y, amounts


def test_ceil_capacity():
    assert ceil_capacity(0.02, 227_491) == 4_550
    assert ceil_capacity(0.01, 227_491) == 2_275
    assert ceil_capacity(0.02, 247_014) == 4_941
    assert ceil_capacity(0.02, 278_627) == 5_573


def test_generic_capacity_matches_policy_capacity():
    rng = np.random.default_rng(7)
    n = 80
    c_app = rng.random(n)
    c_rev = rng.random(n)
    c_blk = rng.random(n)

    idx = np.argmin(np.column_stack([c_app, c_rev, c_blk]), axis=1)
    actions = np.array(["approve", "review", "block"], dtype=object)[idx]
    expected = apply_capacity_to_actions(actions, c_app, c_rev, c_blk, K=12)
    actual = apply_capacity(c_app, c_rev, c_blk, K=12)
    assert np.array_equal(actual, expected)


def test_capacity_zero_removes_all_reviews():
    c_app = np.array([0.5, 0.5, 0.5])
    c_rev = np.array([0.1, 0.1, 0.1])
    c_blk = np.array([0.3, 0.7, 0.3])
    actions = np.array(["review", "review", "review"], dtype=object)
    capped = apply_capacity_to_actions(actions, c_app, c_rev, c_blk, K=0)
    assert list(capped) == ["block", "approve", "block"]


def test_capacity_above_band_preserves_actions():
    actions = np.array(["review", "review", "approve"], dtype=object)
    c_app = np.array([0.5, 0.5, 0.5])
    c_rev = np.array([0.1, 0.1, 0.1])
    c_blk = np.array([0.5, 0.5, 0.5])
    capped = apply_capacity_to_actions(actions, c_app, c_rev, c_blk, K=100)
    assert list(capped) == list(actions)


def test_ties_keep_lower_index():
    actions = np.array(["review"] * 4, dtype=object)
    c_app = np.array([0.5] * 4)
    c_rev = np.array([0.1] * 4)
    c_blk = np.array([0.5] * 4)
    capped = apply_capacity_to_actions(actions, c_app, c_rev, c_blk, K=2)
    assert list(capped) == ["review", "review", "approve", "approve"]


def test_capacity_aware_tuning_is_reproducible():
    p, y, amounts = _synthetic()
    first = capacity_aware_two_threshold(p, y, _costs(), amounts, K=10, n_grid=10)
    second = capacity_aware_two_threshold(p, y, _costs(), amounts, K=10, n_grid=10)
    assert first == second
    assert first["i_lo"] < first["i_hi"]
    assert np.isfinite(first["validation_cost"])
    assert first["review_band_size"] == first["i_hi"] - first["i_lo"]


def test_thresholds_reproduce_selected_band():
    p, y, amounts = _synthetic(seed=3)
    res = capacity_aware_two_threshold(p, y, _costs(), amounts, K=15, n_grid=12)
    order = np.argsort(p, kind="stable")
    ps = p[order]
    expected = np.full(len(p), "approve", dtype=object)
    expected[order[res["i_lo"] : res["i_hi"]]] = "review"
    expected[order[res["i_hi"] :]] = "block"

    from src.evaluation.baselines import actions_two_threshold

    actual = actions_two_threshold(p, res["t_lo"], res["t_hi"])
    assert np.array_equal(actual, expected)
