# 02 - Methods Taxonomy

A taxonomy of the technical approaches visible across the 20 latest publications and 5 highlighted studies.

## 1. Transformer fine-tuning (the dominant paradigm)

**Exemplar:** ViolenceBanglaBERT (Chakraborty et al., 2026) — a domain-adapted BERT for violence-instigating Bangla text, macro F1 0.75, outperforming other classifiers and existing approaches evaluated.

Pattern: take a pre-trained language model, fine-tune on a task-specific annotated corpus, beat classical baselines. The field has largely converged on this pattern for text classification; the differentiation has moved to *data* (language coverage, annotation quality) rather than architecture.

## 2. Classical ML with engineered features

**Exemplars:** SVM + LDA topic features for Instagram cyberbullying (Dean, 2026); TF-IDF-style pipelines in the Bangla cyberbullying work; classical baselines in Deepthreatexplainer's comparison set (four classical ML models).

Still present, mostly as baselines or in resource-constrained framings. Increasingly relegated to the "beaten by transformers" column — but still valuable where training data is scarce or deployment compute is limited.

## 3. Inherently interpretable models (a notable counter-trend)

**Exemplar:** Deepthreatexplainer (Nazarova et al., 2024) — an *inherently explainable* Bayesian logistic regression achieving 81.24% macro F1 on English threat detection, outperforming four classical ML models.

This is the most methodologically interesting trend: instead of post-hoc explanation (SHAP/LIME) bolted onto a black box, the model class itself is interpretable. For extremism detection — where false positives have civil-liberties consequences and decisions need to be defended to platform trust-and-safety teams, regulators, or courts — intrinsic interpretability is a feature, not a compromise.

## 4. Human-in-the-loop learning

**Exemplar:** Reciprocal Human-Machine Learning / RHML (Lewinsky et al., 2024) — analyst and model iteratively refine each other's understanding of militant jihadist preaching across 6,000 Darknet forum posts (2017–2018).

For low-signal, high-context domains (ideological coded language, theological framing), pure automation underperforms analyst-machine teaming. RHML formalizes that loop.

## 5. Multimodal and physiological signals

**Exemplars:** MexHat (video hate speech), image-based cyberbullying review (deep learning on images), EXIST 2026 (sexism characterization with physiological data).

The frontier is past text-only. Video and image pipelines matter because extremist content increasingly migrates to memes, short video, and livestreams. Physiological data (EXIST) is an experimental edge — interesting but far from deployment.

## 6. Knowledge structures and semantics

**Exemplars:** component-based ontology for violent content in children's media (Allouche, 2026); automated definition generation for antagonistic-community jargon — the incel case (Björnesjö et al., 2026); HiSL, a Hindi stopword list (Prasad & Mishra, 2026).

These are enabling technologies: they don't detect harm directly, they make detection possible in new languages and new subcultures. Jargon analysis is particularly important — coded language is the standard evasion strategy against keyword and embedding detectors.

## 7. Simulation and socio-technical modeling

**Exemplars:** adaptive network-based simulation of administrator response to hacktivist DDoS (Hamed et al., 2026); the cognitive-proactive cyberviolence framework (Boukhrissi Alae Eddine et al., 2026).

Detection of *content* is complemented here by modeling of *decisions* — how administrators, moderators, and victims respond. Small but growing stratum.

## 8. Forensics and integrity

**Exemplar:** VarnAI (Karthick Deepan et al., 2026) — multilingual forensic content analysis with blockchain-backed evidence integrity.

Detection outputs that must survive legal scrutiny need chain-of-custody thinking. This connects the field to digital forensics practice rather than pure NLP.

## Summary matrix

| # | Approach | Representative work | Strength | Weakness |
|---|---|---|---|---|
| 1 | Transformer fine-tuning | ViolenceBanglaBERT | Best raw accuracy | Opaque, data-hungry |
| 2 | Classical ML | SVM+LDA Instagram | Cheap, fast | Lower ceiling |
| 3 | Intrinsic interpretability | Deepthreatexplainer | Defensible decisions | Less flexible |
| 4 | Human-machine teaming | RHML | Handles deep context | Expensive, slow |
| 5 | Multimodal | MexHat, EXIST | Matches content migration | Heavy compute, annotation cost |
| 6 | Knowledge/semantics | Jargon generation, HiSL | Enables coverage | Indirect benefit |
| 7 | Simulation | DDoS admin dynamics | Policy insight | Validation is hard |
| 8 | Forensic integrity | VarnAI | Admissibility | Nascent, unstandardized |
