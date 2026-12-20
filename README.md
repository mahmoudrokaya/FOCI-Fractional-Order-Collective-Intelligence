# FOCI — Fractional-Order Collective Intelligence

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25462411.svg)](https://doi.org/10.5281/zenodo.25462411) [![Release](https://img.shields.io/badge/release-v1.0.0-blue)](https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence/releases/tag/v1.0.0) [![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

Research software and experimental artifacts accompanying the manuscript:

**Fractional-Order Collective Intelligence for Progressive Mathematical Discovery and Complementary Solution Construction in NP-Hard Optimization**

Repository: https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence

**Archived release:** [v1.0.0](https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence/releases/tag/v1.0.0)

**Permanent archive:** [https://doi.org/10.5281/zenodo.25462411](https://doi.org/10.5281/zenodo.25462411)

The DOI identifies the published v1.0.0 release. The main branch may contain subsequent documentation updates that are not part of that immutable archival snapshot.

## 1. Overview

FOCI investigates collective computational problem solving when mathematical information is initially incomplete, objective information is distributed, and computational and communication resources are limited. The framework integrates typed evidence acquisition, readiness-dependent candidate construction, complementary proposal composition, adaptive expert recruitment, and historical weighting.

The experimental realization uses constrained graph partitioning on graph and image-derived benchmarks. Progressive mathematical discovery refers to acquiring, verifying, and reconstructing initially unavailable components within a predefined admissible mathematical specification family, rather than unrestricted discovery of mathematical laws.

## 2. Research contributions

- A unified framework connecting mathematical evidence acquisition, formulation readiness, provisional feasibility, and specification certification.
- Complementary construction of collective actions that can improve a candidate when constituent individual proposals cannot independently achieve the same improvement.
- Adaptive expert coordination under modeled computational and communication ceilings.
- Comparison of static, latest-gain, exponential, and fractional power-law historical weighting in collective optimization.
- Controlled evaluation using development, independent-evaluation, and reserve populations, with paired statistical comparisons and archived rescue-event evidence.

The theoretical fractional-summation formulation and the experimentally implemented finite-history power-law kernel are distinct. The experimental implementation uses normalized weights proportional to `(k + 2)^alpha - (k + 1)^alpha`, where `k = 0` denotes the most recent observation. The code settings are `alpha = 0.65`, a maximum history of 24 observations, and exponential decay of 0.80; empty histories return zero. Experimental findings concern the implemented mechanism, not an empirical validation of every theoretical property.

## 3. Repository organization

The following layout describes the project organization. Consult the tagged release for its exact file inventory. Original code dependencies and result paths must be preserved.

```text
FOCI-Fractional-Order-Collective-Intelligence/
├── README.md
├── LICENSE
├── CITATION.cff
├── requirements.txt
├── environment.json
├── .gitignore
├── CHANGELOG.md
├── REPRODUCIBILITY.md
├── DATA_AVAILABILITY.md
├── MANIFEST.sha256
├── Code/
│   ├── FOCI_CP09_Integrated/
│   ├── FOCI_Final_Integrated/
│   └── ... (original developmental code and dependencies)
├── Configurations/
├── Data/
├── Results/
├── Documentation/
├── Figures/
└── Verification/
```

## 4. Benchmark data

Original datasets are obtained from their respective providers. Raw datasets are not intended to be redistributed here. Consult `Data/` and `DATA_AVAILABILITY.md` for available source identifiers, allocation records, preprocessing settings and reconstruction instructions. The 184 recovered source records cover development, independent evaluation and reserve evaluation; the separate 40 calibration-designated records require recovery from the original allocation artifacts. Consult the original providers for applicable terms and licenses.

| Source | Role | Official website |
|---|---|---|
| Walshaw Graph Partitioning Archive | Graph benchmarks | https://chriswalshaw.co.uk/partition/ |
| SuiteSparse Matrix Collection | Graph benchmarks | https://sparse.tamu.edu/ |
| Network Repository | Graph benchmarks | https://networkrepository.com/ |
| BSDS500 | Image-derived graph benchmarks | https://www2.eecs.berkeley.edu/Research/Projects/CS/vision/grouping/resources.html |
| USC-SIPI Image Database | Image-derived graph benchmarks | https://sipi.usc.edu/database/ |
| SNAP | Developmental investigations | https://snap.stanford.edu/data/ |

Final benchmark settings include W0 graph variants, SLIC256 image-derived variants, four partitions, balance tolerance 0.05, approximately 0.05n constraints of each must-link and cannot-link type, and four objective owners. Seeded feasible witnesses are used for instance construction; optimization uses a common semantic initialization rather than the original witness.

## 5. Experimental workflow

| Stage | Purpose |
|---|---|
| CP01–CP08 | Benchmark preparation, mathematical validation and mechanism development |
| CP09 | Independent evaluation across 120 sources |
| CP10 | Archive-based synthesis and statistical analysis of CP09 |
| CP11 | Recruitment development across 20 sources, with two development seeds |
| CP12 | Evaluation of frozen policies across 44 reserve sources |
| CP13 | Final synthesis and claims validation |

Formulation experiments regulate evidence availability through complete, delayed, conflicting, missing-semantic and missing-objective conditions. Optimization compares policies under matched source-dependent TIGHT and BROAD resource ceilings, with a proposal ceiling of 4,000 per run. Logical work and wire bytes are modeled costs, not physical network measurements or measured CPU instructions.

## 6. Main experimental findings

The archived CP10 and CP13 summaries document the following experimental coverage:

| Outcome | CP09 | CP11–CP12 | Total |
|---|---:|---:|---:|
| Formulation outcomes | 1,800 | 440 | 2,240 |
| Optimization outcomes | 1,920 | 1,680 | 3,600 |
| Combined outcomes | 3,720 | 2,120 | 5,840 |

The selected recruitment policy was `TEAM_RECRUIT_LAST` (latest-gain historical weighting), selected using BROAD-budget scored-feasible count, mean penalized quality and fixed policy order before reserve evaluation.

On the 44 reserve sources, the selected policy achieved a BROAD-budget mean normalized cut of 0.652510, compared with 0.707894 for independent recruitment, corresponding to a 7.82% relative reduction. It improved on independent recruitment across all 44 reserve sources. The broader prespecified collective-advantage criterion was not satisfied, and independent fractional-weighting superiority was not established.

The final CP13 archive records 20,106 complementary rescue events across developmental and reserve optimization experiments. These are computational events, not independent statistical observations. Their occurrence supports operational complementary construction, rather than universal optimization superiority.

## 7. Installation and execution

The original environment used Python 3.10.11 on Windows, with NumPy 2.2.6, SciPy 1.15.3, Pillow 12.1.1 and scikit-image 0.25.2. Use the original validated dependency files when available; consult the root requirements file for the documented dependencies.

To work with the archived version, clone the repository and check out the release tag:

```bash
git clone https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence.git
cd FOCI-Fractional-Order-Collective-Intelligence
git checkout v1.0.0
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

The original entry points expose command-line help:

```bash
python Code/FOCI_CP09_Integrated/run_cp09.py --help
python Code/FOCI_Final_Integrated/run_final.py --help
```

Both entry points support `--root` and `--self-test`. Use an experiment root containing the original required data, allocation manifests and preceding-stage artifacts. Do not assume that cloning the repository alone supplies these inputs. The original scripts may contain machine-specific default paths; use explicit root arguments and follow the stage-specific instructions in `REPRODUCIBILITY.md`. A complete clean-environment raw-source replay has not been independently verified. Reserve non-use attestations must not be supplied unless justified.

## 8. Results and verification

Preserve the original result archives and their internal filenames, including:

- `CP09_Integrated_Full_Results.zip`
- `CP10_Integrated_Synthesis_Results.zip`
- `CP11_CP13_Final_Full_Results.zip`

Key CP10 records include `01_policy_summary.csv`, `04_paired_statistics.csv`, `07_rescue_evidence.csv`, `10_claims_matrix.csv` and `11_summary.json`.

Key final records include `01_optimization_outcomes.csv`, `02_policy_summary.csv`, `03_development_selection.csv`, `05_reserve_statistics.csv`, `09_rescue_records.csv`, `11_claims_matrix.csv`, `12_summary.json` and `configuration.json`.

Original archive manifests and configuration hashes should be retained. Consult `MANIFEST.sha256` and `REPRODUCIBILITY.md` in the corresponding snapshot for integrity information and verification instructions. Do not use a later main-branch manifest to verify an earlier release. Archive-based verification is distinct from full raw-source replay; the CP10 synthesis did not perform raw-source replay or execute new optimizer runs.

## 9. Scope and limitations

- The evaluated formulation uses controlled typed evidence rather than arbitrary symbolic discovery.
- Comparative policies are internal mechanism-level controls, not an exhaustive state-of-the-art solver benchmark.
- Feasibility and specification certification do not establish global optimality.
- Source grouping reduces direct reuse risks but does not establish complete statistical independence; reserve non-use was attested and grouping rules are heuristic.
- Statistical comparisons use conditional sign tests with Holm adjustment; bootstrap intervals are descriptive under the stated sampling assumptions.
- Fractional historical weighting is operationally applicable, but independent optimization superiority was not established.
- Modeled resource costs do not demonstrate actual distributed-system speedup.

## 10. Citation

Please cite the accompanying manuscript, when published, and the archived software release when using this work.

**Recommended software citation:**

Rokaya, M. (2026). *Fractional-Order Collective Intelligence for Progressive Mathematical Discovery and Complementary Solution Construction in NP-Hard Optimization* (Version 1.0.0) [Software and research materials]. Zenodo. https://doi.org/10.5281/zenodo.25462411

For authoritative creator and publication metadata, consult the [Zenodo record](https://doi.org/10.5281/zenodo.25462411) and `CITATION.cff`. The software DOI is not the manuscript DOI.

## 11. License and third-party data

The original repository materials are licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/), as specified in `LICENSE`, subject to any separately identified third-party terms. Third-party datasets remain subject to their original providers' terms; the repository license does not grant rights over those datasets.

## 12. Contact

Research-related questions, reproducibility reports and implementation issues may be submitted through the [GitHub Issues page](https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence/issues).
