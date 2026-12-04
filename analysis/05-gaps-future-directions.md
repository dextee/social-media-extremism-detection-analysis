# 05 - Gaps & Future Directions

Derived from what the corpus *doesn't* cover, measured against what the field needs.

## 1. Cross-platform transfer is untested
Every dataset here is single-platform: TikTok (Fillies), Instagram (Dean), Darknet forums (Lewinsky), Twitter/X (Nazarova). No paper in the snapshot measures whether a model trained on one platform's text transfers to another. Extremist actors are explicitly cross-platform — models should be evaluated the same way.

## 2. Adversarial evasion vs. detectors
The incel-jargon paper (Björnesjö et al., 2026) acknowledges that antagonistic communities develop linguistic styles outsiders can't interpret — i.e., coded language defeats keyword and embedding detectors. Yet no paper in the corpus systematically evaluates detectors *under* evasion (adversarial robustness testing). This is the field's most obvious blind spot.

## 3. Disruption research lags detection research
Lakomy's 2022 result — banned URLs quickly restored — stands essentially alone in the snapshot. There is no visible follow-up work on registrant-level resilience, hosting hopping, or measuring takedown efficacy. Detection papers keep arriving; disruption papers do not.

## 4. Label standardization
Hate speech, extremism, violence instigation, threat, toxicity, cyberbullying, sexism — the corpus uses at least seven distinct label schemes with overlapping but non-identical definitions. Cross-study comparison is impossible, and the EXIST shared task model (standardized tasks + shared data) has not yet been replicated for ideological extremism specifically.

## 5. Low-resource depth, not just coverage
Bangla and Hindi coverage is a start, but a stopword list and two task papers are thin compared to the English stack. Meanwhile the ideological-extremism core languages (Arabic) appear mostly in human-analysis and infrastructure papers, not in scalable detection pipelines.

## 6. Real-time and streaming deployment
Only the real-time toxic-comment paper (Roja Ramani et al., 2026) and the DDoS administrator-dynamics paper engage with the *temporal* dimension of response. Early-warning framing (ViolenceBanglaBERT's "stop the spark") implies latency requirements no paper actually benchmarks.

## 7. Downstream harm measurement
Detection accuracy is not harm reduction. None of the papers measure whether deployment of a detector reduces harm outcomes (victimization, mobilization, violence). The support-side papers (EmpathVA, cognitive-proactive framework) gesture at this but remain frameworks, not evaluations.

## 8. Ethics, dual-use, and civil liberties
The corpus is notably quiet on the governance of detection itself: surveillance risk, false-positive harm to legitimate speech, and the dual-use character of extremism-detection tooling (state misuse against dissidents). Given the civil-liberties stakes of mass classification of political speech, this deserves first-class treatment rather than boilerplate.

## Priority ranking (impact × feasibility)

| Priority | Direction | Why now |
|---|---|---|
| 1 | Adversarial-evasion robustness benchmarks | Coded language is documented; detectors are untested against it |
| 2 | Cross-platform transfer evaluation | Actors are cross-platform; datasets are not |
| 3 | Disruption-efficacy measurement | Lakomy's treadmill result is 4 years old and un-replicated |
| 4 | Shared task for ideological extremism | EXIST proves the model for sexism; extremism lacks it |
| 5 | Real-time latency benchmarks | Early-warning framing is common; latency evidence is absent |
