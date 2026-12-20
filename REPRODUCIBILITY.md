# Reproducibility Guide

## FOCI — Fractional-Order Collective Intelligence

This document describes the computational environment, benchmark
requirements, experimental workflow, verification procedures, and
reproduction conditions associated with the manuscript:

**Fractional-Order Collective Intelligence for Progressive Mathematical
Discovery and Complementary Solution Construction in NP-Hard Optimization**

Repository:
https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence

Software version: 1.0.0 (planned initial archival release)

License: CC BY 4.0

Archival DOI: Pending

---

## 1. Reproducibility Objectives

The repository is intended to support the following reproducibility
objectives:

1. Verification of the numerical results reported in the manuscript.
2. Verification of the original experimental configurations.
3. Reconstruction of the evaluated benchmark instances.
4. Independent validation of the mathematical and computational mechanisms.
5. Reproduction of the original experimental workflow.
6. Verification of statistical comparisons and scientific claims.
7. Traceability between source code, experimental outcomes, manuscript
   tables, and figures.

Original experimental records are preserved separately from any newly
generated experimental outputs.

## 2. Levels of Reproducibility

Three complementary levels of reproducibility are distinguished.

| Level | Description | Raw datasets required |
|---|---|---|
| Level 1 | Archive-based numerical and statistical verification | No |
| Level 2 | Computational mechanism validation and implementation testing | Depends on the test |
| Level 3 | Complete experimental reproduction from original benchmark sources | Yes |

### 2.1. Level 1: Archive-Based Verification

Archive-based verification uses the original experimental outcomes,
configuration records, statistical summaries, and scientific
claims-validation files.

This level supports:

- Verification of experimental outcome counts.
- Recalculation of aggregated optimization performance.
- Verification of scored-feasibility rates.
- Verification of complementary rescue-event counts.
- Recalculation of paired statistical comparisons.
- Verification of manuscript tables and reported numerical improvements.

This procedure does not require new optimizer runs.

### 2.2. Level 2: Computational Mechanism Validation

Mechanism validation examines the original implementation and available
self-tests to verify:

- Mathematical evidence acquisition.
- Semantic initialization.
- Provisional feasible construction.
- Objective-factor access.
- Individual and complementary proposal generation.
- Historical weighting.
- Adaptive expert role selection.
- Recruitment and invitation arbitration.
- Resource accounting.
- Feasibility preservation.

Successful mechanism validation does not, by itself, establish complete
reproduction of the reported experimental outcomes.

### 2.3. Level 3: Complete Experimental Reproduction

Complete reproduction requires:

- Original benchmark datasets.
- Original source identifiers and source-group allocations.
- Original preprocessing and benchmark construction procedures.
- Original source code and dependencies.
- Original experimental configurations and random seeds.
- Required intermediate artifacts from preceding computational phases.
- Matched resource ceilings and proposal limits.

Complete experimental reproduction must preserve the original
developmental, independent-evaluation, and reserve populations.

## 3. Computational Environment

The original experimental environment included:

| Component | Version or setting |
|---|---|
| Operating system | Windows |
| Python | 3.10.11 |
| NumPy | 2.2.6 |
| SciPy | 1.15.3 |
| Pillow | 12.1.1 |
| scikit-image | 0.25.2 |
| GPU acceleration | Not required for core optimization experiments |
| Distributed objective access | Computationally modeled |
| Computational cost | Logical-work accounting |
| Communication cost | Modeled wire-byte accounting |

Supporting dependencies include NetworkX, Matplotlib, and psutil.

The exact versions of supporting packages should be recovered from the
original environment records where available.

Additional environment information is provided in:

- [requirements.txt](requirements.txt)
- [environment.json](environment.json)

The documented environment is not yet a fully verified dependency lock.

## 4. Installation

### 4.1. Clone the Repository

```bash
git clone https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence.git

cd FOCI-Fractional-Order-Collective-Intelligence
```

### 4.2. Create a Python Virtual Environment

```bash
python -m venv .venv
```

Activate the environment using the appropriate operating-system command.

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

Linux or macOS:

```bash
source .venv/bin/activate
```

The original experimental environment was Windows. Execution on other
operating systems has not yet been independently verified.

### 4.3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4.4. Verify the Python Environment

```bash
python --version
python -m pip check
python -m pip freeze
```

To verify the core numerical and image-processing packages:

```bash
python -c "import numpy, scipy, PIL, skimage; print('NumPy:', numpy.__version__); print('SciPy:', scipy.__version__); print('Pillow:', PIL.__version__); print('scikit-image:', skimage.__version__)"
```

For a complete reproduction attempt, installed package versions should
be recorded and retained with the generated execution artifacts.

## 5. Repository Organization

The intended archival repository structure is:

```text
FOCI-Fractional-Order-Collective-Intelligence/
│
├── Code/
├── Configurations/
├── Data/
├── Results/
├── Documentation/
├── Figures/
├── Verification/
│
├── README.md
├── LICENSE
├── CITATION.cff
├── requirements.txt
├── environment.json
├── .gitignore
├── CHANGELOG.md
├── REPRODUCIBILITY.md
├── DATA_AVAILABILITY.md
└── MANIFEST.sha256
```

The original internal source-code structure and dependencies should
be preserved.

Directory names and execution paths must be confirmed against the final
deposited repository before the archival release.

## 6. Benchmark Data Acquisition

### 6.1. Original Data Providers

The experimental investigation uses publicly accessible graph and
image datasets obtained from their original providers.

| Dataset | Official source |
|---|---|
| Walshaw Graph Partitioning Archive | https://chriswalshaw.co.uk/partition/ |
| SuiteSparse Matrix Collection | https://sparse.tamu.edu/ |
| Network Repository | https://networkrepository.com/ |
| Berkeley Segmentation Dataset (BSDS500) | https://www2.eecs.berkeley.edu/Research/Projects/CS/vision/grouping/resources.html |
| USC-SIPI Image Database | https://sipi.usc.edu/database/ |
| Stanford Network Analysis Project (SNAP) | https://snap.stanford.edu/data/ |

SNAP sources were investigated during developmental experiments.

Third-party raw datasets are not redistributed through this repository.

Users should obtain the original datasets directly from their providers
and comply with the corresponding licensing and usage conditions.

### 6.2. Source Identification

Exact benchmark reconstruction requires the original:

- Source identifiers.
- Dataset families.
- Original filenames.
- Source URLs.
- Graph and image variant identifiers.
- Source-group identifiers.
- Allocation records.
- Preprocessing settings.

Dataset collection names alone are insufficient to reproduce the exact
evaluated benchmark population.

The original source manifests and allocation records should be retained
in the repository.

### 6.3. Benchmark Population

The experimental allocation distinguishes the following populations:

| Population | Allocated sources | Experimental role |
|---|---:|---|
| Development | 20 | Mechanism development and recruitment-policy selection |
| Calibration-designated | 40 | Separately designated population |
| Independent evaluation | 120 | CP09–CP10 evaluation |
| Reserve evaluation | 44 | CP12–CP13 evaluation |
| Total allocated | 224 | Complete designated allocation |

Allocation does not necessarily imply execution.

The 40 calibration-designated sources must not be counted as completed
experimental evaluations unless supported by the original execution
records.

Source grouping is used to reduce direct reuse of related benchmark
variants across designated populations.

Source grouping does not establish complete statistical independence
among structurally related benchmark sources.

Additional information is provided in:

[DATA_AVAILABILITY.md](DATA_AVAILABILITY.md)

## 7. Benchmark Reconstruction

### 7.1. Standard Benchmark Settings

| Parameter | Executed setting |
|---|---|
| Standard graph variant | W0 |
| Standard image variant | SLIC256 |
| Number of partitions | 4 |
| Balance tolerance | 0.05 |
| Must-link constraint density | 0.05 |
| Cannot-link constraint density | 0.05 |
| Objective owners | 4 |
| Resource regimes | TIGHT and BROAD |
| Proposal ceiling | 4,000 per optimization run |

The W0 graph variant uses unit objective-edge weights.

The standard image-derived graph construction uses SLIC superpixels
and image-derived adjacency and similarity relationships.

Exact graph conversion, superpixel generation, objective-edge
construction, weight quantization, and constraint-generation procedures
must follow the original source code and configuration records.

### 7.2. Seeded Feasible Witness

Benchmark constraints are generated consistently with a seeded feasible
witness.

The witness establishes benchmark-instance feasibility rather than
optimality.

The witness is used for benchmark construction and is not supplied
directly to the evaluated formulation or optimization policies.

During formulation, provisional assignments are constructed from
available semantic evidence.

During optimization, comparative policies use a common semantic
initialization procedure.

Consequently, formulation experiments investigate independent feasible
construction, whereas optimization experiments primarily investigate
feasibility preservation and objective improvement from matched initial
conditions.

### 7.3. Evidence Conditions

The formulation experiments evaluate five controlled evidence conditions:

1. Complete evidence.
2. Delayed evidence.
3. Conflicting evidence.
4. Missing semantic evidence.
5. Missing objective evidence.

The exact evidence fields, release conditions, conflict-generation
procedures, and trusted verification rules are defined by the original
implementation.

These conditions must not be reconstructed using retrospectively
selected assumptions.

## 8. Experimental Workflow

The computational investigation comprises thirteen phases.

| Phase | Scientific role |
|---|---|
| CP01–CP08 | Mathematical validation, benchmark preparation, and developmental investigations |
| CP09 | Independent evaluation across 120 sources |
| CP10 | Integrated synthesis and statistical analysis of CP09 |
| CP11 | Recruitment development across 20 sources |
| CP12 | Frozen-policy evaluation across 44 reserve sources |
| CP13 | Final statistical synthesis and scientific claims validation |

### 8.1. Developmental Phases: CP01–CP08

The developmental phases investigate the mathematical formulation,
benchmark construction, optimization mechanisms, resource accounting,
historical weighting, and complementary collective construction.

The original developmental configurations and outputs should be retained
to establish traceability between mechanism development and subsequent
independent evaluation.

### 8.2. Independent Evaluation: CP09

CP09 evaluates formulation and optimization mechanisms across 120
independent-evaluation sources.

The reported outcomes include:

| Experimental category | Outcomes |
|---|---:|
| Mathematical formulation | 1,800 |
| Optimization | 1,920 |
| Total | 3,720 |

The formulation evaluation includes the five evidence conditions.

The optimization evaluation includes centralized reference policies,
batch-selection policies, complementary batch-composition policies,
and historical weighting variants under TIGHT and BROAD resource
ceilings.

### 8.3. Integrated Synthesis: CP10

CP10 analyzes the original CP09 experimental outputs.

Its principal purposes include:

- Aggregating policy-level performance.
- Calculating paired source-level comparisons.
- Evaluating complementary rescue-event evidence.
- Applying statistical adjustments.
- Producing integrated scientific summaries.

CP10 is an archive-based analysis stage and does not require new
optimizer runs when the original CP09 outputs are available.

### 8.4. Recruitment Development: CP11

CP11 investigates adaptive recruitment configurations using 20
developmental sources.

The reported optimization outcome count is 800.

Four team recruitment policies are considered:

- Static recruitment.
- Latest-gain recruitment.
- Exponential-memory recruitment.
- Fractional-memory recruitment.

Policy selection follows the original ordered criteria:

1. BROAD-budget scored-feasible count.
2. Mean penalized optimization quality.
3. Fixed policy order.

The selected policy is:

`TEAM_RECRUIT_LAST`

The selected policy is frozen before reserve-source evaluation.

### 8.5. Reserve Evaluation: CP12

CP12 evaluates the frozen policy and its comparative alternatives
across 44 reserve sources.

The reported outcomes include:

| Experimental category | Outcomes |
|---|---:|
| Mathematical formulation | 440 |
| Optimization | 880 |
| Total | 1,320 |

Reserve-source outcomes must not be used retrospectively to change
the selected recruitment configuration.

### 8.6. Final Synthesis: CP13

CP13 integrates the final developmental and reserve experimental
records.

Its purposes include:

- Aggregating final optimization performance.
- Verifying scored-feasibility outcomes.
- Evaluating reserve-source statistical comparisons.
- Summarizing complementary rescue-event evidence.
- Validating scientific claims against computational outcomes.

## 9. Historical Weighting Configuration

The implemented historical weighting settings are:

| Parameter | Batch composition | Adaptive recruitment |
|---|---:|---:|
| Fractional order | 0.65 | 0.65 |
| Maximum retained history | 24 | 24 |
| Exponential decay coefficient | 0.80 | 0.80 |
| Initial memory score | 0.0 | 0.0 |
| Empty-history score | 0.0 | 0.0 |
| History retention | Rolling window | Rolling window |

The experimentally implemented fractional power-law kernel is:

$$
\omega_k(\alpha)=(k+2)^\alpha-(k+1)^\alpha
$$

where $k=0$ denotes the most recent observation.

For a nonempty history of length $h$, normalized historical weighting
uses:

$$
M_t=
\frac{\sum_{k=0}^{h-1}\omega_k(\alpha)g_{t-k}}
{\sum_{k=0}^{h-1}\omega_k(\alpha)}
$$

where $g_{t-k}$ denotes the historical reward associated with the
corresponding observation.

Exponential historical weighting uses weights proportional to:

$$
\omega_k^{\mathrm{exp}}=\lambda^k
$$

with $\lambda=0.80$.

The theoretical fractional-summation kernel presented in the
mathematical framework is distinct from the experimentally implemented
power-law kernel.

The original implementation must be used when reproducing the
reported experiments.

### 9.1. Batch Composition

Historical scores influence the adaptive allocation of proposal-generation
opportunities among expert groups.

### 9.2. Adaptive Recruitment

Historical scores influence adaptive second-scout selection.

The selection priority includes a waiting-time adjustment:

$$
r_{i,t}=M_{i,t}+10^{-6}\min(a_{i,t},100)
$$

where $a_{i,t}$ denotes the waiting counter.

The recruitment implementation includes a 25% rotational exploration
probability for second-scout selection.

Invitation receivers are selected through the original recruitment
procedure rather than directly ranked by fractional historical scores.

Separate historical records are maintained for the relevant search
branches.

The executed historical weighting parameters must remain unchanged
when reproducing the original experiments.

## 10. Resource Accounting

### 10.1. Resource Regimes

The optimization experiments use two source-dependent resource regimes:

- TIGHT.
- BROAD.

Both regimes use matched logical-work ceilings for a given source,
while communication ceilings differ.

The original resource formulas and charged operations must be
preserved.

### 10.2. Logical Work

Logical work represents modeled computational operation counts,
including applicable costs associated with:

- Initialization.
- Semantic-model preparation.
- Objective scoring.
- Proposal generation.
- Constraint evaluation.
- Objective-delta evaluation.
- Adaptive allocation.
- Coordination and arbitration.
- Commitment operations.

Logical work does not represent measured CPU instructions or elapsed
execution time.

### 10.3. Communication

Modeled wire-byte accounting includes applicable costs associated with:

- Directory exchange.
- Assignment distribution.
- Raw-objective gathering.
- Guidance queries.
- Objective-delta requests and responses.
- Proposal exchanges.
- Alliance coordination.
- Recruitment invitations and responses.
- Commitment broadcasts.
- Independent-branch initialization and reporting.

Optimization messages use the original modeled 32-byte header.

Semantic evidence-acquisition communication is accounted for separately
from optimization communication.

### 10.4. Resource Matching

Comparative policies must operate under the same source-dependent
ceilings within each resource regime.

The original proposal ceiling is 4,000 per optimization run.

The original implementation determines the exact resource charges,
operation admission conditions, and termination rules.

Changing these definitions constitutes a modified experiment rather
than an exact reproduction.

## 11. Experimental Execution

### 11.1. Original Entry Points

The principal integrated execution scripts include:

- `run_cp09.py`
- `run_final.py`

Their associated implementation modules include:

- `cp05_optimize.py`
- `cp06_discovery.py`
- `cp06_search.py`
- `cp07_core.py`
- `cp08_core.py`
- `cp09_sources.py`
- `final_mechanisms.py`

All required original dependencies and internal directory relationships
must be preserved.

### 11.2. Inspect Available Execution Options

Using the intended repository layout, the command-line interfaces
can be inspected through:

```bash
python Code/FOCI_CP09_Integrated/run_cp09.py --help
```

```bash
python Code/FOCI_Final_Integrated/run_final.py --help
```

These paths are provisional until the original code directories have
been deposited and verified.

The original entry points should be consulted for:

- Experiment-root arguments.
- Self-test options.
- Required input artifacts.
- Stage-selection options.
- Output directory settings.
- Original configuration controls.

Machine-specific default paths should not be assumed to exist on
another computer.

### 11.3. Execution Order

A complete reproduction should follow the original computational
dependencies:

```text
Original benchmark acquisition
              |
              v
Benchmark reconstruction and source allocation
              |
              v
CP01–CP08: Development and validation
              |
              v
CP09: Independent evaluation
              |
              v
CP10: Integrated synthesis
              |
              v
CP11: Recruitment development
              |
              v
Freeze selected recruitment policy
              |
              v
CP12: Reserve evaluation
              |
              v
CP13: Final statistical synthesis
```

The original archived intermediate artifacts may be used to resume
the workflow at an appropriate later stage, provided that their
integrity and compatibility are verified.

Exact stage-specific execution commands will be finalized after
validation of the deposited code layout and input prerequisites.

## 12. Original Experimental Archives

The principal experimental archives are:

```text
CP09_Integrated_Full_Results.zip
CP10_Integrated_Synthesis_Results.zip
CP11_CP13_Final_Full_Results.zip
```

The final repository should preserve the original archive contents,
configuration records, execution metadata, and internal filenames.

Archive names and locations must be checked against the actual
deposited files.

### 12.1. CP10 Verification Records

Principal CP10 records include:

| File | Verification purpose |
|---|---|
| `01_policy_summary.csv` | Aggregated optimization performance |
| `04_paired_statistics.csv` | Paired statistical comparisons |
| `07_rescue_evidence.csv` | Complementary rescue-event evidence |
| `08_rescue_rates.csv` | Complementary rescue-event rates |

### 12.2. CP11–CP13 Verification Records

Principal final records include:

| File | Verification purpose |
|---|---|
| `01_optimization_outcomes.csv` | Individual optimization outcomes |
| `02_policy_summary.csv` | Aggregated policy performance |
| `03_development_selection.csv` | Developmental policy selection |
| `05_reserve_statistics.csv` | Reserve-source statistical comparisons |
| `08_domain_descriptive.csv` | Domain-level descriptive results |
| `09_rescue_records.csv` | Complementary rescue-event evidence |
| `11_claims_matrix.csv` | Scientific claims validation |
| `12_summary.json` | Integrated experimental summary |
| `configuration.json` | Experimental configuration |
| `FINAL_SCIENTIFIC_REPORT.md` | Final scientific interpretation |

Original experimental records should not be overwritten during
reproduction.

## 13. Numerical Verification Targets

The following values provide reference targets for archive-based
verification.

### 13.1. Experimental Outcome Counts

| Experimental stage | Formulation | Optimization | Total |
|---|---:|---:|---:|
| CP09 | 1,800 | 1,920 | 3,720 |
| CP11 | 0 | 800 | 800 |
| CP12 | 440 | 880 | 1,320 |
| Total | 2,240 | 3,600 | 5,840 |

CP10 and CP13 are synthesis stages and should not be counted as
additional independent optimization experiments.

### 13.2. Formulation Outcomes

| Metric | Reported value |
|---|---:|
| Total formulation outcomes | 2,240 |
| Formulation-ready outcomes | 1,792 |
| Provisional feasible outcomes | 1,792 |
| Complete specification certification | 1,344 |
| Early provisional construction outcomes | 568 |
| Reported feasibility violations | 0 |

These outcomes must be interpreted according to the original
evidence-condition definitions.

Complete mathematical specification certification does not establish
global optimality.

### 13.3. Optimization Outcomes

| Metric | Reported value |
|---|---:|
| Total optimization outcomes | 3,600 |
| Feasible final assignments | 3,600 |
| Scored-feasible outcomes | 3,415 |
| Feasible but unscored outcomes | 185 |

Final assignment feasibility and scored feasibility are distinct
evaluation endpoints.

Unscored feasible assignments are retained in feasibility and
completion summaries but excluded from conditional normalized-cut
comparisons.

### 13.4. Selected Recruitment Policy

Selected policy:

`TEAM_RECRUIT_LAST`

BROAD-budget reserve-source reference values:

| Metric | Independent recruitment | Selected collective recruitment |
|---|---:|---:|
| Evaluated sources | 44 | 44 |
| Scored-feasible sources | 44 | 44 |
| Mean normalized cut | 0.707894 | 0.652510 |

The relative reduction in mean normalized cut is calculated as:

$$
\mathrm{Improvement}(\%)=
100\frac{\bar{J}_{\mathrm{independent}}-
\bar{J}_{\mathrm{collective}}}
{\bar{J}_{\mathrm{independent}}}
$$

The reported relative reduction is 7.82%.

The selected collective recruitment policy improves on independent
recruitment across all 44 reserve sources under BROAD resource
ceilings.

The broader prespecified collective-advantage criterion is not
satisfied.

### 13.5. Complementary Rescue Events

The final developmental and reserve optimization records report
20,106 complementary rescue events.

These events must be verified using the original rescue records
and their operational definitions.

They represent computational events rather than statistically
independent observations.

### 13.6. Fractional Historical Weighting

Fractional historical weighting demonstrates operational applicability
within complementary batch composition and adaptive recruitment.

Independent optimization superiority over alternative historical
weighting mechanisms is not established.

A successful reproduction must preserve this distinction and must
not reinterpret operational mechanism validation as statistically
established optimization superiority.

## 14. Statistical Reproducibility

Statistical verification should preserve the original:

- Source-level pairing.
- Policy comparison families.
- Scored-feasibility conditions.
- Tie-handling procedures.
- Conditional sign tests.
- Holm multiple-comparison adjustment.
- Source-level bootstrap procedures.
- Random seeds and resampling settings.
- Developmental policy-selection criteria.
- Reserve-source evaluation criteria.

The original CP09–CP10 synthesis uses 10,000 bootstrap resamples
for descriptive source-level uncertainty intervals.

The original reserve comparison family and selection criteria must
be preserved without retrospective modification.

Statistical significance should be interpreted conditionally on the
executed configurations and benchmark allocation.

Bootstrap intervals do not establish population-level generalization
beyond the investigated sampling structure.

## 15. Integrity Verification

### 15.1. SHA-256 Manifest

The repository is intended to include:

`MANIFEST.sha256`

This manifest records cryptographic hashes of the archived research
artifacts included in its declared scope.

The manifest should be generated only after the corresponding
repository files have been finalized.

The manifest itself should not be included in its own hash inventory.

On Linux systems with GNU Coreutils, a compatible manifest can be
checked using:

```bash
sha256sum -c MANIFEST.sha256
```

On Windows PowerShell, individual file hashes can be inspected using:

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath "path\to\file"
```

The computed hash must be compared with the corresponding recorded
manifest value.

### 15.2. Original Execution Code Verification

The deposited source-code versions should be compared against the
original execution manifests wherever source-code hashes are available.

This verification establishes whether the deposited code corresponds
to the implementation used to generate the reported experimental
outcomes.

Source-code inspection alone does not establish exact correspondence
with the original execution versions.

### 15.3. Verification Utilities

The planned verification utilities include:

| Utility | Purpose |
|---|---|
| `verify_integrity.py` | Validate archived artifact hashes |
| `verify_source_allocation.py` | Detect overlap across designated source populations |
| `verify_results.py` | Recalculate selected numerical and statistical results |

These utilities should be implemented, tested, and deposited before
being described as available or successfully executed.

## 16. Reproduction Acceptance Criteria

A reproduction attempt should be assessed against the following
criteria.

| Criterion | Expected condition |
|---|---|
| Source identity | Original benchmark identifiers preserved |
| Source allocation | Original population assignments preserved |
| Benchmark settings | Original graph, image, and constraint configurations preserved |
| Random seeds | Original stage-specific seeds preserved |
| Historical weighting | Original parameters and kernel preserved |
| Resource ceilings | Original source-dependent formulas preserved |
| Policy selection | Original developmental selection procedure preserved |
| Reserve evaluation | Frozen policy evaluated without retrospective tuning |
| Outcome counts | Consistent with original execution records |
| Feasibility accounting | Original feasibility and scored-feasibility definitions preserved |
| Numerical results | Compared against archived outcomes |
| Statistical results | Original tests and adjustment procedures reproduced |
| Rescue events | Original operational definitions preserved |
| Integrity | Correspondence with declared archive hashes verified |

Exact agreement should be required for discrete experimental counts
when identical execution conditions are reproduced.

Floating-point results should be assessed using documented,
scientifically justified numerical tolerances.

No numerical tolerance should be selected retrospectively merely
to conceal a substantive discrepancy.

Any differences arising from package versions, numerical libraries,
operating systems, hardware, or implementation changes should be
documented.

## 17. Preservation of Original Research Artifacts

Original experimental outputs must not be silently modified or
replaced.

New reproduction attempts should write their outputs to separate
directories, such as:

```text
Replay_Outputs/
```

Each reproduction attempt should record:

- Execution date.
- Repository version or commit identifier.
- Python and dependency versions.
- Operating system and hardware information.
- Benchmark source identifiers.
- Experimental configuration.
- Random seeds.
- Execution commands.
- Output file hashes.
- Deviations from the original experimental protocol.

Any regenerated results must be explicitly distinguished from the
original reported results.

## 18. Reproducibility Status

The following table records the status during initial repository
preparation.

| Component | Status |
|---|---|
| Core computational environment | Documented |
| Core dependency versions | Documented |
| Supporting dependency versions | Pending verification |
| Original source code | Pending final repository deposit |
| Original experimental archives | Pending final repository deposit |
| Historical weighting implementation | Documented from source-code inspection |
| Benchmark source providers | Documented |
| Exact source manifests | Pending final repository deposit |
| Original code-to-execution hash correspondence | Pending verification |
| Complete dependency lock | Pending verification |
| Clean-environment installation | Pending execution |
| Archive-based numerical verification | Pending final repository audit |
| Complete experimental replay | Not independently verified |
| Verification utilities | Planned |
| SHA-256 integrity manifest | Pending generation |
| Versioned GitHub release | Pending |
| Zenodo archival DOI | Pending |

This status table must be updated using actual verification evidence
before the archival release.

## 19. Scientific Scope and Reproducibility Limitations

The following considerations apply to the reproduction and
interpretation of the FOCI experiments:

1. Progressive mathematical discovery is evaluated within a controlled
   typed mathematical specification family.

2. Comparative policies are internal mechanism-level controls rather
   than an exhaustive comparison against external state-of-the-art
   optimization solvers.

3. The experimentally implemented fractional power-law kernel is
   distinct from the theoretical fractional-summation kernel.

4. Logical work and modeled wire bytes do not establish physical
   distributed-system speedup.

5. Benchmark source grouping reduces direct reuse risks but does not
   establish complete statistical independence among related sources.

6. Fractional historical weighting demonstrates operational
   applicability but not independent optimization superiority.

7. Complete specification certification does not establish global
   optimality.

8. Exact computational replay may depend on the availability of the
   original benchmark versions and intermediate experimental artifacts.

These considerations distinguish reproducibility of the reported
computational evidence from broader scientific generalization.

## 20. Reporting Reproducibility Issues

Reproducibility issues may be reported through:

https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence/issues

A reproducibility report should include:

- Repository version or commit identifier.
- Operating system.
- Python version.
- Installed package versions.
- Relevant benchmark source.
- Experimental phase.
- Execution command.
- Observed behavior or error.
- Expected behavior.
- Relevant logs or numerical discrepancies.

Third-party datasets, private credentials, and machine-specific
sensitive information should not be included in public issue reports.

## 21. Citation and Archival Release

The initial archival release is planned as version 1.0.0.

The version-specific Zenodo DOI will be added after repository
verification and archival.

Citation metadata is provided in:

[CITATION.cff](CITATION.cff)

For scientific use, cite both the associated manuscript and the
specific archived software version used in the investigation.

## 22. Related Documentation

- [README.md](README.md)
- [LICENSE](LICENSE)
- [CITATION.cff](CITATION.cff)
- [requirements.txt](requirements.txt)
- [environment.json](environment.json)
- [DATA_AVAILABILITY.md](DATA_AVAILABILITY.md)
- [CHANGELOG.md](CHANGELOG.md)

---

FOCI — Fractional-Order Collective Intelligence

Reproducibility, computational transparency, experimental traceability,
and preservation of original scientific evidence.
