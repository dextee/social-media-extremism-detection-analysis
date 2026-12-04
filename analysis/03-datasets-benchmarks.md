# 03 - Datasets, Languages & Benchmarks

## The multilingual turn is real

The corpus shows a decisive move away from English-only research:

| Language / setting | Work | Signal |
|---|---|---|
| Bangla | ViolenceBanglaBERT; Bangla cyberbullying ML framework | Two papers in one snapshot — Bangla is becoming an active test-bed for low-resource extremism-adjacent NLP |
| Hindi | HiSL stopword list (multi-corpus statistical + linguistic analysis) | Foundational resource work preceding task work — the classic bootstrap sequence for a new language |
| Mexican Spanish | MexHat (video hate speech dataset) | Spanish was underrepresented despite being one of the largest online populations; video modality adds another gap it fills |
| German | Fillies et al. 2025 TikTok corpus (10,586 comments, 13.76% hateful) | Politically salient: hate concentrated on Green Party politicians, women, immigrants |
| Arabic | Lewinsky et al. 2024 (Darknet jihadist forums); Lakomy 2022 (IS propaganda domain) | The ideological-extremism core languages remain studied, but on closed/dark infrastructure |
| Multilingual | EXIST 2026 (sexism across languages), VarnAI | Benchmark-layer efforts to force cross-lingual comparability |
| English | Deepthreatexplainer tweet dataset; incel jargon generation; image-based cyberbullying review | Still the default, but no longer the only story |

## Dataset-building as a first-class contribution

Four of the five highlights are dataset-centric findings:

1. **Fillies et al. (2025)** — 10,586 annotated German TikTok comments; 13.76% hateful.
2. **Lewinsky et al. (2024)** — 6,000 posts from jihadist-associated Darknet forums, 2017–2018.
3. **Chakraborty et al. (2026)** — Bangla violence-instigation corpus (test set powering ViolenceBanglaBERT).
4. **Nazarova et al. (2024)** — newly created English threat-detection tweet dataset.

Plus MexHat, HiSL, and the EXIST 2026 physiological dataset in the latest-research list. The field's scarcest resource is not models but **annotated, context-rich, shareable data** — and papers that contribute it are being rewarded.

![Dataset scale](../figures/fig5-dataset-scale.png)

## Benchmark and metric discipline

- **Macro F1 is the honest metric** for these tasks: class imbalance is structural (most content is benign), and macro F1 weights the rare harmful class equally. Both highlight papers that report scores use it: 0.75 (ViolenceBanglaBERT) and 81.24% (Deepthreatexplainer).
- **Scores are not cross-comparable.** Each number belongs to its own dataset, label scheme, and language. A 0.75 on Bangla violence instigation and an 81.24% on English threat tweets describe different problems, not a ranking.
- **Shared-task infrastructure exists** (EXIST at CLEF, now in its sixth edition) and is how the field will eventually get comparable numbers — but extremism-detection tasks remain less standardized than sexism/hate-speech tasks.

![Reported benchmarks](../figures/fig4-reported-benchmarks.png)

## The annotation-quality frontier

The corpora here are small by web-scale standards (thousands to tens of thousands of items) but deeply annotated — ideology-aware labels (far-right vs. hate speech in Fillies), violence-instigation labels (Bangla), threat labels with explanation requirements (Nazarova). The field has traded volume for label quality, and the RHML result suggests the next step is **annotation as an ongoing analyst-machine dialogue**, not a one-shot crowd task.
