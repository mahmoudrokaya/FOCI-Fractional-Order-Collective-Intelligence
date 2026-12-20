# CP01D.2.3 — Semantic Evidence Representation, Distribution and Problem Formulation Readiness

Version 1.0. Synthetic development only. No network access. No calibration,
exploratory or evaluation datasets, historical partitions, benchmark specs or
actual dataset masks are opened. Existing results are read-only.

## Installation (Windows, Python 3.10)

Extract the three **new** Python files at the ZIP root directly to:

`D:\48\481\New Papers\Fract_Fract_Paper\Experiments\Code`

Keep the existing validated `FOCI_Uniform_Mask_Core_R1.py` and
`FOCI_Structured_Concealment_Core.py` unchanged. The new runner checks their
SHA-256 hashes and the accepted user Windows full CP01D22B archive:
`Results\CP01D22B_Structured_Concealment_Results.zip`.
Expected archive SHA-256:
`369fc72f10a7ae31dfe1b42e6edac0405adc6e0823d520285ab54bfd3db89d57`.
The uploaded copy named `CP01D22B_Structured_Concealment_Results(1).zip`
has the same expected bytes; supply its path with `--prior-archive` if that
is the local filename. Do not rename or overwrite prior files unnecessarily.
No new dependency beyond NumPy and the previously validated cores.

Run PowerShell:
```powershell
$Root = "D:\48\481\New Papers\Fract_Fract_Paper\Experiments"
Set-Location "$Root\Code"
$env:OMP_NUM_THREADS = "1"
$env:OPENBLAS_NUM_THREADS = "1"
$env:MKL_NUM_THREADS = "1"
$env:NUMEXPR_NUM_THREADS = "1"
$env:PYTHONHASHSEED = "4812038"
py -3.10 -m py_compile ".\FOCI_Semantic_Evidence_Core.py" ".\CP01D23_Semantic_Evidence_and_Formulation_Readiness.py" ".\CP01D23_Audit_Results.py"
if ($LASTEXITCODE -eq 0) {
    py -3.10 -u ".\CP01D23_Semantic_Evidence_and_Formulation_Readiness.py" --self-test
    if ($LASTEXITCODE -eq 0) {
        py -3.10 -u ".\CP01D23_Semantic_Evidence_and_Formulation_Readiness.py" --quick
    }
}
Get-Content "$Root\Results\CP01D23_Quick\14_summary.json" -Raw
py -3.10 -u ".\CP01D23_Audit_Results.py" "$Root\Results\CP01D23_Quick_Semantic_Evidence_Results.zip"
```

After quick-run acceptance:
```powershell
py -3.10 -u ".\CP01D23_Semantic_Evidence_and_Formulation_Readiness.py"
py -3.10 -u ".\CP01D23_Audit_Results.py" "$Root\Results\CP01D23_Semantic_Evidence_Results.zip"
```
By default the project root is the parent directory of the script. Use
`--root PATH` if necessary. Use `--tag Full02` for a new, independently
named run if one already exists. The code refuses to overwrite either a
previous result directory or ZIP. A failed execution preserves its partial
results. The local verification folder contains **Linux test summaries**,
not user Windows production results.

## A. Public evidence language and synthetic problem families

Each even-size graph has publicly declared vertex IDs, all possible
unordered vertex pairs, and edge domain {0,1,2,3}, where 0 = explicit absence
and positive values are integer edge weights. Missing evidence does not
imply absence. The actual weight vector and family are evaluator-only.
The public family catalog has three alternatives:

- MAX_CUT: maximize sum(w_uv * (x_u + x_v - 2*x_u*x_v)), binary x.
- MIN_BISECTION: minimize the same cut expression, sum(x)=n/2.
- MIN_VERTEX_COVER: minimize sum(x), subject to x_u+x_v>=1 on known present
  edges in the complete formulation. Positive edge weights are irrelevant to
  this family.

The generator draws matched graph weights across all three family regimes
for each size and seed, and forces one present and one absent edge to make
the conflict controls well defined. These two guarantees are not inference
assumptions. The four objective/constraint facets are independent evidence
fields but have correlated allowed signatures under the family catalog.
Each edge has two reports: a coarse presence/absence atom and an exact value
atom. There are 4+2*C(n,2) atoms. An evidence atom stores an identifier,
source, field, allowed values and synthetic VERIFIED/UNVERIFIED label.
Repeated delivery of the same atom ID is idempotent; conflicting payloads
for the same ID and inconsistent trust labels for the same source fail closed.

For the restricted factorized language, the surviving family states are
tested jointly on the four facets; edge domains are intersected independently.
The latent-world count is the number of compatible family/weight vectors.
The canonical formulation count is the sum over compatible families of the
product of relevant edge-domain cardinalities. For vertex cover, all positive
edge weights project to the same present-edge state. Thus a unique mathematical
formulation can coexist with multiple compatible latent worlds. These counts
are canonical descriptors, not semantic equivalence classes of functions
or counts of optimization solutions. Inconsistency, ambiguity and uniqueness
are distinct. Correctness is tested by the oracle evaluator AFTER inference.

References for the underlying optimization families:
- Garey, Johnson and Stockmeyer (1976), Some simplified NP-complete graph
  problems, https://doi.org/10.1016/0304-3975(76)90059-1
- Feige and Krauthgamer (2002), A polylogarithmic approximation of the minimum
  bisection, https://www.wisdom.weizmann.ac.il/~robi/papers/FK-bisection2-SIGEST.pdf
The general families are NP-hard; this synthetic small finite validation
does not establish a new complexity result.

## B. Distribution and individual-versus-pooled inference

All seven previously validated concealment candidates and all five
information distribution profiles are inherited, not selected or modified.
Sizes n=6,8,12, three matched graph repetitions, 3 family regimes; concealment
30%,50%; four/eight experts; 75%,125% aggregate slot budgets. Approximate UM02
uses realized hidden count; other masks are exact. Same aggregate budget
for profiles within a realized mask condition. The physical evidence rank
order is facets, coarse reports, exact reports. An additional paired
SCRAMBLED_ORDER comparison (50%, four experts, 75%) permutes hidden ordinal
assignments, not the mask itself. This is a new physical-order comparison,
not identical to the previous checkpoint's mechanism-specific native order.

Each individual sees only public atoms and its assigned private atoms.
The inference function has no truth-model argument. Pooling is the ordered
union of evidence, beginning with public-only step zero. The evaluator stores
all synthetic truth and evidence in the replay registry; this is procedural
isolation, NOT security sandboxing of agents. No actual dynamic expert
organization, communication cost or nontrivial search is modeled.
Experts differ in their observed evidence, not in computational algorithms.
The code records per-expert facet/presence/value counts.

Key measures: exact collective coverage, consistent world/model count,
first uniquely correct pooled step, best individual model count, pooled
model-count reduction, correct unique without any individually unique,
and collective ambiguity with no individually unique. Access coverage and
actual formulation identifiability are separate.

## C. Reconciliation and stress controls

STRICT_ALL: intersection of all supplied evidence; can abstain on conflict.
VERIFIED_ONLY: intersection after ignoring unverified observations.
MAX_AGREEMENT: maximize satisfied distinct (source, field) groups, preserving
all ties; repeated claims by one source do not multiply votes. Source groups
are satisfied only when all their supplied constraints accept the state.
Labels are artificial annotations, not proof of authenticity or independent
sources. No hidden oracle is used in reconciliation.

12 stress conditions: no evidence, facets-only, coarse-only, full truthful,
unknown family, unverified contradiction, verified contradiction, unverified
majority, consistent corruption, mislabeled verified, retransmission and
cross-facet inconsistency. False unique outcomes are deliberately expected in
adversarial controls and must not be mistaken for software errors. All policy
expectations are asserted.

## D. Independent formulation semantics

A scalar exhaustive evaluator and a separate NumPy vector evaluator check
feasible counts, optimum and optimal-assignment count on each distinct
complete canonical formulation (including wrong stress formulations). The
maximum n=12 in the full run is deliberately small. This is mathematical
validation, not a solver benchmark or speedup claim. A correct unique
formulation is not the same as collectively discovering a solution.
The replay script checks all ledger-backed records, state fingerprints,
allocation counts, monotonically refined truthful model spaces and summary
counts using the same inference core; it is not an independent implementation
of the general inference engine. Separate small exhaustive tests verify finite
model cardinalities against a brute-force enumeration.

## Outputs
| File | Description |
|---|---|
| 00_provenance.json | Accepted prior archive and source identities |
| 01_self_tests.json | Seven self-test groups |
| 02_synthetic_case_registry.jsonl | Synthetic oracle and full evidence universe (evaluator-only) |
| 03_distribution_ledger.jsonl | Public/private evidence IDs, budgets and arrival order |
| 04_stress_evidence_ledger.jsonl | Exact manipulated evidence inputs |
| 05_unique_formulations.jsonl | Canonical unique models including false stress models |
| 06_distribution_readiness.csv | Final pooled readiness, correctness, coverage and collective-vs-individual measures |
| 07_progressive_readiness.csv | Public-only step and sequential pooling states |
| 08_reconciliation_readiness.csv | Stress policy results |
| 09_formulation_audits.csv | Scalar/vector exhaustive validation of distinct forms |
| 10_errors.json | Error log |
| 11_distribution_summary.csv | Family/mask/profile/condition aggregation |
| 12_profile_summary.csv | Family/profile/condition aggregation across masks |
| 13_reconciliation_summary.csv | Stress policy aggregation |
| 14_summary.json | Overall status and limitations |
| 15_individual_expert_readiness.csv | Each expert's local readiness and evidence-type counts |

Quick/full expected:
- synthetic cases 3 / 27;
- distribution scenarios 315 / 8505;
- individual assessments 1260 / 49140;
- progression including public-only step 1575 / 57645;
- stress-policy evaluations 108 / 972.
- Errors 0. All truthful scenarios must retain true model; full truthful
  evidence must identify correct model. Expected adversarial errors of
  inference are measured separately from execution errors.

Final allocation and actual problem formulation beyond this closed template
catalog, expert abilities, active communication, team formation, fractional
memory, optimization, scalability of solving and novelty are non-goals of this
checkpoint. The three chosen families and all information mechanisms are
exploratory branches, not hard upper limits on later research.
