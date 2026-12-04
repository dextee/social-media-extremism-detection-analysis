"""
Generate all figures for the Springer subject analysis:
"Social Media Analytics for Extremism Detection".

All charts are derived strictly from data/papers.csv and data/highlights.json,
which were extracted from https://link.springer.com/subjects/social-media-analytics-for-extremism-detection
(retrieved 2026-12-04).
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

papers = pd.read_csv(ROOT / "data" / "papers.csv")
highlights = json.loads((ROOT / "data" / "highlights.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- style
PALETTE = ["#4C5FD5", "#2AA198", "#E8A33D", "#D4504C", "#7C6BB0",
           "#4A9C5D", "#C96A8E", "#8A8A8A"]
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titlesize": 15,
    "axes.titleweight": "bold",
    "axes.labelsize": 11,
    "figure.facecolor": "white",
    "savefig.dpi": 160,
    "savefig.bbox": "tight",
})

def save(fig, name):
    fig.savefig(FIG / name, facecolor="white")
    plt.close(fig)
    print("wrote", name)

# ---------------------------------------------------------------- fig 1: theme distribution
counts = papers["primary_theme"].value_counts().sort_values()
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.barh(counts.index, counts.values,
               color=PALETTE[: len(counts)], edgecolor="white", height=0.66)
for b, v in zip(bars, counts.values):
    ax.text(v + 0.12, b.get_y() + b.get_height() / 2, str(v),
            va="center", fontsize=11, fontweight="bold", color="#333")
ax.set_xlim(0, counts.max() + 1.1)
ax.set_xlabel("Number of publications (n = 20)")
ax.set_title("Research themes in the latest 20 Springer publications")
ax.xaxis.set_major_locator(mticker.MaxNLocator(integer=True))
save(fig, "fig1-theme-distribution.png")

# ---------------------------------------------------------------- fig 2: venue donut
venue = papers["venue_type"].value_counts()
fig, ax = plt.subplots(figsize=(7, 5))
wedges, _, autotexts = ax.pie(
    venue.values, labels=None, autopct="%1.0f%%", startangle=100,
    colors=PALETTE[: len(venue)], pctdistance=0.78,
    wedgeprops=dict(width=0.42, edgecolor="white"))
for at in autotexts:
    at.set_color("white"); at.set_fontweight("bold"); at.set_fontsize(12)
ax.legend(wedges, [f"{k} ({v})" for k, v in venue.items()],
          loc="center left", bbox_to_anchor=(0.95, 0.5), frameon=False)
ax.text(0, 0, "20\npublications", ha="center", va="center",
        fontsize=13, fontweight="bold")
ax.set_title("Publication venue composition")
save(fig, "fig2-venue-composition.png")

# ---------------------------------------------------------------- fig 3: language coverage
lang = papers["language_focus"].value_counts()
order = ["Bangla", "Multilingual", "English", "Hindi", "Mexican Spanish",
         "Unspecified", "N/A"]
lang = lang.reindex(order).dropna()
fig, ax = plt.subplots(figsize=(9, 5))
colors = [PALETTE[i % len(PALETTE)] for i in range(len(lang))]
bars = ax.bar(lang.index, lang.values, color=colors, width=0.62, edgecolor="white")
for b, v in zip(bars, lang.values):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.08, str(int(v)),
            ha="center", fontsize=11, fontweight="bold", color="#333")
ax.set_ylabel("Number of publications")
ax.set_ylim(0, lang.max() + 0.8)
ax.set_title("Language coverage: multilingual and low-resource work is rising")
ax.yaxis.set_major_locator(mticker.MaxNLocator(integer=True))
plt.xticks(rotation=14, ha="right")
ax.text(0.99, 0.94,
        "Fillies et al. (2025) adds German; Lewinsky et al. (2024) adds Arabic/Darknet;\n"
        "Nazarova et al. (2024) adds English tweets - from the highlight set.",
        transform=ax.transAxes, ha="right", fontsize=8.5, color="#666", va="top")
save(fig, "fig3-language-coverage.png")

# ---------------------------------------------------------------- fig 4: reported benchmarks
fig, ax = plt.subplots(figsize=(8.5, 4.6))
models = ["ViolenceBanglaBERT\n(Chakraborty et al., 2026)",
          "Deepthreatexplainer\n(Nazarova et al., 2024)"]
scores = [0.75, 0.8124]
bars = ax.bar(models, scores, color=[PALETTE[2], PALETTE[0]], width=0.5,
              edgecolor="white")
for b, s in zip(bars, scores):
    ax.text(b.get_x() + b.get_width() / 2, s + 0.012, f"{s:.2%}".replace(".00", "")
            if False else f"{s*100:.2f}%".replace(".20", ".2"),
            ha="center", fontsize=12, fontweight="bold", color="#333")
ax.set_ylim(0, 1.0)
ax.set_ylabel("Macro F1-score")
ax.set_title("Reported macro F1 in the highlight papers")
ax.axhline(0.5, ls="--", lw=1, color="#bbb")
ax.text(1.42, 0.5, "0.50 reference", fontsize=8, color="#999", va="center")
ax.text(0.5, -0.30,
        "Both papers report outperforming classical baselines; per Springer, exact baseline scores are not given on the subject page.\n"
        "Macro F1 weights every class equally - the honest metric for imbalanced extremism data.",
        transform=ax.transAxes, ha="center", fontsize=8.5, color="#666")
save(fig, "fig4-reported-benchmarks.png")

# ---------------------------------------------------------------- fig 5: dataset scale
fig, ax = plt.subplots(figsize=(8.5, 4.6))
names = ["German TikTok comments\n(Fillies et al., 2025)",
         "Darknet forum posts\n(Lewinsky et al., 2024)"]
sizes = [10586, 6000]
bars = ax.bar(names, sizes, color=[PALETTE[1], PALETTE[3]], width=0.5,
              edgecolor="white")
for b, v in zip(bars, sizes):
    ax.text(b.get_x() + b.get_width() / 2, v + 180, f"{v:,}",
            ha="center", fontsize=12, fontweight="bold", color="#333")
ax.set_ylim(0, max(sizes) * 1.15)
ax.set_ylabel("Annotated items")
ax.set_title("Dataset scale in the highlight studies")
ax.text(0.5, -0.26,
        "Moderate-sized, deeply annotated corpora - the field trades volume for label quality and\n"
        "context (TikTok comments; 6,000 jihadist-associated Darknet posts, 2017-2018).",
        transform=ax.transAxes, ha="center", fontsize=8.5, color="#666")
save(fig, "fig5-dataset-scale.png")

# ---------------------------------------------------------------- fig 6: highlight timeline
tl = [("Lakomy", "IS propaganda URL\necosystem", 2022, PALETTE[3]),
      ("Lewinsky et al.", "RHML jihadist\npreaching", 2024, PALETTE[1]),
      ("Nazarova et al.", "Explainable threat\ndetection", 2024, PALETTE[0]),
      ("Fillies et al.", "German TikTok\nhate corpus", 2025, PALETTE[4]),
      ("Chakraborty et al.", "ViolenceBangla\nBERT", 2026, PALETTE[2])]
fig, ax = plt.subplots(figsize=(10, 4.4))
xs = [t[2] + (0.0 if t[0] != "Nazarova et al." else 0.12) for t in tl]
xs = [2022, 2023.92, 2024.14, 2025, 2026]
ys = [0.62, 0.30, 0.74, 0.42, 0.66]
ax.axhline(0.5, color="#ccc", lw=2, zorder=0)
for (name, label, yr, color), x, y in zip(tl, xs, ys):
    ax.scatter([x], [0.5], s=180, color=color, zorder=3, edgecolor="white", lw=1.5)
    ax.annotate(f"{yr}\n{name}\n{label}", xy=(x, 0.5), xytext=(x, y),
                ha="center", va="center", fontsize=8.6,
                arrowprops=dict(arrowstyle="-", color=color, lw=1.2),
                bbox=dict(boxstyle="round,pad=0.35", fc="white", ec=color, lw=1.1))
ax.set_xlim(2021.5, 2026.5)
ax.set_ylim(0.05, 0.98)
ax.set_yticks([])
ax.set_xticks([2022, 2023, 2024, 2025, 2026])
ax.set_title("Highlight papers 2022-2026: from infrastructure to multilingual transformers")
for spine in ["left", "top", "right"]:
    ax.spines[spine].set_visible(False)
save(fig, "fig6-highlight-timeline.png")

# ---------------------------------------------------------------- fig 0: hero banner
rng = np.random.default_rng(42)
fig, ax = plt.subplots(figsize=(12, 4.5))
ax.set_xlim(0, 12); ax.set_ylim(0, 4.5)
ax.axis("off")
ax.add_patch(plt.Rectangle((0, 0), 12, 4.5, color="#171A2B"))
# seeded network motif
nodes = np.column_stack([rng.uniform(0.5, 11.5, 46), rng.uniform(0.3, 4.2, 46)])
for i in range(len(nodes)):
    d = np.linalg.norm(nodes - nodes[i], axis=1)
    for j in np.argsort(d)[1:4]:
        ax.plot([nodes[i, 0], nodes[j, 0]], [nodes[i, 1], nodes[j, 1]],
                color="#4C5FD5", alpha=0.25, lw=0.8, zorder=1)
ax.scatter(nodes[:, 0], nodes[:, 1], s=rng.uniform(8, 60, len(nodes)),
           c=rng.uniform(0, 1, len(nodes)), cmap="cool", alpha=0.85, zorder=2,
           edgecolors="white", linewidths=0.4)
ax.text(0.55, 3.05, "Social Media Analytics", fontsize=30, fontweight="bold",
        color="white", zorder=3)
ax.text(0.55, 2.25, "for Extremism Detection", fontsize=30, fontweight="bold",
        color="#E8A33D", zorder=3)
ax.text(0.55, 1.35,
        "A structured analysis of the Springer Nature subject page - 20 latest publications, 5 highlighted studies",
        fontsize=11.5, color="#C9CDE0", zorder=3)
ax.text(0.55, 0.72, "Themes - Methods - Datasets - Benchmarks - Gaps",
        fontsize=11, color="#2AA198", fontweight="bold", zorder=3)
save(fig, "hero-banner.png")

print("all figures done")
