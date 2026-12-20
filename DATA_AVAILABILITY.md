# Data Availability

## FOCI — Fractional-Order Collective Intelligence

This document describes the availability, acquisition, organization,
preprocessing, and permitted use of the data and experimental artifacts
associated with the manuscript:

**Fractional-Order Collective Intelligence for Progressive Mathematical
Discovery and Complementary Solution Construction in NP-Hard Optimization**

Repository:
https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence

Software version: 1.0.0 (planned initial archival release)

Repository license: CC BY 4.0

Archival DOI: Pending

---

## 1. Data Availability Overview

The FOCI experimental investigation uses publicly accessible graph
and image benchmark datasets obtained from their original providers.

The experimental benchmark instances are constructed from these
sources using controlled graph transformations, image segmentation,
constraint generation, objective-factor allocation, and mathematical
evidence-availability conditions.

The research materials distinguish three categories of data:

1. Original third-party benchmark datasets.
2. Computationally derived benchmark instances and configuration records.
3. Original experimental outcomes and statistical analysis artifacts.

Third-party raw datasets are not redistributed through this repository.

The repository is intended to provide the source identification
records, acquisition instructions, preprocessing implementations,
experimental configurations, and generated results required to support
independent verification and reproduction.

## 2. Original Benchmark Sources

### 2.1. Walshaw Graph Partitioning Archive

- Dataset category: Graph partitioning benchmarks.
- Experimental role: Constrained graph-partitioning evaluation.
- Original provider: Walshaw Graph Partitioning Archive.
- Official website:

https://chriswalshaw.co.uk/partition/

The archive provides established graph-partitioning benchmark
instances. Selected graphs are transformed into the standard FOCI
graph representation and augmented with controlled semantic constraints.

### 2.2. SuiteSparse Matrix Collection

- Dataset category: Sparse matrices and graph representations.
- Experimental role: Graph-based optimization benchmarks.
- Original provider: SuiteSparse Matrix Collection.
- Official website:

https://sparse.tamu.edu/

Selected sparse matrix sources are converted into graph representations
using the original FOCI preprocessing implementation.

The original matrix identifiers, graph-conversion settings, and
resulting benchmark characteristics should be preserved in the
source manifests.

### 2.3. Network Repository

- Dataset category: Graph and network datasets.
- Experimental role: Graph-based optimization benchmarks.
- Original provider: Network Repository.
- Official website:

https://networkrepository.com/

Selected network sources provide additional graph structures for
evaluating the proposed mathematical formulation and collective
optimization mechanisms.

### 2.4. Berkeley Segmentation Dataset (BSDS500)

- Dataset category: Natural images and segmentation benchmarks.
- Experimental role: Image-derived graph construction.
- Original provider: University of California, Berkeley.
- Official website:

https://www2.eecs.berkeley.edu/Research/Projects/CS/vision/grouping/resources.html

Selected images are transformed into graph representations using
superpixel segmentation and image-derived adjacency and similarity
relationships.

The resulting graphs are used as constrained graph-partitioning
instances rather than as supervised image-classification datasets.

### 2.5. USC-SIPI Image Database

- Dataset category: Digital image-processing benchmarks.
- Experimental role: Image-derived graph construction.
- Original provider: University of Southern California,
  Signal and Image Processing Institute.
- Official website:

https://sipi.usc.edu/database/

Selected images provide complementary image-derived graph structures
for evaluating the proposed optimization mechanisms.

### 2.6. Stanford Network Analysis Project (SNAP)

- Dataset category: Graph and network datasets.
- Experimental role: Developmental investigations.
- Original provider: Stanford Network Analysis Project.
- Official website:

https://snap.stanford.edu/data/

SNAP sources were investigated during developmental experiments.

They are not included in the final independent-evaluation and
reserve-source populations reported below.

## 3. Summary of Original Data Sources

| Dataset | Data type | Experimental role | Official source |
|---|---|---|---|
| Walshaw Graph Partitioning Archive | Graph | Final evaluation | https://chriswalshaw.co.uk/partition/ |
| SuiteSparse Matrix Collection | Sparse matrix / graph | Final evaluation | https://sparse.tamu.edu/ |
| Network Repository | Graph / network | Final evaluation | https://networkrepository.com/ |
| BSDS500 | Image | Final evaluation | https://www2.eecs.berkeley.edu/Research/Projects/CS/vision/grouping/resources.html |
| USC-SIPI | Image | Final evaluation | https://sipi.usc.edu/database/ |
| SNAP | Graph / network | Development | https://snap.stanford.edu/data/ |

The original providers retain their respective ownership, attribution,
licensing, and usage conditions.

Public accessibility does not necessarily imply unrestricted
redistribution rights.

## 4. Benchmark Population and Source Allocation

### 4.1. Designated Source Populations

The experimental protocol distinguishes four designated source
populations.

| Population | Allocated sources | Scientific purpose |
|---|---:|---|
| Development | 20 | Mechanism development and recruitment-policy selection |
| Calibration-designated | 40 | Separately designated population |
| Independent evaluation | 120 | CP09–CP10 independent evaluation |
| Reserve evaluation | 44 | CP12–CP13 frozen-policy evaluation |
| Total allocated | 224 | Complete designated source allocation |

Source allocation must be distinguished from completed experimental
execution.

The 40 calibration-designated sources are not counted as completed
experimental evaluations without corresponding execution evidence.

### 4.2. Final Evaluation Source Distribution

The final independent-evaluation and reserve populations contain
164 benchmark sources.

| Dataset | Independent evaluation | Reserve evaluation | Total |
|---|---:|---:|---:|
| Walshaw Graph Partitioning Archive | 13 | 4 | 17 |
| SuiteSparse Matrix Collection | 26 | 7 | 33 |
| Network Repository | 21 | 6 | 27 |
| BSDS500 | 30 | 15 | 45 |
| USC-SIPI | 30 | 12 | 42 |
| Total | 120 | 44 | 164 |

### 4.3. Domain Distribution

| Domain | Independent evaluation | Reserve evaluation | Total |
|---|---:|---:|---:|
| Graph-derived benchmarks | 60 | 17 | 77 |
| Image-derived benchmarks | 60 | 27 | 87 |
| Total | 120 | 44 | 164 |

The developmental recruitment experiments additionally use
20 developmental sources.

### 4.4. Source-Group Separation

The experimental allocation uses source-group information to reduce
direct reuse of related benchmark variants across designated
populations.

Derived variants belonging to the same source group are intended
to remain within their designated allocation.

The reserve population is used to evaluate the recruitment
configuration selected during developmental investigations.

Reserve-source outcomes must not be used retrospectively to modify
the frozen recruitment policy.

Source-group separation reduces direct benchmark reuse risks but
does not establish complete statistical independence among
structurally related benchmark sources.

## 5. Source Identification and Allocation Records

Reconstruction of the exact experimental benchmark population
requires more information than the names of the original dataset
collections.

The original source identification and allocation records should
preserve the following information wherever available:

| Field | Description |
|---|---|
| Source identifier | Unique identifier of the original benchmark source |
| Dataset family | Original dataset collection |
| Domain | Graph or image |
| Original filename | Filename supplied by the original provider |
| Source URL | Original acquisition location |
| Source-group identifier | Identifier connecting related benchmark variants |
| Population | Development, calibration-designated, independent, or reserve |
| Variant identifier | Graph or image transformation setting |
| Source checksum | Original file hash, where available |
| Preprocessing configuration | Parameters used to construct the benchmark instance |
| Random seed | Original instance-construction seed |
| Execution status | Whether the source was used in completed experiments |

The intended data documentation includes:

```text
Data/
├── README.md
├── benchmark_sources.csv
├── source_allocation.csv
└── download_data.py
```

The original manifests and allocation records should also be retained
under their original filenames.

Any consolidated manifests must be derived from the original records
without changing source identifiers or population assignments.

The proposed acquisition utility must be validated before being
described as operational.

## 6. Data Acquisition

### 6.1. Acquisition Procedure

Users reproducing the experiments should:

1. Consult the original benchmark source manifests.
2. Identify the exact original dataset and source identifier.
3. Obtain the source from its original provider.
4. Preserve the original filename and source metadata.
5. Verify the original source checksum where available.
6. Reconstruct the corresponding FOCI benchmark variant.
7. Apply the original population assignment.
8. Preserve the original preprocessing configuration and random seed.

Downloading arbitrary sources from the same dataset collection does
not constitute exact experimental reproduction.

### 6.2. Local Storage

Downloaded third-party datasets should be stored locally in a
designated raw-data directory.

For example:

```text
Data/
└── Raw/
    ├── Walshaw/
    ├── SuiteSparse/
    ├── NetworkRepository/
    ├── BSDS500/
    ├── USC_SIPI/
    └── SNAP/
```

This is a proposed local storage arrangement.

The original execution scripts may require a different internal
directory structure or explicit experiment-root arguments.

Downloaded raw datasets should not be committed to the public
repository unless redistribution is explicitly permitted by the
corresponding provider.

### 6.3. Source Availability Changes

Original dataset providers may modify their websites, download
locations, file organization, or dataset versions.

If an original source becomes unavailable:

- Record the unavailable source identifier.
- Consult the original provider for an alternative official location.
- Verify the identity of any recovered copy.
- Document any differences from the original source.
- Do not silently substitute a different benchmark instance.

Any substitution must be identified as a modified reproduction
condition.

## 7. Benchmark Construction and Preprocessing

### 7.1. Standard Graph Representation

The standard final graph variant is:

`W0`

This variant uses unit objective-edge weights.

Graph construction and transformation must follow the original
preprocessing implementation.

Applicable preprocessing operations include:

- Reading the original graph or sparse matrix representation.
- Constructing the corresponding graph representation.
- Applying the original vertex and edge processing rules.
- Assigning standard objective-edge weights.
- Generating controlled semantic constraints.
- Allocating objective factors.

Exact source-specific transformations are defined by the original
source code and configuration records.

### 7.2. Standard Image-Derived Graph Representation

The standard final image variant is:

`SLIC256`

The image-derived graph construction uses the following documented
settings:

| Component | Setting |
|---|---|
| Superpixel segmentation | SLIC |
| Target number of superpixels | 256 |
| Color representation | CIELAB |
| SLIC compactness | 10 |
| Spatial graph relationships | Superpixel adjacency |
| Additional similarity relationships | Four nearest nonadjacent color neighbors |
| Similarity weighting | Quantized Gaussian weighting |
| Weight quantization parameter | 100 |

The actual number of generated superpixels may depend on the
original segmentation implementation and image characteristics.

Exact segmentation options, graph construction rules, similarity
calculations, and quantization procedures must follow the original
source code.

The resulting graph represents an optimization benchmark constructed
from an image source.

The experimental task does not constitute supervised image
classification or clinical image segmentation.

### 7.3. Semantic Constraint Generation

The standard benchmark configuration uses:

| Parameter | Setting |
|---|---|
| Number of partitions | 4 |
| Balance tolerance | 0.05 |
| Must-link constraint density | 0.05 |
| Cannot-link constraint density | 0.05 |
| Number of objective owners | 4 |

For a benchmark containing $n$ vertices, approximately $0.05n$
must-link and $0.05n$ cannot-link pairs are generated consistently
with a seeded feasible witness.

The original constraint-generation procedure determines the exact
integer counts, sampling rules, and admissibility conditions.

### 7.4. Seeded Feasible Witness

The seeded feasible witness establishes the existence of a feasible
assignment for the constructed benchmark instance.

It does not establish global optimality.

The witness is used for benchmark construction and is not supplied
directly to the evaluated formulation or optimization policies.

Provisional assignments are constructed from acquired semantic
information.

Comparative optimization policies use a common semantic initialization
procedure rather than the original seeded witness.

### 7.5. Mathematical Evidence Conditions

The formulation experiments regulate mathematical information
availability through five controlled evidence conditions:

1. Complete evidence.
2. Delayed evidence.
3. Conflicting evidence.
4. Missing semantic evidence.
5. Missing objective evidence.

These conditions are computationally generated from the constructed
benchmark specifications.

They are not properties supplied by the original dataset providers.

The original evidence-generation and trusted verification procedures
must be preserved during experimental reproduction.

## 8. Generated Research Data

The FOCI experiments generate computational research data beyond
the original third-party benchmark sources.

These generated materials include:

- Benchmark identification and allocation records.
- Mathematical evidence-acquisition outcomes.
- Formulation-readiness outcomes.
- Provisional feasibility outcomes.
- Mathematical specification certification outcomes.
- Optimization trajectories and final outcomes.
- Scored-feasibility indicators.
- Normalized-cut measurements.
- Logical-work accounting records.
- Modeled communication records.
- Historical weighting configurations.
- Recruitment and coordination records.
- Complementary rescue-event records.
- Statistical comparisons.
- Bootstrap uncertainty summaries.
- Scientific claims-validation records.

These generated research artifacts provide the computational evidence
supporting the associated manuscript.

Their public availability is subject to the final repository deposit
and verification process.

## 9. Experimental Data Coverage

### 9.1. Experimental Outcome Counts

The associated experimental summaries report:

| Experimental stage | Formulation outcomes | Optimization outcomes | Total |
|---|---:|---:|---:|
| CP09 | 1,800 | 1,920 | 3,720 |
| CP11 | 0 | 800 | 800 |
| CP12 | 440 | 880 | 1,320 |
| Total | 2,240 | 3,600 | 5,840 |

CP10 and CP13 are synthesis and statistical analysis stages.

They do not represent additional independent optimizer executions.

### 9.2. Formulation Data

| Outcome | Reported count |
|---|---:|
| Total formulation outcomes | 2,240 |
| Formulation-ready outcomes | 1,792 |
| Provisional feasible outcomes | 1,792 |
| Complete specification certification outcomes | 1,344 |
| Early provisional construction outcomes | 568 |
| Reported feasibility violations | 0 |

These outcomes are interpreted according to the original evidence
conditions and mathematical certification definitions.

### 9.3. Optimization Data

| Outcome | Reported count |
|---|---:|
| Total optimization outcomes | 3,600 |
| Feasible final assignments | 3,600 |
| Scored-feasible outcomes | 3,415 |
| Feasible but unscored outcomes | 185 |

Final assignment feasibility and scored feasibility are distinct
experimental endpoints.

Feasible but unscored outcomes are retained in feasibility and
completion summaries but excluded from conditional normalized-cut
comparisons.

### 9.4. Complementary Rescue-Event Data

The final developmental and reserve optimization records report
20,106 complementary rescue events.

These events are computational observations rather than statistically
independent experimental samples.

Their operational definitions and original event records must be
preserved when conducting subsequent analysis.

## 10. Experimental Results Availability

The principal original experimental archives are:

```text
CP09_Integrated_Full_Results.zip
CP10_Integrated_Synthesis_Results.zip
CP11_CP13_Final_Full_Results.zip
```

These archives contain the principal computational evidence
supporting the final experimental evaluation.

The original archive contents, configurations, execution metadata,
and internal filenames should be preserved.

Archive names and locations must be confirmed against the final
repository deposit.

### 10.1. Independent Evaluation and Integrated Synthesis

The CP09 and CP10 artifacts provide:

- Individual formulation and optimization outcomes.
- Independent-evaluation policy summaries.
- Paired statistical comparisons.
- Complementary rescue-event evidence.
- Historical weighting comparisons.
- Integrated experimental summaries.

Principal CP10 records include:

| File | Content |
|---|---|
| `01_policy_summary.csv` | Aggregated policy performance |
| `04_paired_statistics.csv` | Paired statistical comparisons |
| `07_rescue_evidence.csv` | Complementary rescue-event evidence |
| `08_rescue_rates.csv` | Complementary rescue-event rates |

### 10.2. Recruitment Development and Reserve Evaluation

The CP11–CP13 artifacts provide:

- Recruitment development outcomes.
- Developmental policy-selection evidence.
- Frozen-policy reserve evaluation.
- Domain-specific performance summaries.
- Complementary rescue-event records.
- Statistical comparisons.
- Scientific claims-validation records.

Principal final records include:

| File | Content |
|---|---|
| `01_optimization_outcomes.csv` | Individual optimization outcomes |
| `02_policy_summary.csv` | Aggregated policy performance |
| `03_development_selection.csv` | Developmental policy selection |
| `05_reserve_statistics.csv` | Reserve-source statistical comparisons |
| `08_domain_descriptive.csv` | Domain-specific descriptive results |
| `09_rescue_records.csv` | Complementary rescue-event evidence |
| `11_claims_matrix.csv` | Scientific claims-validation records |
| `12_summary.json` | Integrated experimental summary |
| `configuration.json` | Original experimental configuration |
| `FINAL_SCIENTIFIC_REPORT.md` | Final scientific interpretation |

## 11. Data Integrity and Provenance

### 11.1. Original Data Provenance

Data provenance should be maintained through:

- Original dataset provider information.
- Original source identifiers.
- Original filenames and acquisition locations.
- Source-group identifiers.
- Population allocation records.
- Preprocessing configurations.
- Benchmark-construction seeds.
- Original source checksums where available.

Missing provenance information must not be replaced by estimated
or retrospectively invented values.

### 11.2. Generated Artifact Integrity

The final repository is intended to include:

`MANIFEST.sha256`

This file will record SHA-256 integrity hashes for the research
artifacts included in its declared scope.

Original execution manifests and source-code hashes should also be
retained wherever available.

The integrity manifest will be generated after the corresponding
repository files have been finalized.

### 11.3. Original and Regenerated Results

Original experimental outputs must remain distinguishable from
subsequent reproduction outputs.

Regenerated results must not silently overwrite the original
experimental evidence.

Each regenerated result set should identify:

- Repository version or commit.
- Execution environment.
- Original benchmark source identifiers.
- Experimental configuration.
- Random seeds.
- Execution date.
- Output integrity hashes.
- Deviations from the original experimental protocol.

## 12. Data Licensing and Usage Conditions

The original research materials produced by the FOCI project are
licensed under the Creative Commons Attribution 4.0 International
License, subject to the contributors' distribution rights.

License information:

https://creativecommons.org/licenses/by/4.0/

Full legal text:

https://creativecommons.org/licenses/by/4.0/legalcode

The repository license does not supersede the licensing or usage
conditions of third-party benchmark datasets.

In particular:

- Original graph datasets remain subject to their providers' terms.
- Original image datasets remain subject to their providers' terms.
- Third-party source materials are excluded from the repository
  license unless explicitly stated otherwise.
- Derived artifacts may remain subject to applicable source-data
  restrictions.
- Users must acknowledge the original dataset providers.
- Redistribution of original or derived third-party materials must
  comply with the applicable licensing conditions.

The availability of a dataset through a public website does not
automatically establish that it is in the public domain.

## 13. Privacy and Ethical Considerations

The reported computational evaluation uses publicly accessible
graph and image benchmark sources.

The research does not involve recruitment of human participants
or collection of new personal or clinical records.

The image-derived experiments use computational graph representations
of benchmark images rather than identification of individuals.

The original dataset providers' privacy, ethical, and usage conditions
remain applicable.

No claim is made that every original third-party dataset is free
from all potential privacy or intellectual-property considerations.

## 14. Data Availability and Reproducibility Status

| Material | Availability status |
|---|---|
| Original benchmark datasets | Accessible through original providers, subject to their current availability |
| Original dataset URLs | Documented |
| Final benchmark population distribution | Documented |
| Exact source identification manifests | Pending final repository deposit |
| Original source-group allocation records | Pending final repository deposit |
| Benchmark preprocessing implementations | Pending final repository deposit |
| Original experimental configurations | Pending final repository deposit |
| Original experimental outcomes | Pending final repository deposit |
| Statistical analysis records | Pending final repository deposit |
| Complementary rescue-event records | Pending final repository deposit |
| Data acquisition utility | Planned |
| Artifact integrity manifest | Pending generation |
| Source-code-to-execution correspondence | Pending final verification |
| Versioned archival release | Pending |
| Permanent archival DOI | Pending |

This table will be updated after repository deposition, integrity
verification, and archival release.

## 15. Data Availability Statement

The original benchmark datasets used in this study are publicly
accessible through the Walshaw Graph Partitioning Archive,
SuiteSparse Matrix Collection, Network Repository, Berkeley
Segmentation Dataset (BSDS500), USC-SIPI Image Database, and
Stanford Network Analysis Project (SNAP).

The original datasets are obtained from their respective providers
and remain subject to their applicable licensing and usage conditions.

The FOCI source code, experimental configurations, benchmark source
identification records, generated experimental outcomes, statistical
analysis artifacts, and reproducibility documentation are intended
to be deposited in the following repository:

https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence

A permanent version-specific archival DOI will be provided after
completion of repository verification and archival through Zenodo.

## 16. Citation and Acknowledgment

Users of the FOCI research materials should cite:

1. The associated FOCI manuscript.
2. The specific archived software and research-artifact release.
3. The original dataset providers relevant to their experiments.

Machine-readable citation metadata is provided in:

[CITATION.cff](CITATION.cff)

Original dataset references and acknowledgments should be retained
in subsequent publications and derivative research.

## 17. Data Availability Issues

Questions concerning source availability, benchmark reconstruction,
experimental artifacts, or data-related reproducibility may be
reported through:

https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence/issues

A data availability report should identify the relevant:

- Dataset provider.
- Source identifier.
- Original filename.
- Acquisition location.
- Experimental population.
- Benchmark variant.
- Observed availability or reconstruction issue.

Restricted third-party data, private credentials, and sensitive
machine-specific information should not be included in public
issue reports.

## 18. Related Documentation

- [README.md](README.md)
- [REPRODUCIBILITY.md](REPRODUCIBILITY.md)
- [CITATION.cff](CITATION.cff)
- [LICENSE](LICENSE)
- [environment.json](environment.json)
- [requirements.txt](requirements.txt)
- [CHANGELOG.md](CHANGELOG.md)

---

FOCI — Fractional-Order Collective Intelligence

Open-source benchmark acquisition, transparent computational evidence,
research data provenance, and reproducible experimental evaluation.
