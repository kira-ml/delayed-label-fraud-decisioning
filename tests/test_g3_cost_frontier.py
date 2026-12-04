"""Unit tests for the G3 cost-misspecification frontier.

See docs/specialization/G3_cost_frontier_preregistration.md.
"""

from __future__ import annotations

import numpy as np

from src.v3.g3_cost_frontier import (
    CENTER,
    FP_GRID_A,
    FP_GRID_B,
    RC_GRID_A,
    RC_GRID_B,
    RFL_GRID_A,
    RFL_GRID_B,
    _cell_metrics,
    _marginal,
    _mean_by,
    costs_with,
    part_a,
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


def test_grids_have_expected_sizes():
    assert len(FP_GRID_A) * len(RC_GRID_A) * len(RFL_GRID_A) == 125
    assert len(FP_GRID_B) * len(RC_GRID_B) * len(RFL_GRID_B) == 27
    assert CENTER == (0.1, 0.02, 0.3)


def test_costs_with_overrides_only_three_parameters():
    costs = _costs()
    out = costs_with(costs, 0.2, 0.04, 0.6)
    assert out["false_positive_cost"] == 0.2
    assert out["review_cost"] == 0.04
    assert out["residual_fraud_loss"] == 0.6
    assert out["amount_scaled"] is True
    assert out["fraud_loss_rate"] == 0.001
    assert costs["false_positive_cost"] == 0.1


def test_cell_metrics_shape_and_win():
    p = np.array([0.01, 0.5, 0.9])
    y = np.array([0, 1, 1])
    amounts = np.array([100.0, 100.0, 100.0])
    policy = np.array(["approve", "review", "block"], dtype=object)
    baseline = np.array(["approve", "block", "review"], dtype=object)
    metrics = _cell_metrics(p, y, amounts, policy, baseline, _costs(), K=1)
    for key in (
        "policy_cost",
        "baseline_cost",
        "oracle_cost",
        "regret_policy",
        "relative_regret_policy",
        "relative_advantage",
        "win",
        "tie",
    ):
        assert key in metrics
    assert metrics["regret_policy"] >= 0.0
    assert metrics["relative_advantage"] >= 0.0
    assert metrics["win"] == (metrics["policy_cost"] < metrics["baseline_cost"])


def test_marginal_win_rate():
    cells = [
        {"x": 0.1, "win": True, "relative_regret_policy": 0.01},
        {"x": 0.1, "win": False, "relative_regret_policy": 0.03},
        {"x": 0.2, "win": True, "relative_regret_policy": 0.02},
    ]
    margins = _marginal(cells, "x")
    assert margins[0]["value"] == 0.1
    assert margins[0]["n"] == 2
    assert margins[0]["wins"] == 1
    assert margins[0]["win_rate"] == 0.5


def test_mean_by():
    cells = [
        {"x": 0.1, "m": 2},
        {"x": 0.1, "m": 4},
        {"x": 0.2, "m": 10},
    ]
    out = _mean_by(cells, "x", "m")
    assert out[0.1] == 3.0
    assert out[0.2] == 10.0


def test_part_a_runs_on_tiny_data():
    p = np.array([0.01, 0.5, 0.9])
    y = np.array([0, 1, 1])
    amounts = np.array([100.0, 100.0, 100.0])
    inputs = {
        "p": p,
        "y": y,
        "amounts": amounts,
        "K": 1,
        "policy_actions": np.array(["approve", "review", "block"], dtype=object),
        "baseline_actions": np.array(["approve", "block", "review"], dtype=object),
    }
    result = part_a(inputs, _costs())
    assert result["n_cells"] == 125
    assert 0.0 <= result["win_rate"] <= 1.0
    assert abs(result["center"]["false_positive_cost"] - CENTER[0]) < 1e-12
    assert result["center"]["false_positive_cost"] == CENTER[0]
