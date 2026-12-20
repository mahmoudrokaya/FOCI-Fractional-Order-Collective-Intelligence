# CP01D.2.5 — Collective Stagnation, Scalability, and Adaptive Communication

Version 1.0 • Development-stage synthetic evidence experimentation • Python 3.10 compatible source

## Research purpose

Can a collective recover a unique correct mathematical formulation when every individual begins with incomplete evidence, under a restricted communication budget? A collective opportunity is defined before the protocol runs: no expert initially has a unique correct model, but the union of available evidence uniquely identifies the true model. Distinguish collective failure despite accessible sufficient information from cases where the accessible union is insufficient. This checkpoint does not yet test the optimization solutions themselves.

CP01D.2.4 delivered 3,780 scenarios, 15,120 trajectories and 30,240 budget outcomes, including 1,211 collective opportunities. All four prior protocols failed in 547 opportunities at the long cap. The present study extends those exact scenarios without choosing policies based on their historical success.

## Design

- Keep all 3,780 accepted inherited CP01D.2.4 scenarios. Preserve the original four policies and independently validate every inherited short and long prefix against the accepted archive.
- Add one nested eight-expert counterpart for each four-expert scenario (1,890). Each original private evidence multiset is deterministically split in two (sorted by atom ID, alternating). Public evidence, total evidence slots and accessible union remain identical to its parent. Recompute initial individual readiness. This tests changes associated with fragmentation and number of experts jointly; it does not isolate them individually.
- All original problem families (MAX_CUT, MIN_BISECTION, MIN_VERTEX_COVER); all inherited concealment masks, profiles, budgets and replicates. Quick uses n=6, rep=0, with both original counts and nested eight-expert allocations. Full includes n=6, 8, 12.
- Nine candidate policies, three budget snapshots per trajectory. Let F=4+n(n-1)/2. SHORT=ceil(F/2), LONG=F, EXPERT_SCALED=F×E/4, in admitted request/reply transactions. Each transaction has two messages; both messages' canonical UTF-8 JSON bytes are recorded. E=4 scaled repeats LONG, not an independent observation.

| Policy | Role |
|---|---|
| CYCLIC_PULL | Original cyclic pull baseline |
| TARGETED_FIXED | Original targeted baseline |
| TARGETED_ADAPTIVE | Original adaptive targeted baseline |
| TEAM_ADAPTIVE | Original team consultation baseline |
| TARGETED_MATCHED | Targeted adaptive + idealized recipient-side admission arbitration |
| TARGETED_NEAR | Matched + priority for locally near-ready experts (2–3 compatible models); waiting ≥2 rounds takes precedence |
| TARGETED_PROBE | Matched + stall-triggered probe of up to three unresolved fields |
| TEAM_MATCHED | Team adaptive + recipient-side arbitration |
| TEAM_PROBE | Team matched + stall-triggered multi-field probe |

No receiver can accept more than one admitted request per round in the matched candidates. Unadmitted proposals are tallied but are not counted as transmitted messages. Real control-plane costs are not modeled. A probe requests up to three local unresolved fields but can receive at most one atom. Stagnation means at least two consecutive non-improving admitted consultations; the next informative refinement constitutes recovery. At every round, donors see round-start observations only. All policy decisions use local evidence and declared headers; evaluator truth and accessible-union references are used only for scoring and verification.

Quick: 630 scenarios (420 inherited + 210 nested), 5,670 trajectories, 17,010 snapshots.
Full: 5,670 scenarios (3,780 inherited + 1,890 nested), 51,030 trajectories, 153,090 snapshots.

## Install

Root:
`D:\48\481\New Papers\Fract_Fract_Paper\Experiments`

Extract the ZIP into a temporary folder. Copy the **three new scripts** from its Code folder into your existing Experiments\Code. Do not replace or edit previously validated scripts. If any of the four prerequisites are missing, exact validated copies are in validated_dependencies; copy missing files into Code only. Do not normalize file line endings; hashes are enforced. No additional package installation is required (standard library only). Use the same Python 3.10 environment as prior checkpoints.

The two input archives must already exist, unmodified, under Experiments\Results:

| Input | SHA-256 |
|---|---|
| CP01D23_Semantic_Evidence_Results.zip | b68e1f9dfe781c01b1c3475141c06392a3a4f02bfa6fe31bee7939cdd03f2d3c |
| CP01D24_Active_Consultation_Results.zip | a95dfa8fe016a34221b5c26d65427e76504e2d46ad8e301b0c4d25ef52dc9126 |

The latter is the accepted full Windows result, uploaded as 01-CP01D24_Active_Consultation_Results.zip. If your filename differs, pass `--d24-archive "full path"` to both runner and auditor; likewise `--prior-archive` for a renamed CP01D23 archive. Do not change content or bypass hash validation.

## Windows PowerShell: initial acceptance

```powershell
$Root = "D:\48\481\New Papers\Fract_Fract_Paper\Experiments"
Set-Location "$Root\Code"

$env:OMP_NUM_THREADS = "1"
$env:OPENBLAS_NUM_THREADS = "1"
$env:MKL_NUM_THREADS = "1"
$env:NUMEXPR_NUM_THREADS = "1"
$env:PYTHONHASHSEED = "4812037"

py -3.10 -m py_compile ".\FOCI_Adaptive_Communication_Core.py" ".\CP01D25_Collective_Stagnation_and_Adaptive_Communication.py" ".\CP01D25_Audit_Results.py"
if ($LASTEXITCODE -ne 0) { throw "Compilation failed" }

py -3.10 -u ".\CP01D25_Collective_Stagnation_and_Adaptive_Communication.py" --self-test
if ($LASTEXITCODE -ne 0) { throw "Self-test failed" }

py -3.10 -u ".\CP01D25_Collective_Stagnation_and_Adaptive_Communication.py" --quick
if ($LASTEXITCODE -ne 0) { throw "Quick run failed" }

py -3.10 -u ".\CP01D25_Audit_Results.py" "$Root\Results\CP01D25_Quick_Stagnation_Scalability_Results.zip" --recompute
if ($LASTEXITCODE -ne 0) { throw "Replay audit failed" }

Get-Content "$Root\Results\CP01D25_Quick\07_summary.json" -Raw
```

Accept only if all five self-tests pass, benchmark says STAGNATION_SCALABILITY_BENCHMARK_COMPLETE with errors=0, audit says REPLAY_VERIFIED with 630 scenarios, 5,670 trajectories, 17,010 snapshots, and 3,360 historical budget rows. On a repeat run use --tag R1, R2, etc. This creates a distinct result folder and archive (e.g. CP01D25_Quick_R1_Stagnation_Scalability_Results.zip); adjust audit and Get-Content paths accordingly. Existing results are never overwritten.

## Full run — only after review of the Windows quick output

Allow several minutes or longer and leave at least 5 GB free for uncompressed logs and compressed archive. Full runtime has not been measured locally.

```powershell
py -3.10 -u ".\CP01D25_Collective_Stagnation_and_Adaptive_Communication.py"
if ($LASTEXITCODE -ne 0) { throw "Full run failed" }
py -3.10 -u ".\CP01D25_Audit_Results.py" "$Root\Results\CP01D25_Stagnation_Scalability_Results.zip" --recompute
if ($LASTEXITCODE -ne 0) { throw "Replay audit failed" }
Get-Content "$Root\Results\CP01D25\07_summary.json" -Raw
```

Full expected 30,240 verified historical budget outcomes and 15,120 verified historical event prefixes; audit should show 5,670 scenarios and 153,090 snapshots. Upload the result ZIP for analysis. The auditor verifies every delivery, state, numerical counter, published aggregate, source fingerprint, and historical result; --recompute also validates each protocol's policy decisions and admission metadata. The default mode is a faster read-only independent replay without policy recomputation.

## Outputs (new Results folder)

- 00_provenance.json: input fingerprints and prior statuses.
- 01_self_tests.json: deterministic mathematical and transport tests.
- 02_scenario_reference.csv: pre-run readiness and evidence union, parent relation, metadata.
- 03_protocol_results.csv: per protocol and budget statistics, model counts, readiness, team labels, stalls, recovery, contention, bytes, and per-expert attempts.
- 04_event_ledger.jsonl: exact request/reply events and per-round admission counts.
- 05_summary_by_panel.csv: grouped summaries including size and expert count strata.
- 06_paired_analysis.json: matched mechanism comparisons, budget transitions, retrospective coverage, parent–child comparisons.
- 07_summary.json: status, counts, fingerprints, limitations.
- 08_errors.json: errors.

## Validation already performed locally

On Linux Python 3.12.16: compiled seven source files; parsed all with Python 3.10 grammar; five self-tests passed. The 630-case quick run completed, 5,670 trajectories, 17,010 budget outcomes, 163,588 transactions, 327,176 messages; 3,360 historical budget rows and 1,680 event prefixes verified. Full replay with policy recomputation passed. A separate 18-scenario n=8/12 smoke test replayed 162 trajectories and 486 outcomes, checked 72 old-policy prefixes, and rejected a deliberately corrupted event. See local_validation. Actual Windows Python 3.10 and full production run remain to be performed.

Quick observations (not a policy decision): at LONG, among 147 inherited opportunities, the original four policies collectively failed on 62; after adding five candidates, 48 remained unresolved across all nine independent trials. Among 82 nested opportunities, the analogous counts were 67 and 55. Of 75 nested pairs that were opportunities in both parent and child, TARGETED_MATCHED succeeded in 71 parents but 14 children at LONG, and 26 children under EXPERT_SCALED. This identifies a fragmentation/coordination stress, not a causal separation of expert count from information distribution.

## Interpretation boundaries

These are descriptive paired development results; no significance or out-of-sample claim. Nine-policy retrospective coverage is not a realizable online portfolio under an equal collective budget. The priority and probe settings are provisional. Byte consumption is reported but not equalized; deferred headers, physical network and scheduler resource costs are not charged. No true parallel hardware execution, no cryptography, no data leakage from protected benchmark files, no real OS sandbox, no new evidence generation beyond the available pool, no heterogeneous optimization algorithms, and no fractional-order memory or NP-hard optimization performance claims. Team joining is an organizational state change, not free memory sharing or actual solver merging. Preserve the current research methods; future changes should be driven by experiments.
