# CP01D.2.4 — Active Evidence Discovery, Consultation and Collective Exploration

Version 1.0 | FOCI development checkpoint | Python 3.10+

## Scientific objective

Can experts who initially cannot formulate a problem obtain missing evidence through
bounded consultation, and can dynamic organization improve that process? This is a
formulation-discovery experiment, not an optimization-performance experiment.
No methods section is changed and none of the mechanisms is selected for production.

The accepted CP01D.2.3 **full** semantic evidence archive is reused, read-only.
It contains 27 synthetic problems (nine matched structures each with three family
templates: MAX_CUT, MIN_BISECTION, MIN_VERTEX_COVER), private/public evidence
assignments and evaluator references. Here we use a predeclared subset with physical
placement and 50% concealment, all seven masks, five distribution profiles, four
or eight experts and 75% or 125% total private-slot budgets. Selection does not use
success or oracle outcomes. The quick subset uses n=6, replicate 0, four experts,
both slot budgets, all three families, masks and profiles. Other earlier conditions
are retained, not deleted, but not rerun. Quick: 210 scenarios, 840 trajectories,
1,680 budget outcomes. Full: 3,780 scenarios, 15,120 trajectories, 30,240 outcomes.
The paired short and long snapshots are prefixes of the same trajectory.

## Installation

Extract the four new Python files directly into:
`D:\48\481\New Papers\Fract_Fract_Paper\Experiments\Code`

Keep the **unchanged** existing FOCI_Semantic_Evidence_Core.py there. Do not replace
older scripts or results. No extra pip packages are needed. The original accepted
archive must be in Results with the name CP01D23_Semantic_Evidence_Results.zip;
if renamed, provide its exact path with --prior-archive on the runner AND auditor.
A quick archive or a freshly regenerated prior archive is not accepted by the gate.
This deliberately pins the specific already-validated full input.

Expected SHA-256:
- Prior full ZIP: b68e1f9dfe781c01b1c3475141c06392a3a4f02bfa6fe31bee7939cdd03f2d3c
- FOCI_Semantic_Evidence_Core.py: 0da194e1f1b31998847436062dd195642404d74db6aa9b7504d0cc5bf6925e1c

Check hashes with PowerShell Get-FileHash -Algorithm SHA256 if the gate reports a
mismatch. Restore the accepted version rather than bypassing the gate.

## Run in Windows PowerShell

```powershell
$Root = "D:\48\481\New Papers\Fract_Fract_Paper\Experiments"
Set-Location "$Root\Code"
$env:OMP_NUM_THREADS = "1"
$env:OPENBLAS_NUM_THREADS = "1"
$env:MKL_NUM_THREADS = "1"
$env:NUMEXPR_NUM_THREADS = "1"
$env:PYTHONHASHSEED = "4812037"
py -3.10 -m py_compile .\FOCI_Active_Consultation_Core.py .\CP01D24_Active_Evidence_and_Collective_Exploration.py .\CP01D24_Audit_Results.py .\CP01D24_Analyze_Paired_Outcomes.py
if ($LASTEXITCODE -ne 0) { throw "Compilation failed" }
py -3.10 -u .\CP01D24_Active_Evidence_and_Collective_Exploration.py --self-test
if ($LASTEXITCODE -ne 0) { throw "Self-test failed" }
py -3.10 -u .\CP01D24_Active_Evidence_and_Collective_Exploration.py --quick
if ($LASTEXITCODE -ne 0) { throw "Quick experiment failed" }
py -3.10 -u .\CP01D24_Audit_Results.py "$Root\Results\CP01D24_Quick_Active_Consultation_Results.zip" --recompute
if ($LASTEXITCODE -ne 0) { throw "Quick audit failed" }
```

Review the quick summary first. When accepted, proceed:

```powershell
py -3.10 -u .\CP01D24_Active_Evidence_and_Collective_Exploration.py
if ($LASTEXITCODE -ne 0) { throw "Full experiment failed" }
py -3.10 -u .\CP01D24_Audit_Results.py "$Root\Results\CP01D24_Active_Consultation_Results.zip" --recompute
if ($LASTEXITCODE -ne 0) { throw "Full audit failed" }
Get-Content "$Root\Results\CP01D24\07_summary.json" -Raw
py -3.10 -u .\CP01D24_Analyze_Paired_Outcomes.py "$Root\Results\CP01D24_Active_Consultation_Results.zip" --output "$Root\Results\CP01D24_Paired_Analysis.json"
```

The run refuses to overwrite existing directories or archives. Use --tag Run02
(or another unique alphanumeric tag), for instance --quick --tag Run02, if needed.
The corresponding quick ZIP will be CP01D24_Quick_Run02_Active_Consultation_Results.zip.
For a different parent directory use --root PATH. There is no need to extract the
prior archive. Allow several minutes for full execution and replay, and at least
1 GB of free disk space for the uncompressed evidence log, generated archive and
repeat runs. The manifest hashes assume byte-identical sources (no line-ending
conversion or editor save of the original semantic core).

## Mechanisms compared

| Protocol | Consultation strategy |
|---|---|
| CYCLIC_PULL | Blind round-robin request to peers; one not-previously-sent atom may be returned. |
| TARGETED_FIXED | Prioritize a locally unresolved semantic field; cycle peers. |
| TARGETED_ADAPTIVE | Prioritize locally unresolved fields and peer-field history; penalize failures; after two consecutive non-improving calls, rotate branch focus and query priority. |
| TEAM_ADAPTIVE | Adaptive consultation plus simple initial pair affiliations, weak within-team preference (outside-team during stall), and invitations from locally ready agents to ambiguous peers. |

An invitation advertises family and formulation hash only, not a validated
solution. A compatible ambiguous recipient may accept one competing invitation,
changing its own affiliation. The sender learns this acknowledgement. Membership
does not give access to anyone else's evidence or merge whole teams. A joined
expert must continue obtaining evidence through charged exchanges. The recipient
can respond substantively to only one incoming request per round (rotating
deterministic priority); other requests produce BUSY replies. All proposals use
round-start knowledge; atoms can be relayed only in later rounds. Local focus
affects consultation preference, never eliminates compatible branches. The four
mechanisms represent candidates for exploration, not an exhaustive taxonomy.

## Budget and measurement

Let F be the number of fields in the public hypothesis schema, 4 + n(n-1)/2.
The short cap is ceil(F/2) and the long cap is F transactions per collective.
Each transaction costs two message units (request and reply), including failures,
busy responses and invitations. At most one atom can be transferred per reply.
Actual serialized UTF-8 bytes are recorded; caps are matched in message units,
not bytes, computational effort or wall-clock time. A cap can stop partway through
a round; the short stage is a fixed prefix of the long run, with a round boundary
at the short cap. Attempts do not constitute independent statistical observations.

The evaluator, outside decision logic, computes the accessible union of public
and private evidence and initial readiness. An agent is ready only if its own
locally inferred semantic model is unique. Correctness is independently checked
against the synthetic oracle. The union is not made available to agents; it is
a diagnostic ceiling. All inherited observations are truthful and inference uses
STRICT_ALL. The hash and archive checks protect provenance, not runtime security.

Primary outcomes:
- INITIAL_READY: at least one expert could already correctly formulate the problem.
- COLLECTIVE_RESOLVED: no expert was initially ready, but at least one becomes
  ready solely through bounded consultation.
- PROTOCOL_UNRESOLVED: the accessible union uniquely formulates the problem, yet
  no expert becomes ready within the protocol's tested cap.
- INFORMATION_LIMITED: the accessible union remains ambiguous; additional
  consultation of the same evidence cannot uniquely identify the model under
  the current catalog.
The main denominator is collective opportunities (union unique, nobody initially
ready). Report resolved/opportunities, not merely all successful cases. Other
measurements include number of newly ready agents, all-ready cases, first-ready
round/messages, remaining model count, receipts (new/duplicate/informative),
messages and encoded bytes, invitation contention, accepted invitations, team
changes, stall episodes, recoveries and focus switches. Stalls are two consecutive
non-improving calls by an ambiguous expert; a recovery is a subsequent local
model-count reduction. Branch-switch counts include bookkeeping focus changes
when a prior focus is eliminated, even in the blind protocol; they are not proof of
independent optimization branches or achieved exploration diversity.

## Outputs and acceptance

Each ZIP contains:
- 00_provenance.json — exact input SHA-256 and prior source hashes.
- 01_self_tests.json — five synthetic sanity checks.
- 02_scenario_reference.csv — initial and accessible-union diagnostics.
- 03_protocol_results.csv — both budget outcomes for each trajectory.
- 04_event_ledger.jsonl — every request/reply and delivery event, in order.
- 05_summary_by_protocol.csv — paired protocol/budget totals.
- 06_summary_by_condition.csv — strata by family, n, experts, slots, mask/profile.
- 07_summary.json — status, counts, limitations, code fingerprints and environment.
- 08_errors.json — errors (empty for accepted run).

The independent replay reconstructs round-start observations, actual receipts,
resource usage, team membership and terminal model/state hashes and correctness
from the prior ledger and the saved messages. Use --recompute to additionally
reproduce policy decisions and history counters. The default audit alone does
not independently certify those counters. Required: no errors, five passing
self-tests, planned outcome counts and REPLAY_VERIFIED with --recompute before
scientific interpretation. The separate read-only paired analysis utility provides pairwise wins/losses, short-to-long recoveries, and the run IDs where every protocol failed despite collective opportunity. Its optional output refuses overwrite. Upload the quick/full ZIP, paired analysis JSON and replay console output;
do not upload protected data. Local verification files included with the package
are developer-side synthetic tests, not user's Windows experimental records.

## Scientific limits / next research decisions

The known template space is finite and small; evidence is synthetic and truthful.
No external discovery source, unknown problem family, corruption/disagreement
stress test, evaluator-independent certification, expert solver heterogeneity,
operating-system parallelism, adaptive execution budgets, fractional-order memory
or actual NP-hard optimization is tested here. Team behavior is a minimal
abstraction rather than a biologically complete colony or a proof of superiority.
No protected production, calibration or evaluation specifications are loaded.
Procedural access boundaries are not a security sandbox. Strong performance only
supports this selected design; failure does not prove nonexistence of a solution.
Compare message/byte costs, matched paired outcomes, mask/family/size strata, and
failure trajectories before selecting refinements. Keep weaker alternatives where
they reveal useful behavior. The next checkpoint should be guided by observed
failures and competing-branch behavior, not by a preselected mechanism.

Primary research input: the accepted CP01D.2.3 full archive and its existing
semantic core; these are recorded in 00_provenance.json, not external claims.

## Local test observations

Local execution used Python 3.12.16 on Linux, with Python 3.10 grammar parsing and
compilation of the four new scripts. Actual Windows Python 3.10 compatibility must
be confirmed by the supplied Windows self-test and replay. All 210 quick and
3,780 full scenarios executed without errors; the common quick/full scenario
references, budget outcome rows and event traces matched exactly. Five internal
self-tests passed and the quick archive passed independent replay including
decision recomputation. Full event replay status is reported separately in
Local_Verification. The full local run took about 192 seconds (not a Windows
performance prediction). No local run is evidence of physical parallel speedup.

Of 1,211 collective opportunities in the full experiment, long-budget recovered
counts were 50, 550, 555 and 596 for CYCLIC_PULL, TARGETED_FIXED, TARGETED_ADAPTIVE
and TEAM_ADAPTIVE respectively. In 547 opportunities all four failed at the long
cap. TEAM_ADAPTIVE uniquely succeeded relative to TARGETED_ADAPTIVE in 95
opportunities, while TARGETED_ADAPTIVE uniquely succeeded relative to TEAM_ADAPTIVE
in 54. These are paired synthetic descriptive counts, not inferential statistics.
Retain all four candidates; evaluate the greater communication use of the
team protocol and its fewer all-experts-ready outcomes before refinement.
