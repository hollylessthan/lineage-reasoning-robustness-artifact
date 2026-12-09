# Reproduction validation

The initial export was validated locally on Python 3.12.14 with NetworkX 3.6.1, PyTorch 2.14.0+cpu, and torch-geometric 2.8.0.post1. All 43 unit tests passed. The full reproduction command passed comparisons of all frozen scientific outputs and regenerated manuscript sensitivity checks. The machine-readable report for that run is available in the tagged `artifact-v1.0` snapshot. CI separately targets the original Python 3.11.16 environment.

The compared frozen outputs are the complete structures, including per-edit and per-edge evidence, not just headline aggregates. No corpus questions, graph-edit rules, null sampler, or scientific implementation were changed during export. The environment dependency versions were pinned. A new orchestration script performs revision and checksum checks and regenerates the previously separately reported sensitivities. The export contains no development history, internal reviews/planning, raw upstream datasets, model API clients, or credentials.

The artifact PR has been reviewed and merged. The released commit, `2f1bf7b78693197c245da86b7c6ea659f7da5dd8`, passed full GitHub reproduction on Python 3.11.16 (workflow run 37178714884), including all 43 tests. It is published as `artifact-v1.0` and archived at https://doi.org/10.5281/zenodo.23131405 . The DOI metadata identifies the same release version. Later documentation updates on `main` do not alter that released commit or archive.

## Camera-ready reproduction

The camera-ready branch passed the [full GitHub Actions reproduction](https://github.com/hollylessthan/lineage-reasoning-robustness-artifact/actions/runs/48405400624), including DW-Bench and the seven frozen output comparisons. The updated `local-reproduction.json` records a full local run on the same analysis code, including `camera_ready_checks.json`.

The released commit, `c00046129562a76a362b5916defd4fdea5029e42`, is published as [`artifact-v1.1`](https://github.com/hollylessthan/lineage-reasoning-robustness-artifact/releases/tag/artifact-v1.1) and archived at [10.5281/zenodo.25024902](https://doi.org/10.5281/zenodo.25024902). Later documentation updates on `main` do not alter that released commit or archive.

`EXPORT_MANIFEST.json` lists SHA-256 hashes for the tracked export files, excluding the manifest itself. Regenerate it after any change to the files included in a release snapshot.
