# CP01D.2.2B — Structured Concealment Mechanisms and Information Distribution

## Purpose

This checkpoint follows the accepted CP01D.2.2A-R1 Full02 run (60/60 completed, no skips/errors). It investigates **how the geometry of missing information and how its distribution across experts can change collective access to it**, independently of the eventual expert decision rules, communication protocol, optimization algorithms and fractional memory.

The result is a synthetic controlled experimental substrate, not a complete FOCI implementation. A rank represents a synthetic access token. A hidden rank is not a secret solution, a true constraint or a graph vertex unless a future benchmark mapping explicitly establishes that interpretation. We do not access any protected mathematical specification, real benchmark mask, calibration/evaluation population, or historical solution. No claim of NP-hard problem solution, collective discovery of truth, or novelty follows from an access-set union.

## Dependencies and installation

Use the existing configured Python 3.10.11 environment (NumPy 2.2.6; psutil 7.2.2). There is no additional dependency, GPU requirement, or internet request. Two new Python files belong in the existing Code directory:
- `FOCI_Structured_Concealment_Core.py`
- `CP01D22B_Structured_Concealment_and_Information_Distribution.py`

The previously validated `FOCI_Uniform_Mask_Core_R1.py` is required **unchanged** in the same directory. Do not overwrite it. The expected SHA-256 is `2368d775235e77a1171f637b7a54c030052cf0a9fad65194630c62854c22d1b3`. The accepted Full02 ZIP must be available at `Results\CP01D22A_R1_Full02_Uniform_Mask_Refinement_Results.zip`; if you moved it, provide `--prior-archive "FULL PATH TO THE ACCEPTED ZIP"`. The runner checks its exact SHA-256 and acceptance records. No source or old report is changed. In case of a different archive hash, do not bypass the check: inspect which earlier run/archive is being used.

```powershell
$Root = "D:\48\481\New Papers\Fract_Fract_Paper\Experiments"
Set-Location "$Root\Code"
$env:OMP_NUM_THREADS = "1"
$env:OPENBLAS_NUM_THREADS = "1"
$env:MKL_NUM_THREADS = "1"
$env:NUMEXPR_NUM_THREADS = "1"
$env:PYTHONHASHSEED = "4812037"

py -3.10 -m py_compile ".\FOCI_Structured_Concealment_Core.py" ".\CP01D22B_Structured_Concealment_and_Information_Distribution.py"
if ($LASTEXITCODE -eq 0) {
    py -3.10 -u ".\CP01D22B_Structured_Concealment_and_Information_Distribution.py" --self-test
    if ($LASTEXITCODE -eq 0) {
        py -3.10 -u ".\CP01D22B_Structured_Concealment_and_Information_Distribution.py" --quick
    }
}
```

Quick results:
```powershell
Get-Content "$Root\Results\CP01D22B_Quick\13_summary.json" -Raw
```

If the quick run passes, upload its ZIP for examination before running the complete benchmark:
```powershell
py -3.10 -u ".\CP01D22B_Structured_Concealment_and_Information_Distribution.py"
```

The untagged output directory is `Results\CP01D22B` and archive `CP01D22B_Structured_Concealment_Results.zip`. The quick versions include `_Quick`. For safe reruns use `--tag Full02` (or other unused ASCII name), never delete previous results.

Optional targeted large run:
```powershell
py -3.10 -u ".\CP01D22B_Structured_Concealment_and_Information_Distribution.py" --sizes 897391892 --reps 1 --tag LargeOnly
```

For a custom size list or repetitions, a tag is mandatory. A child process per mask is supervised sequentially, sampled for RSS every 20 ms and terminated after the default 240-second case timeout. The 768 MiB ceiling applies to explicit packed **payload**, not process RAM or additional workspace/index allocations. Allow several GiB of available RAM. The allocation-only panel uses small probes or endpoint sweeps, not an H-by-E full matrix for large H. No huge mask artifacts are retained. One run writes incremental JSONL records and final CSV/JSON reports. Failed/skipped/incomplete cases result in REVIEW_REQUIRED; an interrupted run may leave partial evidence intact. Use another tag to rerun.

## Experimental design

Three separate panels prevent an expensive, redundant full cross product of geometry, information budgets, and expert population sizes.

| Panel | Quick | Full |
|---|---:|---:|
| A: mask families (each three levels) | 14 | 105 |
| A: level-specific geometry records | 42 | 315 |
| B: expert allocation scenarios | 20 | 600 |
| B: progressive union records (one per arriving expert) | 80 | 3600 |
| C: spatial-coupling scenarios | 90 | 675 |

Full sizes: 4,032; 1,047,552; 10,000,000; 448,695,946; 897,391,892. Three repetitions. Quick sizes: first two; one repetition. All mask methods see the same probe positions within a given size/replicate. Allocation profiles have the same hidden-domain probes and expert arrival permutation within each condition, with domain-separated random seeds. Method-specific keys avoid additive adjacent-seed shifts. Different synthetic draws are not experimental subjects; this remains descriptive computational testing.

## Panel A: global concealment geometry

Let N be universe size and q_r= floor((N*r+50)/100), r=10,30,50. H_r is the concealed subset of size q_r (approximate for UM02). The public set is the complement.

The three new structured families retain exact cardinality and nested masks by mapping rank x to a bijective order p(x), then setting H_r={x:p(x)<q_r}.

| ID | Definition |
|---|---|
| UM02-R1 | Validated approximate keyed-score reference; nested. |
| UM03-R1 | Validated implicit Feistel permutation reference; exact by construction, nested. |
| UM04-R1 | Validated independent packed subsets; exact, deliberately not nested across levels. |
| UM07 | Validated packed four-category nested reference; exact. |
| SC01-WINDOW | Seeded circular contiguous interval, p(x)=(x-offset) mod N. |
| SC02-STRATIFIED | Divide rank axis into eight near-equal contiguous sectors; rotate internally and interleave sector orders so per-sector hidden counts differ by at most one. Contiguous portions within sectors, not uniform sampling within sectors. |
| SC03-HOTSPOT | Prioritize two opposite sectors (seeded choice), interleave within the priority band, then interleave remaining sectors. This concentrates early concealment in separated regions. |

For N<8 the number of sectors is min(N,8). Structured masks use only O(number of sectors) metadata, represented by a finite permutation. Exact analytic sector counts are independently computed and checked on small domains. Their total sums to q. SC01 uses interval intersection lengths. SC02 and SC03 count the interleaved order positions in each sector analytically. This proof structure does not establish randomized uniformity of structured masks, which is intentionally not their objective.

For packed masks, exhaustive byte-level audits directly count quotas. UM03 and SC structured maps are exhaustively tested up to 65,536 ranks; larger domains establish exactness by bijective construction and perform sampled inverse round trips in both directions. UM02 is fully counted only up to 2,000,000 ranks; above that cardinality is a probe estimate. No approximate count is misreported as exact.

Report:
- Per-level hidden fraction, exact/estimated cardinality, sector rates, sector spread.
- Adjacent pair frequency and excess relative to ideal uniform fixed-size mask q(q-1)/(N(N-1)); UM02's independent-score approximation uses (q/N)^2.
- Conditional probability next rank is concealed given current rank concealed.
- Sample or exact region counts; exact analytic sector rates separately labeled.
- Generation, membership timing (number of queried ranks recorded), audit, sampled RSS, and payload bytes.

Small N is exhaustive; large N uses 100,000 with-replacement samples. Adjacent probes sample valid linear pairs (x,x+1); not circular pairs. Sectors represent synthetic rank geometry, **not** graph communities, physical/image regions or constraint categories.

## Panel B: distributing concealed tokens to experts

This panel is deliberately independent of geometry. Suppose H concealed ranks are mapped to ordinals 0,...,H-1. For E experts, distribute total assignment slots S = min(EH, floor((H*r+50)/100)), for r=75 or 125. Multiple assignments of the same token each consume a slot. No private information is created outside the hidden set.

The full panel covers N's five sizes, hidden levels 30% and 50%, populations of 4 and 8 experts, 75% and 125% of H in aggregate slots, five profiles and three repetitions. Quick uses only 50%, E=4, two sizes, both budgets, one repetition. These are initial controlled choices, not a final definition of an expert population.

For comparability, all profiles except ID05 have quotas b_i equal up to a one-token rounding difference, summing to S. ID05 uses the same S with unequal capped weights 1,...,E.

| ID | Allocation | Exact union under construction |
|---|---|---|
| ID01-COMPLEMENTARY | Consecutive cyclic intervals; first sweep non-overlapping | min(H,S) |
| ID02-INDEPENDENT | Each expert uses its own seeded Feistel ordering threshold b_i | Exact quotas; union measured, not assumed |
| ID03-SHARED-CORE | Common c=floor(min(b_i)/2) tokens, then complementary cyclic private intervals over H-c | c+min(H-c,S-Ec) |
| ID04-REDUNDANT | Nested prefixes of the concealed ordinal universe, intentionally highly overlapping | max(b_i) |
| ID05-IMBALANCED | Capped weighted apportionment of S, then complementary cyclic intervals | min(H,S) |

For ID02 the ideal independent uniform-subset reference for union fraction is 1-product_i(1-b_i/H). Exact cardinality is established by per-expert bijection, sampled inverse checks and small-domain exhaustive tests; ideal uniformity is not certified. The actual union and pair overlaps are estimated from 20,000 with-replacement hidden probes at large H; smaller H up to 65,536 is exhaustively enumerated.

For all interval profiles, an endpoint sweep counts membership signatures (which expert sees which token) exactly, independent of H. Direct exhaustive counts at small H independently validate that sweep. Individual quotas, sum of multiplicities, union, and monotonic progressive union are checked.

Quantities:
- Expert budgets, Gini imbalance, overlap/intersection counts or sample intersection counts, mean pair Jaccard, multiplicity histogram.
- Union of private sets (recoverable concealed fraction), remaining hidden fraction, public-plus-private collective accessible fraction (N-H+|union|)/N.
- Duplicate assignment fraction (S-|union|)/S; for large independent allocation, a sample ratio is explicitly marked.
- Per-expert progressive acquisition in a paired random arrival order, with marginal gain and zero observed gain flags. This is a descriptive pooling sequence, **not** an actual search policy, coalition decision, competition, or communication model.
- Conditional Wilson intervals for the fixed generated family's probe union frequency where sampling applies; not uncertainty across replicate seeds.

## Panel C: geometry/allocation coupling

For each exact nested geometry (UM03, UM07, SC01–SC03), reuse 50% concealment from Panel A. E=4 and aggregate slots=75% of H, five allocation profiles, two placements (native and scrambled; the independently permuted profile is evaluated once). There are nine cases per geometry/size/replicate.

Mapping from concealed global rank to ordinal 0,...,H-1:
- UM03: its permutation order.
- SC01/02/03: the structured concealment order.
- UM07: physical rank-prefix count, using a compact index of one cumulative counter per 64 packed bytes (256 ranks) plus a byte-level lookup. The prefix total is independently checked against H; the index cost/time is recorded separately. This is not an N-sized unpacked array.

Native placement uses that ordinal. Scrambled placement applies one independently keyed ordinal bijection; the distribution of membership signatures remains unchanged but their spatial placement can vary. The allocation seeds and budget are shared across geometries. Because native ordinal definitions differ, the **clean placement comparison is native versus scrambled within each geometry**. Cross-geometry differences combine concealment structure and native order; they do not isolate one factor. UM02 is excluded from this panel because its quotas are approximate; UM04 because levels are independent. Both remain Panel A alternatives, not retired production branches.

The global probe is reused. Conditional on sampled concealed ranks, measure recovered fraction, per-sector recovery rates, sector spread, and accessible-universe fraction. This differs from B's direct hidden-universe probe. A sector with no sampled hidden rank has undefined conditional rate; it is never conflated with zero recovery.

## Reports and review

All files are inside the checkpoint's new Results directory/archive (no previous experiment altered).

| Report | Contents |
|---|---|
| 00_provenance.json | Verified accepted R1 archive & code hashes |
| 01_self_tests.json | Nine self-test groups |
| 02_mask_worker_records.jsonl | Incremental complete worker results with stage traces, errors, level/spatial records |
| 03_mask_benchmarks.csv | Per-mask computational/audit records |
| 04_geometry_levels.csv | Geometry, cardinality, sector and local adjacency metrics |
| 05_spatial_coupling.csv | Per-geometry native versus scrambled private visibility and spatial recovery |
| 06_allocation_worker_records.jsonl | Incremental per-case allocation and progression evidence |
| 07_expert_allocation.csv | Budgets, private overlap, union, sampling/exactness modes, recovery, multiplicity |
| 08_progressive_recovery.csv | One row per expert arrival and incremental union |
| 09_allocation_errors.csv | Allocation exceptions (empty if none) |
| 10_mask_summary.csv | Min/median/max of successful performance cases |
| 11_allocation_summary.csv | Descriptive pooled-access and redundancy summary by matched condition |
| 12_spatial_summary.csv | Descriptive spatial coupling and index cost summaries |
| 13_summary.json | Expected vs observed coverage, limits, environment, source hashes, pass/review state |

Read `13_summary.json` first. Structural and budget checks constitute acceptance; observed differences in coverage and spatial spread are the subject of investigation, not automatic winners. The next scientific decision must be guided by measured effects and/or new alternative designs. In particular, full collective information coverage might still be insufficient to solve a problem: actual formulation, inference, conflict resolution, heterogeneous expertise, resource-bounded search and calls for assistance are later mechanisms, not assumed in this checkpoint.

## Sources / previous work

- Accepted CP01D.2.2A-R1 Full02 archive (SHA-256 and source fingerprints checked by runner).
- NumPy Generator / seed generation and hypergeometric documentation, used by the unchanged R1 mechanisms: https://numpy.org/doc/2.2/reference/random/generated/numpy.random.Generator.hypergeometric.html and https://numpy.org/doc/2.2/reference/random/parallel.html
- Exact set accounting, interval sweep, and structured permutation constructions are explicitly defined above. No claim that these elementary mechanisms are novel is made.
