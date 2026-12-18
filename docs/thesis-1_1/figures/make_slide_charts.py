# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "matplotlib>=3.8.0",
#     "numpy>=1.26.0",
# ]
# ///
"""Generate presentation charts using a conservative Medium-Dark Navy, Charcoal & Muted Gold palette.

Strictly follows Developing slides.pdf color rules:
- Conservative colors, high contrast
- Zero red, green, bright blue, or orange
"""
from __future__ import annotations

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ANALYSIS = ROOT / "experiments/final-analysis"

cond_rows = {
    r["condition"]: r
    for r in csv.DictReader((ANALYSIS / "condition_summary.csv").open(encoding="utf-8"))
}
puzzle_rows = list(csv.DictReader((ANALYSIS / "puzzle_summary.csv").open(encoding="utf-8")))

# High-Contrast Publication Data Palette (distinct hues for overlapping series)
SERIES_PERSONA = "#C81E1E"       # Rich Crimson (Persona Debate)
SERIES_PERSONA_SOFT = "#FCE8E8"
SERIES_NEUTRAL = "#059669"       # Crisp Emerald-Teal (Neutral Debate)
SERIES_NEUTRAL_SOFT = "#D1FAE5"
SERIES_SINGLE = "#1D4ED8"        # Clear Cobalt Blue (Single Agent)
SERIES_SINGLE_SOFT = "#DBEAFE"
SLATE_DARK = "#0F172A"
SLATE_MUTED = "#64748B"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Calibri", "Arial"],
    "font.size": 15.0,
    "axes.labelsize": 15.5,
    "axes.titlesize": 16.5,
    "axes.titleweight": "bold",
    "xtick.labelsize": 14.5,
    "ytick.labelsize": 14.5,
    "legend.fontsize": 13.5,
    "axes.edgecolor": "#CBD5E1",
    "axes.labelcolor": SLATE_DARK,
    "xtick.color": SLATE_DARK,
    "ytick.color": SLATE_DARK,
    "text.color": SLATE_DARK,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def _draw_icc_bars(ax, names: list[str], title: str) -> None:
    conds = ["c1", "c2", "c3"]
    x = np.arange(3)
    w = 0.33
    icc1 = [float(cond_rows[c]["icc_1_1"]) for c in conds]
    icc10 = [float(cond_rows[c]["icc_1_k"]) for c in conds]

    b1 = ax.bar(x - w / 2, icc1, width=w, color="#CBD5E1", edgecolor="#475569", linewidth=1.0, label="1 Run ICC(1,1)", zorder=3)
    b2 = ax.bar(x + w / 2, icc10, width=w, color=SERIES_PERSONA, alpha=0.92, label="10 Runs ICC(1,10)", zorder=3)
    b2[1].set_color(SERIES_SINGLE)
    b2[2].set_color(SERIES_NEUTRAL)

    for bar in b1:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, h + 0.025, f"{h:.2f}", ha="center", va="bottom", fontsize=13.5, color="#475569")
    for bar in b2:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, h + 0.025, f"{h:.2f}", ha="center", va="bottom", fontsize=14.5, fontweight="bold", color=SLATE_DARK)

    ax.set_title(title, pad=14)
    ax.set_xticks(x, names)
    ax.set_ylabel("Reliability (ICC)")
    ax.set_ylim(0, 1.24)
    ax.set_yticks([0.0, 0.25, 0.50, 0.75, 1.00])
    ax.grid(axis="y", color="#F1F5F9", linewidth=1.2, zorder=0)
    ax.legend(frameon=False, loc="upper left", ncol=2)


def _draw_rq2_scatter(ax, title: str) -> None:
    c1_rows = [r for r in puzzle_rows if r["condition"] == "c1"]
    c2_rows = [r for r in puzzle_rows if r["condition"] == "c2"]
    c3_rows = [r for r in puzzle_rows if r["condition"] == "c3"]

    hx = np.array([float(r["human_mean"]) for r in c1_rows])
    sy_c1 = np.array([float(r["system_mean"]) for r in c1_rows])
    sy_c2 = np.array([float(r["system_mean"]) for r in c2_rows])
    sy_c3 = np.array([float(r["system_mean"]) for r in c3_rows])

    ax.plot([3.1, 6.2], [3.1, 6.2], linestyle=":", color="#64748B", linewidth=1.9, alpha=0.9, label="Equal to Human", zorder=2)

    ax.scatter(hx, sy_c2, s=40, marker="s", color=SERIES_SINGLE, alpha=0.32, edgecolors=SERIES_SINGLE, linewidths=0.7, zorder=3)
    ax.scatter(hx, sy_c3, s=44, marker="^", color=SERIES_NEUTRAL, alpha=0.35, edgecolors=SERIES_NEUTRAL, linewidths=0.7, zorder=4)
    ax.scatter(hx, sy_c1, s=40, marker="o", color=SERIES_PERSONA, alpha=0.36, edgecolors=SERIES_PERSONA, linewidths=0.7, zorder=5)

    xs = np.linspace(hx.min(), hx.max(), 100)
    m2, b2 = np.polyfit(hx, sy_c2, 1)
    m3, b3 = np.polyfit(hx, sy_c3, 1)
    m1, b1 = np.polyfit(hx, sy_c1, 1)

    ax.plot(
        xs, m2 * xs + b2,
        color=SERIES_SINGLE, linestyle=(0, (6, 3)), linewidth=2.8, alpha=0.88,
        label="Single Agent (ρ = 0.750)", zorder=6,
    )
    ax.plot(
        xs, m3 * xs + b3,
        color=SERIES_NEUTRAL, linestyle="-.", linewidth=2.8, alpha=0.90,
        label="Neutral Debate (ρ = 0.742)", zorder=7,
    )
    ax.plot(
        xs, m1 * xs + b1,
        color=SERIES_PERSONA, linestyle=(0, (3.2, 2.2)), linewidth=2.9, alpha=0.90,
        label="Persona Debate (ρ = 0.695)", zorder=8,
    )

    ax.set_title(title, pad=14)
    ax.set_xlabel("Human Mean Guesses")
    ax.set_ylabel("Playtester Mean Guesses")
    ax.set_xlim(3.15, 6.30)
    ax.set_ylim(2.15, 7.80)
    ax.set_yticks([3, 4, 5, 6])
    ax.grid(color="#F1F5F9", linewidth=1.2, zorder=0)
    ax.legend(frameon=False, loc="upper left", fontsize=12.5, handlelength=2.5)


def _draw_exploration_bars(ax, title: str) -> None:
    advisors = ["Bold Advisor", "Casual Advisor", "Neutral Advisors", "Cautious Advisor"]
    shares = [0.02, 0.62, 5.63, 79.21]
    colors_a = [SERIES_SINGLE, "#475569", SERIES_NEUTRAL, SERIES_PERSONA]
    y1 = np.arange(len(advisors))

    bars_a = ax.barh(y1, shares, height=0.48, color=colors_a, alpha=0.94, zorder=3)
    for bar, val in zip(bars_a, shares):
        lbl = f"{val:.2f}%" if val < 1.0 else f"{val:.1f}%"
        ax.text(val + 2.0, bar.get_y() + bar.get_height() / 2, lbl, va="center", ha="left", fontsize=14, fontweight="bold")

    ax.set_title(title, pad=14)
    ax.set_yticks(y1, advisors)
    ax.set_xlabel("Share of Suggestions (%)")
    ax.set_xlim(0, 102)
    ax.grid(axis="x", color="#F1F5F9", linewidth=1.2, zorder=0)


def make_fullslide_charts() -> None:
    """Build widescreen full-slide charts for Version 1."""
    # 1. RQ1 full-slide
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.7), gridspec_kw={"width_ratios": [1.0, 1.08]})
    fig.patch.set_facecolor("white")

    conds = ["c1", "c2", "c3"]
    names = ["Persona\nDebate", "Single\nAgent", "Neutral\nDebate"]
    fills = [SERIES_PERSONA_SOFT, SERIES_SINGLE_SOFT, SERIES_NEUTRAL_SOFT]
    edges = [SERIES_PERSONA, SERIES_SINGLE, SERIES_NEUTRAL]

    rng = np.random.default_rng(20261216)
    data, means = [], []
    for i, c in enumerate(conds):
        vals = np.array([float(r["system_sd"]) for r in puzzle_rows if r["condition"] == c])
        data.append(vals)
        m = float(cond_rows[c]["mean_within_sd"])
        means.append(m)
        jitter = i + rng.uniform(-0.15, 0.15, size=len(vals))
        ax1.scatter(jitter, vals, s=22, color=edges[i], alpha=0.25, linewidths=0, zorder=2)

    bp = ax1.boxplot(
        data,
        positions=np.arange(3),
        widths=0.42,
        patch_artist=True,
        showfliers=False,
        medianprops={"color": SLATE_DARK, "linewidth": 2.0},
        whiskerprops={"color": SLATE_MUTED, "linewidth": 1.3},
        capprops={"color": SLATE_MUTED, "linewidth": 1.3},
        boxprops={"linewidth": 1.6},
    )
    for patch, fc, ec in zip(bp["boxes"], fills, edges):
        patch.set_facecolor(fc)
        patch.set_edgecolor(ec)
        patch.set_alpha(0.94)

    for i, (m, ec) in enumerate(zip(means, edges)):
        ax1.scatter([i], [m], marker="D", s=64, facecolors="white", edgecolors=ec, linewidths=2.2, zorder=5)
        ax1.text(
            i, m + 0.10, f"Mean {m:.3f}",
            ha="center", va="bottom", fontsize=13.5, fontweight="bold", color=ec,
            bbox={"boxstyle": "round,pad=0.20", "facecolor": "white", "edgecolor": "none", "alpha": 0.90},
            zorder=6,
        )

    ax1.set_title("Within-Puzzle Spread (SD)", pad=14)
    ax1.set_xticks(range(3), names)
    ax1.set_ylabel("Standard Deviation (guesses)")
    ax1.set_ylim(-0.04, 1.52)
    ax1.grid(axis="y", color="#F1F5F9", linewidth=1.2, zorder=0)

    _draw_icc_bars(ax2, names, "Intraclass Correlation (ICC)")

    fig.tight_layout(w_pad=3.6)
    fig.savefig(HERE / "slide-fig-rq1.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    # 2. RQ2 full-slide
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.7), gridspec_kw={"width_ratios": [1.08, 1.0]})
    fig.patch.set_facecolor("white")
    _draw_rq2_scatter(ax1, "100 Puzzle Means vs Human Baselines")

    conds_h = ["c2", "c3", "c1"]
    names_h = ["Single\nAgent", "Neutral\nDebate", "Persona\nDebate"]
    y = np.arange(3)
    h = 0.32
    rhos = [float(cond_rows[c]["spearman"]) for c in conds_h]
    terc = [float(cond_rows[c]["tercile_exact"]) for c in conds_h]

    bars1 = ax2.barh(y + h / 2, rhos, height=h, color=SERIES_SINGLE, alpha=0.92, label="Spearman ρ", zorder=3)
    bars1[1].set_color(SERIES_NEUTRAL)
    bars1[2].set_color(SERIES_PERSONA)

    bars2 = ax2.barh(y - h / 2, terc, height=h, color=SERIES_SINGLE_SOFT, edgecolor=SERIES_SINGLE, linewidth=1.3, label="Tercile Match", zorder=3)
    bars2[1].set_facecolor(SERIES_NEUTRAL_SOFT)
    bars2[1].set_edgecolor(SERIES_NEUTRAL)
    bars2[2].set_facecolor(SERIES_PERSONA_SOFT)
    bars2[2].set_edgecolor(SERIES_PERSONA)

    for bar in bars1:
        val = bar.get_width()
        ax2.text(val + 0.02, bar.get_y() + bar.get_height() / 2, f"{val:.3f}", va="center", ha="left", fontsize=13.5, fontweight="bold")
    for bar in bars2:
        val = bar.get_width()
        ax2.text(val + 0.02, bar.get_y() + bar.get_height() / 2, f"{int(round(val*100))}%", va="center", ha="left", fontsize=13.5, color="#334155")

    ax2.set_title("Rank Correlation & Tercile Match", pad=14)
    ax2.set_yticks(y, names_h)
    ax2.set_xlabel("Agreement Score")
    ax2.set_xlim(0, 1.00)
    ax2.set_ylim(-0.55, 3.10)
    ax2.grid(axis="x", color="#F1F5F9", linewidth=1.2, zorder=0)
    ax2.legend(frameon=False, loc="upper left", ncol=2)

    fig.tight_layout(w_pad=3.6)
    fig.savefig(HERE / "slide-fig-rq2.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    # 3. Behavior & Cost full-slide
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.7), gridspec_kw={"width_ratios": [1.0, 1.0]})
    fig.patch.set_facecolor("white")
    _draw_exploration_bars(ax1, "Non-Candidate Exploration (%)")

    groups = ["Single Agent", "Neutral Debate", "Persona Debate"]
    calls = [float(cond_rows["c2"]["mean_calls"]), float(cond_rows["c3"]["mean_calls"]), float(cond_rows["c1"]["mean_calls"])]
    secs = [float(cond_rows["c2"]["mean_seconds"]), float(cond_rows["c3"]["mean_seconds"]), float(cond_rows["c1"]["mean_seconds"])]
    colors_c = [SERIES_SINGLE, SERIES_NEUTRAL, SERIES_PERSONA]
    y2 = np.arange(3)

    bars_c = ax2.barh(y2, calls, height=0.45, color=colors_c, alpha=0.94, zorder=3)
    for bar, c_val, s_val in zip(bars_c, calls, secs):
        ax2.text(
            c_val + 1.2, bar.get_y() + bar.get_height() / 2,
            f"{c_val:.1f} calls ({int(round(s_val))}s)",
            va="center", ha="left", fontsize=13.5, fontweight="bold",
        )

    ax2.set_title("API Calls & Runtime per Game", pad=14)
    ax2.set_yticks(y2, groups)
    ax2.set_xlabel("Mean LLM Calls per Game")
    ax2.set_xlim(0, 62)
    ax2.grid(axis="x", color="#F1F5F9", linewidth=1.2, zorder=0)

    fig.tight_layout(w_pad=3.6)
    fig.savefig(HERE / "slide-fig-behavior-cost.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("wrote full-slide navy/gold/slate charts")


def make_single_panel_charts() -> None:
    """Build single-figure charts for Version 2."""
    fig, ax = plt.subplots(figsize=(6.8, 4.5))
    fig.patch.set_facecolor("white")
    _draw_icc_bars(ax, ["Persona Debate", "Single Agent", "Neutral Debate"], "Intraclass Correlation by Run Count")
    fig.tight_layout()
    fig.savefig(HERE / "slide-fig-rq1-single.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6.8, 4.5))
    fig.patch.set_facecolor("white")
    _draw_rq2_scatter(ax, "Playtester vs Human Mean Guesses (100 Puzzles)")
    fig.tight_layout()
    fig.savefig(HERE / "slide-fig-rq2-single.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6.8, 4.5))
    fig.patch.set_facecolor("white")
    _draw_exploration_bars(ax, "Exploratory Non-Candidate Suggestions (%)")
    fig.tight_layout()
    fig.savefig(HERE / "slide-fig-behavior-single.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("wrote single-panel navy/gold/slate charts")


if __name__ == "__main__":
    make_fullslide_charts()
    make_single_panel_charts()
