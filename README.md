# FOCI — Fractional-Order Collective Intelligence

Research software and experimental artifacts accompanying the manuscript:

**Fractional-Order Collective Intelligence for Progressive Mathematical Discovery and Complementary Solution Construction in NP-Hard Optimization**

**Repository:** https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence

**Release status:** Initial repository preparation. The archival release and Zenodo DOI will be added after verification of the deposited materials.

---

## 1. Overview

Fractional-Order Collective Intelligence (FOCI) investigates collective computational problem solving when mathematical information is initially incomplete, objective information is distributed, and computational and communication resources are limited.

The framework integrates:

- Progressive mathematical evidence acquisition.
- Mathematical specification reconstruction and verification.
- Readiness-dependent candidate construction.
- Complementary collective solution construction.
- Adaptive expert recruitment and organizational coordination.
- Fractional-order historical weighting.
- Resource-constrained distributed optimization.

The experimental realization uses constrained graph partitioning on graph and image-derived benchmarks. Progressive mathematical discovery refers to acquiring, verifying, and reconstructing initially unavailable components within a predefined admissible mathematical specification family, rather than unrestricted discovery of mathematical laws.

## 2. Scientific Contributions

The principal contributions of FOCI include:

1. A unified mathematical framework connecting mathematical evidence acquisition, formulation readiness, provisional feasibility, and specification certification.

2. Complementary construction of collective actions that can improve a candidate when constituent individual proposals cannot independently achieve the same improvement.

3. Adaptive expert coordination under modeled computational and communication ceilings.

4. Integration and comparative investigation of static, latest-gain, exponential, and fractional power-law historical weighting in collective optimization.

5. Controlled experimental evaluation using developmental, independent-evaluation, and reserve populations, supported by paired statistical comparisons and archived complementary rescue-event evidence.

The theoretical fractional-summation formulation and the experimentally implemented finite-history power-law kernel are distinct.

The experimental implementation uses normalized historical weights proportional to:

$$
\omega_k(\alpha)=(k+2)^\alpha-(k+1)^\alpha
$$

where $k=0$ denotes the most recent observation.

The implemented historical weighting settings are:

| Parameter | Setting |
|---|---|
| Fractional order | 0.65 |
| Maximum historical horizon | 24 observations |
| Exponential decay coefficient | 0.80 |
| Initial memory score | 0.0 |
| Empty-history rule | Return 0.0 |
| Historical retention | Rolling window |
| Weight normalization | Division by the sum of historical weights |

Experimental findings concern the implemented mechanism and do not constitute empirical validation of every theoretical property.

## 3. Repository Structure

The repository is organized to preserve the original experimental implementations, configurations, results, and reproducibility materials.

```text
FOCI-Fractional-Order-Collective-Intelligence/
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
├── MANIFEST.sha256
│
├── Code/
│   ├── FOCI_CP09_Integrated/
│   ├── FOCI_Final_Integrated/
│   └── Original developmental code and dependencies
│
├── Configurations/
├── Data/
├── Results/
├── Documentation/
├── Figures/
└── Verification/
```

During initial repository preparation, some documentation and verification utilities may not yet be available. Original code dependencies and experimental result paths are preserved wherever possible.

| Directory | Description |
|---|---|
| `Code/` | Original computational implementations and execution scripts |
| `Configurations/` | Benchmark, resource, memory, and experimental settings |
| `Data/` | Benchmark source information, allocation manifests, and acquisition instructions |
| `Results/` | Original experimental outcomes and statistical summaries |
| `Documentation/` | Mathematical, computational, and experimental documentation |
| `Figures/` | Mathematical illustrations and experimental visualizations |
| `Verification/` | Integrity and reproducibility verification utilities |

## 4. Benchmark Datasets

The experimental evaluation uses publicly accessible graph and image datasets obtained from their respective original providers.

Raw datasets are not redistributed through this repository. Users should obtain the datasets directly from their original sources and comply with the applicable licensing and usage conditions.

### 4.1. Original Data Sources

| Dataset | Experimental role | Official source |
|---|---|---|
| Walshaw Graph Partitioning Archive | Graph benchmarks | [Website](https://chriswalshaw.co.uk/partition/) |
| SuiteSparse Matrix Collection | Graph benchmarks | [Website](https://sparse.tamu.edu/) |
| Network Repository | Graph benchmarks | [Website](https://networkrepository.com/) |
| Berkeley Segmentation Dataset (BSDS500) | Image-derived graph benchmarks | [Website](https://www2.eecs.berkeley.edu/Research/Projects/CS/vision/grouping/resources.html) |
| USC-SIPI Image Database | Image-derived graph benchmarks | [Website](https://sipi.usc.edu/database/) |
| Stanford Network Analysis Project (SNAP) | Developmental investigations | [Website](https://snap.stanford.edu/data/) |

### 4.2. Final Benchmark Settings

| Factor | Setting |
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

Seeded feasible witnesses are used exclusively for benchmark-instance construction. Optimization policies use a common semantic initialization procedure rather than the original feasible witness.

Source identifiers, allocation records, preprocessing settings, and reconstruction instructions are intended to accompany the archival release.

Additional information is provided in [DATA_AVAILABILITY.md](DATA_AVAILABILITY.md).

## 5. Experimental Workflow

The experimental investigation is organized into thirteen computational phases.

| Stage | Scientific purpose |
|---|---|
| CP01–CP08 | Benchmark preparation, mathematical validation, and mechanism development |
| CP09 | Independent evaluation across 120 sources |
| CP10 | Archive-based synthesis and statistical analysis of CP09 |
| CP11 | Recruitment development across 20 sources using two development seeds |
| CP12 | Evaluation of frozen policies across 44 reserve sources |
| CP13 | Final statistical synthesis and scientific claims validation |

### 5.1. Mathematical Evidence Conditions

The formulation experiments investigate five controlled evidence conditions:

- Complete evidence.
- Delayed evidence.
- Conflicting evidence.
- Missing semantic evidence.
- Missing objective evidence.

These conditions regulate the availability of mathematical components and enable the investigation of formulation readiness, provisional feasibility, and specification certification.

### 5.2. Optimization Policies

The experimental comparisons include centralized and collective optimization configurations, covering:

- Centralized objective gathering.
- Centralized remote objective access.
- Individual proposal selection.
- Complementary batch composition.
- Independent recruitment.
- Adaptive collective recruitment.
- Static historical weighting.
- Latest-gain historical weighting.
- Exponential historical weighting.
- Fractional power-law historical weighting.

### 5.3. Resource Accounting

Optimization policies operate under matched, source-dependent TIGHT and BROAD resource ceilings.

Resource accounting distinguishes between:

- Logical computational work.
- Modeled communication in wire bytes.
- Proposal-generation and evaluation opportunities.

Logical work and wire bytes represent modeled computational and communication costs rather than measured processor instructions or physical network traffic.

Semantic evidence-acquisition communication is accounted for separately from optimization communication.

## 6. Main Experimental Findings

### 6.1. Experimental Coverage

The archived CP10 and CP13 experimental summaries document the following experimental coverage:

| Outcome | CP09 | CP11–CP12 | Total |
|---|---:|---:|---:|
| Formulation outcomes | 1,800 | 440 | 2,240 |
| Optimization outcomes | 1,920 | 1,680 | 3,600 |
| Combined outcomes | 3,720 | 2,120 | 5,840 |

### 6.2. Progressive Mathematical Formulation

The formulation experiments investigate the acquisition and verification of mathematical components under different evidence-availability conditions.

The evaluation distinguishes between:

- Mathematical formulation readiness.
- Provisional feasible construction.
- Complete mathematical specification certification.
- Evidence-acquisition communication requirements.

These outcomes establish the operational applicability of readiness-dependent mathematical construction within the evaluated typed mathematical specification family.

### 6.3. Complementary Collective Construction

The final CP13 archive records 20,106 complementary rescue events across developmental and reserve optimization experiments.

These events demonstrate the repeated operational construction of improving collective actions that are not independently available through their constituent individual proposals.

Complementary rescue events are computational events rather than statistically independent observations. Their occurrence supports operational complementary construction rather than universal optimization superiority.

### 6.4. Adaptive Collective Recruitment

The selected recruitment configuration was:

`TEAM_RECRUIT_LAST`

This configuration uses latest-gain historical weighting and was selected during developmental evaluation using:

1. BROAD-budget scored-feasible count.
2. Mean penalized optimization quality.
3. Fixed policy order.

The selected configuration was frozen before reserve-source evaluation.

Under BROAD resource ceilings, the following results were obtained across the 44 reserve sources:

| Metric | Independent recruitment | Selected collective recruitment |
|---|---:|---:|
| Scored-feasible sources | 44/44 | 44/44 |
| Mean normalized cut | 0.707894 | 0.652510 |

The selected collective recruitment configuration achieved a 7.82% relative reduction in mean normalized cut and improved on independent recruitment across all 44 reserve sources.

The broader prespecified collective-advantage criterion was not satisfied.

### 6.5. Fractional-Order Historical Weighting

Fractional-order historical weighting was implemented and evaluated within both complementary batch composition and adaptive recruitment architectures.

The experiments establish its operational applicability to collective computational decisions. However, independent optimization superiority over alternative historical weighting mechanisms was not established.

The results therefore distinguish between mechanism applicability, complementary construction capability, and comparative optimization superiority.

## 7. Installation and Execution

### 7.1. Computational Environment

The original experimental implementation used the following computational environment:

| Component | Version |
|---|---|
| Operating system | Windows |
| Python | 3.10.11 |
| NumPy | 2.2.6 |
| SciPy | 1.15.3 |
| Pillow | 12.1.1 |
| scikit-image | 0.25.2 |

Additional verified dependencies are documented in `requirements.txt` and `environment.json`.

### 7.2. Clone the Repository

```bash
git clone https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence.git

cd FOCI-Fractional-Order-Collective-Intelligence
```

### 7.3. Create a Virtual Environment

```bash
python -m venv .venv
```

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 7.4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 7.5. Prepare Benchmark Data

Obtain the original benchmark datasets using the official links provided in Section 4.

Follow the source allocation, preprocessing, and benchmark reconstruction instructions provided in the `Data/` directory and reproducibility documentation.

### 7.6. Experimental Entry Points

The original integrated execution scripts expose command-line help:

```bash
python Code/FOCI_CP09_Integrated/run_cp09.py --help
```

```bash
python Code/FOCI_Final_Integrated/run_final.py --help
```

Both entry points support explicit experiment-root arguments and self-test options.

The experiment root must contain the required benchmark data, allocation manifests, and preceding-stage artifacts.

The original scripts may contain machine-specific default paths. Users should provide explicit root arguments appropriate to their computational environment.

Cloning the repository alone does not necessarily provide all required experimental inputs.

Full stage-specific execution instructions will be documented after verification of the repository layout and experimental prerequisites.

Additional information is provided in [REPRODUCIBILITY.md](REPRODUCIBILITY.md).

## 8. Experimental Results and Verification

The repository preserves original experimental outcomes, aggregated results, statistical comparisons, and scientific claims-validation records.

### 8.1. Original Experimental Archives

The principal experimental archives include:

- `CP09_Integrated_Full_Results.zip`
- `CP10_Integrated_Synthesis_Results.zip`
- `CP11_CP13_Final_Full_Results.zip`

Original archive contents, internal filenames, and configuration records should be preserved.

### 8.2. Independent Evaluation and Synthesis

Key CP10 experimental records include:

| File | Description |
|---|---|
| `01_policy_summary.csv` | Aggregated policy performance |
| `04_paired_statistics.csv` | Paired statistical comparisons |
| `07_rescue_evidence.csv` | Complementary rescue-event evidence |
| `10_claims_matrix.csv` | Scientific claims-validation records |
| `11_summary.json` | Integrated experimental summary |

### 8.3. Final Recruitment and Reserve Evaluation

Key final experimental records include:

| File | Description |
|---|---|
| `01_optimization_outcomes.csv` | Individual optimization outcomes |
| `02_policy_summary.csv` | Aggregated policy performance |
| `03_development_selection.csv` | Developmental policy selection |
| `05_reserve_statistics.csv` | Reserve-source statistical comparisons |
| `08_domain_descriptive.csv` | Graph and image domain results |
| `09_rescue_records.csv` | Complementary rescue-event records |
| `11_claims_matrix.csv` | Scientific claims-validation matrix |
| `12_summary.json` | Final integrated experimental summary |
| `configuration.json` | Experimental configuration |
| `FINAL_SCIENTIFIC_REPORT.md` | Final scientific interpretation |

### 8.4. Reproducibility and Integrity

The archival release is intended to include:

- Original execution scripts.
- Original experimental configurations.
- Benchmark source-allocation records.
- Individual experimental outcomes.
- Aggregated statistical results.
- Scientific claims-validation records.
- Source-code and artifact integrity hashes.
- Reproduction and verification instructions.

Archive-based verification is distinct from complete raw-source experimental replay. The CP10 synthesis analyzed archived experimental outcomes without executing new optimizer runs.

## 9. Scientific Scope and Limitations

The interpretation of the experimental findings is subject to the following considerations:

- Progressive mathematical discovery is evaluated within a controlled typed mathematical specification family rather than unrestricted symbolic discovery.

- Comparative optimization policies are internal mechanism-level controls rather than an exhaustive benchmark against external state-of-the-art optimization solvers.

- Provisional feasibility and complete specification certification do not establish global optimality.

- Source grouping and reserve allocation reduce direct benchmark reuse risks but do not establish complete statistical independence among structurally related sources.

- Statistical comparisons use conditional sign tests with Holm adjustment. Bootstrap intervals provide descriptive uncertainty estimates under the stated sampling assumptions.

- Fractional-order historical weighting demonstrates operational applicability, but independent optimization superiority was not established.

- Logical-work and communication measurements represent modeled resource costs rather than demonstrated physical distributed-system speedup.

These distinctions preserve the separation between mathematical properties, experimentally validated mechanisms, comparative optimization outcomes, and broader scientific generalization.

## 10. Citation

If you use the FOCI framework, source code, experimental results, or associated research materials, please cite the accompanying manuscript and the archived software release.

### Associated Manuscript

**Fractional-Order Collective Intelligence for Progressive Mathematical Discovery and Complementary Solution Construction in NP-Hard Optimization**

Full author metadata, publication details, and the permanent software DOI will be added following finalization of the archival release.

Machine-readable citation information will be provided in [CITATION.cff](CITATION.cff).

### Software Release

- Software: FOCI — Fractional-Order Collective Intelligence
- Planned initial version: 1.0.0
- Repository: https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence
- Archival platform: Zenodo
- DOI: Pending archival release

## 11. License and Third-Party Data

The repository license will be specified in the [LICENSE](LICENSE) file before the archival release.

Third-party benchmark datasets remain subject to the licensing and usage conditions established by their original providers.

The repository license applies only to materials for which the repository contributors hold the necessary distribution rights. It does not grant additional rights over third-party datasets or other externally sourced materials.

Users are responsible for complying with the original dataset terms and acknowledging the corresponding data providers.

## 12. Contact and Contributions

Research-related questions, reproducibility reports, implementation issues, and scientific inquiries may be submitted through the repository's GitHub Issues page:

https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence/issues

Contributions that improve documentation, reproducibility, experimental verification, and implementation transparency are welcome.

---

**FOCI — Fractional-Order Collective Intelligence**

Mathematical evidence acquisition, complementary collective construction, and resource-constrained intelligent optimization.
