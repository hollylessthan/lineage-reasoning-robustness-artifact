# Reproduction validation

The initial export was validated locally on Python 3.12.14 with NetworkX 3.6.1, PyTorch 2.14.0+cpu, and torch-geometric 2.8.0.post1. All 43 unit tests passed. The full reproduction command passed comparisons of all frozen scientific outputs and regenerated manuscript sensitivity checks. The machine-readable report for that run is available in the tagged `artifact-v1.0` snapshot. CI separately targets the original Python 3.11.16 environment.

The compared frozen outputs are the complete structures, including per-edit and per-edge evidence, not just headline aggregates. No corpus questions, graph-edit rules, null sampler, or scientific implementation were changed during export. The environment dependency versions were pinned. A new orchestration script performs revision and checksum checks and regenerates the previously separately reported sensitivities. The export contains no development history, internal reviews/planning, raw upstream datasets, model API clients, or credentials.

The artifact PR has been reviewed and merged. The released commit, `2f1bf7b78693197c245da86b7c6ea659f7da5dd8`, passed full GitHub reproduction on Python 3.11.16 (workflow run 37178714884), including all 43 tests. It is published as `artifact-v1.0` and archived at https://doi.org/10.5281/zenodo.23131405 . The DOI metadata identifies the same release version. Later documentation updates on `main` do not alter that released commit or archive.

## Camera-ready reproduction

The camera-ready branch passed the [full GitHub Actions reproduction](https://github.com/hollylessthan/lineage-reasoning-robustness-artifact/actions/runs/48405400624), including DW-Bench and the seven frozen output comparisons. The updated `local-reproduction.json` records a full local run on the same analysis code, including `camera_ready_checks.json`.

`EXPORT_MANIFEST.json` lists SHA-256 hashes for the tracked export files, excluding the manifest itself. Regenerate it after any change to the files included in a release snapshot.

## Numerical tie correction (v1.2 candidate)

The v1.1 Spearman implementation could return values just above or below 1 for identical rank vectors, breaking mathematical ties in the nested ranking-gap analysis. The correction returns exact perfect correlations and bounds residual roundoff. The 21-project association becomes 0.9912727272727273 for both severity and lost-reachability ranking gaps; the ten-project association, reported bootstrap interval, permutation p-value, leave-one-out range, and expected verification coverage remain unchanged. Frozen downstream statistics and their checksums are updated. The existing full reproduction workflow is the release gate for this correction; historical validation runs above refer to earlier snapshots.
