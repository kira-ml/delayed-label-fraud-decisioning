"""Generate the flagship paper figures from the result JSONs.

Run: python scripts/make_paper_figures.py
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib
import numpy as np
from matplotlib.colors import TwoSlopeNorm

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
G1A = ROOT / "reports" / "v3" / "intermediate" / "g1a_capacity.json"
G1B = ROOT / "reports" / "v3" / "intermediate" / "g1b_delay.json"
G3 = ROOT / "reports" / "v3" / "intermediate" / "g3_cost_frontier.json"
OUT = ROOT / "paper" / "figures"

INK = "#1B2430"
MUTED = "#5B6570"
GRID = "#D6DBD0"
A_COLOR = "#1F55D6"
B_COLOR = "#A8660F"
ACCENT = "#B42318"

plt.rcParams.update(
    {
        "font.family": "serif",
        "font.serif": ["Times New Roman", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": 8,
        "axes.titlesize": 9,
        "axes.labelsize": 8,
        "xtick.labelsize": 7.5,
        "ytick.labelsize": 7.5,
        "legend.fontsize": 7.5,
    }
)


def _ci_errors(values: list[float], ci: list[list[float]]):
    y = np.asarray(values, dtype=float)
    lo = np.asarray([c[0] for c in ci], dtype=float)
    hi = np.asarray([c[1] for c in ci], dtype=float)
    return y - lo, hi - y


def _advantage_panel(ax, rows: list[dict], title: str) -> None:
    labels = [f"{100 * r['K_frac']:.0f}%" for r in rows]
    x = np.arange(len(rows))
    a = [100 * r["comparator_a"]["advantage"] for r in rows]
    b = [100 * r["comparator_b"]["advantage"] for r in rows]
    a_lo = [100 * r["comparator_a"]["ci_95"][0] for r in rows]
    a_hi = [100 * r["comparator_a"]["ci_95"][1] for r in rows]
    b_lo = [100 * r["comparator_b"]["ci_95"][0] for r in rows]
    b_hi = [100 * r["comparator_b"]["ci_95"][1] for r in rows]
    a_err = _ci_errors(a, list(zip(a_lo, a_hi)))
    b_err = _ci_errors(b, list(zip(b_lo, b_hi)))

    ax.errorbar(
        x - 0.06,
        a,
        yerr=a_err,
        fmt="o-",
        color=A_COLOR,
        ecolor=A_COLOR,
        capsize=4,
        linewidth=1.8,
        markersize=6,
        label="Capacity-aware fair baseline",
    )
    ax.errorbar(
        x + 0.06,
        b,
        yerr=b_err,
        fmt="s--",
        color=B_COLOR,
        ecolor=B_COLOR,
        capsize=4,
        linewidth=1.5,
        markersize=5.5,
        label="Frozen fair baseline",
    )
    ax.axhline(5, color=ACCENT, linestyle=":", linewidth=1.2, label="5% survival rule")
    ax.set_xticks(x, labels)
    ax.set_xlabel("Review capacity (share of test window)", color=MUTED)
    ax.set_ylabel("Advantage vs baseline (%)", color=MUTED)
    ax.set_title(title, loc="left", color=INK, fontsize=9, fontweight="bold")
    ax.grid(axis="y", color=GRID, linewidth=0.6, alpha=0.8)
    ax.set_axisbelow(True)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    ax.tick_params(colors=MUTED, width=0.6)


def capacity_delay_figure() -> Path:
    g1a = json.loads(G1A.read_text(encoding="utf-8"))
    g1b = json.loads(G1B.read_text(encoding="utf-8"))
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.0))
    _advantage_panel(axes[0], g1a["results"], "G1a — 1-month delay, V1 test")
    _advantage_panel(axes[1], g1b["results"], "G1b — 2-month delay, H2 split")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="lower center",
        ncol=3,
        frameon=False,
        fontsize=7,
        bbox_to_anchor=(0.5, -0.01),
        handlelength=2.4,
        columnspacing=1.6,
    )
    fig.tight_layout(rect=(0, 0.07, 1, 1), w_pad=2.2)
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "fig_capacity_delay_advantages.png"
    fig.savefig(path, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def cost_frontier_figure() -> Path:
    g3 = json.loads(G3.read_text(encoding="utf-8"))
    cells = g3["part_a"]["cells"]
    fp_vals = sorted({c["false_positive_cost"] for c in cells})
    rfl_vals = sorted({c["residual_fraud_loss"] for c in cells})
    review = 0.02
    matrix = np.full((len(fp_vals), len(rfl_vals)), np.nan)
    for c in cells:
        if abs(c["review_cost"] - review) < 1e-12:
            i = fp_vals.index(c["false_positive_cost"])
            j = rfl_vals.index(c["residual_fraud_loss"])
            matrix[i, j] = 100 * c["relative_regret_policy"]

    fig, ax = plt.subplots(figsize=(6.4, 3.5))
    vmax = max(23.0, float(np.nanmax(matrix)))
    norm = TwoSlopeNorm(vmin=-1.0, vcenter=0.0, vmax=vmax)
    im = ax.imshow(matrix, aspect="auto", cmap="RdBu_r", norm=norm)
    for i in range(len(fp_vals)):
        for j in range(len(rfl_vals)):
            value = matrix[i, j]
            ax.text(
                j,
                i,
                f"{value:.1f}",
                ha="center",
                va="center",
                fontsize=7.5,
                color=INK if abs(value) < 12 else "white",
            )
    ax.set_xticks(range(len(rfl_vals)), [f"{v:.3f}" for v in rfl_vals])
    ax.set_yticks(range(len(fp_vals)), [f"{v:.3f}" for v in fp_vals])
    ax.set_xlabel("Residual fraud loss", color=MUTED)
    ax.set_ylabel("False-positive cost", color=MUTED)
    cbar = fig.colorbar(im, ax=ax, pad=0.02)
    cbar.set_label("Relative regret (%)", color=MUTED)
    cbar.ax.tick_params(labelsize=7, colors=MUTED, width=0.6)
    ax.tick_params(colors=MUTED, width=0.6)
    fig.tight_layout()
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "fig_cost_frontier.png"
    fig.savefig(path, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def main() -> None:
    p1 = capacity_delay_figure()
    p2 = cost_frontier_figure()
    print(f"[paper] wrote {p1}")
    print(f"[paper] wrote {p2}")


if __name__ == "__main__":
    main()
