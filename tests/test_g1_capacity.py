"""Unit tests for the G1 capacity-aware baseline.

See docs/specialization/G1_fair_baseline_preregistration.md §3.4–§3.5.
"""

from __future__ import annotations

import numpy as np

from src.evaluation.backtest import realized_cost
from src.evaluation.baselines import (
    _candidate_indices,
    actions_two_threshold,
)
from src.policy.decide_capacity import apply_capacity, apply_capacity_to_actions
from src.v3.g1_capacity import (
    apply_baseline_capacity,
    capacity_aware_two_threshold,
    ceil_capacity,
)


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


def test_baseline_capacity_keeps_highest_p():
    actions = np.array(["review"] * 4, dtype=object)
    probs = np.array([0.1, 0.4, 0.3, 0.2])
    capped = apply_baseline_capacity(actions, probs, K=2)
    assert list(capped) == ["approve", "review", "review", "approve"]


def test_baseline_capacity_zero_approves_all():
    actions = np.array(["review"] * 3, dtype=object)
    probs = np.array([0.1, 0.2, 0.3])
    capped = apply_baseline_capacity(actions, probs, K=0)
    assert list(capped) == ["approve", "approve", "approve"]


def test_baseline_capacity_above_band_preserves_actions():
    actions = np.array(["review", "review", "block"], dtype=object)
    probs = np.array([0.1, 0.2, 0.9])
    capped = apply_baseline_capacity(actions, probs, K=100)
    assert list(capped) == list(actions)


def test_thresholds_reproduce_selected_band():
    p, y, amounts = _synthetic(seed=3)
    res = capacity_aware_two_threshold(p, y, _costs(), amounts, K=15, n_grid=12)
    order = np.argsort(p, kind="stable")
    base = np.full(len(p), "approve", dtype=object)
    base[order[res["i_lo"] : res["i_hi"]]] = "review"
    base[order[res["i_hi"] :]] = "block"
    expected = apply_baseline_capacity(base, p, K=15)

    actual = apply_baseline_capacity(
        actions_two_threshold(p, res["t_lo"], res["t_hi"]),
        p,
        K=15,
    )
    assert np.array_equal(actual, expected)


def test_optimized_tuning_matches_bruteforce():
    """The prefix-sum tuner must match a naive full evaluation."""
    p, y, amounts = _synthetic(n=40, seed=11)
    costs = _costs()
    K = 5
    n_grid = 7

    result = capacity_aware_two_threshold(p, y, costs, amounts, K=K, n_grid=n_grid)

    order = np.argsort(p, kind="stable")
    cuts = _candidate_indices(len(p), n_grid)
    brute_best = None
    for i_lo in cuts:
        for i_hi in cuts:
            if i_hi <= i_lo:
                continue
            actions = np.full(len(p), "approve", dtype=object)
            actions[order[i_lo:i_hi]] = "review"
            actions[order[i_hi:]] = "block"
            capped = apply_baseline_capacity(actions, p, K)
            cost = float(realized_cost(capped, y, costs, amounts=amounts).mean())
            if brute_best is None or cost < brute_best:
                brute_best = cost

    assert brute_best is not None
    assert np.isclose(result["validation_cost"], brute_best, atol=1e-12)


def test_tuning_respects_capacity_zero():
    p, y, amounts = _synthetic(n=40, seed=5)
    result = capacity_aware_two_threshold(p, y, _costs(), amounts, K=0, n_grid=6)
    assert result["K_val"] == 0
    assert result["i_lo"] < result["i_hi"]
    assert result["reviewed_size"] == 0
    assert np.isfinite(result["validation_cost"])
