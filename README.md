<h1 align="center">Am I Becoming More Reliant on AI?</h1>

<p align="center">
<strong>A Personal Longitudinal Study of Search and Problem-Solving Behavior</strong>
</p>

<p align="center">
Azra Gündoğan · Sabancı University · DSA210 · Fall 2026
</p>

---

## Project Overview

Does using AI more frequently necessarily mean relying on it more?

This project investigates changes in my personal ChatGPT usage,
search behavior and task delegation between 2024 and 2026.

![Project overview](outputs/figures/project_overview.png)

| 4,344 | +124.4% | −22.89 pp |
|:---:|:---:|:---:|
| Constructed sessions | Session volume growth | Observed delegation change |

## Data and Methodology

The study uses 2,665 ChatGPT conversations, 19,322 user messages
and 2,059 cleaned browser search groups.

A stratified sample of 300 sessions was classified using an
AI-assisted behavioral codebook. Labeling reliability was
evaluated through human-labeled validation samples.

The analysis combines:

- Data cleaning and session construction
- Exploratory data analysis
- Hypothesis testing and cluster bootstrap
- Sensitivity analysis
- Supervised machine learning

## Key Findings

| Research question | Main result |
|---|---|
| AI usage | Recorded annual sessions increased from 829 to 1,860. |
| Task delegation | Observed rates declined from 33.33% to 10.45%. |
| AI-first behavior | Observed share increased from 82.35% to 90.91%, but evidence was inconclusive. |
| Critical interaction | No statistically supported change was identified. |

None of the three original statistical hypotheses were supported
at the 5% significance level after multiple-testing correction.

The delegation decline is exploratory and remains sensitive
to labeling and eligibility uncertainty.

## Machine Learning

A TF-IDF and Logistic Regression model was developed to predict
later delegation from the first user message.

| Test metric | Baseline | Logistic Regression |
|---|---:|---:|
| Accuracy | 82.76% | 86.21% |
| Macro F1 | 0.453 | 0.628 |
| Recall | 0% | 20% |

Although the model improved upon the baseline, it correctly
identified only one of five positive test examples.
Its predictive ability therefore remains limited.

## Conclusion

Increasing AI usage does not necessarily imply increasing
task delegation. The results illustrate the importance of
distinguishing usage frequency from behavioral reliance.

This is a single-person observational study. Incomplete browser
coverage, uncertain behavioral labels and a small ML test set
limit the conclusions. No causal or psychological claims are made.

AI assistance was used for coding support, labeling and analysis.

---

## Explore the Complete Project

| Resource | Link |
|---|---|
| Detailed methodology and findings | [Full Analysis](analysis_report.md) |
| Original research design | [Research Plan](research_plan.md) |
| Behavioral definitions | [Labeling Codebook](labeling_codebook.md) |
| Browser data preparation | [Notebook](02_browser_cleaning.ipynb) |
| ChatGPT data preparation | [Notebook](notebooks/03_chatgpt_cleaning.ipynb) |
| Statistical analysis | [Notebook](notebooks/04_statistical_analysis.ipynb) |
| Machine learning | [Notebook](notebooks/05_machine_learning.ipynb) |
| Visualizations and results | [Figures](outputs/figures/) · [Tables](outputs/tables/) |

**Reproducibility:** All 4,344 constructed sessions and 17 aggregate
result tables were reproduced locally. Private conversation and browser
data are excluded from the public repository.
