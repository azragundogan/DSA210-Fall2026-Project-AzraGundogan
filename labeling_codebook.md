# Behavioral Labeling Codebook

## Session Construction

Events concerning the same topic may be grouped
within a 30-minute inactivity window.

Time proximity alone is insufficient to establish
that two events belong to the same topic.

Sensitivity analysis will use 15-minute and
60-minute windows.

## Research Eligibility

Include information-seeking, learning and
problem-solving activities.

Exclude purely navigational or transactional events.
Mark ambiguous cases as uncertain.

## Behavioral Labels

- Learning: requesting explanations or understanding.
- Verification: checking an existing answer or claim.
- Guided problem-solving: requesting hints or guidance.
- Direct answer: requesting an answer without guidance.
- Delegation: requesting completion of a substantial task.
- Critical interaction: challenging, correcting or
  explicitly questioning an answer or its evidence.

Multiple behavioral labels may coexist.

Uncertain or incomplete observations must not
automatically be treated as negative labels.

## Machine Learning Target

Predict delegation in later user messages using
features from the first user message only.
Include sessions with at least two user messages.

## Validation

Conduct a pilot labeling exercise before full labeling.
Manually review candidate cross-source session matches.

## Interpretation

Behavioral categories measure observable usage
patterns, not psychological dependency or causal
cognitive deterioration.


## Label Encoding

- 0: No
- 1: Yes
- 2: Uncertain
- -1: Not applicable

Critical interaction is not applicable to
unanswered sessions.

Later delegation is not applicable to sessions
containing fewer than two user messages.

## Browser Eligibility Pilot

30 manually labeled search groups:
- Research: 12
- Non-research: 14
- Uncertain: 4

The stratified pilot is not representative of
the full browser dataset.

## Labeling Tool Validation

The interface was tested on two synthetic sessions.
Synthetic records will not enter the real analysis.
