# 01 - Field Landscape

> Source: [Springer Nature subject page — Social Media Analytics for Extremism Detection](https://link.springer.com/subjects/social-media-analytics-for-extremism-detection), retrieved 2026-12-04. The analysis below synthesizes the 20 latest publications listed on the page plus the 5 AI-generated highlights citing papers from 2022–2026.

## What the subject page actually is

The Springer subject page is a rolling aggregation of the publisher's most recent research output tagged to this topic — journal articles, conference papers, and book chapters across the Springer Nature portfolio (Discover Artificial Intelligence, Humanitites & Social Sciences Communications, Security Journal, CLEF conference proceedings, and more). It is therefore a good **live proxy for where the field's publishing energy is concentrated right now**, not a curated review. The five "Highlights" are AI-generated summaries of selected papers and carry Springer's own "check important information" caveat; we treat them as leads and re-read each underlying abstract rather than taking them at face value.

## The field at a glance

| Dimension | Observation from the corpus |
|---|---|
| **Venue shape** | 16/20 conference papers, 3 journal articles, 1 book chapter — the field is still conference-driven, i.e. methods iterate faster than journal cycles |
| **Dominant theme** | Hate speech & toxicity detection (5/20), followed by gendered harms (4/20) and extremism/terrorism (4/20) |
| **Language shift** | Bangla ×2, Hindi, Mexican Spanish, German (highlights), Arabic Darknet forums (highlights) — plus two explicitly multilingual labs (EXIST 2026) |
| **Modality shift** | Text remains dominant, but video (MexHat), images (image-based cyberbullying review), and even physiological signals (EXIST 2026) are entering the benchmark layer |
| **Performance realism** | Best reported macro F1 scores are 0.75–0.81 — honest numbers on genuinely hard, imbalanced tasks |

## Two strata of work

The corpus splits cleanly into two strata:

1. **Detection research** — building datasets, models, and benchmarks: MexHat (video hate speech in Mexican Spanish), ViolenceBanglaBERT, the German TikTok corpus (Fillies et al.), Deepthreatexplainer, the Bangla cyberbullying papers, EXIST 2026.
2. **Response research** — what to do once harm is detected: EmpathVA (victim support assistant), the cognitive-proactive cyberviolence framework, hacktivist DDoS administrator decision dynamics, CBRN prevention strategy, child-protection AI review, and Lakomy's infrastructure study of IS propaganda URL re-registration.

The second stratum is the newer and less crowded one — most fields start with detection and mature into response. This field is visibly mid-transition.

## The infrastructure insight (Lakomy, 2022)

The single most strategically important highlight is also the oldest: IS propaganda dissemination centered on **one Arabic domain with auxiliary services**, and URLs banned in 2020–2021 were **usually quickly restored**. Detection without disruption is a treadmill — content-level classifiers do nothing against registrant-level resilience. This reframes the whole field: the unit of analysis cannot remain "a post" or "a comment"; it has to become "an actor's infrastructure".

## Reading the numbers honestly

- The 13.76% hateful share in the German TikTok corpus is a **prevalence** statistic, not a model score — it describes the dataset, not a detector.
- The 0.75 macro F1 (ViolenceBanglaBERT) and 81.24% macro F1 (Deepthreatexplainer) are reported on different datasets with different label schemes. They are not comparable to each other, and neither is comparable to English hate-speech leaderboard numbers. Cross-paper score comparison is the most common analysis error in this field; we avoid it throughout.
