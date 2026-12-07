"""Unit tests for the correction-audit decomposition."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from src.v3.correction_audit import decompose

ROOT = Path(__file__).resolve().parents[1]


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


def test_capacity_filling_decomposition_is_positive():
    path = ROOT / "reports" / "v3" / "intermediate" / "correction_audit.json"
    if not path.exists():
        return
    corr = json.loads(path.read_text(encoding="utf-8"))
    tail = corr["g1a"]["capacity_filling_oracle"]["decompose"]
    assert tail["share_of_positive_difference"] > 0
    assert tail["tail_difference"] > 0
    assert tail["share_of_net_difference"] > 0
    assert tail["out_of_tail_net_per_row"] >= 0


def test_h2_rows_are_identical_under_one_and_two_month_delays():
    path = ROOT / "data" / "interim" / "transactions.parquet"
    if not path.exists():
        return
    df = pd.read_parquet(path)

    def observed_h2(delay: int) -> pd.DataFrame:
        d = df.copy()
        d["label_month"] = d["month"] + delay
        obs = d[d["label_month"] <= 7]
        return obs[obs["month"].isin([0, 1, 2, 3, 4, 5])].sort_values("transaction_id")

    one = observed_h2(1)
    two = observed_h2(2)
    assert one["transaction_id"].equals(two["transaction_id"])
    assert one["fraud_bool"].equals(two["fraud_bool"])
    assert len(one) == len(two)
