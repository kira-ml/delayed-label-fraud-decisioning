"""Unit tests for the G4 selective-label scoping helpers.

See docs/specialization/G4_selective_labels_preregistration.md.
"""

from __future__ import annotations

import numpy as np

from src.v3.g4_selective_labels import SCENARIOS, _mu_for_actions, propensity


def _costs() -> dict:
    return {
        "fraud_loss_rate": 0.002,
        "review_cost": 0.02,
        "residual_fraud_loss": 0.3,
        "false_positive_cost": 0.1,
    }


def test_propensity_is_clipped_and_action_dependent():
    inputs = {
        "incumbent_actions": np.array(
            ["review", "block", "approve", "review"], dtype=object
        ),
        "high_risk": np.array([True, False, True, False]),
    }
    scenario = SCENARIOS["S4_compound"]
    e = propensity(inputs, scenario)
    assert e.shape == (4,)
    assert e.min() >= 0.01
    assert e.max() <= 0.95
    # Low-risk review gets a negative adjustment but remains above the floor.
    assert e[3] < e[0]


def test_mu_for_actions_uses_expected_cost_formulas():
    actions = np.array(["approve", "review", "block"], dtype=object)
    p_hat = np.array([0.5, 0.5, 0.5])
    amounts = np.array([100.0, 100.0, 100.0])
    costs = _costs()
    mu = _mu_for_actions(actions, p_hat, amounts, costs)
    assert np.isclose(mu[0], 0.5 * 100.0 * 0.002)
    assert np.isclose(mu[1], 0.02 + 0.5 * 0.3)
    assert np.isclose(mu[2], 0.5 * 0.1)
