# Research Plan

## Am I Becoming More Reliant on AI? A Personal Longitudinal Study of Search and Problem-Solving Behavior

**Course:** DSA 210  
**Status:** Phase 0 — approved research design; data coverage not yet verified  
**Plan date:** 2026-12-20

## 1. Objective

Examine how my observed research and problem-solving behavior changes over time using my own historical ChatGPT and web search records. This is an observational, single-person longitudinal study. It measures recorded behavior, not clinical dependence, cognitive ability, or the causal effect of AI on thinking.

## 2. Data sources and scope

| Source | Declared ownership and availability |
|---|---|
| ChatGPT | One individually used account; approximately two or more years of use, exact historical coverage unverified |
| Google Search | One individually used Google account; search activity coverage unverified |
| Safari | Potential local browser history; coverage and ownership of individual records to be checked |
| Chrome | Used for browsing; potential overlap with Google Search activity to be checked if relevant |

Devices: Mac, iPhone, and iPad. Browsers: Safari and Google Chrome.

Only my own records are eligible. Third-party content and ambiguous ownership will be excluded, and overlapping records will be deduplicated. Actual date ranges, record counts, missingness, time zones, export format, and account/activity settings will be audited before analysis. No unobserved activity will be treated as zero.

## 3. Research questions

- **RQ1:** Does the proportion of observed research sessions that begin with AI (AI-first) increase over time?
- **RQ2:** Does the proportion of eligible ChatGPT sessions containing task delegation increase over time?
- **RQ3:** Does the proportion of answered ChatGPT sessions containing critical interaction (questioning or verifying responses) change over time?
- **RQ4 (machine learning):** Can information available at the first user message predict whether delegation occurs in later user messages in the same session?

## 4. Hypotheses

Let p_E and p_L denote the relevant early- and late-period proportions.

| Question | Null hypothesis | Alternative hypothesis | Direction |
|---|---|---|---|
| RQ1 | H0: p_L <= p_E | HA: p_L > p_E | One-sided |
| RQ2 | H0: p_L <= p_E | HA: p_L > p_E | One-sided |
| RQ3 | H0: p_L = p_E | HA: p_L != p_E | Two-sided |

The significance level is alpha = 0.05. The three tests will use Holm adjustment for multiple comparisons. RQ4 is a prediction task, evaluated against a baseline rather than treated as an additional confirmatory proportion test.

## 5. Time periods and analysis population

Before examining behavioral outcomes, inspect the available dates and coverage. Where coverage is sufficient, divide the appropriate observation interval into equal-duration early and late periods. RQ1 requires adequate overlapping coverage of ChatGPT and web-search sources; RQ2 and RQ3 can also use verified ChatGPT-only coverage, with the comparison windows explicitly documented. Period boundaries will be fixed using coverage information, not observed behavioral trends. Incomplete periods will be marked, and sparse or inadequate data will lead to a documented scope revision or a descriptive-only analysis, not fabricated records.

## 6. Session definitions and variables

A research session is a sequence of observed events concerning the same problem. Start with a 30-minute inactivity threshold plus topic consistency; assess sensitivity to 15- and 60-minute thresholds. Validate cross-source topic matches manually before using them.

Behavior labels (multiple labels may coexist):
- Learning: requesting conceptual explanations.
- Verification: requesting a check of one's own solution.
- Guided: requesting step-by-step guidance.
- Direct answer: requesting a short result.
- Delegation: asking AI to perform the substantive task or produce the main deliverable.
- Critical: explicitly challenging an answer, identifying an error, or requesting alternative verification.

Use unknown where evidence is insufficient. A brief answer request is not automatically delegation; a follow-up question is not automatically critical. Topic categories will include academic, programming, everyday decisions, planning, and other.

Primary rates:
- AI-first = AI-first observed research sessions / all eligible observed research sessions with a known first source.
- Delegation rate = eligible ChatGPT sessions with delegation / eligible ChatGPT sessions.
- Critical rate = answered eligible ChatGPT sessions with critical interaction / answered eligible ChatGPT sessions.

Report denominators, unknown counts, and coverage alongside rates. An observed gap between events is not true research duration.

## 7. Planned analysis

1. **Data audit and cleaning:** verify schemas, extract events locally, standardize time zones, remove duplicates, document missing data, check a random sample of records, and maintain a data dictionary.
2. **Sessionization and annotation:** validate cross-source matching with approximately 30–50 candidate matches; pilot the behavior-labeling guide with 30 examples, then target 300–500 manual labels as data permit. Recheck a subset for consistency.
3. **Exploratory data analysis (EDA):** examine monthly source activity, AI-first trends and denominators, early/late behavior rates, topic differences, source sequences, and observed pre-AI time gaps.
4. **Hypothesis testing:** construct early/late proportions and contingency tables; check assumptions, temporal dependence, and sample adequacy. Prefer uncertainty estimation using weekly blocks and block bootstrap where feasible. Report effect sizes (percentage-point differences), confidence intervals, appropriate test statistics and p-values when supported, and Holm-adjusted p-values. Use chi-square or Fisher exact only where justified, documenting independence limitations; if data are too sparse, report descriptive evidence instead. Consider period/topic logistic regression if adequate data exist.
5. **Machine learning:** for sessions with at least two user messages, predict delegation in messages after the first. Use only features available at the first message (its text, length, initial time, and topic if known at that point). Compare a naive DummyClassifier baseline with TF-IDF plus logistic regression; consider a second model only if data permit. Split chronologically into train/validation/test (target 60/20/20), keeping each session/conversation in one partition. Fit preprocessing on training data only. Select settings on validation, then evaluate the untouched test set with accuracy, precision, recall, F1, macro-F1, confusion matrix, and class counts. If labels are insufficient, document a pilot or a pre-result change to the alternative first-message intent classification task; do not claim reliable generalization.

## 8. Privacy and limitations

Raw exports, message text, URLs containing personal details, detailed timestamps, embeddings, and third-party information will not be uploaded to ChatGPT, public GitHub, or Colab. Raw parsing and sensitive-text processing will occur locally. Only privacy-reviewed, aggregated or suitably de-identified outputs will be published; suppress small cells, and inspect notebooks and commit history before making the repository public.

Limitations include a single participant, incomplete and deleted histories, unobserved research, device and retention changes, uncertain session matches, manual-label ambiguity, topic mix, exam periods, and temporal dependence. Findings describe associations in recorded behavior, not causality or medical/psychological dependence.

## 9. Deliverables and course compliance

Proposed fixed repository name: `personal-ai-reliance-study`.

- Phase 0: research plan.
- Phase 1: source inventory and coverage metadata.
- Phase 2: safe folder structure, local Python/Jupyter or suitable environment, and GitHub setup.
- Phase 3: cleaning notebook, coverage audit, and data dictionary.
- Phase 4: session and annotation protocol.
- Phase 5: EDA notebook and privacy-reviewed figures.
- Phase 6: hypothesis testing notebook and statistical interpretation.
- Phase 7: ML notebook and evaluation, conditional on data adequacy.
- Phase 8: README, reproducibility instructions, accessible report/presentation, final delivery.

Push meaningful commits regularly; keep the repository name unchanged, make it public before evaluation after a privacy audit, ensure presentation materials are directly accessible via GitHub, submit the repository URL on time, and complete the required review of 10 peers' projects.

The official course instructions assess novelty, execution, presentation, and peer-evaluation participation. ML is part of this project's agreed plan, not an explicitly stated course-wide requirement in the supplied instructions. Confirm the latest deadlines, course language and permitted/disclosed AI assistance with the course portal or TA before proceeding with assessed code and submission.

**First commit (after repository setup):** Initialize project and research plan.

## 10. Open items

- Exact dates, counts, retention settings and source coverage.
- Local export schemas and feasible source matching.
- Final analysis windows, fixed before outcome inspection.
- Course deadline and AI-use/disclosure requirements.

No data have been downloaded or analyzed, and no results have been claimed.

## References

- Course Project Instructions, pp. 1–2.
- AI Reliance Project Agent Guide, pp. 1–10.
