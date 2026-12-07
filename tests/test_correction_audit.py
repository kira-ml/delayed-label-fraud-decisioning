"""Unit tests for the correction-audit decomposition."""

from __future__ import annotations

import numpy as np

from src.v3.correction_audit import decompose


def _toy():
    n = 1000
    policy = np.ones(n)
    baseline = np.ones(n)
    # Ten large wins, the rest small losses.
    baseline[:10] += 10.0
    policy[10:] += 0.02
    y = np.zeros(n, dtype=int)
    y[:10] = 1
    amounts = np.ones(n)
    return policy, baseline, y, amounts


def test_absolute_tail_can_exceed_net():
    policy, baseline, y, amounts = _toy()
    out = decompose(policy, baseline, y, amounts)
    absolute = out["tails"]["absolute"]["0.010"]
    signed = out["tails"]["signed"]["0.010"]
    assert absolute["tail_difference"] > out["net_difference"]
    assert absolute["share_of_net_difference"] > 1.0
    assert absolute["out_of_tail_net_per_row"] < 0.0
    # The signed tail also exceeds the net in this toy, but it is a
    # different definition and must be reported separately.
    assert signed["tail_difference"] == absolute["tail_difference"]


def test_decomposition_arithmetic_is_consistent():
    policy, baseline, y, amounts = _toy()
    out = decompose(policy, baseline, y, amounts)
    assert (
        abs(
            out["net_difference"]
            - (out["positive_difference"] + out["negative_difference"])
        )
        < 1e-9
    )
    assert (
        abs(
            out["net_difference"]
            - (out["baseline_cost"] - out["policy_cost"]) * out["n"]
        )
        < 1e-6
    )
    for definition in ("signed", "absolute"):
        for fraction in ("0.001", "0.005", "0.010", "0.050", "0.100"):
            tail = out["tails"][definition][fraction]
            assert (
                abs(
                    tail["out_of_tail_net"]
                    + tail["tail_difference"]
                    - out["net_difference"]
                )
                < 1e-9
            )
