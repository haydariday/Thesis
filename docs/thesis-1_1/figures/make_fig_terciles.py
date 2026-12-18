"""Build Figure 4.2: per-tercile exact-match rate from final-analysis confusion counts."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
ANALYSIS = ROOT / "experiments/final-analysis"
OUT = Path(__file__).resolve().parent

metrics = json.loads((ANALYSIS / "metrics.json").read_text())
conditions = ["c1", "c2", "c3"]
labels = ["Persona Debate", "Single Agent", "Neutral Debate"]
colors = ["#111111", "#888888", "white"]
hatches = ["", "", "///"]
terciles = ["T1", "T2", "T3"]

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.labelsize": 9,
    "xtick.labelsize": 9,
    "ytick.labelsize": 8,
    "legend.fontsize": 7.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

rates = {c: [] for c in conditions}
for c in conditions:
    counts = metrics["conditions"][c]["rq2"]["tercile_confusion"]["counts"]
    for t in terciles:
        row = counts[t]
        rates[c].append(row[t] / sum(row.values()))

x = np.arange(len(terciles))
width = 0.25
fig, ax = plt.subplots(figsize=(4.7, 2.8))
for j, c in enumerate(conditions):
    ax.bar(x + (j - 1) * width, rates[c], width=width * 0.92,
           color=colors[j], edgecolor="#111111", linewidth=0.9, hatch=hatches[j], label=labels[j])
ax.set_xticks(x, terciles)
ax.set_xlabel("Human tercile")
ax.set_ylabel("Exact-match rate")
ax.set_ylim(0, 1)
ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.13), frameon=False, ncol=3, handlelength=1.2, columnspacing=1.0)
fig.tight_layout()

for ext in ("pdf", "png"):
    path = OUT / f"fig-terciles.{ext}"
    fig.savefig(path, dpi=300 if ext == "png" else None, bbox_inches="tight")
    print(f"wrote {path}")
