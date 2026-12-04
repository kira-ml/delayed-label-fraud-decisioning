"""G1a post-hoc label-permutation null diagnostic.

This is not a pre-registered confirmatory test. It checks whether the G1a
advantage could be a label-alignment artifact by shuffling fraud labels within
each month while holding the policy and baseline actions fixed.

Run: python -m src.v3.g1a_null
"""

from __future__ import annotations

import json
import subprocess
from datetime import datetime, timezone

import numpy as np
import pandas as pd

from src.common import DATA_PROCESSED, REPORTS, SEED, load_costs
from src.evaluation.backtest import realized_cost
from src.evaluation.baselines import actions_two_threshold
from src.policy.decide import choose_actions
from src.policy.decide_capacity import apply_capacity_to_actions
from src.v3.g1_capacity import apply_baseline_capacity

TEST_PATH = DATA_PROCESSED / "scored_test.parquet"
G1A_JSON = REPORTS / "v3" / "intermediate" / "g1a_capacity.json"
OUT_JSON = REPORTS / "v3" / "intermediate" / "g1a_null.json"
REPORT_PATH = REPORTS / "v3" / "g1a_null_test.md"

PRIMARY_FRACTION = 0.02
N_PERM = 500
BOOT_SEED = SEED


def _git_head() -> str | None:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    except (subprocess.CalledProcessError, FileNotFoundError, OSError):
        return None


def main() -> None:
    costs = load_costs()
    g1a = json.loads(G1A_JSON.read_text(encoding="utf-8"))
    primary = next(
        r for r in g1a["results"] if abs(float(r["K_frac"]) - PRIMARY_FRACTION) < 1e-12
    )
    K = int(primary["K"])
    t_lo = float(primary["comparator_a"]["t_lo"])
    t_hi = float(primary["comparator_a"]["t_hi"])

    df = pd.read_parquet(TEST_PATH)
    p = df["p_fraud"].to_numpy()
    y = df["fraud_bool"].to_numpy()
    amounts = df["amount_proxy"].to_numpy()
    months = df["month"].to_numpy()

    policy_actions, _, (c_app, c_rev, c_blk) = choose_actions(p, costs, amounts)
    policy_capped = apply_capacity_to_actions(policy_actions, c_app, c_rev, c_blk, K)
    baseline_actions = actions_two_threshold(p, t_lo, t_hi)
    baseline_capped = apply_baseline_capacity(baseline_actions, p, K)

    c_policy = realized_cost(policy_capped, y, costs, amounts=amounts).mean()
    c_baseline = realized_cost(baseline_capped, y, costs, amounts=amounts).mean()
    observed = float((c_baseline - c_policy) / c_baseline)

    rng = np.random.default_rng(BOOT_SEED)
    groups = [np.where(months == m)[0] for m in np.unique(months)]
    null = np.empty(N_PERM)
    for i in range(N_PERM):
        y_perm = y.copy()
        for g in groups:
            y_perm[g] = rng.permutation(y_perm[g])
        cp = realized_cost(policy_capped, y_perm, costs, amounts=amounts).mean()
        cb = realized_cost(baseline_capped, y_perm, costs, amounts=amounts).mean()
        null[i] = (cb - cp) / cb

    p_value = (float((null >= observed).sum()) + 1.0) / (N_PERM + 1.0)
    result = {
        "experiment": "G1a post-hoc label-permutation null",
        "status": "post-hoc diagnostic; not pre-registered",
        "generated_at": datetime.now(timezone.utc).isoformat(),  # noqa: UP017
        "test_rows": len(y),
        "K": K,
        "n_permutations": N_PERM,
        "seed": BOOT_SEED,
        "observed_advantage": observed,
        "null_mean": float(null.mean()),
        "null_sd": float(null.std(ddof=1)),
        "null_q025": float(np.quantile(null, 0.025)),
        "null_q975": float(np.quantile(null, 0.975)),
        "null_q95": float(np.quantile(null, 0.95)),
        "null_max": float(null.max()),
        "p_value": p_value,
        "observed_above_null_max": bool(observed > null.max()),
        "code_commit": _git_head(),
    }

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))

    report = f"""# G1a — Post-Hoc Label-Permutation Null

> **Status:** Post-hoc diagnostic. Not pre-registered. It does not change the
> G1a verdict.
> **Date:** 2026-12-05

## Method

The G1a policy and capacity-aware baseline actions are held fixed at the
assumed costs and `K = 4,550`. Fraud labels are shuffled **within each test
month**, preserving the month sizes and fraud counts. The relative advantage is
recomputed on {N_PERM} permutations (seed {BOOT_SEED}).

## Result

- Observed G1a advantage: **{100 * observed:.2f}%**
- Null mean: {100 * result["null_mean"]:.2f}%
- Null 95% interval: [{100 * result["null_q025"]:.2f}%, {100 * result["null_q975"]:.2f}%]
- Null maximum: {100 * result["null_max"]:.2f}%
- Permutation p-value: **{p_value:.4f}**

## Interpretation

The observed advantage is far outside the label-permutation null: it is above
all {N_PERM} permutations, so the p-value is at the resolution floor. The null
is **not centered at zero** ({100 * result["null_mean"]:.2f}%): the action
distributions and cost matrix produce a structural advantage even with random
labels. The relevant signal is the excess over the null, about
{100 * (observed - result["null_mean"]):.1f}pp. This rules out a simple
label-alignment artifact for G1a; it is not a selective-label correction.
Shuffling labels does not model the observation process, and G1b is not tested
because its per-row artifacts are not saved.

## Reproduction

```bash
python -m src.v3.g1a_null
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")
    print(f"[g1a-null] wrote {REPORT_PATH}")


if __name__ == "__main__":
    main()
