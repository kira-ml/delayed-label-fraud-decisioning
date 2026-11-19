"""Typed configuration for the V3 pilot.

The YAML in configs/v3_pilot.yaml is the source of truth. This module parses it
into frozen dataclasses and validates the assumptions the estimators rely on.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


@dataclass(frozen=True)
class PolicySpec:
    name: str
    score_col: str
    review_capacity: float


@dataclass(frozen=True)
class ObservationConfig:
    audit_rate: float = 0.01
    review_label_rate: float = 0.95
    block_label_rate: float = 0.90
    approve_servicing_rate: float = 0.01
    delay_median_days: float = 30.0
    delay_sigma: float = 0.6
    cutoff_day: float = 90.0


@dataclass(frozen=True)
class OutcomeModelConfig:
    C: float = 0.5
    max_iter: int = 300
    n_splits: int = 5


@dataclass(frozen=True)
class Scenario:
    id: str
    reps: int
    observation: ObservationConfig
    false_positive_cost: float | None
    logging: PolicySpec
    candidates: tuple[PolicySpec, ...]


@dataclass(frozen=True)
class PilotConfig:
    seed: int
    data_path: Path
    label_col: str
    amount_col: str
    month_col: str
    outcome_features: tuple[str, ...]
    costs_path: Path
    outcome_model: OutcomeModelConfig
    scenarios: tuple[Scenario, ...]


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def _parse_policy(raw: dict[str, Any]) -> PolicySpec:
    spec = PolicySpec(
        name=str(raw["name"]),
        score_col=str(raw["score_col"]),
        review_capacity=float(raw["review_capacity"]),
    )
    _require(
        0.0 < spec.review_capacity <= 1.0,
        f"review_capacity for {spec.name!r} must be in (0, 1]",
    )
    return spec


def _parse_scenario(
    raw: dict[str, Any], defaults: ObservationConfig, index: int
) -> Scenario:
    observation = ObservationConfig(
        audit_rate=float(raw.get("audit_rate", defaults.audit_rate)),
        review_label_rate=float(
            raw.get("review_label_rate", defaults.review_label_rate)
        ),
        block_label_rate=float(raw.get("block_label_rate", defaults.block_label_rate)),
        approve_servicing_rate=float(
            raw.get("approve_servicing_rate", defaults.approve_servicing_rate)
        ),
        delay_median_days=float(
            raw.get("delay_median_days", defaults.delay_median_days)
        ),
        delay_sigma=float(raw.get("delay_sigma", defaults.delay_sigma)),
        cutoff_day=float(raw.get("cutoff_day", defaults.cutoff_day)),
    )
    for field_name in (
        "audit_rate",
        "review_label_rate",
        "block_label_rate",
        "approve_servicing_rate",
    ):
        value = getattr(observation, field_name)
        _require(0.0 <= value <= 1.0, f"{field_name} must be in [0, 1], got {value}")
    _require(observation.delay_median_days > 0.0, "delay_median_days must be positive")
    _require(observation.delay_sigma > 0.0, "delay_sigma must be positive")
    _require(observation.cutoff_day > 0.0, "cutoff_day must be positive")

    logging = _parse_policy(raw["logging"])
    candidates = tuple(_parse_policy(c) for c in raw["candidates"])
    _require(len(candidates) > 0, f"scenario {raw.get('id')!r} has no candidates")
    names = [c.name for c in candidates]
    _require(
        len(names) == len(set(names)),
        f"scenario {raw.get('id')!r} has duplicate candidate names",
    )

    scenario = Scenario(
        id=str(raw.get("id", f"scenario_{index}")),
        reps=int(raw.get("reps", 100)),
        observation=observation,
        false_positive_cost=(
            float(raw["false_positive_cost"]) if "false_positive_cost" in raw else None
        ),
        logging=logging,
        candidates=candidates,
    )
    _require(scenario.reps > 0, f"scenario {scenario.id!r} needs reps > 0")
    return scenario


def load_config(path: Path | str) -> PilotConfig:
    """Load and validate the pilot YAML."""
    with open(path, encoding="utf-8") as handle:
        raw = yaml.safe_load(handle)

    _require(isinstance(raw, dict), "config root must be a mapping")
    data = raw["data"]
    observation_defaults = ObservationConfig(
        **{k: float(v) for k, v in raw.get("observation", {}).items()}
    )
    outcome = OutcomeModelConfig(
        **{
            k: (float(v) if k == "C" else int(v))
            for k, v in raw.get("outcome_model", {}).items()
        }
    )
    _require(outcome.n_splits >= 2, "outcome_model.n_splits must be >= 2")

    scenarios = tuple(
        _parse_scenario(s, observation_defaults, i)
        for i, s in enumerate(raw["scenarios"])
    )
    ids = [s.id for s in scenarios]
    _require(len(ids) == len(set(ids)), "scenario ids must be unique")

    config = PilotConfig(
        seed=int(raw["seed"]),
        data_path=Path(data["path"]),
        label_col=str(data.get("label_col", "fraud_bool")),
        amount_col=str(data.get("amount_col", "amount_proxy")),
        month_col=str(data.get("month_col", "month")),
        outcome_features=tuple(data["outcome_features"]),
        costs_path=Path(raw["costs"]["path"]),
        outcome_model=outcome,
        scenarios=scenarios,
    )
    return config
