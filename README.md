<p align="center">
  <img src="figures/hero-banner.png" alt="Social Media Analytics for Extremism Detection" width="100%">
</p>

<p align="center">
  <img alt="Papers analyzed" src="https://img.shields.io/badge/papers-25%20analyzed-4C5FD5?style=for-the-badge">
  <img alt="Highlights" src="https://img.shields.io/badge/highlights-5%20deep--dives-2AA198?style=for-the-badge">
  <img alt="Figures" src="https://img.shields.io/badge/figures-6%20charts-E8A33D?style=for-the-badge">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-8A8A8A?style=for-the-badge">
</p>

# Social Media Analytics for Extremism Detection — a structured analysis

A deep analysis of the Springer Nature subject page
[Social Media Analytics for Extremism Detection](https://link.springer.com/subjects/social-media-analytics-for-extremism-detection)
(retrieved 2026-12-04): its 20 latest publications, its 5 highlighted studies, the methods taxonomy, dataset and benchmark landscape, and the gaps the corpus leaves open.

> 📊 **[Open the interactive dashboard](dashboard.html)** (download and open locally, or view via GitHub Pages if enabled).

## Contents

| Document | What it covers |
|---|---|
| [analysis/01-field-landscape.md](analysis/01-field-landscape.md) | What the subject page is, corpus shape, the two strata (detection vs. response), the infrastructure insight |
| [analysis/02-methods-taxonomy.md](analysis/02-methods-taxonomy.md) | 8 method families from transformer fine-tuning to forensic integrity, with a summary matrix |
| [analysis/03-datasets-benchmarks.md](analysis/03-datasets-benchmarks.md) | Multilingual turn, dataset-building as contribution, metric discipline (macro F1), annotation frontier |
| [analysis/04-highlight-papers.md](analysis/04-highlight-papers.md) | Deep dives on the 5 highlighted studies (Fillies, Lewinsky, Chakraborty, Nazarova, Lakomy) |
| [analysis/05-gaps-future-directions.md](analysis/05-gaps-future-directions.md) | 8 gaps ranked by impact × feasibility |
| [data/papers.csv](data/papers.csv) | Structured dataset: all 20 latest publications, classified by theme / language / modality |
| [data/highlights.json](data/highlights.json) | The 5 highlighted studies with key numbers |

## Key findings

1. **The field is mid-transition from detection to response.** 16 of 20 latest papers are detection-side, but the response stratum (victim support, administrator decision dynamics, infrastructure disruption) is the growing edge.
2. **Multilingual coverage is exploding.** Bangla ×2, Hindi, Mexican Spanish, German, Arabic — the English monopoly is over; the differentiation has moved from model architecture to *data*.
3. **Best honest performance is modest — and that's the truth, not a failure.** Macro F1 of 0.75 (ViolenceBanglaBERT) and 81.24% (Deepthreatexplainer) on genuinely hard, imbalanced tasks.
4. **Interpretability is becoming a first-class requirement.** Deepthreatexplainer's *inherently explainable* Bayesian logistic regression beats classical ML while remaining auditable — the right shape for decisions with civil-liberties consequences.
5. **Detection without disruption is a treadmill.** Lakomy (2022): banned IS propaganda URLs were quickly restored; the persistent unit is the domain ecosystem, not the post.

## Figures

| | |
|---|---|
| ![Theme distribution](figures/fig1-theme-distribution.png) | ![Venue composition](figures/fig2-venue-composition.png) |
| ![Language coverage](figures/fig3-language-coverage.png) | ![Reported benchmarks](figures/fig4-reported-benchmarks.png) |
| ![Dataset scale](figures/fig5-dataset-scale.png) | ![Highlight timeline](figures/fig6-highlight-timeline.png) |

## Reproduce the figures

```bash
pip install matplotlib pandas
python scripts/make_figures.py
```

All charts are generated deterministically from `data/` (seeded RNG for the banner motif).

## Method & caveats

- Source is a **publisher subject aggregation page**, not a curated systematic review; it over-represents recent Springer conference output.
- The 5 highlights are Springer AI-generated summaries; each was checked against its abstract-level claims and treated as a lead, not ground truth.
- Reported scores (macro F1) are dataset- and label-specific; they are **not cross-comparable**, and this analysis never ranks them against each other.
- No paper content behind paywalls was accessed; analysis is based on the subject page metadata, titles, and abstracts Springer exposes publicly.

## License

[MIT](LICENSE). The underlying research belongs to its respective authors and Springer Nature; links and citations are provided for each paper.
