<h1 align="center">
  Am I Becoming More Reliant on AI?
</h1>

<p align="center">
  <strong>
  A Personal Longitudinal Study of Search and Problem-Solving Behavior
  </strong>
</p>

<p align="center">
  Azra Gündoğan · Sabancı University<br>
  DSA210 – Introduction to Data Science · Fall 2026
</p>

<p align="center">
  <a href="#2-research-questions">Research Questions</a> ·
  <a href="#4-data-preparation">Methodology</a> ·
  <a href="#6-exploratory-data-analysis">Findings</a> ·
  <a href="#8-machine-learning">Machine Learning</a> ·
  <a href="#12-reproducibility">Reproducibility</a>
</p>

---

## Findings at a Glance

![Project overview](outputs/figures/project_overview.png)

| 4,344 | +124.4% | −22.89 pp |
|:---:|:---:|:---:|
| Constructed ChatGPT sessions | Annual session volume growth | Observed delegation rate change |

> **More AI use does not necessarily mean more task delegation.**
>
> Between 2024 and 2026, recorded ChatGPT session volume increased substantially,
> while the observed delegation rate among known research labels declined.
> This finding remains conditional on labeling reliability and data coverage.

| Research highlight | Result |
|---|---|
| Study period | 2024–2026 |
| User messages | 19,322 |
| Behavioral sample | 300 sessions |
| Independent labeling validation | 30 additional sessions |
| Machine learning Macro F1 | 0.628 vs. 0.453 baseline |
| Original hypothesis tests | No statistically significant results |

## Explore the Project

| Component | Resource |
|---|---|
| Research design | [Research plan](research_plan.md) |
| Data collection | [Browser data audit](browser_data_audit.md) |
| Behavioral definitions | [Labeling codebook](labeling_codebook.md) |
| Browser preprocessing | [Cleaning notebook](02_browser_cleaning.ipynb) |
| ChatGPT preprocessing | [Session construction](notebooks/03_chatgpt_cleaning.ipynb) |
| Statistical analysis | [Analysis notebook](notebooks/04_statistical_analysis.ipynb) |
| Machine learning | [Modeling notebook](notebooks/05_machine_learning.ipynb) |
| Published results | [Figures](outputs/figures/) · [Tables](outputs/tables/) |

---

## 1. Project Overview

Artificial intelligence has become an increasingly important part of my
daily academic and personal activities. However, increasing AI usage does
not necessarily mean increasing reliance on AI for completing tasks.

This project investigates how my search behavior and interactions with
ChatGPT changed between 2024 and 2026. It distinguishes usage frequency,
learning, verification, direct answer seeking, and task delegation.

The main objective is to understand whether my AI interaction patterns
have changed over time using personal digital activity data.

## 2. Research Questions

1. Has the observed AI-first share of research episodes increased over time?
2. Has the proportion of research-related ChatGPT sessions involving task
   delegation increased between 2024 and 2026?
3. Has the frequency of critical interaction with AI changed over time?
4. Can the initial user message predict whether delegation will occur
   in subsequent messages within the same session?

## 3. Data Sources

| Data source | Original records |
|---|---:|
| ChatGPT conversations | 2,665 |
| ChatGPT user messages | 19,322 |
| Cleaned assistant messages | 19,707 |
| Constructed ChatGPT sessions | 4,344 |
| Chrome browser visits | 5,387 |
| Safari browser visits | 34,422 |
| Cleaned browser search groups | 2,059 |

The ChatGPT export covers January 2024 to December 2026.

Browser history was collected from local Chrome and Safari history
databases. Google Takeout was also examined but excluded from the main
analysis because it contained insufficient activity records.

To ensure comparable annual observation windows, the longitudinal
analysis uses January 3 to December 19 of each year.

One conversation determined not to belong to the study participant was
excluded from the analysis, removing four sessions from the 2025
annual observation window.

## 4. Data Preparation

The data preparation pipeline includes:

- Extraction of conversation JSON files from the ChatGPT archive.
- Reconstruction of active conversation paths.
- Removal of technical, hidden, and non-conversation content.
- Conversion of timestamps to the Europe/Istanbul timezone.
- Construction of sessions using a 30-minute user inactivity threshold.
- Sensitivity checks using 15-minute and 60-minute thresholds.
- Extraction and normalization of browser search queries.
- Grouping repeated browser search records within five seconds.
- Cross-source matching using temporal proximity and TF-IDF similarity.

The 30-minute session definition produced 4,344 sessions, compared
with 5,182 under a 15-minute threshold and 3,890 under a 60-minute
threshold.

## 5. Behavioral Labeling

A stratified sample of 300 ChatGPT sessions was selected, with
100 sessions from each year.

Sessions were classified using the following non-exclusive categories:

- Learning
- Verification
- Guided problem-solving
- Direct answer
- Delegation
- Critical interaction
- Later delegation

The primary dataset was labeled with AI assistance using a structured
codebook. A human-labeled pilot and a separate independent human–AI
agreement assessment were conducted to evaluate labeling reliability.

Of the 300 sampled sessions, 247 were identified as research-related,
23 as non-research, and 30 as uncertain.

The independent validation used 30 additional sessions, with 10 from
each year. The human and AI independently evaluated the same user-message
evidence without seeing each other's labels.

Selected independent agreement results:

| Category | Agreement | Cohen's Kappa |
|---|---:|---:|
| Verification | 92.86% | 0.757 |
| Critical interaction | 88.89% | 0.609 |
| Learning | 75.00% | 0.443 |
| Delegation | 73.08% | 0.209 |
| Later delegation | 65.00% | 0.146 |

Agreement varied considerably across categories. In particular,
delegation and later delegation labels should be interpreted cautiously.
Agreement is not equivalent to verified ground truth.

## 6. Exploratory Data Analysis

### 6.1 Usage Frequency and Intensity

![Annual session volume](outputs/figures/annual_session_volume.png)

| Metric | 2024 | 2025 | 2026 |
|---|---:|---:|---:|
| ChatGPT sessions | 829 | 1,495 | 1,860 |
| User messages | 3,411 | 8,465 | 6,771 |
| Active days | 231 | 312 | 338 |
| Sessions per active day | 3.59 | 4.79 | 5.50 |
| Mean messages per session | 4.11 | 5.66 | 3.64 |

The number of recorded ChatGPT sessions increased by 124.4% between
2024 and 2026.

However, between 2025 and 2026, message volume decreased while session
frequency increased. This suggests more frequent interactions containing
fewer messages per session, rather than a uniform increase across all
measures of AI usage.

![Usage intensity](outputs/figures/usage_intensity.png)

### 6.2 Changes in Behavioral Patterns

![Annual behavioral trends](outputs/figures/annual_behavioral_trends.png)

| Behavior | 2024 | 2025 | 2026 |
|---|---:|---:|---:|
| Learning | 44.58% | 46.59% | 40.85% |
| Verification | 20.24% | 27.59% | 24.66% |
| Guided problem-solving | 13.25% | 19.77% | 15.28% |
| Direct answer | 72.62% | 77.01% | 77.78% |
| Delegation | 33.33% | 20.99% | 10.45% |
| Critical interaction | 9.52% | 14.46% | 7.25% |
| Later delegation | 37.78% | 25.45% | 15.22% |

Rates are calculated among research-eligible sessions with known,
applicable labels for each behavior.

![Complete behavioral profile](outputs/figures/complete_behavioral_profile.png)

Delegation showed the largest observed decline. Direct answer seeking
remained frequent, while learning did not show a consistent increase.

These findings indicate that usage frequency and task delegation capture
different aspects of AI interaction.

### 6.3 Browser and ChatGPT Comparison

The common observation period was divided into two equal 44-day windows:

- Early: September 23 – November 5, 2026
- Late: November 6 – December 19, 2026

Browser search groups decreased from 328 to 301, while ChatGPT sessions
increased from 301 to 383.

Of 365 temporally close cross-source candidate pairs, 36 were reviewed.
Nine same-topic links were identified through AI-assisted review,
forming five mixed-source episodes.

A sample of 100 constructed episodes was subsequently labeled for
research eligibility. Only 28 received definite research labels,
while 47 remained uncertain.

The observed AI-first share among definite research episodes increased
from 82.35% to 90.91%.

![AI-first sensitivity](outputs/figures/ai_first_sensitivity.png)

The broad eligibility-sensitivity bounds and limited cross-source
matching coverage prevent a strong conclusion about substitution
between browser search and ChatGPT.

The first source refers to the first source observed in the available
records, not necessarily the first source actually used.

## 7. Hypothesis Testing

Fisher's exact tests were used for the three original statistical
hypotheses, with Holm correction for multiple comparisons.

| Hypothesis | Observed difference | Raw p-value | Adjusted p-value |
|---|---:|---:|---:|
| H1: AI-first share increased | +8.56 pp | 0.4816 | 1.0000 |
| H2: Delegation increased | -22.89 pp | 0.9998 | 1.0000 |
| H3: Critical interaction changed | -2.28 pp | 0.7731 | 1.0000 |

None of the original alternative hypotheses received statistical
support at the 5% significance level.

A conversation-level cluster bootstrap was also conducted to account
for possible dependence between sessions belonging to the same
conversation.

The exploratory 95% bootstrap interval for the delegation change
was [-35.68, -9.81] percentage points, while the corresponding interval
for critical interaction was [-11.33, 6.67].

These results provide additional evidence of an observed delegation
decline in the labeled sample, opposite to the original directional
hypothesis.

However, the extended sensitivity analysis allows both behavioral
and research-eligibility labels to vary conservatively.

![Extended delegation sensitivity](outputs/figures/extended_delegation_sensitivity.png)

The 2024 and 2026 scenario bounds overlap. Therefore, the direction
of the delegation change is not guaranteed under all plausible
labeling scenarios.

## 8. Machine Learning

A text classification model was developed to predict later delegation
using only the initial user message.

The final modeling dataset contained 141 research-eligible,
multi-message sessions with non-empty initial messages and known
later-delegation labels.

| Dataset | Records | Positive labels |
|---|---:|---:|
| Training | 84 | 28 |
| Validation | 28 | 4 |
| Test | 29 | 5 |

A chronological split was used, with no conversation appearing in
more than one partition.

The main model used character-level TF-IDF features (3–5 character
n-grams) and class-weighted logistic regression. A most-frequent-class
Dummy Classifier was used as a baseline.

The final test set was not used for model training or tuning.

### Test Results

| Metric | Dummy | Logistic Regression |
|---|---:|---:|
| Accuracy | 0.8276 | 0.8621 |
| Precision | N/A* | 1.0000 |
| Recall | 0.0000 | 0.2000 |
| F1-score | 0.0000 | 0.3333 |
| Macro F1 | 0.4528 | 0.6282 |
| Balanced accuracy | 0.5000 | 0.6000 |

*The Dummy Classifier made no positive predictions. Its precision
is therefore undefined, although the numerical metrics table uses
the zero-division convention.

![Confusion matrices](outputs/figures/ml_confusion_matrices.png)

The logistic regression model performed better than the baseline
on Macro F1, but correctly identified only one of five positive
test examples.

Its precision estimate was based on a single positive prediction.
The exact 95% binomial intervals were correspondingly wide:
[0.025, 1.000] for precision and [0.005, 0.716] for recall,
under an independent-observation assumption.

The model consequently provides limited exploratory evidence
of predictability, not a reliable behavioral prediction system.
It predicts the AI-assisted target labels within a selected
multi-message research population.

## 9. Limitations and Ethics

- The study concerns one participant and is not generalizable.
- Browser history does not capture every search or information source.
- Cross-source matching may miss semantically related activities.
- Behavioral labels are subject to interpretation and uncertainty.
- Human–AI agreement was low for some central categories.
- Hypothesis tests and performance intervals have limitations
  arising from potential observation dependence.
- The held-out ML test set contains only five positive examples.
- Increased usage does not establish psychological dependence,
  cognitive decline, or any causal effect of AI.

Private conversation content, browser queries, raw exports,
session identifiers, and individual-level labels are not published.

AI assistance was used in coding support, structured labeling,
and analysis development. The labeling agreement assessments and
reproducibility checks are reported to make the methodology transparent.

## 10. Conclusion

Recorded ChatGPT usage increased substantially between 2024 and 2026,
but the observed task delegation rate among known research labels
declined.

The original hypotheses were not statistically supported.
Nevertheless, the exploratory findings illustrate that AI usage
frequency, interaction intensity, and task delegation are distinct
dimensions of behavior.

The central conclusion is that increased AI use does not necessarily
imply increased reliance on AI for completing tasks. This interpretation
remains conditional on the available data and labeling methodology.

## 11. Project Structure

| Repository component | Purpose |
|---|---|
| research_plan.md | Original research plan |
| requirements.txt | Python dependencies |
| 02_browser_cleaning.ipynb | Browser data preparation |
| notebooks/03_chatgpt_cleaning.ipynb | ChatGPT extraction and session construction |
| notebooks/04_statistical_analysis.ipynb | EDA, validation, sensitivity and hypothesis testing |
| notebooks/05_machine_learning.ipynb | Training, evaluation and uncertainty analysis |
| src/ | Supporting code |
| outputs/figures/ | Seven analysis figures and one project overview |
| outputs/tables/ | Seventeen aggregated result tables |

## 12. Reproducibility

The project was developed using Python, pandas, NumPy, matplotlib,
SciPy, statsmodels, scikit-learn and Jupyter.

To reproduce the analysis with authorized private data:

1. Install the dependencies listed in requirements.txt.
2. Configure the private project directory using AI_RELIANCE_ROOT.
3. Run the browser and ChatGPT cleaning notebooks.
4. Provide the private sampling manifests and completed label files.
5. Run the statistical analysis and machine learning notebooks.

The ChatGPT cleaning notebook reproduced all 4,344 original sessions
exactly. The statistical analysis and machine learning notebooks
reproduced the 17 saved aggregate result tables.

Public reproducibility is limited by the necessary exclusion of
private raw data and individual labels. Aggregate outputs are available
directly in this repository.
