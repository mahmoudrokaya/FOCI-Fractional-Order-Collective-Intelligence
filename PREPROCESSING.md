# Benchmark preprocessing

## Scope and authoritative implementation

The standard independent and reserve benchmark construction is defined by `Code/FOCI_CP09_Integrated/cp09_sources.py`, `cp09_benchmark_rules.py` and their counterparts in `Code/FOCI_Final_Integrated/`. Preserve these modules rather than replacing them with this description. Developmental CP01 specifications include other variants and must be recovered from their original artifacts; this guide does not reconstruct them.

## Graphs (W0)

- Verify original file SHA-256 before parsing. SuiteSparse uses the named Matrix Market member in its TAR archive; Network Repository uses the exact ZIP member. Walshaw uses its original graph parser.
- Sparse matrices must be square, finite and symmetric after normalization. Sum duplicates, eliminate explicit zeros, remove diagonal entries, binarize retained edges and sort CSR indices. For supported Network Repository edge lists, verify undirected semantics, remap observed vertex IDs and symmetrize.
- Check graph fingerprint and original vertex/edge counts. Retain sorted upper-triangular edges with unit objective weights.
- SNAP is represented in the development population only; use its original developmental specifications rather than the CP09 reconstruction adapter.

## Images (SLIC256)

Decode with Pillow, convert to RGB and verify dimensions and the recorded pixel fingerprint. Convert RGB to CIELAB with scikit-image. SLIC settings: target 256 regions, compactness 10, max_num_iter 10, sigma 0, convert2lab=False, enforce_connectivity=True, start_label=0, channel_axis=-1. Relabel regions consecutively. Actual region count can differ from 256.

Compute mean Lab color per region and four-connected pixel boundary adjacency. Add up to four nearest nonadjacent regions per region using Euclidean Lab distance, breaking ties by region ID. Form the undirected union of these edges and spatial edges. Let s be the median positive spatial-edge color distance (1 if none). The weight for distance d is `1 + floor(99 * exp(-0.5 * (d/s)**2) + 0.5)`, giving integer weights 1–100. Validate region connectivity, edge uniqueness, boundary counts and graph connectivity. Node weights are unit weights.

## Standard constraints

Use K=4 and balance tolerance 0.05. Lower bound is max(1, floor(0.95*n/4)); upper bound is ceil(1.05*n/4). Generate a shuffled balanced witness from `arange(n) % 4` with the original seeded RNG. Generate floor(n/20) must-link and the same number of cannot-link pairs consistent with the witness. The sampler targets half local graph edges and fills the remainder with compatible nonedges, with original fallback rules. Validate pair counts, uniqueness, disjointness and feasibility. The witness is evaluator-only and discarded by the standard reconstruction routine; it is not an optimizer input.

The benchmark seed function uses SHA-256 of pipe-separated values beginning with 4812036, taking the first eight digest bytes as a little-endian integer. Witness arguments are topology hash, K, `witness`; constraint arguments are topology hash, K, `0.05`, `constraints`. Use original code for exact arithmetic and fingerprint serialization.

## Execution prerequisites

The acquisition utility only verifies and places source files. It does not create the protected CP01B3 allocation outputs or CP01C4/CP01C5 developmental specifications required by original preflight checks. Restore those separately. The original CP09 adapter expects paths relative to the experiment root, as recorded in `source_allocation.csv`. Do not change them to a generic Raw directory without adapting and validating the workflow.

No full benchmark reconstruction was run when preparing this documentation.
