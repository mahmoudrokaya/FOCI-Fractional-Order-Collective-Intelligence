# Reproducibility Guide

## 1. Permanent Research Archive

This document describes the computational reproducibility procedures
for the Fractional-Order Collective Intelligence (FOCI) framework.

| Item | Information |
|---|---|
| Project | Fractional-Order Collective Intelligence (FOCI) |
| Version | 1.0.0 |
| GitHub release | v1.0.0 |
| DOI | 10.5281/zenodo.25462411 |
| Permanent archive | https://doi.org/10.5281/zenodo.25462411 |
| Repository | https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence |
| License | CC BY 4.0, subject to third-party licensing conditions |

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25462411.svg)](https://doi.org/10.5281/zenodo.25462411)

The version-specific Zenodo DOI identifies the archived research
release associated with the original experimental investigation.

## 2. Associated Research Manuscript

**Fractional-Order Collective Intelligence for Progressive Mathematical
Discovery and Complementary Solution Construction in NP-Hard Optimization**

The computational framework investigates:

- Progressive mathematical discovery.
- Mathematical specification reconstruction.
- Complementary solution construction.
- Fractional-order historical weighting.
- Adaptive expert recruitment.
- Distributed collective coordination.
- Resource-constrained optimization.
- Independent and reserve-source experimental evaluation.

## 3. Reproducibility Objectives

The research package is designed to support:

1. Inspection of the original computational implementation.
2. Verification of benchmark source identities.
3. Reconstruction of optimization instances.
4. Verification of experimental population separation.
5. Reconstruction of experimental configurations.
6. Verification of reported numerical results.
7. Reproduction of statistical analyses.
8. Independent computational replay.
9. Verification of scientific claims against experimental evidence.

The original source code, experimental configurations, and generated
experimental records constitute the authoritative computational
evidence supporting the manuscript.

## 4. Reproducibility Levels

Three levels of reproducibility are distinguished.

### Level 1: Archival and Numerical Verification

This level involves:

- Obtaining the version-specific archived release.
- Verifying archived file integrity.
- Inspecting original experimental results.
- Recalculating reported summary statistics.
- Comparing numerical results with the manuscript.
- Inspecting scientific claims-validation records.

This level does not require repeating the complete optimization
experiments.

### Level 2: Computational Mechanism Verification

This level involves:

- Installing the required computational dependencies.
- Inspecting the original implementation modules.
- Executing available self-tests and validation routines.
- Reconstructing selected benchmark instances.
- Testing individual mathematical and optimization mechanisms.
- Comparing selected computational outputs with original records.

### Level 3: Full Experimental Replay

This level involves:

- Acquiring the original benchmark sources.
- Verifying source identities and recorded hashes.
- Reconstructing the original benchmark populations.
- Reconstructing the experimental configurations.
- Executing the independent evaluation.
- Reproducing recruitment-policy development.
- Executing the reserve evaluation.
- Regenerating statistical and scientific synthesis artifacts.

Complete independent end-to-end experimental replay has not yet
been independently established.

## 5. Obtaining the Research Package

### 5.1. Permanent Zenodo Archive

The preferred source for version-specific reproduction is:

https://doi.org/10.5281/zenodo.25462411

Download and extract the archived v1.0.0 research package.

### 5.2. GitHub Repository

Alternatively, clone the GitHub repository:

```bash
git clone https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence.git

cd FOCI-Fractional-Order-Collective-Intelligence

git checkout v1.0.0
```

Verify the selected Git revision:

```bash
git rev-parse HEAD

git describe --tags --exact-match
```

The expected release tag is:

```text
v1.0.0
```

The current GitHub main branch may contain documentation updates
introduced after the original archival release.

Such updates do not modify the existing Zenodo archive.

## 6. Computational Environment

The recorded original computational environment includes:

| Component | Recorded Configuration |
|---|---|
| Operating system | Windows |
| Python | 3.10.11 |
| NumPy | 2.2.6 |
| SciPy | 1.15.3 |
| Pillow | 12.1.1 |
| scikit-image | 0.25.2 |

Additional dependencies include:

- NetworkX.
- Matplotlib.
- psutil.

Exact versions of additional dependencies should be obtained from
the original validated environment records where available.

The principal environment documentation is provided through:

- requirements.txt
- environment.json
- Package-specific requirements.txt files.
- Original validated dependency records.
- Original experimental configuration files.

Package-specific validated dependency records should take precedence
when reconstructing the corresponding original experimental phase.

The framework's distributed resource model does not require a
physical distributed computing infrastructure for simulation-based
experimental reproduction.

## 7. Environment Installation

### 7.1. Windows PowerShell

Create an isolated Python environment:

```powershell
py -3.10 -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip

python -m pip install -r requirements.txt
```

Confirm that the installed Python version matches the recorded
original version.

### 7.2. Linux or macOS

```bash
python3.10 -m venv .venv

source .venv/bin/activate

python -m pip install --upgrade pip

python -m pip install -r requirements.txt
```

Execution on operating systems other than the original Windows
environment may require additional compatibility verification.

### 7.3. Environment Verification

```bash
python --version

python -m pip check

python -m pip freeze
```

Verify the principal scientific dependencies:

```bash
python -c "import numpy, scipy, PIL, skimage; print(numpy.__version__, scipy.__version__, PIL.__version__, skimage.__version__)"
```

Record the installed dependency versions before executing experiments.

## 8. Repository Organization

The research repository is organized around the following principal
components:

```text
FOCI-Fractional-Order-Collective-Intelligence/
|
|-- README.md
|-- LICENSE
|-- CITATION.cff
|-- requirements.txt
|-- environment.json
|-- DATA_AVAILABILITY.md
|-- REPRODUCIBILITY.md
|-- CHANGELOG.md
|-- MANIFEST.sha256
|
|-- Code/
|-- Data/
|-- Configurations/
|-- Results/
|-- Documentation/
|-- Figures/
`-- Verification/
```

The actual file inventory of the selected archived release should
be checked against its corresponding integrity manifest.

The original integrated computational packages should be preserved
without restructuring their internal dependencies.

## 9. Original Benchmark Sources

The original experimental framework uses established graph and image
benchmark collections.

| Dataset | Official Source |
|---|---|
| Walshaw Graph Partitioning Archive | https://chriswalshaw.co.uk/partition/ |
| SuiteSparse Matrix Collection | https://sparse.tamu.edu/ |
| Network Repository | https://networkrepository.com/ |
| BSDS500 | https://www2.eecs.berkeley.edu/Research/Projects/CS/vision/grouping/resources.html |
| USC-SIPI Image Database | https://sipi.usc.edu/database/ |
| Stanford Network Analysis Project | https://snap.stanford.edu/data/ |

Original third-party raw datasets are not redistributed.

Users should obtain the required benchmark sources directly from
their respective providers and comply with the applicable licensing
and attribution conditions.

The principal data identification and acquisition records include:

- Data/benchmark_sources.csv
- Data/source_allocation.csv
- Data/dataset_registry.json
- Data/download_data.py
- Data/PREPROCESSING.md
- Data/DATA_PROVENANCE.md
- Data/THIRD_PARTY_LICENSES.md

Additional information is provided in DATA_AVAILABILITY.md.

## 10. Benchmark Population Allocation

The original experimental allocation framework distinguishes four
populations.

| Population | Number of Sources |
|---|---:|
| Development | 20 |
| Calibration-designated | 40 |
| Independent evaluation | 120 |
| Exploratory reserve | 44 |
| Total allocated population | 224 |

The recovered development, independent-evaluation, and reserve
populations comprise 184 source records.

The independent and reserve evaluation populations collectively
comprise 164 sources.

The 40 calibration-designated sources must not be interpreted as
40 additional experimentally evaluated sources.

Their individual allocation records remain subject to recovery
from the original protected allocation artifacts.

The original population assignments, structural-group identifiers,
allocation-group identifiers, and recorded source hashes should
be preserved during reproduction.

## 11. Benchmark Acquisition and Verification

Inspect the acquisition utility:

```bash
python Data/download_data.py --help
```

Consult the dataset registry and benchmark source records to
identify the required source files.

For each acquired benchmark:

1. Identify the original dataset provider.
2. Locate the corresponding original source file.
3. Download or extract the required source.
4. Calculate its SHA-256 hash.
5. Compare the calculated hash with the recorded source hash.
6. Confirm the original source identifier.
7. Confirm the experimental population assignment.
8. Preserve the required original directory structure.

For Windows PowerShell:

```powershell
Get-FileHash -Algorithm SHA256 "path/to/source_file"
```

For Linux:

```bash
sha256sum path/to/source_file
```

For macOS:

```bash
shasum -a 256 path/to/source_file
```

A recorded source hash is not evidence that a newly downloaded
source file has already been verified.

Complete automated acquisition from every original provider has
not been independently verified.

## 12. Benchmark Construction

### 12.1. Graph-Based Instances

Graph-based optimization instances are constructed using the
original source parsing and benchmark transformation procedures.

These procedures include, where applicable:

- Graph parsing.
- Vertex and edge identification.
- Topological normalization.
- Objective-weight construction.
- Constraint generation.
- Feasibility preparation.
- Contracted graph construction.
- Benchmark identity verification.

The original implementation determines the precise transformation
rules for each benchmark family.

### 12.2. Image-Based Instances

The reported image-based benchmark construction includes:

| Parameter | Configuration |
|---|---|
| Color representation | CIELAB |
| Superpixel segmentation | SLIC |
| Target number of superpixels | 256 |
| SLIC compactness | 10 |
| Additional nonadjacent color neighbors | 4 |
| Edge-weight quantization scale | 100 |

Image-derived optimization graphs incorporate region adjacency
and additional color-similarity relationships.

The target number of superpixels should not be interpreted as a
guarantee that every generated graph contains exactly 256 vertices.

### 12.3. Constraint Construction

The reported benchmark configuration includes:

| Parameter | Configuration |
|---|---|
| Number of partitions | 4 |
| Balance tolerance | 0.05 |
| Number of distributed owners | 4 |
| Must-link constraint target | floor(0.05n) |
| Cannot-link constraint target | floor(0.05n) |

Here, n denotes the applicable source vertex count used by the
original constraint-generation implementation.

The original feasible-witness construction and evaluator-only
information restrictions must be preserved.

The original witness must not be supplied directly to optimization
policies as an unauthorized initial solution.

The exact benchmark construction procedures are defined by the
original source code and experimental configurations.

## 13. Fractional-Order Memory Configuration

The reported fractional-order historical weighting mechanism uses
the following principal configuration:

| Parameter | Value |
|---|---:|
| Fractional order | 0.65 |
| Maximum history length | 24 |
| Exponential comparator decay | 0.8 |
| Empty-history score | 0 |

For lag k, where k = 0 denotes the most recent observation, the
implemented power-increment kernel is:

```text
w(k) = (k + 2)^alpha - (k + 1)^alpha
```

The weights are normalized over the available history.

The implementation maintains a bounded rolling history and applies
the fractional-order weighting to historical observations used by
the corresponding decision mechanisms.

The implemented power-increment kernel should not be replaced by
an alternative fractional-calculus discretization when reproducing
the reported experiments.

The theoretical fractional-order formulation and its operational
computational implementation must remain distinguishable.

The experimental findings establish the operational applicability
of fractional-order historical weighting within the investigated
framework.

They do not establish unconditional superiority of fractional-order
memory over all alternative historical weighting mechanisms.

## 14. Resource-Constrained Experimental Configuration

The original framework evaluates optimization policies under
two modeled resource regimes:

- TIGHT.
- BROAD.

The experimental configuration includes a maximum of 4,000
optimization proposals, subject to the applicable stopping
conditions and resource constraints.

The original resource-accounting implementation distinguishes
logical computational work from modeled communication volume.

The resource measurements should not be interpreted as direct
measurements of physical distributed execution time, network
latency, energy consumption, or hardware acceleration.

The following must remain consistent with the original experiments:

- Resource-budget construction.
- Logical-work accounting.
- Communication-byte accounting.
- Proposal-generation accounting.
- Semantic acquisition accounting.
- Coordination and recruitment accounting.
- Resource-dependent stopping conditions.

The original computational implementation and configuration
records are authoritative for the exact resource-budget equations.

## 15. Original Computational Phases

The integrated experimental workflow includes the following phases.

| Phase | Scientific Role |
|---|---|
| CP01 | Initial developmental benchmark preparation |
| CP02 | Developmental mathematical and computational investigation |
| CP03 | Developmental framework validation |
| CP04 | Mathematical formulation development |
| CP05 | Optimization and memory-mechanism investigation |
| CP06 | Progressive discovery and search development |
| CP07 | Collective construction development |
| CP08 | Integrated collective-mechanism development |
| CP09 | Independent experimental evaluation |
| CP10 | Integrated scientific synthesis |
| CP11 | Recruitment-policy development and selection |
| CP12 | Reserve-source evaluation |
| CP13 | Final scientific synthesis |

The original developmental implementations are retained to support
computational provenance and methodological traceability.

For reproduction of the principal reported findings, priority
should be given to CP09 through CP13.

## 16. Principal Execution Entry Points

The principal integrated execution packages are located under:

```text
Code/FOCI_CP09_Integrated/
Code/FOCI_CP10_Integrated/
Code/FOCI_Final_Integrated/
```

Inspect the original execution entry points and their supported
arguments before launching experiments.

### 16.1. CP09 Independent Evaluation

```bash
python Code/FOCI_CP09_Integrated/run_cp09.py --help
```

### 16.2. CP10 Integrated Synthesis

```bash
python Code/FOCI_CP10_Integrated/run_cp10.py --help
```

### 16.3. CP11–CP13 Final Integrated Evaluation

```bash
python Code/FOCI_Final_Integrated/run_final.py --help
```

The original command-line interfaces, configuration records,
input paths, and dependency requirements should be consulted
before executing complete experiments.

The commands above are entry-point inspection commands, not
complete experimental replay commands.

Machine-specific input and output paths must be adapted to the
local reproduction environment without changing scientific
parameters or experimental population assignments.

The original integrated packages may contain identically named
modules representing different developmental versions.

Such modules must not be consolidated or replaced without
verifying their original computational roles.

## 17. Experimental Outcome Verification

The original experimental investigation comprises the following
reported outcomes.

| Experimental Component | Outcomes |
|---|---:|
| CP09 independent formulation | 1,800 |
| CP12 reserve formulation | 440 |
| Total mathematical formulation | 2,240 |
| CP09 independent optimization | 1,920 |
| CP11 recruitment-development optimization | 800 |
| CP12 reserve optimization | 880 |
| Total optimization | 3,600 |
| Combined experimental outcomes | 5,840 |

The experimental outcomes include repeated evaluations under
different configurations and optimization policies.

Consequently, the total number of outcomes must not be interpreted
as the number of statistically independent benchmark sources.

## 18. Principal Numerical Verification Targets

### 18.1. Mathematical Formulation

| Verification Target | Reported Value |
|---|---:|
| Total formulation outcomes | 2,240 |
| Readiness outcomes | 1,792 |
| Provisional feasibility outcomes | 1,792 |
| Certification outcomes | 1,344 |
| Early certification outcomes | 568 |
| Reported certification violations | 0 |

The original formulation scenarios and certification conditions
must be preserved when verifying these outcomes.

### 18.2. Optimization

| Verification Target | Reported Value |
|---|---:|
| Total optimization outcomes | 3,600 |
| Final feasible outcomes | 3,600 |
| Scored optimization outcomes | 3,415 |
| CP09 scored outcomes | 1,811 |
| CP11 scored outcomes | 764 |
| CP12 scored outcomes | 840 |

Final feasibility and scored optimization outcomes are distinct
evaluation concepts.

Their corresponding counts should not be combined or treated
as interchangeable.

### 18.3. Recruitment-Policy Selection

The selected recruitment policy is:

```text
TEAM_RECRUIT_LAST
```

Its reported BROAD development mean penalized objective is:

```text
0.652142
```

The original development-stage policy-selection procedure
prioritizes scored-feasible coverage, followed by mean penalized
objective and the predetermined policy ordering.

The selected policy is frozen before reserve-source evaluation.

Reserve-source outcomes must not be used retrospectively to
select or modify the recruitment policy.

### 18.4. Reserve Evaluation

| Verification Target | Reported Value |
|---|---:|
| Reserve sources | 44 |
| Selected-policy TIGHT scored outcomes | 44 |
| Selected-policy BROAD scored outcomes | 44 |
| Selected-policy total scored outcomes | 88 |
| BROAD independent-policy mean | 0.707894 |
| BROAD selected-policy mean | 0.652510 |
| Relative mean reduction | 7.82% |
| Favorable paired source comparisons | 44/44 |

The reported relative reduction refers to the specified BROAD
reserve-source comparison.

It must not be generalized to every policy, resource regime,
benchmark family, or experimental population.

The broader collective-superiority criterion was not fully
established by the reported reserve evaluation.

## 19. Statistical Reproduction

Statistical reproduction should use the original source-level
experimental outcomes and analysis procedures.

The reported statistical investigation includes:

- Paired source-level comparisons.
- Conditional sign tests.
- Bootstrap confidence intervals.
- Holm multiple-comparison correction.
- Feasibility-aware performance comparisons.
- Resource-conditioned comparisons.
- Collective rescue analysis.
- Recruitment and coordination analysis.

The original CP09 analysis includes 12 conditional sign tests
with Holm correction and bootstrap procedures using 10,000
resamples.

The CP12 analysis includes 12 conditional sign tests across the
two resource regimes, with Holm correction.

The original statistical comparison families, conditioning
criteria, source pairing, bootstrap settings, and significance
thresholds must be preserved.

Repeated outcomes from the same benchmark source must not be
treated as independent benchmark observations.

## 20. Experimental Artifact Verification

The principal original experimental result packages include:

```text
CP09_Integrated_Full_Results.zip

CP10_Integrated_Synthesis_Results.zip

CP11_CP13_Final_Full_Results.zip
```

The deposited archive names and locations should be confirmed
against the selected release inventory.

The original experimental artifacts include, where generated:

- Source-level formulation outcomes.
- Source-level optimization outcomes.
- Policy-level summaries.
- Development-stage selection records.
- Paired statistical comparisons.
- Reserve-source statistical results.
- Domain-level descriptive statistics.
- Collective rescue records.
- Scientific claims-validation matrices.
- Experimental configuration records.
- Final scientific synthesis reports.

The final integrated results include records such as:

```text
01_optimization_outcomes.csv
02_policy_summary.csv
03_development_selection.csv
05_reserve_statistics.csv
08_domain_descriptive.csv
09_rescue_records.csv
11_claims_matrix.csv
12_summary.json
FINAL_SCIENTIFIC_REPORT.md
```

These records should be inspected when reconstructing the
principal numerical findings and their scientific interpretations.

## 21. Integrity Verification

The repository uses SHA-256 hashes to support research artifact
integrity verification.

Three distinct integrity concepts must be preserved:

1. Original benchmark source hashes.
2. Original execution and computational provenance hashes.
3. Repository snapshot and archival release hashes.

These hashes serve different verification purposes.

### 21.1. Linux Verification

From the corresponding repository root:

```bash
sha256sum -c MANIFEST.sha256
```

### 21.2. macOS Verification

```bash
shasum -a 256 -c MANIFEST.sha256
```

### 21.3. Windows PowerShell Verification

```powershell
$root = (Get-Location).Path
$manifest = Join-Path $root "MANIFEST.sha256"

$passed = 0
$failed = 0
$missing = 0
$invalid = 0

Get-Content -LiteralPath $manifest | ForEach-Object {

    if ($_ -match '^([a-fA-F0-9]{64})  (.+)$') {

        $expected = $matches[1].ToLowerInvariant()
        $relativePath = $matches[2]
        $filePath = Join-Path $root $relativePath

        if (Test-Path -LiteralPath $filePath -PathType Leaf) {

            $actual = (
                Get-FileHash -LiteralPath $filePath `
                    -Algorithm SHA256
            ).Hash.ToLowerInvariant()

            if ($actual -eq $expected) {
                Write-Host "PASS: $relativePath" `
                    -ForegroundColor Green
                $passed++
            }
            else {
                Write-Host "FAIL: $relativePath" `
                    -ForegroundColor Red
                $failed++
            }
        }
        else {
            Write-Host "MISSING: $relativePath" `
                -ForegroundColor Yellow
            $missing++
        }
    }
    elseif (-not [string]::IsNullOrWhiteSpace($_)) {
        Write-Host "INVALID MANIFEST ENTRY: $_" `
            -ForegroundColor Red
        $invalid++
    }
}

Write-Host ""
Write-Host "Passed:  $passed"
Write-Host "Failed:  $failed"
Write-Host "Missing: $missing"
Write-Host "Invalid: $invalid"

if (($failed + $missing + $invalid) -gt 0) {
    throw "Integrity verification failed."
}

if ($passed -eq 0) {
    throw "No files were successfully verified."
}

Write-Host "Integrity verification passed." `
    -ForegroundColor Green
```

### 21.4. Version-Specific Integrity

The MANIFEST.sha256 file must correspond to the exact repository
snapshot being verified.

The integrity manifest of the archived v1.0.0 release must not
be replaced with a manifest generated from a subsequently modified
GitHub main branch.

Differences in Git checkout line endings may affect file hashes.
Verification should therefore use the expected file-byte
representation of the corresponding archived snapshot.

Successful verification establishes consistency with the listed
hashes. It does not independently establish manifest completeness,
source authenticity, or scientific correctness.

## 22. Reproduction Acceptance Criteria

A computational reproduction should satisfy the applicable
criteria below.

| Criterion | Expected Requirement |
|---|---|
| Archive identity | Correct release and DOI |
| Source identity | Original source identifiers preserved |
| Source integrity | Recorded hashes verified where available |
| Population separation | Original assignments preserved |
| Benchmark construction | Original transformation procedures |
| Computational implementation | Correct phase-specific code |
| Experimental parameters | Original settings preserved |
| Resource accounting | Original accounting rules preserved |
| Formulation outcomes | Consistent with original records |
| Optimization outcomes | Consistent with original records |
| Statistical comparisons | Original comparison definitions |
| Scientific interpretation | Consistent with supported evidence |
| Numerical discrepancies | Explicitly documented |
| Artifact integrity | Corresponding SHA-256 checks passed |

Any deviations from the original computational environment,
benchmark sources, experimental parameters, or implementation
should be explicitly documented.

Numerical tolerances should be justified rather than selected
retrospectively to conceal discrepancies.

## 23. Reproducibility Limitations

The following limitations remain relevant:

- Original third-party raw datasets are not redistributed.
- External dataset availability may change.
- Some benchmark sources may require manual acquisition.
- Individual records for the 40 calibration-designated sources
  remain subject to recovery.
- Exact versions of some supporting dependencies require
  confirmation from original validated environment records.
- Complete automated acquisition from every dataset provider
  has not been independently verified.
- Recorded source hashes require verification against newly
  acquired source files.
- Complete independent end-to-end experimental replay has not
  been independently established.
- Cross-platform numerical equivalence has not been established.
- Modeled computational work and communication measurements
  do not constitute physical distributed-system benchmarks.

These limitations distinguish the available computational
reproducibility provisions from completed independent reproduction.

## 24. Scientific Interpretation and Claims Verification

The reported findings should be interpreted within the original
experimental scope.

In particular:

- Mathematical discovery and certification outcomes are distinct
  from optimization outcomes.
- Feasibility and scored optimization performance are distinct.
- Operational fractional-order weighting does not establish
  unconditional superiority over alternative memory mechanisms.
- Development-stage policy selection is distinct from independent
  reserve-source evaluation.
- Resource-conditioned improvements must not be generalized
  beyond the corresponding experimental comparisons.
- Collective rescue evidence does not independently establish
  universal collective superiority.
- Modeled communication and computational work must not be
  interpreted as direct physical hardware measurements.

The original scientific claims-validation matrices and final
scientific synthesis records should be consulted before drawing
conclusions beyond the reported evidence.

## 25. Version Management

The original archived scientific release is:

- Version: 1.0.0
- GitHub tag: v1.0.0
- DOI: 10.5281/zenodo.25462411
- Permanent archive: https://doi.org/10.5281/zenodo.25462411

The archived v1.0.0 research release remains distinct from
subsequent modifications to the GitHub main branch.

Documentation updates made after archival do not modify the
contents of the existing Zenodo record.

Future archived versions may receive separate version-specific
DOIs.

Users should cite and verify the exact version of the research
materials used in their investigation.

Original release tags, archived computational implementations,
experimental configurations, and original experimental records
should not be overwritten.

## 26. Recommended Citation

Rokaya, M. (2026). *Fractional-Order Collective Intelligence for
Progressive Mathematical Discovery and Complementary Solution
Construction in NP-Hard Optimization* (Version 1.0.0)
[Software and research materials]. Zenodo.

https://doi.org/10.5281/zenodo.25462411

Machine-readable citation information is provided in:

CITATION.cff

## 27. Reporting Reproducibility Issues

Technical issues may be reported through:

https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence/issues

A reproducibility issue report should include:

- Research release version.
- Corresponding Zenodo DOI.
- Git commit identifier, where applicable.
- Operating system.
- Python version.
- Installed dependency versions.
- Benchmark source identifier.
- Source SHA-256 hash.
- Experimental population.
- Computational phase.
- Execution command.
- Experimental configuration.
- Expected outcome.
- Observed outcome.
- Relevant error messages or execution logs.

Reports should distinguish computational errors, missing data,
environment incompatibilities, numerical discrepancies, and
scientific interpretation issues.

## 28. License and Third-Party Materials

The original FOCI research materials are distributed under the
Creative Commons Attribution 4.0 International License (CC BY 4.0),
except where otherwise indicated.

License:

https://creativecommons.org/licenses/by/4.0/

Original third-party benchmark datasets remain subject to their
respective licensing and attribution conditions.

The repository license does not supersede third-party rights.

Additional information is provided in:

- LICENSE
- DATA_AVAILABILITY.md
- Data/THIRD_PARTY_LICENSES.md

---

**Project:** Fractional-Order Collective Intelligence (FOCI)

**Archived release:** v1.0.0

**Permanent DOI:** https://doi.org/10.5281/zenodo.25462411

**Repository:** https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence

**License:** Creative Commons Attribution 4.0 International
