# Data Availability

## 1. Permanent Research Archive

The computational implementations, experimental configurations,
benchmark source identification records, experimental results,
statistical analysis artifacts, and reproducibility documentation
supporting the FOCI framework are maintained through GitHub and
archived through Zenodo.

| Item | Information |
|---|---|
| Project | Fractional-Order Collective Intelligence (FOCI) |
| Release | v1.0.0 |
| DOI | 10.5281/zenodo.25462411 |
| Archive | https://doi.org/10.5281/zenodo.25462411 |
| Repository | https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence |
| GitHub Release | https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence/releases/tag/v1.0.0 |
| License | CC BY 4.0, subject to third-party licensing conditions |

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25462411.svg)](https://doi.org/10.5281/zenodo.25462411)

The version-specific DOI should be used when citing the computational
implementation and research materials associated with the reported
experimental findings.

## 2. Associated Research Manuscript

**Fractional-Order Collective Intelligence for Progressive Mathematical
Discovery and Complementary Solution Construction in NP-Hard Optimization**

The repository supports the mathematical, computational, and experimental
investigation of the Fractional-Order Collective Intelligence framework,
including:

- Progressive mathematical discovery.
- Mathematical specification reconstruction.
- Complementary solution construction.
- Fractional-order historical weighting.
- Adaptive expert recruitment.
- Distributed collective coordination.
- Resource-constrained optimization.
- Independent and reserve-source experimental evaluation.

## 3. Data Availability Policy

The FOCI research package distinguishes between three categories of data:

1. Original third-party benchmark datasets.
2. Generated benchmark representations and experimental configurations.
3. Computational results and statistical analysis artifacts.

Original third-party raw datasets are not redistributed through this
repository.

Instead, the repository provides benchmark source identifiers, original
dataset provider links, recorded source hashes, population assignments,
preprocessing procedures, and acquisition instructions.

Generated research artifacts are provided subject to applicable
third-party licensing and redistribution conditions.

## 4. Original Benchmark Sources

The experimental framework uses publicly accessible graph and image
benchmark collections obtained from established research repositories.

| Dataset | Domain | Official Source |
|---|---|---|
| Walshaw Graph Partitioning Archive | Graph partitioning | https://chriswalshaw.co.uk/partition/ |
| SuiteSparse Matrix Collection | Sparse matrices and graphs | https://sparse.tamu.edu/ |
| Network Repository | Real-world networks | https://networkrepository.com/ |
| BSDS500 | Natural images | https://www2.eecs.berkeley.edu/Research/Projects/CS/vision/grouping/resources.html |
| USC-SIPI Image Database | Digital images | https://sipi.usc.edu/database/ |
| Stanford Network Analysis Project (SNAP) | Network data | https://snap.stanford.edu/data/ |

Users should obtain the original datasets directly from their respective
providers and comply with the corresponding usage, attribution, and
redistribution conditions.

## 5. Experimental Population Allocation

The original experimental allocation protocol distinguishes between
development, calibration-designated, independent-evaluation, and
exploratory-reserve populations.

| Population | Number of Sources | Purpose |
|---|---:|---|
| Development | 20 | Framework and recruitment-policy development |
| Calibration-designated | 40 | Designated calibration population |
| Independent evaluation | 120 | Independent experimental evaluation |
| Exploratory reserve | 44 | Reserve-source evaluation |
| Total allocated population | 224 | Original allocation framework |

The development, independent-evaluation, and reserve populations
comprise 184 recovered source records.

The 40 calibration-designated sources are distinguished from the
executed evaluation populations. Their designation does not imply
that all calibration sources were experimentally evaluated.

The individual records of these 40 sources remain subject to recovery
from the original protected allocation artifacts.

## 6. Recovered Benchmark Distribution

The consolidated benchmark records contain the following distribution:

| Dataset | Development | Independent | Reserve | Total |
|---|---:|---:|---:|---:|
| Walshaw | 2 | 13 | 4 | 19 |
| SuiteSparse | 4 | 26 | 7 | 37 |
| Network Repository | 3 | 21 | 6 | 30 |
| BSDS500 | 5 | 30 | 15 | 50 |
| USC-SIPI | 5 | 30 | 12 | 47 |
| SNAP | 1 | 0 | 0 | 1 |
| Total | 20 | 120 | 44 | 184 |

The independent and reserve populations collectively comprise 164
evaluation sources.

Development sources are maintained separately from independent and
reserve evaluation sources to preserve the experimental population
distinctions.

## 7. Benchmark Identification Records

The Data directory provides the principal benchmark identification,
allocation, acquisition, and provenance records.

| File | Description |
|---|---|
| Data/benchmark_sources.csv | Consolidated benchmark source identification records |
| Data/source_allocation.csv | Population and source-group assignments |
| Data/dataset_registry.json | Original dataset providers and acquisition information |
| Data/download_data.py | Benchmark acquisition and integrity-verification utility |
| Data/PREPROCESSING.md | Graph and image transformation procedures |
| Data/DATA_PROVENANCE.md | Source identification and provenance documentation |
| Data/THIRD_PARTY_LICENSES.md | Third-party dataset licensing and attribution information |

The benchmark records preserve available original metadata, including:

- Source identifiers.
- Dataset collection names.
- Graph or image classification.
- Original filenames.
- Archive member identifiers.
- Recorded SHA-256 hashes.
- Allocation-group identifiers.
- Structural-group identifiers.
- Population assignments.
- Original graph dimensions.
- Original image dimensions.
- Constructed benchmark dimensions.
- Benchmark topology hashes.
- Original record provenance.

Unavailable metadata fields are left empty rather than reconstructed
using unsupported assumptions.

## 8. Benchmark Acquisition

Clone the GitHub repository:

```bash
git clone https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence.git
cd FOCI-Fractional-Order-Collective-Intelligence
```

For version-specific reproduction, select the archived release:

```bash
git checkout v1.0.0
```

Alternatively, download the permanently archived release directly
from Zenodo:

https://doi.org/10.5281/zenodo.25462411

Review the benchmark acquisition utility:

```bash
python Data/download_data.py --help
```

Consult the dataset registry and benchmark source records before
downloading the required datasets.

Some benchmark providers may require manual acquisition, archive
extraction, acceptance of usage conditions, or additional source
identification.

The acquisition utility supports source acquisition and integrity
verification where the necessary metadata and accessible download
locations are available.

Complete automated acquisition from every external provider has not
been independently verified.

## 9. Benchmark Preprocessing

Original graph and image sources are transformed into optimization
instances using the computational procedures implemented in the
original FOCI source code.

Graph preprocessing includes, where applicable:

- Source parsing.
- Graph normalization.
- Vertex and edge identification.
- Topological representation.
- Objective-weight construction.
- Constraint construction.
- Benchmark feasibility preparation.

Image preprocessing includes, where applicable:

- Image loading and normalization.
- CIELAB color representation.
- SLIC superpixel segmentation.
- Region adjacency construction.
- Additional color-similarity connections.
- Quantized edge-weight construction.
- Optimization graph generation.

The original implementation and experimental configurations constitute
the authoritative specification of the benchmark construction
procedures.

Further details are provided in:

- Data/PREPROCESSING.md
- Data/DATA_PROVENANCE.md
- REPRODUCIBILITY.md

## 10. Generated Experimental Data

The reported experimental investigation comprises the following
formulation and optimization outcomes.

| Experimental Component | Number of Outcomes |
|---|---:|
| CP09 independent mathematical formulation | 1,800 |
| CP12 reserve mathematical formulation | 440 |
| Total formulation outcomes | 2,240 |
| CP09 independent optimization | 1,920 |
| CP11 recruitment-development optimization | 800 |
| CP12 reserve optimization | 880 |
| Total optimization outcomes | 3,600 |
| Combined experimental outcomes | 5,840 |

These outcomes support the reported analysis of mathematical
formulation, feasibility, optimization quality, resource consumption,
fractional-order historical weighting, adaptive recruitment, and
collective solution construction.

The number of experimental outcomes should not be interpreted as
the number of statistically independent benchmark sources.

## 11. Experimental Results and Statistical Artifacts

The original experimental results packages constitute the primary
computational evidence supporting the manuscript.

The principal evaluation and synthesis packages include:

- CP09 integrated independent-evaluation results.
- CP10 integrated scientific synthesis results.
- CP11 recruitment-policy development results.
- CP12 reserve-evaluation results.
- CP13 final scientific synthesis results.

The associated experimental artifacts include, where generated:

- Source-level formulation outcomes.
- Source-level optimization outcomes.
- Policy-level performance summaries.
- Paired statistical comparisons.
- Bootstrap confidence intervals.
- Multiple-comparison corrections.
- Collective rescue records.
- Recruitment and coordination measurements.
- Resource-accounting records.
- Experimental configuration files.
- Scientific claims-validation matrices.
- Final scientific reports.

Users should consult the original experimental result files when
reconstructing reported numerical findings.

## 12. Source Identity and Data Provenance

Source provenance is maintained through original source identifiers,
recorded cryptographic hashes, allocation-group identifiers,
structural-group identifiers, and original experimental records.

The consolidated benchmark registry was constructed from recovered
records associated with the CP09 independent evaluation and the final
integrated experimental implementation.

The original protected allocation manifests remain authoritative for
the complete allocation framework.

Machine-specific absolute paths are excluded from newly consolidated
public benchmark records where they are unnecessary for source
identification.

Original source identifiers and recorded hashes are retained to
support benchmark reconstruction and traceability.

Further information is provided in:

Data/DATA_PROVENANCE.md

## 13. Data Integrity Verification

SHA-256 hashes are used to support source identification and research
artifact integrity verification.

Two distinct verification procedures are recognized:

1. Verification of original benchmark source files against their
   recorded source hashes.

2. Verification of repository and archival research artifacts against
   the corresponding version-specific integrity manifest.

The presence of a recorded source hash does not independently
establish that a newly downloaded file has been verified.

Users should recalculate the SHA-256 hashes of downloaded benchmark
sources and compare them with the original recorded values.

For repository integrity verification, use MANIFEST.sha256 from the
corresponding repository snapshot or archived release.

The manifest of one repository version must not be used to establish
the integrity of a different version.

## 14. Third-Party Data Licensing

The original FOCI research materials are distributed under the
Creative Commons Attribution 4.0 International License (CC BY 4.0),
except where otherwise indicated.

License information:

https://creativecommons.org/licenses/by/4.0/

The repository license does not supersede or replace the original
licensing conditions of third-party benchmark datasets.

Original benchmark datasets remain subject to the terms established
by their respective providers, copyright holders, and applicable
dataset-specific licenses.

Users are responsible for reviewing the applicable conditions before
downloading, modifying, using, or redistributing third-party data.

See:

Data/THIRD_PARTY_LICENSES.md

## 15. Reproducibility Scope and Limitations

The research package is intended to support:

- Inspection of the computational implementation.
- Identification of the original benchmark sources.
- Reconstruction of benchmark instances.
- Verification of experimental population assignments.
- Inspection of experimental configurations.
- Verification of reported experimental outcomes.
- Reproduction of statistical analyses.
- Independent computational replay.

The following limitations remain relevant:

- Original third-party raw datasets are not redistributed.
- External dataset availability may change.
- Some datasets may require manual acquisition.
- Individual records for the 40 calibration-designated sources
  require recovery from the original protected allocation artifacts.
- Recorded source hashes require verification against newly
  downloaded source files.
- Complete automated acquisition from all external providers has
  not been independently verified.
- Full end-to-end experimental replay in an independent computing
  environment has not been independently established.

These limitations are disclosed to distinguish documented
reproducibility provisions from completed independent reproduction.

## 16. Version Management

The initial scientific release is identified as:

- Version: 1.0.0
- GitHub tag: v1.0.0
- DOI: 10.5281/zenodo.25462411
- Permanent archive: https://doi.org/10.5281/zenodo.25462411

The Zenodo archive identifies the deposited research release.

Subsequent modifications to the GitHub main branch do not modify
the contents of the existing Zenodo archive.

Future archived releases may receive separate version-specific DOIs.

Users should cite the version corresponding to the computational
implementation and experimental materials actually used.

## 17. Recommended Citation

Rokaya, M. (2026). *Fractional-Order Collective Intelligence for
Progressive Mathematical Discovery and Complementary Solution
Construction in NP-Hard Optimization* (Version 1.0.0)
[Software and research materials]. Zenodo.

https://doi.org/10.5281/zenodo.25462411

Machine-readable citation information is provided in:

CITATION.cff

## 18. Data Availability Statement

The source code, experimental configurations, benchmark source
identification records, generated experimental outcomes, statistical
analysis artifacts, and reproducibility documentation supporting
this study are maintained through the FOCI GitHub repository at
https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence,
with release v1.0.0 archived on Zenodo at
https://doi.org/10.5281/zenodo.25462411.

Original third-party benchmark datasets are available through their
respective providers, as documented in the repository. Benchmark
source identifiers, available source hashes, population assignments,
acquisition instructions, and preprocessing procedures are provided
to support benchmark reconstruction and experimental reproducibility.

Original third-party raw datasets are not redistributed.

## 19. Contact and Technical Support

Questions concerning benchmark identification, data acquisition,
experimental records, or computational reproducibility may be
submitted through the repository's issue tracker:

https://github.com/mahmoudrokaya/FOCI-Fractional-Order-Collective-Intelligence/issues

When reporting a reproducibility issue, users are encouraged to
include the release version, source identifier, execution environment,
relevant configuration, and observed error.

---

**Project:** Fractional-Order Collective Intelligence (FOCI)

**Archived release:** v1.0.0

**DOI:** https://doi.org/10.5281/zenodo.25462411

**License:** Creative Commons Attribution 4.0 International
