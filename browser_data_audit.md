# Browser Data Audit

## Data Sources

- Chrome: 5,387 browser visit records.
- Safari: 34,422 browser visit records.
- Google Takeout: only one dated activity record.
- ChatGPT export: pending verification.

## Data Quality

No missing URLs, missing timestamps, invalid
timestamps, or duplicate visit IDs were detected
within either browser dataset.

## Search Extraction and Cleaning

Google search page visits identified:

- Chrome: 192
- Safari: 6,731

Consecutive records with the same normalized
query within the same browser were grouped
using a five-second gap threshold.

| Browser | Original records | Search groups |
|---|---:|---:|
| Chrome | 192 | 153 |
| Safari | 6731 | 1906 |
| Total | 6923 | 2059 |

The resulting groups are estimates, not verified
independent search actions.

## Sensitivity Analysis

| Threshold (seconds) | Chrome | Safari |
|---|---:|---:|
| 1 | 171 | 2552 |
| 5 | 153 | 1906 |
| 15 | 148 | 1674 |
| 30 | 145 | 1620 |
| 60 | 140 | 1568 |

## Validation

A stratified random sample of 20 search records
was inspected. All extracted queries matched
the independently decoded original queries.

## Preliminary Common Observation Period

September 23, 2026 - December 19, 2026.

- Calendar days: 88
- Chrome recorded days: 70
- Safari recorded days: 86
- Both browsers: 69
- At least one browser: 87
- Neither browser: 1

The final joint analysis period will also depend
on ChatGPT data coverage.

## Limitations and Privacy

Missing records cannot be interpreted as inactivity.
Historical AI-free behavior is not currently
established by the available browser data.

Cross-browser duplicate candidates have not
been automatically removed.

Raw data, private queries, URLs and conversation
contents will remain outside the public repository.
