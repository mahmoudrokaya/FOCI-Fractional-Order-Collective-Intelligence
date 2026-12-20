# Data provenance and acquisition

## Source records

`source_allocation.csv` is a derived public index of the 120 primary records in `Code/FOCI_CP09_Integrated/allocation_manifest.json` and the 20 development plus 44 reserve records in `Code/FOCI_Final_Integrated/final_population.json`, extracted from the supplied `Code(1).zip`. It preserves original population labels, group IDs, file hashes, archive members and graph/pixel fingerprints. Only the machine-specific prefix before `Experiments/Data` was removed from source paths. It is not a replacement for the protected original manifests.

The 184 source keys, allocation groups and structural groups are individually unique in this index. Dataset, population, allocation group and file hash agree with the previously supplied `benchmark_sources.csv`. The latter lacks structural-group values for 120 independent records; the new index recovers them from the original allocation manifest. No raw bytes were available for hash recalculation. Forty calibration-designated sources are not represented; recover their original records before claiming complete allocation coverage.

## Acquisition

Place these six files beside `benchmark_sources.csv` in `Data/`. From the experiment root:

```bash
python Data/download_data.py
python Data/download_data.py --source-key BSDS500:108070 --local-file /path/to/108070.jpg
python Data/download_data.py --verify-all
```

Alternatively supply `--url` with a verified HTTPS direct-file URL for the selected source key. Provider landing pages are in `dataset_registry.json`; they are not direct download URLs. For archived sources obtain the exact original archive, not merely its extracted member, because the recorded SHA-256 applies to the source file bytes. The utility refuses mismatched bytes and does not overwrite mismatched existing files. It does not unpack archives or bypass provider access conditions.

The original path layout is necessary for the existing execution adapters. Because these paths include directories outside `Data/Raw/`, the root `.gitignore` must be extended to exclude the actual downloaded directories before staging: `Data/BSR/`, `Data/SuiteSparse/`, `Data/NetworkRepository/`, `Data/misc/`, `Data/USC-SIPI/`, `Data/Walshaw_Data/`, `Data/SNAP/`. Check that no required authored files are inadvertently excluded. Prefer a separate local experiment root for raw data.

## Protected artifacts

Recover the original CP01B3 outputs under `Results/CP01B3/` and verify their recorded byte sizes and SHA-256 values against the original allocation manifest. Preserve original bytes, including line endings. Public sanitized derivatives must be identified separately. The final population manifest contains hashes of the four original primary population files, not their complete contents.

## Limits

File hashes establish byte identity, not legal permission, scientific validity or statistical independence. Source grouping does not guarantee independence of related sources. No live provider downloads or full experimental replay were performed during preparation.
