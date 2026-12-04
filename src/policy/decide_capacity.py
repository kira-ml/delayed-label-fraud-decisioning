"""Capacity-aware variant of the argmin decision policy.

Constrains the number of rows routed to `review` in a window. The argmin
rule in `src/policy/decide.py` remains the source of truth; capacity is an
override on review routing only.

`apply_capacity_to_actions` is the general form used by both the policy and
the fair two-threshold baseline in G1. `apply_capacity` preserves the
original policy behavior by computing the unconstrained argmin first.

See docs/v2/protocols/decision_policy_capacity.md and
docs/specialization/G1_fair_baseline_preregistration.md.
"""

from __future__ import annotations

import numpy as np


def apply_capacity_to_actions(
    actions: np.ndarray,
    c_approve: np.ndarray,
    c_review: np.ndarray,
    c_block: np.ndarray,
    K: int,
) -> np.ndarray:
    """Apply a review capacity cap to an arbitrary action vector.

    Rows whose action is `review` are ranked by the savings of review over
    the next-best non-review action:

        savings = min(c_approve, c_block) - c_review

    The top-K stay in review; overflow rows are routed by the two-action
    argmin (`approve` if c_approve <= c_block, else `block`). Rows not in
    review keep their action.

    Ties in savings are broken by position, i.e. the stable sort keeps
    lower-index rows first. Position is assumed to be transaction_id order.
    """
    if K < 0:
        raise ValueError("K must be >= 0")

    actions = np.asarray(actions, dtype=object).copy()
    review_idx = np.where(actions == "review")[0]
    if len(review_idx) == 0 or K >= len(review_idx):
        return actions

    if K == 0:
        overflow = review_idx
    else:
        best_non_review = np.minimum(c_approve, c_block)
        savings = best_non_review - c_review
        order = review_idx[np.argsort(-savings[review_idx], kind="stable")]
        overflow = order[K:]

    actions[overflow] = np.where(
        c_approve[overflow] <= c_block[overflow], "approve", "block"
    )
    return actions


def apply_capacity(
    c_approve: np.ndarray,
    c_review: np.ndarray,
    c_block: np.ndarray,
    K: int,
) -> np.ndarray:
    """Return actions under a capacity constraint of K reviews.

    Rows whose unconstrained argmin is `review` are ranked by
    `min(c_approve, c_block) - c_review` (descending). The top-K stay
    in review; the rest are routed by approve-vs-block argmin only.
    Rows not in the review band keep their unconstrained argmin action.

    Ties in savings are broken by transaction_id ascending, i.e. by
    position, because rows are assumed to be in transaction_id order.
    """
    n = len(c_approve)
    cost_matrix = np.column_stack([c_approve, c_review, c_block])
    idx = np.argmin(cost_matrix, axis=1)  # 0=approve, 1=review, 2=block

    actions = np.empty(n, dtype=object)
    actions[idx == 0] = "approve"
    actions[idx == 1] = "review"
    actions[idx == 2] = "block"
    return apply_capacity_to_actions(actions, c_approve, c_review, c_block, K)
