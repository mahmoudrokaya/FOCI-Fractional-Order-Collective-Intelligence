# Local verification, CP01D.2.2B

Tested on Linux, Python 3.12.16, NumPy 2.3.5, psutil 7.2.2. Python 3.10 grammar checks passed. Actual Python 3.10/Windows execution remains necessary. The accepted Windows CP01D22A-R1 Full02 archive was used read-only, including hash verification; no protected or actual benchmark data were accessed.

| Validation | Quick | Full |
|---|---:|---:|
| Self-test groups | 9/9 | 9/9 |
| Mask families | 14/14 | 105/105 |
| Level records | 42/42 | 315/315 |
| Allocation cases | 20/20 | 600/600 |
| Progressive records | 80/80 | 3600/3600 |
| Spatial coupling cases | 90/90 | 675/675 |
| Mask/allocation errors | 0 | 0 |
| Elapsed seconds | 2.789 | 121.427 |

All 14 overlapping quick/full mask probe hashes and all 20 overlapping allocation signature hashes matched. Cross-checked 105 distinct mask identities, 600 distinct allocation identities, exact quota records, nested-family checks, per-sector count conservation, aggregate slot budgets, monotonic progression and final union. The allocation audits comprised 480 exact interval sweeps, 24 exhaustive concealed-domain audits, 96 sampled union estimates with exact quota by bijection. ZIP integrity verified for all records. Payload policy check intentionally skipped two mask cases, correctly reported REVIEW_REQUIRED and returned nonzero exit; existing-run guard prevented overwrite.

## Example result: largest universe, E=4, 50% concealment

Median recovered concealed-token fractions over the three full local repetitions (rounding for display):

| Profile | 75% aggregate assignment budget | 125% aggregate assignment budget |
|---|---:|---:|
| ID01-COMPLEMENTARY | 75.00% | 100.00% |
| ID02-INDEPENDENT (sample estimate) | 56.19% | 77.69% |
| ID03-SHARED-CORE | 46.875% | 78.125% |
| ID04-REDUNDANT | 18.75% | 31.25% |
| ID05-IMBALANCED | 75.00% | 100.00% |

The interval results follow analytically from their allocation definitions. The independent profile values are descriptive estimates, not certified uniformity. For example, the equal aggregate assignment budget does not ensure equal accessible information. The native/scrambled spatial panel further illustrates that equal union cardinality does not ensure equal spatial coverage.

No result measures solution recovery, inference, or collective intelligence. No mechanism is chosen for production. The full local execution demonstrates software feasibility only; user Windows timings and diagnostics must be reviewed.

The included result ZIPs are verification evidence. Leave them inside the package or extract into a separate verification directory, not your existing Results tree.
